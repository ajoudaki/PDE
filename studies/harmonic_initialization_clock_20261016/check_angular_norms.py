"""Exact arithmetic check of the angular normalization used in the compiler.

Run from the repository root with Python's standard library. This is an
algebraic consistency check, not a neural-training experiment or a proof.
"""

from fractions import Fraction
from math import prod


def add(a, b):
    result = [Fraction(0)] * max(len(a), len(b))
    for coefficients in (a, b):
        for index, value in enumerate(coefficients):
            result[index] += value
    return result


def multiply(a, b):
    result = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def sphere_moment(degree, dimension):
    if degree % 2:
        return Fraction(0)
    return prod(
        (Fraction(2 * i + 1, dimension + 2 * i) for i in range(degree // 2)),
        start=Fraction(1),
    )


def gegenbauer(degree, parameter):
    previous = [Fraction(1)]
    if degree == 0:
        return previous
    current = [Fraction(0), 2 * parameter]
    for k in range(1, degree):
        following = add(
            [Fraction(0)] + [2 * (k + parameter) * x / (k + 1) for x in current],
            [-(k + 2 * parameter - 1) * x / (k + 1) for x in previous],
        )
        previous, current = current, following
    return current


def main():
    checks = 0
    for dimension in range(3, 9):
        for lower_degree in range(7):
            weight = [Fraction(1)]
            for _ in range(lower_degree):
                weight = multiply(weight, [Fraction(1), Fraction(0), Fraction(-1)])
            norm = prod(
                (Fraction(2 * i + dimension - 1, 2 * i + dimension)
                 for i in range(lower_degree)), start=Fraction(1)
            )
            parameter = Fraction(2 * lower_degree + dimension - 2, 2)
            for degree in range(7):
                polynomial = gegenbauer(degree, parameter)
                squared = multiply(weight, multiply(polynomial, polynomial))
                integral = sum(
                    (value * sphere_moment(k, dimension)
                     for k, value in enumerate(squared)), start=Fraction(0)
                )
                assert integral == norm, (dimension, lower_degree, degree, integral, norm)
                norm *= ((degree + 2 * parameter) * (degree + parameter)
                         / ((degree + 1) * (degree + parameter + 1)))
                checks += 1
    print(f"PASS: {checks} exact rational angular norms; d=3..8, l,s=0..6")


if __name__ == "__main__":
    main()
