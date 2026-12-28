"""Fixed low-degree Gaussian witnesses along actual, unmodified triplet training."""
import argparse
import csv
from itertools import combinations_with_replacement

import numpy as np
from scipy.linalg.blas import dgemm
from original_probe import ROOT, X, Y


def basis(arr):
    u,s,_=np.linalg.svd(arr,full_matrices=False)
    return np.asfortranarray(u[:,s>1e-11*s[0]])


def cubic(roots):
    z=basis(roots)*np.sqrt(len(roots))
    columns=[z]
    for i,j,k in combinations_with_replacement(range(z.shape[1]),3):
        columns.append((z[:,i]*z[:,j]*z[:,k])[:,None])
    return basis(np.column_stack(columns))


def evaluate(n,seed,h):
    rng=np.random.default_rng(seed)
    A=rng.normal(size=(n,2))
    W=np.asfortranarray(rng.normal(size=(n,n))/np.sqrt(n)); w=np.zeros(n)
    groups={}
    eta=2*h/3
    for k in range(round(18/h)+1):
        H=np.tanh(A@X)
        Z=dgemm(1.,W,H); V=np.tanh(Z)
        r=Y-w@V/n; b=w[:,None]*(1-V**2)
        if k==0:
            B0=(V@Y)[:,None]*(1-V**2)
            back=dgemm(1.,W,B0,trans_a=True)
            lower0=basis(H)
            gamma=back-lower0@(lower0.T@back)
            lo=np.column_stack((A,gamma))
            groups['linear']=[basis(lo),basis(Z)]
            groups['cubic']=[cubic(lo),cubic(Z)]
            stats={name:[np.inf,0.] for name in ('linear','cubic','cubic_anchor')}
        if k==round(2.4/h):
            lo,up=groups['cubic']
            groups['cubic_anchor']=[basis(np.column_stack((lo,H))),
                                    basis(np.column_stack((up,V,b)))]
        if k*h>=4:
            for name,(lo,up) in groups.items():
                projV=up.T@V
                projH=lo.T@H
                projB=up.T@b
                G=projV.T@projV/n
                U=G+(projH.T@projH/n)*(projB.T@projB/n)
                lmin=np.linalg.eigvalsh(U)[0]
                stats[name][0]=min(stats[name][0],lmin)
                if k<round(18/h):
                    stats[name][1]+=h*lmin
                else:
                    v=np.linalg.eigvalsh(G)[0]; area=stats[name][1]
                    yield dict(n=n,seed=seed,h=h,bank=name,dim_lower=lo.shape[1],
                               dim_upper=up.shape[1],min_U=stats[name][0],area=area,
                               read18=v,score=v/(np.sqrt(50)*np.exp(-2*area/3)*np.sqrt(3+2*26**2)))
        if k==round(18/h):
            break
        c=dgemm(1.,W,b,trans_a=True)
        A+=eta*((c*(1-H**2)*r)@X.T)
        W=dgemm(eta/n,b*r,H,trans_b=True,beta=1.,c=W,overwrite_c=True)
        w+=eta*(V@r)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('out');p.add_argument('n',type=int)
    p.add_argument('seed',type=int);p.add_argument('h',type=float)
    a=p.parse_args()
    with (ROOT/a.out/f'witness-{a.n}-{a.seed}-{a.h}.csv').open('x') as out:
        wr=None
        for row in evaluate(a.n,a.seed,a.h):
            if wr is None: wr=csv.DictWriter(out,fieldnames=list(row));wr.writeheader()
            wr.writerow(row)
