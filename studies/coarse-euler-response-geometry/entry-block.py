"""Endpoint comparisons on the two frozen Gaussian designs for the trained triplet."""
import json
import sys
from pathlib import Path

import numpy as np

from experiment import X, Y
from gaussian_capture import StableHistory, rms
from normalized_suffix import tanh_secant
from tp_history import gaussian_points


def readout_cap(k):
    # Certified at step four, then advanced by the readout energy inequality.
    return np.sqrt(.82**2 + (k - 4) * 150 / 31)


def evaluate(power, archive):
    n, d, steps = 2**power, .15, 24
    seed = {13: 28003, 14: 29009}[power]
    source = gaussian_points(power, 290, seed)
    forward = StableHistory(gaussian_points(power, 288, seed + 1)[:, :72])
    backward = StableHistory(source[:, 2:74])
    p = source[:, :2] @ X
    q = np.tanh(p)
    h = forward.apply(q, backward)
    w = np.zeros(n)
    oldq = np.empty((n, 69), order="F")
    oldb = np.empty_like(oldq, order="F")
    features, readouts, diagnostics = [], [], []
    for k in range(steps + 1):
        v = np.tanh(h)
        features.append(v)
        readouts.append(w)
        r = Y - v.T @ w / n
        if k == steps:
            break
        a = np.linalg.norm(r)
        direction, z = r / a, d * a
        b = w[:, None] * (1 - v*v)
        j = 3 * max(k - 1, 0)
        qq, bb = oldq[:, :j], oldb[:, :j]
        u = backward.apply(b, forward) + d * qq @ (bb.T @ b / n) if k else np.zeros_like(q)
        c = (1-q*q) * u
        dp = (c * direction) @ (X.T @ X)
        dq = tanh_secant(p, z*dp) * dp
        next_q = np.tanh(p + z*dp)
        raw = forward.apply(dq, backward) if k else np.zeros_like(q)
        dh = raw + d * bb @ (qq.T @ dq / n) + (b * direction) @ (q.T @ next_q / n)
        dv = tanh_secant(h, z*dh) * dh
        dw = v @ direction
        new_w = w + z*dw
        response = (v.T @ dw + dv.T @ new_w) / n
        gq, gb = q.T @ q / n, b.T @ b / n
        tangent = v.T @ v / n + gb*gq + (c.T @ c / n)*(X.T @ X)
        linear = direction - d * tangent @ direction
        correction = np.array([dv.T @ dw / n,
                    np.mean(w[:, None] * (dv - (1-v*v)*dh), axis=0) / z,
                    np.mean(u * (dq - (1-q*q)*dp), axis=0) / z,
                    np.diag((b.T @ (b * direction) / n) @ (q.T @ dq / n))])
        if np.linalg.norm(response-tangent@direction-z*correction.sum(axis=0)) > 2e-10:
            raise ArithmeticError("Signed curvature identity failed")
        middle = np.sqrt(max(0., np.sum(gb*gq*direction[:, None]*direction)))
        allowance = (rms(dw)*rms(dh) + 2/(3*np.sqrt(3))*(
            np.mean(abs(w[:, None])*dh**2, axis=0) + np.mean(abs(u)*dp**2, axis=0))
            + rms(b)*middle*rms(dq))
        rate = np.linalg.norm(direction-d*response)
        diagnostics.append(dict(k=k, rate=rate, linear=np.linalg.norm(linear),
            signed_terms=correction.tolist(), separate=np.linalg.norm(linear)+d*z*np.linalg.norm(correction,axis=1).sum(),
            absolute=np.linalg.norm(linear)+d*z*np.linalg.norm(allowance)))
        if k:
            oldq[:, j:j+3], oldb[:, j:j+3] = q, b*r
        q, p, h, w = next_q, p + z*dp, h + z*dh, new_w
    rates = np.array([row["rate"] for row in diagnostics])
    if np.max(np.abs(rates-archive["rates"][:steps])) > 2e-9:
        raise ArithmeticError("Archived rate comparison failed")
    cuts = []
    terminal = features[-1].T @ readouts[-1] / n
    adj = features[-1].copy()
    forcing = np.zeros(3)
    for k in reversed(range(steps)):
        v = features[k]
        gain = adj.T @ v / n
        forcing += d * gain @ Y
        adj -= d * v @ gain.T
        if not 4 <= k <= 13:
            continue
        restored = forcing + adj.T @ readouts[k] / n
        if np.linalg.norm(restored-terminal) > 1e-9:
            raise ArithmeticError("Backward reconstruction failed")
        cap = readout_cap(k)
        start = np.linalg.norm(np.abs(Y)+cap)/np.linalg.norm(Y)
        if rms(readouts[k]) > cap or start*np.prod(rates[k:]) < np.linalg.norm(r)/np.linalg.norm(Y)-1e-10:
            raise ArithmeticError("Cut estimates inconsistent")
        lo, hi = 0., 1.
        for _ in range(52):
            mid = (lo+hi)/2
            if start*np.prod(rates[k:]+d*mid) <= .1:
                lo = mid
            else:
                hi = mid
        norm = np.sqrt(np.linalg.eigvalsh(adj.T@adj/n)[-1])
        cuts.append(dict(k=k, cap=cap, start_fraction=start, rate_product=np.prod(rates[k:]),
            response_tolerance=lo, forced_error=np.linalg.norm(Y-forcing),
            residual_readout_cost=cap*norm, backward_total=np.linalg.norm(Y-forcing)+cap*norm))
    return dict(points=n, seed=seed, endpoint=terminal.tolist(), diagnostics=diagnostics, cuts=cuts[::-1])


if __name__ == "__main__":
    out = Path(sys.argv[1])
    power = int(sys.argv[2])
    frozen = json.loads((out.parent / f"normalized-curvature-{2**power}.json").read_text())
    result = evaluate(power, frozen)
    with out.open("x") as f:
        json.dump(result, f, indent=2, allow_nan=False)
