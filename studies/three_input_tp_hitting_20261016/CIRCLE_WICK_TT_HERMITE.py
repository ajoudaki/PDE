"""Bounded scaled-Hermite coefficient TT arithmetic, with no nodal transforms.

The factory adapts a separately loaded baseline TT engine without modifying it.
Core physical row k stores rho**k times the coefficient of He_k/sqrt(k!).
Gaussian moments use unscaled coefficients, whereas QR/SVD rounding acts on
the stronger scaled coefficient norm. Fixed rho >= 1 is an empirical numerical
choice, NOT a uniform product-stability theorem. Exact finite Hermite Gaunt
coefficients and explicit finite multiplication-norm upper bounds are used.

Compression bounds exclude floating arithmetic and external scalar/covariance
feedback. No trajectory is included. Formal source derivatives must still be
formed in the original arithmetic DAG before Gaussian source substitution.
"""

from collections import OrderedDict
import math
import time

import numpy as np


def make_classes(base_engine, scale=2.0):
    """Return (Grid, TensorTrain) classes compatible with the supplied engine.

    Grid.orders are Hermite mode counts, not quadrature orders. Nodal projection
    and nodal zip multiplication must not be used with these classes.
    """
    rho = float(scale)
    if not math.isfinite(rho) or rho < 1:
        raise ValueError("Hermite scale must be finite and at least one")
    BaseGrid, BaseTT = base_engine.Grid, base_engine.TensorTrain
    ResourceGate, NumericalGate = base_engine.ResourceGate, base_engine.NumericalGate
    DegreeGate, Deadline = base_engine.DegreeGate, base_engine._Deadline
    positive_sum, positive_product = base_engine._positive_sum, base_engine._positive_product

    class HermiteGrid(BaseGrid):
        def __init__(self, orders, *, max_gaunt_entries=4_000_000,
                     max_gaunt_cache_entries=8_000_000, **limits):
            requested = tuple(orders)
            if not requested or any(isinstance(n, (bool, np.bool_)) or not np.isfinite(n)
                                    or int(n) != n or n < 1 for n in requested):
                raise ValueError("Hermite mode counts must be positive integers")
            super().__init__([1] * len(requested), **limits)
            self.orders = tuple(int(n) for n in requested)
            self.check_shapes([(1, n, 1) for n in self.orders])
            self.hermite_scale = rho
            self.representation = "scaled_Hermite_coefficients"
            self.nodes = self.weights = self.sqrt_weights = None
            self.log_inverse_min_sqrt_weight = None
            for value in (max_gaunt_entries, max_gaunt_cache_entries):
                if isinstance(value, bool) or int(value) != value or value < 1:
                    raise ValueError("Gaunt allocation limits must be positive integers")
            self.max_gaunt_entries = int(max_gaunt_entries)
            self.max_gaunt_cache_entries = int(max_gaunt_cache_entries)
            exponents = [math.log(rho) * np.arange(n, dtype=float) for n in self.orders]
            if any(float(e[-1]) > 700 for e in exponents):
                raise NumericalGate("Hermite mode scaling exceeds bounded float64 exponent range")
            self.mode_scales = tuple(np.exp(e) for e in exponents)
            self.inverse_mode_scales = tuple(np.exp(-e) for e in exponents)
            for array in self.mode_scales + self.inverse_mode_scales:
                array.setflags(write=False)
            self._gaunt_cache = OrderedDict()
            self.gaunt_cache_entries = 0

        def gaunt(self, degree_left, degree_right, deadline):
            key = (int(degree_left), int(degree_right))
            if key in self._gaunt_cache:
                self._gaunt_cache.move_to_end(key)
                return self._gaunt_cache[key]
            pmax, qmax = key
            shape = (pmax + 1, qmax + 1, pmax + qmax + 1)
            entries = math.prod(shape)
            if entries > min(self.max_gaunt_entries, self.max_gaunt_cache_entries):
                raise ResourceGate("finite Gaunt tensor entry limit before allocation")
            norm_chunk = min(entries, 65_536)
            gaunt_workspace = max(norm_chunk, 32 * shape[2])
            if entries + gaunt_workspace > self.max_total_entries:
                raise ResourceGate("finite Gaunt norm working entry limit before allocation")
            cache_limit = min(self.max_gaunt_cache_entries, self.max_total_entries - gaunt_workspace)
            while self._gaunt_cache and self.gaunt_cache_entries + entries > cache_limit:
                _, (old, _) = self._gaunt_cache.popitem(last=False)
                self.gaunt_cache_entries -= old.size
                del old
            values = np.zeros(shape)
            factorials = np.array([math.lgamma(k + 1) for k in range(shape[2])])
            log_rho = math.log(rho)
            for p in range(pmax + 1):
                deadline.check()
                for q in range(qmax + 1):
                    contractions = np.arange(min(p, q) + 1)
                    output = p + q - 2 * contractions
                    logarithms = (0.5 * (factorials[p] + factorials[q] + factorials[output])
                                  - factorials[contractions] - factorials[p - contractions]
                                  - factorials[q - contractions] - 2 * contractions * log_rho)
                    if np.any(logarithms > math.log(np.finfo(float).max)):
                        raise NumericalGate("scaled Hermite Gaunt coefficient overflow")
                    values[p, q, output] = np.exp(logarithms)
            del factorials, contractions, output, logarithms
            largest = float(np.max(values))  # All Gaunt entries are nonnegative.
            # Bounded chunk workspace rather than two full Gaunt-sized norm
            # temporaries. This changes only bound evaluation/accounting.
            flat, partial_squares = values.ravel(), []
            for start in range(0, entries, norm_chunk):
                deadline.check()
                normalized = flat[start:start + norm_chunk] / largest
                partial_squares.append(float(np.dot(normalized, normalized)))
                del normalized
            frobenius = largest * math.sqrt(math.fsum(partial_squares))
            if not math.isfinite(frobenius):
                raise NumericalGate("nonfinite finite-Gaunt Frobenius bound")
            values.setflags(write=False)
            self._gaunt_cache[key] = (values, frobenius)
            self.gaunt_cache_entries += entries
            return values, frobenius

    class HermiteTT(BaseTT):
        def __init__(self, grid, cores, **metadata):
            if not isinstance(grid, HermiteGrid):
                raise ValueError("scaled-Hermite TT requires its corresponding coefficient Grid")
            super().__init__(grid, cores, **metadata)
            self._check_integral_degree()
            if any(np.any(core[:, degree + 1:, :] != 0)
                   for core, degree in zip(self.cores, self.degree)):
                raise DegreeGate("coefficient core has nonzero modes beyond its declared degree")

        @classmethod
        def _wrap(cls, value, *, mask=False):
            cores = list(value.cores)
            if mask:
                for j, (core, degree) in enumerate(zip(cores, value.degree)):
                    if degree + 1 < core.shape[1]:
                        core = core.copy()
                        core[:, degree + 1:, :] = 0
                        cores[j] = core
            return cls(value.grid, cores, degree=value.degree, error_bound=value.error_bound,
                       last_rounding_error=value.last_rounding_error, round_info=value.round_info,
                       constant_value=value._constant_value)

        @classmethod
        def constant(cls, grid, value=0.0):
            value = float(value)
            if not math.isfinite(value):
                raise NumericalGate("nonfinite Hermite constant")
            cores = []
            for n in grid.orders:
                core = np.zeros((1, n, 1))
                core[0, 0, 0] = 1
                cores.append(core)
            cores[0] *= value
            return cls(grid, cores, degree=(0,) * grid.dimension, constant_value=value)

        @classmethod
        def linear_form(cls, grid, coefficients, offset=0.0):
            coefficients = np.asarray(coefficients, dtype=float)
            offset = float(offset)
            if coefficients.shape != (grid.dimension,):
                raise ValueError("one Gaussian linear coefficient is required per axis")
            if not np.isfinite(coefficients).all() or not math.isfinite(offset):
                raise NumericalGate("nonfinite Hermite linear form")
            if not np.any(coefficients):
                return cls.constant(grid, offset)
            degree = tuple(int(c != 0) for c in coefficients)
            if any(d >= n for d, n in zip(degree, grid.orders)):
                raise DegreeGate("linear form exceeds retained Hermite modes")
            if grid.dimension == 1:
                core = np.zeros((1, grid.orders[0], 1))
                core[0, 0, 0], core[0, 1, 0] = offset, rho * coefficients[0]
                return cls(grid, [core], degree=degree)
            shapes = [(1, grid.orders[0], 2)]
            shapes += [(2, n, 2) for n in grid.orders[1:-1]]
            shapes += [(2, grid.orders[-1], 1)]
            grid.check_shapes(shapes)
            cores = []
            for j, (shape, coefficient) in enumerate(zip(shapes, coefficients)):
                core = np.zeros(shape)
                if j == 0:
                    core[0, 0, 0], core[0, 0, 1] = 1, offset
                    if coefficient:
                        core[0, 1, 1] = rho * coefficient
                elif j == grid.dimension - 1:
                    core[1, 0, 0] = 1
                    if coefficient:
                        core[0, 1, 0] = rho * coefficient
                else:
                    core[0, 0, 0] = core[1, 0, 1] = 1
                    if coefficient:
                        core[0, 1, 1] = rho * coefficient
                cores.append(core)
            return cls(grid, cores, degree=degree)

        def _compatible(self, other):
            if not isinstance(other, HermiteTT) or self.grid.orders != other.grid.orders:
                raise ValueError("Hermite tensor grids or representations differ")

        def _check_integral_degree(self, other_degree=None):
            for j, (degree, n) in enumerate(zip(self.degree, self.grid.orders)):
                if degree >= n:
                    raise DegreeGate(f"axis {j}: degree {degree} exceeds {n} Hermite modes")
            # Inner products pair coefficients directly; their integrand degree
            # does not require another quadrature rule or another mode buffer.
            if other_degree is not None and any(d >= n for d, n in zip(other_degree, self.grid.orders)):
                raise DegreeGate("paired field exceeds retained Hermite modes")

        def add(self, other):
            return self._wrap(BaseTT.add(self, other))

        def scale(self, value):
            return self._wrap(BaseTT.scale(self, value))

        def round(self, atol=0.0, rtol=1e-10, max_rank=256, time_limit=None):
            atol, rtol = float(atol), float(rtol)
            if not all(math.isfinite(x) and x >= 0 for x in (atol, rtol)):
                raise ValueError("invalid Hermite rounding tolerances")
            deadline = Deadline(self.grid.time_limit if time_limit is None else float(time_limit))
            natural_norm = self._norm_from_cores(strong=False, time_limit=deadline.seconds)
            deadline.check()
            target = atol + rtol * natural_norm
            if not math.isfinite(target):
                raise NumericalGate("nonfinite absolute strong-norm rounding budget")
            remaining = deadline.seconds - (time.monotonic() - deadline.started)
            result = self._wrap(BaseTT.round(self, atol=target, rtol=0,
                                            max_rank=max_rank, time_limit=remaining), mask=True)
            result.round_info.update(norm="rho_weighted_Hermite_coefficient_L2", hermite_scale=rho,
                                     degree_mask_after_round=True,
                                     relative_reference_norm="natural_Gaussian_L2",
                                     reference_natural_norm=natural_norm,
                                     user_atol=atol, user_rtol=rtol,
                                     error_bound_scope="strong_norm_compression_only_no_float_or_feedback")
            deadline.check()
            result.round_info["elapsed_seconds"] = time.monotonic() - deadline.started
            return result

        def _norm_from_cores(self, *, strong, time_limit=None):
            """QR-based norm avoids subtractive cancellation in a raw sum TT."""
            deadline = Deadline(self.grid.time_limit if time_limit is None else float(time_limit))
            cores = [core.copy() if strong else core * inverse[None, :, None]
                     for core, inverse in zip(self.cores, self.grid.inverse_mode_scales)]
            for j in range(len(cores) - 1):
                deadline.check()
                left, modes, right = cores[j].shape
                q, r = np.linalg.qr(cores[j].reshape(left * modes, right), mode="reduced")
                cores[j] = q.reshape(left, modes, q.shape[1])
                cores[j + 1] = np.einsum("ab,bic->aic", r, cores[j + 1], optimize=True)
            deadline.check()
            value = float(np.linalg.norm(cores[-1]))
            if not math.isfinite(value):
                raise NumericalGate("nonfinite orthogonalized Hermite norm")
            return value

        def strong_norm(self):
            return self._norm_from_cores(strong=True)

        def norm(self):
            return self._norm_from_cores(strong=False)

        def _inner_raw(self, other):
            deadline = Deadline(self.grid.time_limit)
            state = np.ones((1, 1))
            for a, b, inverse in zip(self.cores, other.cores, self.grid.inverse_mode_scales):
                deadline.check()
                unscaled_a = a * inverse[None, :, None]
                unscaled_b = b * inverse[None, :, None]
                state = np.einsum("ab,aic,bid->cd", state, unscaled_a, unscaled_b, optimize=True)
            deadline.check()
            value = float(state[0, 0])
            if not math.isfinite(value):
                raise NumericalGate("nonfinite natural Hermite inner product")
            return value

        def expect(self, return_error=False):
            deadline = Deadline(self.grid.time_limit)
            state = np.ones(1)
            for core in self.cores:
                deadline.check()
                state = state @ core[:, 0, :]
            deadline.check()
            value = float(state[0])
            if not math.isfinite(value):
                raise NumericalGate("nonfinite Hermite expectation")
            return (value, self.error_bound) if return_error else value

        def sup_bound(self):
            """No finite Gaussian-domain supremum is claimed for a polynomial."""
            return abs(self._constant_value) if self._constant_value is not None else math.inf

        def mul(self, other):
            self._compatible(other)
            if self._constant_value is not None:
                return other.scale(self._constant_value)
            if other._constant_value is not None:
                return self.scale(other._constant_value)
            grid = self.grid
            deadline = Deadline(grid.time_limit)
            degree = tuple(a + b for a, b in zip(self.degree, other.degree))
            if any(d >= n for d, n in zip(degree, grid.orders)):
                raise DegreeGate("Hermite product exceeds fixed retained mode counts")
            shapes = [(a.shape[0] * b.shape[0], n, a.shape[2] * b.shape[2])
                      for a, b, n in zip(self.cores, other.cores, grid.orders)]
            grid.check_shapes(shapes)
            output_entries = sum(math.prod(shape) for shape in shapes)
            cores, constants = [], []
            with np.errstate(over="raise", invalid="raise", divide="raise"):
                try:
                    for axis, (a, b, shape, da, db) in enumerate(zip(
                            self.cores, other.cores, shapes, self.degree, other.degree)):
                        deadline.check()
                        gaunt_entries = (da + 1) * (db + 1) * (da + db + 1)
                        intermediate_entries = b.shape[0] * (da + db + 1) * b.shape[2]
                        predicted_cache = min(grid.max_gaunt_cache_entries,
                                              grid.gaunt_cache_entries + gaunt_entries)
                        gaunt_workspace = max(min(gaunt_entries, 65_536), 32 * (da + db + 1))
                        if (output_entries + math.prod(shape) + intermediate_entries
                                + predicted_cache + gaunt_workspace > grid.max_total_entries):
                            raise ResourceGate("Hermite product working entry limit before allocation")
                        gaunt, bound = grid.gaunt(da, db, deadline)
                        constants.append(bound)
                        core = np.zeros(shape)
                        for p in range(da + 1):
                            deadline.check()
                            transformed = np.einsum("qk,bqd->bkd", gaunt[p], b[:, :db + 1, :], optimize=True)
                            update = np.einsum("ac,bkd->abkcd", a[:, p, :], transformed,
                                               optimize=True).reshape(shape[0], da + db + 1, shape[2])
                            core[:, :da + db + 1, :] += update
                            del transformed, update
                        cores.append(core)
                        del gaunt
                except FloatingPointError as exc:
                    raise NumericalGate("nonfinite scaled Hermite product") from exc
            deadline.check()
            operator_bound = positive_product(*constants)
            ea, eb, terms = self.error_bound, other.error_bound, []
            if ea:
                deadline.check()
                remaining = deadline.seconds - (time.monotonic() - deadline.started)
                other_norm = other._norm_from_cores(strong=True, time_limit=remaining)
                terms.append(positive_product(operator_bound, ea, other_norm))
            if eb:
                deadline.check()
                remaining = deadline.seconds - (time.monotonic() - deadline.started)
                self_norm = self._norm_from_cores(strong=True, time_limit=remaining)
                terms.append(positive_product(operator_bound, eb, self_norm))
            if ea and eb:
                terms.append(positive_product(operator_bound, ea, eb))
            deadline.check()
            return HermiteTT(grid, cores, degree=degree, error_bound=positive_sum(terms),
                             round_info={"method": "finite_scaled_Hermite_Gaunt_product",
                                         "hermite_scale": rho, "product_error_constant": operator_bound,
                                         "axis_Gaunt_Frobenius_bounds": constants,
                                         "fixed_scale_uniform_product_stability_claim": False,
                                         "floating_roundoff_certified": False,
                                         "elapsed_seconds": time.monotonic() - deadline.started})

        hadamard = mul

        def to_dense(self, max_entries=100_000, weighted=False):
            """Diagnostic coefficient tensor; weighted=True returns rho-scaled coefficients."""
            if math.prod(self.grid.orders) > max_entries:
                raise ResourceGate("dense Hermite coefficient diagnostic entry limit")
            array = self.cores[0][0]
            for core in self.cores[1:]:
                array = np.tensordot(array, core, axes=(-1, 0))
            array = array[..., 0]
            if not weighted:
                for j, inverse in enumerate(self.grid.inverse_mode_scales):
                    shape = [1] * self.grid.dimension
                    shape[j] = len(inverse)
                    array = array * inverse.reshape(shape)
            return array

        def append_independent(self, orders):
            raise NotImplementedError("use fixed upfront independent axes for the coefficient prototype")

    return HermiteGrid, HermiteTT


def self_test():
    """Tiny deterministic algebra only; no population trajectory."""
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("hermite_test_dynamic_engine",
              Path(__file__).with_name("CIRCLE_WICK_TT.py"))
    engine = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine)
    Grid, TT = make_classes(engine, scale=2)
    grid = Grid([9, 9, 9])
    x, y, z = [TT.coordinate(grid, j) for j in range(3)]
    assert abs(x.norm() - 1) < 2e-15 and abs(x.strong_norm() - 2) < 2e-15
    p = TT.linear_form(grid, [1, 2, -1], offset=3)
    square = p.mul(p)
    assert abs(square.expect() - 15) < 2e-12
    assert abs(square.inner(square) - 513) < 2e-10
    rounded = square.round(atol=1e-10, rtol=0, max_rank=16)
    strong_error = np.linalg.norm(square.to_dense(weighted=True) - rounded.to_dense(weighted=True))
    assert strong_error <= rounded.last_rounding_error + 2e-12
    assert isinstance(rounded.add(x).scale(2), TT)
    assert abs(rounded.norm() ** 2 - 513) < 2e-9
    # Degree masks retain exact forbidden-mode zeros after a floating SVD.
    assert all(np.all(core[:, degree + 1:, :] == 0)
               for core, degree in zip(rounded.cores, rounded.degree))
    gate = False
    try:
        square.round(atol=1e-14, rtol=0, max_rank=1)
    except engine.RankGate:
        gate = True
    assert gate
    small = Grid([5, 5])
    xy = TT.coordinate(small, 0).mul(TT.coordinate(small, 1)).scale(1e-4)
    almost = TT.constant(small, 1).add(xy)
    compressed = almost.round(atol=1e-3, rtol=0, max_rank=1)
    actual = np.linalg.norm(almost.to_dense(weighted=True) - compressed.to_dense(weighted=True))
    assert actual > 1e-6 and actual <= compressed.last_rounding_error + 2e-14
    # The h81 noise example is represented exactly as coefficients. Its large
    # product is intentional: fixed rho makes the input error visible, not benign.
    high_grid = Grid([163])
    core = np.zeros((1, 163, 1))
    core[0, 81, 0] = 1e-17 * 2.0**81
    noise = TT(high_grid, [core], degree=(81,))
    noise_square = noise.mul(noise)
    natural = noise_square.to_dense()
    log_g = (0.5 * (2 * math.lgamma(82) + math.lgamma(109))
             - math.lgamma(28) - 2 * math.lgamma(55))
    expected = math.exp(log_g) * 1e-34
    assert abs(natural[108] / expected - 1) < 3e-13
    assert noise.strong_norm() > 1e7 and noise_square.norm() >= expected
    assert abs(noise_square.expect() / 1e-34 - 1) < 3e-13
    return {"status": "passed", "tests": ["natural_versus_strong_norm", "Gaussian_moments",
            "finite_Gaunt_product", "strong_rounding_tail", "nonzero_discarded_tail",
            "subclass_preservation", "post_round_degree_mask", "rank_gate", "h81_noise_amplification"],
            "h81_noise_natural_norm": noise.norm(), "h81_noise_strong_norm": noise.strong_norm(),
            "h81_noise_square_mode108": float(natural[108]), "hermite_scale": 2,
            "floating_error_certified": False, "fixed_scale_uniform_product_stability_claim": False}


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if not args.self_test:
        parser.error("only --self-test is provided")
    print(json.dumps(self_test()))
