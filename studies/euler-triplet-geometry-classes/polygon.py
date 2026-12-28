"""Test the odd-harmonic cancellation predicted by the transitive-orbit proof."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite import hermgauss


def initial_variance(m, order):
    nodes, weights=hermgauss(order)
    z=nodes*np.sqrt(2)
    outer=np.outer(weights,weights)/np.pi
    pair=np.cos(2*np.pi*np.arange(m)/m)
    def covariance(var,corr):
        corr=np.clip(corr,-1.,1.)
        a=np.sqrt(var)*z[:,None]
        b=corr*a+np.sqrt(var*(1-corr*corr))*z[None,:]
        return np.sum(outer*np.tanh(a)*np.tanh(b))
    lower=np.array([covariance(1.,c) for c in pair])
    return np.mean([covariance(lower[0],v/lower[0]) for v in lower])


def run(m, seed):
    rng=np.random.default_rng(seed)
    angles=2*np.pi*np.arange(m)/m
    x=np.array([np.cos(angles),np.sin(angles)])
    n=384
    a=rng.normal(size=(n,2))
    w=rng.normal(size=(n,n))/np.sqrt(n)
    c=np.zeros(n)
    h=.04
    first=None
    for k in range(601):
        u=np.tanh(a@x)
        v=np.tanh(w@u)
        f=c@v/n
        residual=1-f
        loss=np.mean(residual**2)
        if k==0:
            signal=np.mean(v.mean(axis=1)**2)
        if first is None and loss<=.01:
            first=k*h
        if k==600:
            break
        b=(c[:,None]*(1-v*v))*residual
        da=((w.T@b)*(1-u*u))@x.T
        w+=(2*h/(n*m))*(b@u.T)
        a+=(2*h/m)*da
        c+=(2*h/m)*(v@residual)
    return dict(m=m,width=n,seed=seed,initial_signal=signal,time=h*k,first=first,loss=loss)


if __name__=='__main__':
    p=Path(sys.argv[1])
    p.mkdir(parents=True,exist_ok=False)
    rows=[run(m,seed) for m in (3,5,9) for seed in (31415,92653)]
    init={m:[initial_variance(m,order) for order in (48,96)] for m in (3,5,9)}
    result=dict(runs=rows,initial=init,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (p/'geometry.json').write_text(json.dumps(result,indent=2)+'\n')
    print(init,[(s['m'],s['first'],s['loss']) for s in rows])
