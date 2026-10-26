"""Exact one-variable Wick diagnostic, not a population trajectory.

For h_k = He_k/sqrt(k!), h_k has Gaussian L2 norm one. The Hermite
linearization identity gives the fourth moment below using integer
factorials, with exact rational arithmetic. Thus a small L2 perturbation
epsilon*h_k can have a large L2 square. This does not establish that any
particular trajectory error has this form or that the dynamics diverge.
"""

from fractions import Fraction
import json
import math


def fourth_moment(degree):
    if isinstance(degree, bool) or int(degree) != degree or degree < 0:
        raise ValueError("degree must be a nonnegative integer")
    degree = int(degree)
    factorial = math.factorial
    return sum((Fraction(factorial(degree)**2 * factorial(2*degree-2*r),
                         factorial(r)**2 * factorial(degree-r)**4)
                for r in range(degree+1)), Fraction(0))


def diagnostic():
    assert fourth_moment(0) == 1
    assert fourth_moment(1) == 3
    assert fourth_moment(2) == 15
    rows = []
    for degree in (9, 27, 81):
        moment = fourth_moment(degree)
        log_square_norm = (math.log(moment.numerator)-math.log(moment.denominator))/2
        rows.append(dict(degree=degree, Gaussian_L2_norm=1,
                         square_L2_norm=math.exp(log_square_norm),
                         perturbation_L2_norm=1e-16,
                         perturbation_square_L2_norm=math.exp(log_square_norm+2*math.log(1e-16))))
    return dict(kind="exact_univariate_Wick_conditioning_identity",
                fourth_moments_computed_with="integer factorials and exact Fraction arithmetic",
                displayed_norms="rounded binary64 exponentials of exact rational logarithms",
                trajectory_evidence=False, rows=rows)


if __name__ == "__main__":
    print(json.dumps(diagnostic(), indent=2))
