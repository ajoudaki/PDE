"""Optional underflow-safe Gaussian grid arithmetic through axis order 487.

This is a bounded K6-enabling representation adapter, not a trajectory driver.
The baseline TT engine remains unchanged. Positive Gaussian weights are stored
in long double and logarithmic form, while their representable square roots
and all TT cores remain float64. Products split the square-root weight divisor
equally between operands before multiplying, avoiding premature weight-square
underflow. Polynomial projection consumes square roots directly.

These changes do not certify floating accuracy, high-degree conditioning, or
external feedback. In particular, a moment can be ill-conditioned relative to
the L2 norm of its polynomial even when every quadrature weight is represented.
"""

from functools import lru_cache
import math
import time

import numpy as np
from scipy.special import roots_hermitenorm


MAX_ORDER = 487


@lru_cache(maxsize=64)
def _rule(order):
    """Normalized Gaussian weights from h_(n-1) at the Gaussian nodes.

    Here h_k = He_k/sqrt(k!), so w_i = 1/(n*h_(n-1)(x_i)**2).
    The common normalization correction is recorded, never hidden.
    """
    nodes, scipy_weights = roots_hermitenorm(order)
    x = nodes.astype(np.longdouble)
    if order == 1:
        logarithms = np.zeros(1, dtype=np.longdouble)
    else:
        previous, current = np.ones(order, dtype=np.longdouble), x.copy()
        for k in range(1, order - 1):
            previous, current = current, (
                x * current - np.sqrt(np.longdouble(k)) * previous
            ) / np.sqrt(np.longdouble(k + 1))
        logarithms = -np.log(np.longdouble(order)) - 2 * np.log(abs(current))
    weights = np.exp(logarithms)
    unnormalized_sum = weights.sum(dtype=np.longdouble)
    correction = np.log(unnormalized_sum)
    logarithms = logarithms - correction
    weights = np.exp(logarithms)
    square_roots = np.asarray(np.exp(logarithms / 2), dtype=np.float64)
    if (not np.isfinite(nodes).all() or not np.isfinite(logarithms).all()
            or not np.isfinite(weights).all() or np.any(weights <= 0)
            or not np.isfinite(square_roots).all() or np.any(square_roots <= 0)):
        raise ValueError("nonpositive/nonfinite extended Gaussian rule")
    info = {"order": order, "minimum_log_weight": float(logarithms.min()),
            "minimum_sqrt_weight": float(square_roots.min()),
            "scipy_zero_weights": int(np.sum(scipy_weights == 0)),
            "weight_sum_error_before_normalization": float(abs(unnormalized_sum - 1)),
            "log_normalization_correction": float(correction),
            "weight_storage": "numpy.longdouble", "core_storage": "float64",
            "floating_error_certified": False}
    for array in (nodes, weights, logarithms, square_roots):
        array.setflags(write=False)
    return nodes, weights, logarithms, square_roots, info


def make_grid(base_grid_class, orders, **limits):
    """Return a compatible subclass of the dynamically loaded engine Grid.

    ``limits`` are the baseline Grid constructor's resource/time arguments.
    Orders must be integers in [1,487]; there is no silent order rounding.
    The baseline constructor initializes its own guards on dummy order-one
    axes before the subclass replaces only the quadrature attributes.
    """
    requested = tuple(orders)
    if not requested:
        raise ValueError("orders must be nonempty")
    for order in requested:
        if (isinstance(order, (bool, np.bool_)) or not np.isfinite(order)
                or int(order) != order or not 1 <= order <= MAX_ORDER):
            raise ValueError(f"extended orders must be integers in [1,{MAX_ORDER}]")
    requested = tuple(int(order) for order in requested)

    class ExtendedGrid(base_grid_class):
        def __init__(self):
            super().__init__([1] * len(requested), **limits)
            rules = tuple(_rule(n) for n in requested)
            self.orders = requested
            self.nodes = tuple(rule[0] for rule in rules)
            self.weights = tuple(rule[1] for rule in rules)
            self.log_weights = tuple(rule[2] for rule in rules)
            self.sqrt_weights = tuple(rule[3] for rule in rules)
            self.rule_info = tuple(dict(rule[4]) for rule in rules)
            self.log_inverse_min_sqrt_weight = -0.5 * math.fsum(
                float(logweights.min()) for logweights in self.log_weights)
            self.extended_gaussian_rule = True

    return ExtendedGrid()


@lru_cache(maxsize=128)
def _columns(node_bytes, square_root_bytes, degree):
    nodes = np.frombuffer(node_bytes, dtype=np.float64)
    square_roots = np.frombuffer(square_root_bytes, dtype=np.float64)
    columns = np.empty((len(nodes), degree + 1), dtype=np.float64)
    columns[:, 0] = square_roots
    if degree:
        columns[:, 1] = nodes * square_roots
    for k in range(1, degree):
        columns[:, k + 1] = (
            nodes * columns[:, k] - math.sqrt(k) * columns[:, k - 1]
        ) / math.sqrt(k + 1)
    defect = float(np.max(abs(columns.T @ columns - np.eye(degree + 1))))
    columns.setflags(write=False)
    return columns, defect


def project(tt, *, orthogonality_tolerance=1e-10, time_limit=None):
    """Same-class polynomial projection, consuming stored square roots.

    This has the same degree-preserving exact-arithmetic projection guarantee
    and the same floating-accuracy limitations as the baseline helper.
    """
    engine = type(tt).round.__globals__
    tolerance = float(orthogonality_tolerance)
    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("orthogonality_tolerance must be positive and finite")
    deadline = engine["_Deadline"](tt.grid.time_limit if time_limit is None else float(time_limit))
    tt.grid.check_shapes([a.shape for a in tt.cores])
    projected, removed, defects = [], [], []
    for axis, (core, degree, order) in enumerate(zip(tt.cores, tt.degree, tt.grid.orders)):
        deadline.check()
        if degree >= order:
            raise engine["DegreeGate"](f"axis {axis}: degree {degree} needs at least {degree+1} nodes")
        columns, defect = _columns(
            np.asarray(tt.grid.nodes[axis], dtype=np.float64).tobytes(),
            np.asarray(tt.grid.sqrt_weights[axis], dtype=np.float64).tobytes(), degree)
        if not np.isfinite(columns).all() or not math.isfinite(defect) or defect > tolerance:
            raise engine["NumericalGate"](f"axis {axis}: weighted Hermite Gram defect {defect:.6g}")
        coefficients = np.einsum("ik,aib->akb", columns, core, optimize=True)
        restored = np.einsum("ik,akb->aib", columns, coefficients, optimize=True)
        if not np.isfinite(restored).all():
            raise engine["NumericalGate"]("nonfinite extended polynomial projection")
        projected.append(restored)
        removed.append(float(np.linalg.norm(core - restored)))
        defects.append(defect)
    deadline.check()
    info = {"kind": "weighted_normalized_Hermite_degree_projection_from_sqrtweights",
            "degree": list(tt.degree), "removed_core_frobenius_norms": removed,
            "max_removed_core_frobenius_norm": max(removed, default=0.),
            "orthogonality_defects": defects, "max_orthogonality_defect": max(defects, default=0.),
            "orthogonality_tolerance": tolerance,
            "elapsed_seconds": time.monotonic() - deadline.started,
            "intended_polynomial_truncation": False, "global_floating_error_certified": False}
    round_info = dict(tt.round_info)
    round_info["polynomial_projection"] = info
    result = type(tt)(tt.grid, projected, degree=tt.degree, error_bound=tt.error_bound,
                      last_rounding_error=tt.last_rounding_error, round_info=round_info,
                      constant_value=getattr(tt, "_constant_value", None))
    result.projection_info = info
    return result


def multiply(left, right, *, time_limit=None):
    """Raw weighted product with balanced square-root-weight division.

    Projection of inputs and outputs remains the caller's responsibility.
    This avoids underflow of weight-sized intermediates but does not reduce
    raw rank-product memory or certify floating arithmetic.
    """
    left._compatible(right)
    engine = type(left).round.__globals__
    if left._constant_value is not None:
        return right.scale(left._constant_value)
    if right._constant_value is not None:
        return left.scale(right._constant_value)
    grid = left.grid
    deadline = engine["_Deadline"](grid.time_limit if time_limit is None else float(time_limit))
    shapes = [(a.shape[0] * b.shape[0], a.shape[1], a.shape[2] * b.shape[2])
              for a, b in zip(left.cores, right.cores)]
    grid.check_shapes(shapes)
    output_entries = sum(math.prod(shape) for shape in shapes)
    extra_entries = max(a.size + b.size for a, b in zip(left.cores, right.cores))
    if output_entries + extra_entries > grid.max_total_entries:
        raise engine["ResourceGate"]("balanced product working entry limit before allocation")
    cores = []
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        try:
            for a, b, sw, shape in zip(left.cores, right.cores, grid.sqrt_weights, shapes):
                deadline.check()
                quarter_weights = np.sqrt(sw)[None, :, None]
                balanced_a, balanced_b = a / quarter_weights, b / quarter_weights
                core = np.einsum("aic,bid->abicd", balanced_a, balanced_b, optimize=True).reshape(shape)
                cores.append(core)
        except FloatingPointError as exc:
            raise engine["NumericalGate"]("nonfinite balanced weighted product") from exc
    deadline.check()
    positive_product, positive_sum = engine["_positive_product"], engine["_positive_sum"]
    ea, eb, terms = left.error_bound, right.error_bound, []
    if ea:
        terms.append(positive_product(ea, right.sup_bound()))
    if eb:
        terms.append(positive_product(eb, left.sup_bound()))
    if ea and eb:
        logarithm = math.log(ea) + math.log(eb) + grid.log_inverse_min_sqrt_weight
        terms.append(math.exp(logarithm) if logarithm < math.log(np.finfo(float).max) else math.inf)
    return type(left)(grid, cores, degree=tuple(a + b for a, b in zip(left.degree, right.degree)),
                      error_bound=positive_sum(terms),
                      round_info={"method": "balanced_square_root_weight_Hadamard",
                                  "floating_roundoff_certified": False})


def self_test():
    """GH487 rule and tiny algebra tests only, never a population trajectory."""
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("extended_test_dynamic_engine",
              Path(__file__).with_name("CIRCLE_WICK_TT.py"))
    engine = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine)
    grid = make_grid(engine.Grid, [487])
    assert isinstance(grid, engine.Grid)
    assert np.all(grid.weights[0] > 0) and np.all(grid.sqrt_weights[0] > 0)
    assert grid.rule_info[0]["scipy_zero_weights"] > 0
    assert abs(float(grid.weights[0].sum()) - 1) < 3e-15
    columns, defect = _columns(grid.nodes[0].tobytes(), grid.sqrt_weights[0].tobytes(), 486)
    assert defect < 2e-11
    highest = engine.TensorTrain(grid, [columns[:, 486].reshape(1, -1, 1)], degree=(486,))
    assert abs(highest.inner(highest) - 1) < 2e-11
    assert abs(highest.expect()) < 2e-12
    projected = project(highest)
    assert isinstance(projected, engine.TensorTrain)
    assert np.linalg.norm(projected.cores[0] - highest.cores[0]) < 3e-11
    # No constant marker: force the arithmetic path instead of its scalar shortcut.
    one = engine.TensorTrain(grid, [grid.sqrt_weights[0].reshape(1, -1, 1)], degree=(0,))
    balanced = multiply(one, one)
    ratio_error = float(np.max(abs(balanced.cores[0].ravel() / grid.sqrt_weights[0] - 1)))
    assert ratio_error < 2e-15
    assert np.any(one.mul(one).cores[0] == 0)
    x = engine.TensorTrain.coordinate(grid, 0)
    power = x
    for _ in range(3):
        power = project(multiply(project(power), project(power)))
    assert abs(power.expect() - 105) < 2e-10
    assert power.degree == (8,)
    small = make_grid(engine.Grid, [7, 9])
    p = engine.TensorTrain.linear_form(small, [1, 2], offset=3)
    q = engine.TensorTrain.linear_form(small, [-2, 1], offset=1)
    difference = multiply(p, q).to_dense(weighted=True) - p.mul(q).to_dense(weighted=True)
    assert np.linalg.norm(difference) < 2e-13
    rejected = 0
    for orders in ([488], [3.5], [True]):
        try:
            make_grid(engine.Grid, orders)
        except ValueError:
            rejected += 1
    assert rejected == 3
    return {"status": "passed", "tests": ["GH487_positive_extended_weights",
            "GH487_full_Hermite_orthogonality", "highest_Hermite_norm_and_mean",
            "same_dynamic_class_projection", "balanced_constant_product_no_underflow",
            "Gaussian_eighth_moment", "small_dense_product_match", "strict_order_gates"],
            "GH487_rule": grid.rule_info[0], "full_Hermite_Gram_defect": defect,
            "balanced_constant_max_relative_error": ratio_error,
            "eighth_moment": power.expect(), "floating_error_certified": False}


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if not args.self_test:
        parser.error("only --self-test is provided")
    print(json.dumps(self_test()))
