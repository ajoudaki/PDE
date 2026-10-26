"""Bounded tensor-train arithmetic on deterministic Gaussian collocation grids.

This module evaluates finite polynomials, not neuron samples. Each core includes
the square root of its one-dimensional Gaussian quadrature weight. Ordinary TT
inner products therefore equal weighted collocation inner products. Degree
metadata checks when these are also polynomial-exact Gaussian integrals.

Rounding errors are measured by weighted SVD tails. ``error_bound`` propagates
these errors in the fixed discrete weighted norm, in exact arithmetic; it does
not certify float64 LAPACK/roots errors or feedback through externally supplied
scalar coefficients and source covariances. ``last_rounding_error`` is the sum
of this round's discarded tail norms. No compression is performed silently.
The rank gate rejects a requested tolerance that its maximum rank cannot meet.

Source derivatives must be formed on the original named-source graph BEFORE
Gaussian factorization and TT evaluation. This module does not infer them from
the whitened tensor. It contains no population trajectory runner.
"""

from functools import lru_cache
import math
import time

import numpy as np
from scipy.special import roots_hermitenorm


class TTError(RuntimeError):
    pass


class ResourceGate(TTError):
    pass


class RankGate(ResourceGate):
    pass


class DegreeGate(TTError):
    pass


class NumericalGate(TTError):
    pass


class _Deadline:
    def __init__(self, seconds):
        if not math.isfinite(seconds) or seconds <= 0:
            raise ValueError("time_limit must be positive and finite")
        self.started = time.monotonic()
        self.seconds = seconds

    def check(self):
        if time.monotonic() - self.started >= self.seconds:
            raise ResourceGate("TT operation time limit")


@lru_cache(maxsize=64)
def _normal_rule(order):
    nodes, weights = roots_hermitenorm(order)
    weights = weights / math.sqrt(2 * math.pi)
    weights = weights / weights.sum()
    if (not np.isfinite(nodes).all() or not np.isfinite(weights).all()
            or np.any(weights <= 0)):
        raise NumericalGate("nonpositive/nonfinite float64 Gaussian quadrature rule")
    nodes.setflags(write=False)
    weights.setflags(write=False)
    return nodes, weights


class Grid:
    """Fixed independent standard-normal axes, including inactive future axes.

    Memory guards count real entries, not bytes. Time checks are cooperative:
    a single dense LAPACK call cannot be interrupted by this Python class.
    """

    def __init__(self, orders, *, max_core_entries=8_000_000,
                 max_total_entries=32_000_000, max_raw_rank=2048,
                 time_limit=60.0):
        self.orders = tuple(int(n) for n in orders)
        if not self.orders or any(n < 1 for n in self.orders):
            raise ValueError("orders must be a nonempty list of positive integers")
        self.dimension = len(self.orders)
        self.max_core_entries = int(max_core_entries)
        self.max_total_entries = int(max_total_entries)
        self.max_raw_rank = int(max_raw_rank)
        self.time_limit = float(time_limit)
        if min(self.max_core_entries, self.max_total_entries, self.max_raw_rank) < 1:
            raise ValueError("memory and rank limits must be positive")
        if not math.isfinite(self.time_limit) or self.time_limit <= 0:
            raise ValueError("time_limit must be positive and finite")
        rules = [_normal_rule(n) for n in self.orders]
        self.nodes = tuple(rule[0] for rule in rules)
        self.weights = tuple(rule[1] for rule in rules)
        self.sqrt_weights = tuple(np.sqrt(w) for w in self.weights)
        for w in self.sqrt_weights:
            w.setflags(write=False)
        self.log_inverse_min_sqrt_weight = -0.5 * sum(
            math.log(float(w.min())) for w in self.weights)

    def check_shapes(self, shapes):
        total = 0
        for left, size, right in shapes:
            entries = int(left) * int(size) * int(right)
            if max(left, right) > self.max_raw_rank:
                raise ResourceGate("raw TT rank limit before allocation")
            if entries > self.max_core_entries:
                raise ResourceGate("TT core entry limit before allocation")
            total += entries
        if total > self.max_total_entries:
            raise ResourceGate("total TT entry limit before allocation")


def _positive_sum(terms):
    """Nonnegative error bounds may be infinite; never form zero times infinity."""
    return math.fsum(terms) if all(math.isfinite(x) for x in terms) else math.inf


def _positive_product(*values):
    if any(x == 0 for x in values):
        return 0.0
    if any(not math.isfinite(x) for x in values):
        return math.inf
    logarithm = sum(math.log(x) for x in values)
    return math.exp(logarithm) if logarithm < math.log(np.finfo(float).max) else math.inf


class TensorTrain:
    """Immutable weighted cores; arithmetic returns a new train.

    ``degree`` contains per-axis polynomial degree upper bounds. ``ranks``
    contains only internal bond ranks. Boundary ranks are one.
    """

    def __init__(self, grid, cores, *, degree=None, error_bound=0.0,
                 last_rounding_error=0.0, round_info=None, constant_value=None):
        self.grid = grid
        if len(cores) != grid.dimension:
            raise ValueError("one core is required for each grid axis")
        arrays = tuple(np.asarray(a, dtype=np.float64) for a in cores)
        shapes = [a.shape for a in arrays]
        if any(len(s) != 3 for s in shapes):
            raise ValueError("cores must have shape (left_rank, nodes, right_rank)")
        grid.check_shapes(shapes)
        for j, a in enumerate(arrays):
            if a.shape[1] != grid.orders[j]:
                raise ValueError("core node count disagrees with grid")
            if j and arrays[j - 1].shape[2] != a.shape[0]:
                raise ValueError("adjacent TT ranks disagree")
            if not np.isfinite(a).all():
                raise NumericalGate("nonfinite TT core")
            a.setflags(write=False)
        if arrays[0].shape[0] != 1 or arrays[-1].shape[2] != 1:
            raise ValueError("boundary TT ranks must be one")
        self.cores = arrays
        self.degree = tuple(int(x) for x in (degree if degree is not None
                                             else (n - 1 for n in grid.orders)))
        if len(self.degree) != grid.dimension or min(self.degree) < 0:
            raise ValueError("invalid degree metadata")
        self.error_bound = float(error_bound)
        if self.error_bound < 0 or math.isnan(self.error_bound):
            raise ValueError("invalid compression error bound")
        self.last_rounding_error = float(last_rounding_error)
        self.round_info = dict(round_info or {})
        self._constant_value = constant_value

    @property
    def ranks(self):
        return tuple(a.shape[2] for a in self.cores[:-1])

    @property
    def entries(self):
        return sum(a.size for a in self.cores)

    @classmethod
    def constant(cls, grid, value=0.0):
        value = float(value)
        if not math.isfinite(value):
            raise NumericalGate("nonfinite constant")
        cores = [w.reshape(1, -1, 1).copy() for w in grid.sqrt_weights]
        cores[0] *= value
        return cls(grid, cores, degree=(0,) * grid.dimension, constant_value=value)

    @classmethod
    def coordinate(cls, grid, axis):
        if not 0 <= axis < grid.dimension:
            raise ValueError("coordinate axis outside grid")
        coefficients = np.zeros(grid.dimension)
        coefficients[axis] = 1
        return cls.linear_form(grid, coefficients)

    @classmethod
    def linear_form(cls, grid, coefficients, offset=0.0):
        coefficients = np.asarray(coefficients, dtype=np.float64)
        offset = float(offset)
        if coefficients.shape != (grid.dimension,):
            raise ValueError("one linear coefficient is required per axis")
        if not np.isfinite(coefficients).all() or not math.isfinite(offset):
            raise NumericalGate("nonfinite linear form")
        if not np.any(coefficients):
            return cls.constant(grid, offset)
        degree = tuple(int(c != 0) for c in coefficients)
        if grid.dimension == 1:
            values = (offset + coefficients[0] * grid.nodes[0]) * grid.sqrt_weights[0]
            return cls(grid, [values.reshape(1, -1, 1)], degree=degree)
        shapes = [(1, grid.orders[0], 2)]
        shapes += [(2, n, 2) for n in grid.orders[1:-1]]
        shapes += [(2, grid.orders[-1], 1)]
        grid.check_shapes(shapes)
        cores = []
        for j, (nodes, sw) in enumerate(zip(grid.nodes, grid.sqrt_weights)):
            f = coefficients[j] * nodes
            if j == 0:
                a = np.empty((1, len(nodes), 2))
                a[0, :, 0] = 1
                a[0, :, 1] = f + offset
            elif j == grid.dimension - 1:
                a = np.empty((2, len(nodes), 1))
                a[0, :, 0] = f
                a[1, :, 0] = 1
            else:
                a = np.zeros((2, len(nodes), 2))
                a[0, :, 0] = 1
                a[0, :, 1] = f
                a[1, :, 1] = 1
            cores.append(a * sw[None, :, None])
        return cls(grid, cores, degree=degree)

    def _compatible(self, other):
        if not isinstance(other, TensorTrain) or self.grid.orders != other.grid.orders:
            raise ValueError("tensor grids differ")

    def scale(self, value):
        value = float(value)
        if not math.isfinite(value):
            raise NumericalGate("nonfinite scalar multiplier")
        if value == 0:
            return self.constant(self.grid, 0)
        if self._constant_value is not None:
            return self.constant(self.grid, value * self._constant_value)
        cores = list(self.cores)
        cores[0] = cores[0] * value
        return TensorTrain(self.grid, cores, degree=self.degree,
                           error_bound=abs(value) * self.error_bound)

    def add(self, other):
        self._compatible(other)
        if self._constant_value == 0:
            return other
        if other._constant_value == 0:
            return self
        if self._constant_value is not None and other._constant_value is not None:
            return self.constant(self.grid, self._constant_value + other._constant_value)
        deadline = _Deadline(self.grid.time_limit)
        degree = tuple(max(a, b) for a, b in zip(self.degree, other.degree))
        error = _positive_sum([self.error_bound, other.error_bound])
        if self.grid.dimension == 1:
            return TensorTrain(self.grid, [self.cores[0] + other.cores[0]],
                               degree=degree, error_bound=error)
        shapes = [(1, self.grid.orders[0], self.cores[0].shape[2] + other.cores[0].shape[2])]
        shapes += [(a.shape[0] + b.shape[0], a.shape[1], a.shape[2] + b.shape[2])
                   for a, b in zip(self.cores[1:-1], other.cores[1:-1])]
        shapes += [(self.cores[-1].shape[0] + other.cores[-1].shape[0], self.grid.orders[-1], 1)]
        self.grid.check_shapes(shapes)
        cores = []
        for j, (a, b) in enumerate(zip(self.cores, other.cores)):
            deadline.check()
            if j == 0:
                c = np.concatenate((a, b), axis=2)
            elif j == self.grid.dimension - 1:
                c = np.concatenate((a, b), axis=0)
            else:
                c = np.zeros(shapes[j])
                c[:a.shape[0], :, :a.shape[2]] = a
                c[a.shape[0]:, :, a.shape[2]:] = b
            cores.append(c)
        deadline.check()
        return TensorTrain(self.grid, cores, degree=degree, error_bound=error)

    def sup_bound(self):
        """Upper bound on the maximum absolute value on the finite grid."""
        factors = []
        with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
            for core, sw in zip(self.cores, self.grid.sqrt_weights):
                slices = core / sw[None, :, None]
                factors.append(float(np.sqrt(np.sum(slices * slices, axis=(0, 2))).max()))
        return _positive_product(*factors)

    def mul(self, other):
        self._compatible(other)
        if self._constant_value is not None:
            return other.scale(self._constant_value)
        if other._constant_value is not None:
            return self.scale(other._constant_value)
        deadline = _Deadline(self.grid.time_limit)
        shapes = [(a.shape[0] * b.shape[0], a.shape[1], a.shape[2] * b.shape[2])
                  for a, b in zip(self.cores, other.cores)]
        self.grid.check_shapes(shapes)
        cores = []
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            try:
                for a, b, sw, shape in zip(self.cores, other.cores, self.grid.sqrt_weights, shapes):
                    deadline.check()
                    c = np.einsum("aic,bid->abicd", a, b, optimize=True).reshape(shape)
                    c /= sw[None, :, None]
                    cores.append(c)
            except FloatingPointError as exc:
                raise NumericalGate("nonfinite weighted Hadamard product") from exc
        deadline.check()
        ea, eb = self.error_bound, other.error_bound
        terms = []
        if ea:
            terms.append(_positive_product(ea, other.sup_bound()))
        if eb:
            terms.append(_positive_product(eb, self.sup_bound()))
        if ea and eb:
            logarithm = math.log(ea) + math.log(eb) + self.grid.log_inverse_min_sqrt_weight
            terms.append(math.exp(logarithm) if logarithm < math.log(np.finfo(float).max)
                         else math.inf)
        error = _positive_sum(terms)
        degree = tuple(a + b for a, b in zip(self.degree, other.degree))
        return TensorTrain(self.grid, cores, degree=degree, error_bound=error)

    hadamard = mul

    def _check_integral_degree(self, other_degree=None):
        degree = self.degree if other_degree is None else tuple(
            a + b for a, b in zip(self.degree, other_degree))
        for axis, (d, n) in enumerate(zip(degree, self.grid.orders)):
            if d > 2 * n - 1:
                raise DegreeGate(f"axis {axis}: integrand degree {d} exceeds GH exactness {2*n-1}")

    def expect(self, return_error=False):
        self._check_integral_degree()
        deadline = _Deadline(self.grid.time_limit)
        state = np.ones(1)
        for core, sw in zip(self.cores, self.grid.sqrt_weights):
            deadline.check()
            state = state @ np.einsum("aib,i->ab", core, sw, optimize=True)
        deadline.check()
        value = float(state[0])
        if not math.isfinite(value):
            raise NumericalGate("nonfinite TT expectation")
        return (value, self.error_bound) if return_error else value

    def _inner_raw(self, other):
        deadline = _Deadline(self.grid.time_limit)
        state = np.ones((1, 1))
        for a, b in zip(self.cores, other.cores):
            deadline.check()
            state = np.einsum("ab,aic,bid->cd", state, a, b, optimize=True)
        deadline.check()
        value = float(state[0, 0])
        if not math.isfinite(value):
            raise NumericalGate("nonfinite TT inner product")
        return value

    def inner(self, other, return_error=False):
        self._compatible(other)
        self._check_integral_degree(other.degree)
        value = self._inner_raw(other)
        if not return_error:
            return value
        error = _positive_sum([
            _positive_product(self.error_bound, other.norm()),
            _positive_product(other.error_bound, self.norm()),
            _positive_product(self.error_bound, other.error_bound),
        ])
        return value, error

    def norm(self):
        self._check_integral_degree(self.degree)
        squared = self._inner_raw(self)
        if squared < 0:
            raise NumericalGate("negative floating TT norm square")
        return math.sqrt(squared)

    def round(self, atol=0.0, rtol=1e-10, max_rank=256, time_limit=None):
        """Return a rounded train; fail rather than exceed tolerance at max_rank.

        Tolerance applies to THIS rounding: atol + rtol * norm(input train).
        Existing propagated compression error is retained, not reset. The sum
        of discarded SVD tail norms bounds this round's tensor error in exact
        arithmetic. A left QR sweep and right SVD sweep preserve the actual
        weighted measure, including very small quadrature weights.
        """
        atol, rtol = float(atol), float(rtol)
        if not all(math.isfinite(x) and x >= 0 for x in (atol, rtol)) or max_rank < 1:
            raise ValueError("invalid rounding tolerance or rank")
        max_rank = int(max_rank)
        self._check_integral_degree(self.degree)
        deadline = _Deadline(self.grid.time_limit if time_limit is None else time_limit)
        if self.grid.dimension == 1 or self._constant_value is not None:
            return TensorTrain(self.grid, self.cores, degree=self.degree,
                               error_bound=self.error_bound,
                               round_info={"discarded_norm_sum": 0.0, "tail_norms": [],
                                           "max_rank": max_rank, "arithmetic": "float64"},
                               constant_value=self._constant_value)
        cores = [a.copy() for a in self.cores]
        for j in range(len(cores) - 1):
            deadline.check()
            left, nodes, right = cores[j].shape
            q, r = np.linalg.qr(cores[j].reshape(left * nodes, right), mode="reduced")
            deadline.check()
            cores[j] = q.reshape(left, nodes, q.shape[1])
            cores[j + 1] = np.einsum("ab,bic->aic", r, cores[j + 1], optimize=True)
        input_norm = float(np.linalg.norm(cores[-1]))
        if not math.isfinite(input_norm):
            raise NumericalGate("nonfinite orthogonalized TT norm")
        tolerance = atol + rtol * input_norm
        per_cut = tolerance / (len(cores) - 1)
        tails = []
        for j in range(len(cores) - 1, 0, -1):
            deadline.check()
            left, nodes, right = cores[j].shape
            u, singular, vh = np.linalg.svd(cores[j].reshape(left, nodes * right),
                                           full_matrices=False)
            deadline.check()
            if not np.isfinite(singular).all():
                raise NumericalGate("nonfinite SVD singular values")
            squares = singular.astype(np.longdouble) ** 2
            residual = np.concatenate((np.cumsum(squares[::-1])[::-1], [np.longdouble(0)]))
            rank = 1
            while rank < len(singular) and residual[rank] > np.longdouble(per_cut) ** 2:
                rank += 1
            if rank > max_rank:
                achievable = float(np.sqrt(residual[min(max_rank, len(singular))]))
                raise RankGate(f"cut {j}: rank {rank} required, cap {max_rank}; "
                               f"tail at cap {achievable:.6g}, budget {per_cut:.6g}")
            tail = float(np.sqrt(residual[rank]))
            tails.append(tail)
            cores[j] = vh[:rank].reshape(rank, nodes, right)
            transfer = u[:, :rank] * singular[:rank][None, :]
            cores[j - 1] = np.einsum("aib,bc->aic", cores[j - 1], transfer, optimize=True)
        deadline.check()
        discarded = math.fsum(tails)
        if discarded > tolerance * (1 + 32 * np.finfo(float).eps):
            raise NumericalGate("accumulated SVD tail exceeds rounding budget")
        info = {"input_norm": input_norm, "requested_tolerance": tolerance,
                "discarded_norm_sum": discarded, "tail_norms": tails,
                "max_rank": max_rank, "arithmetic": "float64",
                "floating_roundoff_certified": False,
                "elapsed_seconds": time.monotonic() - deadline.started}
        return TensorTrain(self.grid, cores, degree=self.degree,
                           error_bound=_positive_sum([self.error_bound, discarded]),
                           last_rounding_error=discarded, round_info=info)

    def append_independent(self, orders):
        """Append axes on which this polynomial is constant."""
        orders = tuple(int(n) for n in orders)
        if not orders:
            return self
        old = self.grid
        grid = Grid(old.orders + orders, max_core_entries=old.max_core_entries,
                    max_total_entries=old.max_total_entries, max_raw_rank=old.max_raw_rank,
                    time_limit=old.time_limit)
        cores = list(self.cores) + [w.reshape(1, -1, 1).copy()
                                  for w in grid.sqrt_weights[old.dimension:]]
        return TensorTrain(grid, cores, degree=self.degree + (0,) * len(orders),
                           error_bound=self.error_bound, constant_value=self._constant_value)

    def to_dense(self, max_entries=100_000, weighted=False):
        """Small diagnostic only; the solver must not materialize a tensor grid."""
        entries = math.prod(self.grid.orders)
        if entries > max_entries:
            raise ResourceGate("dense diagnostic entry limit")
        array = self.cores[0][0]
        for core in self.cores[1:]:
            array = np.tensordot(array, core, axes=(-1, 0))
        array = array[..., 0]
        if not weighted:
            for j, sw in enumerate(self.grid.sqrt_weights):
                shape = [1] * self.grid.dimension
                shape[j] = len(sw)
                array = array / sw.reshape(shape)
        return array


def self_test():
    """Tiny deterministic algebra checks; no population trajectory."""
    grid = Grid([5, 5, 4])
    x = [TensorTrain.coordinate(grid, j) for j in range(3)]
    one = TensorTrain.constant(grid, 1)
    p = x[0].mul(x[0]).add(x[1].scale(2)).add(one.scale(3))
    q = x[0].add(x[2]).add(one)
    assert abs(one.expect() - 1) < 2e-14
    assert abs(p.expect() - 4) < 2e-13
    assert abs(p.inner(p) - 22) < 2e-12
    assert abs(p.inner(q) - 4) < 2e-12
    rounded = p.round(atol=1e-12, rtol=0, max_rank=8)
    dense_error = np.linalg.norm(p.to_dense(weighted=True) - rounded.to_dense(weighted=True))
    assert dense_error <= rounded.last_rounding_error + 5e-13
    assert abs(rounded.inner(q) - 4) < 2e-12
    assert all(a <= 8 for a in rounded.ranks)
    linear = TensorTrain.linear_form(grid, [2, -3, 4], offset=5)
    assert abs(linear.expect() - 5) < 2e-13
    assert abs(linear.inner(linear) - 54) < 2e-12
    perturbation = one.add(x[0].mul(x[1]).scale(1e-8))
    compressed = perturbation.round(atol=3e-8, rtol=0, max_rank=1)
    error = np.linalg.norm(perturbation.to_dense(weighted=True) - compressed.to_dense(weighted=True))
    assert error <= compressed.last_rounding_error + 3e-15
    assert compressed.last_rounding_error > 0
    rank_failed = False
    try:
        one.add(x[0].mul(x[1])).round(atol=1e-13, rtol=0, max_rank=1)
    except RankGate:
        rank_failed = True
    assert rank_failed
    degree_failed = False
    try:
        TensorTrain.coordinate(Grid([1]), 0).norm()
    except DegreeGate:
        degree_failed = True
    assert degree_failed
    appended = linear.append_independent([3, 4])
    assert abs(appended.expect() - 5) < 2e-13
    assert abs(appended.norm() - linear.norm()) < 2e-13
    small = Grid([5, 5], max_core_entries=10)
    guarded = False
    try:
        a = TensorTrain.linear_form(small, [1, 1])
        a.mul(a)
    except ResourceGate:
        guarded = True
    assert guarded
    return {"status": "passed", "tests": ["moments", "weighted_product", "linear_form",
            "SVD_tail_bound", "rank_gate", "degree_gate", "inactive_axes", "allocation_gate"],
            "arithmetic": "float64; compression bounds exclude floating/global-feedback errors"}


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if not args.self_test:
        parser.error("this arithmetic library only has the --self-test entry point")
    print(json.dumps(self_test()))
