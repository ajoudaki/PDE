"""Test the joint last-update majorant on the two original quadrature designs."""
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np

from step24_witness import History, STEP, STEPS, STUDY_DATA, X, Y, gaussian_points


def conditional(history, opposite, columns):
    coefficients, residual = history.project(columns)
    known = history.images[:, :history.rank] @ coefficients
    known += opposite.basis[:, :opposite.rank] @ (
        opposite.images[:, :opposite.rank].T @ residual / len(columns)
    )
    return known, residual


def evaluate(power, seed):
    n = 2**power
    truth = json.loads((STUDY_DATA / f"one-percent-a/points{n}.json").read_text())
    source = gaussian_points(power, 2+3*(STEPS-1), seed)
    target = gaussian_points(power, 3*STEPS, seed+1)
    forward, backward = History(target), History(source[:, 2:])
    p = source[:, :2] @ X
    w = np.zeros(n)
    gram = X.T @ X
    old_q = np.empty((n, 3*(STEPS-1)), order="F")
    old_b = np.empty_like(old_q)
    prefix_error = 0.0
    for k in range(STEPS):
        q = np.tanh(p)
        if k != 1:
            raw, _ = forward.query(q, backward, "full", k, True)
        count = 3*max(k-1, 0)
        qs, bs = old_q[:, :count], old_b[:, :count]
        h = raw + STEP*(bs @ (qs.T @ q / n))
        v = np.tanh(h)
        prediction = v.T @ w / n
        prefix_error = max(prefix_error, np.linalg.norm(prediction-truth["nodes"][k]["F"]))
        r = Y-prediction
        if k:
            b = w[:, None]*(1-v*v)*r
            if k == STEPS-1:
                raw_back, dropped = conditional(backward, forward, b)
            else:
                raw_back, _ = backward.query(b, forward, "full", k, False)
            u = raw_back + STEP*(qs @ (bs.T @ b / n))
            gate = 1-q*q
            p = p + STEP*((gate*u) @ gram)
            old_q[:, count:count+3] = q
            old_b[:, count:count+3] = b
        w = w + STEP*(v @ r)

    qbar = np.tanh(p)
    raw, tail_q = conditional(forward, backward, qbar)
    hbar = raw + STEP*(old_b @ (old_q.T @ qbar/n))
    covariance = dropped.T @ dropped/n
    residual_op = np.sqrt(np.linalg.eigvalsh(covariance)[-1])
    a = np.linalg.norm(tail_q, axis=0)/np.sqrt(n)
    w_rms = np.linalg.norm(w)/np.sqrt(n)
    s2, s4, drift = [], [], np.empty_like(hbar)
    for j in range(3):
        ell = gate*gram[:, j]
        variance = STEP**2*np.einsum("ij,ij->i", ell @ covariance, ell)
        s2.append(np.mean(variance))
        s4.append(np.linalg.norm(variance)/np.sqrt(n))
        drift[:, j] = STEP*(dropped @ np.mean(ell*(1-qbar[:, j:j+1]**2), axis=0))
    s2, s4 = np.array(s2), np.array(s4)
    corrected = np.tanh(hbar+drift).T @ w/n
    plain = np.tanh(hbar).T @ w/n
    exact_design = np.array(truth["nodes"][-1]["F"])
    c = 2/(3*np.sqrt(3))
    mean_error = c*s4
    variance_ceiling = (a+mean_error)**2+s2
    coordinate_bound = w_rms*(
        430*mean_error + STEP*np.sqrt(2)*residual_op*s2 + c*variance_ceiling
    )
    ranks = [forward.rank, backward.rank]
    adjoint = np.max(np.abs(forward.basis[:, :ranks[0]].T @ backward.images[:, :ranks[1]]/n
                    - forward.images[:, :ranks[0]].T @ backward.basis[:, :ranks[1]]/n))
    checks = [float(prefix_error), float(adjoint), forward.checks(), backward.checks()]
    if max(checks)>1e-8:
        raise ArithmeticError(f"Prefix or orthogonality gate failed: {checks}")
    return dict(points=n, source_seed=seed, target_seed=seed+1, ranks=ranks,
                checks=checks, backward_residual_operator=float(residual_op),
                forward_residual_rms=a.tolist(), readout_rms=float(w_rms),
                mean_variances=s2.tolist(), rms_variances=s4.tolist(),
                full=exact_design.tolist(), plain=plain.tolist(), corrected=corrected.tolist(),
                corrected_design_discrepancy=float(np.linalg.norm(corrected-exact_design)),
                coordinate_majorants=coordinate_bound.tolist(),
                majorant_norm=float(np.linalg.norm(coordinate_bound)))


def main(output):
    data = [evaluate(power, seed) for power, seed in ((15, 18017), (16, 19147))]
    with output.open("x") as handle:
        json.dump(dict(rows=data, sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                       numpy=np.__version__, python=sys.version), handle, indent=2, allow_nan=False)
        handle.write("\n")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
