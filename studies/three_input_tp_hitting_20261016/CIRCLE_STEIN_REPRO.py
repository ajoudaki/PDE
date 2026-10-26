"""Compare complete historical geometry from two saved Stein runs.

No solver or trajectory is executed. Gram and source/physical cross errors
use the larger of the two reference-diagonal normalizations. Predictions must
meet both absolute and relative tolerances, with relative denominator 1e-12.
Every requested time, canonical label, matrix shape and numerical completion
flag is checked. Prefix agreement is numerical reproduction, not a tail bound.
"""

from __future__ import annotations

import argparse
import copy
from decimal import Decimal, localcontext
import hashlib
import json
from pathlib import Path

import numpy as np
from CIRCLE_STEIN_IO import load


def physical_labels(population, horizon):
    labels = [("1", None, None)]
    fields = ("Z1", "H1", "B", "D1") if population == "lower" else ("w", "Z2", "H2", "D2")
    for step in range(horizon + 1):
        for field in fields:
            labels.extend([(field, step, None)] if field == "w" else
                          [(field, step, sample) for sample in range(3)])
    return labels


def source_labels(orientation, horizon):
    return [(orientation, step, sample)
            for step in range(horizon + 1) for sample in range(3)]


def _labels(values):
    return [tuple(item) for item in values]


def _array(value, shape, name):
    result = np.asarray(value, dtype=float)
    if result.shape != shape or not np.all(np.isfinite(result)):
        raise ValueError(f"{name}: wrong shape or nonfinite entries")
    return result


def _same_model(first, second):
    for key in ("angles", "labels"):
        if not np.array_equal(np.asarray(first[key], dtype=float),
                              np.asarray(second[key], dtype=float)):
            raise ValueError(f"model mismatch: {key}")
    if Decimal(str(first["h"])) != Decimal(str(second["h"])):
        raise ValueError("model mismatch: h")


def _history(run, population):
    expected = physical_labels(population, int(run["completed_steps"]))
    block = run["geometry"][population]
    if _labels(block["labels"]) != expected:
        raise ValueError(population + ": missing or reordered full physical labels")
    gram = _array(block["gram"], (len(expected), len(expected)), population + " Gram")
    if np.any(np.diag(gram) < 0):
        raise ValueError(population + ": negative Gram diagonal")
    return expected, gram


def _source(run, orientation):
    expected = source_labels(orientation, int(run["completed_steps"]))
    block = run["source_factors"][orientation]
    if (_labels(block["labels"]) != expected
            or block["times"] != list(range(int(run["completed_steps"]) + 1))):
        raise ValueError(orientation + ": missing or reordered full source labels")
    gram = _array(run["source_grams"][orientation], (len(expected), len(expected)),
                  orientation + " source Gram")
    if np.any(np.diag(gram) < 0):
        raise ValueError(orientation + ": negative source Gram diagonal")
    return expected, gram


def _times(labels):
    return np.asarray([0 if label[1] is None else label[1] for label in labels])


def _matrix_check(first, second, first_row_diag, first_col_diag,
                  second_row_diag, second_col_diag, rows, columns, horizon, tolerance,
                  diagonal=False):
    # Divide in two stages to avoid overflow in a product of large diagonals.
    difference = np.abs(first - second)
    first_error = ((difference / np.sqrt(1 + first_row_diag)[:, None])
                   / np.sqrt(1 + first_col_diag)[None, :])
    second_error = ((difference / np.sqrt(1 + second_row_diag)[:, None])
                    / np.sqrt(1 + second_col_diag)[None, :])
    error = np.maximum(first_error, second_error)
    if not np.all(np.isfinite(error)):
        raise ValueError("nonfinite normalized comparison error")
    entry_time = np.maximum(_times(rows)[:, None], _times(columns)[None, :])
    per_time = []
    for step in range(horizon + 1):
        fresh = error[entry_time == step]
        prefix = error[entry_time <= step]
        item = {"step": step,
                "max_new_block_error": float(fresh.max()) if fresh.size else 0.,
                "max_prefix_error": float(prefix.max()) if prefix.size else 0.}
        item["prefix_pass"] = item["max_prefix_error"] <= tolerance
        per_time.append(item)
    answer = {"coverage_complete": True, "rows": len(rows), "columns": len(columns),
              "max_normalized_error": float(error.max()) if error.size else 0.,
              "per_time": per_time, "pass": bool(np.all(error <= tolerance))}
    if diagonal:
        answer["max_normalized_diagonal_error"] = float(np.diag(error).max())
    return answer


def _prediction_check(first, second, horizon, tolerance):
    per_time = []
    for step in range(horizon + 1):
        error = np.abs(first[step] - second[step])
        relative = np.maximum(error / np.maximum(1e-12, np.abs(first[step])),
                              error / np.maximum(1e-12, np.abs(second[step])))
        per_time.append({"step": step, "max_absolute_error": float(error.max()),
                         "max_relative_error": float(relative.max()),
                         "pass": bool(np.all(error <= tolerance) and np.all(relative <= tolerance))})
    return {"coverage_complete": True, "per_time": per_time,
            "max_absolute_error": max(item["max_absolute_error"] for item in per_time),
            "max_relative_error": max(item["max_relative_error"] for item in per_time),
            "pass": all(item["pass"] for item in per_time)}


def compare_runs(first, second, *, through=None, tolerance=1e-4):
    """Return a JSON-compatible strict comparison, including incomplete cases."""
    report = {"kind": "saved_population_geometry_reproduction", "pass": False,
              "qualification": "Numerical agreement only; not a missed-tail or error enclosure.",
              "normalization": "maximum of both reference-diagonal normalized errors",
              "tolerance": tolerance, "checks": {}, "validation_errors": []}
    try:
        if not np.isfinite(tolerance) or tolerance <= 0:
            raise ValueError("tolerance must be positive and finite")
        _same_model(first, second)
        requested = [int(run["steps_requested"]) for run in (first, second)]
        horizon = min(requested) if through is None else through
        if isinstance(horizon, bool) or int(horizon) != horizon or not 0 <= horizon <= min(requested):
            raise ValueError("comparison horizon must lie within both requested horizons")
        horizon = int(horizon)
        report.update(through_step=horizon, requested_horizons=requested,
                      completed_horizons=[int(run["completed_steps"]) for run in (first, second)])
        for name, run in (("first", first), ("second", second)):
            if run.get("failure") is not None or run.get("output_failure") is not None:
                report["validation_errors"].append(name + ": run contains a numerical failure")
            if run.get("stop_reason") != "maximum_steps":
                report["validation_errors"].append(name + ": run did not finish its requested horizon")
            if int(run["completed_steps"]) < horizon:
                report["validation_errors"].append(name + ": insufficient completed coverage")
            records = run["records"]
            if ([record["step"] for record in records] != list(range(len(records)))
                    or len(records) <= horizon):
                report["validation_errors"].append(name + ": incomplete or reordered prediction records")
            if any(not record.get("backward_completed") or not record.get("numerical_gates_pass")
                   for record in records[:horizon + 1]):
                report["validation_errors"].append(name + ": selected record failed a numerical gate")
        # Inspect each component independently; one missing component does not
        # erase diagnostics for the remaining completed components.
        jobs = ["prediction", "lower_physical", "upper_physical",
                "forward_source", "reverse_source", "forward_cross", "reverse_cross"]
        for job in jobs:
            try:
                if job == "prediction":
                    predictions = []
                    for run in (first, second):
                        value = _array(run["predictions"], (len(run["records"]), 3), "predictions")
                        if len(value) <= horizon:
                            raise ValueError("incomplete prediction coverage")
                        records = np.asarray([record["prediction"] for record in run["records"]], dtype=float)
                        if not np.array_equal(value, records):
                            raise ValueError("prediction array and records disagree")
                        predictions.append(value)
                    result = _prediction_check(*predictions, horizon, tolerance)
                elif job.endswith("physical"):
                    population = job.split("_")[0]
                    expected = physical_labels(population, horizon)
                    blocks = [_history(run, population) for run in (first, second)]
                    if any(labels[:len(expected)] != expected for labels, _ in blocks):
                        raise ValueError("incomplete physical geometry coverage")
                    matrices = [gram[:len(expected), :len(expected)] for _, gram in blocks]
                    diagonals = [np.diag(gram) for gram in matrices]
                    result = _matrix_check(*matrices, diagonals[0], diagonals[0], diagonals[1], diagonals[1],
                                           expected, expected, horizon, tolerance, diagonal=True)
                else:
                    orientation, kind = job.split("_")
                    expected = source_labels(orientation, horizon)
                    blocks = [_source(run, orientation) for run in (first, second)]
                    if any(labels[:len(expected)] != expected for labels, _ in blocks):
                        raise ValueError("incomplete source geometry coverage")
                    source_matrices = [gram[:len(expected), :len(expected)] for _, gram in blocks]
                    diagonals = [np.diag(gram) for gram in source_matrices]
                    if kind == "source":
                        result = _matrix_check(*source_matrices, diagonals[0], diagonals[0],
                                               diagonals[1], diagonals[1], expected, expected,
                                               horizon, tolerance, diagonal=True)
                    else:
                        population = "upper" if orientation == "forward" else "lower"
                        response_labels = physical_labels(population, horizon)
                        matrices, response_diagonals = [], []
                        for run, (all_sources, _) in zip((first, second), blocks):
                            all_responses, response_gram = _history(run, population)
                            cross = run["source_cross"][orientation]
                            if _labels(cross["response_labels"]) != all_responses:
                                raise ValueError("missing or reordered cross-response labels")
                            matrix = _array(cross["source_response"],
                                            (len(all_sources), len(all_responses)), orientation + " cross")
                            if all_responses[:len(response_labels)] != response_labels:
                                raise ValueError("incomplete cross-response coverage")
                            matrices.append(matrix[:len(expected), :len(response_labels)])
                            response_diagonals.append(np.diag(response_gram)[:len(response_labels)])
                        result = _matrix_check(*matrices, diagonals[0], response_diagonals[0],
                                               diagonals[1], response_diagonals[1], expected,
                                               response_labels, horizon, tolerance)
                report["checks"][job] = result
            except (KeyError, ValueError, IndexError, TypeError) as error:
                report["checks"][job] = {"pass": False, "coverage_complete": False, "error": str(error)}
        report["coverage_complete"] = all(item["coverage_complete"] for item in report["checks"].values())
        report["pass"] = not report["validation_errors"] and all(item["pass"] for item in report["checks"].values())
        report["per_time"] = []
        for step in range(horizon + 1):
            complete = all(item.get("per_time") is not None for item in report["checks"].values())
            prediction = report["checks"]["prediction"].get("per_time", [])
            geometry = [item["per_time"][step]["max_prefix_error"]
                        for key, item in report["checks"].items()
                        if key != "prediction" and item.get("per_time") is not None]
            prefix_predictions = prediction[:step + 1]
            report["per_time"].append({"step": step, "coverage_complete": complete,
                "max_geometry_prefix_error": max(geometry) if geometry else None,
                "max_prediction_prefix_absolute_error": max((p["max_absolute_error"] for p in prefix_predictions), default=None),
                "max_prediction_prefix_relative_error": max((p["max_relative_error"] for p in prefix_predictions), default=None),
                "pass": bool(complete and not report["validation_errors"] and max(geometry, default=0) <= tolerance
                             and all(p["pass"] for p in prefix_predictions))})
    except (KeyError, ValueError, IndexError, TypeError) as error:
        report["validation_errors"].append(str(error))
    return report


def compare_fourth(run, oracle, *, tolerance=1e-4):
    """Compare only step-four predictions to the saved decimal oracle."""
    result = {"step": 4, "pass": False, "coverage_complete": False}
    try:
        if not np.isfinite(tolerance) or tolerance <= 0:
            raise ValueError("tolerance must be positive and finite")
        _same_model(run, oracle)
        if oracle.get("status") != "complete_through_four" or not oracle["lower4"]["complete"]:
            raise ValueError("fourth-step oracle is incomplete")
        if int(run["completed_steps"]) < 4 or len(run["predictions"]) < 5:
            raise ValueError("run lacks complete step-four geometry")
        if (run.get("failure") is not None or run.get("output_failure") is not None
                or run.get("stop_reason") != "maximum_steps"
                or run["records"][4].get("step") != 4
                or not run["records"][4].get("backward_completed")
                or not run["records"][4].get("numerical_gates_pass")):
            raise ValueError("run contains a numerical failure")
        if not np.array_equal(run["predictions"][4], run["records"][4]["prediction"]):
            raise ValueError("step-four prediction array and record disagree")
        with localcontext() as context:
            context.prec = 60
            reference = [Decimal(value) for value in oracle["prediction_decimal"][4]]
            actual = [Decimal(str(value)) for value in run["predictions"][4]]
            if len(reference) != 3 or len(actual) != 3 or not all(x.is_finite() for x in reference + actual):
                raise ValueError("invalid decimal predictions")
            absolute = [abs(a - b) for a, b in zip(actual, reference)]
            relative = [error / max(Decimal("1e-12"), abs(value)) for error, value in zip(absolute, reference)]
            limit = Decimal(str(tolerance))
            result.update(coverage_complete=True, reference_decimal=[str(x) for x in reference],
                          absolute_error_decimal=[str(x) for x in absolute],
                          relative_error_decimal=[str(x) for x in relative],
                          max_absolute_error=float(max(absolute)), max_relative_error=float(max(relative)),
                          **{"pass": all(x <= limit for x in absolute + relative)})
    except (KeyError, ValueError, IndexError, TypeError) as error:
        result["error"] = str(error)
    return result


def _self_test():
    def fixture(horizon=1):
        predictions = [[step / 10] * 3 for step in range(horizon + 1)]
        run = {"angles": [0., 2., 4.2], "labels": [1., -1., 1.], "h": .1,
               "steps_requested": horizon, "completed_steps": horizon, "failure": None,
               "stop_reason": "maximum_steps", "predictions": predictions,
               "records": [{"step": t, "prediction": p, "backward_completed": True,
                            "numerical_gates_pass": True} for t, p in enumerate(predictions)],
               "geometry": {}, "source_grams": {}, "source_factors": {}, "source_cross": {}}
        for population in ("lower", "upper"):
            labels = physical_labels(population, horizon)
            run["geometry"][population] = {"labels": labels, "gram": np.eye(len(labels)).tolist()}
        for orientation, population in (("forward", "upper"), ("reverse", "lower")):
            labels = source_labels(orientation, horizon)
            responses = physical_labels(population, horizon)
            run["source_grams"][orientation] = np.eye(len(labels)).tolist()
            run["source_factors"][orientation] = {"labels": labels, "times": list(range(horizon + 1))}
            run["source_cross"][orientation] = {"response_labels": responses,
                                                "source_response": np.zeros((len(labels), len(responses))).tolist()}
        return run
    base = fixture()
    assert compare_runs(base, base)["pass"]
    assert compare_runs(base, fixture(2))["pass"]
    assert not compare_runs(base, base, through=2)["pass"]
    mutations = [lambda d: d.update(failure={"step": 1}),
                 lambda d: d["predictions"].pop(),
                 lambda d: d["geometry"]["lower"]["labels"].reverse(),
                 lambda d: d["source_cross"]["forward"]["source_response"][0].__setitem__(0, .1),
                 lambda d: d["geometry"]["lower"]["gram"][0].__setitem__(0, 2.),
                 lambda d: d["source_grams"]["reverse"][0].__setitem__(0, float("nan")),
                 lambda d: d.update(h=.05),
                 lambda d: d["records"][1].update(numerical_gates_pass=False)]
    for mutate in mutations:
        altered = copy.deepcopy(base)
        mutate(altered)
        assert not compare_runs(base, altered)["pass"]
    fourth = fixture(4)
    oracle = {key: fourth[key] for key in ("angles", "labels", "h")}
    oracle.update(status="complete_through_four", lower4={"complete": True},
                  prediction_decimal=[[str(x) for x in row] for row in fourth["predictions"]])
    assert compare_fourth(fourth, oracle)["pass"]
    oracle["prediction_decimal"][4][0] = "0.3"
    assert not compare_fourth(fourth, oracle)["pass"]
    assert not compare_fourth(fourth, oracle, tolerance=float("nan"))["pass"]
    return {"status": "PASS", "checks": 6 + len(mutations), "trajectories_executed": 0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first", type=Path, nargs="?")
    parser.add_argument("second", type=Path, nargs="?")
    parser.add_argument("--through", type=int)
    parser.add_argument("--tolerance", type=float, default=1e-4)
    parser.add_argument("--oracle-four", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        print(json.dumps(_self_test(), sort_keys=True))
        return
    if args.first is None or args.second is None:
        parser.error("provide two result.json files")
    contents = [path.read_bytes() for path in (args.first, args.second)]
    runs = [load(path) for path in (args.first, args.second)]
    report = compare_runs(*runs, through=args.through, tolerance=args.tolerance)
    report["inputs"] = [{"path": str(path.resolve()), "sha256": hashlib.sha256(content).hexdigest()}
                        for path, content in zip((args.first, args.second), contents)]
    report["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report["loader_sha256"] = hashlib.sha256(Path(__file__).with_name("CIRCLE_STEIN_IO.py").read_bytes()).hexdigest()
    for record, path in zip(report["inputs"], (args.first, args.second)):
        metadata = json.loads(path.read_text()).get("__stein_array_archive__")
        if metadata:
            record["array_archive_sha256"] = metadata["sha256"]
    report["reproduction_pass"] = report["pass"]
    if args.oracle_four:
        content = args.oracle_four.read_bytes()
        oracle = json.loads(content)
        report["oracle_four"] = {"path": str(args.oracle_four.resolve()),
            "sha256": hashlib.sha256(content).hexdigest(),
            "runs": [compare_fourth(run, oracle, tolerance=args.tolerance) for run in runs]}
        report["pass"] = report["pass"] and all(item["pass"] for item in report["oracle_four"]["runs"])
    encoded = json.dumps(report, indent=2, allow_nan=False)
    if args.out:
        with args.out.open("x") as output:
            output.write(encoded + "\n")
    print(encoded)


if __name__ == "__main__":
    main()
