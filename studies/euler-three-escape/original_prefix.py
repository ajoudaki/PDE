"""Validate the predeclared original initialization prefix and all subsequent steps.

Compile original_prefix.cpp against MPFR, then run this script with the path to
the executable. The closed 48-dimensional entry boxes cover a nonempty open
set of A,W under independent nondegenerate Gaussian initialization, at w=0.
The numerical screen supplies centers, one step size and an entry time only.
"""

import argparse
import hashlib
from decimal import Decimal
from pathlib import Path
import subprocess

import numpy as np

from original_interval import (
    Interval, ZERO, ONE, TWO, average_16th_root, columns, dot, exact_float,
    self_check, spectral_bounds, sqnorm,
)

OUT = Path(__file__).resolve().parents[2] / 'data/generated/euler-three-escape/original-prefix'
N = 6


def terminal_bounds(parameters, scale):
    n = Interval(N)
    A = [[next(parameters) for _ in range(2)] for _ in range(N)]
    W = [[next(parameters) for _ in range(N)] for _ in range(N)]
    w = [next(parameters) for _ in range(N)]
    if next(parameters, None) is not None:
        raise ValueError('wrong number of propagated intervals')
    xf, yf = Interval(3)/Interval(5), Interval(4)/Interval(5)
    gram = [[ONE,ZERO,xf], [ZERO,ONE,yf], [xf,yf,ONE]]
    H = [[a.tanh(), b.tanh(), (xf*a+yf*b).tanh()] for a,b in A]
    hc = columns(H)
    uc = columns([[dot(row,h).tanh() for h in hc] for row in W])
    residual = [Interval(scale*l)-dot(w,u)/n for l,u in zip((3,4,-5),uc,strict=True)]
    bc = [[v*(ONE-t.sq()) for v,t in zip(w,u,strict=True)] for u in uc]
    cc = [[dot(col,b) for col in columns(W)] for b in bc]
    fc = [[z*(ONE-h.sq()) for z,h in zip(c,hcol,strict=True)] for c,hcol in zip(cc,hc,strict=True)]
    K = [[dot(uc[i],uc[j])/n+(dot(hc[i],hc[j])/n)*(dot(bc[i],bc[j])/n)
          +gram[i][j]*(dot(fc[i],fc[j])/n) for j in range(3)] for i in range(3)]
    low,high = spectral_bounds(K)
    return dict(residual=sqnorm(residual).sqrt(),low=low,high=high,
                B=sum((sqnorm(row) for row in W),ZERO).sqrt(),
                wmax=Interval(max(max(a.lo.copy_abs(),a.hi.copy_abs()) for a in w)),
                wrms=(sqnorm(w)/n).sqrt(),brms=[(sqnorm(col)/n).sqrt() for col in bc],
                c16=[average_16th_root(col,n) for col in cc])


def certify(bounds, radius, eta):
    sigma,top=bounds['low'].sqrt(),bounds['high'].sqrt()
    dz=(ONE+bounds['B'])*radius
    db=radius+bounds['wmax']*dz
    dc=radius*(bounds['wrms']+radius)+bounds['B']*db
    t=radius.sqrt().sqrt().sqrt()
    seven_eighths=t.sq().sq()*t.sq()*t
    error=ZERO
    for b,c in zip(bounds['brms'],bounds['c16'],strict=True):
        error+=dz.sq()+(db+b*radius).sq()+(dc+c*seven_eighths).sq()
    delta=error.sqrt()
    margin=sigma-delta
    if margin.lo<=0:
        raise ArithmeticError('Jacobian margin failed')
    c=TWO-Interval(4)*delta/margin-eta*(top+delta).sq()
    surplus=radius*c*margin-TWO*bounds['residual']
    slope=c*margin.sq()
    if min(c.lo,surplus.lo,(ONE-eta*slope).lo)<=0:
        raise ArithmeticError('tail dissipation, radius or geometric factor failed')
    return dict(radius=radius,delta=delta,margin=margin,dissipation=c,
                surplus=surplus,slope=slope,contraction=ONE-eta*slope)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('exe',type=Path)
    p.add_argument('--bits',type=int,default=1536)
    p.add_argument('--digits',type=int,default=400)
    p.add_argument('--h-digits',type=int,default=400)
    args=p.parse_args()
    self_check()
    src=OUT/'screen.npz'
    with np.load(src,allow_pickle=False) as f:
        A0,W0=f['A0'],f['W0']
        k,hden,s=int(f['k']),int(f['hden']),int(f['s'])
        radius=exact_float(f['R'].item())
    if A0.shape!=(N,2) or W0.shape!=(N,N) or A0.dtype!=np.float64 or W0.dtype!=np.float64:
        raise ValueError('invalid Gaussian center format')
    values=[Decimal.from_float(float(x)) for x in np.concatenate((A0.ravel(),W0.ravel()))]
    inputs=f'{k} {hden} {s}\n'+'\n'.join(str(x) for x in values)+'\n'
    (OUT/'initial-centers.txt').write_text(inputs)
    result=subprocess.run([str(args.exe),str(args.bits),str(args.digits),str(args.h_digits)],input=inputs,text=True,
                          check=True,stdout=subprocess.PIPE)
    params=[Interval(*row.split()) for row in result.stdout.splitlines()]
    (OUT/'entry-intervals.txt').write_text(result.stdout)
    bounds=terminal_bounds(iter(params),s)
    hcenter=ONE/Interval(hden)
    hrad=Interval('1e-'+str(args.h_digits))
    hinterval=Interval((hcenter-hrad).lo, (hcenter+hrad).hi)
    tail=certify(bounds,radius,TWO*hinterval/Interval(3))
    report=['PASS',f'n={N}',f's={s}',f'h_center=1/{hden}',f'h_interval_radius=1e-{args.h_digits}',f'prefix_steps={k}',f'prefix_precision_bits={args.bits}',
            f'initial_hidden_entry_radius=1e-{args.digits}','initial_readout=exact_zero',
            f'seed=20261123',f'screen_sha256={hashlib.sha256(src.read_bytes()).hexdigest()}',
            f'initial_centers_sha256={hashlib.sha256(inputs.encode()).hexdigest()}',
            f'entry_intervals_sha256={hashlib.sha256(result.stdout.encode()).hexdigest()}',
            f'max_entry_parameter_interval_width={max((Interval(x.hi)-Interval(x.lo)).hi for x in params)}',
            'tail_arithmetic=outward 64-digit Decimal',
            'low_high_semantics=certified strict lower/upper spectral bounds, respectively']
    report.extend(f'{name}={v.brief()}' for name,v in bounds.items() if isinstance(v,Interval))
    report.extend(f'{name}={v.brief()}' for name,v in tail.items())
    report.extend(['conclusion=every initialization in the specified hidden-weight box with zero readout '
                   'at any fixed step in the stated closed interval has geometric fitting after the enclosed prefix',
                   'probability=the open interior has positive mass under the finite-dimensional Gaussian initialization'])
    text='\n'.join(report)+'\n'
    (OUT/'verified.txt').write_text(text)
    print(text,end='')


if __name__=='__main__':
    main()
