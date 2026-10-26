"""Restore the known polynomial subspace of a weighted collocation TT.

This helper leaves the core engine unchanged and supports dynamically loaded
engine classes. In exact arithmetic each known-degree polynomial core is fixed
by this projection. In floating arithmetic it removes components introduced
outside that subspace by nodal QR/SVD, particularly at low-weight Gaussian
nodes. It neither changes the source-degree bound nor truncates its polynomial
space. Reported removed core norms are diagnostics, NOT a complete floating or
scalar-feedback error certificate.

Use ``project(left).mul(project(right))`` and project outputs after rounding.
Source derivatives must already have been formed on the original source DAG.
"""

from functools import lru_cache
import math
import time

import numpy as np


@lru_cache(maxsize=128)
def _columns(node_bytes, weight_bytes, degree):
    nodes = np.frombuffer(node_bytes, dtype=np.float64)
    weights = np.frombuffer(weight_bytes, dtype=np.float64)
    columns = np.empty((len(nodes), degree + 1), dtype=np.float64)
    columns[:, 0] = np.sqrt(weights)
    if degree:
        columns[:, 1] = nodes * columns[:, 0]
    # Generate WEIGHTED columns directly. QR of this matrix would reintroduce
    # absolute-error noise at tiny tail entries, the issue being repaired.
    for k in range(1, degree):
        columns[:, k + 1] = (
            nodes * columns[:, k] - math.sqrt(k) * columns[:, k - 1]
        ) / math.sqrt(k + 1)
    defect = float(np.max(abs(columns.T @ columns - np.eye(degree + 1))))
    columns.setflags(write=False)
    return columns, defect


def project(tt, *, orthogonality_tolerance=1e-10, time_limit=None):
    """Return a new TT projected onto its existing per-axis Hermite spaces.

    ``projection_info`` records removed core Frobenius norms, basis defects,
    and elapsed time. Existing fixed-grid compression error bounds are kept;
    an exact orthogonal projection cannot increase error to a polynomial in
    the known space. Finite-precision projection errors are not certified.
    The original arithmetic graph, scalar coefficients, and degrees are not
    altered. Each axis requires degree < quadrature order.
    """
    engine = type(tt).round.__globals__
    NumericalGate = engine["NumericalGate"]
    DegreeGate = engine["DegreeGate"]
    Deadline = engine["_Deadline"]
    tolerance = float(orthogonality_tolerance)
    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("orthogonality_tolerance must be positive and finite")
    seconds = tt.grid.time_limit if time_limit is None else float(time_limit)
    deadline = Deadline(seconds)
    tt.grid.check_shapes([a.shape for a in tt.cores])
    projected, removed, defects = [], [], []
    for axis, (core, degree, order) in enumerate(zip(tt.cores, tt.degree, tt.grid.orders)):
        deadline.check()
        if degree >= order:
            raise DegreeGate(f"axis {axis}: degree {degree} needs at least {degree+1} nodes "
                             "for polynomial-subspace projection")
        columns, defect = _columns(
            np.asarray(tt.grid.nodes[axis], dtype=np.float64).tobytes(),
            np.asarray(tt.grid.weights[axis], dtype=np.float64).tobytes(),
            degree,
        )
        if not np.isfinite(columns).all() or not math.isfinite(defect) or defect > tolerance:
            raise NumericalGate(f"axis {axis}: weighted Hermite orthogonality defect "
                                f"{defect:.6g} exceeds {tolerance:.6g}")
        coefficients = np.einsum("ik,aib->akb", columns, core, optimize=True)
        restored = np.einsum("ik,akb->aib", columns, coefficients, optimize=True)
        if not np.isfinite(restored).all():
            raise NumericalGate("nonfinite polynomial-subspace projection")
        removed.append(float(np.linalg.norm(core - restored)))
        defects.append(defect)
        projected.append(restored)
    deadline.check()
    info = {
        "kind": "weighted_normalized_Hermite_degree_projection",
        "degree": list(tt.degree),
        "removed_core_frobenius_norms": removed,
        "max_removed_core_frobenius_norm": max(removed, default=0.0),
        "orthogonality_defects": defects,
        "max_orthogonality_defect": max(defects, default=0.0),
        "orthogonality_tolerance": tolerance,
        "elapsed_seconds": time.monotonic() - deadline.started,
        "intended_polynomial_truncation": False,
        "global_floating_error_certified": False,
    }
    round_info = dict(tt.round_info)
    round_info["polynomial_projection"] = info
    result = type(tt)(tt.grid, projected, degree=tt.degree,
                      error_bound=tt.error_bound,
                      last_rounding_error=tt.last_rounding_error,
                      round_info=round_info,
                      constant_value=getattr(tt, "_constant_value", None))
    result.projection_info = info
    return result


def self_test():
    """Bounded algebra checks, including a deliberately contaminated tail."""
    import importlib.util
    from pathlib import Path
    engine_path = Path(__file__).with_name("CIRCLE_WICK_TT.py")
    spec = importlib.util.spec_from_file_location("projection_test_dynamic_engine", engine_path)
    engine = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine)
    Grid, TensorTrain = engine.Grid, engine.TensorTrain
    grid = Grid([55])
    exact = TensorTrain.coordinate(grid, 0)
    contaminated_core = exact.cores[0].copy()
    contaminated_core[0, 0, 0] += 1e-14
    contaminated = TensorTrain(grid, [contaminated_core], degree=(1,))
    restored = project(contaminated)
    assert isinstance(restored, TensorTrain)
    assert restored.degree == contaminated.degree
    assert restored.projection_info["max_removed_core_frobenius_norm"] > 1e-15
    assert np.linalg.norm(restored.to_dense(weighted=True) - exact.to_dense(weighted=True)) < 2e-14
    raw_power = contaminated
    fixed_power = restored
    for _ in range(3):
        raw_power = raw_power.mul(raw_power)
        fixed_power = project(fixed_power.mul(fixed_power))
    raw_eighth = raw_power.expect()
    restored_eighth = fixed_power.expect()
    assert abs(restored_eighth - 105) < 2e-10
    assert abs(raw_eighth - 105) > 1e-3

    grid2 = Grid([11, 13, 9])
    linear = TensorTrain.linear_form(grid2, [1, 2, -1], offset=3)
    polynomial = linear.mul(linear)
    rounded = polynomial.round(atol=1e-11, rtol=0, max_rank=12)
    repaired = project(rounded)
    assert repaired.degree == polynomial.degree
    assert repaired.error_bound == rounded.error_bound
    assert abs(repaired.expect() - 15) < 2e-11
    assert abs(repaired.inner(repaired) - 513) < 2e-9
    gate = False
    bad_degree = TensorTrain(Grid([3]), [np.ones((1, 3, 1))], degree=(3,))
    try:
        project(bad_degree)
    except engine.DegreeGate:
        gate = True
    assert gate
    return {"status": "passed", "tests": ["dynamic_class_identity",
            "low_weight_tail_noise_removal", "Gaussian_eighth_moment",
            "round_then_project", "unchanged_degree", "projection_degree_gate"],
            "contaminated_eighth_moment": raw_eighth,
            "restored_eighth_moment": restored_eighth,
            "floating_error_certified": False}


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if not args.self_test:
        parser.error("only the --self-test entry point is provided")
    print(json.dumps(self_test()))
