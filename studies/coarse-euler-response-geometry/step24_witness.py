"""Conditional-mean omissions and signed local Gaussian smoothing in the step-24 program."""
import hashlib
import json
import platform
import sys
from pathlib import Path

import numpy as np
import scipy
from scipy.special import roots_hermitenorm

from tp_history import X, Y, gaussian_points


STEPS = 24
STEP = 0.15
SEED = 18017
POWER = 15
STUDY_DATA = Path(__file__).resolve().parents[2] / "data/generated/coarse-euler-response-geometry"
MODES = ("full", "forward_only", "six_queries", "half_remainder", "adaptive_10", "adaptive_30")


class History:
    def __init__(self, innovations):
        self.noise = innovations
        self.basis = np.empty_like(innovations, order="F")
        self.images = np.empty_like(innovations, order="F")
        self.rank = self.count = 0

    def project(self, x):
        a = self.basis[:, :self.rank]
        coeff = a.T @ x / len(x)
        residual = x - a @ coeff
        correction = a.T @ residual / len(x)
        return coeff + correction, residual - a @ correction

    def query(self, x, opposite, mode, k, forward):
        n = len(x)
        coeff, residual = self.project(x)
        scores = np.linalg.norm(residual, axis=0) / np.maximum(np.sqrt(n), np.linalg.norm(x, axis=0))
        initial = k == 0 and forward
        anchor = initial or (k == 1 and not forward and mode != "forward_only")
        if mode in ("full", "half_remainder"):
            admit = True
        elif mode.startswith("adaptive"):
            threshold = 0.1 if mode == "adaptive_10" else 0.3
            admit = initial or max(scores) > threshold
        else:
            admit = anchor
        opposite_basis = opposite.basis[:, :opposite.rank]
        opposite_images = opposite.images[:, :opposite.rank]
        if not admit:
            self.count += 3
            known = self.images[:, :self.rank] @ coeff
            known += opposite_basis @ (opposite_images.T @ residual / n)
            return known, residual.T @ residual / n

        result = np.empty_like(x)
        factor = 0.5 if mode == "half_remainder" and not anchor else 1.
        for j, column in enumerate(x.T):
            c, r = self.project(column)
            pivot = np.linalg.norm(r) / np.sqrt(n)
            if pivot < 1e-12:
                raise ArithmeticError("insufficient numerical pivot")
            direction = r / pivot
            z = factor * self.noise[:, self.count]
            image = z + opposite_basis @ ((opposite_images.T @ direction - opposite_basis.T @ z) / n)
            result[:, j] = self.images[:, :self.rank] @ c + pivot * image
            self.basis[:, self.rank] = direction
            self.images[:, self.rank] = image
            self.rank += 1
            self.count += 1
        return result, None

    def checks(self):
        a = self.basis[:, :self.rank]
        return float(np.max(np.abs(a.T @ a / len(a) - np.eye(self.rank)), initial=0))


def smoothing(mean, variance, order):
    nodes, weights = roots_hermitenorm(order)
    sd = np.sqrt(np.maximum(variance, 0))
    base = np.tanh(mean)
    diff = np.zeros_like(mean)
    for x, p in zip(nodes, weights):
        diff += p * (np.tanh(mean + x * sd) - base)
    return diff / np.sqrt(2*np.pi)


def signed(mean, variance, weight, backward):
    n = len(mean)
    def moment(order):
        delta = smoothing(mean, variance, order)
        return weight.T @ delta / n
    lower, upper = moment(16), moment(32)
    coefficient = 2 / (3*np.sqrt(3))
    if backward:
        allowance = coefficient * np.abs(weight).T @ variance / n
    else:
        allowance = coefficient * np.mean(np.abs(weight)) * variance
    return dict(signed=upper.tolist(), order_difference=float(np.max(np.abs(upper-lower))),
                allowance=np.asarray(allowance).tolist())


def trajectory(mode):
    n = 2**POWER
    source = gaussian_points(POWER, 2+3*(STEPS-1), SEED)
    target = gaussian_points(POWER, 3*STEPS, SEED+1)
    forward = History(target)
    backward = History(source[:, 2:])
    pre = source[:, :2] @ X
    w = np.zeros(n)
    gram_x = X.T @ X
    past_q = np.empty((n, 3*(STEPS-1)), order="F")
    past_b = np.empty_like(past_q)
    nodes = []

    for k in range(STEPS+1):
        q = np.tanh(pre)
        forward_cov = None
        if k != 1:
            raw, forward_cov = forward.query(q, backward, mode, k, True)
        past = max(0, 3*(k-1))
        qb, bb = past_q[:, :past], past_b[:, :past]
        h = raw + STEP * (bb @ (qb.T @ q / n))
        v = np.tanh(h)
        prediction = v.T @ w / n
        r = Y - prediction
        node = dict(k=k, F=prediction.tolist(), forward_rank=forward.rank,
                    backward_rank=backward.rank)
        if forward_cov is not None:
            variances = np.diag(forward_cov)
            node["forward"] = dict(cov=forward_cov.tolist(), **signed(h, variances, w, False))
        nodes.append(node)
        if k == STEPS:
            break
        if k:
            b = w[:, None] * (1-v*v) * r
            raw_u, back_cov = backward.query(b, forward, mode, k, False)
            u = raw_u + STEP*(qb @ (bb.T @ b / n))
            derivative = 1-q*q
            pre += STEP*((derivative*u) @ gram_x)
            if back_cov is not None:
                variance = np.empty_like(pre)
                for j in range(3):
                    weights = derivative*gram_x[:, j]
                    variance[:, j] = STEP**2*np.sum(weights*(weights @ back_cov), axis=1)
                node["backward"] = dict(cov=back_cov.tolist(), **signed(pre, variance, q, True))
            past_q[:, past:past+3] = q
            past_b[:, past:past+3] = b
        w += STEP * (v @ r)

    a, h = forward.basis[:, :forward.rank], forward.images[:, :forward.rank]
    b, t = backward.basis[:, :backward.rank], backward.images[:, :backward.rank]
    adjoint = float(np.max(np.abs(a.T @ t / n - h.T @ b / n), initial=0))
    return dict(mode=mode, nodes=nodes, forward_rank=forward.rank, backward_rank=backward.rank,
                orthogonality=[forward.checks(), backward.checks()], adjoint=adjoint)


def main(out):
    out.mkdir(parents=True, exist_ok=False)
    archived = json.loads((STUDY_DATA / "one-percent-a/points32768.json").read_text())
    reference = np.array(archived["nodes"][-1]["F"])
    for mode in MODES:
        r = trajectory(mode)
        r.update(points=2**POWER, source_seed=SEED, target_seed=SEED+1, step=STEP,
                 sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                 history_sha256=hashlib.sha256(Path(__file__).with_name("tp_history.py").read_bytes()).hexdigest(),
                 numpy=np.__version__, scipy=scipy.__version__, python=platform.python_version())
        endpoint = np.array(r["nodes"][-1]["F"])
        r["distance_to_full"] = float(np.linalg.norm(endpoint-reference))
        r["loss_fraction"] = float(np.sum((endpoint-Y)**2)/50)
        if mode == "full" and r["distance_to_full"] > 1e-8:
            raise ArithmeticError("full program disagrees with archived result")
        if max(*r["orthogonality"], r["adjoint"]) > 1e-8:
            raise ArithmeticError("numerical orthogonality or adjoint gate failed")
        (out / (mode+".json")).write_text(json.dumps(r, indent=2, allow_nan=False)+"\n")
        print(mode, r["forward_rank"], r["backward_rank"], endpoint, r["distance_to_full"], flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
