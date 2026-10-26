"""Fail-closed post-solve tail screening; never a positive accuracy certificate."""

import time

from CIRCLE_STEIN_POINT_CERT import point_certificate
from CIRCLE_STEIN_TAIL_CERT import certify


def screen(result, *, point_horizon=8, precision=100):
    if isinstance(point_horizon, bool) or int(point_horizon) != point_horizon or point_horizon < 1:
        raise ValueError("point_horizon must be a positive integer")
    started = time.process_time()
    checks = []
    completed = int(result.get("completed_steps", -1))
    if completed < 1:
        return {"status": "NOT_CERTIFIED", "reason": "No positive completed step",
                "checks": [], "scientific_evidence_validated": False}
    for name, function, candidate in (
            ("highest_coefficient", certify, result),
            ("point_evaluation", point_certificate,
             dict(result, completed_steps=min(completed, point_horizon)))):
        try:
            answer = function(candidate, precision=precision)
            contradictions = [row for row in answer["rows"] if row.get("contradiction")]
            check = {"kind": name, "status": answer["status"], "scope": answer["scope"],
                     "through_step": answer["completed_steps"],
                     "first_contradiction_step": answer["first_contradiction_step"],
                     "contradiction_count": len(contradictions),
                     "legacy_history_coefficients": answer["legacy_history_coefficients"],
                     "cpu_seconds": answer["cpu_seconds"]}
            if contradictions:
                check["witness"] = min(contradictions, key=lambda row: row["step"])
            if any("failure" in row for row in answer["rows"]):
                check["incomplete_point_checks"] = True
            checks.append(check)
        except (ArithmeticError, ValueError, KeyError, IndexError, RuntimeError) as error:
            checks.append({"kind": name, "status": "INCONCLUSIVE",
                           "failure": type(error).__name__ + ": " + str(error)})
    rejected = [check for check in checks if check["status"] == "REJECTED"]
    return {"status": "REJECTED_FROZEN_GEOMETRY" if rejected else "NOT_CERTIFIED",
            "checks": checks, "precision_digits": precision,
            "first_contradiction_step": min(check["first_contradiction_step"] for check in rejected) if rejected else None,
            "scientific_evidence_validated": False,
            "qualification": "A rejection disproves integration consistency of the frozen recipe. Nonrejection does not certify any Gaussian integral or population trajectory.",
            "cpu_seconds": time.process_time()-started}
