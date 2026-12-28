"""Outward Gaussian smoothing bound for the specified binary-rational upper row model."""
import json
import sys
from decimal import Decimal as N, ROUND_CEILING, getcontext
from pathlib import Path

import numpy as np

getcontext().prec=50
getcontext().rounding=ROUND_CEILING
L=N('.77')
D=N('.15')
ZERO=N(0)


def dsum(values):
    return sum(values,ZERO)


def root(x):
    return x.sqrt().next_plus() if x else ZERO


def bound(data,rank,discarded_norms=None):
    q, m, rs=data['factor'],data['upper'],data['residuals']
    w=dw=lapw=ZERO
    db,lapb=[],[]
    for k in range(25):
        j=3*k
        a,h=[],[]
        for t in range(j,j+3):
            size = (root(dsum(N.from_float(abs(x))**2 for x in q[rank:,t]))
                    if discarded_norms is None else discarded_norms[t])
            a.append(size+
                     dsum(N.from_float(abs(m[i,t]))*db[i] for i in range(j)))
            h.append(dsum(N.from_float(abs(m[i,t]))*lapb[i] for i in range(j)))
        v=[L*x*x+l for x,l in zip(a,h)]
        if k==24:
            break
        if k==23:
            pa,pl=a,v
        r=[N.from_float(abs(x)) for x in rs[k]]
        db.extend(t*(dw+w*L*x) for t,x in zip(r,a))
        lapb.extend(t*(lapw+2*dw*L*x+w*(2*x*x+L*l)) for t,x,l in zip(r,a,h))
        dw+=D*dsum(t*x for t,x in zip(r,a))
        lapw+=D*dsum(t*l for t,l in zip(r,v))
        w+=D*dsum(r)
    return root(dsum((la+lh+2*b*x)**2 for b,la in zip(pa,pl) for x,lh in zip(a,v)))/2


if __name__=='__main__':
    out=Path(sys.argv[1])
    result={}
    for power in (12,13):
        with np.load(out.parent/f'run{power}.npz') as f:
            data=dict(f)
        result[power]={r:str(bound(data,r)) for r in range(0,76,3)}
    with out.open('x') as f:
        json.dump(result,f,indent=2)
    for power,rows in result.items():
        print(power, [(r,float(val)) for r,val in rows.items() if .00000001<float(val)<100])
