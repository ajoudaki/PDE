"""Evaluate the canonical Gaussian law at the first trained-feature node."""

import argparse
import csv
import json
import platform
from pathlib import Path

import numpy as np
import scipy
from numpy.polynomial.hermite import hermgauss
from scipy.special import ndtri
from scipy.stats import qmc


INPUTS = np.array([[1.0, 0.0], [0.0, 1.0], [0.6, 0.8]])
GRAM = INPUTS @ INPUTS.T
TARGET = np.array([3.0, 4.0, -5.0])
DEFAULT_OUTPUT = (
    Path(__file__).resolve().parents[2]
    / "data/generated/euler-three-escape/triplet-two-steps"
)


def hermite_grid(order, dimension):
    nodes, weights = hermgauss(order)
    nodes = nodes * np.sqrt(2.0)
    weights = weights / np.sqrt(np.pi)
    grid = np.meshgrid(*([nodes] * dimension), indexing="ij")
    mass = np.meshgrid(*([weights] * dimension), indexing="ij")
    return np.stack(grid, axis=-1).reshape(-1, dimension), np.prod(mass, axis=0).ravel()


def initial_moments(order):
    lower, p = hermite_grid(order, 2)
    features = np.tanh(lower @ INPUTS.T)
    gates = 1.0 - features**2
    q = features.T @ (p[:, None] * features)
    upper, t = hermite_grid(order, 3)
    y = upper @ np.linalg.cholesky(q).T
    v = np.tanh(y)
    u = (v @ TARGET)[:, None] * (1.0 - v**2)
    k = v.T @ (t[:, None] * v)
    r = u.T @ (t[:, None] * u)
    b = np.linalg.solve(q, y.T @ (t[:, None] * u))

    reverse_mean = features @ b
    mean_gated = gates * reverse_mean
    lower_mean = TARGET @ (GRAM * (mean_gated.T @ (p[:, None] * mean_gated))) @ TARGET
    lower_innovation = TARGET @ (GRAM * r * (gates.T @ (p[:, None] * gates))) @ TARGET
    middle = TARGET @ (q * r) @ TARGET

    # Leading H_2-H_0 divided by eta squared is a random affine function of Gamma.
    coef = gates[:, :, None] * GRAM[None, :, :] * (gates * TARGET)[:, None, :]
    mean_change = np.einsum("iab,ib->ia", coef, reverse_mean)
    projected = features @ np.linalg.solve(q, features.T @ (p[:, None] * mean_change))
    remainder = mean_change - projected
    leading = remainder.T @ (p[:, None] * remainder)
    leading += np.einsum("i,iab,bc,idc->ad", p, coef, r, coef, optimize=True)
    return {
        "Q": q, "K": k, "R": r, "B": b, "K_times_target": k @ TARGET,
        "initial_hard_readout": TARGET @ k @ TARGET,
        "initial_readout_lambda_min": np.linalg.eigvalsh(k)[0],
        "C_lower_mean": lower_mean, "C_lower_innovation": lower_innovation,
        "C_middle": middle, "innovation_leading_gram": leading,
        "innovation_leading_eigenvalues": np.linalg.eigvalsh(leading),
    }


def sobol_gaussian(dimension, log2_points, seed):
    unit = qmc.Sobol(dimension, scramble=True, seed=seed).random_base2(log2_points)
    # Scrambled finite-bit Sobol nets can contain zero. Use bin midpoints in that case.
    unit[unit == 0.0] = 0.5 / (2**30)
    return ndtri(unit)


def evaluate_step(h, initial, lower, upper):
    eta = 2.0 * h / 3.0
    q, k, r, b = (initial[name] for name in ("Q", "K", "R", "B"))
    residual = TARGET - eta * (k @ TARGET)
    z = lower[:, :2] @ INPUTS.T
    features = np.tanh(z)
    gates = 1.0 - features**2
    reverse = features @ b + lower[:, 2:] @ np.linalg.cholesky(r).T
    trained_features = np.tanh(z + eta**2 * ((residual * gates * reverse) @ GRAM))
    change = trained_features - features

    # Regress only the change to avoid cancellation in the innovation of order eta^4.
    cross_change = change.T @ features / len(lower)
    projected_change = np.linalg.solve(q, cross_change.T).T
    remainder = change - features @ projected_change.T
    innovation = remainder.T @ remainder / len(lower)
    trained_memory = (q + cross_change) * (eta**2 * residual)
    response = ((1.0 - trained_features**2).T @ gates / len(lower)) * GRAM
    response *= eta**2 * residual

    y = upper[:, :3] @ np.linalg.cholesky(q).T
    v = np.tanh(y)
    u = (v @ TARGET)[:, None] * (1.0 - v**2)
    gaussian_field = y + y @ projected_change.T
    gaussian_field += upper[:, 3:] @ np.linalg.cholesky(innovation).T
    without_response = gaussian_field + u @ trained_memory.T
    trained = np.tanh(without_response + u @ response.T)
    readout = eta * (v @ (TARGET + residual))

    # Anchor the two small changes to their initial Gauss–Hermite expectations.
    prediction = eta * (k @ (TARGET + residual)) + (trained - v).T @ readout / len(upper)
    change = trained - v
    cross = change.T @ v / len(upper)
    gram = k + cross + cross.T + change.T @ change / len(upper)
    dropped = np.tanh(without_response) @ TARGET
    initial_hard = v @ TARGET
    dropped_hard = initial["initial_hard_readout"] + np.mean(
        (dropped - initial_hard) * (dropped + initial_hard)
    )
    row = {
        "f1": prediction[0], "f2": prediction[1], "f3": prediction[2],
        "mse": np.mean((TARGET - prediction)**2),
        "hard_readout": TARGET @ gram @ TARGET, "hard_drop_response": dropped_hard,
        "readout_lambda_min": np.linalg.eigvalsh(gram)[0],
        "innovation_trace": np.trace(innovation),
    }
    for j, value in enumerate(np.linalg.eigvalsh(innovation), start=1):
        row[f"innovation_eigenvalue_{j}"] = value
    return row


def write_rows(path, rows):
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", nargs="+", type=float, default=[.03, .06, .12, .25, .5])
    parser.add_argument("--hermite-order", type=int, default=99)
    parser.add_argument("--log2-points", type=int, default=18)
    parser.add_argument("--replicates", type=int, default=4)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    if not all(np.isfinite(h) and h > 0 for h in args.steps):
        parser.error("Steps must be finite and positive.")
    if args.hermite_order < 3 or args.log2_points < 3 or args.replicates < 1:
        parser.error("Cubature requires order >= 3, log2 points >= 3, and at least one replicate.")
    initial = initial_moments(args.hermite_order)
    records = []
    for rep in range(args.replicates):
        lower = sobol_gaussian(5, args.log2_points, 10 + rep)
        upper = sobol_gaussian(6, args.log2_points, 30 + rep)
        for h in args.steps:
            values = evaluate_step(h, initial, lower, upper)
            records.append({
                "h": h, "eta": 2 * h / 3, "replicate": rep,
                "lower_seed": 10 + rep, "upper_seed": 30 + rep, **values,
            })
    summaries = []
    for h in args.steps:
        runs = [row for row in records if row["h"] == h]
        summary = {"h": h, "eta": 2 * h / 3}
        metric_names = [key for key in runs[0] if key not in (
            "h", "eta", "replicate", "lower_seed", "upper_seed",
        )]
        for key in metric_names:
            vals = [row[key] for row in runs]
            summary[key] = np.mean(vals)
            summary[f"{key}_range"] = np.ptp(vals)
        summaries.append(summary)
    args.output.mkdir(parents=True, exist_ok=True)
    write_rows(args.output / "replicates.csv", records)
    write_rows(args.output / "summary.csv", summaries)
    metadata = {
        "python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
        "steps": args.steps, "hermite_order": args.hermite_order,
        "points_per_integral_per_replicate": 2**args.log2_points, "replicates": args.replicates,
        "initial": {key: np.asarray(value).tolist() for key, value in initial.items()},
    }
    (args.output / "initial_and_run.json").write_text(json.dumps(metadata, indent=2) + "\n")


if __name__ == "__main__":
    main()
