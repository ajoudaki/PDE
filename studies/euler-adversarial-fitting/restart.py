"""Matched continuations from exactly the same trained state."""
import sys
from pathlib import Path
import numpy as np
from search import digest, write

X = np.linalg.cholesky([[1,.04,.06],[.04,1,.08],[.06,.08,1]]).T


def step(state, y, h):
    a, middle, w = state
    u = a@X
    q = np.tanh(u)
    z = middle@q
    v = np.tanh(z)
    r = y - w@v/len(w)
    loss = r@r/(y@y)
    dist = max(np.mean((v[:,i]-v[:,j])**2)**.5 for i,j in ((0,1),(0,2),(1,2)))
    if h:
        g2 = np.exp(-abs(z)); g2 = (2*g2/(1+g2*g2))**2
        g1 = np.exp(-abs(u)); g1 = (2*g1/(1+g1*g1))**2
        back = (w[:,None]*r)*g2
        da=(2*h/3)*((middle.T@back)*g1)@X.T
        dm=(2*h/(3*len(w)))*back@q.T
        dw=(2*h/3)*v@r
        a+=da
        middle+=dm
        w+=dw
    return loss, dist


def run():
    rows = []
    for s in (32,128):
        y = s*np.array([.5,1.,1.5])
        for width in (160,384):
            for seed in (701,907):
                rng = np.random.default_rng(seed)
                saved = (rng.normal(size=(width,3)),rng.normal(size=(width,width))/np.sqrt(width),np.zeros(width))
                for _ in range(3):
                    step(saved,y,.5)
                for h in (.5,.125,.25/s):
                    state=tuple(arr.copy() for arr in saved)
                    first=None; log=[]
                    for k in range(round(8/h)+1):
                        loss,gap=step(state,y,0. if k==round(8/h) else h)
                        if loss<=.01 and first is None: first=k*h
                        if k in {0,round(.5/h),round(2.5/h),round(6.5/h),round(8/h)}:
                            log.append(dict(elapsed=k*h,loss=loss,disagreement=gap))
                    rows.append(dict(scale=s,width=width,seed=seed,h=h,first=first,log=log))
    return rows

if __name__=='__main__':
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=False)
    write(out/'restart.json',run())
    write(out/'manifest.json',dict(source=digest(__file__),results=digest(out/'restart.json'),status='complete'))
