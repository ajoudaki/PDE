"""Summarize only the preregistered hard-tail causal experiments."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from CIRCLE_STEIN_IO import load


def summarize(directory, references):
    manifest = json.loads((directory / "manifest.json").read_text())
    config = manifest["config"]
    item = {"directory": str(directory), "case": config["case"], "h": config["h"],
            "count": config["count"], "proposal": config["proposal"],
            "status": manifest["status"], "cpu_seconds": manifest["cpu_seconds"],
            "peak_rss_kib": manifest["peak_rss_kib"],
            "manifest_sha256": hashlib.sha256((directory/"manifest.json").read_bytes()).hexdigest(),
            "source_hashes": manifest["source_hashes"],
            "screen": manifest["screen"], "startup_failure": manifest.get("failure"),
            "accepted_hit": False}
    if not (directory / "result.json").exists():
        return item
    result = load(directory / "result.json")
    records = [r for r in result["records"] if r.get("backward_completed")]
    fail_step = result["failure"]["step"] if result["failure"] else float("inf")
    contradiction = manifest["screen"].get("first_contradiction_step")
    before = min(fail_step, float("inf") if contradiction is None else contradiction)
    prefix = [r for r in records if r["step"] < before]
    best = min(prefix, key=lambda r: r["loss"]) if prefix else None
    item.update({"completed_steps": result["completed_steps"], "solver_failure": result["failure"],
                 "losses": [r["loss"] for r in records],
                 "minimum_raw_loss": min((r["loss"] for r in records), default=None),
                 "best_before_detected_failure": {key: best[key] for key in ("step", "loss", "prediction")} if best else None,
                 "raw_first_hit_0.5": next((r["step"] for r in records if r["loss"] <= .4999), None),
                 "raw_first_hit_0.2": next((r["step"] for r in records if r["loss"] <= .1999), None)})
    case = "grid_worst" if config["case"] == "worst" else config["case"]
    matching = [r for r in references["records"] if r["case"] == case and r["h"] == config["h"]]
    if matching:
        reference = matching[0]
        truth = np.asarray(reference["predictions"])
        actual = np.asarray(result["predictions"][:len(truth)])
        error = abs(actual-truth[:len(actual)])
        relative = error/np.maximum(1e-12, abs(truth[:len(actual)]))
        item["early_prediction_check"] = {
            "max_absolute_error": float(np.max(error)), "max_relative_error": float(np.max(relative)),
            "through_step": len(actual)-1,
            "pass": bool(len(actual) == len(truth) and np.all(error <= 1e-4) and np.all(relative <= 1e-4)),
            "per_step_absolute": np.max(error, axis=1).tolist(),
            "per_step_relative": np.max(relative, axis=1).tolist()}
    return item


def compare(first, second):
    """Common-prefix agreement is not acceptance of the remainder."""
    a, b = load(Path(first)/"result.json"), load(Path(second)/"result.json")
    through = min(a["completed_steps"], b["completed_steps"])
    answer = {"first": str(first), "second": str(second), "common_completed_through": through,
              "first_horizon_completed": a["completed_steps"] == a["steps_requested"],
              "second_horizon_completed": b["completed_steps"] == b["steps_requested"], "prefixes": []}
    for step in range(through+1):
        x, y = a["predictions"][:step+1], b["predictions"][:step+1]
        delta = np.abs(x-y)
        relative = delta/np.maximum(1e-12, np.maximum(abs(x), abs(y)))
        checks = {"prediction_absolute": float(np.max(delta)), "prediction_relative": float(np.max(relative))}
        for population, block in (("lower", 12), ("upper", 10)):
            size = 1+block*(step+1)
            u, v = a["geometry"][population]["gram"][:size, :size], b["geometry"][population]["gram"][:size, :size]
            scale = np.sqrt(1+np.maximum(np.diag(u), np.diag(v)))
            checks[population+"_physical"] = float(np.max((abs(u-v)/scale[:, None])/scale[None, :]))
        for orientation, population, block in (("forward", "upper", 10), ("reverse", "lower", 12)):
            size = 3*(step+1)
            u, v = a["source_grams"][orientation][:size, :size], b["source_grams"][orientation][:size, :size]
            scale = np.sqrt(1+np.maximum(np.diag(u), np.diag(v)))
            checks[orientation+"_source"] = float(np.max((abs(u-v)/scale[:, None])/scale[None, :]))
            columns = 1+block*(step+1)
            u = a["source_cross"][orientation]["source_response"][:size, :columns]
            v = b["source_cross"][orientation]["source_response"][:size, :columns]
            physical_scale = np.sqrt(1+np.maximum(np.diag(a["geometry"][population]["gram"])[:columns],
                                                 np.diag(b["geometry"][population]["gram"])[:columns]))
            checks[orientation+"_cross"] = float(np.max((abs(u-v)/scale[:, None])/physical_scale[None, :]))
        answer["prefixes"].append({"step": step, "checks": checks,
                                    "all_pass": all(value <= 1e-4 for value in checks.values())})
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    generated = root/"data/generated/three_input_tp_hitting_20261016"
    references = json.loads(Path(__file__).with_name("HARD_TAIL_REFERENCES.json").read_text())
    rows = [summarize(path, references) for path in sorted(generated.glob("hard_tail_20261018_*"))
            if path.is_dir() and (path/"manifest.json").exists()]
    selected = {}
    comparisons = []
    for case in ("worst", "clustered", "near"):
        candidates = [r for r in rows if r["case"] == case and "_pilot_" in r["directory"]
                      and r.get("best_before_detected_failure") is not None]
        if candidates:
            chosen = min(candidates, key=lambda r: (r["best_before_detected_failure"]["loss"], -r["h"]))
            selected[case] = {"h": chosen["h"], "directory": chosen["directory"],
                              "calibration_only": chosen["best_before_detected_failure"]}
        refined = [r for r in rows if r["case"] == case and "_refine_" in r["directory"]
                   and (Path(r["directory"])/"result.json").exists()]
        if len(refined) == 2:
            comparisons.append(compare(refined[0]["directory"], refined[1]["directory"]))
    answer = {"claim": "Numerical diagnostics only; no certified trajectory or accepted hit",
              "rows": rows, "selected_refinement": selected, "refinement_comparisons": comparisons,
              "total_cpu_seconds": sum(r["cpu_seconds"] for r in rows),
              "maximum_peak_rss_kib": max((r["peak_rss_kib"] for r in rows), default=0)}
    with args.out.open("x") as stream:
        json.dump(answer, stream, indent=2, allow_nan=False)
    print(json.dumps({"selected_refinement": selected, "runs": len(rows),
                      "total_cpu_seconds": answer["total_cpu_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
