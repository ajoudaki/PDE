"""Falsify the long-plateau hypothesis by decreasing the step at fixed labels."""
import json
import sys
from pathlib import Path
import numpy as np
from search import digest, write


def run(scale, h, width, seed, end):
    geometry = np.array([[1,.04,.06],[.04,1,.08],[.06,.08,1]])
    x = np.linalg.cholesky(geometry).T
    y = scale*np.array([.5,1.,1.5])
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(width,3))
    middle = rng.normal(size=(width,width))/np.sqrt(width)
    w = np.zeros(width)
    times = set(range(5)) | {int(np.ceil(t/h)) for t in (1,2,4,8,20,40) if t <= end}
    first = None
    rows = []
    for k in range(max(times)+1):
        ax = a @ x
        q = np.tanh(ax)
        z = middle @ q
        v = np.tanh(z)
        predictions = w @ v/width
        r = y-predictions
        loss = r@r/(y@y)
        if loss < .01 and first is None:
            first=k*h
        if k in times:
            discrepancy=max(np.mean((v[:,i]-v[:,j])**2)**.5 for i,j in ((0,1),(0,2),(1,2)))
            rows.append(dict(k=k,time=k*h,loss=loss,output=(predictions/scale).tolist(),
                             disagreement=discrepancy,upper_saturated=float(np.mean(abs(z)>20.)),
                             lower_saturated=float(np.mean(abs(ax)>20.))))
        if k==max(times):
            break
        dz = np.exp(-abs(z)); dz = (2*dz/(1+dz*dz))**2
        dq = np.exp(-abs(ax)); dq = (2*dq/(1+dq*dq))**2
        back=(w[:,None]*r)*dz
        da=(2*h/3)*((middle.T@back)*dq)@x.T
        dm=(2*h/(3*width))*back@q.T
        dw=(2*h/3)*v@r
        a+=da
        middle+=dm
        w+=dw
    return dict(scale=scale,h=h,width=width,seed=seed,first=first,samples=rows)


if __name__=="__main__":
    out=Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=False)
    tasks=[(s,h,n,seed,40) for s in (8,32,128,512,2048) for h in (.5,.125)
           for n in (160,384) for seed in (701,907)]
    tasks += [(s,.25/s,160,seed,8) for s in (32,128) for seed in (701,907)]
    runs=[run(*t) for t in tasks]
    write(out/"saturation.json",runs)
    write(out/"manifest.json",dict(source=digest(__file__),results=digest(out/"saturation.json"),
                                   imported=digest(Path(__file__).with_name("search.py")),status="complete"))
