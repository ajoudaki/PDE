#!/usr/bin/env python3
"""Execute CORRELATED_SCREEN_PROTOCOL.md once; finite-time evidence only."""

import os

THREAD_VARIABLES = (
    "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
    "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS",
)
for _name in THREAD_VARIABLES:
    os.environ[_name] = "1"

import datetime
import hashlib
import json
import platform
import shlex
import sys
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import solve_ivp


STUDY = "three_input_activation_boundary_20261013"
ROOT = Path(__file__).resolve().parents[2]
PROTOCOL = Path(__file__).with_name("CORRELATED_SCREEN_PROTOCOL.md")
SEED = 271013
RTOL, ATOL = 2e-8, 1e-10
HORIZON = 200.0
CHECKPOINTS = np.unique(np.r_[0.0, np.geomspace(1e-5, HORIZON, 100)])
GLOBAL_SECONDS = 480.0
SCREEN_SECONDS, VALIDATION_SECONDS = 30.0, 45.0
EARLY_FIT_RATIO = 1e-12


class WallBudget(Exception):
    pass


def activation(z, kind):
    if kind == "tanh":
        t = np.tanh(z)
        return t, 1.0 - t * t
    if kind in ("tanh2", "one_plus_tanh2"):
        t = np.tanh(z)
        return (t * t + (kind == "one_plus_tanh2")), 2.0 * t * (1.0 - t * t)
    if kind == "sin2_10":
        return np.sin(10.0 * z) ** 2, 10.0 * np.sin(20.0 * z)
    raise ValueError(kind)


def geometries():
    # Columns are the normalized input vectors x_a/sqrt(d). Planar vectors
    # are embedded in R^3 to match all underlying Gaussian draws exactly.
    result = [("orthogonal", np.eye(3))]
    for name, angles in (("planar_60", (0, 60, 120)), ("planar_30", (0, 30, 60))):
        theta = np.deg2rad(angles)
        result.append((name, np.vstack([np.cos(theta), np.sin(theta), np.zeros(3)])))
    gram = np.full((3, 3), 0.8)
    np.fill_diagonal(gram, 1.0)
    result.append(("equicorrelated_08", np.linalg.cholesky(gram).T))
    return result


def configurations():
    choices = (
        ("tanh", "tanh", [20.0, -10.0, 15.0]),
        ("tanh", "tanh", [0.0, 0.0, 20.0]),
        ("sin2_10", "tanh2", [0.0, 0.0, 20.0]),
        ("tanh2", "one_plus_tanh2", [0.0, 0.0, 20.0]),
    )
    return [dict(screen_order=4 * gi + ci, geometry=name, X=x.tolist(),
                 phi1=p1, phi2=p2, labels=labels, n=48, seed=SEED,
                 rtol=RTOL, atol=ATOL, per_run_seconds=SCREEN_SECONDS)
            for gi, (name, x) in enumerate(geometries())
            for ci, (p1, p2, labels) in enumerate(choices)]


def unpack(state, n):
    first, second = 3 * n, 3 * n + n * n
    return state[:first].reshape(n, 3), state[first:second].reshape(n, n), state[second:second+n]


def evaluate(state, config, gradients=True):
    n = config["n"]
    x = np.asarray(config["X"])
    a, matrix, readout = unpack(state, n)
    z1 = a @ x
    u, prime1 = activation(z1, config["phi1"])
    z2 = matrix @ u
    h, prime2 = activation(z2, config["phi2"])
    predictions = h.T @ readout / n
    residual = predictions - np.asarray(config["labels"])
    values = dict(A=a, W=matrix, w=readout, z1=z1, z2=z2, u=u, h=h,
                  f=predictions, r=residual, loss=float(residual @ residual / 3.0))
    if gradients:
        delta2 = readout[:, None] * prime2
        delta1 = prime1 * (matrix.T @ delta2)
        velocity_a = -(2.0 / 3.0) * (delta1 * residual[None, :]) @ x.T
        velocity_matrix = -(2.0 / (3.0 * n)) * (delta2 * residual[None, :]) @ u.T
        velocity_readout = -(2.0 / 3.0) * h @ residual
        dissipation = float(np.sum(velocity_a ** 2) / n + np.sum(velocity_matrix ** 2)
                            + np.sum(velocity_readout ** 2) / n)
        values.update(delta1=delta1, delta2=delta2, velocity_a=velocity_a,
                      velocity_matrix=velocity_matrix, velocity_readout=velocity_readout,
                      dissipation=dissipation)
    return values


def gradient_check():
    """Four deterministic directions per activation pair, nonorthogonal X."""
    checks = []
    for index in range(4):
        config = dict(configurations()[12 + index], n=7)
        rng = np.random.default_rng(19001 + index)
        n = config["n"]
        state = np.r_[rng.normal(size=3*n), rng.normal(size=n*n) / np.sqrt(n),
                      rng.normal(size=n), 0.0]
        values = evaluate(state, config)
        gradient = np.r_[-values["velocity_a"].ravel() / n,
                         -values["velocity_matrix"].ravel(),
                         -values["velocity_readout"] / n, 0.0]
        blocks = [(0, 3*n), (3*n, 3*n+n*n), (3*n+n*n, 3*n+n*n+n), (0, len(state)-1)]
        for block_name, (lo, hi) in zip(("A", "W", "w", "all"), blocks):
            direction = np.zeros_like(state)
            direction[lo:hi] = rng.normal(size=hi-lo)
            direction /= np.linalg.norm(direction)
            analytic = float(gradient @ direction)
            epsilon = 1e-5
            plus = evaluate(state + epsilon * direction, config, False)["loss"]
            minus = evaluate(state - epsilon * direction, config, False)["loss"]
            finite_difference = (plus - minus) / (2.0 * epsilon)
            error = abs(analytic - finite_difference)
            threshold = 2e-6 * (1.0 + abs(analytic) + abs(finite_difference))
            checks.append(dict(phi1=config["phi1"], phi2=config["phi2"], block=block_name,
                               analytic=analytic, finite_difference=finite_difference,
                               absolute_error=error, threshold=threshold,
                               passed=bool(np.isfinite(error) and error <= threshold)))
    return dict(passed=all(c["passed"] for c in checks), epsilon=1e-5,
                geometry="equicorrelated_08", nonzero_readout=True, n=7, checks=checks)


def snapshot(t, state, config, initial):
    val = evaluate(state, config)
    n, x = config["n"], np.asarray(config["X"])
    u, h, d1, d2, residual = (val[k] for k in ("u", "h", "delta1", "delta2", "r"))
    gram1, gram2 = u.T @ u / n, h.T @ h / n
    kernel = gram2 + (d2.T @ d2) * (u.T @ u) / (n*n) + (d1.T @ d1) * (x.T @ x) / n
    kernel_dissipation = float(4.0 / 9.0 * residual @ kernel @ residual)
    velocity_dissipation = val["dissipation"]
    rate = velocity_dissipation / val["loss"] if val["loss"] > 0 else None
    scale = 1.0 + abs(kernel_dissipation) + abs(velocity_dissipation)
    return dict(t=float(t), loss=val["loss"], normalized_loss=val["loss"] / initial["loss"],
                predictions=val["f"].tolist(), residuals=residual.tolist(),
                instantaneous_rate=rate, effective_power=float(t*rate) if rate is not None else None,
                first_feature_gram_min_eigenvalue=float(np.linalg.eigvalsh(gram1)[0]),
                second_feature_gram_min_eigenvalue=float(np.linalg.eigvalsh(gram2)[0]),
                tangent_gram_min_eigenvalue=float(np.linalg.eigvalsh(kernel)[0]),
                first_feature_rms=np.sqrt(np.mean(u*u, axis=0)).tolist(),
                second_feature_rms=np.sqrt(np.mean(h*h, axis=0)).tolist(),
                first_feature_motion_rms=np.sqrt(np.mean((u-initial["u"])**2, axis=0)).tolist(),
                second_feature_motion_rms=np.sqrt(np.mean((h-initial["h"])**2, axis=0)).tolist(),
                readout_min=float(np.min(val["w"])), readout_max=float(np.max(val["w"])),
                readout_negative_fraction=float(np.mean(val["w"] < 0)),
                readout_zero_fraction=float(np.mean(val["w"] == 0)),
                readout_positive_fraction=float(np.mean(val["w"] > 0)),
                readout_rms=float(np.linalg.norm(val["w"]) / np.sqrt(n)),
                parameter_frobenius_norms={k: float(np.linalg.norm(val[k])) for k in ("A", "W", "w")},
                dissipation=velocity_dissipation, kernel_dissipation=kernel_dissipation,
                kernel_dissipation_discrepancy=abs(kernel_dissipation-velocity_dissipation),
                normalized_kernel_discrepancy=abs(kernel_dissipation-velocity_dissipation)/scale,
                accumulated_dissipation=float(state[-1]),
                energy_defect=float(val["loss"] + state[-1] - initial["loss"]))


def finite_values(value):
    if isinstance(value, dict):
        return all(finite_values(v) for v in value.values())
    if isinstance(value, (tuple, list)):
        return all(finite_values(v) for v in value)
    if isinstance(value, (int, float, np.number)):
        return bool(np.isfinite(value))
    return value is not None


def classify(records, valid, status):
    final = records[-1]
    result = dict(classification="inconclusive", observed_endpoint=final["t"],
                  horizon_reached=status == "horizon_reached", incomplete=status in ("wall_cap", "solver_failure", "invalid_nonfinite"),
                  candidate_plateau=False, candidate_slow_window=False, regular_rate_window=False,
                  meaning="finite-window screen only; no asymptotic or probability conclusion")
    if not valid:
        result["reason"] = "numerical validity gate failed"
        return result
    if final["normalized_loss"] <= EARLY_FIT_RATIO:
        result["classification"] = "early_fitting"
        return result
    result["candidate_plateau"] = final["normalized_loss"] >= 1e-5 and final["instantaneous_rate"] <= 1e-4
    usable = [p for p in records if p["t"] > 0 and p["normalized_loss"] > 1e-14]
    if usable:
        starts = [i for i, p in enumerate(usable) if p["t"] <= usable[-1]["t"] / 4.0]
        if starts:
            window = usable[starts[-1]:]
            rates = np.asarray([p["instantaneous_rate"] for p in window])
            powers = np.asarray([p["effective_power"] for p in window])
            rate_cv = float(np.std(rates) / max(np.mean(rates), np.finfo(float).tiny))
            power_cv = float(np.std(powers) / max(np.mean(powers), np.finfo(float).tiny))
            result.update(t_start=window[0]["t"], t_end=window[-1]["t"], points=len(window),
                          rate_cv=rate_cv, power_cv=power_cv, power_min=float(np.min(powers)),
                          power_max=float(np.max(powers)), rate_min=float(np.min(rates)), rate_max=float(np.max(rates)),
                          candidate_slow_window=bool(np.all((powers >= 0.2) & (powers <= 3.0)) and power_cv <= 0.35),
                          regular_rate_window=bool(rate_cv <= 0.20 and powers[-1] >= 2.0*powers[0]))
    for flag in ("candidate_plateau", "candidate_slow_window", "regular_rate_window"):
        if result[flag]:
            result["classification"] = flag
            break
    return result


def run_configuration(config, global_start):
    start = time.perf_counter()
    n = config["n"]
    rng = np.random.default_rng(config["seed"])
    state = np.r_[rng.normal(size=3*n), rng.normal(size=n*n)/np.sqrt(n), np.zeros(n), 0.0]
    initial = evaluate(state, config)
    records = [snapshot(0, state, config, initial)]
    current_time, evaluations = 0.0, 0
    status, message = "horizon_reached", "requested physical horizon reached"

    def rhs(t, packed):
        nonlocal evaluations
        now = time.perf_counter()
        if now-global_start >= GLOBAL_SECONDS:
            raise WallBudget("global numerical runtime cap")
        if now-start >= config["per_run_seconds"]:
            raise WallBudget("per-run wall cap")
        evaluations += 1
        val = evaluate(packed, config)
        return np.r_[val["velocity_a"].ravel(), val["velocity_matrix"].ravel(),
                     val["velocity_readout"], val["dissipation"]]

    for checkpoint in CHECKPOINTS[1:]:
        try:
            solution = solve_ivp(rhs, (current_time, float(checkpoint)), state, method="DOP853",
                                 rtol=config["rtol"], atol=config["atol"], t_eval=[float(checkpoint)])
            if not solution.success:
                status, message = "solver_failure", solution.message
                break
            proposed_state = solution.y[:, -1]
            if not np.all(np.isfinite(proposed_state)):
                status, message = "invalid_nonfinite", "nonfinite state at proposed checkpoint"
                break
            point = snapshot(checkpoint, proposed_state, config, initial)
            if not finite_values(point):
                status, message = "invalid_nonfinite", "nonfinite checkpoint diagnostic"
                break
            state, current_time = proposed_state, float(checkpoint)
            records.append(point)
            if point["normalized_loss"] <= EARLY_FIT_RATIO:
                status, message = "early_fitting", "normalized loss <= 1e-12 at a checkpoint"
                break
        except WallBudget as error:
            status, message = "wall_cap", str(error)
            break
        except Exception as error:
            status, message = "solver_failure", repr(error)
            break

    final = evaluate(state, config)
    scale = max(1.0, initial["loss"])
    max_defect = max(abs(p["energy_defect"]) for p in records)
    increases = np.diff([p["loss"] for p in records])
    max_increase = float(max(0.0, np.max(increases))) if len(increases) else 0.0
    max_identity = max(p["normalized_kernel_discrepancy"] for p in records)
    all_finite = bool(np.all(np.isfinite(state)) and all(finite_values(p) for p in records))
    valid = bool(all_finite and max_defect <= 2e-5*scale and max_increase <= 1e-7*scale
                 and max_identity <= 1e-10 and status not in ("solver_failure", "invalid_nonfinite"))
    return dict(configuration=config, status=status, message=message, time_attained=current_time,
                rhs_evaluations=evaluations, wall_seconds=time.perf_counter()-start,
                initial_loss=initial["loss"], terminal_normalized_loss=records[-1]["normalized_loss"],
                numerical_validity=dict(passes_internal_gates=valid, all_finite=all_finite,
                    max_energy_defect=max_defect, normalized_max_energy_defect=max_defect/scale,
                    max_sampled_loss_increase=max_increase, normalized_max_kernel_discrepancy=max_identity),
                finite_window=classify(records, valid, status), records=records,
                final_state={k: final[k].tolist() for k in ("A", "W", "w")},
                final_accumulated_dissipation=float(state[-1]))


def tolerance_comparison(screen, tight):
    result = dict(screen_run=screen["run_id"], tolerance_run=tight["run_id"])
    if not all(r["numerical_validity"]["passes_internal_gates"] for r in (screen, tight)):
        return dict(result, classification="numerically_inconclusive", reason="internal validity gate failed")
    if screen["status"] == "early_fitting" or tight["status"] == "early_fitting":
        return dict(result, classification="fitted_not_rate_replication",
                    reason="at least one run stopped at the precommitted fitting floor")
    common = sorted(set(p["t"] for p in screen["records"]) & set(p["t"] for p in tight["records"]))
    if not common or common[-1] == 0:
        return dict(result, classification="numerically_inconclusive", reason="no positive common checkpoint")
    endpoint = common[-1]
    left = next(p for p in screen["records"] if p["t"] == endpoint)
    right = next(p for p in tight["records"] if p["t"] == endpoint)
    loss_difference = abs(left["normalized_loss"]-right["normalized_loss"])
    loss_limit = max(1e-9, 0.02*max(left["normalized_loss"], right["normalized_loss"]))
    rate_difference = abs(left["instantaneous_rate"]-right["instantaneous_rate"])
    rate_limit = max(1e-8, 0.05*max(left["instantaneous_rate"], right["instantaneous_rate"]))
    passed = loss_difference <= loss_limit and rate_difference <= rate_limit
    return dict(result, classification="tolerance_agreement" if passed else "numerically_inconclusive",
                common_horizon=endpoint, full_requested_horizon=endpoint == HORIZON,
                normalized_losses=[left["normalized_loss"], right["normalized_loss"]],
                instantaneous_rates=[left["instantaneous_rate"], right["instantaneous_rate"]],
                loss_difference=loss_difference, loss_threshold=loss_limit,
                rate_difference=rate_difference, rate_threshold=rate_limit, passed=passed)


def main():
    timestamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output_dir = ROOT / "data" / "generated" / STUDY / ("correlated_screen_" + timestamp)
    output_dir.mkdir(parents=True, exist_ok=False)
    source = Path(__file__).read_bytes()
    protocol = PROTOCOL.read_bytes()
    (output_dir / "CORRELATED_SCREEN.py").write_bytes(source)
    (output_dir / "CORRELATED_SCREEN_PROTOCOL.md").write_bytes(protocol)
    try:
        from threadpoolctl import threadpool_info
        native_threads = threadpool_info()
    except ImportError:
        native_threads = "threadpoolctl unavailable; all native thread environment variables fixed at one"
    configs = configurations()
    campaign = dict(design="fixed 16-screen and at most 8-validation campaign; no asymptotic claim",
                    command=shlex.join([sys.executable] + sys.argv), cwd=os.getcwd(),
                    created_utc=timestamp, output_directory=str(output_dir),
                    source_sha256=hashlib.sha256(source).hexdigest(),
                    protocol_sha256=hashlib.sha256(protocol).hexdigest(),
                    environment=dict(python=platform.python_version(), numpy=np.__version__,
                                     scipy=scipy.__version__, platform=platform.platform(),
                                     thread_environment={k: os.environ[k] for k in THREAD_VARIABLES},
                                     native_thread_pools=native_threads),
                    method="float64 DOP853; integrated dissipation; shared trained A, W, w",
                    requested_horizon=HORIZON, checkpoints=CHECKPOINTS.tolist(),
                    limits=dict(screen_count=16, validation_count=8, total_numerical_seconds=GLOBAL_SECONDS,
                                screen_seconds=SCREEN_SECONDS, validation_seconds=VALIDATION_SECONDS),
                    planar_embedding="R^3 with zero third input coordinate; common Gaussian A/W arrays across geometries",
                    configurations=configs, runs=[], skipped=[], selection=[], tolerance_comparisons=[])
    global_start = time.perf_counter()
    campaign["gradient_check"] = gradient_check()

    def save():
        campaign["total_numerical_wall_seconds"] = time.perf_counter()-global_start
        (output_dir / "campaign.json").write_text(json.dumps(campaign, indent=2, allow_nan=False) + "\n")

    def execute(config, run_id, role, parent=None):
        if time.perf_counter()-global_start >= GLOBAL_SECONDS:
            campaign["skipped"].append(dict(run_id=run_id, role=role, parent=parent,
                                            configuration=config, reason="global numerical runtime cap"))
            save()
            return None
        run = run_configuration(config, global_start)
        run.update(run_id=run_id, role=role, parent=parent)
        (output_dir / (run_id + ".json")).write_text(json.dumps(run, indent=2, allow_nan=False) + "\n")
        summary = {k: run[k] for k in ("run_id", "role", "parent", "configuration", "status", "message",
                   "time_attained", "rhs_evaluations", "wall_seconds", "terminal_normalized_loss",
                   "numerical_validity", "finite_window")}
        summary["terminal_instantaneous_rate"] = run["records"][-1]["instantaneous_rate"]
        campaign["runs"].append(summary)
        save()
        compact = {k: summary[k] for k in ("run_id", "status", "time_attained", "wall_seconds", "terminal_normalized_loss", "terminal_instantaneous_rate")}
        compact.update(classification=run["finite_window"]["classification"], valid=run["numerical_validity"]["passes_internal_gates"])
        print(json.dumps(compact), flush=True)
        return run

    print(json.dumps(dict(output=str(output_dir), gradient_check_passed=campaign["gradient_check"]["passed"])), flush=True)
    if not campaign["gradient_check"]["passed"]:
        campaign["terminal_reason"] = "gradient check failed; no scientific trajectories started"
        save()
        return
    if isinstance(native_threads, list) and any(p["num_threads"] != 1 for p in native_threads):
        campaign["terminal_reason"] = "single CPU thread gate failed; no scientific trajectories started"
        save()
        return
    screened = []
    for config in configs:
        run = execute(config, "screen_%02d" % config["screen_order"], "screen")
        if run is not None:
            screened.append(run)
    selected = []
    for tanh_group in (True, False):
        eligible = [r for r in screened if r["numerical_validity"]["passes_internal_gates"]
                    and r["terminal_normalized_loss"] > EARLY_FIT_RATIO
                    and ((r["configuration"]["phi1"], r["configuration"]["phi2"]) == ("tanh", "tanh")) == tanh_group]
        eligible.sort(key=lambda r: (-r["terminal_normalized_loss"], r["configuration"]["screen_order"]))
        selected.extend(eligible[:2])
    campaign["selection"] = [dict(run_id=r["run_id"], terminal_normalized_loss=r["terminal_normalized_loss"],
                                   attained_horizon=r["time_attained"], status=r["status"]) for r in selected]
    save()
    for original in selected:
        config = original["configuration"]
        tight_config = dict(config, rtol=RTOL/10, atol=ATOL/10, per_run_seconds=VALIDATION_SECONDS)
        tight = execute(tight_config, original["run_id"] + "_tight", "tolerance_validation", original["run_id"])
        if tight is not None:
            campaign["tolerance_comparisons"].append(tolerance_comparison(original, tight))
        large_config = dict(config, n=96, seed=SEED+1, per_run_seconds=VALIDATION_SECONDS)
        execute(large_config, original["run_id"] + "_width96", "width_sensitivity", original["run_id"])
    campaign["terminal_reason"] = "precommitted campaign complete; no additional branch authorized"
    if campaign["skipped"] or any(r["message"] == "global numerical runtime cap" for r in campaign["runs"]):
        campaign["terminal_reason"] = "global numerical runtime cap; all remaining authorized cases preserved as skipped"
    save()
    print(json.dumps(dict(output=str(output_dir), runs=len(campaign["runs"]), skipped=len(campaign["skipped"]),
                          total_numerical_wall_seconds=campaign["total_numerical_wall_seconds"],
                          terminal_reason=campaign["terminal_reason"])), flush=True)


if __name__ == "__main__":
    main()
