"""Gaussian polynomial norm lower bounds from verified off-rule point values.

Uses the frozen lower response recipe, outward Decimal arithmetic, and the
Gaussian polynomial evaluation-kernel upper bound. No Gaussian integration or
response polynomial expansion is needed. A point can reject an underestimated
norm, but absence of rejection cannot establish accuracy. The coefficients
are frozen numerical ones, not certified exact-population coefficients.
"""

import argparse
from decimal import Decimal, localcontext
import hashlib
import json
import math
from pathlib import Path
import time

import numpy as np

from CIRCLE_STEIN_IO import load
from CIRCLE_STEIN_REPLAY import freeze
from CIRCLE_STEIN_TAIL_CERT import Interval


def rho_choice(degree, dimension, radius_squared):
    """Approximate the unique optimum; every returned 0<rho<1 is valid."""
    lo, hi = 1e-15, 1-1e-15
    for _ in range(70):
        rho = (lo + hi) / 2
        value = dimension*rho*rho/(1-rho*rho) + radius_squared*rho/(1+rho)**2
        if value < degree:
            lo = rho
        else:
            hi = rho
    return (lo+hi)/2


def lower_at(tape, point):
    """Scalar outward-interval evaluation of all lower physical fields."""
    K = tape["completed_steps"]
    inputs = np.column_stack((np.cos(tape["angles"]), np.sin(tape["angles"])))
    C = inputs @ inputs.T
    sqrt3, tau = math.sqrt(3.), Interval(tape["tau"])
    two_over_sqrt3 = Interval(2 / sqrt3)
    nodes = [Interval(value) for value in point]
    if len(nodes) != 2 + tape["steps"][-1]["reverse_factor"].shape[0]:
        raise ValueError("Wrong lower Gaussian point dimension")
    Z = [sum(nodes[j] * inputs[a, j] for j in range(2)) for a in range(3)]
    D = [Interval(0) for _ in range(3)]
    basis, H_history, fields = [], [], []
    for t, entry in enumerate(tape["steps"]):
        if t:
            residual = tape["steps"][t-1]["residual"]
            Z = [Z[a] - tau * sum(D[j] * residual[j] * C[j, a] for j in range(3)) for a in range(3)]
        H = [value * value / sqrt3 for value in Z]
        R, info = entry["forward_factor"], entry["forward_qr"]
        if "exact_time_alias" not in info:
            for a, column in enumerate(info["columns"]):
                if "exact_alias" in column or column.get("exact_zero"):
                    raise ValueError("This scalar verifier only handles full new producer blocks")
                pivot = len(basis)
                if not R[pivot, a] > 0:
                    raise ValueError("Unresolved QR pivot")
                basis.append((H[a] - sum(basis[j] * R[j, a] for j in range(pivot))) / R[pivot, a])
        elif not (t == 1 and info["exact_time_alias"] == 0):
            raise ValueError("Unverified forward time alias")
        if len(basis) != R.shape[0]:
            raise ValueError("Inconsistent frozen basis rank")
        T = [sum(nodes[2+j] * entry["reverse_factor"][j, a]
                 for j in range(entry["reverse_factor"].shape[0])) for a in range(3)]
        B = [T[a] + sum(basis[j] * entry["stein_reverse"][j, a] for j in range(len(basis))) for a in range(3)]
        if t > 1:
            B = [B[a] - tau * sum(H_history[s][b] * tape["steps"][s]["residual"][b]
                                  * entry["reverse_history"][3*(s-1)+b, a]
                                  for s in range(1, t) for b in range(3)) for a in range(3)]
        D = [two_over_sqrt3 * Z[a] * B[a] for a in range(3)]
        H_history.append(H)
        fields.append({"Z1": Z, "H1": H, "B": B, "D1": D})
    return fields


def point_certificate(run, radii=(8, 12, 16, 24, 32, 48), *, precision=100, tolerance=1e-4):
    if (isinstance(precision, bool) or int(precision) != precision or precision < 40
            or not math.isfinite(tolerance) or not 0 < tolerance < 1):
        raise ValueError("Require integer precision>=40 and finite 0<tolerance<1")
    if not radii or any(not math.isfinite(float(r)) or r < 0 for r in radii):
        raise ValueError("Supply finite nonnegative probe radii")
    start = time.process_time()
    tape = freeze(run)
    labels = [tuple(item) for item in run["geometry"]["lower"]["labels"]]
    index = {label: j for j, label in enumerate(labels)}
    gram = np.asarray(run["geometry"]["lower"]["gram"])
    dimension = 2 + tape["steps"][-1]["reverse_factor"].shape[0]
    rows = []
    with localcontext() as context:
        context.prec = precision
        context.Emax, context.Emin = 999999999, -999999999
        for radius in radii:
            point = [float(radius), 0.] + [0.]*(dimension-2)
            try:
                fields = lower_at(tape, point)
            except ArithmeticError as error:
                rows.append({"radius": radius, "failure": str(error)})
                continue
            radius2 = Interval(float(radius)) * float(radius)
            for t in range(1, tape["completed_steps"]+1):
                degree = 3**(t-1)
                for field, multiplier in (("Z1", 1), ("H1", 2), ("B", 2), ("D1", 3)):
                    D = degree * multiplier
                    # All coordinates remain included even when evaluated at
                    # zero. Using the final dimension is conservative.
                    rho = Interval(rho_choice(D, dimension, float(radius)**2))
                    log_kernel = (-D*rho.log() - (Interval(dimension)/2)*(1-rho*rho).log()
                                  + rho/(1+rho)*radius2)
                    for a, value in enumerate(fields[t][field]):
                        minimum = value.min_abs()
                        reported = float(gram[index[field, t, a], index[field, t, a]])
                        if not math.isfinite(reported) or reported < 0:
                            raise ValueError("Invalid reported Gaussian norm")
                        row = {"radius": radius, "step": t, "field": field, "sample": a,
                               "degree_bound": str(D), "dimension_bound": dimension,
                               "reported_squared_norm": reported,
                               "point_value_interval_excludes_zero": bool(minimum > 0),
                               "contradiction": False}
                        if minimum > 0:
                            log_lower = 2*Interval(minimum).log() - log_kernel
                            threshold = (Interval(reported) + tolerance)/(1-Interval(tolerance))
                            row.update(log10_norm_lower_bound=str((log_lower / Interval(10).log()).lo),
                                       contradiction=bool(log_lower.lo > threshold.log().hi))
                        rows.append(row)
    rejected = [row for row in rows if row.get("contradiction")]
    return {"kind": "outward_decimal_frozen_point_norm_lower_certificate",
            "scope": "Real-arithmetic frozen numerical response recipe, not exact population trajectory",
            "precision_digits": precision, "tolerance": tolerance,
            "legacy_history_coefficients": not tape["coefficient_bitwise_preserved"],
            "completed_steps": tape["completed_steps"], "radii": list(radii),
            "status": "REJECTED" if rejected else "NOT_REJECTED_NOT_CERTIFIED",
            "first_contradiction_step": min(row["step"] for row in rejected) if rejected else None,
            "rows": rows, "cpu_seconds": time.process_time()-start}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result", type=Path)
    parser.add_argument("--radii", type=float, nargs="+", default=[8,12,16,24,32,48])
    parser.add_argument("--precision", type=int, default=100)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    answer = point_certificate(load(args.result), args.radii, precision=args.precision)
    answer["source_result"] = str(args.result.resolve())
    answer["source_manifest_sha256"] = hashlib.sha256(args.result.read_bytes()).hexdigest()
    with args.out.open("x") as stream:
        json.dump(answer, stream, indent=2, allow_nan=False)
    print(json.dumps({key: answer[key] for key in ("status", "first_contradiction_step", "cpu_seconds")}))
