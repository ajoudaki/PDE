"""Full-history population Euler with canonical DAGs and bounded TT evaluation.

The DAG polynomial recurrence and formal named-source differentiation are
untruncated. Gaussian quadrature orders (or coefficient mode counts in the
optional Hermite backend) cover the declared finite horizon.
Tensor-train rounding is an explicit numerical approximation; local weighted
L2 compression bounds do NOT certify accumulated scalar-feedback or trajectory
error. No random Gaussian draws, feature freezing, ridge or source rank
discarding is used. Ill-conditioned source factors stop the computation.

No trajectory runs on import. The CLI requires a fresh study-owned output
directory and records source snapshots, hashes, guards and partial status.
"""

import argparse
from collections import OrderedDict
import hashlib
import importlib.util
import json
from pathlib import Path
import platform
import resource
import sys
import time

import numpy as np

sys.dont_write_bytecode = True
STUDY = Path(__file__).resolve().parent


def diagnostic_json(value):
    """Serialize infinite error bounds explicitly, never as a JSON number.

    Actual state moments/predictions pass separate finiteness gates. Strings
    here report unavailable or unbounded numerical diagnostics honestly.
    """
    if isinstance(value, dict):
        return {key: diagnostic_json(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [diagnostic_json(item) for item in value]
    if isinstance(value, (float, np.floating)):
        if np.isnan(value):
            return "NaN_diagnostic"
        if np.isposinf(value):
            return "+infinity"
        if np.isneginf(value):
            return "-infinity"
        return float(value)
    if isinstance(value, np.integer):
        return int(value)
    return value


class ResourceGate(RuntimeError):
    pass


class SourceRankGate(RuntimeError):
    pass


def _engine():
    path = STUDY / "CIRCLE_WICK_TT.py"
    name = "circle_population_tt_engine"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        try:
            spec.loader.exec_module(module)
        except BaseException:
            sys.modules.pop(name, None)
            raise
    return sys.modules[name]


def _projection_helper():
    path = STUDY / "CIRCLE_WICK_TT_POLYNOMIAL.py"
    name = "circle_population_tt_polynomial_projection"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        try:
            spec.loader.exec_module(module)
        except BaseException:
            sys.modules.pop(name, None)
            raise
    return sys.modules[name]


def _zip_helper():
    path = STUDY / "CIRCLE_WICK_TT_ZIP.py"
    name = "circle_population_tt_zip_product"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        try:
            spec.loader.exec_module(module)
        except BaseException:
            sys.modules.pop(name, None)
            raise
    return sys.modules[name]


def _hermite_helper():
    path = STUDY / "CIRCLE_WICK_TT_HERMITE.py"
    name = "circle_population_tt_scaled_Hermite"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        try:
            spec.loader.exec_module(module)
        except BaseException:
            sys.modules.pop(name, None)
            raise
    return sys.modules[name]


def _hermite_zip_helper():
    path = STUDY / "CIRCLE_WICK_TT_HERMITE_ZIP.py"
    name = "circle_population_tt_Hermite_zip_product"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        try:
            spec.loader.exec_module(module)
        except BaseException:
            sys.modules.pop(name, None)
            raise
    return sys.modules[name]


class Budget:
    def __init__(self, seconds):
        if not np.isfinite(seconds) or seconds <= 0:
            raise ValueError("A positive finite wall-time limit is required.")
        self.started = time.monotonic()
        self.seconds = float(seconds)

    def remaining(self):
        remaining = self.seconds - (time.monotonic() - self.started)
        if remaining <= 0:
            raise ResourceGate("wall_time_limit")
        return remaining

    def check(self):
        self.remaining()


class DAG:
    """Immutable polynomial nodes; all scalar coefficients are held fixed by AD."""

    def __init__(self, budget, max_nodes=300_000):
        self.budget = budget
        self.max_nodes = int(max_nodes)
        self.nodes = []
        self.intern = {}
        self.derivatives = {}
        self.zero = self.constant(0)
        self.one = self.constant(1)

    def _node(self, operation, arguments=(), value=None):
        key = (operation, tuple(arguments), value)
        existing = self.intern.get(key)
        if existing is not None:
            return existing
        self.budget.check()
        if len(self.nodes) >= self.max_nodes:
            raise ResourceGate(f"dag_node_limit:{self.max_nodes}")
        index = len(self.nodes)
        self.nodes.append(key)
        self.intern[key] = index
        return index

    def constant(self, value):
        value = float(value)
        if not np.isfinite(value):
            raise FloatingPointError("nonfinite_DAG_coefficient")
        return self._node("constant", value=value)

    def variable(self, name):
        return self._node("variable", value=tuple(name))

    def add(self, *nodes):
        active = tuple(node for node in nodes if node != self.zero)
        if not active:
            return self.zero
        if len(active) == 1:
            return active[0]
        return self._node("add", tuple(sorted(active)))

    def scale(self, node, coefficient):
        coefficient = float(coefficient)
        if coefficient == 0 or node == self.zero:
            return self.zero
        if coefficient == 1:
            return node
        operation, arguments, value = self.nodes[node]
        if operation == "constant":
            return self.constant(value * coefficient)
        if operation == "scale":
            return self.scale(arguments[0], coefficient * value)
        return self._node("scale", (node,), coefficient)

    def mul(self, left, right):
        if left == self.zero or right == self.zero:
            return self.zero
        if left == self.one:
            return right
        if right == self.one:
            return left
        if self.nodes[left][0] == "constant":
            return self.scale(right, self.nodes[left][2])
        if self.nodes[right][0] == "constant":
            return self.scale(left, self.nodes[right][2])
        return self._node("mul", tuple(sorted((left, right))))

    def derivative(self, node, source):
        """Partial in a named source, before any source covariance substitution."""
        source = tuple(source)
        key = (node, source)
        if key in self.derivatives:
            return self.derivatives[key]
        self.budget.check()
        operation, arguments, value = self.nodes[node]
        if operation == "constant":
            result = self.zero
        elif operation == "variable":
            result = self.one if value == source else self.zero
        elif operation == "scale":
            result = self.scale(self.derivative(arguments[0], source), value)
        elif operation == "add":
            result = self.add(*(self.derivative(child, source) for child in arguments))
        elif operation == "mul":
            left, right = arguments
            result = self.add(self.mul(self.derivative(left, source), right),
                              self.mul(left, self.derivative(right, source)))
        else:
            raise RuntimeError(operation)
        self.derivatives[key] = result
        return result

    def evaluate_point(self, node, sources, cache=None):
        """Scalar diagnostic evaluation; never used for population contractions."""
        cache = {} if cache is None else cache
        if node in cache:
            return cache[node]
        operation, arguments, value = self.nodes[node]
        if operation == "constant":
            result = value
        elif operation == "variable":
            result = sources[value]
        elif operation == "scale":
            result = value * self.evaluate_point(arguments[0], sources, cache)
        elif operation == "add":
            result = sum(self.evaluate_point(child, sources, cache) for child in arguments)
        elif operation == "mul":
            result = (self.evaluate_point(arguments[0], sources, cache)
                      * self.evaluate_point(arguments[1], sources, cache))
        else:
            raise RuntimeError(operation)
        cache[node] = result
        return result


def degree_schedule(max_steps):
    """Per-axis orders covering every retained field and its L2 norm.

    The supplied upper 2**K+1 bound only covers certain output integrands:
    at K=4 the upper feature has initial-source degree22, and at K=5 the
    upper backward field has degree43. Track exact algebraic degree bounds
    and increase those orders before any TT operation.
    """
    if max_steps < 1 or max_steps > 5:
        raise ValueError("This driver supports declared horizons one through five.")
    lower_orders = [2 * 3**(max_steps - 1) + 1] * 2
    for step in range(1, max_steps):
        lower_orders += [2 * 3**(max_steps - step - 1) + 1] * 3
    forward_times = [0] + list(range(2, max_steps + 1))
    dimension = len(forward_times)
    initial = np.zeros(dimension, dtype=int)
    initial[0] = 1
    z = initial.copy()
    feature = 2 * z
    readout = np.zeros(dimension, dtype=int)
    historical_delta = []
    maximum = feature.copy()
    for step in range(1, max_steps + 1):
        readout = np.maximum(readout, feature)
        if step > 1:
            z = np.max(np.array(historical_delta), axis=0)
            z[forward_times.index(step)] = max(z[forward_times.index(step)], 1)
        feature = 2 * z
        delta = readout + z
        maximum = np.maximum.reduce([maximum, z, feature, readout, delta])
        historical_delta.append(delta)
    proposed = [2**max_steps + 1]
    proposed += [2**(max_steps - step + 1) + 1 for step in forward_times[1:]]
    upper_block_orders = [max(int(degree) + 1, proposed[i]) for i, degree in enumerate(maximum)]
    upper_orders = [order for order in upper_block_orders for _ in range(3)]
    return dict(lower=lower_orders, upper=upper_orders, forward_times=forward_times,
                upper_field_degree_bounds=maximum.tolist(),
                upper_proposed_block_orders=proposed,
                upper_corrected_block_orders=upper_block_orders)


class SourceBank:
    """Append-only Gaussian source map into fixed independent coordinates."""

    def __init__(self, dimension, budget, root_offset=0, rank_cutoff=1e-12):
        self.dimension = dimension
        self.budget = budget
        self.root_offset = root_offset
        self.rank_cutoff = float(rank_cutoff)
        if not np.isfinite(self.rank_cutoff) or not 0 < self.rank_cutoff < 1:
            raise ValueError("rank_cutoff must be finite and strictly between zero and one.")
        self.names = []
        self.factor = np.zeros((0, 0))
        self.covariance = np.zeros((0, 0))
        self.forms = {}
        self.diagnostics = []
        self.function_basis = []

    def independent(self, name, axis):
        coefficients = np.zeros(self.dimension)
        coefficients[axis] = 1
        self.forms[tuple(name)] = coefficients

    def append(self, names, cross, new, label):
        self.budget.check()
        old = len(self.names)
        names = [tuple(name) for name in names]
        count = len(names)
        if self.root_offset + old + count > self.dimension:
            raise ResourceGate("fixed_source_dimension_exceeded")
        cross = np.asarray(cross, dtype=float).reshape(old, count)
        new = np.asarray(new, dtype=float).reshape(count, count)
        if not np.isfinite(cross).all() or not np.isfinite(new).all():
            raise FloatingPointError("nonfinite_source_covariance")
        asymmetry = float(np.max(abs(new - new.T)))
        scale = max(float(np.max(abs(new))), np.finfo(float).tiny)
        if asymmetry > 1e-10 * scale:
            raise SourceRankGate(f"{label}:asymmetric_Gram:{asymmetry / scale}")
        new = (new + new.T) / 2
        coefficient = np.linalg.solve(self.factor, cross) if old else np.zeros((0, count))
        innovation = new - coefficient.T @ coefficient
        innovation = (innovation + innovation.T) / 2
        eigenvalues = np.linalg.eigvalsh(innovation)
        innovation_scale = max(float(np.max(abs(eigenvalues))), np.finfo(float).tiny)
        relative_minimum = float(eigenvalues[0] / innovation_scale)
        diagnostic = dict(label=label, eigenvalues=eigenvalues.tolist(),
                          relative_minimum=relative_minimum,
                          innovation_to_parent_scale=innovation_scale/scale,
                          relative_input_asymmetry=asymmetry/scale)
        self.diagnostics.append(diagnostic)
        if eigenvalues[0] <= self.rank_cutoff * innovation_scale:
            raise SourceRankGate(f"{label}:unresolved_rank_or_conditioning:{relative_minimum}")
        root = np.linalg.cholesky(innovation)
        extended = np.zeros((old + count, old + count))
        extended[:old, :old] = self.factor
        extended[old:, :old] = coefficient.T
        extended[old:, old:] = root
        covariance = np.block([[self.covariance, cross], [cross.T, new]])
        reconstruction = float(np.max(abs(extended @ extended.T - covariance)))
        diagnostic["factor_absolute_error"] = reconstruction
        if reconstruction > 1e-10 * max(float(np.max(abs(covariance))), np.finfo(float).tiny):
            raise SourceRankGate(f"{label}:factor_reconstruction")
        for row, name in enumerate(names, old):
            if name in self.forms:
                raise ValueError(f"Source already defined: {name}")
            coefficients = np.zeros(self.dimension)
            coefficients[self.root_offset:self.root_offset+old+count] = extended[row]
            self.forms[name] = coefficients
        self.factor, self.covariance = extended, covariance
        self.names.extend(names)
        self.budget.check()

    def append_functions(self, names, functions, evaluator, label):
        """Factor response functions directly by two-pass L2 Gram--Schmidt.

        Every source is retained. A zero/nonfinite residual or a materially
        nonorthogonal basis stops the run; no Schur complement is formed.
        Existing basis functions and source coefficient rows are immutable.
        """
        self.budget.check()
        names = [tuple(name) for name in names]
        old, count = len(self.names), len(names)
        if len(functions) != count or len(self.function_basis) != old:
            raise ValueError("Source functions/basis do not match named-source history.")
        if self.root_offset + old + count > self.dimension:
            raise ResourceGate("fixed_source_dimension_exceeded")
        if len(set(names)) != count or any(name in self.forms for name in names):
            raise ValueError("Named source already exists or is repeated.")
        orthogonality_tolerance = max(1e-10, 100*evaluator.rtol)
        basis = list(self.function_basis)
        extended = np.zeros((old+count, old+count))
        extended[:old,:old] = self.factor
        diagnostic = dict(label=label, method="two_pass_L2_modified_Gram_Schmidt",
            covariance_subtraction=False, source_directions_omitted=0,
            orthogonality_tolerance=orthogonality_tolerance,
            residual_rank_certified=False,
            residual_resolution_scope="Machine-resolution guard only; accumulated compression and floating feedback errors are not certified.",
            rows=[])
        self.diagnostics.append(diagnostic)
        for row, node in enumerate(functions, old):
            original = evaluator.evaluate(node)
            original_norm = evaluator.tensor_norm(original)
            if original_norm <= 0:
                raise SourceRankGate(f"{label}:zero_source_function:{row}")
            residual = original
            local_error_start = evaluator.statistics["local_rounding_bound_sum"]
            pass_coefficients = []
            for _ in range(2):
                coefficients = []
                for column, orthonormal in enumerate(basis):
                    coefficient = evaluator.tensor_inner(orthonormal,residual)
                    extended[row,column] += coefficient
                    coefficients.append(coefficient)
                    if coefficient:
                        evaluator.grid.time_limit = self.budget.remaining()
                        residual = evaluator._round(residual.add(orthonormal.scale(-coefficient)))
                pass_coefficients.append(coefficients)
            residual_norm = evaluator.tensor_norm(residual)
            if residual_norm <= 0 or not np.isfinite(1/residual_norm):
                raise SourceRankGate(f"{label}:unresolved_positive_residual_norm:{row}:{residual_norm}")
            resolution_floor = 64*np.finfo(float).eps*max(
                original_norm, sum(abs(c) for values in pass_coefficients for c in values))
            extended[row,row] = residual_norm
            orthonormal = evaluator._project(residual.scale(1/residual_norm))
            norm_defect = abs(evaluator.tensor_inner(orthonormal,orthonormal)-1)
            overlaps = [abs(evaluator.tensor_inner(previous,orthonormal)) for previous in basis]
            defect = max([norm_defect,*overlaps])
            row_info = dict(row=row, original_norm=original_norm, residual_norm=residual_norm,
                residual_to_original_norm=residual_norm/original_norm,
                residual_machine_resolution_floor=resolution_floor,
                reorthogonalization_coefficients=pass_coefficients,
                max_orthogonality_defect=defect,
                direct_norm_vs_factor_error=abs(float(extended[row]@extended[row])-original_norm**2),
                residual_reported_compression_bound=float(residual.error_bound),
                local_rounding_bound_added=evaluator.statistics["local_rounding_bound_sum"]-local_error_start)
            diagnostic["rows"].append(row_info)
            if residual_norm <= resolution_floor:
                raise SourceRankGate(f"{label}:unresolved_residual_at_machine_scale:{row}:{residual_norm}")
            if not np.isfinite(defect) or defect > orthogonality_tolerance:
                raise SourceRankGate(f"{label}:reorthogonality_defect:{row}:{defect}")
            basis.append(orthonormal)
        new_basis = basis[old:]
        evaluator.reserve_source_basis(new_basis)
        for row, name in enumerate(names,old):
            coefficients = np.zeros(self.dimension)
            coefficients[self.root_offset:self.root_offset+old+count] = extended[row]
            self.forms[name] = coefficients
        self.factor = extended
        self.covariance = extended@extended.T
        self.function_basis = basis
        self.names.extend(names)
        self.budget.check()


class Evaluator:
    """Memoized DAG-to-TT evaluation with bounded LRU storage."""

    def __init__(self, dag, bank, grid, tensor_class, budget, *, atol, rtol,
                 max_rank, max_cache_bytes, max_evaluations, projector=None,
                 zip_multiplier=None, hermite_zip_multiplier=None,
                 hermite_resource_gate=None):
        self.dag, self.bank, self.grid = dag, bank, grid
        self.tensor_class, self.budget = tensor_class, budget
        self.atol, self.rtol, self.max_rank = atol, rtol, max_rank
        self.max_cache_bytes = int(max_cache_bytes)
        self.max_evaluations = int(max_evaluations)
        self.projector = projector
        self.zip_multiplier = zip_multiplier
        self.hermite_zip_multiplier = hermite_zip_multiplier
        self.hermite_resource_gate = hermite_resource_gate
        if hermite_zip_multiplier is not None and self.hermite_resource_gate is None:
            self.hermite_resource_gate = _engine().ResourceGate
        if hermite_zip_multiplier is not None and (
                projector is not None or zip_multiplier is not None
                or getattr(grid, "representation", None) != "scaled_Hermite_coefficients"):
            raise ValueError("Hermite ZIP requires coefficient tensors without nodal helpers.")
        self.cache = OrderedDict()
        self.cache_bytes = 0
        self.source_basis_bytes = 0
        self.statistics = dict(evaluated_nodes=0, cache_hits=0, evictions=0,
                               round_calls=0, local_rounding_bound_sum=0.,
                               largest_local_rounding_bound=0., largest_rank=1,
                               largest_tt_entries=0, peak_cache_bytes=0,
                               largest_reported_tt_error_bound=0.,
                               contractions=0, largest_scalar_compression_bound=0.,
                               polynomial_projection_calls=0,
                               projection_removed_core_norm_sum=0.,
                               projection_largest_removed_core_norm=0.,
                               projection_max_orthogonality_defect=0.,
                               projection_elapsed_seconds=0.,
                               source_basis_bytes=0, source_factor_inner_products=0,
                               source_factor_norms=0,
                               zip_product_calls=0, zip_local_rounding_bound_sum=0.,
                               zip_largest_local_rounding_bound=0.,
                               zip_max_matrix_entries=0, zip_elapsed_seconds=0.,
                               hermite_zip_product_calls=0,
                               hermite_zip_local_rounding_bound_sum=0.,
                               hermite_zip_largest_local_rounding_bound=0.,
                               hermite_zip_max_matrix_entries=0,
                               hermite_zip_elapsed_seconds=0.,
                               hermite_zip_last_product_info={},
                               hermite_raw_product_successes=0,
                               hermite_raw_product_resource_fallbacks=0,
                               hermite_raw_product_last_resource_gate=None)

    def tensor_inner(self, left, right):
        self.grid.time_limit = self.budget.remaining()
        value = float(left.inner(right))
        if not np.isfinite(value):
            raise FloatingPointError("nonfinite_source_function_inner_product")
        self.statistics["source_factor_inner_products"] += 1
        self.budget.check()
        return value

    def tensor_norm(self, tensor):
        self.grid.time_limit = self.budget.remaining()
        value = float(tensor.norm())
        if not np.isfinite(value):
            raise FloatingPointError("nonfinite_source_function_norm")
        self.statistics["source_factor_norms"] += 1
        self.budget.check()
        return value

    def reserve_source_basis(self, tensors):
        size = sum(core.nbytes for tensor in tensors for core in tensor.cores)
        if self.source_basis_bytes+size > self.max_cache_bytes:
            raise ResourceGate("source_function_basis_memory_limit")
        while self.cache and self.cache_bytes+self.source_basis_bytes+size > self.max_cache_bytes:
            _, old = self.cache.popitem(last=False)
            self.cache_bytes -= sum(core.nbytes for core in old.cores)
            self.statistics["evictions"] += 1
        self.source_basis_bytes += size
        self.statistics["source_basis_bytes"] = self.source_basis_bytes

    def _project(self, tensor):
        if self.projector is None:
            return tensor
        self.budget.check()
        projected = self.projector(tensor, time_limit=self.budget.remaining())
        info = projected.projection_info
        removed = info["removed_core_frobenius_norms"]
        if any(np.isnan(value) or value < 0 for value in removed):
            raise FloatingPointError("invalid_polynomial_projection_diagnostic")
        self.statistics["polynomial_projection_calls"] += 1
        self.statistics["projection_removed_core_norm_sum"] += sum(removed)
        self.statistics["projection_largest_removed_core_norm"] = max(
            self.statistics["projection_largest_removed_core_norm"], max(removed, default=0.))
        self.statistics["projection_max_orthogonality_defect"] = max(
            self.statistics["projection_max_orthogonality_defect"], info["max_orthogonality_defect"])
        self.statistics["projection_elapsed_seconds"] += info["elapsed_seconds"]
        self.budget.check()
        return projected

    def _round(self, tensor):
        self.budget.check()
        rounded = tensor.round(atol=self.atol, rtol=self.rtol, max_rank=self.max_rank,
                               time_limit=self.budget.remaining())
        rounded = self._project(rounded)
        self.statistics["round_calls"] += 1
        error = float(rounded.last_rounding_error)
        if np.isnan(error) or error < 0:
            raise FloatingPointError("invalid_local_compression_bound")
        self.statistics["local_rounding_bound_sum"] += error
        self.statistics["largest_local_rounding_bound"] = max(
            self.statistics["largest_local_rounding_bound"], error)
        self.statistics["largest_reported_tt_error_bound"] = max(
            self.statistics["largest_reported_tt_error_bound"], float(rounded.error_bound))
        self.statistics["largest_rank"] = max(self.statistics["largest_rank"],
                                                max(rounded.ranks, default=1))
        self.statistics["largest_tt_entries"] = max(
            self.statistics["largest_tt_entries"], sum(core.size for core in rounded.cores))
        self.budget.check()
        return rounded

    def _store(self, node, tensor):
        size = sum(core.nbytes for core in tensor.cores)
        if size+self.source_basis_bytes > self.max_cache_bytes:
            raise ResourceGate(f"single_TT_exceeds_cache_budget:{size}")
        while self.cache and self.cache_bytes+self.source_basis_bytes+size > self.max_cache_bytes:
            _, old = self.cache.popitem(last=False)
            self.cache_bytes -= sum(core.nbytes for core in old.cores)
            self.statistics["evictions"] += 1
        self.cache[node] = tensor
        self.cache_bytes += size
        self.statistics["peak_cache_bytes"] = max(self.statistics["peak_cache_bytes"], self.cache_bytes)

    def evaluate(self, node):
        self.budget.check()
        if node in self.cache:
            self.statistics["cache_hits"] += 1
            self.cache.move_to_end(node)
            return self.cache[node]
        if self.statistics["evaluated_nodes"] >= self.max_evaluations:
            raise ResourceGate("DAG_evaluation_count_limit")
        self.statistics["evaluated_nodes"] += 1
        operation, arguments, value = self.dag.nodes[node]
        if operation == "constant":
            tensor = self.tensor_class.constant(self.grid, value)
        elif operation == "variable":
            if value not in self.bank.forms:
                raise RuntimeError(f"Unbound named Gaussian source: {value}")
            tensor = self.tensor_class.linear_form(self.grid, self.bank.forms[value], offset=0.)
        elif operation == "scale":
            tensor = self.evaluate(arguments[0]).scale(value)
        elif operation == "mul":
            left, right = self.evaluate(arguments[0]), self.evaluate(arguments[1])
            left, right = self._project(left), self._project(right)
            self.grid.time_limit = self.budget.remaining()
            if self.hermite_zip_multiplier is not None:
                fallback_reason = None
                try:
                    tensor = left.mul(right)
                except self.hermite_resource_gate as error:
                    fallback_reason = str(error)
                # Outside the exception handler: the failed raw product's
                # traceback/temporary cores have been released before ZIP.
                if fallback_reason is None:
                    self.statistics["hermite_raw_product_successes"] += 1
                else:
                    self.statistics["hermite_raw_product_resource_fallbacks"] += 1
                    self.statistics["hermite_raw_product_last_resource_gate"] = fallback_reason
                    started = time.monotonic()
                    self.grid.time_limit = self.budget.remaining()
                    tensor = self.hermite_zip_multiplier(left, right, atol=self.atol, rtol=self.rtol,
                        max_rank=self.max_rank, time_limit=self.budget.remaining())
                    info = tensor.round_info
                    error = float(tensor.last_rounding_error)
                    if np.isnan(error) or error < 0:
                        raise FloatingPointError("invalid_Hermite_zip_product_compression_bound")
                    self.statistics["hermite_zip_product_calls"] += 1
                    self.statistics["hermite_zip_local_rounding_bound_sum"] += error
                    self.statistics["hermite_zip_largest_local_rounding_bound"] = max(
                        self.statistics["hermite_zip_largest_local_rounding_bound"], error)
                    self.statistics["hermite_zip_max_matrix_entries"] = max(
                        self.statistics["hermite_zip_max_matrix_entries"], info.get("max_matrix_entries", 0))
                    self.statistics["hermite_zip_elapsed_seconds"] += time.monotonic()-started
                    # Preserve operator/tail metadata before the normal output
                    # strong-norm round replaces the tensor's latest round_info.
                    self.statistics["hermite_zip_last_product_info"] = dict(info)
                    self.budget.check()
            elif self.zip_multiplier is None:
                tensor = left.mul(right)
            else:
                started = time.monotonic()
                tensor = self.zip_multiplier(left, right, atol=self.atol, rtol=self.rtol,
                    max_rank=self.max_rank, time_limit=self.budget.remaining())
                info = tensor.round_info
                error = float(tensor.last_rounding_error)
                if np.isnan(error) or error < 0:
                    raise FloatingPointError("invalid_zip_product_compression_bound")
                self.statistics["zip_product_calls"] += 1
                self.statistics["zip_local_rounding_bound_sum"] += error
                self.statistics["zip_largest_local_rounding_bound"] = max(
                    self.statistics["zip_largest_local_rounding_bound"], error)
                self.statistics["zip_max_matrix_entries"] = max(
                    self.statistics["zip_max_matrix_entries"], info.get("max_matrix_entries", 0))
                self.statistics["zip_elapsed_seconds"] += time.monotonic()-started
                self.budget.check()
        elif operation == "add":
            tensor = self.evaluate(arguments[0])
            for child in arguments[1:]:
                right = self.evaluate(child)
                self.grid.time_limit = self.budget.remaining()
                tensor = self._round(tensor.add(right))
        else:
            raise RuntimeError(operation)
        tensor = self._round(tensor)
        self._store(node, tensor)
        return tensor

    def expectation(self, node):
        tensor = self.evaluate(node)
        self.grid.time_limit = self.budget.remaining()
        value, error = tensor.expect(return_error=True)
        return self._contraction(value, error)

    def pairing(self, left, right):
        left_tensor, right_tensor = self.evaluate(left), self.evaluate(right)
        self.grid.time_limit = self.budget.remaining()
        value, error = left_tensor.inner(right_tensor, return_error=True)
        return self._contraction(value, error)

    def _contraction(self, value, error):
        self.budget.check()
        value, error = float(value), float(error)
        if not np.isfinite(value):
            raise FloatingPointError("nonfinite_TT_contraction")
        if np.isnan(error) or error < 0:
            raise FloatingPointError("invalid_scalar_compression_bound")
        self.statistics["contractions"] += 1
        self.statistics["largest_scalar_compression_bound"] = max(
            self.statistics["largest_scalar_compression_bound"], error)
        return value, error

    def moment(self, node):
        return self.expectation(node)[0]

    def inner(self, left, right):
        return self.pairing(left, right)[0]


def _gram(evaluator, left, right=None):
    """Use TT inner products, preserving the quadrature bound for each field."""
    right = left if right is None else right
    return np.array([[evaluator.inner(a, b) for b in right] for a in left], dtype=float).reshape(len(left), len(right))


def run(angles, labels, h=".1", max_steps=4, *, atol=0., rtol=1e-12,
        max_rank=96, max_raw_rank=2048, max_core_entries=8_000_000,
        max_total_entries=32_000_000, max_cache_bytes=512_000_000,
        max_dag_nodes=300_000, max_evaluations=1_000_000,
        rank_cutoff=1e-12, min_axis_weight=1e-300, time_limit=120.,
        polynomial_projection=False, stable_source_factor=False, zip_product=False,
        hermite_scale2=False, hermite_zip_product=False, return_state=False, progress=True):
    """Execute within guards; partial results never claim completed feedback."""
    budget = Budget(time_limit)
    process_start = resource.getrusage(resource.RUSAGE_SELF)
    schedule = degree_schedule(max_steps)
    theta = np.asarray([0., *angles], dtype=float)
    y = np.asarray(labels, dtype=float)
    tau = 2 * float(h) / 3
    if theta.shape != (3,) or y.shape != (3,) or not np.isfinite(theta).all() or not np.isfinite(y).all():
        raise ValueError("Two finite angles and three finite labels are required.")
    if (not np.isfinite(tau) or tau <= 0 or not np.isfinite(atol) or not np.isfinite(rtol)
            or atol < 0 or rtol < 0 or not np.isfinite(max_rank) or max_rank < 1):
        raise ValueError("Positive h/rank and nonnegative compression tolerances required.")
    if not np.isfinite(rank_cutoff) or not 0 < rank_cutoff < 1:
        raise ValueError("rank_cutoff must be finite and strictly between zero and one.")
    if not np.isfinite(min_axis_weight) or not 0 < min_axis_weight < 1:
        raise ValueError("min_axis_weight must be finite and strictly between zero and one.")
    if hermite_scale2 and (polynomial_projection or zip_product):
        raise ValueError("Scaled-Hermite coefficients cannot use nodal projection or nodal ZIP multiplication.")
    if hermite_zip_product and not hermite_scale2:
        raise ValueError("Hermite ZIP multiplication requires the scaled-Hermite coefficient backend.")
    integer_guards = dict(max_rank=max_rank,max_raw_rank=max_raw_rank,
        max_core_entries=max_core_entries,max_total_entries=max_total_entries,
        max_cache_bytes=max_cache_bytes,max_dag_nodes=max_dag_nodes,max_evaluations=max_evaluations)
    if any(not np.isfinite(value) or value < 1 or int(value) != value for value in integer_guards.values()):
        raise ValueError("All rank, memory, DAG and operation guards must be positive finite integers.")
    if any(abs(np.sin(theta[a]-theta[b])) < 1e-12 for a in range(3) for b in range(a)):
        raise ValueError("Coincident/antipodal inputs are outside this factorization domain.")
    roots = np.column_stack((np.cos(theta), np.sin(theta)))
    C = roots @ roots.T
    sq3 = np.sqrt(3.)
    lower_dag = upper_dag = lower_bank = upper_bank = lower = upper = None
    h1_history, delta2_history, forward_times, residual_history = [], [None], [0], [-y]
    phase, step = "initialization", 0
    guards = dict(atol=atol, rtol=rtol, max_rank=max_rank, max_raw_rank=max_raw_rank,
                  max_core_entries=max_core_entries, max_total_entries=max_total_entries,
                  max_cache_bytes=max_cache_bytes, max_dag_nodes=max_dag_nodes,
                  max_evaluations=max_evaluations, rank_cutoff=rank_cutoff,
                  min_axis_weight=min_axis_weight, time_limit=time_limit,
                  polynomial_projection=bool(polynomial_projection),
                  stable_source_factor=bool(stable_source_factor),
                  zip_product=bool(zip_product),
                  hermite_scale2=bool(hermite_scale2),
                  hermite_zip_product=bool(hermite_zip_product),
                  min_axis_weight_used=not bool(hermite_scale2),
                  max_gaunt_entries=4_000_000 if hermite_scale2 else None,
                  max_gaunt_cache_entries=8_000_000 if hermite_scale2 else None,
                  rank_cutoff_used=not bool(stable_source_factor),
                  stable_residual_machine_resolution_multiplier=64 if stable_source_factor else None)
    result = dict(kind="full_history_population_Euler_DAG_TT", complete=False,
        no_gaussian_sampling=True, no_history_truncation=True, no_covariance_ridge=True,
        formal_source_partials_before_substitution=True,
        polynomial_DAG_untruncated=True, tensor_train_compression_is_approximation=True,
        polynomial_projection=bool(polynomial_projection),
        zip_product=bool(zip_product),
        hermite_scale2=bool(hermite_scale2),
        hermite_zip_product=bool(hermite_zip_product),
        hermite_zip_selection="ordinary_product_first_then_only_on_ResourceGate" if hermite_zip_product else "disabled",
        tensor_representation="scaled_Hermite_coefficients" if hermite_scale2 else "sqrt_weighted_Gaussian_nodes",
        axis_order_interpretation="retained_Hermite_mode_counts" if hermite_scale2 else "Gauss_Hermite_node_counts",
        rounding_norm="rho2_weighted_Hermite_coefficient_L2" if hermite_scale2 else "natural_Gaussian_grid_L2",
        rounding_relative_reference_norm="natural_Gaussian_L2",
        fixed_Hermite_scale_uniform_product_stability_claim=False,
        zip_product_tolerance_scope="Extra product compression uses atol + rtol times the product of operand L2 norms, not the L2 norm of the product. Its local bounds are reported separately; normal output rounding still follows.",
        hermite_zip_product_tolerance_scope="Extra strong-norm product compression uses atol + rtol times the product of natural Gaussian operand L2 norms, not the norm of the product. Its strong local bounds are reported separately; normal strong output rounding still follows. Floating and feedback errors are not certified.",
        source_factor_method="two_pass_L2_modified_Gram_Schmidt" if stable_source_factor else "block_Cholesky_Schur",
        projection_diagnostic_scope="Projection is the identity on the declared polynomial space in exact arithmetic. Removed weighted per-core Frobenius norms are gauge-dependent diagnostics, not a global floating or feedback error bound.",
        error_scope=("local strong Hermite-coefficient compression bounds (also bound natural L2); floating factorization and global feedback error are not certified"
                     if hermite_scale2 else "local weighted-grid compression bounds; floating factorization and global feedback error are not certified"),
        angles=theta.tolist(), labels=y.tolist(), h=float(h), tau=tau, max_steps=max_steps,
        orders=schedule, guards=guards, scalar_precision="float64",
        records=[dict(step=0, prediction=[0.,0.,0.], loss=float(np.mean(y*y)), backward_complete=True)],
        stop_reason="not_started")
    try:
        engine = _engine()
        grid_class, tensor_class = engine.Grid, engine.TensorTrain
        if hermite_scale2:
            grid_class, tensor_class = _hermite_helper().make_classes(engine, scale=2.)
        projector = _projection_helper().project if polynomial_projection else None
        zip_multiplier = _zip_helper().multiply_round if zip_product else None
        hermite_zip_multiplier = _hermite_zip_helper().multiply_round if hermite_zip_product else None
        grid_arguments = dict(max_core_entries=max_core_entries, max_total_entries=max_total_entries,
                              max_raw_rank=max_raw_rank, time_limit=budget.remaining())
        lower_grid = grid_class(schedule["lower"], **grid_arguments)
        upper_grid = grid_class(schedule["upper"], **grid_arguments)
        result["grid_diagnostics"] = {}
        for label, grid in (("lower",lower_grid),("upper",upper_grid)):
            if hermite_scale2:
                result["grid_diagnostics"][label] = dict(representation=grid.representation,
                    no_nodal_grid=True, hermite_scale=grid.hermite_scale,
                    retained_modes_per_axis=list(grid.orders),
                    max_retained_degree_per_axis=[order-1 for order in grid.orders],
                    max_gaunt_entries=grid.max_gaunt_entries,
                    max_gaunt_cache_entries=grid.max_gaunt_cache_entries)
                continue
            minima = [float(weights.min()) for weights in grid.weights]
            if min(minima) < min_axis_weight:
                raise ResourceGate(f"{label}:quadrature_axis_weight_floor")
            result["grid_diagnostics"][label] = dict(min_axis_weights=minima,
                log_min_joint_weight=float(sum(np.log(value) for value in minima)),
                weight_sum_max_error=max(abs(float(weights.sum())-1) for weights in grid.weights))
        lower_dag, upper_dag = DAG(budget, max_dag_nodes), DAG(budget, max_dag_nodes)
        lower_bank = SourceBank(len(schedule["lower"]), budget, root_offset=2, rank_cutoff=rank_cutoff)
        upper_bank = SourceBank(len(schedule["upper"]), budget, rank_cutoff=rank_cutoff)
        for axis in range(2):
            lower_bank.independent(("root", axis), axis)
        arguments = dict(atol=atol, rtol=rtol, max_rank=max_rank,
                         max_cache_bytes=max_cache_bytes, max_evaluations=max_evaluations,
                         projector=projector, zip_multiplier=zip_multiplier,
                         hermite_zip_multiplier=hermite_zip_multiplier,
                         hermite_resource_gate=engine.ResourceGate)
        lower = Evaluator(lower_dag, lower_bank, lower_grid, tensor_class, budget, **arguments)
        upper = Evaluator(upper_dag, upper_bank, upper_grid, tensor_class, budget, **arguments)
        z1 = [lower_dag.add(*(lower_dag.scale(lower_dag.variable(("root", i)), roots[a, i])
                              for i in range(2))) for a in range(3)]
        H1 = [lower_dag.scale(lower_dag.mul(z, z), 1/sq3) for z in z1]
        if stable_source_factor:
            upper_bank.append_functions([("G",0,a) for a in range(3)],H1,lower,"G_initial")
        else:
            S = _gram(lower, H1)
            upper_bank.append([("G", 0, a) for a in range(3)], np.zeros((0,3)), S, "G_initial")
        z2 = [upper_dag.variable(("G", 0, a)) for a in range(3)]
        H2 = [upper_dag.scale(upper_dag.mul(z, z), 1/sq3) for z in z2]
        w = upper_dag.zero
        delta1 = [lower_dag.zero] * 3
        h1_history = [H1]
        all_fields_lower = [("Z1_0", z1), ("H1_0", H1)]
        all_fields_upper = [("Z2_0", z2), ("H2_0", H2), ("w_0", [w])]
        for step in range(1, max_steps + 1):
            budget.check()
            phase = "stored_field_update"
            residual = residual_history[-1]
            wnew = upper_dag.add(w, *(upper_dag.scale(H2[b], -tau*residual[b]) for b in range(3)))
            z1new = [lower_dag.add(z1[a], *(lower_dag.scale(delta1[b], -tau*C[a,b]*residual[b])
                                           for b in range(3))) for a in range(3)]
            H1new = [lower_dag.scale(lower_dag.mul(z, z), 1/sq3) for z in z1new]
            h1_history.append(H1new)
            if step == 1:
                z2new = z2
            else:
                phase = "forward_source_Gram"
                if stable_source_factor:
                    upper_bank.append_functions([("G",step,a) for a in range(3)],H1new,lower,f"G_{step}")
                else:
                    previous = [field for old in forward_times for field in h1_history[old]]
                    cross, new = _gram(lower, previous, H1new), _gram(lower, H1new)
                    upper_bank.append([("G", step, a) for a in range(3)], cross, new, f"G_{step}")
                forward_times.append(step)
                phase = "forward_source_responses"
                z2new = []
                for a in range(3):
                    terms = [upper_dag.variable(("G", step, a))]
                    for old in range(1, step):
                        for b in range(3):
                            partial = lower_dag.derivative(H1new[a], ("T", old, b))
                            coefficient = lower.moment(partial)
                            coefficient -= tau*residual_history[old][b]*lower.inner(h1_history[old][b], H1new[a])
                            terms.append(upper_dag.scale(delta2_history[old][b], coefficient))
                    z2new.append(upper_dag.add(*terms))
            H2new = [upper_dag.scale(upper_dag.mul(z,z), 1/sq3) for z in z2new]
            delta2 = [upper_dag.scale(upper_dag.mul(wnew,z), 2/sq3) for z in z2new]
            phase = "prediction"
            prediction_pairs = [upper.pairing(wnew, field) for field in H2new]
            prediction = np.array([pair[0] for pair in prediction_pairs])
            errors = [pair[1] for pair in prediction_pairs]
            loss = float(np.mean((prediction-y)**2))
            if not np.isfinite(loss):
                raise FloatingPointError("nonfinite_loss")
            residual_history.append(prediction-y)
            delta2_history.append(delta2)
            record = dict(step=step, prediction=prediction.tolist(), loss=loss,
                          local_prediction_compression_bounds=errors,
                          backward_complete=False,
                          elapsed_seconds=time.monotonic()-budget.started)
            result["records"].append(record)
            if progress:
                print(json.dumps(diagnostic_json(dict(progress=record)), allow_nan=False), flush=True)
            all_fields_lower.extend([(f"Z1_{step}",z1new),(f"H1_{step}",H1new)])
            all_fields_upper.extend([(f"Z2_{step}",z2new),(f"H2_{step}",H2new),
                                     (f"w_{step}",[wnew]),(f"Delta2_{step}",delta2)])
            if step == max_steps:
                result.update(complete=True, stop_reason="declared_horizon_completed")
                break
            phase = "reverse_source_Gram"
            if stable_source_factor:
                lower_bank.append_functions([("T",step,a) for a in range(3)],delta2,upper,f"T_{step}")
            else:
                previous = [field for old in range(1,step) for field in delta2_history[old]]
                cross, new = _gram(upper, previous, delta2), _gram(upper, delta2)
                lower_bank.append([("T",step,a) for a in range(3)], cross, new, f"T_{step}")
            phase = "reverse_source_responses"
            B = []
            for a in range(3):
                terms = [lower_dag.variable(("T",step,a))]
                for old in forward_times:
                    for b in range(3):
                        partial = upper_dag.derivative(delta2[a], ("G",old,b))
                        coefficient = upper.moment(partial)
                        terms.append(lower_dag.scale(h1_history[old][b], coefficient))
                for old in range(1,step):
                    for b in range(3):
                        coefficient = -tau*residual_history[old][b]*upper.inner(delta2_history[old][b],delta2[a])
                        terms.append(lower_dag.scale(h1_history[old][b], coefficient))
                B.append(lower_dag.add(*terms))
            delta1 = [lower_dag.scale(lower_dag.mul(z,b),2/sq3) for z,b in zip(z1new,B)]
            all_fields_lower.extend([(f"B_{step}",B),(f"Delta1_{step}",delta1)])
            record.update(backward_complete=True, backward_elapsed_seconds=time.monotonic()-budget.started)
            z1,z2,H2,w = z1new,z2new,H2new,wnew
    except Exception as error:
        # Unsupported algebra, numerical gates, resource stops and import/API
        # failures retain a structured partial record rather than a trajectory.
        result.update(complete=False, stop_reason="incomplete_"+type(error).__name__,
                      failure=dict(step=step, phase=phase, message=str(error)))
    process_end = resource.getrusage(resource.RUSAGE_SELF)
    result.update(elapsed_seconds=time.monotonic()-budget.started,
                  process_cpu_user_seconds=process_end.ru_utime-process_start.ru_utime,
                  process_cpu_system_seconds=process_end.ru_stime-process_start.ru_stime,
                  process_cpu_total_seconds=(process_end.ru_utime-process_start.ru_utime
                                             +process_end.ru_stime-process_start.ru_stime),
                  peak_rss_kib=process_end.ru_maxrss,
                  lower_statistics=lower.statistics if lower else {},
                  upper_statistics=upper.statistics if upper else {},
                  lower_dag_nodes=len(lower_dag.nodes) if lower_dag else 0,
                  upper_dag_nodes=len(upper_dag.nodes) if upper_dag else 0,
                  lower_source_diagnostics=lower_bank.diagnostics if lower_bank else [],
                  upper_source_diagnostics=upper_bank.diagnostics if upper_bank else [],
                  terminal_backward_complete=result["records"][-1]["backward_complete"],
                  geometry_scope="Canonical DAG history retained; source Grams contracted. Final-step lower backward pass is unnecessary for this horizon and is not completed.")
    result = diagnostic_json(result)
    if return_state:
        result["_state"] = dict(lower_dag=lower_dag, upper_dag=upper_dag,
            lower_bank=lower_bank, upper_bank=upper_bank, lower=lower, upper=upper,
            lower_fields=locals().get("all_fields_lower", []),
            upper_fields=locals().get("all_fields_upper", []),
            residual_history=residual_history, forward_times=forward_times,
            note="In-memory diagnostic state; no validated persistent restart interface.")
    return result


def static_algebra_checks():
    """Only small DAG and degree checks; no TT or population rollout."""
    dag = DAG(Budget(5), 1000)
    x, y = dag.variable(("x",)), dag.variable(("y",))
    inner = dag.add(dag.mul(x,y),dag.mul(x,x))
    polynomial = dag.mul(inner,inner)
    derivative = dag.derivative(polynomial,("y",))
    point = {("x",):.3,("y",):.6}
    error = abs(dag.evaluate_point(derivative,point)-.162)
    if error > 1e-14:
        raise AssertionError(error)
    if degree_schedule(4)["upper_corrected_block_orders"][0] != 23:
        raise AssertionError("Step-four initial upper degree bound.")
    if degree_schedule(5)["upper_corrected_block_orders"][0] != 44:
        raise AssertionError("Step-five initial upper degree bound.")
    # Gaussian bank orientation: prescribed covariance of two source blocks.
    bank = SourceBank(6,Budget(5))
    first = np.array([[1,.2,0],[.2,1,.1],[0,.1,1.]])
    cross = np.diag([.1,.2,.3])
    second = np.diag([1.2,1.3,1.4])
    bank.append([("G",0,a) for a in range(3)],np.zeros((0,3)),first,"artificial_initial")
    old = [bank.forms[("G",0,a)].copy() for a in range(3)]
    bank.append([("G",2,a) for a in range(3)],cross,second,"artificial_extension")
    factor = np.vstack([bank.forms[name] for name in bank.names])
    covariance = np.block([[first,cross],[cross.T,second]])
    factor_error = float(np.max(abs(factor@factor.T-covariance)))
    if factor_error > 1e-12 or any(not np.array_equal(old[a],bank.forms[("G",0,a)]) for a in range(3)):
        raise AssertionError("Append-only Gaussian source factorization.")
    return dict(formal_derivative_error=error, source_factor_error=factor_error,
                checked="small DAG/degree/source-factor identities; no trajectory")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--angles",nargs=2,type=float)
    parser.add_argument("--labels",nargs=3,type=float)
    parser.add_argument("--h",default=".1")
    parser.add_argument("--max-steps",type=int,default=4)
    parser.add_argument("--atol",type=float,default=0.)
    parser.add_argument("--rtol",type=float,default=1e-12)
    parser.add_argument("--max-rank",type=int,default=96)
    parser.add_argument("--max-raw-rank",type=int,default=2048)
    parser.add_argument("--max-core-entries",type=int,default=8_000_000)
    parser.add_argument("--max-total-entries",type=int,default=32_000_000)
    parser.add_argument("--max-cache-bytes",type=int,default=512_000_000)
    parser.add_argument("--max-dag-nodes",type=int,default=300_000)
    parser.add_argument("--max-evaluations",type=int,default=1_000_000)
    parser.add_argument("--rank-cutoff",type=float,default=1e-12)
    parser.add_argument("--min-axis-weight",type=float,default=1e-300)
    parser.add_argument("--polynomial-projection",action="store_true",
                        help="Restore tracked polynomial spaces before products and after rounds.")
    parser.add_argument("--stable-source-factor",action="store_true",
                        help="Factor response functions directly by two-pass L2 Gram--Schmidt.")
    parser.add_argument("--zip-product",action="store_true",
                        help="Bound product-core allocation with sequential SVD compression.")
    parser.add_argument("--hermite-scale2",action="store_true",
                        help="Use scaled Hermite coefficients and strong-norm rounding; incompatible with nodal projection/ZIP.")
    parser.add_argument("--hermite-zip-product",action="store_true",
                        help="Try streamed finite-Gaunt products only after a raw-product ResourceGate; requires --hermite-scale2.")
    parser.add_argument("--time-limit",type=float,default=120.)
    parser.add_argument("--output-dir",type=Path)
    parser.add_argument("--static-check",action="store_true")
    args = parser.parse_args()
    if args.static_check:
        print(json.dumps(static_algebra_checks()),flush=True)
        return
    if args.angles is None or args.labels is None or args.output_dir is None:
        parser.error("--angles, --labels and --output-dir are required for a run.")
    if args.hermite_scale2 and (args.polynomial_projection or args.zip_product):
        parser.error("--hermite-scale2 cannot be combined with --polynomial-projection or --zip-product.")
    if args.hermite_zip_product and not args.hermite_scale2:
        parser.error("--hermite-zip-product requires --hermite-scale2.")
    output = args.output_dir.resolve()
    namespace = STUDY.parents[1]/"data"/"generated"/STUDY.name
    if not output.is_relative_to(namespace.resolve()):
        parser.error("Output must be inside this study's data/generated namespace.")
    output.mkdir(parents=True,exist_ok=False)
    source_paths = [Path(__file__).resolve(),STUDY/"CIRCLE_WICK_TT.py",STUDY/"CIRCLE_WICK_SPARSE.py"]
    if args.polynomial_projection:
        source_paths.append(STUDY/"CIRCLE_WICK_TT_POLYNOMIAL.py")
    if args.zip_product:
        source_paths.append(STUDY/"CIRCLE_WICK_TT_ZIP.py")
    if args.hermite_scale2:
        source_paths.append(STUDY/"CIRCLE_WICK_TT_HERMITE.py")
    if args.hermite_zip_product:
        source_paths.append(STUDY/"CIRCLE_WICK_TT_HERMITE_ZIP.py")
    hashes = {}
    for path in source_paths:
        content = path.read_bytes()
        hashes[path.name] = hashlib.sha256(content).hexdigest()
        (output/path.name).write_bytes(content)
    kwargs = vars(args).copy()
    for key in ("output_dir","static_check"):
        kwargs.pop(key)
    result = run(**kwargs)
    result["provenance"] = dict(command=[sys.executable,*sys.argv],python=sys.version,
        numpy=np.__version__,platform=platform.platform(),source_sha256=hashes,
        source_snapshots=str(output),input_scope="selected full-history sparse recurrence and TT engine API")
    (output/"result.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps(result,allow_nan=False),flush=True)


if __name__ == "__main__":
    main()
