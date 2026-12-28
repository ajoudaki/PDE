"""Enclose three initialized Gaussian covariances with exact integer arithmetic."""

from dataclasses import dataclass
from functools import cache
from math import isqrt


SCALE = 10**28


def ceil_div(a, b):
    return -((-a) // b)


@dataclass(frozen=True)
class Interval:
    """Integer endpoints in units of 1 / SCALE."""

    lo: int
    hi: int

    def __add__(self, other):
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        products = [a * b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(products) // SCALE, ceil_div(max(products), SCALE))

    def __truediv__(self, other):
        assert other.lo > 0
        reciprocal = Interval(SCALE**2 // other.hi, ceil_div(SCALE**2, other.lo))
        return self * reciprocal

    def sqrt(self):
        assert self.lo >= 0
        return Interval(isqrt(self.lo * SCALE), isqrt(self.hi * SCALE) + 1)


def rational(a, b=1):
    return Interval(a * SCALE // b, ceil_div(a * SCALE, b))


ONE = rational(1)
TWO = rational(2)
ZERO = rational(0)


@cache
def exp_endpoint(x):
    if x < 0:
        return ONE / exp_endpoint(-x)
    assert x <= 64 * SCALE
    # Evaluate exp(x / (64 SCALE)) through degree 30; the tail is at
    # most 2 / 31! < 1 / SCALE. Recover exp(x / SCALE) by six squarings.
    lo, hi = x // 64, ceil_div(x, 64)
    term_lo = term_hi = total_lo = total_hi = SCALE
    for j in range(1, 31):
        term_lo = term_lo * lo // (SCALE * j)
        term_hi = ceil_div(term_hi * hi, SCALE * j)
        total_lo += term_lo
        total_hi += term_hi
    result = Interval(total_lo, total_hi + 1)
    for _ in range(6):
        result = result * result
    return result


def exp(x):
    return Interval(exp_endpoint(x.lo).lo, exp_endpoint(x.hi).hi)


def tanh(x):
    return ONE - TWO / (ONE + exp(TWO * x))


GRID = [rational(j, 4) for j in range(-32, 33)]
WEIGHTS = [exp(-(x * x) / TWO) for x in GRID]
TOTAL_WEIGHT = sum(WEIGHTS, ZERO)
COVARIANCE_ERROR = Interval(-SCALE // 10**8, SCALE // 10**8)


def covariance(sigma, correlation):
    assert 0 <= sigma.lo <= sigma.hi <= 71 * SCALE // 100
    assert 0 <= correlation.lo <= correlation.hi <= SCALE
    first = [tanh(sigma * x) for x in GRID]
    if correlation == ONE:
        total = sum((w * p * p for w, p in zip(WEIGHTS, first)), ZERO)
        return total / TOTAL_WEIGHT + COVARIANCE_ERROR
    complement = (ONE - correlation * correlation).sqrt()
    total = ZERO
    for x, wx, px in zip(GRID, WEIGHTS, first):
        row = ZERO
        for y, wy in zip(GRID, WEIGHTS):
            row += wy * tanh(sigma * (correlation * x + complement * y))
        total += wx * px * row
    return total / (TOTAL_WEIGHT * TOTAL_WEIGHT) + COVARIANCE_ERROR


def check():
    sigma = rational(1, 2).sqrt()
    variance = covariance(sigma, ONE)
    top_sigma = variance.sqrt()
    diagonal = covariance(top_sigma, ONE)

    def cross(a):
        return covariance(top_sigma, covariance(sigma, rational(a, 5)) / variance)

    left, right = cross(3), cross(4)
    result = (rational(3) * diagonal - rational(5) * left,
              rational(4) * diagonal - rational(5) * right,
              rational(3) * left + rational(4) * right - rational(5) * diagonal)
    # Round outward before displaying. The printed unit is a millionth.
    endpoints = [(v.lo // (SCALE // 10**6), ceil_div(v.hi, SCALE // 10**6))
                 for v in result]
    print("Coordinates of G_0 y in millionths:", endpoints)
    assert endpoints[0][0] > endpoints[1][1] > endpoints[1][0] > 0 > endpoints[2][1]


if __name__ == "__main__":
    check()
