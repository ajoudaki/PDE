"""Paired endpoint and local refinement differences in the mobility metric."""
import csv
import sys

import numpy as np
from scipy.linalg.blas import dgemm
from original_probe import ROOT, X, Y


def fields(A,W,w):
    H=np.tanh(A@X)
    V=np.tanh(dgemm(1.,W,H))
    f=w@V/len(w)
    r=Y-f
    b=w[:,None]*(1-V**2)
    C=dgemm(1.,W,b,trans_a=True)*(1-H**2)
    left=(2/3)*b*r
    return (2/3)*(C*r)@X.T,left,H,(2/3)*(V@r),f,V


def update(A,W,w,dt,vals):
    gA,left,H,gw=vals[:4]
    A+=dt*gA
    w+=dt*gw
    return dgemm(dt/len(w),left,H,trans_b=True,beta=1.,c=W,overwrite_c=True)


def frob_diff(left,H,left2,H2):
    n=len(H)
    L=np.concatenate((left,-left2),axis=1)
    R=np.concatenate((H,H2),axis=1)
    return max(0.,np.sum((L.T@L/n)*(R.T@R/n)))


def compare(h, n=1024, seed=51):
    rng=np.random.default_rng(seed)
    A=rng.normal(size=(n,2)); W0=np.asfortranarray(rng.normal(size=(n,n))/np.sqrt(n))
    W=W0.copy(order='F'); w=np.zeros(n)
    Af=A.copy(); Wf=W.copy(order='F'); wf=w.copy()
    local_sum=0.
    for k in range(round(12/h)):
        v=fields(A,W,w)
        Ah=A+(h/2)*v[0]; wh=w+(h/2)*v[3]
        Wh=dgemm(h/(2*n),v[1],v[2],trans_b=True,beta=1.,c=W,overwrite_c=False)
        v2=fields(Ah,Wh,wh)
        local_sum+=h/2*np.sqrt(np.sum((v2[0]-v[0])**2)/n +
                                frob_diff(v2[1],v2[2],v[1],v[2])+
                                np.mean((v2[3]-v[3])**2))
        W=update(A,W,w,h,v)
        for _ in range(2):
            Wf=update(Af,Wf,wf,h/2,fields(Af,Wf,wf))
    f,V=fields(A,W,w)[-2:]
    ff,Vf=fields(Af,Wf,wf)[-2:]
    raw=np.sqrt(np.sum((A-Af)**2)/n+np.sum((W-Wf)**2)+np.mean((w-wf)**2))
    mu=np.linalg.svd(V/np.sqrt(n),compute_uv=False)[-1]
    muf=np.linalg.svd(Vf/np.sqrt(n),compute_uv=False)[-1]
    B=8+np.linalg.norm(W-W0,'fro')
    L=np.sqrt(3+2*B**2)
    w_rms=np.linalg.norm(w)/np.sqrt(n)
    # With training distance e, |f-fref| <= sqrt(3 + w_rms**2 L**2) e.
    radius=min((mu-.5)/L,(.006-np.linalg.norm(Y-f))/np.sqrt(3+w_rms**2*L**2))
    return dict(h=h,n=n,seed=seed,raw_distance=raw,prediction_distance=np.linalg.norm(ff-f),
                signed_sigma_change=muf-mu,ball_radius=radius,sum_local_norms=local_sum,
                coarse_residual=np.linalg.norm(Y-f),fine_residual=np.linalg.norm(Y-ff))


if __name__=='__main__':
    out=ROOT/sys.argv[1]/'mesh.csv'
    with out.open('x') as f:
        wr=None
        for h in (.12,.06,.03):
            row=compare(h)
            if wr is None:
                wr=csv.DictWriter(f,fieldnames=list(row));wr.writeheader()
            wr.writerow(row)
