"""Conditional expectation of the full velocity at fixed-bank parameters."""
import numpy as np
from numpy.polynomial.hermite import hermgauss


def moments(z0, cov, w, order):
    nodes, weights = hermgauss(order)
    weights /= np.sqrt(np.pi)
    rows = len(w)
    vmean = np.empty_like(z0)
    umean = np.empty_like(z0)
    beta = np.empty(3)
    gv = np.empty((3, 3))
    gu = np.empty((3, 3))
    for i in range(3):
        vi = np.tanh(z0[:, i, None] + np.sqrt(2*cov[i, i])*nodes)
        gi = 1 - vi**2
        ui = w[:, None]*gi
        vmean[:, i] = vi @ weights
        umean[:, i] = ui @ weights
        beta[i] = w @ ((-2*vi*gi) @ weights) / rows
        gv[i, i] = np.mean((vi**2) @ weights)
        gu[i, i] = np.mean((ui**2) @ weights)
        for j in range(i):
            shared = cov[i, j] / np.sqrt(cov[i, i]) if cov[i, i] > 0 else 0.
            shifted = np.sqrt(2)*shared*nodes
            fresh = np.sqrt(2*max(0., cov[j, j] - shared**2))*nodes
            prod_v = 0.
            prod_u = 0.
            for a in range(order):
                vj = np.tanh(z0[:, j, None] + shifted[a] + fresh)
                prod_v += weights[a]*(vi[:, a] @ (vj @ weights)) / rows
                prod_u += weights[a]*((w*ui[:, a]) @ ((1-vj**2) @ weights)) / rows
            gv[i, j] = gv[j, i] = prod_v
            gu[i, j] = gu[j, i] = prod_u
    return vmean, umean, beta, gv, gu


def velocity_error(H, Z, w, p, q, reverse_mean, X, y, order=12):
    """RMS bottom/readout and HS middle block velocity discrepancies."""
    n = len(w)
    tail = H-p @ (p.T @ H)
    vmean, umean, beta, gv, gu = moments(Z, tail.T @ tail/n, w, order)
    r = y - w @ vmean/n
    vold = np.tanh(Z)
    bold = w[:, None]*(1-vold**2)
    rold = y - w @ vold/n
    old_dw = vold @ rold
    read_sq = r @ gv @ r + (old_dw @ (old_dw - 2*(vmean @ r)))/n
    gh = H.T @ H/n
    mid_sq = (r @ (gh*gu) @ r + rold @ (gh*(bold.T @ bold/n)) @ rold
              - 2*r @ (gh*(umean.T @ bold/n)) @ rold)
    cm = reverse_mean(umean) + tail*beta
    qtu = q.T @ umean
    noise = gu-qtu.T @ qtu/n
    gate = 1-H**2
    dmean = (gate*(cm*r-reverse_mean(bold)*rold)) @ X.T
    fresh_sq = r @ (noise*(gate.T @ gate/n)*(X.T @ X)) @ r
    bottom_sq = np.mean(np.sum(dmean**2, axis=1))+fresh_sq
    squared = np.array([bottom_sq, mid_sq, read_sq, fresh_sq])
    if squared.min() < -1e-8:
        raise ValueError(f'negative squared velocity {squared}')
    return (2/3)*np.sqrt(np.maximum(squared, 0.))
