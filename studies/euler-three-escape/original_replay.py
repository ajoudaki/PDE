"""Attribute the post-1% prediction change in the original simultaneous Euler run."""
import csv
from pathlib import Path
import sys
import numpy as np
from original_probe import GRAM, ROOT, X, Y


def replay(n, seed, refine, s):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(n, 2)) @ X
    W = rng.normal(size=(n, n)) / np.sqrt(n)
    w = np.zeros(n)
    y = s * Y
    h = .03 / ((1+s)*refine)
    eta = 2*h/3
    H = np.tanh(a)
    U = np.tanh(W @ H)
    r = y.copy()
    entry = None
    for k in range(int(np.ceil(48/h))):
        b = w[:, None] * (1-U**2)
        c = (W.T @ b) * (1-H**2)
        reach = (r@r)/(y@y)
        if entry is None and reach <= .01:
            entry = k
            V0 = U.T @ U / n
            M = np.eye(3) - eta * V0
            frozen = r.copy()
            gram_term = np.zeros(3)
            feature_term = np.zeros(3)
            energies = np.zeros(3)
            max_error = 0.
        if reach <= 1e-6:
            v = frozen/np.linalg.norm(frozen)
            advance = v@(frozen-r)
            return dict(s=s,n=n,seed=seed,refine=refine,h=h,entry=entry,exit=k,
                        elapsed=(k-entry)*h,frozen_rel=frozen@frozen/(y@y),actual_rel=reach,
                        gram_share=-(v@gram_term)/advance,feature_share=-(v@feature_term)/advance,
                        energy_readout=energies[0]/energies.sum(),energy_middle=energies[1]/energies.sum(),
                        energy_first=energies[2]/energies.sum(),max_error=max_error)
        dw = U @ r
        dW = (b*r) @ H.T / n
        da = (c*r) @ GRAM
        if entry is not None:
            V = U.T @ U / n
            energies += [dw@dw/n, np.sum(dW**2), np.sum(((c*r) @ X.T)**2)/n]
        w += eta*dw
        W += eta*dW
        a += eta*da
        H = np.tanh(a)
        U_next = np.tanh(W @ H)
        r_next = y - w @ U_next/n
        if entry is not None:
            frozen = M @ frozen
            gram_term = M @ gram_term - eta*((V-V0) @ r)
            feature_term = M @ feature_term - w @ (U_next-U)/n
            error = np.linalg.norm(r_next-frozen-gram_term-feature_term)/np.linalg.norm(y)
            max_error = max(error, max_error)
        U, r = U_next, r_next
    raise RuntimeError(f'No crossing by time 48 for {n}, {seed}, {refine}, {s}')


if __name__ == '__main__':
    n, seed, refine = map(int, sys.argv[1:4])
    outdir = ROOT / Path(sys.argv[4])
    outdir.mkdir(parents=True, exist_ok=True)
    with (outdir / f'{n}-{seed}-{refine}.csv').open('x') as out:
        rows = (replay(n, seed, refine, s) for s in (1, 4, 16, 64))
        first = next(rows)
        writer = csv.DictWriter(out, fieldnames=list(first))
        writer.writeheader()
        writer.writerow(first)
        writer.writerows(rows)
