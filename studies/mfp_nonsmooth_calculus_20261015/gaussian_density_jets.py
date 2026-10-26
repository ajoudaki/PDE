"""Study prototype: exact Gaussian density jets, using rational arithmetic.

Inputs are Taylor coefficients (derivatives divided by factorials) of a mean
and a covariance. The covariance at zero must be positive definite. Output k
is the polynomial r_k(z) such that p_t(z)/p_0(z) = sum r_k(z)t**k + O(t**(R+1)).
For a fixed measurable polynomial-growth f, its expectation jet is therefore
the unevaluated Gaussian integral E_0[f(Z) r_k(Z)]. This is not the maintained
MFP compiler and does not compile physical derivatives or moving supports.
"""

from fractions import Fraction as Q
from functools import lru_cache


class Polynomial:
    def __init__(self, dimension, terms=None):
        self.dimension = dimension
        self.terms = {tuple(k): Q(v) for k, v in (terms or {}).items() if v}

    @classmethod
    def constant(cls, dimension, value):
        return cls(dimension, {(0,) * dimension: value})

    @classmethod
    def variable(cls, dimension, index):
        powers = [0] * dimension
        powers[index] = 1
        return cls(dimension, {tuple(powers): 1})

    def __add__(self, other):
        if not isinstance(other, Polynomial):
            other = self.constant(self.dimension, other)
        if self.dimension != other.dimension:
            raise ValueError("Polynomial dimension mismatch")
        result = dict(self.terms)
        for powers, value in other.terms.items():
            result[powers] = result.get(powers, Q(0)) + value
        return Polynomial(self.dimension, result)

    __radd__ = __add__

    def __mul__(self, other):
        if not isinstance(other, Polynomial):
            other = self.constant(self.dimension, other)
        if self.dimension != other.dimension:
            raise ValueError("Polynomial dimension mismatch")
        result = {}
        for a, x in self.terms.items():
            for b, y in other.terms.items():
                powers = tuple(u + v for u, v in zip(a, b))
                result[powers] = result.get(powers, Q(0)) + x * y
        return Polynomial(self.dimension, result)

    __rmul__ = __mul__

    def __repr__(self):
        return " + ".join(f"({v}) z^{k}" for k, v in sorted(self.terms.items())) or "0"


def _zero(d):
    return [[Q(0) for _ in range(d)] for _ in range(d)]


def _matmul(a, b):
    d = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(d))
             for j in range(d)] for i in range(d)]


def _inverse_positive_definite(a):
    """Exact LDL check, followed by exact Gauss--Jordan inversion."""
    d = len(a)
    lower, diagonal = _zero(d), []
    for i in range(d):
        lower[i][i] = Q(1)
        for j in range(i):
            lower[i][j] = (a[i][j] - sum(lower[i][k] * lower[j][k] * diagonal[k]
                                       for k in range(j))) / diagonal[j]
        pivot = a[i][i] - sum(lower[i][k] ** 2 * diagonal[k] for k in range(i))
        if pivot <= 0:
            raise ValueError("Base covariance must be positive definite; reduce fixed support first")
        diagonal.append(pivot)
    rows = [list(row) + [Q(i == j) for j in range(d)] for i, row in enumerate(a)]
    for i in range(d):
        pivot = rows[i][i]
        rows[i] = [x / pivot for x in rows[i]]
        for j in range(d):
            if i != j:
                factor = rows[j][i]
                rows[j] = [x - factor * y for x, y in zip(rows[j], rows[i])]
    return [row[d:] for row in rows]


def density_jets(mean, covariance):
    """Return density-ratio polynomials for rational mean/covariance jets.

    mean[k][i] and covariance[k][i][j] are Taylor coefficients at zero.
    Exactly R+1 entries are required in each list. Singular covariance is
    deliberately rejected; fixed-support reduction is a separate operation.
    """
    if not mean or len(mean) != len(covariance):
        raise ValueError("Mean and covariance need equal positive jet lengths")
    d, order = len(mean[0]), len(mean) - 1
    if d == 0 or any(len(x) != d for x in mean):
        raise ValueError("Invalid mean dimension")
    mean = [[Q(x) for x in row] for row in mean]
    covariance = [[[Q(x) for x in row] for row in matrix] for matrix in covariance]
    for matrix in covariance:
        if len(matrix) != d or any(len(row) != d for row in matrix):
            raise ValueError("Invalid covariance dimension")
        if any(matrix[i][j] != matrix[j][i] for i in range(d) for j in range(d)):
            raise ValueError("Covariance coefficients must be symmetric")

    precision = [_inverse_positive_definite(covariance[0])]
    for k in range(1, order + 1):
        total = _zero(d)
        for j in range(1, k + 1):
            term = _matmul(covariance[j], precision[k - j])
            total = [[total[a][b] + term[a][b] for b in range(d)] for a in range(d)]
        term = _matmul(precision[0], total)
        precision.append([[-x for x in row] for row in term])

    w = [[Polynomial.variable(d, i) + (-mean[0][i]) for i in range(d)]]
    w += [[Polynomial.constant(d, -x) for x in row] for row in mean[1:]]
    log_ratio = [Polynomial.constant(d, 0)]
    ratio = [Polynomial.constant(d, 1)]
    for k in range(1, order + 1):
        logdet = Q(0)
        for j in range(1, k + 1):
            product = _matmul(precision[k - j], covariance[j])
            logdet += Q(j, k) * sum(product[i][i] for i in range(d))
        quadratic = Polynomial.constant(d, 0)
        for a in range(k + 1):
            for b in range(k - a + 1):
                c = k - a - b
                for i in range(d):
                    for j in range(d):
                        quadratic += w[a][i] * precision[b][i][j] * w[c][j]
        log_ratio.append(Q(-1, 2) * (quadratic + logdet))
        ratio.append(sum((Q(j, k) * log_ratio[j] * ratio[k - j]
                          for j in range(1, k + 1)), Polynomial.constant(d, 0)))
    return ratio


def gaussian_polynomial_expectation(poly, mean, covariance):
    """Independent Gaussian monomial recursion for exact verification."""
    @lru_cache(None)
    def moment(powers):
        if sum(powers) == 0:
            return Q(1)
        i = next(j for j, power in enumerate(powers) if power)
        remaining = list(powers)
        remaining[i] -= 1
        value = Q(mean[i]) * moment(tuple(remaining))
        for j, power in enumerate(remaining):
            if power:
                reduced = remaining.copy()
                reduced[j] -= 1
                value += power * Q(covariance[i][j]) * moment(tuple(reduced))
        return value
    return sum(value * moment(powers) for powers, value in poly.terms.items())
