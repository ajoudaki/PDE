"""Evaluate causal time-cell prediction bounds on original Gaussian Euler programs."""
import argparse

import numpy as np
from scipy.linalg import solve_triangular
from scipy.special import ndtri

from inherited_release import State
from overlap_integration import ConditionalActions, ROOT, X, Y, smallest, write


def canonical_gram(rows, h, seed, cutoff, horizon):
    end = round(horizon/h)
    if not np.isclose(end*h, horizon) or rows < 16 or rows & (rows-1):
        raise ValueError('invalid Gaussian mesh')
    capacity = 3*(end+1)
    forward = ConditionalActions(rows, capacity, seed+1)
    reverse = ConditionalActions(rows, capacity, seed+2, extra=2)
    unit = reverse.sobol[:, :2].clip(np.finfo(float).tiny, 1-np.finfo(float).eps)
    state = State(ndtri(unit), end)
    history = np.empty((rows, capacity), order='F')
    predictions = []
    for k in range(end+1):
        H = np.tanh(state.A @ X)
        V = np.tanh(forward.apply(H, reverse, cutoff) + state.learned(H,k))
        history[:, 3*k:3*k+3] = V
        f = V.T @ state.w/rows
        predictions.append(f)
        if k < end:
            b = state.w[:,None]*(1-V**2)
            c = reverse.apply(b, forward, cutoff) + state.learned(b,k,True)
            state.step(k,h,H,V,b,c,Y-f)
    return history.T @ history/rows, np.array(predictions)


def cell_basis(end, stride, degree):
    cols = []
    for a in range(0,end,stride):
        stop = min(a+stride,end)
        n = stop-a
        column = np.zeros(end)
        column[a:stop] = 1/np.sqrt(n)
        cols.append(column)
        if degree and n > 1:
            slope = np.arange(n)-(n-1)/2
            column = np.zeros(end)
            column[a:stop] = slope/np.linalg.norm(slope)
            cols.append(column)
    return np.kron(np.column_stack(cols), np.eye(3))


def inspect(gram, predictions, h, spacing, degree, k):
    eta = 2*h/3
    gram_k = gram[3*k:3*k+3,3*k:3*k+3]
    past = slice(0,3*k)
    node_ids = np.repeat(np.arange(k),3)
    A = np.eye(3*k) + eta*gram[past,past]*(node_ids[:,None] > node_ids[None,:])
    target = np.tile(Y,k)
    exact = solve_triangular(A,target,lower=True,unit_diagonal=True)
    l = gram[past,3*k:3*k+3]
    if max(np.max(abs(exact-(Y-predictions[:k]).ravel())),
           np.max(abs(eta*l.T @ exact-predictions[k]))) > 2e-10:
        raise ArithmeticError('Gaussian history and causal residual equation disagree')
    stride = round(spacing/h)
    if not stride or not np.isclose(spacing,stride*h):
        raise ValueError('cell length off mesh')
    Q = cell_basis(k,stride,degree)
    Ac = Q.T @ A @ Q
    rho = Q @ np.linalg.solve(Ac,Q.T @ target)
    z = Q @ np.linalg.solve(Ac.T,Q.T @ l)
    defect = target-A @ rho
    adjoint_defect = l-A.T @ z
    # The norm from three output probes to time histories gives a joint bound.
    c = 1-1.5*eta
    primal = np.sqrt(eta)*np.linalg.norm(defect)
    dual = np.sqrt(eta)*np.linalg.norm(adjoint_defect,2)
    estimate = Y-eta*l.T @ rho
    difference = np.linalg.norm(estimate-(Y-predictions[k]))
    bound = primal*dual/c
    if difference>bound+1e-10:
        raise ArithmeticError('two-sided prediction defect exceeded its bound')
    return dict(t=k*h,h=h,spacing=spacing,degree=degree,coordinates=len(Ac),
                residual=np.linalg.norm(Y-predictions[k]),gram=smallest(gram_k),
                estimate=np.linalg.norm(estimate),error=difference,
                primal=primal,dual=dual,bound=bound,upper=np.linalg.norm(estimate)+bound)


if __name__=='__main__':
    p = argparse.ArgumentParser(__doc__)
    p.add_argument('folder')
    p.add_argument('rows',type=int)
    p.add_argument('h',type=float)
    p.add_argument('seed',type=int)
    p.add_argument('cutoff',type=float)
    a=p.parse_args()
    gram, predictions = canonical_gram(a.rows,a.h,a.seed,a.cutoff,12.)
    records = [inspect(gram,predictions,a.h,d,order,round(t/a.h))
               for t in (1.8,2.4,3.,6.,12.) for d in (.6,.3,.12) for order in (0,1)]
    out = ROOT/a.folder
    out.mkdir(exist_ok=True,parents=True)
    write(out/f'{a.rows}-{a.h}-{a.seed}-{a.cutoff:g}.csv',records)
    for record in records[-6:]:
        print(record,flush=True)
