"""Hostile per-step test of a cone about the moving least-eigenvalue line."""
import sys
import csv
import numpy as np
from original_probe import GRAM, ROOT, X, Y


def evaluate(n, seed, refine, s):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(n,2)) @ X
    W = rng.normal(size=(n,n))/np.sqrt(n)
    w = np.zeros(n)
    h = .03/((1+s)*refine)
    eta = 2*h/3
    y = s*Y
    kappa = .25
    previous = None
    tested = failed = outside = 0
    without_rotation = without_defect = no_fast_gap = 0
    lowest = np.inf
    last_fail = largest_cone = 0.
    envelope = None
    largest_envelope = 0.
    alignment_floor = dissipation_floor = np.inf
    for k in range(round(48/h)+1):
        H = np.tanh(a)
        U = np.tanh(W@H)
        r = y-w@U/n
        norm = np.linalg.norm(r)
        relative = (r@r)/(y@y)
        b = w[:,None]*(1-U*U)
        c = (W.T@b)*(1-H*H)
        if previous is not None or relative <= .001:
            K = U.T@U/n+(H.T@H/n)*(b.T@b/n)+GRAM*(c.T@c/n)
            eig, basis = np.linalg.eigh(K)
            slow = basis[:,0]
            denom = abs(slow@r)
            opening = np.linalg.norm(r-slow*(slow@r))/denom if denom else np.inf
            largest_cone = max(largest_cone,opening)
            outside += int(opening>kappa)
            if envelope is None:
                envelope = opening
            if previous is not None:
                old, e, lam, r_pre, rel_pre = previous
                cosine = abs(e@slow)
                turn = np.linalg.norm(np.cross(e,slow))/cosine if cosine else np.inf
                defect = np.linalg.norm(r-r_pre+eta*(old@r_pre))/np.linalg.norm(r_pre)
                err = defect*np.sqrt(1+kappa*kappa)
                slow_gain = abs(1-eta*lam[0])
                fast_gain = np.max(abs(1-eta*lam[1:]))
                if np.isfinite(envelope):
                    cumulative_error = defect*np.hypot(1.,envelope)
                    axis_lower = slow_gain-cumulative_error
                    transverse = ((envelope*fast_gain+cumulative_error)/axis_lower
                                  if axis_lower>0 else np.inf)
                    envelope = ((transverse+turn)/(1-transverse*turn)
                                if transverse*turn<1 else np.inf)
                    largest_envelope = max(largest_envelope,envelope,opening)
                # Old-axis numerator and denominator are then rotated to the next axis.
                clear = (slow_gain-err)*(kappa-turn)-(kappa*fast_gain+err)*(1+kappa*turn)
                good = turn<kappa and slow_gain>err and clear>=0
                if not good:
                    failed += 1
                    last_fail = rel_pre
                    without_rotation += int((slow_gain-err)*kappa < kappa*fast_gain+err)
                    without_defect += int(turn>=kappa or slow_gain*(kappa-turn)<kappa*fast_gain*(1+kappa*turn))
                    no_fast_gap += int(slow_gain<=fast_gain)
                tested += 1
                lowest = min(lowest,clear)
                dissipation = ((r_pre-r)@(r_pre+r))/(eta*(r_pre@old@r_pre))
                dissipation_floor = min(dissipation_floor,dissipation)
            if np.isfinite(envelope):
                longitudinal = abs(slow@y)
                transverse = np.sqrt(max(0.,y@y-longitudinal**2))
                bound = (longitudinal-envelope*transverse)/np.hypot(1.,envelope)-norm
                alignment_floor = min(alignment_floor,bound/s)
            else:
                alignment_floor = -np.inf
            if relative <= 1e-10:
                return dict(s=s,n=n,seed=seed,refine=refine,steps=tested,failures=failed,
                            outside_nodes=outside,last_failure_rel=last_fail,
                            worst_clearance=lowest,largest_tangent=largest_cone,
                            largest_propagated_bound=largest_envelope,
                            scaled_alignment_floor=alignment_floor,min_dissipation_ratio=dissipation_floor,
                            fails_even_without_rotation=without_rotation,
                            fails_even_without_defect=without_defect,no_fast_gap=no_fast_gap)
            previous = K,slow,eig,r,relative
        w += eta*(U@r)
        W += (eta/n*(b*r)) @ H.T
        a += eta*(c*r) @ GRAM
    raise RuntimeError('Did not complete monitoring interval')


if __name__=='__main__':
    n,seed,refine=map(int,sys.argv[1:4])
    folder=ROOT/sys.argv[4]
    folder.mkdir(exist_ok=True)
    scales = map(int,sys.argv[5:]) if len(sys.argv)>5 else (1,4,16,64)
    rows=[evaluate(n,seed,refine,s) for s in scales]
    with (folder/f'{n}-{seed}-{refine}.csv').open('x') as out:
        writer=csv.DictWriter(out,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
