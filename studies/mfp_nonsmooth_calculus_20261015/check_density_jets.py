"""Exact, deterministic checks; run from any working directory with Python 3."""
import json
from fractions import Fraction as Q
from gaussian_density_jets import Polynomial as P, density_jets, gaussian_polynomial_expectation as expect


def series_add(*series):
    return [sum(entries) for entries in zip(*series)]


def series_mul(a, b):
    return [sum(a[j] * b[k-j] for j in range(k+1)) for k in range(len(a))]


def positive_half_moment(power):
    """Integral_0^infty z^power normal_density(z) dz as a + b/sqrt(2*pi)."""
    coefficient = Q(1)
    for k in range(power - 1, 0, -2):
        coefficient *= k
    return (coefficient / 2, Q(0)) if power % 2 == 0 else (Q(0), coefficient)


def half_expect(poly, extra_power=0):
    answer = [Q(0), Q(0)]
    for powers, coefficient in poly.terms.items():
        a, b = positive_half_moment(powers[0] + extra_power)
        answer[0] += coefficient * a
        answer[1] += coefficient * b
    return tuple(answer)


def run():
    passed = []
    mean = [[Q(1, 3), Q(-1, 2)], [Q(2, 5), Q(1, 7)], [Q(1, 9), Q(-1, 8)], [0, 0], [0, 0]]
    covariance = [[[2, Q(1, 3)], [Q(1, 3), 3]], [[Q(1, 5), Q(-1, 7)], [Q(-1, 7), Q(1, 4)]],
                  [[Q(-1, 11), Q(1, 13)], [Q(1, 13), Q(1, 17)]], [[0, 0], [0, 0]], [[0, 0], [0, 0]]]
    ratio = density_jets(mean, covariance)
    z = [P.variable(2, i) for i in range(2)]
    for k, polynomial in enumerate(ratio):
        assert expect(polynomial, mean[0], covariance[0]) == (1 if k == 0 else 0)
        for i in range(2):
            assert expect(z[i] * polynomial, mean[0], covariance[0]) == mean[k][i]
            for j in range(2):
                target = covariance[k][i][j] + sum(mean[a][i] * mean[k-a][j] for a in range(k+1))
                assert expect(z[i] * z[j] * polynomial, mean[0], covariance[0]) == target
    passed.append("moving mean/covariance: normalization and first/second moments through order 4")
    u, v = [[row[i] for row in mean] for i in range(2)]
    a, b, c = [[matrix[i][j] for matrix in covariance] for i, j in ((0, 0), (1, 1), (0, 1))]
    u2, v2 = series_mul(u, u), series_mul(v, v)
    target = series_add(series_mul(u2, v2), series_mul(u2, b), series_mul(v2, a),
                        [4*x for x in series_mul(series_mul(u, v), c)], series_mul(a, b),
                        [2*x for x in series_mul(c, c)])
    for k, polynomial in enumerate(ratio):
        assert expect(z[0]*z[0]*z[1]*z[1]*polynomial, mean[0], covariance[0]) == target[k]
    passed.append("two-dimensional fourth moment against independent pairing formula through order 4")

    shifted = density_jets([[0], [1]] + [[0]]*5, [[[1]]] + [[[0]]]*6)
    assert [half_expect(p, 1) for p in shifted] == [(0, 1), (Q(1, 2), 0), (0, Q(1, 2)),
                                                   (0, 0), (0, Q(-1, 24)), (0, 0), (0, Q(1, 240))]
    assert [half_expect(p) for p in shifted] == [(Q(1, 2), 0), (0, 1), (0, 0),
                                               (0, Q(-1, 6)), (0, 0), (0, Q(1, 40)), (0, 0)]
    passed.append("shifted ReLU and step expectation jets through order 6")
    variance = [Q(1), Q(2, 3), Q(-1, 5), Q(0), Q(0)]
    varying = density_jets([[0]]*5, [[[q]] for q in variance])
    assert [half_expect(p, 2) for p in varying] == [(q/2, 0) for q in variance]
    passed.append("changing-variance ReLU square through order 4")

    for bad_covariance in ([[0]], [[1, 1], [1, 1]], [[1, 2], [2, 1]]):
        try:
            density_jets([[0] * len(bad_covariance)], [bad_covariance])
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid covariance accepted")
    passed.append("singular and indefinite covariance rejection")
    return {"status": "PASS", "arithmetic": "exact rational", "checks": passed,
            "scope": "density-jet recurrence; no probability theorem or physical jet compiler tested"}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
