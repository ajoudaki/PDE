"""Transitive four-input family tending to incompatible antipodes."""
import json
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite import hermgauss


def geometry(c):
    a=np.sqrt((1-c*c)/3)
    return np.array([[a,a,-a,-a],[a*np.sqrt(2),-a*np.sqrt(2),a*np.sqrt(2),-a*np.sqrt(2)],[c,-c,-c,c]])


def population_signal(x,order):
    nodes, weights=hermgauss(order)
    z=nodes*np.sqrt(2)
    weights=np.outer(weights,weights)/np.pi
    def cov(var,c):
        c=np.clip(c,-1.,1.)
        return np.sum(weights*np.tanh(np.sqrt(var)*z[:,None])
                      *np.tanh(np.sqrt(var)*(c*z[:,None]+np.sqrt(1-c*c)*z[None,:])))
    t=np.array([cov(1,c) for c in x[:,0]@x])
    return np.mean([cov(t[0],v/t[0]) for v in t])


def run(c,seed):
    x=geometry(c)
    n,m=384,x.shape[1]
    rng=np.random.default_rng(seed)
    a=rng.standard_normal((n,3))
    middle=rng.standard_normal((n,n))/np.sqrt(n)
    w=np.zeros(n)
    first=None
    for k in range(601):
        q=np.tanh(a@x)
        v=np.tanh(middle@q)
        r=1-w@v/n
        loss=np.mean(r*r)
        if k==0:
            signal=np.mean(v.mean(axis=1)**2)
        if first is None and loss<=.01:
            first=k*.04
        if k==600:
            break
        b=(w[:,None]*(1-v*v))*r
        a+=.08/m*((middle.T@b)*(1-q*q))@x.T
        middle+=.08/(m*n)*(b@q.T)
        w+=.08/m*(v@r)
    return dict(c=c,seed=seed,initial=signal,final=loss,first=first)


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(parents=True,exist_ok=False)
    data=dict(runs=[run(c,seed) for c in (.2,.04) for seed in (31415,92653)],
              init={str(c):[population_signal(geometry(c),d) for d in (48,96)] for c in (.2,.04)})
    (out/'endpoint.json').write_text(json.dumps(data,indent=2)+'\n')
    print(data)
