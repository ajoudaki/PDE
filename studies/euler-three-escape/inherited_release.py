"""Coupled Gaussian Euler paths after replacing only the trained lower weights."""
import argparse

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.special import ndtri

from inherited_readout import EndpointHistory, ReadoutTest
from overlap_bank import conditional_mean
from overlap_integration import ConditionalActions, ROOT, X, Y, smallest, write


class State:
    def __init__(self, A, steps):
        self.A = A.copy()
        self.w = np.zeros(len(A))
        self.H = np.empty((len(A), 3*steps), order='F')
        self.b = np.empty_like(self.H)

    def branch(self, steps, k, lower):
        other = State(lower, steps)
        other.w[:] = self.w
        other.H[:, :3*k] = self.H[:, :3*k]
        other.b[:, :3*k] = self.b[:, :3*k]
        return other

    def learned(self, z, k, reverse=False):
        p, q = self.H[:, :3*k], self.b[:, :3*k]
        if reverse:
            p, q = q, p
        return q @ (p.T @ z/len(self.w))

    def step(self, k, h, H, V, b, c, r):
        eta = 2*h/3
        self.A += eta*((c*(1-H**2)*r) @ X.T)
        self.w += eta*(V @ r)
        self.H[:, 3*k:3*k+3] = H
        self.b[:, 3*k:3*k+3] = eta*b*r


def projected_start(A0, forward, reverse, h, steps, stride):
    state = State(A0, steps)
    H = np.tanh(A0 @ X)
    V = np.tanh(forward.apply(H, reverse, 0.))
    reverse.apply((V @ Y)[:, None]*(1-V**2), forward, 0.)
    nodes, weights = hermgauss(16)
    weights /= np.sqrt(np.pi)
    for k in range(steps):
        H = np.tanh(state.A @ X)
        memory = state.learned(H, k)
        if k and k % stride == 0:
            V = np.tanh(forward.apply(H, reverse, 1e-10)+memory)
            reverse.apply(state.w[:, None]*(1-V**2), forward, 1e-10)
        z = conditional_mean(H, forward, reverse, forward.size, reverse.size)+memory
        p = forward.basis[:, :forward.size]
        e = H-p @ (p.T @ H)
        sigma = np.sqrt(2*np.mean(e**2, axis=0))
        vbar, ubar = np.empty_like(H), np.empty_like(H)
        beta = np.empty(3)
        for i in range(3):
            v = np.tanh(z[:, i, None]+sigma[i]*nodes)
            g = 1-v**2
            vbar[:, i] = v @ weights
            ubar[:, i] = state.w*(g @ weights)
            beta[i] = state.w @ ((-2*v*g) @ weights)/len(A0)
        r = Y-state.w @ vbar/len(A0)
        cbar = (conditional_mean(ubar, reverse, forward, reverse.size, forward.size)
                + state.learned(ubar, k, True) + beta*e)
        state.step(k,h,H,vbar,ubar,cbar,r)
    return state.A


def run(rows, h, seed, spacing, release, cutoff, zero=False, horizon=12., readout=False,
        interval_records=None):
    steps, start, stride = (round(t/h) for t in [horizon, release, spacing])
    if rows < 16 or rows & (rows-1) or not 0 < start < steps or stride < 1:
        raise ValueError('invalid mesh, release time, or integration size')
    if any(not np.isclose(k*h,t) for k,t in zip((steps,start,stride),(horizon,release,spacing))):
        raise ValueError('all times must be on the Euler mesh')
    cap = 3*(5+start//stride+start+3*(steps-start+1))
    if cap >= rows and cutoff == 0:
        raise ValueError('quadrature size too small for the requested exact basis')
    forward = ConditionalActions(rows, cap, seed+1)
    reverse = ConditionalActions(rows, cap, seed+2, extra=2)
    A = ndtri(reverse.sobol[:,:2].clip(np.finfo(float).tiny,1-np.finfo(float).eps))
    projected = projected_start(A,forward,reverse,h,start,stride)
    states = [State(A,steps)]
    records = []
    times = (2.4,3.,4.2,6.,12.)
    if interval_records is not None:
        endpoint = EndpointHistory(h,release,times)
        checkpoints = {round(t/h) for t in times if release < t <= horizon}
    for k in range(steps+1):
        if k == start:
            actual = states[0]
            diff = projected-actual.A
            if zero:
                diff = np.zeros_like(diff)
            if readout:
                single = ReadoutTest(actual.w,2*h/3,[start])
                many = ReadoutTest(actual.w,2*h/3,{start, *(round(t/h) for t in (2.4,3.,4.2,6.) if t>release)})
            states.extend([actual.branch(steps,k,actual.A+sign*diff) for sign in (1,-1)])
        moments = []
        for state in states:
            H = np.tanh(state.A @ X)
            V = np.tanh(forward.apply(H,reverse,cutoff)+state.learned(H,k))
            r = Y-state.w @ V/rows
            b = state.w[:,None]*(1-V**2)
            c = reverse.apply(b,forward,cutoff)+state.learned(b,k,True)
            moments.append((H,V,b,c,r))
        if k >= start:
            H,V,b,c,r = moments[0]
            plus = r-moments[1][4]
            minus = r-moments[2][4]
            if interval_records is not None:
                endpoint.append(V,moments[1][1],states[0].w,r)
                if k in checkpoints:
                    total, parts = endpoint.decompose(k)
                    if np.linalg.norm(total-plus)>1e-10:
                        raise ArithmeticError('signed time partition failed')
                    interval_records.extend(parts)
            da = states[1].A-states[0].A
            tangent = np.mean((da @ X)*(1-H**2)*c,axis=0)
            record = dict(k=k,t=k*h,lower_rms=np.sqrt(np.mean(np.sum(da**2,axis=1))),
                          rnorm=np.linalg.norm(r), plus_rnorm=np.linalg.norm(moments[1][4]),
                          gram=smallest(V.T @ V/rows), gap=np.linalg.norm(plus),
                          odd=np.linalg.norm((plus-minus)/2), even=np.linalg.norm((plus+minus)/2))
            for i in range(3):
                record[f'df{i+1}'] = plus[i]
                record[f'tangent{i+1}'] = tangent[i]
            if readout:
                for name, test in [('single',single),('many',many)]:
                    estimates = test.update(k,moments[1][1],Y-r,r,plus)
                    record.update({f'{name}_{key}': val for key,val in estimates.items()})
            records.append(record)
        if k < steps:
            for state, fields in zip(states,moments):
                state.step(k,h,*fields)
    return records


if __name__ == '__main__':
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('folder')
    parser.add_argument('rows',type=int)
    parser.add_argument('h',type=float)
    parser.add_argument('seed',type=int)
    parser.add_argument('spacing',type=float)
    parser.add_argument('release',type=float)
    parser.add_argument('cutoff',type=float)
    parser.add_argument('--zero',action='store_true')
    parser.add_argument('--horizon',type=float,default=12.)
    parser.add_argument('--readout',action='store_true')
    parser.add_argument('--intervals',action='store_true')
    args=parser.parse_args()
    parts=[] if args.intervals else None
    records=run(args.rows,args.h,args.seed,args.spacing,args.release,args.cutoff,args.zero,args.horizon,args.readout,parts)
    out=ROOT/args.folder
    out.mkdir(exist_ok=True,parents=True)
    tag=f'{args.rows}-{args.h}-{args.seed}-{args.spacing}-{args.release}-{args.cutoff:g}-{args.horizon}'
    if args.zero:
        tag+='-zero'
    if args.readout:
        tag+='-readout'
    if args.intervals:
        write(out/f'{tag}-intervals.csv',parts)
    write(out/f'{tag}.csv',records)
    print(records[0],max(records,key=lambda v:v['gap']),records[-1],sep='\n',flush=True)
