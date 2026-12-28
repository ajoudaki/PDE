"""Exact signed second variation at the zero row of each frozen upper trajectory."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np
import sympy as sp


def calculate(base, power):
    with np.load(base/f'run{power}.npz') as source:
        coeff=source['upper']
        residuals=source['residuals']
        full=source['factor']
    basis=sp.Matrix(json.loads((base/f'project{power}.json').read_text())['basis'])
    witness=json.loads((base.parent/'entry-adjoint-zero.json').read_text())['ten_thousandths']
    target=(1,1,1)
    # h'=noise'+sum_i w'_i r_i upper_i, since at the origin w_i=v_i=0.
    # Work in coordinates of the 75 Gaussian columns, then project only once.
    unit=sp.eye(75)
    d=sp.Rational(3,20)
    dw=sp.zeros(75,1)
    old_w=[]
    derivatives=[]
    for k in range(25):
        j=3*k
        block=unit[:,j:j+3].copy()
        for i in range(k):
            r=residuals[i]
            coeffs=[sum(F.from_float(float(r[t]))*F.from_float(float(coeff[3*i+t,j+b])) for t in range(3)) for b in range(3)]
            block+=old_w[i]*sp.Matrix([coeffs])
        derivatives.append(block)
        old_w.append(dw)
        dw=dw+d*block*sp.Matrix([F.from_float(float(x)) for x in residuals[k]])
    factor=sp.Matrix([[F.from_float(float(x)) for x in row] for row in full])
    jac=factor*sp.Matrix.hstack(*derivatives)
    # Low-rank removal from the exact inner product of gradients. Only 24x3 blocks are needed.
    anchor=jac[:,72:75]
    projected=basis.T*jac
    precision=(basis.T*basis).inv()
    z=anchor.copy()
    pz=projected[:,72:75]
    directional_norm_sq=sp.Rational(0)
    entry=None
    for k in reversed(range(24)):
        sl=slice(3*k,3*k+3)
        block=jac[:,sl].T*z-projected[:,sl].T*precision*pz
        if k==23:
            entry=block[0,0]
        val=block*sp.Matrix(target)
        directional_norm_sq+=val.dot(val)/3
        c=sp.Matrix(witness[k])/10000
        z-=d*jac[:,sl]*c
        pz-=d*projected[:,sl]*c
    assert entry>sp.Rational(144,10000)
    def interval(x, digits=8):
        scale=10**digits
        n=int(sp.floor(x*scale))
        return [n/scale,(n+1)/scale]
    return dict(terminal_first_entry=interval(entry),
                stack_test_vector=target,stack_squared_norm_lower_interval=interval(directional_norm_sq),
                stack_passes_obstruction=bool(directional_norm_sq>sp.Rational(71,1000)**2))


if __name__=='__main__':
    out=Path(sys.argv[1]); power=int(sys.argv[2])
    result=calculate(out.parent,power)
    with out.open('x') as stream:
        json.dump(result,stream,indent=2)
    print(result)
