"""Resume the two Gaussian row laws from their original forward/backward query spans."""
import argparse
import hashlib
import json
import os
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.linalg import svd

from tp_history import QueryHistory, gaussian_points
from experiment import X, Y
from suffix import CLIP, CUT, D, L, RADII

SEED = 18017
K = 24


def col_rms(a):
    return np.linalg.norm(a, axis=0)/np.sqrt(a.shape[0])


def replay(power):
    n = 2**power
    source = gaussian_points(power, 2+3*(K-1), SEED)
    target = gaussian_points(power, 3*K, SEED+1)
    forward = QueryHistory(target)
    backward = QueryHistory(source[:,2:])
    pre = source[:,:2]@X
    w = np.zeros(n)
    past_q = np.empty((n,3*(K-1)),order='F')
    past_b = np.empty_like(past_q,order='F')
    gram_x = X.T@X
    predictions = []
    bound = 0.
    for k in range(K+1):
        q = np.tanh(pre)
        if k != 1:
            raw = forward.query(q,backward)
        past = max(0,3*(k-1))
        qb, bb = past_q[:,:past], past_b[:,:past]
        h = raw + D*(bb@(qb.T@q/n))
        v = np.tanh(h)
        f = v.T@w/n
        predictions.append(f.tolist())
        if k == K:
            break
        r = Y-f
        if k:
            b = w[:,None]*(1-v*v)*r
            u = backward.query(b,forward)+D*(qb@(bb.T@b/n))
            pre += D*(((1-q*q)*u)@gram_x)
            past_q[:,past:past+3] = q
            past_b[:,past:past+3] = b
        w += D*(v@r)
        bound += D*np.linalg.norm(r,ord=1)
    root = np.sqrt(n)
    P = forward.basis[:,:forward.rank]/root
    B = backward.basis[:,:backward.rank]/root
    fp = forward.images[:,:forward.rank]/root
    bp = backward.images[:,:backward.rank]/root
    adj = np.max(np.abs(P.T@bp-fp.T@B))
    orth = max(forward.orthogonality_error(),backward.orthogonality_error())
    if max(adj,orth)>1e-8:
        raise ArithmeticError('Prefix query geometry did not close')
    q0,b0 = past_q/root,past_b/root
    wf = fp+D*b0@(q0.T@P)
    bw = bp+D*q0@(b0.T@B)
    kb = bw-P@(P.T@bw)
    trained = D*np.sqrt(np.sum((q0.T@q0)*(b0.T@b0)))
    extra = D*np.sum(np.linalg.norm(b0,axis=0)*np.linalg.norm(q0-P@(P.T@q0),axis=0))
    # ||wp P^T+B kb^T|| via a small left-right factorization.
    rl = np.linalg.qr(np.column_stack((wf,B)),mode='r')
    rr = np.linalg.qr(np.column_stack((P,kb)),mode='r')
    proj_op = np.linalg.norm(rl@rr.T,ord=2)
    return dict(pre=pre,w=w,P=P,B=B,wp=wf,kb=kb,trained=trained,extra=extra,
                proj_op=proj_op,readout_bound=bound,predictions=predictions,
                adjoint=adj,orth=orth,forward_pivot=min(forward.pivots),
                backward_pivot=min(backward.pivots))


def row_change(radii,M,G,qnorm,bnorm,tails):
    radius = np.asarray(radii).reshape(-1,1)
    qt = np.minimum(1.,qnorm+radius)
    H = np.sqrt(G)*M
    db = radius*(1+G*M+G*qt)
    mats = np.zeros((len(radius),3,3,3))
    mats[:,:,0,0] = H*H+CLIP*L
    mats[:,:,0,1] = mats[:,:,1,0] = G*M*qt+bnorm+db
    mats[:,:,1,1] = G*qt**2
    mats[:,:,0,2] = mats[:,:,2,0] = M
    mats[:,:,1,2] = mats[:,:,2,1] = qt
    row = np.linalg.eigvalsh(mats)[..., -1]*radius+tails
    row[radius[:,0]==0]=0
    return row,np.linalg.norm(row,axis=1)


def ball(S,low,residual,distance,bounds):
    var = bounds(RADII)[1]
    rate = min(low,2/D-S*S)-var*(2*S+var)
    E = residual+(S+bounds([distance])[1][0])*distance
    capacity = np.maximum(0.,RADII-distance)*np.maximum(0.,rate)/(S+var)
    idx = np.argmax(capacity)
    return dict(E=E,cap=capacity[idx],R=RADII[idx],alpha=rate[idx],
                ratio=E/capacity[idx] if capacity[idx]>0 else None)


def calculate(power,stored):
    src = replay(power)
    pre,w,P,B,wp,kb = [src[k] for k in ('pre','w','P','B','wp','kb')]
    n = len(w)
    old_error = None
    if n == 32768:
        old = json.loads(stored.read_text())
        old_error = np.max(np.abs(np.array(src['predictions'])-np.array([r['F'] for r in old['nodes']])))
        if old_error>1e-9:
            raise ArithmeticError('Step-24 Gaussian prefix disagrees with stored predictions')
    left = right = np.empty((n,0))
    singular = np.empty(0)
    sup = src['readout_bound']
    grad_sum = output_sum = eta = 0.
    stopped = None
    rows = []
    for i in range(73):
        q = np.tanh(pre)
        h = wp@(P.T@q)+B@(kb.T@q)+(left*singular)@(right.T@q)
        v = np.tanh(h)
        f = v.T@w/n
        r = Y-f
        b = w[:,None]*(1-v*v)
        u = P@(wp.T@b)+kb@(B.T@b)+(right*singular)@(left.T@b)
        c = (1-q*q)*u
        gram = v.T@v/n + (b.T@b/n)*(q.T@q/n)+(c.T@c/n)*(X.T@X)
        lam = np.linalg.eigvalsh(gram)
        if not np.isfinite(lam).all() or lam[0]<-1e-10:
            raise ArithmeticError('Invalid projected tangent')
        if i==0 and np.max(np.abs(f-src['predictions'][-1]))>1e-9:
            raise ArithmeticError('Prefix endpoint reconstruction failed')
        rnorm = np.linalg.norm(r)
        S = np.sqrt(lam[-1])
        qnorm,bnorm = col_rms(q),col_rms(b)
        qtail = col_rms(q-P@(P.T@q))
        btail = col_rms(b-B@(B.T@b))
        utail = col_rms(np.maximum(np.abs(u)-CLIP,0.))
        M = 6+src['trained']+(singular[0] if singular.size else 0.)
        G = L*sup
        dh = 6*qtail+src['extra']*qnorm
        db = G*dh
        du = M*db+6*btail+src['extra']*bnorm
        jrow = np.sqrt(dh**2+(qnorm*db)**2+du**2)
        ferr = 6*qtail*btail+src['extra']*qnorm*bnorm+.5*G*dh**2
        tangent_error = np.linalg.norm(jrow)
        S_up = S+tangent_error
        low = max(0.,np.sqrt(lam[0])-tangent_error)**2
        bounds = lambda t: row_change(t,M,G,qnorm,bnorm+db,utail+du)
        local = ball(S_up,low,rnorm+np.linalg.norm(ferr),0.,bounds)
        # A second budget concerns continuing the separate projected model at this state.
        Mp = src['proj_op']+(singular[0] if singular.size else 0.)
        projected = ball(S,lam[0],rnorm,0.,lambda t:row_change(t,Mp,G,qnorm,bnorm,utail))
        true = ball(S_up,low,rnorm+np.linalg.norm(ferr),eta,bounds) if stopped is None else None
        optimistic = (rnorm+S_up*grad_sum)/local['cap'] if local['cap']>0 else None
        rows.append(dict(i=i,F=f.tolist(),rnorm=rnorm,lam=lam.tolist(),singular_upper=S_up,
                         singular_lower=np.sqrt(low),qtail=qtail.tolist(),btail=btail.tolist(),
                         clip_tail=utail.tolist(),ferr=np.linalg.norm(ferr),jacobian_error=tangent_error,
                         sum_gradient=grad_sum,sum_output=output_sum,optimistic=optimistic,
                         rank=singular.size,projected=projected,lifted_zero_distance=local,true=true,
                         distance=eta if stopped is None else None))
        if i==72:
            break
        ul,rl = np.linalg.qr(np.column_stack((left*singular,D*b*r/np.sqrt(n))))
        ur,rr = np.linalg.qr(np.column_stack((right,q/np.sqrt(n))))
        uc,sc,vc = svd(rl@rr.T,full_matrices=False,check_finite=False)
        keep = sc>=CUT
        grad = D*np.abs(r)@jrow
        out = D*S_up*np.linalg.norm(ferr)
        if stopped is None:
            by_row,delta = bounds([eta])
            eta = (max(1.,abs(1-D*S_up**2))*eta + D*(np.abs(r)+ferr)@by_row[0]
                   + D*delta[0]*(2*S_up+delta[0])*eta + grad+out+np.linalg.norm(sc[~keep]))
            if eta>.01:
                stopped=dict(i=i+1,distance=eta)
        grad_sum += grad
        output_sum += out
        w += D*v@r
        pre += D*((c*r)@(X.T@X))
        sup += D*np.linalg.norm(r,ord=1)
        left,right,singular = ul@uc[:,keep],ur@vc[keep,:].T,sc[keep]
    return dict(n=n,seed_pair=[SEED,SEED+1],K=K,d=D,source=src['predictions'],
                lower_rank=P.shape[1],upper_rank=B.shape[1],stored_prefix_error=old_error,
                adjoint=src['adjoint'],orthogonality=src['orth'],forward_pivot=src['forward_pivot'],
                backward_pivot=src['backward_pivot'],started_readout_bound=src['readout_bound'],
                trained_middle_bound=src['trained'],projection_norm=src['proj_op'],
                learned_projection_leak=src['extra'],stopped=stopped,rows=rows)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=False)
    stored=Path(__file__).resolve().parents[2]/'data/generated/coarse-euler-response-geometry/one-percent-a/points32768.json'
    for p in (13,15):
        result=calculate(p,stored)
        (args.output/f'points{2**p}.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
        print(result['n'],result['rows'][-1]['rnorm'],result['rows'][-1]['lam'],result['stopped'],flush=True)
    files=('prefix_population.py','tp_history.py','suffix.py','experiment.py')
    (args.output/'provenance.json').write_text(json.dumps(dict(
        sha256={f:hashlib.sha256(Path(__file__).with_name(f).read_bytes()).hexdigest() for f in files},
        numpy=np.__version__,scipy=scipy.__version__,python=platform.python_version(),
        openblas_threads=os.environ.get('OPENBLAS_NUM_THREADS')),indent=2)+'\n')


if __name__=='__main__':
    main()
