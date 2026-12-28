"""Exact dense simultaneous training on the original triplet. Unhalved mean square loss."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.linalg.blas import dgemm
from original_probe import GRAM, ROOT, X, Y
from original_capture import certificate as old_certificate


def simulate(n, seed, h, horizon):
    rng = np.random.default_rng(seed)
    z1 = rng.normal(size=(n, 2)) @ X
    W0 = np.asfortranarray(rng.normal(size=(n, n)) / np.sqrt(n))
    W = W0.copy(order="F")
    w = np.zeros(n)
    eta = 2*h/3
    bound_w = 0.
    window_min = np.inf
    unit = Y / np.linalg.norm(Y)
    report_stride = max(1, round(.12/h))
    for k in range(round(horizon/h)+1):
        H = np.tanh(z1)
        Z = dgemm(1., W, H)
        V = np.tanh(Z)
        f = w @ V / n
        r = Y-f
        backward = w[:, None]*(1-V**2)
        c = dgemm(1., W, backward, trans_a=True)
        first = c*(1-H**2)
        if k == 0:
            V0 = V.copy()
            G0 = V.T @ V/n
            eig, basis = np.linalg.eigh(G0)
        G = V.T @ V / n
        middle = (backward.T @ backward / n)*(H.T @ H / n)
        upper_min = np.linalg.eigvalsh(G+middle)[0]
        if k*h >= 4:
            window_min = min(window_min, upper_min)
        if k % report_stride == 0 or k < 3:
            lower = (first.T @ first / n)*GRAM
            full = G+middle+lower
            mu2 = np.linalg.eigvalsh(G)[0]
            norm = np.linalg.norm(r)
            drift = np.linalg.norm(W-W0, 'fro')
            B = 8+drift
            limit = mu2/(2*np.sqrt(3+2*B**2))
            cross = V0.T @ V / n
            fixed_witness = cross.T @ np.linalg.solve(G0, cross)
            frozen = np.sum(((1-eta*eig)**k*(basis.T @ Y))**2)/50
            old = old_certificate(r,H,V,backward,c,z1,w,W,W0,bound_w,eta)
            null_score = 1/(unit @ np.linalg.solve(G,unit))
            yield dict(n=n,seed=seed,h=h,k=k,time=h*k,rel=norm**2/50,frozen=frozen,
                       f1=f[0],f2=f[1],f3=f[2],residual=norm,cos=r@unit/norm,
                       read_min=mu2,read_target=unit@G@unit,read_null=null_score,
                       initspan=np.linalg.eigvalsh(fixed_witness)[0],
                       middle_target=unit@middle@unit,lower_target=unit@lower@unit,
                       full_min=np.linalg.eigvalsh(full)[0],full_max=np.linalg.eigvalsh(full)[-1],
                       drift=drift,bound_w=bound_w,Q16=old['c16'],limit=limit,
                       margin=limit-norm,old_ratio=old['ratio'],upper_min=upper_min,window_min=window_min)
        w += eta*(V @ r)
        W = dgemm(eta/n, backward*r, H, beta=1., c=W, trans_b=True, overwrite_c=True)
        z1 += eta*((first*r) @ GRAM)
        bound_w += eta*np.sum(abs(r))


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder'); p.add_argument('n',type=int); p.add_argument('seed',type=int)
    p.add_argument('h',type=float); p.add_argument('--horizon',type=float,default=18.)
    args=p.parse_args()
    file=ROOT/args.folder / f'{args.n}-{args.seed}-{args.h}.csv'
    with file.open('x') as out:
        writer=None
        for row in simulate(args.n,args.seed,args.h,args.horizon):
            if writer is None:
                writer=csv.DictWriter(out,fieldnames=list(row))
                writer.writeheader()
            writer.writerow(row)
