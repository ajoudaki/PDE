"""Exact-rational, small algebra checks; no network or Euler simulation.

Check R^T E[grad_g P(R xi)] = E[xi P(R xi)] for full-rank,
singular, duplicate, and zero producer-factor fixtures.
"""

from fractions import Fraction
from itertools import product
import json


def multiply(left, right):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            key = tuple(x + y for x, y in zip(a, b))
            out[key] = out.get(key, Fraction(0)) + ca * cb
    return {key: value for key, value in out.items() if value}


def derivative(poly, axis):
    out = {}
    for powers, coefficient in poly.items():
        if powers[axis]:
            key = list(powers)
            key[axis] -= 1
            out[tuple(key)] = coefficient * powers[axis]
    return out


def compose(poly, factor):
    dimension = len(factor[0])
    linear = []
    for row in factor:
        terms = {}
        for k, value in enumerate(row):
            key = [0] * dimension
            key[k] = 1
            if value:
                terms[tuple(key)] = Fraction(value)
        linear.append(terms)
    out = {}
    for powers, coefficient in poly.items():
        term = {(0,) * dimension: coefficient}
        for axis, power in enumerate(powers):
            for _ in range(power):
                term = multiply(term, linear[axis])
        for key, value in term.items():
            out[key] = out.get(key, Fraction(0)) + value
    return out


def expectation(poly):
    answer = Fraction(0)
    for powers, coefficient in poly.items():
        if any(power % 2 for power in powers):
            continue
        moment = 1
        for power in powers:
            for k in range(1, power, 2):
                moment *= k
        answer += coefficient * moment
    return answer


def main():
    fixtures = {
        "full_rank": ((1, 0, 0), (2, 1, 0), (-1, 2, 3)),
        "rank_two": ((1, 0), (0, 1), (1, 1)),
        "rank_one_duplicates": ((1,), (1,), (-2,)),
        "zero": ((), (), ()),
    }
    polynomials = [{powers: Fraction(1)} for powers in product(range(4), repeat=3)]
    polynomials.append({(3, 2, 0): Fraction(2, 3),
                        (0, 1, 4): Fraction(-3, 7),
                        (1, 0, 0): Fraction(5),
                        (0, 0, 0): Fraction(11)})
    scalar_checks = 0
    for name, factor in fixtures.items():
        dimension = len(factor[0])
        for polynomial in polynomials:
            composed = compose(polynomial, factor)
            formal_means = [expectation(compose(derivative(polynomial, j), factor))
                            for j in range(3)]
            for k in range(dimension):
                lhs = sum(factor[j][k] * formal_means[j] for j in range(3))
                coordinate = [0] * dimension
                coordinate[k] = 1
                rhs = expectation(multiply(composed, {tuple(coordinate): Fraction(1)}))
                assert lhs == rhs, (name, polynomial, k, lhs, rhs)
                scalar_checks += 1
            if dimension == 0:
                # With zero producers the complete contracted correction is zero.
                assert all(not row for row in factor)
                assert expectation(composed) == polynomial.get((0, 0, 0), 0)
                scalar_checks += 1
    print(json.dumps({"status": "pass", "arithmetic": "exact rational",
                      "polynomials": len(polynomials), "fixtures": len(fixtures),
                      "scalar_checks": scalar_checks,
                      "trajectory_steps": 0}, sort_keys=True))


if __name__ == "__main__":
    main()
