"""Quadrature for adaptive Gaussian queries along simultaneous two-layer tanh Euler descent."""

import argparse
import hashlib
import json
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.special import ndtri
from scipy.stats import qmc

from experiment import P, X, Y


OUT = Path(__file__).resolve().parents[2] / "data/generated/coarse-euler-response-geometry/tp-history"


def gaussian_points(size_power, dimension, seed):
    points = qmc.Sobol(dimension, scramble=True, seed=seed).random_base2(size_power)
    if not np.all((points > 0) & (points < 1)):
        raise ArithmeticError("Gaussian image of Sobol design includes an infinite endpoint")
    return np.asfortranarray(ndtri(points))


class QueryHistory:
    def __init__(self, innovations):
        self.innovations = innovations
        self.basis = np.empty_like(innovations, order="F")
        self.images = np.empty_like(innovations, order="F")
        self.rank = 0
        self.pivots = []

    def query(self, columns, opposite):
        """Apply W0 or W0.T to a three-column block, extending the observed map."""
        n = len(columns)
        result = np.empty_like(columns)
        for j, column in enumerate(columns.T):
            basis = self.basis[:, :self.rank]
            residual = column.copy()
            coefficients = np.zeros(self.rank)
            for _ in range(2):
                correction = basis.T @ residual / n
                coefficients += correction
                residual -= basis @ correction
            pivot = np.linalg.norm(residual) / np.sqrt(n)
            if pivot < 1e-12 * max(1., np.linalg.norm(column) / np.sqrt(n)):
                raise ArithmeticError("Unexpected numerically dependent query")
            direction = residual / pivot
            other_basis = opposite.basis[:, :opposite.rank]
            other_images = opposite.images[:, :opposite.rank]
            noise = self.innovations[:, self.rank]
            # The finite-rank projection enforces adjoint consistency at finite quadrature.
            image = noise + other_basis @ ((other_images.T @ direction - other_basis.T @ noise) / n)
            result[:, j] = self.images[:, :self.rank] @ coefficients + pivot * image
            self.basis[:, self.rank] = direction
            self.images[:, self.rank] = image
            self.rank += 1
            self.pivots.append(float(pivot))
        return result

    def orthogonality_error(self):
        basis = self.basis[:, :self.rank]
        return np.max(np.abs(basis.T @ basis / len(basis) - np.eye(self.rank)))


def history(kmax, step, size_power, seed):
    if kmax < 2:
        raise ValueError("This driver records both query directions and requires at least two steps")
    n = 2**size_power
    # Q0 is reused at k=1. B0 vanishes. The endpoint needs no backwards query.
    source = gaussian_points(size_power, 2 + 3*(kmax-1), seed)
    target = gaussian_points(size_power, 3*kmax, seed+1)
    forward = QueryHistory(target)
    backward = QueryHistory(source[:, 2:])
    a = source[:, :2]
    w = np.zeros(n)
    gram_x = X.T @ X
    pre = a @ X
    past_q = np.empty((n, 3*(kmax-1)), order="F")
    past_b = np.empty_like(past_q, order="F")
    trial_readout = np.zeros(n)
    defect_energy = 0.
    nodes = []
    for k in range(kmax+1):
        q = np.tanh(pre)
        if k != 1:
            raw = forward.query(q, backward)
        # Only times i=1,...,k-1 have nonzero rank updates to W.
        past = max(0,3*(k-1))
        qb = past_q[:, :past]
        bb = past_b[:, :past]
        h = raw + step * (bb @ (qb.T @ q / n))
        v = np.tanh(h)
        prediction = v.T @ w / n
        residual = Y - prediction
        ratio = float(residual @ residual / 50)
        g = 1 - (k*step)**3/18
        trial_residual = P - v.T @ trial_readout / n
        defect = trial_residual - g*P
        nodes.append(dict(k=k, F=prediction.tolist(), loss_fraction=ratio,
                          trial_residual=trial_residual.tolist(), trial_defect_norm=float(np.linalg.norm(defect))))
        if k == kmax:
            break
        defect_energy += step*(defect @ defect)
        trial_readout += step*g*(v @ P)
        if k:
            b = w[:, None] * (1-v*v) * residual
            u = backward.query(b, forward) + step * (qb @ (bb.T @ b / n))
            pre += step * (((1-q*q)*u) @ gram_x)
            past_q[:, past:past+3] = q
            past_b[:, past:past+3] = b
        w += step * (v @ residual)
    lhs = forward.basis[:, :forward.rank].T @ backward.images[:, :backward.rank] / n
    rhs = forward.images[:, :forward.rank].T @ backward.basis[:, :backward.rank] / n
    trial_norm = np.linalg.norm(trial_residual)
    root_energy = np.sqrt(defect_energy)
    loss_bound = (trial_norm + np.sqrt(3/(2-3*step))*root_energy)**2 if step < 2/3 else None
    return dict(effective_step=step, updates=kmax, points=n, source_seed=seed, target_seed=seed+1,
                numpy=np.__version__, scipy=scipy.__version__, python=platform.python_version(),
                sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                nodes=nodes, first_one_third=next((r["k"] for r in nodes if r["loss_fraction"]<1/3), None),
                trial_terminal_norm=float(trial_norm), trial_root_defect_energy=float(root_energy),
                trial_loss_bound=loss_bound, forward_pivots=forward.pivots, backward_pivots=backward.pivots,
                forward_orthogonality_error=float(forward.orthogonality_error()),
                backward_orthogonality_error=float(backward.orthogonality_error()),
                adjoint_error=float(np.max(np.abs(lhs-rhs))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", choices=("check2", "fine13", "fine15", "fine17"))
    args = parser.parse_args()
    configurations = {"check2": (2, 1.2, 15, 9264), "fine13": (13, .15, 13, 10407),
                      "fine15": (13, .15, 15, 11753), "fine17": (13, .15, 17, 13935)}
    result = history(*configurations[args.run])
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / (args.run + ".json")).write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
    print(args.run, result["nodes"][-1]["loss_fraction"], result["trial_terminal_norm"],
          result["trial_root_defect_energy"], result["forward_orthogonality_error"],
          result["backward_orthogonality_error"], result["adjoint_error"], flush=True)
