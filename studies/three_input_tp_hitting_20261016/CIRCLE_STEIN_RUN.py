"""Reproducible bounded runs of the direct population-only solver."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import platform
import resource
import sys
import time

import numpy as np
import scipy

from CIRCLE_STEIN_CORE import solve
from CIRCLE_STEIN_RULES import design, tensor_rule
from CIRCLE_STEIN_IO import pack_arrays
from CIRCLE_STEIN_SCREEN import screen


CASES = {"mixed": ([0., 2., 4.2], [1., -1., 1.]),
         "equal": ([0., 2., 4.2], [1., 1., 1.]),
         "near": ([0., 3.2, 6.2], [1., -1., 1.])}


def convert(value):
    if isinstance(value, np.ndarray):
        return convert(value.tolist())
    if isinstance(value, dict):
        return {str(k): convert(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [convert(v) for v in value]
    if isinstance(value, np.generic):
        return convert(value.item())
    if isinstance(value, float) and not math.isfinite(value):
        return str(value)
    return value


def compare(reference, result):
    """Separate accuracy on checked entries from coverage of a requested run.

    Each reference may stop at a different time. Its required comparison
    horizon is min(requested run horizon, available reference horizon), and
    those limits are exposed explicitly. A truncated run can pass its checked
    prefix while failing reference_validation_pass. An empty comparison never
    passes. A full reference pass still claims nothing beyond reference limits.
    """
    checks = {}
    requested = int(result.get("steps_requested", result.get("completed_steps", -1)))
    completed = int(result.get("completed_steps", -1))
    predicted = np.asarray(result.get("predictions", []), dtype=float).reshape(-1, 3)
    ref_prediction = np.asarray(reference.get("predictions", []), dtype=float).reshape(-1, 3)
    prediction_required = min(requested, len(ref_prediction)-1)
    count = min(len(predicted), max(0, prediction_required+1))
    error = np.abs(predicted[:count] - ref_prediction[:count])
    relative = error / np.maximum(1e-12, np.abs(ref_prediction[:count]))
    checks["prediction"] = {"through_step": count-1,
                            "reference_through_step": len(ref_prediction)-1,
                            "required_through_step": prediction_required,
                            "max_absolute_error": float(error.max()) if count else None,
                            "max_relative_error": float(relative.max()) if count else None,
                            "coverage_pass": bool(prediction_required >= 0 and count == prediction_required+1),
                            "pass": bool(count and np.all(error <= 1e-4) and np.all(relative <= 1e-4))}

    def square(value):
        array = np.asarray(value, dtype=float)
        return array.reshape(0, 0) if not array.size else array

    for population in ("lower", "upper"):
        exact = square(reference.get(population + "_gram", []))
        actual = square(result.get("geometry", {}).get(population, {}).get("gram", []))
        block = 12 if population == "lower" else 10
        available = min(int(reference.get("geometry_steps", (len(exact)-1)//block-1)),
                        (len(exact)-1)//block-1)
        required = min(requested, available)
        required_size = 1 + block*(required+1) if required >= 0 else 0
        size = min(required_size, len(actual))
        exact, actual = exact[:size, :size], actual[:size, :size]
        scale = np.sqrt(1 + np.diag(exact))
        normalized = (np.abs(actual - exact) / scale[:, None]) / scale[None, :]
        checks[population + "_physical"] = {
            "entries_per_side": size,
            "through_step": max(-1, (size-1)//block-1),
            "reference_through_step": available,
            "required_through_step": required,
            "max_normalized_error": float(normalized.max()) if size else None,
            "max_diagonal_normalized_error": float(np.diag(normalized).max()) if size else None,
            "coverage_pass": bool(required >= 0 and size == required_size),
            "pass": bool(size and np.all(normalized <= 1e-4))}
    for orientation in ("forward", "reverse"):
        exact = square(reference.get(orientation + "_source_gram", []))
        actual = square(result.get("source_grams", {}).get(orientation, []))
        available = len(exact)//3-1
        required = min(requested, available)
        required_size = 3*(required+1) if required >= 0 else 0
        size = min(required_size, len(actual))
        exact, actual = exact[:size, :size], actual[:size, :size]
        scale = np.sqrt(1 + np.diag(exact))
        error = (np.abs(actual - exact) / scale[:, None]) / scale[None, :]
        checks[orientation + "_source"] = {"through_step": size//3-1,
                                           "entries_per_side": size,
                                           "reference_through_step": available,
                                           "required_through_step": required,
                                           "max_normalized_error": float(error.max()) if size else None,
                                           "coverage_pass": bool(required >= 0 and size == required_size),
                                           "pass": bool(size and np.all(error <= 1e-4))}
    for orientation, population, block in (("forward", "upper", 10), ("reverse", "lower", 12)):
        name = orientation + "_source_" + population + "_cross"
        reference_present = name in reference
        actual_source_cross = result.get("source_cross", {}).get(orientation, {})
        actual_present = "source_response" in actual_source_cross
        exact = square(reference.get(name, []))
        actual = square(actual_source_cross.get("source_response", []))
        exact_source = square(reference.get(orientation + "_source_gram", []))
        exact_physical = square(reference.get(population + "_gram", []))
        source_available = len(exact_source)//3-1
        physical_available = min(int(reference.get("geometry_steps", (len(exact_physical)-1)//block-1)),
                                 (len(exact_physical)-1)//block-1)
        source_required = min(requested, source_available)
        physical_required = min(requested, physical_available)
        required_rows = 3*(source_required+1) if source_required >= 0 else 0
        required_columns = 1+block*(physical_required+1) if physical_required >= 0 else 0
        rows = min(required_rows, exact.shape[0], actual.shape[0])
        columns = min(required_columns, exact.shape[1], actual.shape[1])
        source_scale = np.sqrt(1 + np.diag(exact_source)[:rows])
        physical_scale = np.sqrt(1 + np.diag(exact_physical)[:columns])
        normalized = (np.abs(actual[:rows, :columns] - exact[:rows, :columns])
                      / source_scale[:, None]) / physical_scale[None, :]
        checks[name] = {
            "available": bool(reference_present and actual_present),
            "reference_available": reference_present, "computed_available": actual_present,
            "source_rows_checked": rows, "physical_columns_checked": columns,
            "source_through_step": rows//3-1,
            "physical_through_step": max(-1, (columns-1)//block-1),
            "reference_source_through_step": source_available,
            "reference_physical_through_step": physical_available,
            "required_source_through_step": source_required,
            "required_physical_through_step": physical_required,
            "max_normalized_error": float(normalized.max()) if rows and columns else None,
            "coverage_pass": bool(reference_present and actual_present
                                  and source_required >= 0 and physical_required >= 0
                                  and rows == required_rows and columns == required_columns),
            "pass": bool(rows and columns and np.all(normalized <= 1e-4))}
    entry_checks = list(checks.values())
    checks["all_checked_entries_pass"] = all(item["pass"] for item in entry_checks)
    checks["reference_coverage_complete"] = all(item["coverage_pass"] for item in entry_checks)
    checks["requested_steps"] = requested
    checks["completed_steps"] = completed
    checks["requested_horizon_completed"] = bool(requested >= 0 and completed >= requested)
    checks["numerical_failure_absent"] = not bool(result.get("failure") or result.get("output_failure"))
    checks["reference_validation_pass"] = bool(
        checks["all_checked_entries_pass"] and checks["reference_coverage_complete"]
        and checks["requested_horizon_completed"] and checks["numerical_failure_absent"])
    return checks


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", choices=CASES, default="mixed")
    parser.add_argument("--h", type=float, default=.1)
    parser.add_argument("--steps", type=int, default=4)
    parser.add_argument("--power", type=int, default=14)
    parser.add_argument("--seed", type=int, default=20261020)
    parser.add_argument("--rule", choices=("gaussian", "shell", "root_tensor", "exact_two"), default="gaussian")
    parser.add_argument("--exponents", default="0,4,16")
    parser.add_argument("--extra-block", action="store_true")
    parser.add_argument("--root-order", type=int, default=8)
    parser.add_argument("--standardize-rest", action="store_true")
    parser.add_argument("--conditional-newest", action="store_true")
    parser.add_argument("--calibrate-root", action="store_true",
                        help="Positive Hermite cubature calibration: lower initial 2D degree 4, upper initial 3D degree 6.")
    parser.add_argument("--seconds", type=float, default=120.)
    parser.add_argument("--oracle", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise ValueError("Refusing to overwrite a previous run")
    if not math.isfinite(args.seconds) or args.seconds <= 0:
        raise ValueError("seconds must be positive")
    if args.steps < 0 or args.power < 3:
        raise ValueError("invalid horizon or integration budget")
    args.out.mkdir(parents=True)
    source_dir = Path(__file__).resolve().parent
    hashes = {}
    source_names = [Path(__file__).name, "CIRCLE_STEIN_CORE.py", "CIRCLE_STEIN_RULES.py", "CIRCLE_STEIN_IO.py",
                    "CIRCLE_STEIN_REPLAY.py", "CIRCLE_STEIN_TAIL_CERT.py", "CIRCLE_STEIN_POINT_CERT.py",
                    "CIRCLE_STEIN_SCREEN.py"]
    if args.calibrate_root:
        source_names.append("CIRCLE_STEIN_CALIBRATE.py")
    for name in source_names:
        content = (source_dir / name).read_bytes()
        hashes[name] = hashlib.sha256(content).hexdigest()
        (args.out / name).write_bytes(content)
    angles, labels = CASES[args.case]
    metadata = {"command": sys.argv, "python": sys.version, "numpy": np.__version__,
                "scipy": scipy.__version__, "platform": platform.platform(),
                "source_hashes": hashes, "configuration": convert(vars(args)),
                "qualification": "Approximate integration of population TP Euler; no finite network."}
    metadata["configuration"] = {key: str(value) if isinstance(value, Path) else value
                                 for key, value in vars(args).items()}
    (args.out / "metadata.json").write_text(json.dumps(metadata, indent=2))
    resource.setrlimit(resource.RLIMIT_CPU, (math.ceil(args.seconds), math.ceil(args.seconds)+3))
    resource.setrlimit(resource.RLIMIT_AS, (8 * 1024**3, 8 * 1024**3))
    cpu_start, wall_start = time.process_time(), time.monotonic()
    result = None
    try:
        if args.rule == "exact_two":
            if args.steps != 2:
                raise ValueError("degree-exact fixture is only for two steps")
            lower_nodes, lower_weights = tensor_rule([10, 10, 4, 4, 4, 2, 2, 2])
            upper_nodes, upper_weights = tensor_rule([7, 7, 7, 3, 3, 3])
            rule_metadata = {"kind": "degree_exact_through_physical_two",
                             "lower_orders": [10,10,4,4,4,2,2,2], "upper_orders": [7,7,7,3,3,3],
                             "counts": [len(lower_nodes), len(upper_nodes)]}
        else:
            estimated = 2**args.power * (40*args.steps + 100) * 8
            if estimated > 6 * 1024**3:
                raise MemoryError("conservative preallocation memory gate")
            options = dict(kind=args.rule, exponents=tuple(map(int,args.exponents.split(","))),
                           extra_block=args.extra_block, root_order=args.root_order,
                           standardize_rest=args.standardize_rest)
            lower_nodes, lower_weights, lm = design(args.power, 2 + 3*args.steps,
                                                    args.seed, 2, **options)
            upper_nodes, upper_weights, um = design(args.power, 3*max(1,args.steps),
                                                    args.seed+100003, 3, **options)
            rule_metadata = {"lower": lm, "upper": um}
        if args.calibrate_root:
            from CIRCLE_STEIN_CALIBRATE import calibrate, CalibrationError
            rule_metadata["root_calibration"] = {
                "kind": "deterministic_positive_Hermite_cubature_calibration",
                "unbiased_importance_estimator": False}
            try:
                lower_weights, lower_calibration = calibrate(lower_nodes, lower_weights, (0, 1), 4)
                rule_metadata["root_calibration"]["lower"] = lower_calibration
                upper_weights, upper_calibration = calibrate(upper_nodes, upper_weights, (0, 1, 2), 6)
                rule_metadata["root_calibration"]["upper"] = upper_calibration
            except CalibrationError as error:
                rule_metadata["root_calibration"]["failure"] = {
                    "message": str(error), "diagnostics": error.diagnostics}
                (args.out / "rules.json").write_text(json.dumps(convert(rule_metadata), indent=2, allow_nan=False))
                raise
        (args.out / "rules.json").write_text(json.dumps(convert(rule_metadata), indent=2, allow_nan=False))
        with (args.out / "events.jsonl").open("w") as events:
            def callback(event, result):
                events.write(json.dumps(convert(event), allow_nan=False) + "\n")
                events.flush()
                if event["kind"] in ("step", "error"):
                    record = event["record"]
                    print(json.dumps({"event": event["kind"], "step": event["step"],
                                      "loss": record.get("loss"), "failure": record.get("failure")}), flush=True)
            result = solve(angles, labels, args.h, args.steps, lower_nodes, lower_weights,
                           upper_nodes, upper_weights, callback=callback, keep_state=False,
                           time_limit=max(1., args.seconds - (time.monotonic()-wall_start)),
                           conditional_newest=args.conditional_newest)
        if args.oracle:
            reference = json.loads(args.oracle.read_text())
            oracle_hashes = {args.oracle.name: hashlib.sha256(args.oracle.read_bytes()).hexdigest()}
            if "array_shapes" in reference:
                geometry_path = args.oracle.parent / "geometry.npz"
                oracle_hashes[geometry_path.name] = hashlib.sha256(geometry_path.read_bytes()).hexdigest()
                with np.load(geometry_path) as arrays:
                    reference.update({key: arrays[key] for key in arrays.files})
            if reference["angles"] != angles or reference["labels"] != labels or reference["h"] != args.h:
                raise ValueError("Oracle model mismatch")
            result["oracle_comparison"] = compare(reference, result)
            result["oracle_sha256"] = oracle_hashes[args.oracle.name]
            result["oracle_files_sha256"] = oracle_hashes
        result.update(core_and_setup_cpu_seconds=time.process_time()-cpu_start,
                      core_and_setup_wall_seconds=time.monotonic()-wall_start,
                      peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                      integration_rule=rule_metadata, source_hashes=hashes)
        result["tail_screen"] = screen(result)
        result["scientific_evidence_validated"] = False
        manifest = pack_arrays(result, args.out / "result.json")
        manifest.update(cpu_seconds=time.process_time()-cpu_start,
                        total_wall_seconds=time.monotonic()-wall_start,
                        peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                        timing_scope="setup, core, tail screening and NPZ writing; cost.json includes final JSON serialization")
        with (args.out / "result.json").open("x") as output:
            json.dump(manifest, output, indent=2, allow_nan=False)
        cost = {"cpu_seconds": time.process_time()-cpu_start,
                "total_wall_seconds": time.monotonic()-wall_start,
                "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                "core_and_setup_cpu_seconds": result["core_and_setup_cpu_seconds"],
                "archive_bytes": (args.out / "arrays.npz").stat().st_size,
                "manifest_bytes": (args.out / "result.json").stat().st_size,
                "timing_scope": "setup, solver, validation and all result serialization; excludes interpreter imports and this tiny cost record"}
        with (args.out / "cost.json").open("x") as output:
            json.dump(cost, output, indent=2, allow_nan=False)
        print(json.dumps({"completed_steps": result["completed_steps"],
                          "cpu_seconds": cost["cpu_seconds"], "peak_rss_kib": cost["peak_rss_kib"],
                          "oracle_comparison": result.get("oracle_comparison"),
                          "tail_screen_status": result["tail_screen"]["status"],
                          "stop_reason": result["stop_reason"]}, sort_keys=True), flush=True)
    except (Exception, MemoryError) as error:
        failure = {"failure": type(error).__name__ + ": " + str(error),
                   "diagnostics": convert(getattr(error, "diagnostics", {})),
                   "cpu_seconds": time.process_time()-cpu_start,
                   "wall_seconds": time.monotonic()-wall_start,
                   "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
        (args.out / "failure.json").write_text(json.dumps(failure, indent=2, allow_nan=False))
        print(json.dumps(failure), flush=True)
        raise


if __name__ == "__main__":
    main()
