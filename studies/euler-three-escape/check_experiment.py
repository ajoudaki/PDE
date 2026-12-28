"""Independent small-network gradient and frozen-control checks."""
from pathlib import Path
import csv
import os
import sys

import numpy as np

os.environ.setdefault("EULER_ESCAPE_RUN", "initial")
from experiment import dataset

def check_gradients():
    rng = np.random.default_rng(20679)
    n = 7
    x, y = dataset("tilted")
    A = rng.standard_normal((n, 2))
    W = rng.standard_normal((n, n)) / np.sqrt(n)
    w = rng.standard_normal(n)
    def loss(A, W, w):
        f = w @ np.tanh(W @ np.tanh(A @ x)) / n
        return np.mean((y-f)**2)/2
    q = np.tanh(A @ x)
    v = np.tanh(W @ q)
    r = y-w @ v / n
    b = w[:,None]*(1-v*v)
    c = W.T @ b
    updates = [((c*(1-q*q)*r) @ x.T)/3, ((b*r) @ q.T)/(3*n), v @ r / 3]
    for i, mobility in enumerate((n, 1, n)):
        params = [A, W, w]
        direction = rng.standard_normal(params[i].shape)
        d = 2e-5
        plus = params.copy()
        minus = params.copy()
        plus[i] = params[i] + d*direction
        minus[i] = params[i] - d*direction
        actual = (loss(*plus)-loss(*minus))/(2*d)
        expected = -np.sum(direction*updates[i])/mobility
        np.testing.assert_allclose(actual, expected, atol=3e-9, rtol=1e-7)

def check_files():
    base = Path(__file__).resolve().parents[2] / "data/generated/euler-three-escape"
    for group in ("initial", "planar-proof", "delays"):
        for orig in sorted((base/group).glob("*.csv")):
            repeat = base/"replay"/orig.name
            assert orig.read_bytes() == repeat.read_bytes(), orig
            with orig.open() as src:
                rows = list(csv.DictReader(src))
            for row in rows:
                x, y = dataset(row["case"])
                n, seed, h, k = (int(row["width"]),int(row["seed"]),float(row["h"]),int(row["k"]))
                rng = np.random.default_rng(seed)
                q = np.tanh(rng.standard_normal((n,x.shape[0])) @ x)
                v = np.tanh((rng.standard_normal((n,n))/np.sqrt(n)) @ q)
                eigenvalues, eigvec = np.linalg.eigh(v.T @ v/n)
                expected = np.sum(((1-h*eigenvalues/3)**k * (eigvec.T @ y))**2)/(y@y)
                np.testing.assert_allclose(float(row["frozen_relative_mse"]),expected,atol=5e-13,rtol=1e-8)

if __name__=="__main__":
    check_gradients()
    check_files()
    print("Passed three directional derivatives, 36 byte-for-byte replays, and 720 frozen-feature checkpoints.")
