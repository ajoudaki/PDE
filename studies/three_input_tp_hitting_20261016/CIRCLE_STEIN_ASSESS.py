"""Reassess saved campaign outputs; never executes a population trajectory."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from CIRCLE_STEIN_IO import load
from CIRCLE_STEIN_RUN import compare, convert
from CIRCLE_STEIN_REPRO import compare_runs, compare_fourth


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise ValueError("Refusing to overwrite an assessment")
    references = {}
    reference_hashes = {}
    for case in ("mixed", "near", "equal"):
        directory = args.data / ("stein_oracle_two_equal" if case == "equal"
                                  else "stein_oracle_three_" + case)
        reference = json.loads((directory / "result.json").read_text())
        with np.load(directory / "geometry.npz", allow_pickle=False) as arrays:
            reference.update({key: arrays[key] for key in arrays.files})
        references[case] = reference
        reference_hashes[case] = {name: hashlib.sha256((directory / name).read_bytes()).hexdigest()
                                 for name in ("result.json", "geometry.npz")}
    report = {"kind": "saved_run_accuracy_and_cost_assessment", "runs": [],
              "qualification": "Oracle limits and numerical reproduction are separate; no tail certificate.",
              "source_sha256": {name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                                for name in (Path(__file__).name, "CIRCLE_STEIN_IO.py", "CIRCLE_STEIN_RUN.py", "CIRCLE_STEIN_REPRO.py")},
              "reference_sha256": reference_hashes}
    for directory in sorted(args.data.glob("stein_*")):
        if not directory.is_dir():
            continue
        result_path = directory / "result.json"
        failure_path = directory / "failure.json"
        record = {"run": directory.name}
        if not result_path.exists():
            if failure_path.exists():
                failure = json.loads(failure_path.read_text())
                record.update(status="failed", failure=failure["failure"],
                              cpu_seconds=failure.get("cpu_seconds"),
                              peak_rss_kib=failure.get("peak_rss_kib"))
                report["runs"].append(record)
            elif (directory / "metadata.json").exists() or (directory / "events.jsonl").exists():
                record.update(status="incomplete_without_result", qualification="Cannot infer success or runtime from an incomplete log.")
                report["runs"].append(record)
            continue
        result = load(result_path)
        record.update(result_sha256=hashlib.sha256(result_path.read_bytes()).hexdigest(),
                      cpu_seconds=result.get("cpu_seconds"),
                      peak_rss_kib=result.get("peak_rss_kib"))
        if (directory / "cost.json").exists():
            cost = json.loads((directory / "cost.json").read_text())
            record.update(cpu_seconds=cost["cpu_seconds"], peak_rss_kib=cost["peak_rss_kib"],
                          cost_scope=cost["timing_scope"],
                          cost_sha256=hashlib.sha256((directory / "cost.json").read_bytes()).hexdigest())
        if result.get("kind") == "literal_Wick_canonical_response_geometry":
            record.update(status="oracle", complete=result["complete"],
                          physical_through=result["geometry_steps"], source_through=result["max_steps"])
            report["runs"].append(record)
            continue
        record.update(status=result["stop_reason"], steps=result["completed_steps"],
                      integration_counts=result["integration_counts"],
                      cost_scope=record.get("cost_scope", result.get("timing_scope", "setup and core; excludes final JSON serialization")))
        record["source_receiver_errors"] = {
            key: value["max_normalized_receiver_rule_error"]
            for key, value in result["source_integration_diagnostics"].items()}
        if "performance_only" in directory.name:
            record["accuracy_validated"] = False
            record["qualification"] = "Performance only; no later prediction or fitting claim."
            report["runs"].append(record)
            continue
        case = "equal" if result["labels"] == [1., 1., 1.] else (
            "near" if result["angles"][1] == 3.2 else "mixed")
        reference = references[case]
        if any(result[key] != reference[key] for key in ("angles", "labels", "h")):
            record["oracle_comparison"] = {"reference_validation_pass": False, "reason": "No matching model and step-size oracle."}
            report["runs"].append(record)
            continue
        # Exact-two fixtures intentionally validate only their requested prefix.
        checks = compare(reference, result)
        record.update(case=case, oracle_comparison=checks)
        if result["completed_steps"] >= 4 and case != "equal":
            fourth = json.loads((args.data / ("wick_hermite_step4_" + case) / "result.json").read_text())
            record["fourth_prediction_oracle"] = compare_fourth(result, fourth)
        report["runs"].append(record)
    pairs = [
        ("mixed_rest_refinement", "stein_root8_18_std_mixed", "stein_root8_20_std_mixed", 4),
        ("mixed_scramble", "stein_root8_18_std_mixed", "stein_root8_18_std_mixed_seed2", 4),
        ("near_rest_and_scramble_refinement", "stein_root8_18_std_near_six", "stein_root8_20_std_near_six_seed2", 6),
        ("near_root_and_scramble_refinement", "stein_root8_18_std_near_six", "stein_root6_18_std_near_six_seed2", 6)]
    report["reproduction"] = {}
    for name, first, second, horizon in pairs:
        report["reproduction"][name] = compare_runs(load(args.data / first / "result.json"),
                                                    load(args.data / second / "result.json"), through=horizon)
    report["recorded_invocations"] = len(report["runs"])
    report["recorded_cpu_seconds"] = sum(item.get("cpu_seconds") or 0 for item in report["runs"])
    report["cpu_qualification"] = "Earlier inline-JSON runs exclude final serialization; not a complete end-to-end total."
    args.out.write_text(json.dumps(convert(report), indent=2, allow_nan=False) + "\n")
    print(json.dumps({"recorded_invocations": report["recorded_invocations"],
                      "recorded_cpu_seconds": report["recorded_cpu_seconds"],
                      "assessment": str(args.out)}, sort_keys=True))


if __name__ == "__main__":
    main()
