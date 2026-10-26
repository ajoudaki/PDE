"""Bounded deterministic audit on the three preregistered controls only."""
import hashlib
import importlib.util
import json
from pathlib import Path
import platform
import time

import numpy as np
import scipy

SOURCE = Path(__file__).with_name("CIRCLE_THREE_STEP.py")
spec = importlib.util.spec_from_file_location("third_step_candidate", SOURCE)
candidate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)
D = np.longdouble
CASES = [
    ("small_projective_gap_opposed", ["0", ".2", "3.2"], [1, 1, -1]),
    ("approximately_equispaced_mixed", ["0", "2.0", "4.2"], [1, -1, 1]),
    ("approximately_equispaced_equal", ["0", "2.0", "4.2"], [1, 1, 1]),
]


def gaussian_moment(power):
    value = 1
    for k in range(1, power, 2):
        value *= k
    return D(value)


def main():
    started = time.monotonic()
    report = {
        "status": "passed",
        "scope": "three predetermined controls, h=0.1, base and one order refinement",
        "candidate_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "helper_sha256": hashlib.sha256(SOURCE.with_name("CIRCLE_GRID_EXACT.py").read_bytes()).hexdigest(),
        "check_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
        "cases": [],
    }
    for name, theta, labels in CASES:
        entry = {"name": name, "theta": theta, "labels": labels}
        try:
            base = candidate.three_steps(theta, labels, h="0.1", extra_order=0)
            print(json.dumps({"event": "base_completed", "name": name,
                              "losses": candidate.serializable(base["losses"]),
                              "seconds": base["wall_seconds"]}), flush=True)
            refined = candidate.three_steps(theta, labels, h="0.1", extra_order=1)
            base_f = np.asarray(base["predictions"], dtype=D)
            refined_f = np.asarray(refined["predictions"], dtype=D)
            error = float(abs(base_f - refined_f).max())
            loss_error = float(abs(np.asarray(base["losses"], dtype=D)
                                   - np.asarray(refined["losses"], dtype=D)).max())
            assert error < 1e-8 * (1 + float(abs(refined_f).max()))
            assert base["lower_nodes"] == 19**2 * 7**3
            assert base["upper_nodes"] == 9**3 * 3**3
            assert refined["lower_nodes"] == 20**2 * 8**3
            assert refined["upper_nodes"] == 10**3 * 4**3
            entry.update(status="passed", base=base, refined=refined,
                         prediction_max_abs_difference=error,
                         loss_max_abs_difference=loss_error)
        except candidate.NumericalGate as error:
            entry.update(status="inconclusive_numerical_gate", error=str(error))
            report["status"] = "inconclusive"
        report["cases"].append(entry)
    # Check boundary block degrees of the product rules themselves.
    lower_nodes, lower_weights = candidate.normal_rule([19, 19, 7, 7, 7])
    lower_value = candidate.weighted(lower_weights, lower_nodes[:, 0]**36 * lower_nodes[:, 2]**12)
    lower_exact = gaussian_moment(36) * gaussian_moment(12)
    upper_nodes, upper_weights = candidate.normal_rule([9, 9, 9, 3, 3, 3])
    upper_value = candidate.weighted(upper_weights, upper_nodes[:, 0]**16 * upper_nodes[:, 3]**4)
    upper_exact = gaussian_moment(16) * gaussian_moment(4)
    report["lower_boundary_moment_relative_error"] = float(abs(lower_value / lower_exact - 1))
    report["upper_boundary_moment_relative_error"] = float(abs(upper_value / upper_exact - 1))
    assert max(report["lower_boundary_moment_relative_error"],
               report["upper_boundary_moment_relative_error"]) < 5e-12
    report["seconds"] = time.monotonic() - started
    print(json.dumps(candidate.serializable(report)), flush=True)
    if report["status"] != "passed":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
