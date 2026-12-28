"""Finite-width simultaneous population-scaling experiments. Run with one BLAS thread."""
import csv
import os
import itertools
from pathlib import Path
import sys
import numpy as np

DEST = Path(__file__).resolve().parents[2] / "data/generated/euler-three-escape" / os.environ["EULER_ESCAPE_RUN"]
def dataset(name):
    if name.startswith("delay"):
        angle = np.deg2rad({"delay20":20., "delay5":5., "delay1p25":1.25}[name])
        x = np.array([[1., np.cos(angle), 0.], [0., np.sin(angle), 0.], [0., 0., 1.]])
        return x, np.array([.30, -.29, 1.])
    if name in ("bisector", "tilted"):
        angle = np.deg2rad(45. if name == "bisector" else 47.)
        x = np.array([[1., 0., np.cos(angle)], [0., 1., np.sin(angle)]])
        return x, np.array([1., -1., .10])
    if name == "orthogonal":
        return np.eye(3), np.ones(3)
    if name == "split":
        gram = np.array([[1, .06, .015], [.06, 1, .03], [.015, .03, 1]])
        return np.linalg.cholesky(gram).T, np.array([.90, 1., 1.1])
    angles = [0., 5., 75.] if name == "collision" else [0., 40., 113.]
    x = np.stack([np.cos(np.deg2rad(angles)), np.sin(np.deg2rad(angles))])
    y = np.array([1., -.85, .65]) if name == "collision" else np.cross(*x) + .35*np.array([1., -.2, .6])
    return x, y

def run(name, scale, n, seed, refine):
    x, y = dataset(name)
    y = scale*y / np.sqrt(np.mean(y*y))
    h = .08/((1+scale)*refine)
    rng = np.random.default_rng(seed)
    a = rng.standard_normal((n, x.shape[0])) @ x
    mat = rng.standard_normal((n,n)) / np.sqrt(n)
    w = np.zeros(n)
    gram = x.T @ x
    times = [0,.5,1,2,4,8,16,32,64,128]
    if os.environ.get("EULER_ESCAPE_EXTEND") == "1":
        times.extend([256,512,1024])
    checkpoints = {round(t/h) for t in times}
    frozen = np.zeros(3)
    for k in range(max(checkpoints)+1):
        q = np.tanh(a)
        v = np.tanh(mat @ q)
        prediction = w @ v/n
        r = y-prediction
        b = w[:,None]*(1-v*v)
        c = mat.T @ b
        qg, bg = q.T @ q/n, b.T @ b/n
        if k == 0:
            kernel = v.T @ v/n
        if k in checkpoints:
            kg = v.T @ v/n
            first = c*(1-q*q)
            lower = gram*(first.T @ first/n)
            mid = qg*bg
            energy = r @ r
            denom = np.diag(mid) @ (r*r)
            dist = min(np.linalg.norm(q[:,i]-q[:,j])/np.sqrt(n) for i,j in itertools.combinations(range(3),2))
            def val(m):
                return float(r@m@r/energy) if energy else np.nan
            row = [name, scale, n, seed, h, k, k*h, energy/(y@y), ((frozen-y)@(frozen-y))/(y@y), dist, val(kg), val(mid), val(lower), (r@mid@r)/denom if denom else np.nan, np.linalg.eigvalsh(kg+mid)[0]]
            if name.startswith("delay"):
                row.append((prediction[0]-prediction[1])/(y[0]-y[1]))
            yield row
        w += h*(v @ r)/3
        mat += (h/(3*n))*(b*r) @ q.T
        a += (h/3)*((c*(1-q*q)*r) @ gram)
        frozen += (h/3)*(kernel @ (y-frozen))

if __name__ == "__main__":
    name, width, seed, refine = sys.argv[1:]
    with (DEST / f"{name}-{width}-{seed}-{refine}.csv").open("x") as out:
        wr=csv.writer(out)
        header = "case scale width seed h k time relative_mse frozen_relative_mse min_q_distance readout middle first middle_cancellation min_upper_eig".split()
        if name.startswith("delay"):
            header.append("contrast_fraction")
        wr.writerow(header)
        for scale in (1,4):
            wr.writerows(run(name,scale,int(width),int(seed),int(refine)))
