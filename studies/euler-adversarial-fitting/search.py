"""Search and validate fixed compatible datasets on the simultaneous dense Euler trajectory."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import platform
import sys

import numpy as np
from numpy.polynomial.hermite import hermgauss

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from dtdl import finite_network as oracle


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, records):
    path.write_text(json.dumps(records, indent=2, allow_nan=False) + "\n")


def circle(degrees):
    t = np.deg2rad(degrees)
    return np.column_stack([np.cos(t), np.sin(t)])


def geometries():
    rng = np.random.default_rng(44027)
    for gap in (1, 4, 12):
        yield f"curvature-{gap}", circle([-gap, 0, gap])
        yield f"anchor-{gap}", circle([0, gap, 73])
    for m in (5, 7, 9):
        j = np.arange(m)
        yield f"angular-{m}", circle((180*j + 20*np.sin(2*np.pi*j/m + .23))/m)
    for m in (3, 5, 7):
        for trial in range(3):
            while True:
                x = rng.normal(size=(m, 3))
                x /= np.linalg.norm(x, axis=1, keepdims=True)
                if np.max(abs(x @ x.T - np.eye(m))) < np.cos(np.deg2rad(20)):
                    break
            yield f"sphere-{m}-{trial}", x


def gram(x, order):
    nodes, weights = hermgauss(order)
    nodes = np.sqrt(2)*nodes
    weights = np.outer(weights, weights)/np.pi
    matrix = x @ x.T
    var = 1.
    for _ in range(2):
        corr = np.clip(matrix / var, -1., 1.)
        left = np.sqrt(var)*nodes[:, None]
        matrix = np.array([[np.sum(weights * np.tanh(left) *
                                   np.tanh(r * left + np.sqrt(var * (1-r*r))*nodes[None, :]))
                            for r in row] for row in corr])
        matrix = (matrix+matrix.T)/2
        var = float(np.mean(matrix.diagonal()))
        np.fill_diagonal(matrix, var)
    return matrix


def cases():
    design = []
    for name, x in geometries():
        m = len(x)
        matrix = gram(x, 96)
        vals, basis = np.linalg.eigh(matrix)
        weak, easy = basis[:, 0], basis[:, -1]
        weak *= np.sign(weak[np.argmax(abs(weak))])
        easy *= np.sign(easy[np.argmax(abs(easy))])
        err = np.linalg.norm(matrix-gram(x, 64), 2)
        sep = np.rad2deg(np.arccos(np.max(np.abs(x @ x.T - np.eye(m)))))
        for fraction in (.12, 1.):
            for scale in (.5, 2., 6.):
                label = scale*np.sqrt(m)*(np.sqrt(fraction)*weak+np.sqrt(1-fraction)*easy)
                design.append(dict(name=name, x=x.tolist(), y=label.tolist(), scale=scale,
                                   fraction=fraction, separation=sep, weak=weak.tolist(),
                                   easy=easy.tolist(), eigenvalues=vals.tolist(), quad_op_error=err))
    return design


def simulate(task):
    case, width, seed, end, refinement, control = task
    x = np.array(case["x"]).T
    y = np.array(case["y"])
    m = len(y)
    scale = case["scale"]
    h = .08/((1+scale/2)*refinement)
    if control:
        y = scale*np.sqrt(m)*np.array(case["easy"])
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(width,x.shape[0]))
    middle = rng.normal(size=(width,width))/np.sqrt(width)
    w = np.zeros(width)
    y2 = y @ y
    xtx = x.T @ x
    samples = []
    first = None
    error = 0.
    points = {int(np.ceil(t/h-1e-10)) for t in (0, 1, 2, 5, 10, 20, 40, 80, 160, 320) if t <= end}
    for k in range(max(points)+1):
        ax = a @ x
        q = np.tanh(ax)
        z = middle @ q
        v = np.tanh(z)
        f = w @ v/width
        r = y-f
        loss = r@r/y2
        if first is None and loss <= .01:
            first = k*h
        # Evaluate sech^2 without cancellation when tanh rounds to +/-1.
        dz = np.exp(-np.abs(z))
        dq = np.exp(-np.abs(ax))
        dz = (2*dz/(1+dz*dz))**2
        dq = (2*dq/(1+dq*dq))**2
        b = w[:, None]*dz
        c = (middle.T @ b)*dq
        if k in points:
            blocks = np.stack([xtx*(c.T@c)/width, (b.T@b/width)*(q.T@q/width), v.T@v/width])
            if k == 0:
                vals, basis = np.linalg.eigh(blocks[-1]/m)
                frozen_coordinates = basis.T@y
            frozen = np.sum(((1-2*h*vals)**k*frozen_coordinates)**2)/y2
            rates = (r @ blocks @ r)/(max(r@r, 1e-290)*m)
            samples.append(dict(k=k, time=k*h, loss=loss, frozen=float(frozen), rates=rates.tolist(),
                                residual=r.tolist(), predictions=f.tolist(), readout_rms=np.linalg.norm(w)/np.sqrt(width)))
        if k == max(points):
            break
        step = 2*h/m
        da = step*(c*r) @ x.T
        dm = (step/width)*(b*r) @ q.T
        dw = step*v @ r
        if k in (0, 2) and (width, seed)==(64,1729) and case["name"] in ("curvature-1","angular-9","sphere-3-1") and case["scale"]==2:
            params = oracle.Parameters((a,middle),w)
            reference = oracle.gd_step(params, x*np.sqrt(x.shape[0]), y, h)
            km = oracle.kernel_blocks(params,x*np.sqrt(x.shape[0]))
            test_blocks = np.stack([xtx*(c.T@c)/width,(b.T@b/width)*(q.T@q/width),v.T@v/width])
            error=max(error,np.max(abs(reference.weights[0]-(a+da))),np.max(abs(reference.weights[1]-(middle+dm))),
                      np.max(abs(reference.readout-(w+dw))),np.max(abs(test_blocks-km)))
        a += da
        middle += dm
        w += dw
    assert np.isfinite(loss) and error < 3e-12
    return dict(name=case["name"],fraction=case["fraction"],scale=scale,width=width,seed=seed,
                h=h,refinement=refinement,end=end,control=control,first=first,oracle_error=error,samples=samples)


def plateau(run):
    mid, last = run["samples"][-2:]
    return last["loss"]>.05 and abs(last["loss"]/mid["loss"]-1)<.05


def run(out, workers):
    out.mkdir(parents=True, exist_ok=False)
    configs = cases()
    write(out/"inputs.json", configs)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        screen = list(pool.map(simulate, [(c,64,1729,10,1,False) for c in configs]))
        write(out/"screen.json",screen)
        selected = []
        for close in (True,False):
            for mixed in (False,True):
                scores = []
                for i,(c,r) in enumerate(zip(configs, screen)):
                    if (c["separation"]<15)!=close or (c["fraction"]<1)!=mixed:
                        continue
                    p5,p10=r["samples"][-2:]
                    score = p10["loss"] if not mixed else p10["loss"]**2/max(p5["loss"],1e-290) if p5["loss"]<=.60 else -1.
                    scores.append((score,-i))
                score, neg = max(scores)
                assert score >= 0
                selected.append(configs[-neg])
        write(out/"selected.json",selected)
        tasks = [(c,n,seed,80,1,False) for c in selected for n in (160,320) for seed in (8191,131071)]
        tasks += [(c,160,8191,80,2,False) for c in selected]
        tasks += [(c,160,seed,80,1,True) for c in selected for seed in (8191,131071)]
        results = list(pool.map(simulate,tasks))
        write(out/"validate.json",results)
        extend = []
        for c in selected:
            group = [r for r in results if not r["control"] and
                     all(c[key]==r[key] for key in ("name","scale","fraction"))]
            assert len(group)==5
            if all(plateau(r) for r in group):
                extend += [(c,160,seed,320,ref,False) for seed,ref in ((8191,1),(131071,1),(8191,2))]
        write(out/"extend.json",list(pool.map(simulate,extend)))
    write(out/"manifest.json",dict(source=digest(__file__),oracle=digest(oracle.__file__),version=sys.version,
                                    numpy=np.__version__,machine=platform.machine(),threads=os.environ["OPENBLAS_NUM_THREADS"],
                                    hashes={p.name:digest(p) for p in sorted(out.glob("*.json"))},status="complete"))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("out",type=Path)
    parser.add_argument("--workers",type=int,default=4)
    args=parser.parse_args()
    run(args.out,args.workers)
