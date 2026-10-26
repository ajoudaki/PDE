"""Compile frozen Stein/learned contractions into physical-producer coefficients.

``compile_tape`` performs high-precision scalar triangular solves once.
``evaluate`` then uses historical H1/D2 functions directly: no pointwise QR
basis reconstruction, no new population coefficient, no formal-source AD,
and no finite network. Physical/source output follows CIRCLE_STEIN_REPLAY,
except that this interface deliberately does not return producer-basis values.

Real-arithmetic compilation is exact. Decimal precision comparisons and local
floating-point cancellation indicators are numerical checks, not certificates.
"""

from __future__ import annotations

import copy
from decimal import Decimal, localcontext
import json
import math
import time

import numpy as np

import CIRCLE_STEIN_CORE as core
import CIRCLE_STEIN_REPLAY as replay


FORMAT = "CIRCLE_STEIN_COMPILED_PHYSICAL_V1"
ZERO = Decimal(0)
ONE = Decimal(1)


def _decimal(value):
    return Decimal.from_float(float(value))


def _producer_system(tape, orientation):
    """Select actual pivot producers and their causal upper-triangular R."""
    rank = tape["steps"][-1][orientation + "_factor"].shape[0]
    R = np.zeros((rank, rank))
    pivots, maps, history = [], [], []
    for t, step in enumerate(tape["steps"]):
        factor = np.asarray(step[orientation + "_factor"])
        info = step[orientation + "_qr"]
        if "exact_time_alias" in info:
            alias = int(info["exact_time_alias"])
            if alias < 0 or alias >= len(maps):
                raise replay.ReplayFailure("invalid_compiler_time_alias", orientation=orientation, step=t)
            mapping = list(maps[alias])
        elif info.get("exact_zero"):
            mapping = [-1, -1, -1]
        else:
            if info.get("old_rank") != len(pivots) or len(info.get("columns", [])) != 3:
                raise replay.ReplayFailure("invalid_compiler_qr_record", orientation=orientation, step=t)
            mapping = []
            for a, column in enumerate(info["columns"]):
                if column.get("column") != a:
                    raise replay.ReplayFailure("invalid_compiler_column", orientation=orientation, step=t)
                if "exact_alias" in column:
                    alias = int(column["exact_alias"])
                    if alias < 0 or alias >= len(history):
                        raise replay.ReplayFailure("invalid_compiler_producer_alias", orientation=orientation, step=t)
                    pivot = history[alias]
                elif column.get("exact_zero"):
                    pivot = -1
                else:
                    pivot = len(pivots)
                    if pivot >= rank or factor.shape[0] <= pivot or factor[pivot, a] <= 0 or np.any(factor[pivot+1:, a] != 0):
                        raise replay.ReplayFailure("invalid_compiler_pivot", orientation=orientation, step=t, sample=a)
                    R[:factor.shape[0], pivot] = factor[:, a]
                    pivots.append((t, a))
                mapping.append(pivot)
            history.extend(mapping)
        # Every skipped producer must truly have its declared factor, too.
        for a, pivot in enumerate(mapping):
            expected = np.zeros(factor.shape[0]) if pivot < 0 else R[:factor.shape[0], pivot]
            if not np.array_equal(factor[:, a], expected):
                raise replay.ReplayFailure("inconsistent_compiler_alias_factor", orientation=orientation, step=t, sample=a)
        if len(pivots) != factor.shape[0]:
            raise replay.ReplayFailure("invalid_compiler_rank", orientation=orientation, step=t)
        maps.append(mapping)
    if len(pivots) != rank or np.any(np.tril(R, -1) != 0):
        raise replay.ReplayFailure("invalid_compiler_triangular_system", orientation=orientation)
    return {"R": R, "pivots": pivots, "maps": maps}


def _decimal_system(system):
    R = system["R"]
    return [[_decimal(R[i, j]) for j in range(i, len(R))] for i in range(len(R))]


def _coefficients(tape, orientation, system, decimal_R, digits, cpu_deadline):
    """Compute R^-1 J and merge exact frozen learned-memory terms."""
    answer = []
    with localcontext() as ctx:
        ctx.prec = digits
        tau = _decimal(tape["tau"])
        residuals = [[_decimal(v) for v in entry["residual"]] for entry in tape["steps"]]
        for t, entry in enumerate(tape["steps"]):
            if cpu_deadline is not None and time.process_time() > cpu_deadline:
                raise replay.ReplayFailure("compilation_cpu_limit", orientation=orientation, step=t)
            # H-producer coefficients enter B through reverse Stein/history;
            # D-producer coefficients enter Z2 through forward Stein/history.
            use = "reverse" if orientation == "forward" else "forward"
            J = np.asarray(entry["stein_" + use])
            rank = J.shape[0]
            V = [[ZERO, ZERO, ZERO] for _ in range(rank)]
            for i in range(rank-1, -1, -1):
                row = decimal_R[i]
                for a in range(3):
                    value = _decimal(J[i, a])
                    for j in range(i+1, rank):
                        value -= row[j-i] * V[j][a]
                    V[i][a] = value / row[0]
            learned = np.asarray(entry[use + "_history"])
            for s in range(1, t):
                for b, pivot in enumerate(system["maps"][s]):
                    if pivot >= 0:
                        if pivot >= rank:
                            raise replay.ReplayFailure("noncausal_compiled_memory", orientation=orientation, step=t)
                        scalar = tau * residuals[s][b]
                        for a in range(3):
                            V[pivot][a] -= scalar * _decimal(learned[3*(s-1)+b, a])
            answer.append(V)
    return answer


def compile_tape(tape, *, digits=60, verify_digits=90, output_dtype=np.longdouble,
                 precision_tolerance=1e-30, cpu_limit=None):
    """Compile producer contractions once using Decimal triangular solves.

    Float64 inputs are converted with Decimal.from_float, preserving their
    exact binary values. No population Stein identity is substituted for a
    recorded approximate coefficient. Independent Decimal precision settings
    are compared before conversion to output_dtype. Returned data are plain
    dict/list/array objects accepted by CIRCLE_STEIN_IO.
    """
    started = time.process_time()
    if tape.get("format") != replay.FORMAT:
        tape = replay.freeze(tape)
    if int(digits) != digits or digits < 25:
        raise ValueError("digits must be an integer at least 25.")
    if verify_digits is not None and (int(verify_digits) != verify_digits or verify_digits <= digits):
        raise ValueError("verify_digits must exceed digits, or be None.")
    dtype = np.dtype(output_dtype)
    if dtype.kind != "f" or dtype.itemsize < 8:
        raise ValueError("Compilation output requires float64 or wider.")
    if not math.isfinite(precision_tolerance) or precision_tolerance < 0:
        raise ValueError("precision_tolerance must be finite and nonnegative.")
    if cpu_limit is not None and (not math.isfinite(cpu_limit) or cpu_limit <= 0):
        raise ValueError("cpu_limit must be positive and finite.")
    deadline = None if cpu_limit is None else started + cpu_limit
    systems = {name: _producer_system(tape, name) for name in ("forward", "reverse")}
    coefficient_arrays, discrepancies = {}, {}
    for orientation, system in systems.items():
        decimal_R = _decimal_system(system)
        low = _coefficients(tape, orientation, system, decimal_R, int(digits), deadline)
        high = low if verify_digits is None else _coefficients(tape, orientation, system, decimal_R, int(verify_digits), deadline)
        discrepancy = ZERO
        arrays = []
        with localcontext() as ctx:
            ctx.prec = max(digits, verify_digits or digits)
            for left, right in zip(low, high):
                if verify_digits is not None:
                    for lrow, rrow in zip(left, right):
                        for lvalue, rvalue in zip(lrow, rrow):
                            discrepancy = max(discrepancy, abs(lvalue-rvalue)/(ONE+abs(rvalue)))
                array = np.array([[str(value) for value in row] for row in right], dtype=dtype).reshape(-1, 3)
                replay._finite("compiled_coefficient", array)
                arrays.append(array)
        coefficient_arrays[orientation] = arrays
        discrepancies[orientation] = str(discrepancy) if verify_digits is not None else None
    checked = verify_digits is not None
    passed = checked and all(Decimal(value) <= Decimal(str(precision_tolerance)) for value in discrepancies.values())
    if checked and not passed:
        raise replay.ReplayFailure("compilation_precision_discrepancy", discrepancies=discrepancies,
                                   tolerance=precision_tolerance)
    return {"format": FORMAT, "tape": copy.deepcopy(tape),
            "forward_coefficients": coefficient_arrays["forward"],
            "reverse_coefficients": coefficient_arrays["reverse"],
            "forward_maps": systems["forward"]["maps"], "reverse_maps": systems["reverse"]["maps"],
            "forward_pivots": systems["forward"]["pivots"], "reverse_pivots": systems["reverse"]["pivots"],
            "decimal_digits": digits, "verification_decimal_digits": verify_digits,
            "precision_discrepancies": discrepancies, "compilation_precision_checked": checked,
            "compilation_precision_pass": bool(passed), "coefficient_dtype": dtype.name,
            "compilation_cpu_seconds": time.process_time()-started,
            "scientific_evidence_validated": False}


class _PhysicalProducers:
    def __init__(self, points, capacity, maps, dtype, orientation):
        self.values = np.empty((points, capacity), dtype=dtype)
        self.rank = 0
        self.maps = maps
        self.orientation = orientation

    def append(self, producers, step):
        for a, pivot in enumerate(self.maps[step]):
            if pivot < 0:
                if np.any(producers[:, a] != 0):
                    raise replay.ReplayFailure("off_rule_compiled_zero", orientation=self.orientation, step=step, sample=a)
            elif pivot < self.rank:
                if not np.array_equal(producers[:, a], self.values[:, pivot]):
                    raise replay.ReplayFailure("off_rule_compiled_alias", orientation=self.orientation, step=step, sample=a)
            elif pivot == self.rank:
                self.values[:, pivot] = producers[:, a]
                self.rank += 1
            else:
                raise replay.ReplayFailure("noncausal_compiled_producer", orientation=self.orientation, step=step, sample=a)


def _contract(source, producers, coefficients, diagnostics, step, population, tolerance):
    if coefficients.shape != (producers.shape[1], 3):
        raise replay.ReplayFailure("compiled_contraction_shape", step=step, population=population)
    correction = producers @ coefficients
    value = source + correction
    magnitude = np.abs(source) + np.abs(producers) @ np.abs(coefficients)
    # Standard gamma_n scale for the local dot/add arithmetic, excluding all
    # upstream field and compiled-coefficient errors. Still not a certificate.
    length = producers.shape[1] + 1
    eps = np.finfo(source.dtype).eps
    gamma = length*eps / (1-length*eps)
    indicator = gamma * magnitude / (1+np.abs(value))
    worst = float(np.max(indicator)) if indicator.size else 0.0
    diagnostics.append({"population": population, "step": step,
                        "max_contraction_roundoff_indicator": worst,
                        "roundoff_gate": tolerance, "passed": bool(worst <= tolerance)})
    replay._finite("compiled_physical_contraction", value)
    return value, correction


def evaluate(compiled, *, lower_nodes=None, upper_nodes=None, dtype=np.float64,
             cancellation_tolerance=1e-8, strict=True):
    """Evaluate physical/source histories with no QR basis at the new points."""
    if compiled.get("format") != FORMAT:
        raise ValueError("Pass a compiled tape from compile_tape().")
    dtype = np.dtype(dtype)
    if dtype.kind != "f" or dtype.itemsize < 8:
        raise ValueError("Evaluation requires float64 or wider arithmetic.")
    if not math.isfinite(cancellation_tolerance) or cancellation_tolerance < 0:
        raise ValueError("cancellation_tolerance must be finite and nonnegative.")
    tape, entries = compiled["tape"], compiled["tape"]["steps"]
    rank_H = len(compiled["forward_pivots"])
    rank_D = len(compiled["reverse_pivots"])
    lower = replay._nodes(lower_nodes, 2+rank_D, dtype, "lower")
    upper = replay._nodes(upper_nodes, rank_H, dtype, "upper")
    if lower is None and upper is None:
        raise ValueError("Supply at least one population.")
    angles = np.asarray(tape["angles"], dtype=np.float64)
    inputs64 = np.column_stack((np.cos(angles), np.sin(angles)))
    inputs, C = inputs64.astype(dtype), (inputs64 @ inputs64.T).astype(dtype)
    tau, sqrt3, two_over_sqrt3 = dtype.type(tape["tau"]), dtype.type(core.SQRT3), dtype.type(2/core.SQRT3)
    lower_fields, upper_fields, lower_sources, upper_sources = [], [], [], []
    integrands, raw_integrands, diagnostics = [], [], []
    if lower is not None:
        producers_H = _PhysicalProducers(len(lower), rank_H, compiled["forward_maps"], dtype, "forward")
        Z1, D1 = lower[:, :2] @ inputs.T, np.zeros((len(lower), 3), dtype=dtype)
    if upper is not None:
        producers_D = _PhysicalProducers(len(upper), rank_D, compiled["reverse_maps"], dtype, "reverse")
        w = np.zeros(len(upper), dtype=dtype)
    try:
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            for t, entry in enumerate(entries):
                factor_H, factor_D = np.asarray(entry["forward_factor"], dtype=dtype), np.asarray(entry["reverse_factor"], dtype=dtype)
                old_rank_H = 0 if t == 0 else entries[t-1]["forward_factor"].shape[0]
                if t:
                    residual = np.asarray(entries[t-1]["residual"], dtype=dtype)
                    if lower is not None:
                        Z1 = Z1 - tau*((D1*residual) @ C)
                    if upper is not None:
                        w = w - tau*(H2 @ residual)
                if lower is not None:
                    H1 = Z1*Z1/sqrt3
                    producers_H.append(H1, t)
                    T = lower[:, 2:2+factor_D.shape[0]] @ factor_D
                    B, _ = _contract(T, producers_H.values[:, :producers_H.rank],
                                     np.asarray(compiled["forward_coefficients"][t], dtype=dtype),
                                     diagnostics, t, "lower", cancellation_tolerance)
                    D1 = two_over_sqrt3*Z1*B
                    replay._finite("compiled_lower_fields", np.column_stack((Z1, H1, B, D1)))
                    lower_fields.append({"Z1": Z1, "H1": H1, "B": B, "D1": D1})
                    lower_sources.append(T)
                if upper is not None:
                    G = upper[:, :factor_H.shape[0]] @ factor_H
                    Z2, correction = _contract(G, producers_D.values[:, :producers_D.rank],
                                               np.asarray(compiled["reverse_coefficients"][t], dtype=dtype),
                                               diagnostics, t, "upper", cancellation_tolerance)
                    H2 = Z2*Z2/sqrt3
                    D2 = two_over_sqrt3*w[:, None]*Z2
                    producers_D.append(D2, t)
                    raw_integrand = w[:, None]*H2
                    if tape["conditional_newest"] and factor_H.shape[0] > old_rank_H:
                        conditional_Z2 = upper[:, :old_rank_H] @ factor_H[:old_rank_H] + correction
                        integrand = w[:, None]*(conditional_Z2**2 + np.sum(factor_H[old_rank_H:]**2, axis=0))/sqrt3
                    else:
                        integrand = raw_integrand
                    replay._finite("compiled_upper_fields", np.column_stack((w, Z2, H2, D2, integrand)))
                    upper_fields.append({"w": w[:, None], "Z2": Z2, "H2": H2, "D2": D2})
                    upper_sources.append(G)
                    integrands.append(integrand)
                    raw_integrands.append(raw_integrand)
    except FloatingPointError as error:
        raise replay.ReplayFailure("nonfinite_compiled_arithmetic", step=t, detail=str(error)) from error
    passed = compiled["compilation_precision_pass"] and all(item["passed"] for item in diagnostics)
    if strict and not passed:
        raise replay.ReplayFailure("compiled_arithmetic_gate", compilation_precision_pass=compiled["compilation_precision_pass"],
                                   worst=max(diagnostics, key=lambda d: d["max_contraction_roundoff_indicator"]))
    output = {"kind": "compiled_frozen_physical_replay", "completed_steps": tape["completed_steps"],
              "numerical_gates_pass": bool(passed), "diagnostics": diagnostics,
              "arithmetic_dtype": dtype.name, "producer_basis_returned": False,
              "coefficient_bitwise_preserved": tape.get("coefficient_bitwise_preserved", False),
              "origin_failure": tape["origin_failure"], "scientific_evidence_validated": False}
    for name, nodes, fields, sources in (("lower", lower, lower_fields, lower_sources),
                                         ("upper", upper, upper_fields, upper_sources)):
        if nodes is None:
            continue
        values, labels = [np.ones((len(nodes), 1), dtype=dtype)], [("1", None, None)]
        for t, field in enumerate(fields):
            for field_name, array in field.items():
                values.append(array)
                labels.extend((field_name, t, None if field_name == "w" else a) for a in range(array.shape[1]))
        output[name] = {"values": np.concatenate(values, axis=1), "labels": labels,
                        "fields": fields, "sources": np.concatenate(sources, axis=1)}
    if upper is not None:
        output["prediction_integrands"] = np.stack(integrands, axis=1)
        output["raw_prediction_integrands"] = np.stack(raw_integrands, axis=1)
    return output


def _scaled_error(left, right):
    return float(np.max(np.abs(left-right)/(1+np.abs(right)))) if right.size else 0.0


def _self_test():
    from pathlib import Path
    import tempfile
    import CIRCLE_STEIN_IO as result_io

    started = time.process_time()
    rng = np.random.default_rng(203841)
    lower, upper = rng.normal(size=(160, 8)), rng.normal(size=(173, 6))
    errors, checks = {}, []
    for conditional in (False, True):
        result = core.solve([0., 2., 4.2], [1., -1., 1.], 0.1, 2,
                            lower, np.full(160, 1/160), upper, np.full(173, 1/173),
                            conditional_newest=conditional)
        tape = replay.freeze(result)
        compiled = compile_tape(tape, digits=40, verify_digits=70)
        output = evaluate(compiled, lower_nodes=lower, upper_nodes=upper)
        assert output["numerical_gates_pass"]
        for population in ("lower", "upper"):
            state = result["state"][population]
            assert output[population]["labels"] == state.labels
            error = _scaled_error(output[population]["values"], state.values[:, :state.count])
            errors[population + "_conditional_" + str(conditional)] = error
            assert error < 1e-11, error
            assert "basis" not in output[population]
        predicted = np.einsum("n,nta->ta", np.full(173, 1/173), output["prediction_integrands"])
        np.testing.assert_allclose(predicted, result["predictions"], rtol=2e-12, atol=2e-13)
        fresh_lower, fresh_upper = 2*rng.normal(size=(23, 8)), 2*rng.normal(size=(19, 6))
        ordinary = replay.evaluate(tape, lower_nodes=fresh_lower, upper_nodes=fresh_upper, dtype=np.longdouble)
        fresh = evaluate(compiled, lower_nodes=fresh_lower, upper_nodes=fresh_upper, dtype=np.longdouble)
        for population in ("lower", "upper"):
            error = _scaled_error(fresh[population]["values"], ordinary[population]["values"])
            errors["fresh_"+population+"_conditional_"+str(conditional)] = error
            assert error < 1e-11, error
            np.testing.assert_array_equal(fresh[population]["sources"], ordinary[population]["sources"])
        checks.append("all_physical_source_fields_conditional_"+str(conditional))
        # Alter an approximate Stein coefficient; the compiler must preserve
        # it, not substitute an exact-population Stein identity.
        altered = copy.deepcopy(tape)
        altered["steps"][1]["stein_reverse"] = altered["steps"][1]["stein_reverse"].copy()
        altered["steps"][1]["stein_reverse"][0, 0] += 0.0123
        changed = compile_tape(altered, digits=40, verify_digits=70)
        changed_output = evaluate(changed, lower_nodes=fresh_lower, dtype=np.longdouble)
        changed_reference = replay.evaluate(altered, lower_nodes=fresh_lower, dtype=np.longdouble)
        assert _scaled_error(changed_output["lower"]["values"], changed_reference["lower"]["values"]) < 1e-11
        assert _scaled_error(changed_output["lower"]["values"], fresh["lower"]["values"]) > 1e-6
    # Manufacture a sampled-zero identity that is false away from its support.
    producers = _PhysicalProducers(2, 0, [[-1, -1, -1]], np.dtype(float), "test")
    try:
        producers.append(np.ones((2, 3)), 0)
    except replay.ReplayFailure as error:
        assert error.code == "off_rule_compiled_zero"
    else:
        raise AssertionError("Compiled evaluation accepted a false zero.")
    aliases = _PhysicalProducers(2, 1, [[0, -1, -1], [0, -1, -1]], np.dtype(float), "test")
    aliases.append(np.array([[1., 0., 0.], [2., 0., 0.]]), 0)
    try:
        aliases.append(np.array([[1., 0., 0.], [3., 0., 0.]]), 1)
    except replay.ReplayFailure as error:
        assert error.code == "off_rule_compiled_alias"
    else:
        raise AssertionError("Compiled evaluation accepted a false alias.")
    scratch = Path(__file__).resolve().parents[2] / "data" / "generated" / "three_input_tp_hitting_20261016"
    scratch.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="compiled_replay_io_check_", dir=scratch) as directory:
        path = Path(directory) / "compiled.json"
        result_io.save(path, compiled)
        loaded = result_io.load(path)
        restored = evaluate(loaded, lower_nodes=lower, upper_nodes=upper)
        np.testing.assert_array_equal(restored["lower"]["values"], output["lower"]["values"])
        np.testing.assert_array_equal(restored["upper"]["values"], output["upper"]["values"])
    flagged = evaluate(compiled, lower_nodes=lower, cancellation_tolerance=0, strict=False)
    assert not flagged["numerical_gates_pass"]
    try:
        evaluate(compiled, lower_nodes=lower, cancellation_tolerance=0)
    except replay.ReplayFailure as error:
        assert error.code == "compiled_arithmetic_gate"
    else:
        raise AssertionError("Compiled arithmetic gate was ignored.")
    checks.extend(["decimal_precision_comparison", "arbitrary_new_point_agreement",
                   "no_producer_basis_output", "approximate_Stein_coefficients_preserved",
                   "off_rule_zero_rejection", "off_rule_alias_rejection",
                   "compiled_pickle_free_roundtrip", "contraction_flag_and_gate"])
    return {"status": "PASS", "checks": checks, "max_scaled_pointwise_errors": errors,
            "cpu_seconds": time.process_time()-started}


if __name__ == "__main__":
    print(json.dumps(_self_test(), indent=2))
