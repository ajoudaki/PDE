"""Compare matched three-input geometries using the actual dense simultaneous updates."""
import hashlib
import json
import os
import platform
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from dtdl import finite_network as dense

CASES = {
    "symmetric_conflict": ((0, 120, 60), (1, 1, -1)),
    "broken_angles": ((0, 100, 55), (1, 1, -1)),
    "broken_null": ((0, 100, 55), None),
    "near_conflict": ((0, 12, 80), (1, -1, .8)),
    "near_aligned": ((0, 12, 80), (1, 1, .8)),
    "broken_labels": ((0, 120, 60), (1, 2, -.5)),
}


def inputs(name):
    angles, values = CASES[name]
    theta = np.deg2rad(angles)
    x = np.array([np.cos(theta), np.sin(theta)])
    null = np.cross(x[0], x[1])
    y = np.asarray(values) if values is not None else np.sign(null[0])*null
    return x, y/np.sqrt(np.mean(y*y))


def run(case, n, seed, scale, refinement=1, end=12):
    x, unit = inputs(case)
    y = scale*unit
    params = dense.initialize(n, 2, 2, seed=seed)
    a, middle = params.weights
    w = np.zeros(n)
    h = .08/((1+scale)*refinement)
    first = None
    clock = 0.
    max_orth = minimum_alignment = None
    samples = []
    oracle = 0.
    unit_axis = y/np.linalg.norm(y)
    linear_defect = np.linalg.norm(y-x.T@np.linalg.lstsq(x.T,y,rcond=None)[0])/np.linalg.norm(y)
    for k in range(round(end/h)+1):
        q = np.tanh(a@x)
        v = np.tanh(middle@q)
        f = v.T@w/n
        r = y-f
        ratio = np.dot(r,r)/np.dot(y,y)
        if first is None and ratio <= .01:
            first = k*h
        orth = np.linalg.norm(f-unit_axis*(unit_axis@f))/np.linalg.norm(y)
        max_orth = orth if max_orth is None else max(max_orth,orth)
        sig = np.linalg.norm(v@unit_axis)/np.sqrt(n)
        if k==0:
            min_sig = sig
        min_sig = min(min_sig,sig)
        residual_norm=np.linalg.norm(r)
        if residual_norm>0 and np.linalg.norm(w)>0 and ratio>1e-8:
            witness=np.linalg.norm(v@r)*np.linalg.norm(w)
            if witness>0:
                alignment=n*float(f@r)/witness
                minimum_alignment=alignment if minimum_alignment is None else min(alignment,minimum_alignment)
        if k in {0,round(1/h),round(3/h),round(6/h),round(12/h),round(end/h)}:
            samples.append(dict(time=k*h,ratio=ratio,signal=sig,off_axis=orth,f=f.tolist()))
        if k==round(end/h):
            break
        b=(1-v*v)*w[:,None]*r
        step=2*h/3
        da=step*((middle.T@b)*(1-q*q))@x.T
        dm=(step/n)*(b@q.T)
        dw=step*(v@r)
        if k in (0,2) and n==192 and seed==31415 and refinement==1:
            reference=dense.gd_step(dense.Parameters((a,middle),w),x*np.sqrt(2),y,h)
            oracle=max(oracle,np.max(abs(reference.readout-(w+dw))),
                       np.max(abs(reference.weights[1]-(middle+dm))),
                       np.max(abs(reference.weights[0]-(a+da))))
        a=a+da
        middle=middle+dm
        w=w+dw
        clock+=2*h*residual_norm/np.sqrt(3)
    assert np.isfinite(ratio) and oracle<2e-12
    return dict(case=case,width=n,seed=seed,scale=scale,h=h,end=end,linear_defect=linear_defect,
                first=first,final=ratio,clock=clock,max_off_axis=max_orth,minimum_signal=min_sig,
                minimum_readout_alignment=minimum_alignment,oracle_error=oracle,samples=samples)


if __name__=="__main__":
    output=Path(sys.argv[1])
    output.mkdir(exist_ok=False,parents=True)
    results=[]
    for case in CASES:
        for scale in (1,5):
            for n in (192,512):
                for seed in (31415,92653):
                    results.append(run(case,n,seed,scale))
            if case in ('symmetric_conflict','near_conflict'):
                results.append(run(case,192,31415,scale,2))
    if any(row['first'] is None and row['case'] in ('near_conflict','near_aligned') for row in results):
        for case in ('near_conflict','near_aligned'):
            for scale in (1,5):
                for seed in (31415,92653):
                    results.append(run(case,192,seed,scale,end=48))
    def sha(path):
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()
    (output/'runs.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')
    (output/'environment.json').write_text(json.dumps(dict(python=sys.version,numpy=np.__version__,machine=platform.machine(),
                    threads=os.environ['OPENBLAS_NUM_THREADS'],source=sha(__file__),oracle=sha(dense.__file__),
                    output=sha(output/'runs.json'),status="completed"),indent=2)+'\n')
    for case in CASES:
        for s in (1,5):
            rows=[r for r in results if r['case']==case and r['width']==512 and r['scale']==s]
            print(case,s,[(r['first'],round(r['final'],7),round(r['max_off_axis'],3)) for r in rows])
