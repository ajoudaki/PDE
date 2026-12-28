"""Compare the study's simultaneous updates against the maintained finite network."""

import hashlib
import json
import sys
from pathlib import Path

import numpy as np

STUDY = Path(__file__).resolve().parent
ROOT = STUDY.parents[1]
sys.path.insert(0, str(ROOT / "code"))

from dtdl import Parameters, forward, gd_step, initialize
from experiment import advance, records


INPUTS = np.array([[1.0, 0.0, 0.6], [0.0, 1.0, 0.8]])
LABELS = np.array([3.0, 4.0, -5.0])
# dtdl divides the first preactivation by sqrt(input dimension).
REFERENCE_INPUTS = np.sqrt(INPUTS.shape[0]) * INPUTS


def check_run(width, seed, physical_step, steps):
    gaussian = initialize(width, depth=2, input_dimension=2, seed=seed)
    reference = Parameters(gaussian.weights, np.zeros(width))
    first, middle = (weight.copy() for weight in reference.weights)
    readout = reference.readout.copy()
    errors = []
    for iteration in range(1, steps + 1):
        reference = gd_step(reference, REFERENCE_INPUTS, LABELS, eta=physical_step)
        first, middle, readout = advance(first, middle, readout, 2 * physical_step / LABELS.size)
        prediction = readout @ np.tanh(middle @ np.tanh(first @ INPUTS)) / width
        reference_prediction = forward(reference, REFERENCE_INPUTS).output
        values = (first, middle, readout, prediction)
        references = (*reference.weights, reference.readout, reference_prediction)
        for value, other in zip(values, references):
            if value.shape != other.shape or value.dtype != np.float64:
                raise ValueError(f"Unexpected shape or dtype at step {iteration}")
        errors.append({
            name: float(np.max(np.abs(value - other)))
            for name, value, other in zip(("A", "W", "w", "F"), values, references)
        })
    return {
        "width": width, "seed": seed, "h": physical_step, "steps": steps,
        "max_abs_error_each_step": errors,
        "max_abs_error": {name: max(step[name] for step in errors) for name in errors[0]},
    }


def check_record(mode):
    width, seed, physical_step, steps = 13, 47, 0.9, 6
    study = records(width, seed, 2 * physical_step / LABELS.size, steps, mode, detailed=True)
    rng = np.random.default_rng(np.random.SeedSequence([width, seed]))
    initial = (rng.standard_normal((width, 2)), rng.standard_normal((width, width)) / np.sqrt(width))
    current = Parameters(initial, np.zeros(width))
    errors = []
    for iteration, node in enumerate(study["nodes"]):
        prediction = forward(current, REFERENCE_INPUTS).output
        errors.append(float(np.max(np.abs(prediction - node["F"]))))
        if iteration < steps:
            updated = gd_step(current, REFERENCE_INPUTS, LABELS, eta=physical_step)
            first = updated.weights[0] if mode in ("A", "all") else current.weights[0]
            middle = updated.weights[1] if mode in ("W", "all") else current.weights[1]
            current = Parameters((first, middle), updated.readout)
    if len(errors) != steps + 1:
        raise ValueError("Production trajectory did not contain the expected number of nodes.")
    return {
        "mode": mode, "width": width, "seed": seed, "h": physical_step, "steps": steps,
        "max_abs_prediction_error_each_node": errors, "max_abs_prediction_error": max(errors),
    }


def main():
    runs = [check_run(width, seed, h, steps=6) for width, seed, h in
            ((7, 2026, 0.75), (7, 2026, 3.0), (13, 742, 0.75), (13, 742, 3.0))]
    production = [check_record(mode) for mode in ("all", "frozen", "A", "W")]
    tolerance = 1e-10
    passed = all(
        np.isfinite(value) and value <= tolerance
        for run in runs for step in run["max_abs_error_each_step"] for value in step.values()
    ) and all(value <= tolerance for run in production for value in run["max_abs_prediction_error_each_node"])
    record = {
        "reference": "dtdl.gd_step on sqrt(2) times the study inputs, default mobilities",
        "initialization": "dtdl.initialize Gaussian weights, zero readout",
        "precision": "float64", "numpy_version": np.__version__,
        "source_sha256": {
            str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in (STUDY / "experiment.py", Path(__file__).resolve(),
                         ROOT / "code/dtdl/finite_network.py")
        },
        "runs": runs, "production_records": production,
        "absolute_tolerance": tolerance, "passed": bool(passed),
    }
    directory = ROOT / "data" / "generated" / STUDY.name / "oracle"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "updates.json").write_text(json.dumps(record, indent=2, allow_nan=False) + "\n")
    for run in runs:
        print(f"n={run['width']} seed={run['seed']} h={run['h']}  {run['max_abs_error']}")
    for run in production:
        print(f"records mode={run['mode']}  F={run['max_abs_prediction_error']:.3g}")
    if not passed:
        raise SystemExit("Dense updates disagree with maintained finite-network GD.")


if __name__ == "__main__":
    main()
