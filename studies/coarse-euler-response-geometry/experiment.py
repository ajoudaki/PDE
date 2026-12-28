"""Dense simultaneous Euler updates, with all responses computed before updating weights."""
import argparse
import hashlib
import json
import os
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.linalg.blas import dgemm

X = np.array([[1., 0., .6], [0., 1., .8]])
Y = np.array([3., 4., -5.])
P = Y / np.sqrt(50.)
MODES = np.column_stack([P, np.array([.6, .8, 1.]) / np.sqrt(2), [-.8, .6, 0.]])


def features(A, W):
    Q = np.tanh(A @ X)
    Z = W @ Q
    return Q, Z, np.tanh(Z)


def update(A, W, w, step, mode, Q, V, error, *, overwrite):
    B = w[:, None] * (1 - V**2) * error
    back = (1 - Q**2) * (W.T @ B)
    new_A = A + step * back @ X.T if mode in ('all', 'A') else A
    new_w = w + step * (V @ error)
    if mode in ('all', 'W'):
        new_W = dgemm(alpha=step/len(w), a=B, b=Q, trans_b=True, beta=1.,
                      c=W, overwrite_c=int(overwrite))
    else:
        new_W = W
    return new_A, new_W, new_w, B, back


def advance(A, W, w, step, mode='all'):
    Q, _, V = features(A, W)
    e = Y - V.T @ w / len(w)
    return update(A, W, w, step, mode, Q, V, e, overwrite=False)[:3]


def records(n, seed, step, count, mode='all', detailed=False):
    rng = np.random.default_rng(np.random.SeedSequence([n, seed]))
    A = rng.standard_normal((n, 2))
    W = np.asfortranarray(rng.standard_normal((n, n))) / np.sqrt(n)
    w = np.zeros(n)
    Q, Z, V = features(A, W)
    F = V.T @ w / n
    snapshots = {field: [] for field in ('first_features', 'top_features', 'top_back', 'first_back')}
    nodes, per_step = [], []
    snap_nodes = sorted({round(i*count/6) for i in range(7)})
    top_history, errors = [], []
    for k in range(count+1):
        e = Y-F
        signed = (F @ P)/np.sqrt(50.)
        transverse = np.linalg.norm(F-signed*Y)/np.sqrt(50.)
        nodes.append(dict(k=k, t=k*step, F=F.tolist(), ratio=e@e/50, axial=signed,
                          transverse=transverse, lower_target_rms=np.linalg.norm(Q@P)/np.sqrt(n),
                          upper_target_rms=np.linalg.norm(V@P)/np.sqrt(n)))
        if k==count:
            if detailed:
                B=w[:,None]*(1-V**2)*e
                back=(1-Q**2)*(W.T@B)
                for name,vectors in zip(snapshots,(Q,V,B,back)): snapshots[name].append(vectors)
            break
        A, W, new_w, B, back = update(A,W,w,step,mode,Q,V,e,overwrite=True)
        if detailed:
            top_history.append(V)
            errors.append(e.copy())
            if k in snap_nodes:
                for name,vectors in zip(snapshots,(Q,V,B,back)): snapshots[name].append(vectors)
        new_Q, new_Z, new_V = features(A,W)
        new_F = new_V.T @ new_w/n
        if detailed:
            if mode in ('all','W'):
                U = np.tanh(Z + (step/n) * (B @ (Q.T @ Q)))
                S = np.tanh(new_Z - (step/n) * (B @ (Q.T @ new_Q)))
            else:
                U, S = V, new_V
            read = (step/n)*V.T @ (V@e)
            mid = (.5/n)*((U-V)+(new_V-S)).T @ new_w
            first = (.5/n)*((S-V)+(new_V-U)).T @ new_w
            miderror = e + Y-new_F
            shares = (np.array([read, mid, first]) @ miderror)/50.
            residual_check = (e@e-(Y-new_F)@(Y-new_F))/50.
            if np.max(np.abs(read+mid+first-(new_F-F)))>1e-9 or abs(sum(shares)-residual_check)>1e-9:
                raise ArithmeticError('Loss attribution did not close')
            per_step.append(shares.tolist())
        Q,Z,V,w,F=new_Q,new_Z,new_V,new_w,new_F
    result=dict(n=n,seed=seed,d=step,steps=count,mode=mode,nodes=nodes)
    if detailed:
        grams={}
        for name,values in snapshots.items():
            H=np.column_stack(values)
            grams[name]=(H.T @ H/n).tolist()
        Vp=V@P
        hist=(step/n)*np.stack([G.T@(Gk@e) for Gk,e in zip(top_history, errors) for G in [V]])
        if np.max(np.abs(hist.sum(axis=0)-F))>1e-9:
            raise ArithmeticError('History does not reproduce predictions')
        result.update(snapshot_steps=snap_nodes,grams=grams,loss_drop_by_block=per_step,
                      final_history_axial=(hist@P/np.sqrt(50.)).tolist(),
                      final_history_predictions=hist.tolist())
    return result


def main():
    p=argparse.ArgumentParser()
    p.add_argument('out',type=Path)
    p.add_argument('--replicate',action='store_true')
    args=p.parse_args()
    args.out.mkdir(parents=True,exist_ok=False)
    def write(name,data):
        (args.out/name).write_text(json.dumps(data,separators=(',',':'),allow_nan=False))
    grid=(.25,.4,.6,.8,1.,1.2)
    pilot=[records(512,s,d,8) for s in (11,29) for d in grid]
    write('pilot.json',pilot)
    def qualifies(row,threshold):
        a=np.array([v['ratio'] for v in row['nodes']])
        return any(a[j]<threshold and np.all(a[j:]<.64) for j in range(1,7))
    candidates=[d for threshold in (1/3,.64) for d in grid
                if all(qualifies(r,threshold) for r in pilot if r['d']==d)]
    d=candidates[0] if candidates else .6
    print('Effective step selected:',d,flush=True)
    write('run.json',dict(d=d,numpy=np.__version__,scipy=scipy.__version__,python=platform.python_version(),
          cpu=platform.machine(),threads={k:os.environ.get(k) for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS']},
          sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),rng='PCG64 SeedSequence([width,seed])'))
    for n in (512,2048,4096):
        for seed in (47,71,103,137):
            rows=[records(n,seed,6*d/k,k,detailed=True) for k in (6,12,17,24,48)]
            if n<=2048:
                rows.extend(records(n,seed,6*d/k,k,mode) for mode in ('frozen','A','W') for k in (6,48))
            write(f'w{n}-s{seed}.json',rows)
        print('Completed width',n,flush=True)


if __name__=='__main__':
    main()
