"""Bounded weighted Hadamard multiplication with left-to-right SVD rounding.

Unlike forming every raw product core, this contracts the already compressed
prefix into the next pair of input cores. Its largest matrix has order n*r^3
entries for comparable ranks, instead of n*r^4. Each discarded local tail is
multiplied by an explicit upper bound on the unchanged right environment.
These bounds can be conservative; the requested rank/tolerance is never forced.

The absolute rounding budget is atol + rtol*||left||_2*||right||_2. The product
of operand norms is a reference scale, NOT the norm of their pointwise product.
All error bounds concern compression in exact arithmetic on the fixed weighted
grid. Float64 LAPACK errors and external scalar/covariance feedback are excluded.
Source derivatives remain the responsibility of the original formal-source DAG.
"""

import math
import time

import numpy as np


def _log_local_frobenius(a, b, weights):
    """log ||weighted product core||_F, without forming that product core."""
    logs = []
    for i, weight in enumerate(weights):
        aa, bb = a[:, i, :], b[:, i, :]
        scale_a, scale_b = float(np.max(abs(aa))), float(np.max(abs(bb)))
        if scale_a == 0 or scale_b == 0:
            continue
        log_a = math.log(scale_a) + 0.5 * math.log(float(np.sum((aa / scale_a) ** 2)))
        log_b = math.log(scale_b) + 0.5 * math.log(float(np.sum((bb / scale_b) ** 2)))
        logs.append(2 * log_a + 2 * log_b - math.log(float(weight)))
    if not logs:
        return -math.inf
    largest = max(logs)
    return 0.5 * (largest + math.log(math.fsum(math.exp(x - largest) for x in logs)))


def _exp_bound(logarithm):
    if logarithm == -math.inf:
        return 0.0
    if logarithm >= math.log(np.finfo(float).max):
        return math.inf
    return math.exp(logarithm)


def multiply_round(left, right, atol=0.0, rtol=1e-10, max_rank=256, time_limit=None):
    """Return a new same-class TT; reject insufficient ranks or memory budgets.

    Dynamic engine-module identity is preserved by using type(left). No engine
    module is imported globally. Project the operands into their known
    polynomial subspaces before calling this helper when using nodal cores.
    """
    engine = type(left).round.__globals__
    ResourceGate, RankGate = engine["ResourceGate"], engine["RankGate"]
    NumericalGate, DegreeGate = engine["NumericalGate"], engine["DegreeGate"]
    Deadline = engine["_Deadline"]
    positive_product, positive_sum = engine["_positive_product"], engine["_positive_sum"]
    left._compatible(right)
    grid = left.grid
    atol, rtol = float(atol), float(rtol)
    if not all(math.isfinite(x) and x >= 0 for x in (atol, rtol)):
        raise ValueError("invalid multiplication rounding tolerances")
    if isinstance(max_rank, bool) or int(max_rank) != max_rank or max_rank < 1:
        raise ValueError("max_rank must be a positive integer")
    max_rank = int(max_rank)
    deadline = Deadline(grid.time_limit if time_limit is None else float(time_limit))
    deadline.check()
    degree = tuple(a + b for a, b in zip(left.degree, right.degree))
    for axis, (d, n) in enumerate(zip(degree, grid.orders)):
        if d >= n:
            raise DegreeGate(f"axis {axis}: product degree {d} needs at least {d+1} "
                             "nodes for an L2 rounding certificate")
    reference_scale = left.norm() * right.norm()
    tolerance = atol + rtol * reference_scale
    if not math.isfinite(reference_scale) or not math.isfinite(tolerance):
        raise NumericalGate("nonfinite absolute multiplication rounding budget")
    ea, eb = left.error_bound, right.error_bound
    old_terms = []
    if ea:
        old_terms.append(positive_product(ea, right.sup_bound()))
    if eb:
        old_terms.append(positive_product(eb, left.sup_bound()))
    if ea and eb:
        old_terms.append(_exp_bound(math.log(ea) + math.log(eb)
                                    + grid.log_inverse_min_sqrt_weight))
    old_error = positive_sum(old_terms)

    local_logs = []
    for a, b, w in zip(left.cores, right.cores, grid.weights):
        deadline.check()
        local_logs.append(_log_local_frobenius(a, b, w))
    right_logs = [0.0] * grid.dimension
    suffix = 0.0
    for j in range(grid.dimension - 1, -1, -1):
        right_logs[j] = suffix
        suffix += local_logs[j]
    if suffix == -math.inf:
        zero = type(left).constant(grid, 0)
        return type(left)(grid, zero.cores, degree=degree, error_bound=old_error,
                          round_info={"method": "zip_up_weighted_Hadamard", "zero_product": True})

    carry = np.ones((1, 1, 1))
    cores, tails, global_tails = [], [], []
    max_matrix_entries = 0
    cuts = max(grid.dimension - 1, 1)
    # Subtract logarithms: tolerance/cuts can underflow for a valid positive
    # subnormal tolerance even though its logarithmic budget is finite.
    log_local_share = math.log(tolerance) - math.log(cuts) if tolerance else -math.inf
    for j, (a, b, sw) in enumerate(zip(left.cores, right.cores, grid.sqrt_weights)):
        deadline.check()
        prefix = carry.shape[0]
        nodes, next_a, next_b = a.shape[1], a.shape[2], b.shape[2]
        matrix_entries = prefix * nodes * next_a * next_b
        first_a_entries = prefix * b.shape[0] * nodes * next_a
        first_b_entries = prefix * a.shape[0] * nodes * next_b
        intermediate_entries = min(first_a_entries, first_b_entries)
        if max(matrix_entries, intermediate_entries, carry.size) > grid.max_core_entries:
            raise ResourceGate("zip-up intermediate entry limit before allocation")
        # Allow for the matrix, SVD outputs/work arrays, prefix, and retained cores.
        working_entries = 4 * matrix_entries + intermediate_entries + carry.size + sum(c.size for c in cores)
        if working_entries > grid.max_total_entries:
            raise ResourceGate("zip-up working entry limit before allocation")
        max_matrix_entries = max(max_matrix_entries, matrix_entries)
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            try:
                if first_a_entries <= first_b_entries:
                    intermediate = np.einsum("sab,aic->sbic", carry, a, optimize=True)
                    values = np.einsum("sbic,bid->sicd", intermediate, b, optimize=True)
                else:
                    intermediate = np.einsum("sab,bid->said", carry, b, optimize=True)
                    values = np.einsum("said,aic->sicd", intermediate, a, optimize=True)
                del intermediate
                values /= sw[None, :, None, None]
            except FloatingPointError as exc:
                raise NumericalGate("nonfinite zip-up contraction") from exc
        deadline.check()
        if j == grid.dimension - 1:
            cores.append(values.reshape(prefix, nodes, 1))
            break
        matrix = values.reshape(prefix * nodes, next_a * next_b)
        u, singular, vh = np.linalg.svd(matrix, full_matrices=False)
        deadline.check()
        if not np.isfinite(singular).all():
            raise NumericalGate("nonfinite zip-up singular values")
        squares = singular.astype(np.longdouble) ** 2
        residual = np.concatenate((np.cumsum(squares[::-1])[::-1], [np.longdouble(0)]))
        log_allowed = log_local_share - right_logs[j]
        rank = 1
        while rank < len(singular):
            tail = float(np.sqrt(residual[rank]))
            if tail == 0 or math.log(tail) <= log_allowed:
                break
            rank += 1
        if rank > max_rank:
            tail_at_cap = float(np.sqrt(residual[min(max_rank, len(singular))]))
            contribution = (0.0 if tail_at_cap == 0 else
                            _exp_bound(math.log(tail_at_cap) + right_logs[j]))
            raise RankGate(f"zip-up cut {j+1}: rank {rank} required, cap {max_rank}; "
                           f"global tail bound at cap {contribution:.6g}, "
                           f"per-cut budget {tolerance/cuts:.6g}")
        tail = float(np.sqrt(residual[rank]))
        global_tail = 0.0 if tail == 0 else _exp_bound(math.log(tail) + right_logs[j])
        tails.append(tail)
        global_tails.append(global_tail)
        core = u[:, :rank].reshape(prefix, nodes, rank)
        grid.check_shapes([c.shape for c in cores] + [core.shape])
        cores.append(core)
        carry = (singular[:rank, None] * vh[:rank]).reshape(rank, next_a, next_b)
        del matrix, values, u, singular, vh
    deadline.check()
    discarded = positive_sum(global_tails)
    if discarded > tolerance * (1 + 64 * np.finfo(float).eps):
        raise NumericalGate("zip-up right-environment tail bound exceeds absolute budget")
    info = {"method": "zip_up_weighted_Hadamard", "reference_scale": reference_scale,
            "reference_scale_definition": "left_L2_norm_times_right_L2_norm",
            "relative_product_norm_guarantee": False,
            "absolute_budget": tolerance, "local_tail_norms": tails,
            "right_environment_log_bounds": right_logs,
            "global_tail_bounds": global_tails, "discarded_norm_sum": discarded,
            "max_rank": max_rank, "max_matrix_entries": max_matrix_entries,
            "arithmetic": "float64", "floating_roundoff_certified": False,
            "elapsed_seconds": time.monotonic() - deadline.started}
    return type(left)(grid, cores, degree=degree,
                      error_bound=positive_sum([old_error, discarded]),
                      last_rounding_error=discarded, round_info=info)


def self_test():
    """Small deterministic algebra only; no population trajectory."""
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("zip_test_dynamic_engine",
              Path(__file__).with_name("CIRCLE_WICK_TT.py"))
    engine = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine)
    Grid, TT = engine.Grid, engine.TensorTrain
    grid = Grid([5, 5, 5])
    p = TT.linear_form(grid, [1, 2, -1], offset=3)
    q = TT.linear_form(grid, [-2, 1, 0.5], offset=1)
    exact = p.mul(q)
    rounded = multiply_round(p, q, atol=1e-11, rtol=0, max_rank=8)
    error = np.linalg.norm(exact.to_dense(weighted=True) - rounded.to_dense(weighted=True))
    assert error <= rounded.last_rounding_error + 3e-12
    assert abs(rounded.expect() - exact.expect()) < 2e-12
    assert isinstance(rounded, TT)
    assert rounded.degree == exact.degree
    failed = False
    try:
        multiply_round(p, q, atol=1e-13, rtol=0, max_rank=1)
    except engine.RankGate:
        failed = True
    assert failed
    zero = multiply_round(p, TT.constant(grid, 0), atol=0, rtol=0)
    assert zero.norm() == 0
    tiny_tolerance_grid = Grid([3, 3, 3])
    one = TT.constant(tiny_tolerance_grid, 1)
    subnormal = multiply_round(one, one, atol=5e-324, rtol=0, max_rank=1)
    assert abs(subnormal.expect() - 1) < 2e-15

    small_grid = Grid([3, 3])
    small_cross = TT.coordinate(small_grid, 0).mul(TT.coordinate(small_grid, 1)).scale(1e-4)
    almost_constant = TT.constant(small_grid, 1).add(small_cross)
    compressed = multiply_round(almost_constant, TT.constant(small_grid, 1),
                                atol=1e-3, rtol=0, max_rank=1)
    compressed_error = np.linalg.norm(almost_constant.to_dense(weighted=True)
                                      - compressed.to_dense(weighted=True))
    assert compressed_error > 1e-6
    assert compressed_error <= compressed.last_rounding_error + 2e-14
    assert compressed.last_rounding_error <= 1e-3

    bounded = Grid([5, 5, 5], max_core_entries=300, max_total_entries=20_000)
    redundant = TT.linear_form(bounded, [1, 2, 3]).add(TT.linear_form(bounded, [-0.5, 1, 0]))
    direct_failed = False
    try:
        redundant.mul(redundant)
    except engine.ResourceGate:
        direct_failed = True
    assert direct_failed
    # A left-to-right local matrix may retain redundant right-environment
    # directions: rank six is needed here although the final function is rank
    # three. The helper must not silently force the smaller cap.
    compact = multiply_round(redundant, redundant, atol=1e-9, rtol=0, max_rank=8)
    assert abs(compact.expect() - 18.25) < 2e-10
    assert compact.round_info["max_matrix_entries"] <= 300
    return {"status": "passed", "tests": ["dynamic_class_identity", "dense_product_match",
            "right_environment_tail_bound", "nonzero_compression_tail", "rank_gate", "zero_product",
            "subnormal_absolute_tolerance",
            "succeeds_below_raw_product_allocation_limit"],
            "compression_arithmetic": "float64; excludes floating/global-feedback certification"}


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if not args.self_test:
        parser.error("only the --self-test entry point is provided")
    print(json.dumps(self_test()))
