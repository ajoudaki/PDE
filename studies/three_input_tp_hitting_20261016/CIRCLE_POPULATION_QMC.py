"""Approximate Gaussian integration of the full population Euler recursion.

Scientific input: three_input_explicit_tp_geometry_20261016/RESULT.md,
equations (17)--(22), with the exactly repeated step-one forward call cached.
This is NOT a finite-width neural network: no neuron weight matrix is drawn
or trained. Each of two independent scrambled-Sobol designs integrates one
Gaussian population space. Integration resolution N is not network width.

All old lower H1 and upper Delta2 fields are retained. Their sample products
give the complete source Gram extensions. Every matrix reuse response and
every trained-matrix history term is retained. The approximation starts at
replacing Gaussian expectations by equal-weight quadrature averages.

Formal source derivatives are first-order forward-mode Jacobians with
respect to the NAMED, potentially correlated Gaussian source coordinates.
Numerical source values are injected as independent formal leaves, even when
their Gaussian law is singular. Residuals, covariance entries, and already
computed response coefficients are held fixed in these derivatives. We do
NOT differentiate the Gaussian sampler, pseudoinverse, or quadrature means.
No derivatives of finite-network parameters are evaluated.

The two initial lower coordinates are independent standard Gaussians, and
X_a=cos(angle_a)*g_1+sin(angle_a)*g_2 exactly implements the planar root law.
Source extensions use full historical empirical Grams, a scale-normalized
pseudoinverse, and a PSD square root of the empirical projection residual.
A rank loss beyond an exactly zero new field is reported as inconclusive;
no ridge, history truncation, response clipping, or finite-tail cutoff occurs.

Finite quadrature output is approximate and never self-certifies fitting.
Early-step oracle agreement, resolution/scramble replication, and tail/rank
checks specified by CIRCLE_GRID_PLAN.md must be performed externally.
In particular high-degree Gaussian tails may be missed by all sampled nodes.

Storage for the two triangular historical Jacobian lists is O(N K^2);
their full-history contractions cost O(N K^3) over a fixed horizon K
(three inputs are fixed). Dense parameter matrices are never allocated.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import resource
import sys
import time

import numpy as np
import scipy
from scipy.special import ndtri
from scipy.stats import qmc


SQRT3 = math.sqrt(3.0)
EPS = np.finfo(float).eps
SOURCE_PATH = Path(__file__).parents[1] / "three_input_explicit_tp_geometry_20261016" / "RESULT.md"


class NumericalGate(RuntimeError):
    def __init__(self, message, diagnostics=None):
        super().__init__(message)
        self.diagnostics = diagnostics or {}


def require_finite(name, *values):
    if any(not np.all(np.isfinite(value)) for value in values):
        raise NumericalGate("nonfinite_" + name)


def pad_jacobian(jacobian, dimension):
    old_dimension = jacobian.shape[-1]
    if old_dimension == dimension:
        return jacobian
    if old_dimension > dimension:
        raise ValueError("Formal source dimension cannot decrease.")
    return np.pad(jacobian, ((0, 0), (0, 0), (0, dimension - old_dimension)))


def add_transformed_jacobian(result, previous, coefficients):
    """Add coefficients[a,b] * previous[n,b,d], preserving all source axes."""
    if previous.shape[-1]:
        result[:, :, :previous.shape[-1]] += np.einsum(
            "nbd,ab->nad", previous, coefficients, optimize=True)


def concentration(values):
    """Observed contribution concentration, not a bound on unsampled tails."""
    mass = np.sum(np.abs(values).reshape(values.shape[0], -1), axis=1)
    total = float(np.sum(mass))
    if not math.isfinite(total):
        raise NumericalGate("nonfinite_tail_diagnostic")
    if total == 0:
        return {"largest_fraction": 0.0, "top_0.1_percent_fraction": 0.0,
                "max_abs_value": 0.0}
    count = max(1, math.ceil(len(mass) / 1000))
    tail_mass = float(np.sum(np.partition(mass, len(mass) - count)[-count:]))
    return {"largest_fraction": float(np.max(mass)) / total,
            "top_0.1_percent_fraction": tail_mass / total,
            "max_abs_value": float(np.max(np.abs(values)))}


def psd_square_root(covariance, name):
    covariance = (covariance + covariance.T) / 2
    require_finite(name, covariance)
    diagonal = np.diag(covariance)
    scale = float(np.max(np.abs(diagonal))) if len(diagonal) else 0.0
    if scale == 0:
        if np.any(covariance != 0):
            raise NumericalGate(name + "_zero_diagonal_nonzero_covariance")
        return np.zeros_like(covariance), {"rank": 0, "dimension": len(diagonal),
                                         "exactly_zero": True}
    values, vectors = np.linalg.eigh(covariance / scale)
    tolerance = 64 * EPS * max(1, len(values)) * max(1.0, float(np.max(values)))
    info = {"minimum_scaled_eigenvalue": float(np.min(values)),
            "maximum_scaled_eigenvalue": float(np.max(values)),
            "roundoff_tolerance": float(tolerance),
            "dimension": len(values),
            "rank": int(np.count_nonzero(values > tolerance)),
            "exactly_zero": False}
    if np.min(values) < -tolerance:
        raise NumericalGate(name + "_not_positive_semidefinite", info)
    # Only negative values within the explicitly recorded roundoff tolerance
    # are set to zero. Positive values, however small, are retained in this root.
    return vectors * np.sqrt(np.maximum(values, 0) * scale)[None, :], info


class GaussianSourceHistory:
    """Conditionally append Gaussian triples with opposite-cloud input Grams."""

    def __init__(self, standard, name):
        self.standard = standard
        self.name = name
        self.inputs = []
        self.samples = []
        self.offset = 0

    def extend(self, new_input):
        require_finite(self.name + "_input", new_input)
        sample_count = new_input.shape[0]
        new_gram = new_input.T @ new_input / sample_count
        info = {"orientation": self.name, "old_dimension": self.offset,
                "new_dimension": 3}
        if self.inputs:
            old_input = np.concatenate(self.inputs, axis=1)
            old_samples = np.concatenate(self.samples, axis=1)
            gram = old_input.T @ old_input / sample_count
            cross = old_input.T @ new_input / sample_count
            scale = np.sqrt(np.diag(gram))
            if np.any(scale <= 0):
                raise NumericalGate(self.name + "_zero_historical_variance", info)
            # SVD of the rectangular normalized input computes the same
            # Gram pseudoinverse without first squaring its condition number.
            normalized_input = old_input / scale[None, :]
            left, singular, right = np.linalg.svd(normalized_input, full_matrices=False)
            values = singular ** 2 / sample_count
            singular_tolerance = 64 * EPS * len(singular) * float(np.max(singular))
            tolerance = singular_tolerance ** 2 / sample_count
            retained = singular > singular_tolerance
            info.update({
                "history_min_correlation_eigenvalue": float(np.min(values)),
                "history_max_correlation_eigenvalue": float(np.max(values)),
                "history_rank": int(np.count_nonzero(retained)),
                "history_dimension": len(values),
                "rank_tolerance": float(tolerance),
                "singular_value_tolerance": float(singular_tolerance),
                "regression_method": "rectangular_svd_pseudoinverse",
                "discarded_eigenvalues": values[~retained].tolist(),
            })
            # Rank ambiguity is not silently regularized. Exact duplicate
            # initial forward calls were eliminated before entering this class.
            if not np.all(retained):
                raise NumericalGate(self.name + "_historical_rank_gate", info)
            coefficients = ((right[retained].T / singular[retained])
                            @ (left[:, retained].T @ new_input)) / scale[:, None]
            projected_input = old_input @ coefficients
            residual = new_input - projected_input
            innovation_covariance = residual.T @ residual / sample_count
            generated_cross = old_input.T @ projected_input / sample_count
            cross_error = float(np.max(np.abs(generated_cross - cross)))
            denominator = max(1.0, float(np.max(np.abs(cross))))
            info["relative_cross_error"] = cross_error / denominator
            info["history_condition_number"] = float(np.max(values) / np.min(values))
            if info["relative_cross_error"] > 1e-8:
                raise NumericalGate(self.name + "_regression_residual_gate", info)
            mean = old_samples @ coefficients
            reconstructed = projected_input.T @ projected_input / sample_count + innovation_covariance
            info["relative_new_covariance_error"] = (
                float(np.max(np.abs(reconstructed - new_gram)))
                / max(1.0, float(np.max(np.abs(new_gram)))))
            if info["relative_new_covariance_error"] > 1e-8:
                raise NumericalGate(self.name + "_new_covariance_gate", info)
        else:
            innovation_covariance = new_gram
            mean = np.zeros((self.standard.shape[0], 3))
        root, root_info = psd_square_root(innovation_covariance, self.name + "_innovation")
        info["innovation"] = root_info
        if root_info["rank"] < 3 and not root_info["exactly_zero"]:
            raise NumericalGate(self.name + "_innovation_rank_gate", info)
        new_samples = mean + self.standard[:, self.offset:self.offset + 3] @ root.T
        require_finite(self.name + "_source", new_samples)
        self.inputs.append(new_input)
        self.samples.append(new_samples)
        self.offset += 3
        return new_samples, info


def standard_design(power, dimension, seed):
    uniform = qmc.Sobol(d=dimension, scramble=True, seed=seed).random_base2(power)
    # Do not clip endpoints: clipping would silently truncate Gaussian tails.
    if np.any(uniform <= 0) or np.any(uniform >= 1):
        raise NumericalGate("sobol_endpoint")
    normal = ndtri(uniform)
    require_finite("normal_design", normal)
    return normal


def population_euler(angles, labels, h=0.1, power=12, seed=20261017,
                     max_steps=12, time_limit=120.0):
    """Return approximate per-step predictions plus all numerical diagnostics."""
    if not 12 <= power <= 18:
        raise ValueError("Preregistered integration powers are 12 through 18.")
    if not 1 <= max_steps <= 12:
        raise ValueError("Preregistered maximum update count is 12.")
    angle = np.asarray((0.0, *angles), dtype=float)
    y = np.asarray(labels, dtype=float)
    if angle.shape != (3,) or y.shape != (3,):
        raise ValueError("Supply two nonzero input angles and three labels.")
    if not np.all(np.isin(y, (-1, 1))):
        raise ValueError("This grid uses labels in {-1,+1}.")
    if any(abs(math.sin(angle[a] - angle[b])) <= 1e-12
           for a in range(3) for b in range(a)):
        raise ValueError("Coincident or antipodal input pair.")
    if not math.isfinite(h) or h <= 0:
        raise ValueError("Physical h must be positive and finite.")
    started = time.monotonic()
    n = 2 ** power
    tau = 2 * h / 3
    lower_seed, upper_seed = seed, seed + 1000003
    lower_standard = standard_design(power, 2 + 3 * max_steps, lower_seed)
    upper_standard = standard_design(power, 3 * max_steps, upper_seed)
    forward_sources = GaussianSourceHistory(upper_standard, "forward")
    reverse_sources = GaussianSourceHistory(lower_standard[:, 2:], "reverse")
    inputs = np.column_stack((np.cos(angle), np.sin(angle)))
    C = inputs @ inputs.T
    z1 = lower_standard[:, :2] @ inputs.T
    H1 = z1 ** 2 / SQRT3
    jz1 = np.zeros((n, 3, 0))
    jH1 = np.zeros_like(jz1)
    delta1 = np.zeros_like(z1)
    jdelta1 = np.zeros_like(jz1)
    H1_history = [H1]
    jH1_history = [jH1]
    # These time indices identify actual initialized-matrix forward queries.
    # Time one is cached exactly, not merged after taking a singular derivative.
    forward_times = [0]
    delta2_history = [None]
    jdelta2_history = [None]
    residual_history = [-y]
    result = {
        "kind": "approximate_population_gaussian_integration",
        "not_finite_width_network": True,
        "scientific_evidence_validated": False,
        "angles": angle.tolist(), "labels": y.tolist(), "h": h, "tau": tau,
        "integration_power": power, "integration_count": n,
        "scramble_seed": seed, "lower_seed": lower_seed, "upper_seed": upper_seed,
        "max_steps_requested": max_steps, "records": [],
        "stop_reason": "maximum_steps",
    }
    step = 0
    try:
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            z2, first_source_info = forward_sources.extend(H1)
            jz2 = np.broadcast_to(np.eye(3), (n, 3, 3)).copy()
            H2 = z2 ** 2 / SQRT3
            jH2 = (2 / SQRT3) * z2[:, :, None] * jz2
            w = np.zeros(n)
            jw = np.zeros((n, 1, 3))
            result["records"].append({
                "step": 0, "prediction": [0.0, 0.0, 0.0], "loss": 1.0,
                "approximate_hit": False, "source_diagnostics": [first_source_info],
                "numerical_gates_pass": True, "elapsed_seconds": time.monotonic() - started,
            })
            for step in range(1, max_steps + 1):
                if time.monotonic() - started > time_limit:
                    result["stop_reason"] = "time_limit_inconclusive"
                    break
                residual = residual_history[-1]
                w_new = w - tau * (H2 @ residual)
                jw_new = jw - tau * np.einsum(
                    "nad,a->nd", jH2, residual, optimize=True)[:, None, :]
                z1_new = z1 - tau * ((delta1 * residual) @ C)
                jz1_new = jz1 - tau * np.einsum(
                    "nbd,b,ab->nad", jdelta1, residual, C, optimize=True)
                H1_new = z1_new ** 2 / SQRT3
                jH1_new = (2 / SQRT3) * z1_new[:, :, None] * jz1_new
                require_finite("updated_lower_fields", H1_new, jH1_new, w_new, jw_new)
                H1_history.append(H1_new)
                jH1_history.append(jH1_new)
                source_diagnostics = []
                if step == 1:
                    z2_new, jz2_new = z2, jz2
                else:
                    new_forward, info = forward_sources.extend(H1_new)
                    source_diagnostics.append(info)
                    forward_times.append(step)
                    upper_dimension = forward_sources.offset
                    jw_new = pad_jacobian(jw_new, upper_dimension)
                    z2_new = new_forward.copy()
                    jz2_new = np.zeros((n, 3, upper_dimension))
                    jz2_new[:, :, -3:] = np.eye(3)
                    for old_time in range(1, step):
                        response = np.mean(
                            jH1_new[:, :, 3 * (old_time - 1):3 * old_time], axis=0)
                        pairing = H1_new.T @ H1_history[old_time] / n
                        coefficient = (response - tau * pairing
                                       * residual_history[old_time][None, :])
                        z2_new += delta2_history[old_time] @ coefficient.T
                        add_transformed_jacobian(
                            jz2_new, jdelta2_history[old_time], coefficient)
                H2_new = z2_new ** 2 / SQRT3
                jH2_new = (2 / SQRT3) * z2_new[:, :, None] * jz2_new
                delta2_new = (2 / SQRT3) * w_new[:, None] * z2_new
                jdelta2_new = (2 / SQRT3) * (
                    jw_new * z2_new[:, :, None] + w_new[:, None, None] * jz2_new)
                integrand = w_new[:, None] * H2_new
                prediction = np.mean(integrand, axis=0)
                loss = float(np.mean((prediction - y) ** 2))
                require_finite("upper_fields_and_predictions", H2_new, jH2_new,
                               delta2_new, jdelta2_new, prediction, loss)
                delta2_history.append(delta2_new)
                jdelta2_history.append(jdelta2_new)
                residual_history.append(prediction - y)
                tail = {
                    "prediction": concentration(integrand),
                    "lower_feature_energy": concentration(H1_new ** 2),
                    "upper_backward_energy": concentration(delta2_new ** 2),
                }
                record = {
                    "step": step, "prediction": prediction.tolist(), "loss": loss,
                    "approximate_hit": loss <= 0.2 - 1e-4,
                    "source_diagnostics": source_diagnostics,
                    "numerical_gates_pass": True,
                    "tail_concentration": tail,
                    "tail_concentration_warning": any(
                        d["largest_fraction"] > 0.01
                        or d["top_0.1_percent_fraction"] > 0.1
                        for d in tail.values()),
                    "lower_formal_sources": reverse_sources.offset,
                    "upper_formal_sources": forward_sources.offset,
                }
                # A requested terminal prediction does not require its reverse
                # call. Avoid declaring a valid prediction lost because a
                # strictly future update cannot be numerically integrated.
                result["records"].append(record)
                if step == max_steps:
                    record["backward_completed"] = False
                    record["elapsed_seconds"] = time.monotonic() - started
                    break
                new_reverse, info = reverse_sources.extend(delta2_new)
                source_diagnostics.append(info)
                lower_dimension = reverse_sources.offset
                jz1_new = pad_jacobian(jz1_new, lower_dimension)
                B = new_reverse.copy()
                jB = np.zeros((n, 3, lower_dimension))
                jB[:, :, -3:] = np.eye(3)
                for query_index, query_time in enumerate(forward_times):
                    coefficient = np.mean(
                        jdelta2_new[:, :, 3 * query_index:3 * (query_index + 1)], axis=0)
                    B += H1_history[query_time] @ coefficient.T
                    add_transformed_jacobian(
                        jB, jH1_history[query_time], coefficient)
                for old_time in range(1, step):
                    pairing = delta2_new.T @ delta2_history[old_time] / n
                    coefficient = (-tau * pairing
                                   * residual_history[old_time][None, :])
                    B += H1_history[old_time] @ coefficient.T
                    add_transformed_jacobian(
                        jB, jH1_history[old_time], coefficient)
                delta1_new = (2 / SQRT3) * z1_new * B
                jdelta1_new = (2 / SQRT3) * (
                    jz1_new * B[:, :, None] + z1_new[:, :, None] * jB)
                require_finite("backward_lower_fields", B, jB, delta1_new, jdelta1_new)
                record["backward_completed"] = True
                record["lower_formal_sources"] = lower_dimension
                record["elapsed_seconds"] = time.monotonic() - started
                z1, jz1, H1 = z1_new, jz1_new, H1_new
                z2, jz2, H2, jH2 = z2_new, jz2_new, H2_new, jH2_new
                w, jw = w_new, jw_new
                delta1, jdelta1 = delta1_new, jdelta1_new
    except (NumericalGate, FloatingPointError, np.linalg.LinAlgError) as error:
        result["stop_reason"] = "numerically_inconclusive"
        result["failure"] = {
            "step": step, "message": str(error),
            "diagnostics": getattr(error, "diagnostics", {}),
        }
        if result["records"] and result["records"][-1]["step"] == step:
            result["records"][-1]["backward_completed"] = False
            result["records"][-1]["backward_failure"] = result["failure"]
    result["elapsed_seconds"] = time.monotonic() - started
    result["peak_rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result["last_prediction_step"] = result["records"][-1]["step"] if result["records"] else None
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--angles", type=float, nargs=2, required=True,
                        metavar=("ALPHA", "BETA"))
    parser.add_argument("--labels", type=int, nargs=3, required=True)
    parser.add_argument("--h", type=float, default=0.1)
    parser.add_argument("--power", type=int, default=12)
    parser.add_argument("--seed", type=int, default=20261017)
    parser.add_argument("--max-steps", type=int, default=12)
    parser.add_argument("--time-limit", type=float, default=120.0)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--compare-exact-two", action="store_true",
                        help="Record errors against the study's exact two-step Wick oracle.")
    parser.add_argument("--summary", action="store_true",
                        help="Print concise diagnostics; output-dir still receives full JSON.")
    args = parser.parse_args()
    if args.output_dir:
        args.output_dir.mkdir(parents=True, exist_ok=False)
    result = population_euler(
        args.angles, args.labels, args.h, args.power, args.seed,
        args.max_steps, args.time_limit)
    if args.compare_exact_two:
        from CIRCLE_GRID_EXACT import two_steps
        angles = np.asarray((0.0, *args.angles), dtype=np.longdouble)
        C = np.cos(angles[:, None] - angles[None, :])
        exact = two_steps(
            C[None], np.asarray(args.labels, dtype=np.longdouble)[None],
            np.longdouble(str(args.h)), dtype=np.longdouble)
        exact_f, exact_loss = exact["f"], exact["loss"]
        comparison = []
        for record in result["records"]:
            if record["step"] > 2:
                continue
            step = record["step"]
            expected = np.asarray(exact_f[0, step], dtype=float)
            observed = np.asarray(record["prediction"])
            absolute = np.abs(observed - expected)
            relative = absolute / np.maximum(np.abs(expected), 1e-15)
            comparison.append({
                "step": step, "exact_prediction": expected.tolist(),
                "exact_loss": float(exact_loss[0, step]),
                "max_absolute_prediction_error": float(np.max(absolute)),
                "max_relative_prediction_error": float(np.max(relative)),
                "both_1e_4_tolerances_pass": bool(
                    np.max(absolute) <= 1e-4 and np.max(relative) <= 1e-4),
            })
        result["exact_two_step_comparison"] = comparison
        result["exact_oracle_sha256"] = hashlib.sha256(
            Path(__file__).with_name("CIRCLE_GRID_EXACT.py").read_bytes()).hexdigest()
    result["environment"] = {
        "python": sys.version, "executable": sys.executable,
        "platform": platform.platform(), "numpy": np.__version__,
        "scipy": scipy.__version__, "precision": "float64",
        "command": [sys.executable, *sys.argv],
        "working_directory": os.getcwd(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scientific_source_sha256": hashlib.sha256(SOURCE_PATH.read_bytes()).hexdigest(),
    }
    result["process_exit_status"] = 0
    rendered = json.dumps(result, indent=2, allow_nan=False)
    if args.output_dir:
        (args.output_dir / "result.json").write_text(rendered + "\n")
    if args.summary:
        print(json.dumps({
            "output_dir": str(args.output_dir), "stop_reason": result["stop_reason"],
            "failure": result.get("failure"),
            "elapsed_seconds": result["elapsed_seconds"],
            "peak_rss_kib": result["peak_rss_kib"],
            "steps": [{"step": item["step"], "loss": item["loss"],
                       "prediction": item["prediction"]}
                      for item in result["records"]],
            "exact_two_step_comparison": result.get("exact_two_step_comparison"),
        }, allow_nan=False), flush=True)
    else:
        print(rendered, flush=True)


if __name__ == "__main__":
    main()
