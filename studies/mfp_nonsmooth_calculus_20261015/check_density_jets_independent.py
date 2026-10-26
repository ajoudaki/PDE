"""Independent exact checks of the frozen univariate density prototype.

These checks concern algebraic identities only. They do not prove a limiting
probability theorem or identify network derivatives.
"""

import json
from fractions import Fraction as Q

from gaussian_density_jets import Polynomial as P, density_jets


def convolution(a, b):
    return [sum(a[j] * b[k-j] for j in range(k + 1)) for k in range(len(a))]


def main():
    results = []
    order = 8
    mean = [[0, 0] for _ in range(order + 1)]
    covariance = [[[1, 0], [0, 2]], [[1, 1], [1, 3]], [[0, 0], [0, 1]]]
    covariance += [[[0, 0], [0, 0]] for _ in range(order - 2)]
    ratio = density_jets(mean, covariance)

    # At z=0 and mean=0, the density ratio is exactly
    # (det C(t)/det C(0))^(-1/2). Compute its coefficients by the
    # generalized binomial theorem, independently of matrix inversion/log jets.
    determinant_increment = [Q(0), Q(5, 2), Q(3, 2), Q(1, 2)] + [Q(0)] * (order - 3)
    power = [Q(1)] + [Q(0)] * order
    expected = power.copy()
    binomial = Q(1)
    for k in range(1, order + 1):
        power = convolution(power, determinant_increment)
        binomial *= (Q(-1, 2) - k + 1) / k
        expected = [x + binomial * y for x, y in zip(expected, power)]
    assert [p.terms.get((0, 0), Q(0)) for p in ratio] == expected
    results.append("order-8 density at the origin versus an independent determinant/binomial formula")

    # Mixed-parameter audit of the note, recovered by polarization from
    # three univariate paths. mu(s,t)=(s+t,t), C(s,t)=[[1+s,t],[t,1-s]].
    def path(s, t):
        return density_jets([[0, 0], [s+t, t], [0, 0]],
                            [[[1, 0], [0, 1]], [[s, t], [t, -s]], [[0, 0], [0, 0]]])

    mixed = path(1, 1)[2] + (-1) * path(1, 0)[2] + (-1) * path(0, 1)[2]
    z1, z2 = P.variable(2, 0), P.variable(2, 1)
    score_s = z1 + Q(1, 2) * (z1*z1 + (-1)*z2*z2)
    score_t = z1 + z2 + z1*z2
    # Direct differentiation gives d_s d_t log rho|0 = -z1 - 1.
    expected_mixed = score_s*score_t + (-1)*z1 + (-1)
    assert mixed.terms == expected_mixed.terms
    results.append("mixed mean/covariance derivative versus direct log-density differentiation")

    return {"status": "PASS", "arithmetic": "exact rational", "checks": results}


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
