#!/usr/bin/env python3
"""Bounded, preregistered finite-width diagnostic; not an asymptotic test."""

import os

for _thread_variable in (
    "OPENBLAS_NUM_THREADS",
    "OMP_NUM_THREADS",
    "MKL_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
):
    os.environ[_thread_variable] = "1"

import hashlib
import json
import platform
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import solve_ivp


OUTPUT = Path("data/generated/three_input_activation_boundary_20261013/diagnostic_flow.json")
SEED = 17013
RTOL = 2e-8
ATOL = 1e-10
PER_RUN_SECONDS = 30.0
GLOBAL_SECONDS = 270.0
HORIZON = 200.0
CHECKPOINTS = np.unique(np.r_[0.0, np.geomspace(1e-5, HORIZON, 100)])


class WallBudget(Exception):
    pass


def activation(z, kind):
    if kind == "tanh2":
        t = np.tanh(z)
        return t * t, 2.0 * t * (1.0 - t * t)
    if kind == "sin2_10":
        return np.sin(10.0 * z) ** 2, 10.0 * np.sin(20.0 * z)
    raise ValueError(kind)


def unpack(state, n):
    split_a = 3 * n
    split_w = split_a + n * n
    return (
        state[:split_a].reshape(n, 3),
        state[split_a:split_w].reshape(n, n),
        state[split_w:split_w + n],
    )


def evaluate(state, n, label, first_kind, gradients=True):
    a, matrix, readout = unpack(state, n)
    u, phi1_prime = activation(a, first_kind)
    z = matrix @ u
    h, phi2_prime = activation(z, "tanh2")
    predictions = h.T @ readout / n
    residual = predictions - np.array([0.0, 0.0, label])
    loss = float(residual @ residual / 3.0)
    values = dict(a=a, matrix=matrix, readout=readout, u=u, z=z, h=h,
                  f=predictions, r=residual, loss=loss)
    if gradients:
        delta2 = readout[:, None] * phi2_prime
        delta1 = phi1_prime * (matrix.T @ delta2)
        velocity_a = -(2.0 / 3.0) * delta1 * residual[None, :]
        velocity_matrix = -(2.0 / (3.0 * n)) * (delta2 * residual[None, :]) @ u.T
        velocity_readout = -(2.0 / 3.0) * h @ residual
        dissipation = float(
            np.sum(velocity_a ** 2) / n
            + np.sum(velocity_matrix ** 2)
            + np.sum(velocity_readout ** 2) / n
        )
        values.update(delta1=delta1, delta2=delta2,
                      velocity_a=velocity_a, velocity_matrix=velocity_matrix,
                      velocity_readout=velocity_readout, dissipation=dissipation)
    return values


def orthant_search(matrix, readout, seed):
    b = matrix.T @ (readout[:, None] * matrix)
    eigenvalues, eigenvectors = np.linalg.eigh(b)
    opnorm = float(np.max(np.abs(eigenvalues)))
    n = len(readout)
    if opnorm == 0.0:
        return dict(min_search_value=0.0, min_eigenvalue=0.0,
                    min_diagonal=0.0, witness=[1.0] + [0.0] * (n - 1),
                    method="zero matrix", is_copositivity_certificate=False)
    rng = np.random.default_rng(seed)
    starts = [np.ones(n), np.maximum(eigenvectors[:, 0], 0.0),
              np.maximum(-eigenvectors[:, 0], 0.0)]
    starts.extend(rng.exponential(size=(8, n)))
    starts = [v / np.linalg.norm(v) for v in starts if np.linalg.norm(v) > 0.0]
    vectors = np.column_stack(starts)
    step = 0.45 / opnorm
    for _ in range(300):
        updated = np.maximum(vectors - step * (b @ vectors), 0.0)
        norms = np.linalg.norm(updated, axis=0)
        if np.any(norms == 0.0):
            raise ArithmeticError("orthant projection unexpectedly vanished")
        vectors = updated / norms[None, :]
    values = np.sum(vectors * (b @ vectors), axis=0)
    best = int(np.argmin(values))
    witness = vectors[:, best]
    minimum = float(values[best])
    coordinate = int(np.argmin(np.diag(b)))
    if b[coordinate, coordinate] < minimum:
        minimum = float(b[coordinate, coordinate])
        witness = np.eye(n)[coordinate]
    return dict(
        min_search_value=minimum,
        min_eigenvalue=float(eigenvalues[0]),
        min_diagonal=float(np.min(np.diag(b))),
        witness=witness.tolist(),
        method="300 projected-gradient steps, 11 positive starts, plus every coordinate",
        is_copositivity_certificate=False,
    )


def snapshot(t, state, n, label, first_kind, initial):
    values = evaluate(state, n, label, first_kind)
    d1, d2, u, h = (values[key] for key in ("delta1", "delta2", "u", "h"))
    feature_gram = h.T @ h / n
    kernel = feature_gram + (d2.T @ d2) * (u.T @ u) / (n * n)
    kernel += np.diag(np.sum(d1 * d1, axis=0) / n)
    residual = values["r"]
    residual_norm_squared = float(residual @ residual)
    kernel_dissipation = float(4.0 / 9.0 * residual @ kernel @ residual)
    rate = (float(4.0 / 3.0 * residual @ kernel @ residual / residual_norm_squared)
            if residual_norm_squared > 0.0 else None)
    return dict(
        t=float(t), loss=values["loss"],
        predictions=values["f"].tolist(), residuals=residual.tolist(),
        initial_loss_slope=-values["dissipation"] if t == 0 else None,
        instantaneous_exponential_rate=rate,
        effective_power=float(t * rate) if rate is not None else None,
        first_feature_rms=np.sqrt(np.mean(u * u, axis=0)).tolist(),
        second_feature_rms=np.sqrt(np.mean(h * h, axis=0)).tolist(),
        first_feature_motion_rms=np.sqrt(np.mean((u - initial["u"]) ** 2, axis=0)).tolist(),
        second_feature_motion_rms=np.sqrt(np.mean((h - initial["h"]) ** 2, axis=0)).tolist(),
        readout_min=float(np.min(values["readout"])),
        readout_max=float(np.max(values["readout"])),
        readout_negative_fraction=float(np.mean(values["readout"] < 0.0)),
        readout_rms=float(np.linalg.norm(values["readout"]) / np.sqrt(n)),
        feature_gram_min_eigenvalue=float(np.linalg.eigvalsh(feature_gram)[0]),
        tangent_gram_min_eigenvalue=float(np.linalg.eigvalsh(kernel)[0]),
        dissipation=values["dissipation"],
        kernel_dissipation_discrepancy=abs(kernel_dissipation - values["dissipation"]),
        accumulated_dissipation=float(state[-1]),
        energy_defect=float(values["loss"] + state[-1] - initial["loss"]),
    )


def classify(records, initial_loss):
    threshold = 1e-14 * max(1.0, initial_loss)
    usable = [p for p in records if p["t"] > 0 and p["loss"] > threshold]
    if len(usable) < 5:
        return dict(classification="inconclusive", reason="too few points above loss floor")
    end = usable[-1]["t"]
    starts = [i for i, p in enumerate(usable) if p["t"] <= end / 4.0]
    if not starts:
        return dict(classification="inconclusive", reason="less than fourfold time span")
    window = usable[starts[-1]:]
    if len(window) < 5:
        return dict(classification="inconclusive", reason="too few points in time window")
    rates = np.array([p["instantaneous_exponential_rate"] for p in window])
    powers = np.array([p["effective_power"] for p in window])
    rate_cv = float(np.std(rates) / max(np.mean(rates), np.finfo(float).tiny))
    power_cv = float(np.std(powers) / max(np.mean(powers), np.finfo(float).tiny))
    first_decreased = all(
        window[-1]["first_feature_rms"][a] < window[0]["first_feature_rms"][a]
        for a in (0, 1)
    )
    if first_decreased and np.all((powers >= 0.8) & (powers <= 2.0)) and power_cv <= 0.35:
        classification = "finite_window_collapse_screen"
    elif rate_cv <= 0.20 and powers[-1] >= 2.0 * powers[0]:
        classification = "finite_window_regular_rate_screen"
    else:
        classification = "inconclusive"
    return dict(
        classification=classification, t_start=window[0]["t"], t_end=end,
        number_of_points=len(window), rate_cv=rate_cv, power_cv=power_cv,
        power_min=float(np.min(powers)), power_max=float(np.max(powers)),
        rate_min=float(np.min(rates)), rate_max=float(np.max(rates)),
        both_zero_sample_first_features_decreased=bool(first_decreased),
        meaning="finite-window diagnostic only; neither asymptotic nor probability evidence",
    )


def run_configuration(n, label, first_kind, global_start):
    start = time.perf_counter()
    rng = np.random.default_rng(SEED)
    a = rng.normal(size=(n, 3))
    matrix = rng.normal(size=(n, n)) / np.sqrt(n)
    state = np.r_[a.ravel(), matrix.ravel(), np.zeros(n), 0.0]
    initial = evaluate(state, n, label, first_kind)
    records = [snapshot(0.0, state, n, label, first_kind, initial)]
    time_now = 0.0
    nfev = 0
    status = "horizon_reached"
    message = ""

    def rhs(t, packed):
        if time.perf_counter() - start > PER_RUN_SECONDS:
            raise WallBudget("per-run wall cap")
        if time.perf_counter() - global_start > GLOBAL_SECONDS:
            raise WallBudget("global wall cap")
        val = evaluate(packed, n, label, first_kind)
        return np.r_[val["velocity_a"].ravel(), val["velocity_matrix"].ravel(),
                     val["velocity_readout"], val["dissipation"]]

    for checkpoint in CHECKPOINTS[1:]:
        try:
            solution = solve_ivp(
                rhs, (time_now, float(checkpoint)), state,
                method="DOP853", rtol=RTOL, atol=ATOL,
                t_eval=[float(checkpoint)],
            )
        except WallBudget as error:
            status, message = "wall_cap", str(error)
            break
        nfev += solution.nfev
        if not solution.success:
            status, message = "solver_failure", solution.message
            break
        state = solution.y[:, -1]
        time_now = float(checkpoint)
        point = snapshot(time_now, state, n, label, first_kind, initial)
        records.append(point)
        if not np.all(np.isfinite(state)):
            status = "invalid_nonfinite"
            break
        if point["loss"] <= 1e-16 * max(1.0, initial["loss"]):
            status = "loss_floor"
            break

    final = evaluate(state, n, label, first_kind)
    scale = max(1.0, initial["loss"])
    max_defect = max(abs(p["energy_defect"]) for p in records)
    loss_increases = np.diff([p["loss"] for p in records])
    max_increase = float(max(0.0, np.max(loss_increases))) if len(loss_increases) else 0.0
    max_identity_error = max(p["kernel_dissipation_discrepancy"] for p in records)
    valid = (
        np.all(np.isfinite(state))
        and max_defect <= 2e-5 * scale
        and max_increase <= 1e-7 * scale
        and status not in ("solver_failure", "invalid_nonfinite")
    )
    return dict(
        n=n, label=label, seed=SEED, phi1=first_kind, phi2="tanh2",
        status=status, message=message, time_attained=time_now, rhs_evaluations=nfev,
        wall_seconds=time.perf_counter() - start,
        initial_loss=initial["loss"], final_loss=final["loss"],
        numerical_validity=dict(
            passes_internal_gates=bool(valid), max_energy_defect=max_defect,
            normalized_max_energy_defect=max_defect / scale,
            max_sampled_loss_increase=max_increase,
            max_kernel_dissipation_discrepancy=max_identity_error,
            tolerance_replication_performed=False,
        ),
        finite_window=classify(records, initial["loss"]),
        orthant_diagnostic=orthant_search(final["matrix"], final["readout"], SEED + n),
        records=records,
        final_state=dict(A=final["a"].tolist(), W=final["matrix"].tolist(),
                         w=final["readout"].tolist()),
    )


def main():
    global_start = time.perf_counter()
    configurations = [
        (n, label, activation_name)
        for n in (24, 48)
        for label in (1.0, 10.0)
        for activation_name in ("tanh2", "sin2_10")
    ]
    output = dict(
        design="fixed eight-trajectory canonical diagnostic; no statistical or asymptotic claim",
        method="scipy.solve_ivp DOP853 with integrated dissipation",
        rtol=RTOL, atol=ATOL, requested_horizon=HORIZON,
        per_run_seconds=PER_RUN_SECONDS, global_seconds=GLOBAL_SECONDS,
        thread_environment={key: os.environ.get(key) for key in (
            "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS")},
        environment=dict(python=platform.python_version(), numpy=np.__version__,
                         scipy=scipy.__version__, platform=platform.platform()),
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        runs=[], skipped=[],
    )
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    for config in configurations:
        if time.perf_counter() - global_start >= GLOBAL_SECONDS:
            output["skipped"].append(dict(configuration=config, reason="global wall cap"))
            continue
        run = run_configuration(*config, global_start)
        output["runs"].append(run)
        summary = {key: run[key] for key in (
            "n", "label", "phi1", "status", "time_attained", "final_loss", "wall_seconds")}
        summary["classification"] = run["finite_window"]["classification"]
        summary["valid"] = run["numerical_validity"]["passes_internal_gates"]
        summary["orthant_search"] = run["orthant_diagnostic"]["min_search_value"]
        summary["readout_min"] = run["records"][-1]["readout_min"]
        print(json.dumps(summary), flush=True)
        output["total_wall_seconds"] = time.perf_counter() - global_start
        OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    output["total_wall_seconds"] = time.perf_counter() - global_start
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(OUTPUT), "total_wall_seconds": output["total_wall_seconds"],
                      "completed_runs": len(output["runs"]), "skipped": len(output["skipped"])}),
          flush=True)


if __name__ == "__main__":
    main()
