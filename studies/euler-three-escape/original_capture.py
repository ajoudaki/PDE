"""Evaluate the width-independent Jacobian perturbation certificate at canonical checkpoints."""
import csv
import sys
import numpy as np
from original_probe import GRAM, ROOT, X, Y


def certificate(r, H, U, b, c, a, w, W, W0, w_bound, eta):
    n = len(w)
    first = c*(1-np.tanh(a)**2)
    tangent = (U.T @ U/n + (b.T @ b/n)*(H.T @ H/n) + GRAM*(first.T @ first/n))
    low, _, high = np.linalg.eigvalsh(tangent)
    sigma, top = np.sqrt(max(0.,low)), np.sqrt(max(0.,high))
    norm = np.linalg.norm(r)
    B = 8 + np.linalg.norm(W-W0,'fro')
    w_rms = np.linalg.norm(w)/np.sqrt(n)
    c16 = np.mean(abs(c)**16,axis=0)**(1/16)
    b_rms = np.sqrt(np.mean(b**2,axis=0))
    result = dict(low=low,high=high,W_bound=B,w_bound=w_bound,c16=max(c16),radius=0.,ratio=0.)
    if sigma <= 0 or eta*high >= 2 or norm == 0:
        return result
    for factor in (1.1,1.25,1.5,2,3,4,8):
        R = factor*2*norm/(sigma*(2-eta*high))
        dz = (1+B)*R
        db = R+w_bound*dz
        dc = R*(w_rms+R) + B*db
        derivative_error = np.sqrt(np.sum(dz**2+(db+b_rms*R)**2+(dc+c16*R**(7/8))**2))
        margin = sigma-derivative_error
        if margin <= 0:
            continue
        dissipation = 2-4*derivative_error/margin-eta*(top+derivative_error)**2
        ratio = R*dissipation*margin/(2*norm)
        if ratio > result['ratio']:
            result.update(radius=R,ratio=ratio)
    return result


def search(n,seed,refine,s,witness=None):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(n,2)) @ X
    W0 = rng.normal(size=(n,n))/np.sqrt(n)
    assert np.linalg.norm(W0,2) < 8
    W = W0.copy()
    w = np.zeros(n)
    h = .03/((1+s)*refine)
    eta = 2*h/3
    w_bound = 0.
    y = s*Y
    tick = max(1,round(1/h))
    end = round(64/h)
    for k in range(end+1):
        H = np.tanh(a)
        U = np.tanh(W @ H)
        r = y-w @ U/n
        b = w[:,None]*(1-U**2)
        c = W.T @ b
        if k%tick==0 or k==end:
            result = certificate(r,H,U,b,c,a,w,W,W0,w_bound,eta)
            if result['ratio']>1 and witness is not None:
                # Store actual parameters: the exact input-3 preactivation is recovered from A.
                np.savez_compressed(witness,A=a[:,:2],W=W,w=w,R=result['radius'],k=k)
            yield dict(n=n,seed=seed,refine=refine,s=s,h=h,k=k,t=k*h,
                       rel=(r@r)/(y@y),**result)
            if result['ratio']>1:
                return
        w_bound += eta*np.sum(abs(r))
        w += eta*(U@r)
        W += (eta/n*(b*r)) @ H.T
        a += eta*((c*(1-H**2))*r) @ GRAM


if __name__ == '__main__':
    n,seed,refine=map(int,sys.argv[1:4])
    folder=ROOT/sys.argv[4]
    folder.mkdir(parents=True,exist_ok=True)
    with (folder/f'{n}-{seed}-{refine}.csv').open('x') as out:
        writer=None
        for s in (1,4,16,64):
            for result in search(n,seed,refine,s):
                if writer is None:
                    writer=csv.DictWriter(out,fieldnames=list(result))
                    writer.writeheader()
                writer.writerow(result)
