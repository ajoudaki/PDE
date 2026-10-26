"""Bounded streamed scaled-Hermite Gaunt products with strong-norm rounding.

No raw rank-product core is formed. Local discarded SVD tails are multiplied
by explicit norms of the unmodified right environment. Exact local product-core
Frobenius norms are computed through physical-mode QR factors, avoiding a rank
fourth-power array. Floating arithmetic and external feedback are not certified.

The absolute strong-norm compression budget is atol + rtol*||left||_L2*||right||_L2.
This reference scale is NOT the norm of the pointwise product. Rank, workspace,
and cooperative time guards fail rather than silently exceed this budget.
"""

import math
import time

import numpy as np


def _base_globals(tt):
    for ancestor in type(tt).__mro__[1:]:
        method = ancestor.__dict__.get("round")
        if method is not None and "_Deadline" in method.__globals__:
            return method.__globals__
    raise TypeError("expected the reviewed Hermite TT subclass of the baseline engine")


def _remaining(deadline):
    deadline.check()
    return deadline.seconds - (time.monotonic() - deadline.started)


def _exp_bound(logarithm):
    if logarithm == -math.inf:
        return 0.0
    return math.exp(logarithm) if logarithm < math.log(np.finfo(float).max) else math.inf


def _log_frobenius(values, deadline):
    flat = values.ravel()
    largest = 0.0
    for start in range(0, flat.size, 65_536):
        deadline.check()
        part = flat[start:start + 65_536]
        if not np.isfinite(part).all():
            raise FloatingPointError("nonfinite tensor in local core norm")
        largest = max(largest, abs(float(np.max(part))), abs(float(np.min(part))))
    if largest == 0:
        return -math.inf
    if not math.isfinite(largest):
        raise FloatingPointError("nonfinite local core norm")
    sums = []
    for start in range(0, flat.size, 65_536):
        deadline.check()
        normalized = flat[start:start + 65_536] / largest
        sums.append(float(np.dot(normalized, normalized)))
        del normalized
    return math.log(largest) + 0.5 * math.log(math.fsum(sums))


def _local_product_norm(a, b, degree_a, degree_b, grid, deadline, engine):
    """Return (log exact product-core Frobenius norm, generic Gaunt bound).

    Aflat=QA*RA and Bflat=QB*RB, with isometric QA,QB, imply
    ||C||F = ||sum_pq RA[u,p] RB[v,q] Gaunt[p,q,k]||F.
    """
    da, db = degree_a, degree_b
    if not np.isfinite(a).all() or not np.isfinite(b).all():
        raise engine["NumericalGate"]("nonfinite coefficient core in physical-QR norm")
    gaunt_entries = (da + 1) * (db + 1) * (da + db + 1)
    flat_entries = a.shape[0] * a.shape[2] * (da + 1) + b.shape[0] * b.shape[2] * (db + 1)
    predicted_cache = min(grid.max_gaunt_cache_entries, grid.gaunt_cache_entries + gaunt_entries)
    scratch = max(min(gaunt_entries, 65_536), 32 * (da + db + 1))
    if (max(gaunt_entries, flat_entries) > grid.max_core_entries
            or predicted_cache + 3 * gaunt_entries + 3 * flat_entries + scratch > grid.max_total_entries):
        raise engine["ResourceGate"]("physical-QR product-norm workspace limit before allocation")
    gaunt, generic_bound = grid.gaunt(da, db, deadline)
    a_flat = a[:, :da + 1, :].transpose(0, 2, 1).reshape(-1, da + 1)
    r_a = np.linalg.qr(a_flat, mode="r")
    del a_flat
    deadline.check()
    if not np.isfinite(r_a).all():
        raise engine["NumericalGate"]("nonfinite first physical-QR factor")
    b_flat = b[:, :db + 1, :].transpose(0, 2, 1).reshape(-1, db + 1)
    r_b = np.linalg.qr(b_flat, mode="r")
    del b_flat
    deadline.check()
    if not np.isfinite(r_b).all():
        raise engine["NumericalGate"]("nonfinite second physical-QR factor")
    temporary = np.einsum("up,pqk->uqk", r_a, gaunt, optimize=True)
    if not np.isfinite(temporary).all():
        raise engine["NumericalGate"]("nonfinite intermediate physical-QR Gaunt contraction")
    reduced = np.einsum("vq,uqk->uvk", r_b, temporary, optimize=True)
    del temporary, r_a, r_b, gaunt
    value = _log_frobenius(reduced, deadline)
    del reduced
    if value == -math.inf and np.any(a != 0) and np.any(b != 0):
        # Some pair of nonzero scalar polynomial slices must have a nonzero
        # product. A completely vanished raw core therefore cannot be trusted.
        raise engine["NumericalGate"]("nonzero local polynomial product vanished numerically")
    return value, generic_bound


def multiply_round(left, right, atol=0.0, rtol=1e-10, max_rank=256, time_limit=None):
    """Return a same-class Hermite TT; never force an insufficient rank cap."""
    left._compatible(right)
    if getattr(left.grid, "representation", None) != "scaled_Hermite_coefficients":
        raise TypeError("coefficient zip requires the scaled-Hermite backend")
    engine = _base_globals(left)
    ResourceGate, RankGate = engine["ResourceGate"], engine["RankGate"]
    NumericalGate, DegreeGate = engine["NumericalGate"], engine["DegreeGate"]
    positive_sum, positive_product = engine["_positive_sum"], engine["_positive_product"]
    grid = left.grid
    deadline = engine["_Deadline"](grid.time_limit if time_limit is None else float(time_limit))
    atol, rtol = float(atol), float(rtol)
    if not all(math.isfinite(x) and x >= 0 for x in (atol, rtol)):
        raise ValueError("invalid coefficient-zip tolerances")
    if isinstance(max_rank, bool) or int(max_rank) != max_rank or max_rank < 1:
        raise ValueError("max_rank must be a positive integer")
    max_rank = int(max_rank)
    degree = tuple(a + b for a, b in zip(left.degree, right.degree))
    if any(d >= n for d, n in zip(degree, grid.orders)):
        raise DegreeGate("coefficient-zip product exceeds retained Hermite mode counts")
    natural_left = left._norm_from_cores(strong=False, time_limit=_remaining(deadline))
    natural_right = right._norm_from_cores(strong=False, time_limit=_remaining(deadline))
    reference = natural_left * natural_right
    tolerance = atol + rtol * reference
    if not math.isfinite(reference) or not math.isfinite(tolerance):
        raise NumericalGate("nonfinite coefficient-zip absolute compression budget")

    local_logs, generic_bounds = [], []
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        try:
            for a, b, da, db in zip(left.cores, right.cores, left.degree, right.degree):
                value, generic = _local_product_norm(a, b, da, db, grid, deadline, engine)
                local_logs.append(value)
                generic_bounds.append(generic)
        except FloatingPointError as exc:
            raise NumericalGate("nonfinite physical-QR product-core norm") from exc
    right_logs, suffix = [0.0] * grid.dimension, 0.0
    for j in range(grid.dimension - 1, -1, -1):
        right_logs[j] = suffix
        suffix += local_logs[j]
    generic_constant = positive_product(*generic_bounds)
    ea, eb, inherited = left.error_bound, right.error_bound, []
    if ea:
        strong_right = right._norm_from_cores(strong=True, time_limit=_remaining(deadline))
        inherited.append(positive_product(generic_constant, ea, strong_right))
    if eb:
        strong_left = left._norm_from_cores(strong=True, time_limit=_remaining(deadline))
        inherited.append(positive_product(generic_constant, eb, strong_left))
    if ea and eb:
        inherited.append(positive_product(generic_constant, ea, eb))
    inherited_error = positive_sum(inherited)
    if suffix == -math.inf:
        zero = type(left).constant(grid, 0)
        return type(left)(grid, zero.cores, degree=degree, error_bound=inherited_error,
                          round_info={"method": "scaled_Hermite_Gaunt_zip", "zero_product": True})

    cuts = max(grid.dimension - 1, 1)
    log_share = math.log(tolerance) - math.log(cuts) if tolerance else -math.inf
    carry = np.ones((1, 1, 1))
    cores, local_tails, global_tails = [], [], []
    max_matrix_entries = 0
    for j, (a, b, da, db, total_modes) in enumerate(zip(
            left.cores, right.cores, left.degree, right.degree, grid.orders)):
        deadline.check()
        prefix, next_a, next_b, active = carry.shape[0], a.shape[2], b.shape[2], da + db + 1
        matrix_entries = prefix * active * next_a * next_b
        prefix_entries = prefix * b.shape[0] * next_a
        transformed_entries = b.shape[0] * active * next_b
        gaunt_entries = (da + 1) * (db + 1) * active
        predicted_cache = min(grid.max_gaunt_cache_entries, grid.gaunt_cache_entries + gaunt_entries)
        scratch = max(min(gaunt_entries, 65_536), 32 * active)
        retained_entries = sum(core.size for core in cores)
        working = (4 * matrix_entries + prefix_entries + transformed_entries + carry.size
                   + predicted_cache + scratch + retained_entries)
        if (max(matrix_entries, prefix_entries, transformed_entries, carry.size) > grid.max_core_entries
                or working > grid.max_total_entries):
            raise ResourceGate("streamed Hermite matrix workspace limit before allocation")
        max_matrix_entries = max(max_matrix_entries, matrix_entries)
        gaunt, _ = grid.gaunt(da, db, deadline)
        values = np.zeros((prefix, active, next_a, next_b))
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            try:
                for p in range(da + 1):
                    deadline.check()
                    partial = np.einsum("sab,ac->sbc", carry, a[:, p, :], optimize=True)
                    transformed = np.einsum("qk,bqd->bkd", gaunt[p], b[:, :db + 1, :], optimize=True)
                    update = np.einsum("sbc,bkd->skcd", partial, transformed, optimize=True)
                    values += update
                    del partial, transformed, update
            except FloatingPointError as exc:
                raise NumericalGate("nonfinite streamed Hermite contraction") from exc
        del gaunt
        if not np.isfinite(values).all():
            raise NumericalGate("nonfinite accumulated streamed Hermite core")
        if not np.any(values != 0) and np.any(carry != 0) and np.any(a != 0) and np.any(b != 0):
            # Prefix cancellation can also be exact; conservatively reject an
            # unresolved vanished contraction rather than certify a false zero.
            raise NumericalGate("nonzero streamed contraction vanished; underflow/cancellation unresolved")
        if j == grid.dimension - 1:
            shape = (prefix, total_modes, 1)
            grid.check_shapes([core.shape for core in cores] + [shape])
            if retained_entries + values.size + math.prod(shape) + grid.gaunt_cache_entries > grid.max_total_entries:
                raise ResourceGate("final Hermite zip core workspace limit before allocation")
            core = np.zeros(shape)
            core[:, :active, 0] = values[:, :, 0, 0]
            cores.append(core)
            del values
            break
        matrix = values.reshape(prefix * active, next_a * next_b)
        u, singular, vh = np.linalg.svd(matrix, full_matrices=False)
        deadline.check()
        if not np.isfinite(singular).all():
            raise NumericalGate("nonfinite coefficient-zip singular values")
        squares = singular.astype(np.longdouble) ** 2
        residual = np.concatenate((np.cumsum(squares[::-1])[::-1], [np.longdouble(0)]))
        allowed = log_share - right_logs[j]
        rank = 1
        while rank < len(singular):
            tail = float(np.sqrt(residual[rank]))
            if tail == 0 or math.log(tail) <= allowed:
                break
            rank += 1
        if rank > max_rank:
            at_cap = float(np.sqrt(residual[min(max_rank, len(singular))]))
            contribution = 0.0 if at_cap == 0 else _exp_bound(math.log(at_cap) + right_logs[j])
            raise RankGate(f"Hermite zip cut {j+1}: rank {rank} required, cap {max_rank}; "
                           f"global tail at cap {contribution:.6g}, cut budget {tolerance/cuts:.6g}")
        tail = float(np.sqrt(residual[rank]))
        global_tail = 0.0 if tail == 0 else _exp_bound(math.log(tail) + right_logs[j])
        local_tails.append(tail)
        global_tails.append(global_tail)
        shape = (prefix, total_modes, rank)
        grid.check_shapes([core.shape for core in cores] + [shape])
        if working + math.prod(shape) > grid.max_total_entries:
            raise ResourceGate("padded Hermite zip core workspace limit before allocation")
        core = np.zeros(shape)
        core[:, :active, :] = u[:, :rank].reshape(prefix, active, rank)
        cores.append(core)
        carry = (singular[:rank, None] * vh[:rank]).reshape(rank, next_a, next_b)
        del matrix, values, u, singular, vh, squares, residual
    deadline.check()
    discarded = positive_sum(global_tails)
    if discarded > tolerance * (1 + 64 * np.finfo(float).eps):
        raise NumericalGate("coefficient-zip tail sum exceeds strong absolute budget")
    info = {"method": "scaled_Hermite_Gaunt_zip", "hermite_scale": grid.hermite_scale,
            "norm": "rho_weighted_Hermite_coefficient_L2", "reference_scale": reference,
            "reference_scale_definition": "natural_operand_L2_norm_product",
            "relative_product_norm_guarantee": False, "absolute_budget": tolerance,
            "local_tail_norms": local_tails, "global_tail_bounds": global_tails,
            "right_environment_log_bounds": right_logs, "local_core_log_frobenius_norms": local_logs,
            "discarded_norm_sum": discarded, "max_rank": max_rank,
            "max_matrix_entries": max_matrix_entries, "product_error_constant": generic_constant,
            "floating_roundoff_certified": False, "global_feedback_certified": False,
            "elapsed_seconds": time.monotonic() - deadline.started}
    return type(left)(grid, cores, degree=degree, error_bound=positive_sum([inherited_error, discarded]),
                      last_rounding_error=discarded, round_info=info)


def self_test():
    """Small deterministic coefficient algebra only; no trajectory."""
    import importlib.util
    from pathlib import Path
    def module(name, filename):
        spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(filename))
        result = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(result)
        return result
    base = module("hermite_zip_test_base", "CIRCLE_WICK_TT.py")
    helper = module("hermite_zip_test_coefficients", "CIRCLE_WICK_TT_HERMITE.py")
    Grid, TT = helper.make_classes(base, scale=2)
    grid = Grid([5, 5, 5])
    p = TT.linear_form(grid, [1, 2, -1], offset=3)
    q = TT.linear_form(grid, [-2, 1, 0.5], offset=1)
    direct = p.mul(q)
    zipped = multiply_round(p, q, atol=1e-10, rtol=0, max_rank=8)
    difference = np.linalg.norm(direct.to_dense(weighted=True) - zipped.to_dense(weighted=True))
    assert difference <= zipped.last_rounding_error + 3e-12
    assert abs(zipped.expect() - direct.expect()) < 2e-12
    assert isinstance(zipped, TT) and zipped.degree == direct.degree
    # Explicit raw local-core Frobenius comparison, including coefficient scale.
    local = direct.cores[1]
    expected = np.linalg.norm(local)
    measured = math.exp(zipped.round_info["local_core_log_frobenius_norms"][1])
    assert abs(measured / expected - 1) < 2e-13
    rejected = False
    try:
        multiply_round(p, q, atol=1e-12, rtol=0, max_rank=1)
    except base.RankGate:
        rejected = True
    assert rejected
    small_grid = Grid([3, 3])
    cross = TT.coordinate(small_grid, 0).mul(TT.coordinate(small_grid, 1)).scale(1e-5)
    almost = TT.constant(small_grid, 1).add(cross)
    compressed = multiply_round(almost, TT.constant(small_grid, 1), atol=1e-3, rtol=0, max_rank=1)
    actual = np.linalg.norm(almost.to_dense(weighted=True) - compressed.to_dense(weighted=True))
    assert actual > 1e-6 and actual <= compressed.last_rounding_error + 3e-14
    bounded = Grid([5, 5, 5], max_core_entries=300, max_total_entries=20_000)
    redundant = TT.linear_form(bounded, [1, 2, 3]).add(TT.linear_form(bounded, [-.5, 1, 0]))
    raw_failed = False
    try:
        redundant.mul(redundant)
    except base.ResourceGate:
        raw_failed = True
    assert raw_failed
    compact = multiply_round(redundant, redundant, atol=1e-8, rtol=0, max_rank=8)
    assert abs(compact.expect() - 18.25) < 3e-10
    assert compact.round_info["max_matrix_entries"] <= 300
    zero = multiply_round(p, TT.constant(grid, 0), atol=0, rtol=0)
    assert zero.norm() == 0
    nonfinite_rejected = False
    try:
        _log_frobenius(np.array([np.nan]), base._Deadline(2))
    except FloatingPointError:
        nonfinite_rejected = True
    assert nonfinite_rejected
    # Finite but badly gauged inputs must fail explicitly, never become zero.
    gauged_grid = Grid([3, 1])
    tail = np.array([[[1e-200]]])
    gp = TT(gauged_grid, [np.array([1e200, 2e200, 0.]).reshape(1, 3, 1), tail], degree=(1, 0))
    gq = TT(gauged_grid, [np.array([1e200, -2e200, 0.]).reshape(1, 3, 1), tail], degree=(1, 0))
    underflow_grid = Grid([1, 1, 1])
    underflow = TT(underflow_grid, [np.array([[[value]]]) for value in (1e-200, 1e100, 1e100)],
                   degree=(0, 0, 0))
    prefix_grid = Grid([1, 1, 1, 1])
    prefix_underflow = TT(prefix_grid,
                         [np.array([[[value]]]) for value in (1e-100, 1e-100, 1e100, 1e100)],
                         degree=(0, 0, 0, 0))
    rejected_gauges = 0
    for aa, bb in ((gp, gq), (underflow, underflow), (prefix_underflow, prefix_underflow)):
        try:
            multiply_round(aa, bb, atol=1e-10, rtol=0, max_rank=4)
        except base.NumericalGate:
            rejected_gauges += 1
    assert rejected_gauges == 3
    return {"status": "passed", "tests": ["dense_strong_product_match", "natural_moment",
            "same_class_degree", "physical_QR_exact_core_norm", "rank_gate", "positive_tail_bound",
            "succeeds_below_raw_core_limit", "zero_product", "nonfinite_norm_rejection",
            "finite_gauge_overflow_rejection", "local_underflow_rejection", "prefix_underflow_rejection"],
            "strong_dense_difference": float(difference), "floating_error_certified": False}


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if not args.self_test:
        parser.error("only --self-test is provided")
    print(json.dumps(self_test()))
