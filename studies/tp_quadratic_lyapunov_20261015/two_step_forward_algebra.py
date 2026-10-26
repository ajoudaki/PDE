"""Exact coefficient audit for the assigned two-step forward Gram calculation.

Uses only integer polynomial arithmetic and the bivariate Gaussian pairing
formula. No simulation and no third-party dependency are involved.
"""

from collections import defaultdict
from math import comb, factorial


# Polynomial exponent order: x, y, rho, A, B, d, e.
DIM = 7


class Poly(dict):
    def __add__(self, other):
        if isinstance(other, int):
            other = constant(other)
        out = defaultdict(int, self)
        for powers, value in other.items():
            out[powers] += value
        return Poly({powers: value for powers, value in out.items() if value})

    __radd__ = __add__

    def __neg__(self):
        return Poly({powers: -value for powers, value in self.items()})

    def __sub__(self, other):
        if isinstance(other, int):
            other = constant(other)
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, int):
            other = constant(other)
        out = defaultdict(int)
        for left, a in self.items():
            for right, b in other.items():
                out[tuple(i + j for i, j in zip(left, right))] += a * b
        return Poly({powers: value for powers, value in out.items() if value})

    __rmul__ = __mul__

    def __pow__(self, power):
        result = constant(1)
        for _ in range(power):
            result = result * self
        return result


def constant(value):
    return Poly({(0,) * DIM: value}) if value else Poly()


def variable(index):
    powers = [0] * DIM
    powers[index] = 1
    return Poly({tuple(powers): 1})


def odd_double_factorial(k):
    value = 1
    for j in range(1, k + 1, 2):
        value *= j
    return value


def gaussian(poly):
    """E[poly(x,y)] for centered unit variances and correlation rho."""
    out = defaultdict(int)
    for powers, value in poly.items():
        p, q = powers[:2]
        for k in range(min(p, q) + 1):
            if (p - k) % 2 or (q - k) % 2:
                continue
            factor = (
                comb(p, k)
                * comb(q, k)
                * factorial(k)
                * odd_double_factorial(p - k - 1)
                * odd_double_factorial(q - k - 1)
            )
            updated = (0, 0, powers[2] + k, *powers[3:])
            out[updated] += value * factor
    return Poly({powers: value for powers, value in out.items() if value})


def swap_samples(poly):
    return Poly({(powers[1], powers[0], *powers[2:]): value
                 for powers, value in poly.items()})


def evaluate(poly, **values):
    names = ("x", "y", "rho", "A", "B", "d", "e")
    total = 0
    for powers, coefficient in poly.items():
        term = coefficient
        for name, power in zip(names, powers):
            if power:
                term *= values[name] ** power
        total += term
    return total


def main():
    x, y, r, A, B, d, e = (variable(i) for i in range(DIM))
    F1 = A * (x**3 + r * y**3) + B * (x*y**2 + r*x**2*y)
    F2 = swap_samples(F1)
    Q11 = d * (x**2 + r**2*y**2) + 2*r*e*x*y
    Q22 = swap_samples(Q11)
    Q12 = r*d*(x**2 + y**2) + (1+r**2)*e*x*y

    LD = A*(15+9*r**2+6*r**4) + B*(3+27*r**2)
    LO = A*(3+27*r**2) + B*(3+21*r**2+6*r**4)
    SD = (
        A**2*(105+105*r**2+210*r**4)
        + 2*A*B*(15+249*r**2+132*r**4+24*r**6)
        + B**2*(9+177*r**2+234*r**4)
        + d*(3+r**2+2*r**4) + 6*e*r**2
    )
    SO = (
        A**2*(15+285*r**2+120*r**4)
        + 2*A*B*(9+237*r**2+174*r**4)
        + B**2*(15+189*r**2+192*r**4+24*r**6)
        + d*(1+5*r**2) + 6*e*r**2
    )
    P = 3*A*(1+r**2) + B*(1+5*r**2)
    K = 6*A + B*(4+2*r**2)

    assert gaussian(x**3*F1) == LD
    assert gaussian(x**2*y*F2) == LO
    assert gaussian(x**2*(F1**2+Q11)) == SD
    assert gaussian(x**2*(F2**2+Q22)) == SO
    assert gaussian(x*F1) == P
    assert gaussian(y*F1) == r*K
    assert gaussian(x**2*(F2**2+Q22)) == gaussian(y**2*(F1**2+Q11))
    assert gaussian(x*y*Q12) == gaussian(y*x*Q12)

    diagonal = [
        constant(3),
        4*LD,
        6*SD,
        4*gaussian(x*F1**3+3*x*F1*Q11),
        gaussian(F1**4+6*F1**2*Q11+3*Q11**2),
    ]
    off_diagonal = [
        1+2*r**2,
        4*LO,
        2*SO+4*gaussian(x*y*(F1*F2+Q12)),
        4*gaussian(x*F1*(F2**2+Q22)+2*x*F2*Q12),
        gaussian(F1**2*F2**2+2*F1**2*Q22+4*F1*F2*Q12
                 +Q11*Q22+2*Q12**2),
    ]

    # At rho=1 both preactivations are equal.  Put C=2(A+B),
    # q=2(d+e); then V=x+t(C*x^3+sqrt(q)*x*Z).
    # Its fourth moment is determined by E[x^(2j)]=(2j-1)!!.
    for values in (
        {"rho": 1, "A": 12, "B": 6, "d": 1620, "e": 1620},
        {"rho": 1, "A": 6, "B": -6, "d": 0, "e": 0},
    ):
        C = 2*(values["A"]+values["B"])
        q = 2*(values["d"]+values["e"])
        expected = [3, 60*C, 630*C*C+18*q,
                    3780*C**3+180*C*q,
                    10395*C**4+630*C*C*q+9*q*q]
        assert [evaluate(p, **values) for p in diagonal] == expected
        assert [evaluate(p, **values) for p in off_diagonal] == expected

    print("PASS: six mixed-moment/derivative polynomial identities; exchange symmetry;")
    print("      quartic final-time moments agree at rho=1 for both label signs.")
    print("Final-time coefficient monomial counts (rho,A,B,d,e):")
    print("  diagonal:", [len(p) for p in diagonal])
    print("  off-diagonal:", [len(p) for p in off_diagonal])


if __name__ == "__main__":
    main()
