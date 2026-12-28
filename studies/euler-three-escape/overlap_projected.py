"""Euler for the original loss projected onto the currently observed row functions."""
import argparse

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.special import ndtri

from overlap_bank import conditional_mean
from overlap_defect import moments
from overlap_integration import ConditionalActions, ROOT, X, Y, smallest, write


def run(rows, h, seed, spacing, order=12, off_grid=False):
    nsteps = round(18/h)
    stride = round(spacing/h) if spacing else 0
    if rows < 16 or rows & (rows-1) or spacing < 0 or not np.isclose(stride*h, spacing):
        raise ValueError('invalid integration resolution')
    cap = 3*(nsteps+2)
    fwd = ConditionalActions(rows, cap, seed+1)
    rev = ConditionalActions(rows, cap, seed+2, extra=2)
    A = ndtri(np.clip(rev.sobol[:, :2], np.finfo(float).tiny, 1-np.finfo(float).eps))
    H = np.tanh(A @ X)
    V = np.tanh(fwd.apply(H, rev, 0.))
    rev.apply((V @ Y)[:, None]*(1-V**2), fwd, 0.)
    w = np.zeros(rows)
    phist = np.empty((rows, 3*nsteps), order='F')
    bhist = np.empty_like(phist)
    nodes, weights = hermgauss(order)
    weights /= np.sqrt(np.pi)
    monitors = {round(t/h) for t in (0, .6, 1.2, 1.8, 2.4, 3, 4, 8, 12, 18)}
    if off_grid and stride:
        monitors.update(k for k in range(round(4/h)+1)
                        if k % stride in {stride//2, stride-1})
    records = []
    for k in range(nsteps+1):
        t = k*h
        H = np.tanh(A @ X)
        ph, pb = phist[:, :3*k], bhist[:, :3*k]
        memory = pb @ (ph.T @ H/rows)
        if stride and k and k < nsteps and k % stride == 0:
            V = np.tanh(fwd.apply(H, rev, 1e-10)+memory)
            rev.apply(w[:, None]*(1-V**2), fwd, 1e-10)
        p, q = fwd.basis[:, :fwd.size], rev.basis[:, :rev.size]
        z = conditional_mean(H, fwd, rev, fwd.size, rev.size)+memory
        e = H-p @ (p.T @ H)
        K = e.T @ e/rows
        vbar = np.empty_like(z)
        ubar = np.empty_like(z)
        beta = np.empty(3)
        for i in range(3):
            tanh = np.tanh(z[:, i, None]+np.sqrt(2*K[i, i])*nodes)
            gate = 1-tanh**2
            vbar[:, i] = tanh @ weights
            ubar[:, i] = w*(gate @ weights)
            beta[i] = w @ ((-2*tanh*gate) @ weights)/rows
        r = Y-w @ vbar/rows
        cbar = conditional_mean(ubar, rev, fwd, rev.size, fwd.size)
        cbar += ph @ (pb.T @ ubar/rows)+beta*e
        if k in monitors:
            vcheck, ucheck, bcheck, gv, gu = moments(z, K, w, order)
            if not all(np.allclose(x1, x2, rtol=5e-13, atol=5e-13)
                       for x1, x2 in [(vcheck,vbar),(ucheck,ubar),(bcheck,beta)]):
                raise ArithmeticError('inconsistent scalar and bivariate integrations')
            qtu = q.T @ ubar
            cov_lower = gu - qtu.T @ qtu/rows
            gates = 1-H**2
            loss_in_slope = (r @ (gv - vbar.T @ vbar/rows) @ r
                             + r @ ((gu-ubar.T @ ubar/rows)*(H.T @ H/rows)) @ r
                             + r @ (cov_lower*(gates.T @ gates/rows)*(X.T @ X)) @ r)
            if loss_in_slope < -1e-9:
                raise ArithmeticError('negative orthogonal energy')
            records.append(dict(k=k, time=t, residual=np.linalg.norm(r),
                                gram=smallest(gv), missing_velocity=(2/3)*np.sqrt(max(0., loss_in_slope)),
                                forward=fwd.size, reverse=rev.size))
        if k == nsteps:
            break
        A += (2*h/3)*(((1-H**2)*cbar*r) @ X.T)
        w += (2*h/3)*(vbar @ r)
        phist[:, 3*k:3*k+3] = H
        bhist[:, 3*k:3*k+3] = (2*h/3)*ubar*r
    return records


if __name__ == '__main__':
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('folder')
    parser.add_argument('rows', type=int)
    parser.add_argument('h', type=float)
    parser.add_argument('seed', type=int)
    parser.add_argument('spacing', type=float)
    parser.add_argument('--off-grid', action='store_true')
    a = parser.parse_args()
    dest = ROOT/a.folder
    dest.mkdir(parents=True, exist_ok=True)
    result = run(a.rows, a.h, a.seed, a.spacing, off_grid=a.off_grid)
    write(dest/f'{a.rows}-{a.h}-{a.seed}-{a.spacing}.csv', result)
    print(result[-1], flush=True)
