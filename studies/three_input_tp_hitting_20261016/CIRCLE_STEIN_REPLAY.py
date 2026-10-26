"""Evaluate frozen population response recipes at arbitrary Gaussian points.

``freeze(result)`` extracts only already-computed coefficients, even when the
solver discarded its pointwise state. ``evaluate(tape, lower_nodes=...,
upper_nodes=...)`` evaluates either population independently. It never fits a
new QR basis, integrates a population coefficient, changes an Euler residual,
or forms a neural-network weight array. Inputs may have unequal record counts.

The tape is a plain dictionary accepted by CIRCLE_STEIN_IO. All physical
fields, Gaussian sources, producer bases and raw/conditionally averaged
prediction integrands are returned. Replay is an exact real-arithmetic recipe
for the frozen discrete solver, not an assertion that its coefficients are
correct Gaussian integrals. Finite-precision basis reconstruction is monitored;
longdouble can reduce arithmetic error but cannot repair float64 coefficients.

Running this module performs only small deterministic implementation checks.
"""

from __future__ import annotations

import copy
import json
import math
import time

import numpy as np

import CIRCLE_STEIN_CORE as core


FORMAT = "CIRCLE_STEIN_FROZEN_REPLAY_V1"


class ReplayFailure(RuntimeError):
    """A failed tape/pointwise check; diagnostics are JSON-compatible."""

    def __init__(self, code, **diagnostics):
        super().__init__(code)
        self.code = code
        self.diagnostics = diagnostics


def _finite(name, value):
    if not np.all(np.isfinite(value)):
        raise ReplayFailure("nonfinite_" + name)


def _array(value, shape=None):
    result = np.array(value, dtype=np.float64, copy=True)
    if shape is not None:
        # Lists serialized from empty (0,3) arrays lose their second axis.
        if result.size == 0 and np.prod(shape) == 0:
            result = result.reshape(shape)
        if result.shape != shape:
            raise ReplayFailure("coefficient_shape", expected=list(shape),
                                observed=list(result.shape))
    _finite("coefficient", result)
    result.flags.writeable = False
    return result


def freeze(result):
    """Copy a completed prefix into a coefficient-only replay tape.

    Dedicated replay_forward_history/replay_reverse_history record entries,
    when available, preserve the actual recurrence coefficients bit for bit.
    Legacy H1--H1 and D2--D2 coefficients are sliced from existing physical
    Gram matrices, not recomputed by quadrature; different BLAS summation
    order can change their final bits, which is explicitly marked in the tape.
    Incomplete terminal predictions are excluded. A failed originating solve
    is retained as such. ``state`` is optional; saved solver geometry suffices.
    """
    if result.get("format") == FORMAT:
        return copy.deepcopy(result)
    completed = int(result["completed_steps"]) + 1
    if completed <= 0:
        raise ReplayFailure("no_completed_prefix")
    if "geometry" not in result or "source_factors" not in result:
        raise ReplayFailure("missing_frozen_geometry")
    geometry = result["geometry"]
    indices = {}
    for population, field in (("lower", "H1"), ("upper", "D2")):
        indices[population] = {
            t: [j for j, label in enumerate(geometry[population]["labels"])
                if tuple(label[:2]) == (field, t)] for t in range(completed)}
        if any(len(v) != 3 for v in indices[population].values()):
            raise ReplayFailure("incomplete_physical_geometry", population=population)
    tape = {"format": FORMAT, "angles": _array(result["angles"], (3,)),
            "labels": _array(result["labels"], (3,)),
            "h": float(result["h"]), "tau": float(result["tau"]),
            "completed_steps": completed - 1,
            "conditional_newest": bool(result.get("conditional_newest", False)),
            "origin_stop_reason": result.get("stop_reason"),
            "origin_failure": copy.deepcopy(result.get("failure")),
            "coefficient_precision": result.get("precision", "float64"),
            "coefficient_bitwise_preserved": True,
            "steps": []}
    for t in range(completed):
        record = result["records"][t]
        if record.get("step") != t or not record.get("backward_completed"):
            raise ReplayFailure("incomplete_record", step=t)
        entry = {"residual": _array(np.asarray(record["prediction"]) - tape["labels"], (3,))}
        for orientation, population in (("forward", "lower"), ("reverse", "upper")):
            rank = int(record[orientation + "_rank"])
            factor = np.asarray(result["source_factors"][orientation]["factor"])
            entry[orientation + "_factor"] = _array(factor[3*t:3*t+3, :rank].T, (rank, 3))
            info = record["source_diagnostics"][0 if orientation == "forward" else 1]
            entry[orientation + "_qr"] = copy.deepcopy(info)
            old = [j for s in range(1, t) for j in indices[population][s]]
            current = indices[population][t]
            history_key = "replay_" + orientation + "_history"
            if history_key in record:
                historical = record[history_key]
            else:
                gram = np.asarray(geometry[population]["gram"])
                historical = gram[np.ix_(old, current)]
                if t > 1:
                    tape["coefficient_bitwise_preserved"] = False
            entry[orientation + "_history"] = _array(historical, (3 * max(0, t-1), 3))
        entry["stein_forward"] = _array(record["stein_forward"],
                                         (0 if t == 0 else tape["steps"][-1]["reverse_factor"].shape[0], 3))
        entry["stein_reverse"] = _array(record["stein_reverse"],
                                         (entry["forward_factor"].shape[0], 3))
        tape["steps"].append(entry)
    return tape


class _Basis:
    def __init__(self, count, capacity, dtype, name, diagnostics, cancellation_tolerance):
        self.values = np.empty((count, capacity), dtype=dtype)
        self.rank = 0
        self.history = []
        self.blocks = []
        self.name = name
        self.diagnostics = diagnostics
        self.cancellation_tolerance = cancellation_tolerance

    def append(self, producers, factor, info, step):
        """Recover the same causal basis by triangular substitution, never QR."""
        if "exact_time_alias" in info:
            alias = int(info["exact_time_alias"])
            if alias >= len(self.blocks) or not np.array_equal(producers, self.blocks[alias]):
                raise ReplayFailure("off_rule_time_alias", orientation=self.name, step=step)
            if factor.shape[0] != self.rank:
                raise ReplayFailure("alias_rank", orientation=self.name, step=step)
            self.blocks.append(producers)
            return
        if info.get("exact_zero"):
            if np.any(producers != 0) or factor.shape[0] != 0:
                raise ReplayFailure("off_rule_zero_block", orientation=self.name, step=step)
            self.blocks.append(producers)
            return
        if info.get("old_rank") != self.rank or len(info.get("columns", [])) != producers.shape[1]:
            raise ReplayFailure("qr_record_shape", orientation=self.name, step=step)
        for j, column in enumerate(info["columns"]):
            if column.get("column") != j:
                raise ReplayFailure("qr_column_order", orientation=self.name, step=step)
            producer = producers[:, j]
            if "exact_alias" in column:
                alias = int(column["exact_alias"])
                if alias >= len(self.history) or not np.array_equal(producer, self.history[alias]):
                    raise ReplayFailure("off_rule_producer_alias", orientation=self.name,
                                        step=step, column=j)
                continue
            if column.get("exact_zero"):
                if np.any(producer != 0) or np.any(factor[:, j] != 0):
                    raise ReplayFailure("off_rule_zero_producer", orientation=self.name,
                                        step=step, column=j)
                continue
            pivot = self.rank
            if pivot >= factor.shape[0] or not factor[pivot, j] > 0 or np.any(factor[pivot+1:, j] != 0):
                raise ReplayFailure("invalid_qr_pivot", orientation=self.name, step=step, column=j)
            basis = self.values[:, :pivot]
            projected = basis @ factor[:pivot, j]
            residual = producer - projected
            magnitude = np.abs(producer) + np.abs(basis) @ np.abs(factor[:pivot, j])
            # Estimate a local rounding error in the reconstructed basis,
            # scaled by 1+|e|. A relative residual gate would spuriously reject
            # an ordinary zero of a well-conditioned basis function.
            denominator = np.abs(factor[pivot, j]) + np.abs(residual)
            with np.errstate(over="ignore", divide="ignore", invalid="ignore"):
                indicator = np.finfo(producers.dtype).eps * magnitude / denominator
            worst = float(np.max(indicator)) if len(indicator) else 0.0
            diagnostic = {"orientation": self.name, "step": step, "column": j,
                          "pivot": float(factor[pivot, j]),
                          "max_subtraction_roundoff_indicator": worst,
                          "subtraction_roundoff_gate": self.cancellation_tolerance,
                          "passed": bool(worst <= self.cancellation_tolerance)}
            self.diagnostics.append(diagnostic)
            self.values[:, pivot] = residual / factor[pivot, j]
            _finite("replayed_basis", self.values[:, pivot])
            self.rank += 1
        if self.rank != factor.shape[0] or info.get("rank") != self.rank:
            raise ReplayFailure("qr_rank_mismatch", orientation=self.name, step=step)
        self.history.extend(producers[:, j] for j in range(producers.shape[1]))
        self.blocks.append(producers)


def _nodes(value, dimension, dtype, name):
    if value is None:
        return None
    nodes = np.asarray(value, dtype=dtype)
    if nodes.ndim != 2 or nodes.shape[1] < dimension or not len(nodes):
        raise ValueError(f"{name} nodes need a nonempty matrix with {dimension} columns.")
    _finite(name + "_nodes", nodes)
    return nodes


def evaluate(tape, *, lower_nodes=None, upper_nodes=None, dtype=np.float64,
             cancellation_tolerance=1e-8, strict=True):
    """Replay a frozen prefix on arbitrary points, with no integration weights.

    Supply at least one population. Lower coordinates are initial (z0,z1)
    followed by reverse-source innovations; upper coordinates are forward-
    source innovations. Only actual retained ranks, not 3*K, are required.

    ``strict=True`` raises on observed cancellation above the diagnostic gate.
    ``strict=False`` returns fields with ``numerical_gates_pass=False``; such
    fields are diagnostic, not accepted integration values. Nonfinite arithmetic
    and contradicted zero/alias identities always raise ReplayFailure.
    """
    if tape.get("format") != FORMAT:
        tape = freeze(tape)
    dtype = np.dtype(dtype)
    if dtype.kind != "f" or dtype.itemsize < 8:
        raise ValueError("Replay requires float64 or wider floating arithmetic.")
    if not math.isfinite(cancellation_tolerance) or cancellation_tolerance < 0:
        raise ValueError("cancellation_tolerance must be finite and nonnegative.")
    entries = tape["steps"]
    if not entries or len(entries) != tape["completed_steps"] + 1:
        raise ReplayFailure("invalid_tape_horizon")
    rank_H, rank_D = entries[-1]["forward_factor"].shape[0], entries[-1]["reverse_factor"].shape[0]
    lower = _nodes(lower_nodes, 2 + rank_D, dtype, "lower")
    upper = _nodes(upper_nodes, rank_H, dtype, "upper")
    if lower is None and upper is None:
        raise ValueError("Supply lower_nodes, upper_nodes, or both.")
    # Preserve producer trigonometric coefficients exactly; higher precision
    # applies to replay arithmetic, not redefinition of the original input data.
    angles = np.asarray(tape["angles"], dtype=np.float64)
    inputs64 = np.column_stack((np.cos(angles), np.sin(angles)))
    inputs = inputs64.astype(dtype)
    C = (inputs64 @ inputs64.T).astype(dtype)
    tau, sqrt3 = dtype.type(tape["tau"]), dtype.type(core.SQRT3)
    two_over_sqrt3 = dtype.type(2 / core.SQRT3)
    diagnostics, lower_fields, upper_fields = [], [], []
    lower_sources, upper_sources, integrands, raw_integrands = [], [], [], []
    basis_H = None if lower is None else _Basis(len(lower), rank_H, dtype, "forward", diagnostics, cancellation_tolerance)
    basis_D = None if upper is None else _Basis(len(upper), rank_D, dtype, "reverse", diagnostics, cancellation_tolerance)
    if lower is not None:
        Z1, D1 = lower[:, :2] @ inputs.T, np.zeros((len(lower), 3), dtype=dtype)
    if upper is not None:
        w = np.zeros(len(upper), dtype=dtype)
    try:
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            for t, entry in enumerate(entries):
                factor_H = np.asarray(entry["forward_factor"], dtype=dtype)
                factor_D = np.asarray(entry["reverse_factor"], dtype=dtype)
                old_rank_H = 0 if t == 0 else entries[t-1]["forward_factor"].shape[0]
                if t:
                    previous_residual = np.asarray(entries[t-1]["residual"], dtype=dtype)
                    if lower is not None:
                        Z1 = Z1 - tau * ((D1 * previous_residual) @ C)
                    if upper is not None:
                        w = w - tau * (H2 @ previous_residual)
                old_residuals = np.concatenate([np.asarray(e["residual"], dtype=dtype) for e in entries[1:t]]) if t > 1 else None
                if lower is not None:
                    H1 = Z1 * Z1 / sqrt3
                    basis_H.append(H1, factor_H, entry["forward_qr"], t)
                    T = lower[:, 2:2+factor_D.shape[0]] @ factor_D
                    B = T + basis_H.values[:, :basis_H.rank] @ np.asarray(entry["stein_reverse"], dtype=dtype)
                    if t > 1:
                        old_H = np.concatenate([f["H1"] for f in lower_fields[1:t]], axis=1)
                        B -= tau * old_H @ (old_residuals[:, None] * np.asarray(entry["reverse_history"], dtype=dtype))
                    D1 = two_over_sqrt3 * Z1 * B
                    _finite("lower_fields", np.column_stack((Z1, H1, B, D1)))
                    lower_fields.append({"Z1": Z1, "H1": H1, "B": B, "D1": D1})
                    lower_sources.append(T)
                if upper is not None:
                    G = upper[:, :factor_H.shape[0]] @ factor_H
                    Z2 = G.copy()
                    new_rank = factor_H.shape[0] - old_rank_H
                    conditional_Z2 = upper[:, :old_rank_H] @ factor_H[:old_rank_H] if new_rank else Z2.copy()
                    if basis_D.rank:
                        reuse = basis_D.values[:, :basis_D.rank] @ np.asarray(entry["stein_forward"], dtype=dtype)
                        Z2 += reuse
                        conditional_Z2 += reuse
                    if t > 1:
                        old_D = np.concatenate([f["D2"] for f in upper_fields[1:t]], axis=1)
                        learned = -tau * old_D @ (old_residuals[:, None] * np.asarray(entry["forward_history"], dtype=dtype))
                        Z2 += learned
                        conditional_Z2 += learned
                    H2 = Z2 * Z2 / sqrt3
                    D2 = two_over_sqrt3 * w[:, None] * Z2
                    basis_D.append(D2, factor_D, entry["reverse_qr"], t)
                    raw_integrand = w[:, None] * H2
                    if tape["conditional_newest"] and new_rank:
                        integrand = w[:, None] * (conditional_Z2 ** 2 + np.sum(factor_H[old_rank_H:] ** 2, axis=0)) / sqrt3
                    else:
                        integrand = raw_integrand
                    _finite("upper_fields", np.column_stack((w, Z2, H2, D2, integrand)))
                    upper_fields.append({"w": w[:, None], "Z2": Z2, "H2": H2, "D2": D2})
                    upper_sources.append(G)
                    integrands.append(integrand)
                    raw_integrands.append(raw_integrand)
    except FloatingPointError as error:
        raise ReplayFailure("nonfinite_replay_arithmetic", step=t, detail=str(error)) from error
    passed = all(d["passed"] for d in diagnostics)
    if strict and not passed:
        worst = max(diagnostics, key=lambda d: d["max_subtraction_roundoff_indicator"])
        raise ReplayFailure("basis_subtraction_cancellation", **worst)
    output = {"kind": "frozen_population_function_replay", "completed_steps": len(entries)-1,
              "numerical_gates_pass": passed, "diagnostics": diagnostics,
              "coefficient_precision": tape["coefficient_precision"], "arithmetic_dtype": dtype.name,
              "coefficient_bitwise_preserved": tape.get("coefficient_bitwise_preserved", False),
              "origin_failure": tape["origin_failure"], "scientific_evidence_validated": False}
    for name, nodes, fields, sources, basis in (("lower", lower, lower_fields, lower_sources, basis_H),
                                                ("upper", upper, upper_fields, upper_sources, basis_D)):
        if nodes is None:
            continue
        values, labels = [np.ones((len(nodes), 1), dtype=dtype)], [("1", None, None)]
        for t, field in enumerate(fields):
            for field_name, array in field.items():
                values.append(array)
                labels.extend((field_name, t, None if field_name == "w" else a) for a in range(array.shape[1]))
        output[name] = {"values": np.concatenate(values, axis=1), "labels": labels,
                        "fields": fields, "sources": np.concatenate(sources, axis=1),
                        "basis": basis.values[:, :basis.rank].copy()}
    if upper is not None:
        output["prediction_integrands"] = np.stack(integrands, axis=1)
        output["raw_prediction_integrands"] = np.stack(raw_integrands, axis=1)
    return output


def check_against_state(result, replayed, tolerance=1e-10):
    """Compare all retained physical fields/bases at the original rule points.

    This is a pointwise implementation check, not a tail or quadrature check.
    The caller must pass a replay evaluated at the original ordered nodes.
    """
    state = result["state"]
    errors = {}
    for population, orientation in (("lower", "forward"), ("upper", "reverse")):
        if population not in replayed:
            continue
        observed = replayed[population]
        history, qr = state[population], state[orientation]
        if observed["labels"] != history.labels:
            raise ReplayFailure("pointwise_label_mismatch", population=population)
        for name, left, right in (("fields", observed["values"], history.values[:, :history.count]),
                                   ("basis", observed["basis"], qr.Q[:, :observed["basis"].shape[1]] / qr.sqrt_weights[:, None])):
            error = float(np.max(np.abs(left - right) / (1 + np.abs(right)))) if right.size else 0.0
            errors[population + "_" + name] = error
    return {"passed": all(e <= tolerance for e in errors.values()),
            "tolerance": tolerance, "max_scaled_pointwise_errors": errors}


def _self_test():
    """Small recurrence fixtures; no research trajectory or stored input use."""
    from pathlib import Path
    import tempfile
    import CIRCLE_STEIN_IO as result_io

    started = time.process_time()
    rng = np.random.default_rng(203841)
    lower, upper = rng.normal(size=(160, 8)), rng.normal(size=(173, 6))
    weights_lower, weights_upper = np.full(160, 1/160), np.full(173, 1/173)
    checks, worst = [], 0.0
    for conditional in (False, True):
        result = core.solve([0., 2., 4.2], [1., -1., 1.], 0.1, 2,
                            lower, weights_lower, upper, weights_upper,
                            conditional_newest=conditional)
        assert result["completed_steps"] == 2 and result["failure"] is None
        tape = freeze(result)
        assert tape["coefficient_bitwise_preserved"]
        replayed = evaluate(tape, lower_nodes=lower, upper_nodes=upper)
        report = check_against_state(result, replayed)
        assert report["passed"], report
        worst = max(worst, *report["max_scaled_pointwise_errors"].values())
        predicted = np.einsum("n,nta->ta", weights_upper, replayed["prediction_integrands"])
        np.testing.assert_allclose(predicted, result["predictions"], rtol=2e-12, atol=2e-13)
        detached = dict(result)
        detached.pop("state")
        np.testing.assert_array_equal(freeze(detached)["steps"][2]["forward_history"], tape["steps"][2]["forward_history"])
        # Different populations and individual chunks must not affect functions.
        new_lower, new_upper = 2*rng.normal(size=(23, 8)), 2*rng.normal(size=(19, 6))
        fresh = evaluate(tape, lower_nodes=new_lower, upper_nodes=new_upper)
        separate = evaluate(tape, lower_nodes=new_lower)
        np.testing.assert_array_equal(separate["lower"]["values"], fresh["lower"]["values"])
        pieces = [evaluate(tape, upper_nodes=p)["upper"]["values"] for p in np.array_split(new_upper, 3)]
        np.testing.assert_allclose(np.concatenate(pieces), fresh["upper"]["values"], rtol=2e-12, atol=2e-12)
        for orientation, population, nodes in (("forward", "upper", upper),
                                                ("reverse", "lower", lower[:, 2:])):
            expected_sources = nodes[:, :result["source_factors"][orientation]["factor"].shape[1]] @ result["source_factors"][orientation]["factor"].T
            np.testing.assert_allclose(replayed[population]["sources"], expected_sources, rtol=2e-13, atol=2e-13)
        checks.append("all_fields_sources_bases_conditional_" + str(conditional))
    # A stricter arithmetic gate must flag a replay, never silently accept it.
    flagged = evaluate(tape, lower_nodes=lower, cancellation_tolerance=0, strict=False)
    assert not flagged["numerical_gates_pass"]
    try:
        evaluate(tape, lower_nodes=lower, cancellation_tolerance=0)
    except ReplayFailure as error:
        assert error.code == "basis_subtraction_cancellation"
    else:
        raise AssertionError("Cancellation gate was ignored.")
    diagnostics = []
    basis = _Basis(2, 1, np.dtype(float), "test", diagnostics, 1e-8)
    try:
        basis.append(np.array([[1.], [0.]]), np.zeros((0, 1)),
                     {"old_rank": 0, "columns": [{"column": 0, "exact_zero": True}], "rank": 0}, 0)
    except ReplayFailure as error:
        assert error.code == "off_rule_zero_producer"
    else:
        raise AssertionError("Off-rule zero contradiction was ignored.")
    basis.append(np.array([[1.], [2.]]), np.array([[2.]]),
                 {"old_rank": 0, "columns": [{"column": 0}], "rank": 1}, 0)
    basis.append(np.array([[1.], [2.]]), np.array([[2.]]),
                 {"old_rank": 1, "columns": [{"column": 0, "exact_alias": 0}], "rank": 1}, 1)
    try:
        basis.append(np.array([[1.], [3.]]), np.array([[2.]]),
                     {"old_rank": 1, "columns": [{"column": 0, "exact_alias": 0}], "rank": 1}, 2)
    except ReplayFailure as error:
        assert error.code == "off_rule_producer_alias"
    else:
        raise AssertionError("Off-rule alias contradiction was ignored.")
    # A positive but tiny pivot gives a concrete cancellation counterexample.
    unstable_diagnostics = []
    unstable = _Basis(2, 2, np.dtype(float), "test", unstable_diagnostics, 1e-8)
    unstable.append(np.ones((2, 1)), np.ones((1, 1)),
                    {"old_rank": 0, "columns": [{"column": 0}], "rank": 1}, 0)
    unstable.append(np.array([[1+1e-14], [1-1e-14]]), np.array([[1.], [1e-14]]),
                    {"old_rank": 1, "columns": [{"column": 0}], "rank": 2}, 1)
    assert not unstable_diagnostics[-1]["passed"]
    assert unstable_diagnostics[-1]["max_subtraction_roundoff_indicator"] > 1e-3
    # Larger arithmetic does not change coefficients or redefine input angles.
    wide = evaluate(tape, lower_nodes=lower, upper_nodes=upper, dtype=np.longdouble)
    assert check_against_state(result, wide)["passed"]
    scratch = Path(__file__).resolve().parents[2] / "data" / "generated" / "three_input_tp_hitting_20261016"
    scratch.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="replay_io_check_", dir=scratch) as directory:
        path = Path(directory) / "tape.json"
        result_io.save(path, tape)
        saved = result_io.load(path)
        restored = evaluate(saved, lower_nodes=lower, upper_nodes=upper)
        np.testing.assert_array_equal(restored["lower"]["values"], replayed["lower"]["values"])
        np.testing.assert_array_equal(restored["upper"]["values"], replayed["upper"]["values"])
    legacy = copy.deepcopy(result)
    for record in legacy["records"]:
        record.pop("replay_forward_history")
        record.pop("replay_reverse_history")
    legacy_tape = freeze(legacy)
    assert not legacy_tape["coefficient_bitwise_preserved"]
    assert check_against_state(result, evaluate(legacy_tape, lower_nodes=lower, upper_nodes=upper))["passed"]
    try:
        evaluate(tape, lower_nodes=np.full((1, 8), 1e200))
    except ReplayFailure as error:
        assert error.code.startswith("nonfinite_")
    else:
        raise AssertionError("Nonfinite replay was silently accepted.")
    checks.extend(["state_free_coefficient_extraction", "new_points_population_separation",
                   "chunk_invariance", "cancellation_flag_and_gate", "off_rule_zero_rejection",
                   "exact_alias_reuse_and_counterexample", "small_positive_pivot_counterexample",
                   "longdouble_frozen_coefficients", "pickle_free_saved_tape_roundtrip",
                   "legacy_coefficient_provenance", "nonfinite_tail_point_rejection"])
    return {"status": "PASS", "checks": checks, "max_scaled_pointwise_error": worst,
            "cpu_seconds": time.process_time() - started}


if __name__ == "__main__":
    print(json.dumps(_self_test(), indent=2))
