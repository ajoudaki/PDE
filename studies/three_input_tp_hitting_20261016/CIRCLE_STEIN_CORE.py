"""Direct weighted integration of the derivative-free population Euler law.

Scientific specification: GEOMETRY_FAST_RESULT.md equations (3.1)--(3.3).
``N`` is an integration record count, never a neural-network width. No dense
connectivity, covariance inverse, polynomial expansion or source derivative
array is formed. The two positive rules need not have equal record counts.

``solve(..., steps=K)`` records physical times 0,...,K, including the terminal
backward response. Lower nodes start with two independent initial Gaussian
coordinates, followed by the reverse-source innovations. Upper nodes contain
only forward-source innovations. Supply at least 2+3*K lower columns and
3*max(1,K) upper columns. Weights are Gaussian integration weights as supplied:
they are neither normalized nor clipped. All arithmetic is float64.

The returned ``geometry[population]`` contains ``labels``, ``gram`` and
``normalized_gram``. Labels are (field, time, sample), with sample=None for 1
and w. Lower fields are 1 and, at every time, Z1,H1,B,D1; upper fields are 1
and w,Z2,H2,D2. Normalization divides G_ij by sqrt((1+G_ii)(1+G_jj)).
``source_grams['forward']`` is the complete H1-producer Gram and
``source_grams['reverse']`` the complete D2-producer Gram, both including time
zero and the exactly cached forward time one. Source factors use those same
rows and independent Gaussian-coordinate columns. ``source_cross`` contains
Gaussian-source/physical-response and independent-coordinate/response Grams.

The callback receives ``callback(event, result)`` after each completed time,
after a prediction whose backward construction may still fail, and on error.
Events have kind 'prediction', 'step', or 'error'; their record is compact and
JSON-compatible. ``result`` is live and must not be mutated. Final geometry is
assembled on return; ``state`` exposes completed physical response arrays and
QR objects for diagnostics. A failed step is retained as an incomplete record.
Completed records retain the exact historical H1/H1 and D2/D2 coefficient
blocks used by the recurrence for frozen-function replay at new points.

Optional newest-block averaging integrates the prediction and reverse Stein
cross exactly over the newly introduced forward Gaussian coordinates. It is
disabled by default and must be recorded as a separate refinement. It does
not alter pointwise responses or anchor any result to a reference trajectory.
Other producer and physical Grams remain direct positive-rule integrations.
No numerical result produced here is automatically scientifically validated.
"""

from __future__ import annotations

import math
import time
from typing import Callable

import numpy as np


SQRT3 = math.sqrt(3.0)
EPS = np.finfo(np.float64).eps


class NumericalGate(RuntimeError):
    """A failed numerical check, with enough context for a partial report."""

    def __init__(self, message, diagnostics=None):
        super().__init__(message)
        self.diagnostics = diagnostics or {}


def require_finite(name, *values):
    if any(not np.all(np.isfinite(value)) for value in values):
        raise NumericalGate("nonfinite_" + name)


def weighted_inner(left, right, weights):
    return left.T @ (weights[:, None] * right)


def normalized_gram(gram):
    scale = np.sqrt(1.0 + np.maximum(np.diag(gram), 0.0))
    return (gram / scale[:, None]) / scale[None, :]


def concentration(values, weights):
    """Observed energy concentration; not a certificate for unobserved tails."""
    energy = weights * np.sum(values * values, axis=1)
    require_finite("energy_diagnostic", energy)
    total = float(np.sum(energy))
    if total == 0:
        return {"largest_fraction": 0.0, "top_0.1_percent_fraction": 0.0,
                "max_absolute_value": 0.0}
    count = max(1, math.ceil(len(energy) / 1000))
    top = np.partition(energy, len(energy) - count)[-count:]
    return {"largest_fraction": float(np.max(energy)) / total,
            "top_0.1_percent_fraction": float(np.sum(top)) / total,
            "max_absolute_value": float(np.max(np.abs(values)))}


class ProducerQR:
    """Causal twice-reorthogonalized weighted producer QR.

    Q stores sqrt(weight)*e, so Q.T@Q=I and U=e@R. Exact duplicate calls
    should use cached coefficients. An unproved dependence is never silently
    accepted: a positive residual below the roundoff gate raises NumericalGate.
    An exactly zero field adds no direction. A declared exact alias can be
    supplied to append() and is checked by exact array equality.
    """

    def __init__(self, weights, max_rank, name, *, qr_rtol=128 * EPS,
                 orthogonality_tol=1e-10, reconstruction_tol=1e-10):
        self.weights = np.asarray(weights, dtype=np.float64)
        self.sqrt_weights = np.sqrt(self.weights)
        self.Q = np.empty((len(weights), max_rank), order="F")
        self.rank = 0
        self.name = name
        self.qr_rtol = float(qr_rtol)
        self.orthogonality_tol = float(orthogonality_tol)
        self.reconstruction_tol = float(reconstruction_tol)
        self.history = []
        self.coefficients = []
        self.diagnostics = []

    def evaluate(self, coefficient):
        """Evaluate e @ coefficient in the producer population."""
        if coefficient.shape[0] != self.rank:
            raise ValueError("Producer coefficient dimension does not match rank.")
        return (self.Q[:, :self.rank] @ coefficient) / self.sqrt_weights[:, None]

    def append(self, producers, *, aliases=None):
        producers = np.asarray(producers, dtype=np.float64)
        require_finite(self.name + "_producer", producers)
        if producers.ndim != 2 or len(producers) != len(self.weights):
            raise ValueError("Producer arrays must have one row per integration node.")
        old_rank = self.rank
        coefficients = np.zeros((self.Q.shape[1], producers.shape[1]))
        info = {"orientation": self.name, "old_rank": old_rank,
                "columns": [], "method": "weighted_MGS_two_reorthogonalizations"}
        for j in range(producers.shape[1]):
            producer = producers[:, j]
            alias = None if aliases is None else aliases[j]
            if alias is not None:
                if not np.array_equal(producer, self.history[alias]):
                    raise ValueError("Declared producer alias is not exactly identical.")
                cached = self.coefficients[alias]
                coefficients[:len(cached), j] = cached
                info["columns"].append({"column": j, "exact_alias": int(alias),
                                        "innovation_norm": 0.0})
                continue
            weighted = producer * self.sqrt_weights
            scale = float(np.linalg.norm(weighted))
            require_finite(self.name + "_producer_norm", scale)
            if scale == 0:
                if np.any(producer != 0):
                    raise NumericalGate(self.name + "_producer_underflow", {"column": j})
                info["columns"].append({"column": j, "exact_zero": True,
                                        "innovation_norm": 0.0})
                continue
            # Normalize before projection so every dot product uses bounded
            # vectors. Never subtract historical covariance matrices.
            residual = weighted / scale
            projected = np.zeros(self.rank)
            basis = self.Q[:, :self.rank]
            for _ in range(2):
                correction = basis.T @ residual
                projected += correction
                residual -= basis @ correction
            relative_norm = float(np.linalg.norm(residual))
            tolerance = self.qr_rtol * max(1, self.rank)
            column_info = {"column": j, "producer_norm": scale,
                           "relative_innovation_norm": relative_norm,
                           "innovation_norm": relative_norm * scale,
                           "roundoff_gate": tolerance}
            info["columns"].append(column_info)
            if relative_norm <= tolerance:
                raise NumericalGate(self.name + "_unresolved_positive_innovation", info)
            if self.rank == self.Q.shape[1] or self.rank >= len(self.weights):
                raise NumericalGate(self.name + "_basis_capacity", info)
            direction = residual / relative_norm
            overlap = basis.T @ direction
            orthogonality = float(np.max(np.abs(overlap))) if overlap.size else 0.0
            norm_error = abs(float(direction @ direction) - 1.0)
            column_info["orthogonality_error"] = max(orthogonality, norm_error)
            if max(orthogonality, norm_error) > self.orthogonality_tol:
                raise NumericalGate(self.name + "_orthogonality_gate", info)
            coefficients[:self.rank, j] = projected * scale
            coefficients[self.rank, j] = relative_norm * scale
            reconstruction = basis @ projected + direction * relative_norm
            reconstruction_error = float(np.linalg.norm(weighted / scale - reconstruction))
            column_info["relative_reconstruction_error"] = reconstruction_error
            if reconstruction_error > self.reconstruction_tol:
                raise NumericalGate(self.name + "_reconstruction_gate", info)
            self.Q[:, self.rank] = direction
            self.rank += 1
        coefficients = coefficients[:self.rank].copy()
        for j in range(producers.shape[1]):
            # Views refer to immutable completed history blocks supplied by solve.
            self.history.append(producers[:, j])
            self.coefficients.append(coefficients[:, j].copy())
        info["rank"] = self.rank
        info["added_rank"] = self.rank - old_rank
        self.diagnostics.append(info)
        return coefficients, info


class PhysicalHistory:
    """Complete historical physical Gram, extended by direct positive dots."""

    def __init__(self, weights, capacity):
        self.weights = weights
        self.values = np.empty((len(weights), capacity), order="F")
        self.gram = np.zeros((capacity, capacity))
        self.labels = []
        self.count = 0
        self.blocks = {}
        self.append(np.ones((len(weights), 1)), [("1", None, None)])

    def append(self, values, labels):
        start, end = self.count, self.count + values.shape[1]
        weighted = self.weights[:, None] * values
        cross = self.values[:, :start].T @ weighted
        diagonal = values.T @ weighted
        require_finite("physical_gram", cross, diagonal)
        self.gram[:start, start:end] = cross
        self.gram[start:end, :start] = cross.T
        self.gram[start:end, start:end] = diagonal
        self.values[:, start:end] = values
        self.labels.extend(labels)
        self.count = end
        return self.values[:, start:end]

    def add_fields(self, step, fields):
        names, values, labels, widths = [], [], [], []
        for name, value in fields:
            value = value[:, None] if value.ndim == 1 else value
            names.append(name)
            values.append(value)
            widths.append(value.shape[1])
            labels.extend((name, step, None if name == "w" else j)
                          for j in range(value.shape[1]))
        start = self.count
        self.append(np.concatenate(values, axis=1), labels)
        for name, width in zip(names, widths):
            self.blocks[name, step] = slice(start, start + width)
            start += width

    def field(self, name, step):
        return self.values[:, self.blocks[name, step]]

    def output(self):
        gram = self.gram[:self.count, :self.count].copy()
        return {"labels": list(self.labels), "gram": gram,
                "normalized_gram": normalized_gram(gram)}


def _rule(nodes, weights, minimum_dimension, name):
    nodes = np.asarray(nodes, dtype=np.float64)
    weights = np.asarray(weights, dtype=np.float64)
    if nodes.ndim != 2 or nodes.shape[1] < minimum_dimension:
        raise ValueError(f"{name} nodes need at least {minimum_dimension} columns.")
    if weights.shape != (len(nodes),) or not len(nodes):
        raise ValueError(f"{name} weights need exactly one entry per node.")
    require_finite(name + "_rule", nodes, weights)
    if np.any(weights <= 0):
        raise ValueError("Integration weights must be strictly positive; no clipping is applied.")
    return nodes, weights


def solve(angles, labels, h, steps, lower_nodes, lower_weights, upper_nodes,
          upper_weights, *, callback: Callable | None = None, time_limit=None,
          qr_rtol=128 * EPS, orthogonality_tol=1e-10,
          reconstruction_tol=1e-10, keep_state=True, conditional_newest=False):
    """Evaluate the unchanged full-history law; see module documentation."""
    angle = np.asarray(angles, dtype=np.float64)
    y = np.asarray(labels, dtype=np.float64)
    if angle.shape != (3,) or y.shape != (3,):
        raise ValueError("Pass three full circle angles and three labels.")
    require_finite("model", angle, y)
    if not math.isfinite(h) or h <= 0 or int(steps) != steps or steps < 0:
        raise ValueError("h must be positive and finite; steps a nonnegative integer.")
    steps = int(steps)
    lower_nodes, lower_weights = _rule(lower_nodes, lower_weights, 2 + 3 * steps, "lower")
    upper_nodes, upper_weights = _rule(upper_nodes, upper_weights, 3 * max(1, steps), "upper")
    inputs = np.column_stack((np.cos(angle), np.sin(angle)))
    C = inputs @ inputs.T
    if any(abs(math.sin(angle[a] - angle[b])) <= 1e-12
           for a in range(3) for b in range(a)):
        raise ValueError("Inputs must be pairwise nonparallel and non-antiparallel.")
    tau = 2 * h / 3
    started = time.monotonic()
    lower = PhysicalHistory(lower_weights, 1 + 12 * (steps + 1))
    upper = PhysicalHistory(upper_weights, 1 + 10 * (steps + 1))
    qr_options = {"qr_rtol": qr_rtol, "orthogonality_tol": orthogonality_tol,
                  "reconstruction_tol": reconstruction_tol}
    forward = ProducerQR(lower_weights, 3 * max(1, steps), "forward", **qr_options)
    reverse = ProducerQR(upper_weights, 3 * steps, "reverse", **qr_options)
    forward_factors, reverse_factors = [], []
    forward_times, reverse_times = [], []
    residuals = []
    result = {"kind": "derivative_free_population_gaussian_integration",
              "scientific_evidence_validated": False, "not_finite_width_network": True,
              "angles": angle.tolist(), "labels": y.tolist(), "h": float(h), "tau": tau,
              "steps_requested": steps, "records": [], "precision": "float64",
              "conditional_newest": bool(conditional_newest),
              "integration_counts": [len(lower_nodes), len(upper_nodes)],
              "weight_sums": [float(lower_weights.sum()), float(upper_weights.sum())],
              "stop_reason": "maximum_steps", "failure": None}
    result["state"] = {"lower": lower, "upper": upper, "forward": forward,
                       "reverse": reverse, "residuals": residuals,
                       "forward_factors": forward_factors, "reverse_factors": reverse_factors}

    def emit(kind, record):
        if callback is not None:
            callback({"kind": kind, "step": record["step"], "record": record}, result)

    step = 0
    try:
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            Z1 = lower_nodes[:, :2] @ inputs.T
            H1 = Z1 * Z1 / SQRT3
            w = np.zeros(len(upper_nodes))
            D1 = np.zeros_like(Z1)
            for step in range(steps + 1):
                if time_limit is not None and time.monotonic() - started > time_limit:
                    result["stop_reason"] = "time_limit_inconclusive"
                    break
                if step:
                    old_residual = residuals[-1]
                    w = w - tau * (H2 @ old_residual)
                    Z1 = Z1 - tau * ((D1 * old_residual) @ C)
                    H1 = Z1 * Z1 / SQRT3
                require_finite("Euler_update", Z1, H1, w)
                forward_old_rank = forward.rank
                if step == 1:
                    # Exact simultaneous-Euler identity: D1_0=0, H1_1=H1_0.
                    if not np.array_equal(H1, lower.field("H1", 0)):
                        raise NumericalGate("initial_forward_cache_identity")
                    factor_H = forward_factors[0].copy()
                    info_H = {"orientation": "forward", "exact_time_alias": 0,
                              "rank": forward.rank, "added_rank": 0}
                    G = initial_G
                else:
                    factor_H, info_H = forward.append(H1)
                    G = upper_nodes[:, :forward.rank] @ factor_H
                    if step == 0:
                        initial_G = G.copy()
                forward_factors.append(factor_H)
                forward_times.append(step)
                Z2 = G.copy()
                new_rank = forward.rank - forward_old_rank
                conditional_Z2 = (upper_nodes[:, :forward_old_rank] @ factor_H[:forward_old_rank]
                                  if new_rank else Z2.copy())
                if reverse.rank:
                    stein_forward = weighted_inner(lower_nodes[:, 2:2 + reverse.rank], H1, lower_weights)
                    reuse_forward = reverse.evaluate(stein_forward)
                    Z2 += reuse_forward
                    conditional_Z2 += reuse_forward
                else:
                    stein_forward = np.zeros((0, 3))
                HH = np.empty((0, 3))
                if step > 1:
                    old_H = np.concatenate([lower.field("H1", t) for t in range(1, step)], axis=1)
                    old_D = np.concatenate([upper.field("D2", t) for t in range(1, step)], axis=1)
                    old_r = np.concatenate(residuals[1:step])
                    HH = weighted_inner(old_H, H1, lower_weights)
                    learned_forward = -tau * old_D @ (old_r[:, None] * HH)
                    Z2 += learned_forward
                    conditional_Z2 += learned_forward
                H2 = Z2 * Z2 / SQRT3
                D2 = (2 / SQRT3) * w[:, None] * Z2
                if conditional_newest and new_rank:
                    innovation_variance = np.sum(factor_H[forward_old_rank:] ** 2, axis=0)
                    prediction_integrand = w[:, None] * (conditional_Z2 ** 2 + innovation_variance) / SQRT3
                else:
                    prediction_integrand = w[:, None] * H2
                prediction = upper_weights @ prediction_integrand
                raw_prediction = upper_weights @ (w[:, None] * H2)
                residual = prediction - y
                loss = float(np.mean(residual * residual))
                require_finite("upper_fields", Z2, H2, D2, prediction, raw_prediction, loss)
                record = {"step": step, "prediction": prediction.tolist(),
                          "raw_prediction": raw_prediction.tolist(), "loss": loss,
                          "mean_readout": float(upper_weights @ w),
                          "backward_completed": False, "numerical_gates_pass": False,
                          "source_diagnostics": [info_H],
                          "replay_forward_history": HH.tolist(),
                          "tail_concentration": {
                              "lower_feature_energy": concentration(H1, lower_weights),
                              "upper_backward_energy": concentration(D2, upper_weights),
                              "prediction_energy": concentration(prediction_integrand, upper_weights)}}
                result["records"].append(record)
                emit("prediction", record)
                DD = np.empty((0, 3))
                if step == 0:
                    factor_D = np.zeros((0, 3))
                    B = np.zeros_like(Z1)
                    info_D = {"orientation": "reverse", "exact_zero": True,
                              "rank": 0, "added_rank": 0}
                    stein_reverse = np.zeros((forward.rank, 3))
                else:
                    factor_D, info_D = reverse.append(D2)
                    T = lower_nodes[:, 2:2 + reverse.rank] @ factor_D
                    if conditional_newest and new_rank:
                        conditional_D2 = (2 / SQRT3) * w[:, None] * conditional_Z2
                        stein_reverse = np.empty((forward.rank, 3))
                        stein_reverse[:forward_old_rank] = weighted_inner(
                            upper_nodes[:, :forward_old_rank], conditional_D2, upper_weights)
                        stein_reverse[forward_old_rank:] = ((2 / SQRT3) * (upper_weights @ w)
                                                            * factor_H[forward_old_rank:])
                    else:
                        stein_reverse = weighted_inner(upper_nodes[:, :forward.rank], D2, upper_weights)
                    B = T + forward.evaluate(stein_reverse)
                    if step > 1:
                        DD = weighted_inner(old_D, D2, upper_weights)
                        B -= tau * old_H @ (old_r[:, None] * DD)
                D1 = (2 / SQRT3) * Z1 * B
                require_finite("lower_backward", B, D1)
                reverse_factors.append(factor_D)
                reverse_times.append(step)
                lower.add_fields(step, [("Z1", Z1), ("H1", H1), ("B", B), ("D1", D1)])
                upper.add_fields(step, [("w", w), ("Z2", Z2), ("H2", H2), ("D2", D2)])
                # QR retains producer views, so these arrays must not be changed
                # in-place by a later step. Every Euler update above allocates.
                residuals.append(residual)
                record.update({"backward_completed": True, "numerical_gates_pass": True,
                               "source_diagnostics": [info_H, info_D],
                               "forward_rank": forward.rank, "reverse_rank": reverse.rank,
                               "stein_forward": stein_forward.tolist(),
                               "stein_reverse": stein_reverse.tolist(),
                               "replay_reverse_history": DD.tolist(),
                               "elapsed_seconds": time.monotonic() - started})
                emit("step", record)
    except (NumericalGate, FloatingPointError, np.linalg.LinAlgError) as error:
        result["stop_reason"] = "numerically_inconclusive"
        result["failure"] = {"step": step, "message": str(error),
                             "diagnostics": getattr(error, "diagnostics", {})}
        if result["records"] and result["records"][-1]["step"] == step:
            record = result["records"][-1]
            record["failure"] = result["failure"]
        else:
            record = {"step": step, "failure": result["failure"],
                      "backward_completed": False, "numerical_gates_pass": False}
        emit("error", record)

    # Restrict all exposed completed geometry to common completed time blocks.
    completed = len(residuals)
    source_grams, source_factors, source_cross = {}, {}, {}
    source_integration_diagnostics = {}
    result.update({"geometry": {}, "source_grams": source_grams,
                   "source_factors": source_factors, "source_cross": source_cross,
                   "source_integration_diagnostics": source_integration_diagnostics})
    try:
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            result["geometry"] = {"lower": lower.output(), "upper": upper.output()}
            for name, history, field, factors, rank, nodes, weights, other in (
                    ("forward", lower, "H1", forward_factors, forward.rank,
                     upper_nodes, upper_weights, upper),
                    ("reverse", upper, "D2", reverse_factors, reverse.rank,
                     lower_nodes[:, 2:], lower_weights, lower)):
                indices = [j for t in range(completed)
                           for j in range(history.blocks[field, t].start, history.blocks[field, t].stop)]
                source_grams[name] = history.gram[np.ix_(indices, indices)].copy()
                factor = np.zeros((3 * completed, rank))
                for t, coefficients in enumerate(factors[:completed]):
                    factor[3*t:3*t+3, :len(coefficients)] = coefficients.T
                source_factors[name] = {"factor": factor, "times": list(range(completed)),
                                        "labels": [(name, t, a) for t in range(completed) for a in range(3)]}
                independent_cross = weighted_inner(nodes[:, :rank], other.values[:, :other.count], weights)
                source_response = factor @ independent_cross
                require_finite(name + "_source_response", independent_cross, source_response)
                source_cross[name] = {"independent_coordinate_response": independent_cross,
                                      "source_response": source_response,
                                      "response_labels": list(other.labels)}
                # These compare three different quantities explicitly: target
                # producer Gram, QR-reconstructed covariance, and its integral
                # on the receiving rule. No diagnostic replaces the target law.
                factor_gram = factor @ factor.T
                receiver_coordinate_gram = weighted_inner(nodes[:, :rank], nodes[:, :rank], weights)
                receiver_gram = (factor @ receiver_coordinate_gram) @ factor.T
                require_finite(name + "_source_gram_diagnostics", factor_gram, receiver_gram)
                scale = np.sqrt(1 + np.diag(source_grams[name]))
                factor_error = ((factor_gram - source_grams[name]) / scale[:, None]) / scale[None, :]
                receiver_error = ((receiver_gram - source_grams[name]) / scale[:, None]) / scale[None, :]
                source_integration_diagnostics[name] = {
                    "factor_gram": factor_gram, "receiver_rule_gram": receiver_gram,
                    "max_normalized_factor_error": float(np.max(np.abs(factor_error))) if factor_error.size else 0.,
                    "max_normalized_receiver_rule_error": float(np.max(np.abs(receiver_error))) if receiver_error.size else 0.}
    except (NumericalGate, FloatingPointError, np.linalg.LinAlgError) as error:
        result["stop_reason"] = "numerically_inconclusive"
        output_failure = {"step": step, "stage": "output_geometry",
                          "message": str(error), "diagnostics": getattr(error, "diagnostics", {})}
        result["output_failure"] = output_failure
        if result["failure"] is None:
            result["failure"] = output_failure
        emit("error", {"step": step, "failure": output_failure,
                       "numerical_gates_pass": False, "backward_completed": completed > step})
    result["predictions"] = np.asarray([r["prediction"] for r in result["records"]], dtype=float).reshape(-1, 3)
    result["completed_steps"] = completed - 1
    result["last_prediction_step"] = result["records"][-1]["step"] if result["records"] else None
    result["elapsed_seconds"] = time.monotonic() - started
    if not keep_state:
        result.pop("state")
    return result
