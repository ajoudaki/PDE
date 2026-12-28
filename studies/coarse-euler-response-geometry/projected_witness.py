"""Paired whole-history test of the six terminal derivative directions, with fixed coefficients."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from correlated_fields import D, STEP
from field_heat import N, bound, root
from rotated_block import active_basis
from tp_history import gaussian_points


def exact_complement(basis, factor):
    # Exact projection onto the span of six columns rounded to millionths.
    integer_basis = np.rint(1e6*basis).astype(np.int64)
    gram = (integer_basis.T@integer_basis).tolist()
    k=len(gram)
    aug=[[F(x) for x in row]+[F(i==j) for j in range(k)] for i,row in enumerate(gram)]
    for i in range(k):
        pivot=aug[i][i]
        if pivot<=0:
            raise ValueError("Expected a positive-definite Gram")
        aug[i]=[x/pivot for x in aug[i]]
        for j in range(k):
            if i!=j:
                scale=aug[j][i]
                aug[j]=[x-scale*y for x,y in zip(aug[j],aug[i])]
    inv=[row[k:] for row in aug]
    sizes=[]
    for col in factor.T:
        xs=list(map(F.from_float,col))
        rhs=[sum(int(z)*x for z,x in zip(row,xs)) for row in integer_basis.T]
        sq=sum(x*x for x in xs)-sum(r*s*inv[i][j] for i,r in enumerate(rhs) for j,s in enumerate(rhs))
        assert sq>=0
        sizes.append(root(N(sq.numerator)/N(sq.denominator)))
    return integer_basis,sizes


def signed(points, data, coefficients):
    factor, upper, rs=(data[k] for k in ('factor','upper','residuals'))
    noise=points@factor
    n=len(points)
    history=np.empty((n,D),order='F')
    top=np.empty_like(history,order='F')
    w=np.zeros(n)
    for k,r in enumerate(rs):
        j=3*k
        sl=slice(j,j+3)
        v=np.tanh(noise[:,sl]+history[:,:j]@upper[:j,sl])
        top[:,sl]=v
        if k==24:
            break
        history[:,sl]=w[:,None]*(1-v*v)*r
        w+=STEP*(v@r)
    terminal=v.copy()
    f=v.T@w/n
    blocks=[]
    for k in reversed(range(24)):
        v=top[:,3*k:3*k+3]
        blocks.append(v.T@terminal/n-coefficients[k])
        terminal-=STEP*(v@coefficients[k])
    return np.vstack(blocks[::-1]),f


def op(x):
    return np.linalg.norm(x,ord=2)


def run(out,power,calibration,seeds):
    with np.load(out.parent/f'run{power}.npz') as archive:
        data=dict(archive)
    digits=json.loads((out.parent.parent/'entry-adjoint-zero.json').read_text())['ten_thousandths']
    c=np.array(digits)/10000
    vec,_=active_basis(data,calibration)
    integer_basis,sizes=exact_complement(vec[:,:6],data['factor'])
    q=np.linalg.qr(integer_basis.astype(float))[0]
    laplace=bound(data,None,discarded_norms=sizes)
    results=[]
    for seed in seeds:
        pts=gaussian_points(15,D,seed)
        d,f=signed(pts,data,c)
        dc,fc=signed((pts@q)@q.T,data,c)
        results.append(dict(seed=seed,full_norm=op(d),six_norm=op(dc),signed_stack_difference=op(d-dc),
                            last_difference=op(d[-3:]-dc[-3:]),full_prediction=f.tolist(),six_prediction=fc.tolist(),
                            prediction_difference=op(f-fc)))
    with out.open('x') as stream:
        json.dump(dict(results=results,final_block_heat_bound=str(laplace),basis=integer_basis.tolist()),stream,indent=2)
    print(results,str(laplace))


if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),list(map(int,sys.argv[4:])))
