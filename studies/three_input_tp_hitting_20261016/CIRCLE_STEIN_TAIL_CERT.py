"""Outward-rounded Hermite lower certificates for a frozen lower circuit.

No quadrature, trajectory, polynomial expansion, or neural network is run.
The saved floating coefficients define a real-arithmetic polynomial recipe.
The certificate concerns that recipe, not its unknown exact-population
counterpart. A contradiction rejects its reported Gaussian feature norm;
absence of a contradiction is never an accuracy certificate.

Decimal directed rounding encloses scalar QR solves. Common coefficient
scales are kept logarithmically, avoiding underflow at degree 3**99. The
factorial lower bound log(k!) >= k*log(k)-k+1 avoids special-function or
large-integer factorial computation. Decimal ln is correctly rounded to
nearest; its adjacent representable numbers enclose the exact logarithm.
"""

from __future__ import annotations

import argparse
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
import json
import math
from pathlib import Path
import time

import numpy as np

from CIRCLE_STEIN_IO import load
from CIRCLE_STEIN_REPLAY import freeze


class Interval:
    """Small directed-rounding interval implementation, at active precision."""

    def __init__(self, lo, hi=None):
        def exact(x):
            if isinstance(x, (float, np.floating)):
                return Decimal.from_float(float(x))
            return Decimal(x)
        self.lo, self.hi = exact(lo), exact(lo if hi is None else hi)
        if not self.lo.is_finite() or not self.hi.is_finite() or self.lo > self.hi:
            raise ValueError("Invalid finite interval")

    @staticmethod
    def cast(x):
        return x if isinstance(x, Interval) else Interval(x)

    def __add__(self, other):
        other = self.cast(other)
        with localcontext() as c:
            c.rounding = ROUND_FLOOR
            lo = self.lo + other.lo
            c.rounding = ROUND_CEILING
            hi = self.hi + other.hi
        return Interval(lo, hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(self.hi.copy_negate(), self.lo.copy_negate())

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        other = self.cast(other)
        with localcontext() as c:
            c.rounding = ROUND_FLOOR
            lo = min(a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi))
            c.rounding = ROUND_CEILING
            hi = max(a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi))
        return Interval(lo, hi)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.cast(other)
        if other.lo <= 0 <= other.hi:
            raise ArithmeticError("Interval denominator contains zero")
        with localcontext() as c:
            c.rounding = ROUND_FLOOR
            lo = min(a/b for a in (self.lo, self.hi) for b in (other.lo, other.hi))
            c.rounding = ROUND_CEILING
            hi = max(a/b for a in (self.lo, self.hi) for b in (other.lo, other.hi))
        return Interval(lo, hi)

    def log(self):
        if self.lo <= 0:
            raise ArithmeticError("Nonpositive logarithm interval")
        with localcontext() as c:
            lo = c.next_minus(c.ln(self.lo))
            hi = c.next_plus(c.ln(self.hi))
        return Interval(lo, hi)

    def min_abs(self):
        if self.lo <= 0 <= self.hi:
            return Decimal(0)
        return min(self.lo.copy_abs(), self.hi.copy_abs())

    def max_abs(self):
        return max(self.lo.copy_abs(), self.hi.copy_abs())


def triangular_row_solve(R, p):
    """q R = p for a frozen nonsingular 3x3 upper triangular matrix."""
    if np.shape(R) != (3, 3) or np.any(np.tril(R, -1) != 0):
        raise ValueError("Certificate requires a triangular three-direction block")
    q = []
    for j in range(3):
        if not R[j, j] > 0:
            raise ValueError("Unresolved or absent innovation pivot")
        q.append((p[j] - sum(q[i] * R[i, j] for i in range(j))) / R[j, j])
    return q


def certify(run, *, precision=100, tolerance=1e-4):
    """Probe the two independent initial coordinate directions separately."""
    if precision < 40 or not 0 < tolerance < 1:
        raise ValueError("Require precision>=40 and 0<tolerance<1")
    start = time.process_time()
    tape = freeze(run)
    K = tape["completed_steps"]
    inputs = np.column_stack((np.cos(tape["angles"]), np.sin(tape["angles"])))
    C = inputs @ inputs.T
    sqrt3 = math.sqrt(3.)
    labels = [tuple(label) for label in run["geometry"]["lower"]["labels"]]
    indices = {label: i for i, label in enumerate(labels)}
    gram = np.asarray(run["geometry"]["lower"]["gram"])
    rows = []
    with localcontext() as context:
        context.prec = precision
        # Intermediate normalized coefficients remain modest. Logarithmic
        # scales may themselves be enormous, but their decimal exponents are
        # only linear in K; no exp(scale) is ever evaluated.
        context.Emax = 999999999
        context.Emin = -999999999
        tau = Interval(tape["tau"])
        multiplier = tau * Interval(2 / sqrt3)
        for direction in (0, 1):
            c = [Interval(inputs[a, direction]) for a in range(3)]
            log_scale = Interval(0)
            degree = 1
            for t in range(1, K + 1):
                for a in range(3):
                    reported = float(gram[indices["H1", t, a], indices["H1", t, a]])
                    if not math.isfinite(reported) or reported < 0:
                        raise ValueError("Invalid reported feature norm")
                    minimum = c[a].min_abs()
                    item = {"step": t, "sample": a, "direction": direction,
                            "preactivation_degree_bound": str(degree),
                            "reported_feature_norm": reported,
                            "coefficient_interval_excludes_zero": bool(minimum > 0),
                            "contradiction": False}
                    if minimum > 0:
                        k = 2 * degree
                        log_factorial_lower = Interval(k) * Interval(k).log() - k + 1
                        log_bound = (log_factorial_lower - 2 * Interval(sqrt3).log()
                                     + 4 * (log_scale + Interval(minimum).log()))
                        # g>=L contradicts |Q-g|/(1+g)<=tol when
                        # L>(Q+tol)/(1-tol). All comparisons are outward.
                        threshold = (Interval(reported) + tolerance) / (1 - Interval(tolerance))
                        log_threshold = threshold.log()
                        item.update(log_lower_bound_natural=str(log_bound.lo),
                                    log10_lower_bound=str((log_bound / Interval(10).log()).lo),
                                    contradiction=bool(log_bound.lo > log_threshold.hi))
                    rows.append(item)
                if t == K:
                    break
                entry = tape["steps"][t]
                if t == 1:
                    R = tape["steps"][0]["forward_factor"]
                    J = entry["stein_reverse"]
                else:
                    factor = entry["forward_factor"]
                    old_rank = tape["steps"][t-1]["forward_factor"].shape[0]
                    R = factor[old_rank:]
                    J = entry["stein_reverse"][old_rank:]
                if np.shape(J) != (3, 3):
                    raise ValueError("Certificate requires three new producer directions")
                p = [value * value / sqrt3 for value in c]
                q = triangular_row_solve(R, p)
                b = [sum(q[j] * J[j, a] for j in range(3)) for a in range(3)]
                next_c = [-multiplier * sum(Interval(C[a, j]) * entry["residual"][j] * c[j] * b[j]
                                           for j in range(3)) for a in range(3)]
                scale = max(value.max_abs() for value in next_c)
                if scale == 0:
                    c, log_scale = next_c, Interval(0)
                else:
                    c = [value / scale for value in next_c]
                    log_scale = 3 * log_scale + Interval(scale).log()
                degree *= 3
    rejected = [row for row in rows if row["contradiction"]]
    return {"kind": "outward_decimal_frozen_lower_Hermite_certificate",
            "scope": "Real-arithmetic frozen floating-coefficient response recipe, not exact population trajectory",
            "precision_digits": precision, "tolerance": tolerance,
            "completed_steps": K, "legacy_history_coefficients": not tape["coefficient_bitwise_preserved"],
            "probe_directions": [[1, 0], [0, 1]],
            "status": "REJECTED" if rejected else "NOT_REJECTED_NOT_CERTIFIED",
            "first_contradiction_step": min(row["step"] for row in rejected) if rejected else None,
            "contradiction_count": len(rejected), "rows": rows,
            "cpu_seconds": time.process_time() - start}


def self_test():
    from fractions import Fraction
    # Exact rational checks exercise every directed arithmetic operation.
    count = 0
    with localcontext() as context:
        context.prec = 40
        for a, b in ((.1, .3), (-.3, .7), (1e-30, 9.1)):
            x, y = Interval(a), Interval(b)
            for got, expected in ((x+y, Fraction(a)+Fraction(b)),
                                  (x-y, Fraction(a)-Fraction(b)),
                                  (x*y, Fraction(a)*Fraction(b)),
                                  (x/y, Fraction(a)/Fraction(b))):
                assert Fraction(got.lo) <= expected <= Fraction(got.hi)
                count += 1
        # The multiplication must enter Interval BEFORE multiplying frozen
        # NumPy scalars; otherwise exact cancellations acquire false residue.
        a, b = np.float64(.1), np.float64(.3)
        exact_product = Fraction(float(a)) * Fraction(float(b))
        intended = Interval(exact_product.numerator) / exact_product.denominator
        corrected = Interval(a) * b - intended
        assert corrected.lo <= 0 <= corrected.hi
        leaked = Interval(a*b) - intended
        assert not leaked.lo <= 0 <= leaked.hi
        count += 2
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result", type=Path)
    parser.add_argument("--precision", type=int, default=100)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    answer = certify(load(args.result), precision=args.precision)
    answer["source_result"] = str(args.result.resolve())
    with args.out.open("x") as stream:
        json.dump(answer, stream, indent=2, allow_nan=False)
    print(json.dumps({k: answer[k] for k in ("status", "first_contradiction_step",
                                           "contradiction_count", "cpu_seconds")}))
