"""Positive Gaussian cubature calibration on specified initial coordinates.

``calibrate(nodes, weights, axes, degree)`` preserves the nodes and adjusts
their positive weights to integrate every normalized multivariate Hermite
polynomial of total degree at most ``degree`` on ``axes``. The exact moment
vector is (1,0,...,0). Degree four in two coordinates gives 15 constraints;
degree six in three coordinates gives 84 constraints.

For the feature matrix P, with P[n,j] the j-th normalized Hermite polynomial
at node n, let A=diag(sqrt(w)) P=Q R. The unique minimum Euclidean-norm change
in delta_w/sqrt(w) subject to the moment constraints is

    delta_w = sqrt(w) * Q @ solve(R.T, b - P.T @ w).

This changes the cubature rule, not the target Gaussian law. The result is a
deterministically calibrated rule; it is not an unbiased importance estimator.
No source covariance, physical response, or trajectory oracle is consulted.
All corrected weights must remain strictly positive. A rank failure, a
nonpositive corrected weight, or an anchor residual above tolerance raises
CalibrationError with diagnostics. No clipping, ridge, or renormalization is
performed. Nodes and supplied weights are never modified in place.

The weighted feature matrix is built in row batches without retaining an
additional unweighted N-by-p matrix. Its economic QR uses compiled LAPACK.
Final moments are checked by independent batched feature reevaluation.
"""

from __future__ import annotations

import itertools
import math
import time

import numpy as np
from scipy.linalg import qr, solve_triangular


class CalibrationError(RuntimeError):
    def __init__(self, message, diagnostics=None):
        super().__init__(message)
        self.diagnostics = diagnostics or {}


def hermite_indices(dimension, degree):
    """Multi-indices in total-degree order; the constant is always first."""
    return tuple(index for total in range(degree + 1)
                 for index in itertools.product(range(total + 1), repeat=dimension)
                 if sum(index) == total)


def hermite_features(coordinates, indices, degree):
    """Return products of He_k(x)/sqrt(k!) using the stable three-term rule."""
    count, dimension = coordinates.shape
    univariate = np.empty((dimension, degree + 1, count))
    univariate[:, 0, :] = 1.
    if degree:
        univariate[:, 1, :] = coordinates.T
    for order in range(2, degree + 1):
        univariate[:, order, :] = (
            coordinates.T * univariate[:, order - 1, :]
            - math.sqrt(order - 1) * univariate[:, order - 2, :]
        ) / math.sqrt(order)
    values = np.ones((count, len(indices)))
    for column, index in enumerate(indices):
        for axis, order in enumerate(index):
            if order:
                values[:, column] *= univariate[axis, order, :]
    return values


def calibrate(nodes, weights, axes, degree, *, tolerance=1e-10, batch_size=8192):
    """Return (positive calibrated weights, JSON-compatible diagnostics).

    ``axes`` specifies distinct zero-based node columns. Errors are absolute
    on normalized Hermite moments, whose exact expectations are 1 or 0. The
    returned ``max_normalized_moment_error`` uses max(1,abs(target_j)) as its
    denominator, hence equals the maximum absolute error for these anchors.
    """
    started = time.monotonic()
    nodes = np.asarray(nodes, dtype=np.float64)
    weights = np.asarray(weights, dtype=np.float64)
    if nodes.ndim != 2 or weights.shape != (len(nodes),) or not len(nodes):
        raise ValueError("nodes must be a nonempty matrix with one weight per row.")
    if isinstance(degree, bool) or int(degree) != degree or degree < 0:
        raise ValueError("degree must be a nonnegative integer.")
    degree = int(degree)
    axes = tuple(axes)
    if (not axes or len(set(axes)) != len(axes)
            or any(isinstance(axis, bool) or int(axis) != axis
                   or axis < 0 or axis >= nodes.shape[1] for axis in axes)):
        raise ValueError("axes must be distinct valid nonnegative column indices.")
    axes = tuple(int(axis) for axis in axes)
    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tolerance must be positive and finite.")
    if int(batch_size) != batch_size or batch_size <= 0:
        raise ValueError("batch_size must be a positive integer.")
    batch_size = int(batch_size)
    if not np.all(np.isfinite(weights)) or np.any(weights <= 0):
        raise ValueError("Original weights must be finite and strictly positive.")
    if not np.all(np.isfinite(nodes[:, axes])):
        raise ValueError("Calibration coordinates must be finite.")
    indices = hermite_indices(len(axes), degree)
    columns = len(indices)
    info = {"kind": "deterministic_positive_Hermite_cubature_calibration",
            "unbiased_importance_estimator": False,
            "axes": list(axes), "degree": degree, "anchor_count": columns,
            "node_count": len(nodes), "precision": "float64",
            "moment_tolerance": float(tolerance),
            "initial_weight_sum": float(np.sum(weights)),
            "feature_indices": [list(index) for index in indices]}
    if len(nodes) < columns:
        raise CalibrationError("fewer_nodes_than_anchor_constraints", info)
    target = np.zeros(columns)
    target[0] = 1.
    try:
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            sqrt_weights = np.sqrt(weights)
            weighted_features = np.empty((len(nodes), columns), order="F")
            for first in range(0, len(nodes), batch_size):
                last = min(first + batch_size, len(nodes))
                values = hermite_features(nodes[first:last, axes], indices, degree)
                weighted_features[first:last] = values * sqrt_weights[first:last, None]
            if not np.all(np.isfinite(weighted_features)):
                raise CalibrationError("nonfinite_weighted_features", info)
            initial_moments = weighted_features.T @ sqrt_weights
            discrepancy = target - initial_moments
            info["initial_moments"] = initial_moments.tolist()
            info["initial_max_normalized_moment_error"] = float(np.max(np.abs(discrepancy)))
            Q, R = qr(weighted_features, mode="economic", overwrite_a=True, check_finite=False)
            # No direction is dropped. Rank ambiguity rejects the entire rule.
            singular = np.linalg.svd(R, compute_uv=False)
            rank_tolerance = 64 * np.finfo(float).eps * columns * singular[0]
            info.update({"minimum_singular_value": float(singular[-1]),
                         "maximum_singular_value": float(singular[0]),
                         "rank_tolerance": float(rank_tolerance),
                         "method": "weighted_economic_QR_triangular_solve"})
            if singular[-1] <= rank_tolerance:
                raise CalibrationError("unresolved_anchor_rank", info)
            condition = float(singular[0] / singular[-1])
            info["feature_condition_number"] = condition
            info["gram_condition_number"] = condition * condition
            coefficient = solve_triangular(R.T, discrepancy, lower=True, check_finite=False)
            scaled_correction = Q @ coefficient
            correction = sqrt_weights * scaled_correction
            calibrated = weights + correction
            if not np.all(np.isfinite(calibrated)):
                raise CalibrationError("nonfinite_calibrated_weights", info)
            relative_weights = calibrated / weights
            info.update({"minimum_corrected_weight": float(np.min(calibrated)),
                         "minimum_weight_ratio": float(np.min(relative_weights)),
                         "maximum_weight_ratio": float(np.max(relative_weights)),
                         "nonpositive_weight_count": int(np.count_nonzero(calibrated <= 0)),
                         "weighted_correction_norm": float(np.linalg.norm(scaled_correction)),
                         "absolute_correction_sum": float(np.sum(np.abs(correction)))})
            if np.any(calibrated <= 0):
                raise CalibrationError("calibration_produces_nonpositive_weights", info)
            # Reevaluate features: the QR work array may have been overwritten.
            final_moments = np.zeros(columns)
            for first in range(0, len(nodes), batch_size):
                last = min(first + batch_size, len(nodes))
                final_moments += hermite_features(nodes[first:last, axes], indices, degree).T @ calibrated[first:last]
            if not np.all(np.isfinite(final_moments)):
                raise CalibrationError("nonfinite_calibrated_moments", info)
            final_error = float(np.max(np.abs(final_moments - target)))
            info.update({"final_moments": final_moments.tolist(),
                         "final_weight_sum": float(np.sum(calibrated)),
                         "max_normalized_moment_error": final_error,
                         "elapsed_seconds": time.monotonic() - started})
            if final_error > tolerance:
                raise CalibrationError("calibrated_moment_residual_gate", info)
            return calibrated, info
    except (FloatingPointError, np.linalg.LinAlgError) as error:
        info["elapsed_seconds"] = time.monotonic() - started
        raise CalibrationError("calibration_numerical_failure: " + str(error), info) from error


def _self_test():
    """Exact low-degree product rules and a required nonpositive rejection."""
    from numpy.polynomial.hermite_e import hermegauss

    checks = []
    for dimension, degree, order in ((2, 4, 5), (3, 6, 7)):
        roots, quadrature_weights = hermegauss(order)
        index = np.asarray(list(itertools.product(range(order), repeat=dimension)))
        nodes = roots[index]
        exact_weights = np.prod(quadrature_weights[index] / math.sqrt(2 * math.pi), axis=1)
        # A small deliberate perturbation makes the correction nontrivial.
        perturbed = exact_weights * (1 + .01 * np.sin(np.arange(len(nodes))))
        original_copy = perturbed.copy()
        calibrated, info = calibrate(nodes, perturbed, tuple(range(dimension)), degree, batch_size=29)
        np.testing.assert_array_equal(perturbed, original_copy)
        assert np.all(calibrated > 0)
        assert info["anchor_count"] == (15 if dimension == 2 else 84)
        assert info["max_normalized_moment_error"] < 1e-12
        values = hermite_features(nodes, hermite_indices(dimension, degree), degree)
        target = np.zeros(values.shape[1])
        target[0] = 1.
        np.testing.assert_allclose(values.T @ calibrated, target, atol=1e-12)
        checks.append({"dimension": dimension, "degree": degree,
                       "anchor_count": info["anchor_count"],
                       "moment_error": info["max_normalized_moment_error"]})
    # Nodes entirely on the positive half-line cannot have zero mean under
    # positive weights. The unconstrained correction must therefore be rejected.
    try:
        calibrate(np.array([[1.], [2.], [3.]]), np.full(3, 1 / 3), (0,), 1)
    except CalibrationError as error:
        assert str(error) == "calibration_produces_nonpositive_weights"
    else:
        raise AssertionError("A nonpositive calibrated rule was accepted.")
    # The exact single constant constraint may calibrate nonunit total mass.
    weights, info = calibrate(np.zeros((3, 1)), np.array([.1, .2, .3]), (0,), 0)
    np.testing.assert_allclose(weights, np.array([1., 2., 3.]) / 6, atol=1e-15)
    try:
        calibrate(np.zeros((3, 1)), np.full(3, 1 / 3), (0,), 1)
    except CalibrationError as error:
        assert str(error) == "unresolved_anchor_rank"
    else:
        raise AssertionError("A rank-deficient anchor rule was accepted.")
    return checks


if __name__ == "__main__":
    import json

    print(json.dumps({"checks": _self_test(), "status": "PASS"}, indent=2))
