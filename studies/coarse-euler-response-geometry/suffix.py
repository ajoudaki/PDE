"""Reduced-rank comparison and a posteriori proof diagnostics for simultaneous GD."""
import argparse
import hashlib
import json
import os
import platform
from pathlib import Path

import numpy as np
from scipy.linalg import svd

from experiment import X, Y, features, update

D = .15
CLIP = 48.
CUT = 1e-14
L = 4 / (3 * np.sqrt(3))
NODES = (24, 28, 32, 36, 40, 44, 48)
RADII = np.geomspace(1e-8, .1, 101)


def secant_slope(t):
    """Upper bound on every derivative secant of tanh prime starting at t."""
    size = np.abs(t)
    slope = np.full_like(size, L)
    for threshold in (.7, 1., 1.5, 2., 3., 4., 6.):
        v = np.tanh(threshold)
        separated = size > threshold
        slope[separated] = np.minimum(slope[separated], np.maximum(
            2 * v * (1 - v*v), 1 / (size[separated] - threshold)))
    return slope


def op(value):
    return np.linalg.norm(value, ord=2)


def reference(A, Wbase, w, left, singular, right, top, remainder):
    n = len(w)
    root = np.sqrt(n)
    p = A @ X
    q = np.tanh(p)
    h = Wbase @ q + (left * singular) @ (right.T @ q)
    v = np.tanh(h)
    e = Y - v.T @ w / n
    b = w[:, None] * (1 - v*v)
    u = Wbase.T @ b + (right * singular) @ (left.T @ b)
    c = (1 - q*q) * u
    gram = (v.T @ v/n + (b.T @ b/n)*(q.T @ q/n)
            + (c.T @ c/n)*(X.T @ X))
    lam = np.linalg.eigvalsh(gram)
    if lam[0] < -1e-10 or not np.isfinite(e).all():
        raise ArithmeticError('Tangent or residual check failed')
    base_op = np.linalg.norm(top[:, 0])
    middle_op = base_op + (singular[0] if singular.size else 0.)
    q_rms = np.linalg.norm(q, axis=0)/root
    b_rms = np.linalg.norm(b, axis=0)/root
    weight = np.abs(w[:, None]) * secant_slope(h)
    upper = weight.max(axis=0)
    gates = np.maximum(np.max(np.minimum(np.abs(u), CLIP) * secant_slope(p), axis=0), 0.)
    tails = np.linalg.norm(np.maximum(np.abs(u)-CLIP, 0.), axis=0)/root
    weighted_op = []
    for j in range(3):
        scale = np.sqrt(weight[:, j:j+1])
        # Right singular subspaces of Wbase are orthogonal.
        total = np.sqrt(op(scale*top)**2 + upper[j]*remainder**2)
        if singular.size:
            total += op(scale*(left*singular))
        weighted_op.append(total)
    weighted_op = np.array(weighted_op)

    def derivative_change(radii):
        # For each sample, the 3-by-3 matrix acts on input block displacements.
        radius = np.asarray(radii).reshape(-1, 1)
        q_bound = np.minimum(1., q_rms + radius)
        db = radius * (1 + np.sqrt(upper)*weighted_op + upper*q_bound)
        mats = np.zeros((radius.size, 3, 3, 3))
        mats[:, :, 0, 0] = weighted_op**2 + gates
        mats[:, :, 0, 1] = np.sqrt(upper)*weighted_op*q_bound + b_rms + db
        mats[:, :, 1, 0] = np.sqrt(upper)*weighted_op*q_bound + b_rms
        mats[:, :, 1, 1] = upper*q_bound**2
        mats[:, :, 0, 2] = mats[:, :, 2, 0] = middle_op
        mats[:, :, 1, 2] = mats[:, :, 2, 1] = q_bound
        # Nonnegative entrywise domination by a symmetric matrix.
        mats[:, :, 1, 0] = mats[:, :, 0, 1]
        row = np.linalg.eigvalsh(mats)[..., -1] * radius + tails
        row[radius[:, 0] == 0] = 0
        return np.linalg.norm(row, axis=1), row

    return e, q, v, b, c, lam, derivative_change


def attempt(A, W, w, summary):
    A = A.copy()
    w = w.copy()
    n = len(w)
    left = right = np.empty((n, 0))
    singular = np.empty(0)
    full_u, full_s, _ = svd(W, full_matrices=False, check_finite=False)
    top, remainder = full_u[:, :4] * full_s[:4], full_s[4]
    eta = max_rank = max_defect = 0.
    records = []
    for t in range(73):
        e, q, v, b, c, lam, bounds = reference(
            A, W, w, left, singular, right, top, remainder)
        S = np.sqrt(lam[-1])
        residual = np.linalg.norm(e)
        delta, row = bounds([eta])
        delta = delta[0]
        E = residual + (S + delta)*eta
        variation = bounds(RADII)[0]
        alpha = np.minimum(lam[0], 2/D-lam[-1]) - variation*(2*S+variation)
        limit = np.maximum(0., (RADII-eta)*np.maximum(0., alpha)/(S+variation))
        limit[RADII <= eta] = 0
        idx = np.argmax(limit)
        ratio = E/limit[idx] if limit[idx] > 0 else None
        item = dict(i=t, residual=residual, distance=eta, cap=limit[idx], ratio=ratio,
                    rho=RADII[idx], alpha=alpha[idx], rank=len(singular),
                    row_change=row[0].tolist(), spectrum=lam.tolist())
        records.append(item)
        if ratio is not None and ratio < .99 and alpha[idx] > 1e-8:
            break
        if eta > .01 or t == 72:
            break
        # Every intermediate prediction uses the truncated middle displacement.
        # Two thin orthogonal factorizations reduce the update SVD to a small core.
        ul, rl = np.linalg.qr(np.column_stack((left*singular, D*b*e/np.sqrt(n))))
        ur, rr = np.linalg.qr(np.column_stack((right, q/np.sqrt(n))))
        u_core, spectrum, vh_core = svd(rl@rr.T, full_matrices=False, check_finite=False)
        retained = spectrum >= CUT
        defect = np.linalg.norm(spectrum[~retained])
        core_error = np.linalg.norm(rl@rr.T - (u_core[:, retained]*spectrum[retained])@vh_core[retained, :])
        if abs(core_error-defect) > 1e-12:
            raise ArithmeticError('SVD truncation check failed')
        singular = spectrum[retained]
        left = ul @ u_core[:, retained]
        right = ur @ vh_core[retained, :].T
        max_rank = max(max_rank, len(singular))
        max_defect = max(max_defect, defect)
        A += D*(c*e)@X.T
        w += D*v@e
        eta = (max(1., abs(1-D*S*S))*eta + D*np.dot(np.abs(e), row[0])
               + D*delta*(2*S+delta)*eta + defect)
    return dict(records=records, passed=bool(ratio is not None and ratio < .99 and alpha[idx] > 1e-8),
                max_rank=max_rank, max_defect=max_defect, base_norm=full_s[0],
                complement_norm=remainder)


def trajectory(n, seed, old):
    rng = np.random.default_rng(np.random.SeedSequence([n, seed]))
    A = rng.standard_normal((n, 2))
    W = np.asfortranarray(rng.standard_normal((n, n)))/np.sqrt(n)
    w = np.zeros(n)
    result = {}
    largest_error = 0.
    saved = []
    if n == 512:
        saved, = [r['nodes'] for r in json.loads((old/f'w{n}-s{seed}.json').read_text())
                  if r['mode'] == 'all' and abs(r['d']-D)<1e-12]
    for k in range(NODES[-1]+1):
        q, _, v = features(A, W)
        f = v.T@w/n
        if k < len(saved):
            largest_error = max(largest_error, np.max(np.abs(f-saved[k]['F'])))
        if k in NODES:
            result[k] = attempt(A, W, w, result)
            if result[k]['passed']:
                break
        if k < NODES[-1]:
            A, W, w, _, _ = update(A,W,w,D,'all',q,v,Y-f,overwrite=True)
    if largest_error > 1e-8:
        raise ArithmeticError('Saved prefix reproduction failed')
    return dict(n=n, seed=seed, checks=result, prefix_error=largest_error if saved else None)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    old = Path(__file__).resolve().parents[2]/'data/generated/coarse-euler-response-geometry/run1'
    for n in (512, 1024):
        for seed in (47, 71):
            row = trajectory(n, seed, old)
            print(n,seed,[(k,v['passed'],v['records'][-1]['i'],v['records'][-1]['distance']) for k,v in row['checks'].items()],flush=True)
            (args.output/f'w{n}-s{seed}.json').write_text(json.dumps(row, indent=2, allow_nan=False)+'\n')
    metadata = dict(numpy=np.__version__, python=platform.python_version(),
                    blas_threads=os.environ.get('OPENBLAS_NUM_THREADS'),
                    sha256={p:hashlib.sha256(Path(__file__).with_name(p).read_bytes()).hexdigest()
                            for p in ('suffix.py', 'experiment.py')})
    (args.output/'provenance.json').write_text(json.dumps(metadata, indent=2)+'\n')


# Prefix-law extension. The preceding full-matrix procedure is unchanged.
def prefix_basis(columns):
    rows = np.column_stack(columns)
    u, s, _ = svd(rows, full_matrices=False, check_finite=False)
    retained = s > 1e-13 * s[0]
    basis = u[:, retained]
    orth_error = op(basis.T@basis - np.eye(basis.shape[1]))
    if orth_error > 1e-10:
        raise ArithmeticError('Prefix basis lost orthogonality')
    return basis, s[retained][-1], orth_error


def prefix_law_run(n, old):
    seed = 47
    rng = np.random.default_rng(np.random.SeedSequence([n, seed]))
    A = rng.standard_normal((n, 2))
    W0 = np.asfortranarray(rng.standard_normal((n, n)))/np.sqrt(n)
    W = W0.copy(order='F')
    w = np.zeros(n)
    q_hist, b_hist, error_hist = [], [], []
    readout_bound = 0.
    for k in range(25):
        q, _, v = features(A, W)
        e = Y - v.T@w/n
        q_hist.append(q)
        b_hist.append(w[:, None]*(1-v*v))
        if k < 24:
            A, W, w, _, _ = update(A, W, w, D, 'all', q, v, e, overwrite=True)
            readout_bound += D*np.linalg.norm(e, ord=1)
            error_hist.append(e)
    if n == 512:
        saved, = [r for r in json.loads((old/f'w{n}-s{seed}.json').read_text())
                  if r['mode'] == 'all' and abs(r['d']-D) < 1e-12]
        if np.max(np.abs(Y-e-saved['nodes'][24]['F'])) > 1e-8:
            raise ArithmeticError('Stored prefix disagrees')
    P, p_min, p_orth = prefix_basis(q_hist)
    B, b_min, b_orth = prefix_basis(b_hist)
    # Multiplication on these bases is equivalent to taking linear combinations
    # of already queried prefix images. No post-prefix W actions are used.
    wp = W@P
    wt_b = W.T@B
    kb = wt_b-P@(P.T@wt_b)
    perturb = np.linalg.norm(W-W0)
    # Bound the discarded trained right directions even for a rank-truncated P.
    extra = 0.
    for old_q, old_b, old_e in zip(q_hist, b_hist, error_hist):
        q_tail = np.linalg.norm(old_q - P@(P.T@old_q), axis=0)/np.sqrt(n)
        extra += D*np.abs(old_e)@(np.linalg.norm(old_b, axis=0)/np.sqrt(n)*q_tail)
    base_norm = op(W)
    init_norm = op(W0)
    limits = {'uniform': (6., 6.+perturb), 'measured': (init_norm, base_norm)}
    track = {name:dict(distance=0., defects=0., records=[], stopped=None) for name in limits}
    left = right = np.empty((n, 0))
    singular = np.empty(0)
    rows = []
    root = np.sqrt(n)
    for i in range(73):
        q = np.tanh(A@X)
        h = wp@(P.T@q) + B@(kb.T@q) + (left*singular)@(right.T@q)
        v = np.tanh(h)
        r = Y-v.T@w/n
        b = w[:, None]*(1-v*v)
        u = P@(wp.T@b) + kb@(B.T@b) + (right*singular)@(left.T@b)
        c = (1-q*q)*u
        gram = (v.T@v/n + (b.T@b/n)*(q.T@q/n) + (c.T@c/n)*(X.T@X))
        lam = np.linalg.eigvalsh(gram)
        if lam[0] < -1e-10 or not np.isfinite(r).all():
            raise ArithmeticError('Invalid projected reference')
        S = np.sqrt(lam[-1])
        q_tail = np.linalg.norm(q-P@(P.T@q), axis=0)/root
        b_tail = np.linalg.norm(b-B@(B.T@b), axis=0)/root
        if i==0 and max(q_tail.max(),b_tail.max())>1e-9:
            raise ArithmeticError('Initial projection did not recover the queries')
        q_rms = np.linalg.norm(q, axis=0)/root
        b_rms = np.linalg.norm(b, axis=0)/root
        u_tail = np.linalg.norm(np.maximum(np.abs(u)-CLIP, 0), axis=0)/root
        w_rms = np.linalg.norm(w)/root
        w_max = np.max(np.abs(w))
        residual = np.linalg.norm(r)
        rows.append(dict(i=i, q_tail=q_tail.tolist(), b_tail=b_tail.tolist(),
                         residual=residual, rank=singular.size))
        if i < 72:
            ul, rl = np.linalg.qr(np.column_stack((left*singular, D*b*r/root)))
            ur, rr = np.linalg.qr(np.column_stack((right, q/root)))
            u_core, s_new, vh_core = svd(rl@rr.T, full_matrices=False, check_finite=False)
            kept = s_new >= CUT
            throw = np.linalg.norm(s_new[~kept])
        for name,(m0,mc) in limits.items():
            old = track[name]
            M = mc+(singular[0] if singular.size else 0.)
            # The main term (I-B)W0(I-P) and bounded trained leakage.
            dh = m0*q_tail + extra*q_rms
            w_sup = readout_bound if name=='uniform' else w_max
            G = L*w_sup
            H = np.sqrt(G)*M
            db = G*dh
            du = M*db + m0*b_tail + extra*b_rms
            j_row = np.sqrt(dh**2 + (q_rms*db)**2 + du**2)
            j = np.linalg.norm(j_row)
            f = w_rms*dh
            S_upper = S+j
            low = max(0.,np.sqrt(lam[0])-j)**2
            tail = u_tail + du
            def variations(radii):
                radius = np.asarray(radii).reshape(-1,1)
                q_bound = np.minimum(1., q_rms+radius)
                b_bound = radius*(1 + np.sqrt(G)*H + G*q_bound)
                mats = np.zeros((len(radius),3,3,3))
                mats[:,:,0,0] = H*H+CLIP*L
                mats[:,:,0,1] = mats[:,:,1,0] = np.sqrt(G)*H*q_bound+b_rms+db+b_bound
                mats[:,:,1,1] = G*q_bound**2
                mats[:,:,0,2] = mats[:,:,2,0] = M
                mats[:,:,1,2] = mats[:,:,2,1] = q_bound
                by_row = np.linalg.eigvalsh(mats)[..., -1]*radius + tail
                by_row[radius[:,0]==0]=0
                return by_row, np.linalg.norm(by_row,axis=1)
            eta = old['distance']
            variation = variations(RADII)[1]
            alpha = min(low,2/D-S_upper**2)-variation*(2*S_upper+variation)
            def capture(dist):
                delta = variations([dist])[1][0]
                E = residual+np.linalg.norm(f)+(S_upper+delta)*dist
                cap = np.maximum(0.,(RADII-dist)*np.maximum(0.,alpha)/(S_upper+variation))
                cap[RADII <= dist] = 0
                k = np.argmax(cap)
                return dict(ratio=E/cap[k] if cap[k]>0 else None,
                            capacity=cap[k], E=E, radius=RADII[k])
            optimistic = capture(old['defects'])
            zero = capture(0.)
            tested = capture(eta) if old['stopped'] is None else None
            defect = D*(S_upper*np.linalg.norm(f) + np.abs(r)@j_row)
            item = dict(i=i, distance=eta if old['stopped'] is None else None,
                        sum_defects=old['defects'], zero=zero, optimistic=optimistic,
                        tested=tested, step_defect=defect, residual_error=np.linalg.norm(f),
                        tangent_error=j, min_singular=np.sqrt(lam[0]),
                        true_tangent_floor=np.sqrt(low))
            old['records'].append(item)
            if i < 72 and old['stopped'] is None:
                by_row, delta = variations([eta])
                value = (max(1.,abs(1-D*S_upper**2))*eta
                         + D*(np.abs(r)+f)@by_row[0]
                         + D*delta[0]*(2*S_upper+delta[0])*eta + defect + throw)
                old['distance'] = value
                if value > .01:
                    old['stopped'] = dict(i=i+1,distance=value)
            if i < 72:
                old['defects'] += defect+throw
        if i < 72:
            w += D*v@r
            A += D*(c*r)@X.T
            left, right, singular = ul@u_core[:,kept], ur@vh_core[kept,:].T, s_new[kept]
            readout_bound += D*np.linalg.norm(r, ord=1)
    return dict(n=n,seed=seed,K=24,prefix_lower_rank=P.shape[1],prefix_upper_rank=B.shape[1],
                lower_min_singular=p_min,upper_min_singular=b_min,initial_norm=init_norm,
                base_norm=base_norm,trained_leak_bound=extra,lower_orth=p_orth,upper_orth=b_orth,
                rows=rows,checks=track)


def prefix_main():
    import sys
    parser = argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    args = parser.parse_args(sys.argv[2:])
    args.output.mkdir(parents=True,exist_ok=False)
    old = Path(__file__).resolve().parents[2]/'data/generated/coarse-euler-response-geometry/run1'
    for n in (512,1024):
        row = prefix_law_run(n,old)
        (args.output/f'w{n}.json').write_text(json.dumps(row,indent=2,allow_nan=False)+'\n')
        print(n, [(k,t['stopped']) for k,t in row['checks'].items()],flush=True)
        if n==512 and max(max(max(r['q_tail']),max(r['b_tail'])) for r in row['rows'])<=1e-12:
            if not any(q['tested'] and q['tested']['ratio'] and q['tested']['ratio']<.99
                       for t in row['checks'].values() for q in t['records']):
                break
    (args.output/'provenance.json').write_text(json.dumps(dict(
        numpy=np.__version__, python=platform.python_version(), sha256=hashlib.sha256(
            Path(__file__).read_bytes()).hexdigest()),indent=2)+'\n')


# Output cancellation and a paired signed history diagnostic.
def signed_history_check(n, frozen):
    seed = 47
    rng = np.random.default_rng(np.random.SeedSequence([n,seed]))
    A = rng.standard_normal((n,2))
    W0 = np.asfortranarray(rng.standard_normal((n,n)))/np.sqrt(n)
    W = W0.copy(order='F')
    w = np.zeros(n)
    qi, bi = [], []
    for k in range(25):
        q, _, v = features(A,W)
        qi.append(q)
        bi.append(w[:,None]*(1-v*v))
        if k < 24:
            A,W,w,_,_ = update(A,W,w,D,'all',q,v,Y-v.T@w/n,overwrite=True)
    P,_,_ = prefix_basis(qi)
    B,_,_ = prefix_basis(bi)
    wp, wt_b = W@P, W.T@B
    kb = wt_b-P@(P.T@wt_b)
    Wc = W.copy(order='F')
    wc = w.copy()
    expected = json.loads((frozen/f'w{n}.json').read_text())
    m0 = expected['initial_norm']
    mc = expected['base_norm']
    extra = expected['trained_leak_bound']
    ap, ww = A.copy(), w.copy()
    left = right = np.empty((n,0))
    singular = np.empty(0)
    vs, vh, rs, rh = [], [], [], []
    comparisons = []
    grad_sum = output_sum = 0.
    for i in range(73):
        qt,_,vt = features(A,W)
        ft=vt.T@w/n
        rt=Y-ft
        q = np.tanh(ap@X)
        a = (left*singular)@(right.T@q)
        v = np.tanh(wp@(P.T@q)+B@(kb.T@q)+a)
        f = v.T@ww/n
        r = Y-f
        # This paired use of Wc occurs after evaluation of the projected point.
        lifted = np.tanh(Wc@q+a).T@ww/n
        b = ww[:,None]*(1-v*v)
        u = P@(wp.T@b)+kb@(B.T@b)+(right*singular)@(left.T@b)
        c = (1-q*q)*u
        qtail = np.linalg.norm(q-P@(P.T@q),axis=0)/np.sqrt(n)
        btail = np.linalg.norm(b-B@(B.T@b),axis=0)/np.sqrt(n)
        qnorm = np.linalg.norm(q,axis=0)/np.sqrt(n)
        bnorm = np.linalg.norm(b,axis=0)/np.sqrt(n)
        dh = m0*qtail+extra*qnorm
        G = L*np.max(np.abs(ww))
        db = G*dh
        M = mc+(singular[0] if singular.size else 0.)
        du = M*db+m0*btail+extra*bnorm
        jrow = np.sqrt(dh**2+(qnorm*db)**2+du**2)
        sharp = m0*qtail*btail+extra*qnorm*bnorm+.5*G*dh**2
        if np.max(np.abs(lifted-f)-sharp)>1e-11:
            raise ArithmeticError('Signed cancellation bound failed')
        gram = v.T@v/n + (b.T@b/n)*(q.T@q/n)+(c.T@c/n)*(X.T@X)
        supper = np.sqrt(np.linalg.eigvalsh(gram)[-1])+np.linalg.norm(jrow)
        prefix_response = (v-vt).T@wc/n
        new_grams = np.zeros(3)
        feedback = np.zeros(3)
        for va, vb, ea, eb in zip(vs,vh,rs,rh):
            new_grams += D*(v.T@vb-vt.T@va)@ea/n
            feedback += D*v.T@vb@(eb-ea)/n
        reconstruction = np.max(np.abs(prefix_response+new_grams+feedback-(f-ft)))
        if reconstruction>1e-11 or abs(np.linalg.norm(r)-expected['rows'][i]['residual'])>1e-11:
            raise ArithmeticError('Projected prefix or signed history disagrees')
        cap = expected['checks']['measured']['records'][i]['zero']['capacity']
        optimistic_ratio = (np.linalg.norm(r)+supper*grad_sum)/cap if cap>0 else None
        comparisons.append(dict(i=i, projected_minus_true=(f-ft).tolist(),
                                lifted_minus_projected=(lifted-f).tolist(),
                                prefix_readout=prefix_response.tolist(), feature_gram=new_grams.tolist(),
                                residual_feedback=feedback.tolist(), history_reconstruction=reconstruction,
                                quadratic_output_bound=np.linalg.norm(sharp),
                                gradient_defect_sum=grad_sum, output_defect_sum=output_sum,
                                optimistic_ratio=optimistic_ratio))
        if i < 72:
            grad_sum += D*np.abs(r)@jrow
            output_sum += D*supper*np.linalg.norm(sharp)
            vs.append(vt)
            vh.append(v)
            rs.append(rt)
            rh.append(r)
            A,W,w,_,_ = update(A,W,w,D,'all',qt,vt,rt,overwrite=True)
            ul,rl = np.linalg.qr(np.column_stack((left*singular,D*b*r/np.sqrt(n))))
            ur,rr = np.linalg.qr(np.column_stack((right,q/np.sqrt(n))))
            uc,sc,vc = svd(rl@rr.T,full_matrices=False,check_finite=False)
            keep = sc>=CUT
            ap += D*(c*r)@X.T
            ww += D*v@r
            left,right,singular = ul@uc[:,keep],ur@vc[keep,:].T,sc[keep]
    return comparisons


def signed_main():
    import sys
    parser = argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    parser.add_argument('frozen',type=Path)
    args = parser.parse_args(sys.argv[2:])
    args.output.mkdir(parents=True,exist_ok=False)
    for n in (512,1024):
        records=signed_history_check(n,args.frozen)
        (args.output/f'w{n}.json').write_text(json.dumps(records,indent=2,allow_nan=False)+'\n')
    (args.output/'provenance.json').write_text(json.dumps(dict(
        numpy=np.__version__, python=platform.python_version(),
        openblas_threads=os.environ.get('OPENBLAS_NUM_THREADS'),
        sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2)+'\n')


if __name__ == '__main__':
    import sys
    if sys.argv[1:2] == ['prefix-law']:
        prefix_main()
    elif sys.argv[1:2] == ['signed']:
        signed_main()
    else:
        main()
