"""Exact two-step Wick evaluation; C=I3, y=(4,1,1).

Scientific input: selected explicit-geometry RESULT.md equations (3)--(11).
No random sampling, numerical training, or external libraries. All decisions
use Fraction arithmetic. U=T/sqrt(3) removes algebraic square roots from the
lower polynomial coefficients. Each invocation is limited to 40 rational
steps; the research round's precommitted total is at most 40 distinct steps.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import sys


def variable(i, dimension=6):
    powers = [0] * dimension
    powers[i] = 1
    return {tuple(powers): F(1)}


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for powers, coefficient in polynomial.items():
            result[powers] = result.get(powers, F(0)) + coefficient
    return {powers: coefficient for powers, coefficient in result.items()
            if coefficient}


def scale(polynomial, coefficient):
    return {powers: coefficient * value for powers, value in polynomial.items()
            if coefficient * value}


def multiply(left, right):
    result = {}
    for a, av in left.items():
        for b, bv in right.items():
            powers = tuple(x + y for x, y in zip(a, b))
            result[powers] = result.get(powers, F(0)) + av * bv
    return {powers: value for powers, value in result.items() if value}


def expectation(covariance):
    @lru_cache(None)
    def moment(powers):
        if sum(powers) == 0:
            return F(1)
        if sum(powers) % 2:
            return F(0)
        i = next(j for j, count in enumerate(powers) if count)
        rest = list(powers)
        rest[i] -= 1
        result = F(0)
        for j, count in enumerate(rest):
            if count and covariance[i][j]:
                smaller = rest.copy()
                smaller[j] -= 1
                result += count * covariance[i][j] * moment(tuple(smaller))
        return result

    return lambda polynomial: sum(
        (coefficient * moment(powers) for powers, coefficient
         in polynomial.items()), F(0))


def evaluate(tau):
    y = (F(4), F(1), F(1))
    initial_covariance = tuple(tuple(F(1) if a == b else F(1, 3)
                                     for b in range(3)) for a in range(3))
    initial_expectation = expectation(initial_covariance)
    initial_g = [variable(a, 3) for a in range(3)]
    initial_g2 = [multiply(g, g) for g in initial_g]
    label_polynomial = add(*(scale(initial_g2[a], y[a]) for a in range(3)))
    label_square = multiply(label_polynomial, label_polynomial)
    gram = [[F(1) if a == b else F(11, 27) for b in range(3)]
            for a in range(3)]
    r = [tau * sum(gram[a][b] * y[b] for b in range(3)) - y[a]
         for a in range(3)]
    alpha = [[F(2, 3) * tau * ((sum(y) if a == c else 0)
              + 2 * y[c] * initial_covariance[a][c])
              for c in range(3)] for a in range(3)]

    lower_covariance = [[F(0) for _ in range(6)] for _ in range(6)]
    for a in range(3):
        lower_covariance[a][a] = F(1)
        for b in range(3):
            lower_covariance[a + 3][b + 3] = F(4, 27) * tau**2 * (
                initial_expectation(multiply(
                    multiply(initial_g[a], initial_g[b]), label_square)))
    lower_expectation = expectation(lower_covariance)
    x = [variable(a) for a in range(3)]
    u = [variable(a + 3) for a in range(3)]
    x2 = [multiply(z, z) for z in x]
    p = [add(x[a], scale(multiply(x[a], u[a]), -2 * tau * r[a]),
             *(scale(multiply(x[a], x2[c]),
                      -F(2, 3) * tau * r[a] * alpha[a][c])
               for c in range(3))) for a in range(3)]
    p2 = [multiply(z, z) for z in p]
    gamma = [[-tau * r[b] * (
        (F(4, 3) * lower_expectation(multiply(x[b], p[a])) if a == b else 0)
        + F(1, 3) * lower_expectation(multiply(x2[b], p2[a])))
        for b in range(3)] for a in range(3)]

    upper_covariance = [[F(0) for _ in range(6)] for _ in range(6)]
    for a, b in product(range(3), repeat=2):
        upper_covariance[a][b] = initial_covariance[a][b]
        upper_covariance[a][b + 3] = F(1, 3) * lower_expectation(
            multiply(x2[a], p2[b]))
        upper_covariance[b + 3][a] = upper_covariance[a][b + 3]
        upper_covariance[a + 3][b + 3] = F(1, 3) * lower_expectation(
            multiply(p2[a], p2[b]))
    upper_expectation = expectation(upper_covariance)
    g = [variable(a) for a in range(3)]
    g2 = [multiply(z, z) for z in g]
    label_polynomial = add(*(scale(g2[a], y[a]) for a in range(3)))
    readout_polynomial = add(*(scale(g2[a], y[a] - r[a]) for a in range(3)))
    z = [add(variable(a + 3), *(scale(
        multiply(g[b], label_polynomial), F(2, 3) * tau * gamma[a][b])
        for b in range(3))) for a in range(3)]
    f = [tau * F(1, 3) * upper_expectation(
        multiply(readout_polynomial, multiply(v, v))) for v in z]
    loss = sum((f[a] - y[a])**2 for a in range(3)) / 3
    return f, loss


if __name__ == '__main__':
    points = [F(value) for value in sys.argv[1:]]
    if not points or len(points) > 40:
        raise SystemExit('Provide between 1 and 40 exact rational steps.')
    for tau in points:
        prediction, loss = evaluate(tau)
        print(f'tau={tau}; f~={[float(v) for v in prediction]}; '
              f'loss~={float(loss):.12g}; exact_pass={loss <= F(1, 2)}',
              flush=True)
        if loss <= F(1, 2):
            print('exact prediction:', tuple(map(str, prediction)), flush=True)
            print('exact loss:', str(loss), flush=True)
