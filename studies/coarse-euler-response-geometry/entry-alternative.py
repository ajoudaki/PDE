"""Validated one-dimensional Hermite check of the first returning Gaussian response."""
import json
import math
from decimal import Decimal as D, getcontext


getcontext().prec = 42


class I:
    def __init__(self, x, y=None):
        self.lo = D(x)
        self.hi = D(x if y is None else y)

    def __add__(self, b):
        return I((self.lo + b.lo).next_minus(), (self.hi + b.hi).next_plus())

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, b):
        return self + (-b)

    def __mul__(self, b):
        bounds = [self.lo*b.lo, self.lo*b.hi, self.hi*b.lo, self.hi*b.hi]
        return I(min(bounds).next_minus(), max(bounds).next_plus())

    def __truediv__(self, b):
        assert b.lo > 0
        return self * I((D(1)/b.hi).next_minus(), (D(1)/b.lo).next_plus())

    def square(self):
        lower = D(0) if self.lo <= 0 <= self.hi else min(self.lo**2, self.hi**2).next_minus()
        return I(max(0, lower), max(self.lo**2, self.hi**2).next_plus())

    def sqrt(self):
        assert self.lo >= 0
        return I(max(0, self.lo.sqrt().next_minus()), self.hi.sqrt().next_plus())

    def exp(self):
        return I(self.lo.exp().next_minus(), self.hi.exp().next_plus())

    def power(self, n):
        answer = I(1)
        for _ in range(n):
            answer = answer*self
        return answer

    def __repr__(self):
        return f"[{self.lo}, {self.hi}]"


def total(xs):
    return sum(xs, I(0))


def symmetric(x):
    return I(-x.hi, x.hi)


def nonnegative(x):
    assert x.hi >= 0
    return I(max(0, x.lo), x.hi)


DEG = 25
H = I(1)/I(1024)
PI = I("3.141592653589793238462643383279502884197",
       "3.141592653589793238462643383279502884198")
NORM = I(1)/(I(2)*PI).sqrt()
FACT = [I(math.factorial(i)).sqrt() for i in range(DEG+1)]
TAIL = (I(2)*NORM*I(-72).exp()/I(12)).sqrt()


def quadrature_error(m, bound, slope, curvature):
    # Integrated second derivative of the Hermite coefficient integrand.
    second = I(curvature) + I(2*slope)*I(m+1).sqrt() + I(bound)*I((m+1)*(m+2)).sqrt()
    return symmetric(H.square()*second/I(8) + I(bound)*TAIL)


def coefficients(sigma, with_return):
    center = I((sigma.lo + sigma.hi)/2)
    uncertainty = sigma-center
    spread = I(max(-uncertainty.lo, uncertainty.hi))
    assert 0 < center.lo <= center.hi <= 1
    sums = [I(0) for _ in range(DEG+1)]
    ksums = [I(0) for _ in range(DEG+1)]
    diag = I(0)
    mixed_diag = I(0)
    for i in range(12*1024):
        z = I(2*i+1)/I(2048)
        weight = I(2)*H*NORM*(-z.square()/I(2)).exp()
        x = center*z
        exponential = (I(2)*x).exp()
        f = (exponential-I(1))/(exponential+I(1))
        k = x*(I(1)-f.square())
        weighted = weight*f
        diag = diag+weighted*f
        if with_return:
            weighted_k = weight*k
            mixed_diag = mixed_diag+weighted*k
        prev, current = I(1), z
        for m in range(1, DEG+1):
            if m % 2:
                sums[m] = sums[m]+weighted*current
                if with_return:
                    ksums[m] = ksums[m]+weighted_k*current
            if m != DEG:
                prev, current = current, z*current-I(m)*prev

    diag = diag + quadrature_error(0, 1, 2, 6) + symmetric(I(2)*spread)
    mixed_diag = mixed_diag + quadrature_error(0, 1, 3, 12) + symmetric(I(3)*spread)
    odd = range(1, DEG+1, 2)
    for m in odd:
        sums[m] = sums[m]/FACT[m] + quadrature_error(m, 1, 1, 2) + symmetric(spread)
        ksums[m] = ksums[m]/FACT[m] + quadrature_error(m, 1, 2, 7) + symmetric(I(2)*spread)
    remainder = nonnegative(diag - total(sums[m].square() for m in odd))
    return diag, mixed_diag, sums, ksums, remainder


def correlation(stats, rho, mixed=False):
    diag, mixed_diag, c, k, tail = stats
    if rho.lo == rho.hi == 1:
        return mixed_diag if mixed else diag
    if rho.lo == rho.hi == 0:
        return I(0)
    assert 0 < rho.lo <= rho.hi < 1
    terms = [((k[m]*c[m]) if mixed else c[m].square())*rho.power(m)
             for m in range(1, DEG+1, 2)]
    remainder = rho.power(DEG+2)*(tail.sqrt()*I("0.5") if mixed else tail)
    return total(terms) + (symmetric(remainder) if mixed else I(0, remainder.hi))


def positive_part_norm(intervals):
    return nonnegative(total(x.square() for x in intervals)).sqrt()


def run():
    first = coefficients(I(1), False)
    sigma = first[0].sqrt()
    second = coefficients(sigma, True)
    y = [I(3), I(4), I(-5)]
    d = I("0.15")
    geometry = [[1, 0, "0.6"], [0, 1, "0.8"], ["0.6", "0.8", 1]]
    predictions, contractions = [], []
    for j, row in enumerate(geometry):
        top = [I(x) if x in (0, 1) else correlation(first, I(x))/first[0] for x in row]
        prediction = d*total(w*correlation(second, r) for w, r in zip(y, top))
        predictions.append(prediction)
        contractions.append(d*(y[j]-prediction) *
                            total(w*correlation(second, r, True) for w, r in zip(y, top)))
    widths = [I((v.hi-v.lo).next_plus()) for v in predictions]
    width = positive_part_norm(widths)
    projection = positive_part_norm(contractions)/sigma
    print(json.dumps(dict(degree=DEG, intervals=[str(v) for v in predictions],
                          width_upper=str(width.hi), return_pairings=[str(v) for v in contractions],
                          returning_rms_lower=str(projection.lo), input_variance=str(first[0]),
                          output_variance=str(second[0]), first_tail=str(first[-1]),
                          second_tail=str(second[-1]), passed=bool(width.hi<D("0.0002") and projection.lo>0)),
                     indent=2))


if __name__ == "__main__":
    run()
