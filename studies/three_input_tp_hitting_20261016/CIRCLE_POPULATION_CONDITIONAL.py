"""Conditional-moment integration of the unchanged full-history population program.

This separate variant of CIRCLE_POPULATION_WEIGHTED.py analytically averages
the newest Gaussian innovation in every source Gram, historical pairing,
source-response coefficient, and prediction. The two raw sampled clouds,
their full histories, and derivatives with respect to named Gaussian sources
are retained. Derivatives hold all already computed coefficients fixed; we
never differentiate a conditional-regression mean or covariance.

Upper backward fields are affine in the newest upper innovation, so these
moments have degree at most two in that block. Updated lower preactivations
are affine in the newest reverse innovation, so their feature Grams have
degree at most four. This conditional averaging is exact for each fixed old
sample; integration over older sources and the covariance control variate
remain numerical approximations. In particular, older-block Gaussian tails
are not integrated exactly by this change.

Preserved baseline: CIRCLE_POPULATION_QMC.py, SHA256
5c3505f5fcffa48de5ee53de237d10dd13a4c3a0e517f495972d471bef625843.
All expectations and source projections use positive weights; no
self-normalization, feature clipping or history truncation is introduced.
See CIRCLE_REPAIR_PLAN.md for the bounded acceptance protocol.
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
from scipy.special import ndtri, roots_genlaguerre, gammaln, logsumexp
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


def concentration(values, weights=None):
    """Observed contribution concentration, not a bound on unsampled tails."""
    mass = np.sum(np.abs(values).reshape(values.shape[0], -1), axis=1)
    if weights is not None:
        mass = mass * weights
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

    def __init__(self, standard, name, input_weights, anchors=None):
        self.standard = standard
        self.input_weights = input_weights
        self.name = name
        self.inputs = []
        self.samples = []
        self.offset = 0
        self.anchors = anchors or {}
        self.covariance = np.zeros((0, 0))

    def extend(self, new_input, conditional_mean=None,
               conditional_covariance_mean=None):
        """Append a source using an optional exact newest-block average.

        All historical inputs must be independent of the integrated newest
        innovation. If Y is the new input, use m=E[Y|old] for projection and
        cross moments, and E[Cov(Y|old)] for its additional covariance. Store
        the actual sampled Y, not m, for subsequent full-history calls.
        """
        mean_input = new_input if conditional_mean is None else conditional_mean
        covariance_mean = (np.zeros((3, 3)) if conditional_covariance_mean is None
                           else conditional_covariance_mean)
        if mean_input.shape != new_input.shape or covariance_mean.shape != (3, 3):
            raise ValueError("Conditional input moments have incompatible shapes.")
        require_finite(self.name + "_input", new_input, mean_input, covariance_mean)
        weights = self.input_weights
        sqrt_weights = np.sqrt(weights)
        new_gram = (mean_input.T * weights) @ mean_input + covariance_mean
        anchored = self.anchors.get(len(self.inputs))
        info = {"orientation": self.name, "old_dimension": self.offset,
                "new_dimension": 3,
                "newest_block_conditionally_averaged": conditional_mean is not None}
        if self.inputs:
            old_input = np.concatenate(self.inputs, axis=1)
            old_samples = np.concatenate(self.samples, axis=1)
            gram = (old_input.T * weights) @ old_input
            cross = (old_input.T * weights) @ mean_input
            scale = np.sqrt(np.diag(gram))
            if np.any(scale <= 0):
                raise NumericalGate(self.name + "_zero_historical_variance", info)
            # SVD of the rectangular normalized input computes the same
            # Gram pseudoinverse without first squaring its condition number.
            normalized_input = (old_input / scale[None, :]) * sqrt_weights[:, None]
            left, singular, right = np.linalg.svd(normalized_input, full_matrices=False)
            values = singular ** 2
            singular_tolerance = 64 * EPS * len(singular) * float(np.max(singular))
            tolerance = singular_tolerance ** 2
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
                            @ (left[:, retained].T @ (mean_input * sqrt_weights[:, None]))) / scale[:, None]
            if anchored is not None:
                coefficients = np.linalg.solve(self.covariance, anchored[0])
            projected_input = old_input @ coefficients
            residual = mean_input - projected_input
            innovation_covariance = (residual.T * weights) @ residual + covariance_mean
            if anchored is not None:
                innovation_covariance = (np.asarray(anchored[1], dtype=np.longdouble)
                    - np.asarray(coefficients.T, dtype=np.longdouble)
                    @ np.asarray(anchored[0], dtype=np.longdouble)).astype(float)
            generated_cross = self.covariance @ coefficients
            info["empirical_cross_difference"] = float(np.max(abs(generated_cross-cross)))
            info["history_condition_number"] = float(np.max(values) / np.min(values))
            mean = old_samples @ coefficients
            # A control-variate Gram extension preserves the historical
            # source covariance K. E[F^T R] is estimated by its weighted
            # regression value zero, not by replacing K with an empirical Gram.
            reconstructed = coefficients.T @ self.covariance @ coefficients + innovation_covariance
            info["empirical_covariance_difference"] = float(np.max(abs(reconstructed-new_gram)))
            next_covariance = np.block([[self.covariance, generated_cross],
                                        [generated_cross.T, reconstructed]])
        else:
            innovation_covariance = new_gram if anchored is None else anchored[1]
            mean = np.zeros((self.standard.shape[0], 3))
            next_covariance = innovation_covariance.copy()
        # This covariance is a weighted Gram. Factor its rectangular producer
        # directly, so small positive singular directions are not lost by
        # squaring the condition number. Singular innovations are admissible.
        if anchored is None:
            producer = (residual if self.inputs else mean_input) * sqrt_weights[:, None]
            if conditional_covariance_mean is not None:
                covariance_root, conditional_root_info = psd_square_root(
                    covariance_mean, self.name + "_conditional_covariance")
                # root @ root.T = covariance_mean, whereas a rectangular
                # producer contributes producer.T @ producer.
                producer = np.concatenate((producer, covariance_root.T), axis=0)
                info["conditional_covariance"] = conditional_root_info
            _, singular_new, right_new = np.linalg.svd(
                producer, full_matrices=False)
            root = right_new.T * singular_new[None, :]
        else:
            root, _ = psd_square_root(innovation_covariance, self.name + "_exact_anchor")
            singular_new = np.linalg.svd(root, compute_uv=False)
        factor_error = float(np.max(abs(root @ root.T - innovation_covariance)))
        factor_scale = max(float(np.max(abs(innovation_covariance))), np.finfo(float).tiny)
        root_info = {"factorization": ("anchored_covariance_eigendecomposition"
                                       if anchored is not None else "weighted_rectangular_svd"),
                     "singular_values": singular_new.tolist(),
                     "factor_relative_error": factor_error / factor_scale,
                     "rank_required": False}
        root_info["exact_prefix_anchor"] = anchored is not None
        if factor_error > 1e-10 * factor_scale:
            raise NumericalGate(self.name + "_innovation_factor_gate", root_info)
        info["innovation"] = root_info
        new_samples = mean + self.standard[:, self.offset:self.offset + 3] @ root.T
        self.last_mean = mean
        self.last_covariance = innovation_covariance
        require_finite(self.name + "_source", new_samples)
        self.inputs.append(new_input)
        self.samples.append(new_samples)
        self.offset += 3
        self.covariance = next_covariance
        return new_samples, info


def conditional_lower_moments(z, jz, conditional_B, jB, residual, C, tau,
                              reverse_covariance, weights):
    """Newest-reverse-block moments of the next lower features.

    Put L_ab=-(2*tau/sqrt(3))*C_ab*residual_b and let the newest reverse
    innovation xi have covariance Q. All arguments other than xi depend
    only on older sources. The updated preactivation and its formal
    source derivative have the affine forms

      Z'_a = mu_a + sum_b L_ab*z_b*xi_b,
      JZ'_{a,d} = mJ_{a,d} + sum_b L_ab*jz_{b,d}*xi_b.

    Here mu=z+L(z*conditional_B), while mJ is obtained by replacing B by
    conditional_B in the *formal* derivative update. In particular jB is
    not replaced by the derivative of conditional_B. With V=Cov(Z'|old),

      E[H'_a|old] = (mu_a**2+V_aa)/sqrt(3),
      Cov(H'_a,H'_b|old) = (4*mu_a*mu_b*V_ab+2*V_ab**2)/3,
      E[JH'_{a,d}|old] = 2/sqrt(3) *
          (mu_a*mJ_{a,d}+Cov(Z'_a,JZ'_{a,d}|old)).

    Return the rowwise feature mean, weighted average conditional feature
    covariance, and rowwise mean formal feature Jacobian. No trajectory
    branching or approximation to these conditional polynomial moments is
    used; the outer positive-weight integration remains approximate.
    """
    L = -(2 * tau / SQRT3) * C * residual[None, :]
    mean_z = z + (z * conditional_B) @ L.T
    mean_jz = jz + np.einsum(
        "ab,nbd->nad", L,
        jz * conditional_B[:, :, None] + z[:, :, None] * jB,
        optimize=True)
    scaled_covariance = (z[:, :, None] * reverse_covariance[None, :, :]
                         * z[:, None, :])
    covariance_z = np.einsum("ab,nbc,dc->nad", L, scaled_covariance, L,
                              optimize=True)
    mean_H = (mean_z ** 2 + np.diagonal(covariance_z, axis1=1, axis2=2)) / SQRT3
    covariance_H = (4 * mean_z[:, :, None] * mean_z[:, None, :] * covariance_z
                    + 2 * covariance_z ** 2) / 3
    covariance_H_mean = np.einsum("n,nab->ab", weights, covariance_H,
                                   optimize=True)
    covariance_z_jz = np.einsum("ab,nb,bc,ac,ncd->nad", L, z,
                                 reverse_covariance, L, jz, optimize=True)
    mean_jH = (2 / SQRT3) * (mean_z[:, :, None] * mean_jz + covariance_z_jz)
    require_finite("conditional_lower_moments", mean_H, covariance_H_mean, mean_jH)
    return mean_H, covariance_H_mean, mean_jH


def standard_design(power, dimension, seed):
    uniform = qmc.Sobol(d=dimension, scramble=True, seed=seed).random_base2(power)
    # Do not clip endpoints: clipping would silently truncate Gaussian tails.
    if np.any(uniform <= 0) or np.any(uniform >= 1):
        raise NumericalGate("sobol_endpoint")
    normal = ndtri(uniform)
    require_finite("normal_design", normal)
    return normal


def weighted_design(power, dimension, seed, design, scales, initial_dimension, radial_order):
    """Positive quadrature for the SAME standard Gaussian measure.

    Mixtures broaden only the initial Gaussian coordinates. Density-ratio
    weights are not self-normalized. Radial designs integrate the chi radius
    by Gauss-Laguerre and sample antipodal directions on the full D-sphere.
    """
    if design == "normal":
        nodes = standard_design(power, dimension, seed)
        return nodes, np.full(len(nodes), 1.0 / len(nodes))
    if design == "mixture":
        count = len(scales)
        if count not in (2, 4) or any(scale < 1 for scale in scales):
            raise ValueError("Use two or four mixture scales at least one.")
        blocks = []
        for j, scale in enumerate(scales):
            z = standard_design(power-int(math.log2(count)), dimension, seed+104729*j)
            z[:, :initial_dimension] *= scale
            blocks.append(z)
        nodes = np.concatenate(blocks)
        radius2 = np.sum(nodes[:, :initial_dimension]**2, axis=1)
        log_ratios = np.array([-initial_dimension*math.log(scale)
                              + .5*(1-scale**-2)*radius2 for scale in scales])
        log_proposal_ratio = logsumexp(log_ratios, axis=0)-math.log(count)
        weights = np.exp(-log_proposal_ratio) / len(nodes)
        return nodes, weights
    if design in ("radial", "block-radial"):
        if radial_order not in (16, 32, 64):
            raise ValueError("Radial orders are 16, 32, 64 in this pilot.")
        # power counts directions, INCLUDING the antipodal partner.
        z = standard_design(power-1, dimension, seed)
        radial_dimension = dimension if design == "radial" else initial_dimension
        z[:, :radial_dimension] /= np.linalg.norm(z[:, :radial_dimension], axis=1)[:, None]
        direction = np.concatenate((z, -z))
        radius2_half, weights = roots_genlaguerre(radial_order, radial_dimension/2-1)
        weights = weights / math.exp(gammaln(radial_dimension/2))
        nodes = np.tile(direction, (radial_order, 1))
        nodes[:, :radial_dimension] *= np.repeat(np.sqrt(2*radius2_half), len(direction))[:, None]
        weights = np.repeat(weights / len(direction), len(direction))
        return nodes, weights
    raise ValueError("Unknown Gaussian integration design.")


def population_euler(angles, labels, h=0.1, power=12, seed=20261017,
                     max_steps=12, time_limit=120.0, design="mixture",
                     scales=(1.0, 2.0), radial_order=32):
    """Return approximate per-step predictions plus all numerical diagnostics."""
    if not 10 <= power <= 19:
        raise ValueError("Weighted-design powers must be between 10 and 19.")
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
    lower_standard, lower_weights = weighted_design(
        power, 2 + 3 * max_steps, lower_seed, design, scales, 2, radial_order)
    upper_standard, upper_weights = weighted_design(
        power, 3 * max_steps, upper_seed, design, scales, 3, radial_order)
    for name, nodes, weights in (("lower", lower_standard, lower_weights),
                                  ("upper", upper_standard, upper_weights)):
        require_finite(name + "_quadrature", nodes, weights)
        if np.any(weights <= 0):
            raise ValueError("Integration weights must be strictly positive.")
    if len(lower_standard) != len(upper_standard):
        raise ValueError("This implementation requires equal node counts, not equal weights.")
    n = len(lower_standard)
    inputs = np.column_stack((np.cos(angle), np.sin(angle)))
    C = inputs @ inputs.T
    from CIRCLE_GRID_EXACT import two_steps
    exact_prefix = two_steps(C[None], y[None], h, dtype=np.float64)
    S = (1 + 2*C**2)/3
    forward_anchors = {0: (None, S), 1: (exact_prefix["upper_cross"][0],
                                       exact_prefix["upper_new"][0])}
    reverse_anchors = {0: (None, 3*exact_prefix["lower_reverse_covariance_scaled"][0])}
    forward_sources = GaussianSourceHistory(upper_standard, "forward", lower_weights, forward_anchors)
    reverse_sources = GaussianSourceHistory(lower_standard[:, 2:], "reverse", upper_weights, reverse_anchors)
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
        "integration_design": design, "mixture_scales": list(scales),
        "moment_integration": "analytic_newest_block_conditioning_with_raw_history",
        "older_source_integration_exact": False,
        "exact_prefix_through_forward_step": 2,
        "radial_order": radial_order,
        "weight_sums": [float(lower_weights.sum()), float(upper_weights.sum())],
        "effective_weight_counts": [float(lower_weights.sum()**2/np.sum(lower_weights**2)), float(upper_weights.sum()**2/np.sum(upper_weights**2))],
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
                if step >= 2:
                    # The previous lower state and jB are independent of the
                    # most recently generated reverse innovation. Keep the
                    # raw updates above, but average this block for moments.
                    mean_H1_new, covariance_H1_mean, mean_jH1_new = conditional_lower_moments(
                        z1, jz1, conditional_B, jB, residual, C, tau,
                        reverse_sources.last_covariance, lower_weights)
                else:
                    # Zero readout makes the first lower update identically
                    # zero; no reverse source has yet been generated.
                    mean_H1_new, covariance_H1_mean, mean_jH1_new = H1_new, None, jH1_new
                H1_history.append(H1_new)
                jH1_history.append(jH1_new)
                source_diagnostics = []
                if step == 1:
                    z2_new, jz2_new = z2, jz2
                else:
                    new_forward, info = forward_sources.extend(
                        H1_new, conditional_mean=mean_H1_new,
                        conditional_covariance_mean=covariance_H1_mean)
                    source_diagnostics.append(info)
                    forward_times.append(step)
                    upper_dimension = forward_sources.offset
                    jw_new = pad_jacobian(jw_new, upper_dimension)
                    z2_new = new_forward.copy()
                    conditional_z2_mean = forward_sources.last_mean.copy()
                    jz2_new = np.zeros((n, 3, upper_dimension))
                    jz2_new[:, :, -3:] = np.eye(3)
                    for old_time in range(1, step):
                        response = np.einsum("n,nad->ad", lower_weights,
                            mean_jH1_new[:, :, 3 * (old_time - 1):3 * old_time])
                        pairing = (mean_H1_new.T * lower_weights) @ H1_history[old_time]
                        coefficient = (response - tau * pairing
                                       * residual_history[old_time][None, :])
                        if step == 2:
                            coefficient = exact_prefix["gamma"][0]
                        z2_new += delta2_history[old_time] @ coefficient.T
                        conditional_z2_mean += delta2_history[old_time] @ coefficient.T
                        add_transformed_jacobian(
                            jz2_new, jdelta2_history[old_time], coefficient)
                H2_new = z2_new ** 2 / SQRT3
                jH2_new = (2 / SQRT3) * z2_new[:, :, None] * jz2_new
                delta2_new = (2 / SQRT3) * w_new[:, None] * z2_new
                jdelta2_new = (2 / SQRT3) * (
                    jw_new * z2_new[:, :, None] + w_new[:, None, None] * jz2_new)
                if step >= 2:
                    # w_new, jw_new and the formal jz2_new are independent of
                    # this new upper innovation. Do not differentiate the
                    # source sampler's conditional mean or covariance.
                    mean_delta2_new = (2 / SQRT3) * w_new[:, None] * conditional_z2_mean
                    covariance_delta2_mean = ((4 / 3) * (upper_weights @ (w_new ** 2))
                                              * forward_sources.last_covariance)
                    mean_jdelta2_new = (2 / SQRT3) * (
                        jw_new * conditional_z2_mean[:, :, None]
                        + w_new[:, None, None] * jz2_new)
                else:
                    mean_delta2_new, covariance_delta2_mean = delta2_new, None
                    mean_jdelta2_new = jdelta2_new
                # The new upper innovation is independent of the old-source
                # readout w_new. Integrate it exactly for the prediction;
                # retain sampled fields and formal derivatives for later steps.
                if step >= 2:
                    conditional_H2 = (conditional_z2_mean**2
                        + np.diag(forward_sources.last_covariance)[None, :]) / SQRT3
                    integrand = w_new[:, None] * conditional_H2
                else:
                    integrand = w_new[:, None] * H2_new
                prediction = upper_weights @ integrand
                quadrature_prediction = prediction.copy()
                if step <= 2:
                    prediction = np.asarray(exact_prefix["f"][0, step], dtype=float)
                loss = float(np.mean((prediction - y) ** 2))
                require_finite("upper_fields_and_predictions", H2_new, jH2_new,
                               delta2_new, jdelta2_new, prediction, loss)
                delta2_history.append(delta2_new)
                jdelta2_history.append(jdelta2_new)
                residual_history.append(prediction - y)
                tail = {
                    "prediction": concentration(integrand, upper_weights),
                    "lower_feature_energy": concentration(H1_new ** 2, lower_weights),
                    "upper_backward_energy": concentration(delta2_new ** 2, upper_weights),
                }
                record = {
                    "step": step, "prediction": prediction.tolist(), "loss": loss,
                    "prediction_quadrature_before_exact_output_anchor": quadrature_prediction.tolist(),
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
                new_reverse, info = reverse_sources.extend(
                    delta2_new,
                    conditional_mean=mean_delta2_new if step >= 2 else None,
                    conditional_covariance_mean=covariance_delta2_mean)
                source_diagnostics.append(info)
                lower_dimension = reverse_sources.offset
                jz1_new = pad_jacobian(jz1_new, lower_dimension)
                B = new_reverse.copy()
                conditional_B = reverse_sources.last_mean.copy()
                jB = np.zeros((n, 3, lower_dimension))
                jB[:, :, -3:] = np.eye(3)
                for query_index, query_time in enumerate(forward_times):
                    coefficient = np.einsum("n,nad->ad", upper_weights,
                        mean_jdelta2_new[:, :, 3 * query_index:3 * (query_index + 1)])
                    if step == 1:
                        coefficient = 2*tau/3*(np.eye(3)*y.sum()+2*S*y[None, :])
                    B += H1_history[query_time] @ coefficient.T
                    conditional_B += H1_history[query_time] @ coefficient.T
                    add_transformed_jacobian(
                        jB, jH1_history[query_time], coefficient)
                for old_time in range(1, step):
                    pairing = (mean_delta2_new.T * upper_weights) @ delta2_history[old_time]
                    coefficient = (-tau * pairing
                                   * residual_history[old_time][None, :])
                    B += H1_history[old_time] @ coefficient.T
                    conditional_B += H1_history[old_time] @ coefficient.T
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
    parser.add_argument("--design", choices=["normal", "mixture", "radial", "block-radial"], default="mixture")
    parser.add_argument("--scales", type=float, nargs="+", default=[1, 2])
    parser.add_argument("--radial-order", type=int, default=32)
    parser.add_argument("--seed", type=int, default=20261017)
    parser.add_argument("--max-steps", type=int, default=12)
    parser.add_argument("--time-limit", type=float, default=120.0)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--compare-exact-two", action="store_true",
                        help="Check exact-prefix consistency and separately report quadrature errors; not independent validation.")
    parser.add_argument("--summary", action="store_true",
                        help="Print concise diagnostics; output-dir still receives full JSON.")
    args = parser.parse_args()
    if args.output_dir:
        args.output_dir.mkdir(parents=True, exist_ok=False)
        (args.output_dir / "source.py").write_text(Path(__file__).read_text())
    result = population_euler(
        args.angles, args.labels, args.h, args.power, args.seed,
        args.max_steps, args.time_limit, args.design, args.scales, args.radial_order)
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
                "anchor_consistency_absolute_error": float(np.max(absolute)),
                "anchor_consistency_relative_error": float(np.max(relative)),
                "independent_validation": False,
            })
            if step:
                before = np.asarray(record["prediction_quadrature_before_exact_output_anchor"])
                error = abs(before-expected)
                comparison[-1]["quadrature_before_output_anchor_absolute_error"] = float(max(error))
                comparison[-1]["quadrature_before_output_anchor_relative_error"] = float(
                    max(error/np.maximum(abs(expected),1e-15)))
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
