"""Verify an all-time Euler tail from one exact binary64 checkpoint.

The sole floating-point input is converted exactly to Decimal. Arithmetic
uses interval endpoints rounded out at 64 significant decimal digits. exp
and sqrt in Python Decimal are correctly rounded to nearest, so their
enclosures include one additional representable number on either side.

For a sample at a distance at most R from the checkpoint, dz bounds the
RMS preactivation change of the middle layer, db bounds the readout-weighted
sech^2 change, and dc bounds its backpropagation through W.T. The derivative
sech^2 is 1-Lipschitz and has oscillation one. Holder's inequality therefore
bounds the paired first-layer derivative change by ||c||_16 R^(7/8).
Summing the squared row bounds gives ||J-J0||_op <= delta in the parameter
metric ||dA||_F^2/n + ||dW||_F^2 + ||dw||_2^2/n.

On an Euler segment lying inside this ball, g=J.T r in metric coordinates
and the increment is eta*g. The Jacobian at intermediate points differs
from the segment's initial Jacobian by at most 2*delta. Hence the squared
residual decreases by at least eta*dissipation*||g||^2, using the singular
value lower bound margin on J and the operator upper bound top+delta. This
implies a length bound 2*(||r||-||r_plus||)/(dissipation*margin) for that
segment. The same argument applies to its initial subsegments. A first exit
would require at least radius of cumulative length, contrary to positive
length_margin. Iterating proves the reported squared-norm contraction.
"""

import argparse
import hashlib
import io
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN
from pathlib import Path

import numpy as np


PRECISION = 64
DOWN = Context(prec=PRECISION, rounding=ROUND_FLOOR)
UP = Context(prec=PRECISION, rounding=ROUND_CEILING)
NEAR = Context(prec=PRECISION, rounding=ROUND_HALF_EVEN)
BRIEF_DOWN = Context(prec=16, rounding=ROUND_FLOOR)
BRIEF_UP = Context(prec=16, rounding=ROUND_CEILING)


class Interval:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = Decimal(lo)
        self.hi = self.lo if hi is None else Decimal(hi)
        if self.lo > self.hi or not (self.lo.is_finite() and self.hi.is_finite()):
            raise ValueError("Invalid finite interval")

    def __add__(self, other):
        return Interval(DOWN.add(self.lo, other.lo), UP.add(self.hi, other.hi))

    def __sub__(self, other):
        return Interval(DOWN.subtract(self.lo, other.hi), UP.subtract(self.hi, other.lo))

    def __mul__(self, other):
        corners = ((self.lo, other.lo), (self.lo, other.hi),
                   (self.hi, other.lo), (self.hi, other.hi))
        return Interval(min(DOWN.multiply(a, b) for a, b in corners),
                        max(UP.multiply(a, b) for a, b in corners))

    def __truediv__(self, other):
        if other.lo <= 0 <= other.hi:
            raise ZeroDivisionError("Interval divisor contains zero")
        reciprocal = Interval(DOWN.divide(Decimal(1), other.hi),
                              UP.divide(Decimal(1), other.lo))
        return self * reciprocal

    def sq(self):
        low_magnitude = (Decimal(0) if self.lo <= 0 <= self.hi else
                         min(self.lo.copy_abs(), self.hi.copy_abs()))
        high_magnitude = max(self.lo.copy_abs(), self.hi.copy_abs())
        return Interval(DOWN.multiply(low_magnitude, low_magnitude),
                        UP.multiply(high_magnitude, high_magnitude))

    def sqrt(self):
        if self.lo < 0:
            raise ValueError("Negative square-root input")
        lo = DOWN.next_minus(NEAR.sqrt(self.lo)) if self.lo else Decimal(0)
        hi = UP.next_plus(NEAR.sqrt(self.hi)) if self.hi else Decimal(0)
        return Interval(lo, hi)

    def exp(self):
        return Interval(DOWN.next_minus(NEAR.exp(self.lo)),
                        UP.next_plus(NEAR.exp(self.hi)))

    def tanh(self):
        twice_exp = (TWO * self).exp()
        return (twice_exp - ONE) / (twice_exp + ONE)

    def brief(self):
        return f"[{BRIEF_DOWN.plus(self.lo)}, {BRIEF_UP.plus(self.hi)}]"


ZERO = Interval(0)
ONE = Interval(1)
TWO = Interval(2)


def exact_float(value):
    return Interval(Decimal.from_float(float(value)))


def dot(x, y):
    return sum((a * b for a, b in zip(x, y, strict=True)), ZERO)


def sqnorm(x):
    return sum((a.sq() for a in x), ZERO)


def is_posdef(matrix):
    """Sylvester's criterion, using strict lower bounds for leading minors."""
    a, b, c = matrix[0]
    _, d, e = matrix[1]
    _, _, f = matrix[2]
    leading_two = a * d - b.sq()
    determinant = f * leading_two + TWO * b * c * e - a * e.sq() - d * c.sq()
    return min(a.lo, leading_two.lo, determinant.lo) > 0


def spectral_bounds(matrix):
    """Certify l I < matrix < u I by bisection on Sylvester's test."""
    outer = 1
    while Interval(outer).lo <= sum((matrix[i][i] for i in range(3)), ZERO).hi:
        outer *= 2

    def compare(t, lower):
        shifted = [[matrix[i][j] - (t if i == j else ZERO)
                    for j in range(3)] for i in range(3)]
        if not lower:
            shifted = [[ZERO - v for v in row] for row in shifted]
        return is_posdef(shifted)

    if not compare(ZERO, True) or not compare(Interval(outer), False):
        raise ArithmeticError("Unverified positive tangent Gram or upper endpoint")
    result = []
    for lower in (True, False):
        a, b = ZERO, Interval(outer)
        for _ in range(55):
            # Taking an endpoint gives an exact decimal trial point.
            trial = Interval(((a + b) / TWO).lo)
            if compare(trial, lower) == lower:
                a = trial
            else:
                b = trial
        bound = a if lower else b
        if not compare(bound, lower):
            raise ArithmeticError("Final Sylvester test failed")
        result.append(bound)
    return result


def columns(rows):
    return list(zip(*rows, strict=True))


def average_16th_root(column, n):
    sixteenths = (x.sq().sq().sq().sq() for x in column)
    mean = sum(sixteenths, ZERO) / n
    return mean.sqrt().sqrt().sqrt().sqrt()


def weights_and_bounds(data):
    with np.load(io.BytesIO(data), allow_pickle=False) as saved:
        size = 128
        for name, shape in (("A", (size, 2)), ("W", (size, size)),
                            ("w", (size,)), ("R", ())):
            array = saved[name]
            if array.shape != shape or array.dtype != np.float64 or not np.isfinite(array).all():
                raise ValueError(f"Unexpected array {name}")
        k = int(saved["k"].item())
        radius = exact_float(saved["R"].item())
        A = [[exact_float(x) for x in row] for row in saved["A"]]
        W = [[exact_float(x) for x in row] for row in saved["W"]]
        w = [exact_float(x) for x in saved["w"]]
    n = Interval(size)
    three_fifths = Interval(3) / Interval(5)
    four_fifths = Interval(4) / Interval(5)
    input_gram = [[ONE, ZERO, three_fifths], [ZERO, ONE, four_fifths],
                  [three_fifths, four_fifths, ONE]]
    H = [[a.tanh(), b.tanh(), (three_fifths * a + four_fifths * b).tanh()] for a, b in A]
    h_col = columns(H)
    top = [[dot(row, col).tanh() for col in h_col] for row in W]
    top_col = columns(top)
    y = [Interval(192), Interval(256), Interval(-320)]
    r = [target - dot(w, col) / n for target, col in zip(y, top_col, strict=True)]
    b_col = [[w[j] * (ONE - col[j].sq()) for j in range(size)] for col in top_col]
    W_col = columns(W)
    c_col = [[dot(col, b) for col in W_col] for b in b_col]
    first = [[c * (ONE - h.sq()) for c, h in zip(c_col[i], h_col[i], strict=True)]
             for i in range(3)]
    K = [[dot(top_col[i], top_col[j]) / n
          + (dot(b_col[i], b_col[j]) / n) * (dot(h_col[i], h_col[j]) / n)
          + input_gram[i][j] * (dot(first[i], first[j]) / n)
          for j in range(3)] for i in range(3)]
    low, high = spectral_bounds(K)
    B = sum((sqnorm(row) for row in W), ZERO).sqrt()
    w_max = Interval(max(t.lo.copy_abs() for t in w))
    return dict(k=k, radius=radius, residual=sqnorm(r).sqrt(), low=low, high=high,
                B=B, w_max=w_max, w_rms=(sqnorm(w) / n).sqrt(),
                b_rms=[(sqnorm(col) / n).sqrt() for col in b_col],
                c16=[average_16th_root(col, n) for col in c_col])


def verify_ball(bounds, radius):
    # Follows the three block estimates in original_capture.py. D(t) is
    # sech(t)^2. Its range has length one and its Lipschitz constant is < 1.
    sigma = Interval(bounds["low"].sqrt().lo)
    top = Interval(bounds["high"].sqrt().hi)
    dz = (ONE + bounds["B"]) * radius
    db = radius + bounds["w_max"] * dz
    dc = radius * (bounds["w_rms"] + radius) + bounds["B"] * db
    eighth_root = radius.sqrt().sqrt().sqrt()
    radius_seven_eighths = eighth_root.sq().sq() * eighth_root.sq() * eighth_root
    error_sq = ZERO
    for b, c in zip(bounds["b_rms"], bounds["c16"], strict=True):
        error_sq += dz.sq() + (db + b * radius).sq() + (dc + c * radius_seven_eighths).sq()
    delta = Interval(error_sq.sqrt().hi)
    margin = sigma - delta
    if margin.lo <= 0:
        return None
    eta_max = ONE / Interval(6500)
    dissipation = TWO - Interval(4) * delta / margin - eta_max * (top + delta).sq()
    length_margin = radius * dissipation * margin - TWO * bounds["residual"]
    contraction_slope = dissipation * margin.sq()
    # An entry perturbation of length e costs e of radius and at most
    # (top+delta)*e of residual. The same proof applies if e is strictly
    # below this allowance.
    entry_allowance = (length_margin / (dissipation * margin + TWO * (top + delta))
                       if dissipation.lo > 0 else ZERO)
    ok = (dissipation.lo > 0 and length_margin.lo > 0
          and (ONE - eta_max * contraction_slope).lo > 0)
    return dict(radius=radius, sigma=sigma, top=top, delta=delta, margin=margin,
                dissipation=dissipation, length_margin=length_margin,
                squared_norm_decay_slope=contraction_slope, entry_allowance=entry_allowance, passed=ok)


def self_check():
    # Exact dyadic cells, cancellation across zero, signs of determinants,
    # algebraic root containment and the analytic identity tanh(0)=0.
    assert exact_float(0.125).lo == Decimal(1) / Decimal(8)
    x = Interval(-2, 3)
    assert x.sq().lo == 0 and x.sq().hi == 9
    assert (x * Interval(-3, -1)).lo == -9 and (x * Interval(-3, -1)).hi == 6
    r = Interval(2).sqrt().sq()
    assert r.lo < 2 < r.hi
    v = ZERO.tanh()
    assert v.lo <= 0 <= v.hi
    gram = [[Interval(2), ONE, ZERO], [ONE, Interval(2), ZERO], [ZERO, ZERO, Interval(4)]]
    low, high = spectral_bounds(gram)
    assert Decimal("0.99999") < low.lo < 1
    assert Decimal(4) < high.hi < Decimal("4.00001")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    self_check()
    data = args.checkpoint.read_bytes()
    bounds = weights_and_bounds(data)
    # Prefer the supplied exact radius; only try listed nearby ratios on failure.
    ball = None
    for p, q in [(1, 1), (7, 8), (9, 8), (3, 4), (5, 4), (1, 2), (3, 2), (2, 1)]:
        ratio_radius = bounds["radius"] * Interval(p) / Interval(q)
        trial = verify_ball(bounds, Interval(ratio_radius.lo))
        if trial is not None:
            ball = trial
            if trial["passed"]:
                break
    passed = ball is not None and ball["passed"]
    lines = [
        "PASS" if passed else "INCONCLUSIVE",
        f"checkpoint_sha256={hashlib.sha256(data).hexdigest()}",
        f"checkpoint_file={args.checkpoint.name}", f"floating_prefix_step={bounds['k']}",
        f"precision_decimal_digits={PRECISION}", "self_checks=PASS",
        "model=width 128, original unit inputs, y=64*(3,4,-5), simultaneous Euler",
        "step=any fixed 0<h<=3/13000, with eta=2*h/3<=1/6500",
        "initial_state=exact dyadic values of A,W,w from this checkpoint",
        "prefix_status=floating-point Gaussian trajectory; no enclosure from initialization",
        "low_high_semantics=certified strict lower/upper spectral bounds, respectively",
    ]
    for key in ("residual", "low", "high", "B", "w_max", "w_rms", "b_rms", "c16"):
        value = bounds[key]
        display = " ".join(t.brief() for t in value) if isinstance(value, list) else value.brief()
        lines.append(f"{key}={display}")
    if ball is not None:
        lines.extend(f"{k}={v.brief()}" for k, v in ball.items() if k != "passed")
    if passed:
        lines.append("conclusion=all exact steps stay inside the certified parameter ball; "
                     "squared residual contracts by at most 1-eta*squared_norm_decay_slope.lo")
    report = "\n".join(lines) + "\n"
    print(report, end="")
    if args.output:
        args.output.write_text(report)
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
