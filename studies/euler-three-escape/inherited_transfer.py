"""Freeze time-cell probes on one integration and test on fresh Gaussian meshes."""
import argparse

import numpy as np

from inherited_blocks import canonical_gram, cell_basis
from overlap_integration import ROOT, Y, smallest, write


def system(gram, h):
    end = len(gram)//3-1
    ids = np.repeat(np.arange(end),3)
    A = np.eye(3*end) + (2*h/3)*gram[:-3,:-3]*(ids[:,None]>ids[None,:])
    return A, gram[:-3,-3:], np.tile(Y,end)


def train(gram, h, spacing):
    A, l, target = system(gram,h)
    end = len(target)//3
    stride = round(spacing/h)
    Q = cell_basis(end,stride,1)
    Ac = Q.T @ A @ Q
    controls = np.column_stack((Q @ np.linalg.solve(Ac,Q.T @ target),
                                Q @ np.linalg.solve(Ac.T,Q.T @ l)))
    signals = controls.reshape(end,3,4)
    values = []
    for start in range(0,end,stride):
        left = signals[start]
        slope = (signals[start+stride-1]-left)/((stride-1)*h)
        for i in range(3):
            for j in range(4):
                values.append(dict(spacing=spacing,start=start*h,sample=i,probe=j,
                                   intercept=left[i,j],slope=slope[i,j]))
    return values


def evaluate(gram, predictions, h, spacing, values):
    A, l, target = system(gram,h)
    end = len(target)//3
    stride = round(spacing/h)
    eta = 2*h/3
    ctrl = np.empty((end,3,4))
    for v in values:
        start = round(v['start']/h)
        ctrl[start:start+stride,v['sample'],v['probe']] = (
                v['intercept']+v['slope']*np.arange(stride)*h)
    controls = ctrl.reshape(3*end,4)
    rho, z = controls[:,0], controls[:,1:]
    primal = target-A @ rho
    dual = l-A.T @ z
    first = Y-eta*l.T @ rho
    correction = eta*z.T @ primal
    center = first-correction
    p = np.sqrt(eta)*np.linalg.norm(primal)
    q = np.sqrt(eta)*np.linalg.norm(dual,2)
    c = 1-1.5*eta
    bound = p*q/c
    gap = np.linalg.norm(Y-predictions[-1]-center)
    if gap>bound+1e-11:
        raise ArithmeticError('frozen-probe inequality failed')
    records = []
    for left,right in zip((0.,1.2,1.8,2.4,3.,4.2,6.),(1.2,1.8,2.4,3.,4.2,6.,12.)):
        block = slice(3*round(left/h),3*round(right/h))
        corr = eta*z[block].T @ primal[block]
        records.append(dict(spacing=spacing,left=left,right=right,primal_energy=eta*primal[block] @ primal[block],
                            dual_energy_trace=eta*np.sum(dual[block]**2),
                            **{f'correction{i+1}':x for i,x in enumerate(corr)}))
    return (dict(spacing=spacing,h=h,residual=np.linalg.norm(Y-predictions[-1]),gram=smallest(gram[-3:,-3:]),
                 first=np.linalg.norm(first),correction=np.linalg.norm(correction),center=np.linalg.norm(center),
                 primal=p,dual=q,bound=bound,upper=np.linalg.norm(center)+bound,observed_error=gap),records)


if __name__=='__main__':
    p = argparse.ArgumentParser(__doc__)
    p.add_argument('folder')
    p.add_argument('rows',type=int)
    p.add_argument('h',type=float)
    p.add_argument('seed',type=int)
    p.add_argument('cutoff',type=float)
    p.add_argument('--extrapolate',action='store_true')
    args=p.parse_args()
    out=ROOT/args.folder
    out.mkdir(exist_ok=True,parents=True)
    tag=f'{args.rows}-{args.h}-{args.seed}-{args.cutoff:g}'
    source,_ = canonical_gram(4096,.06,971,.0001,12.)
    tables = [('step06',train(source,.06,d)) for d in (.6,.3)]
    if args.extrapolate:
        finer,_ = canonical_gram(8192,.03,241,.00002,12.)
        variants = []
        for _,coarse in tables:
            fine = train(finer,.03,coarse[0]['spacing'])
            extrap = []
            for u,v in zip(fine,coarse):
                if any(u[key]!=v[key] for key in ('spacing','start','sample','probe')):
                    raise ArithmeticError('unaligned training tables')
                extrap.append(dict(u,intercept=2*u['intercept']-v['intercept'],
                                   slope=2*u['slope']-v['slope']))
            variants.extend([('step03',fine),('limit',extrap)])
        tables = variants
    def tagged(row,label):
        return dict(row,source=label) if args.extrapolate else row
    write(out/f'controls-{tag}.csv',[tagged(v,label) for label,table in tables for v in table])
    gram,predictions=canonical_gram(args.rows,args.h,args.seed,args.cutoff,12.)
    summary, intervals=[],[]
    for label,table in tables:
        s,r = evaluate(gram,predictions,args.h,table[0]['spacing'],table)
        summary.append(tagged(s,label))
        intervals.extend(tagged(row,label) for row in r)
    write(out/f'summary-{tag}.csv',summary)
    write(out/f'intervals-{tag}.csv',intervals)
    print(summary,flush=True)
