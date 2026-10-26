"""Exact rational population TP calculation, not a finite-width simulation.

Run with --rho 1/2 --sign -1 --step 1/100 --label 1 [--full].
The two response times are after the first and second simultaneous Euler
updates. Loss is (r_1**2+r_2**2)/2; both activations are the raw square.
Only Python's standard library is used. All arithmetic is exact.
"""

from fractions import Fraction as Q
from functools import lru_cache
import argparse
import json


class Poly:
    def __init__(self, n, terms=None):
        self.n = n
        self.terms = {a: Q(c) for a, c in (terms or {}).items() if c}

    @classmethod
    def constant(cls, n, c):
        return cls(n, {(0,) * n: Q(c)})

    @classmethod
    def variable(cls, n, i):
        a = [0] * n
        a[i] = 1
        return cls(n, {tuple(a): 1})

    def coerce(self, other):
        return other if isinstance(other, Poly) else Poly.constant(self.n, other)

    def __add__(self, other):
        other = self.coerce(other)
        out = dict(self.terms)
        for a, c in other.terms.items():
            out[a] = out.get(a, 0) + c
        return Poly(self.n, out)

    __radd__ = __add__

    def __neg__(self):
        return Poly(self.n, {a: -c for a, c in self.terms.items()})

    def __sub__(self, other):
        return self + -self.coerce(other)

    def __mul__(self, other):
        other = self.coerce(other)
        out = {}
        for a, c in self.terms.items():
            for b, d in other.terms.items():
                ab = tuple(x + y for x, y in zip(a, b))
                out[ab] = out.get(ab, 0) + c * d
        return Poly(self.n, out)

    __rmul__ = __mul__

    def __pow__(self, power):
        assert power >= 0
        result = Poly.constant(self.n, 1)
        for _ in range(power):
            result = result * self
        return result

    def derivative(self, i):
        out = {}
        for a, c in self.terms.items():
            if a[i]:
                b = list(a)
                b[i] -= 1
                out[tuple(b)] = c * a[i]
        return Poly(self.n, out)


def wick(cov):
    """Finite Gaussian pairing rule, including singular covariances."""
    cov = tuple(tuple(Q(x) for x in row) for row in cov)

    @lru_cache(None)
    def moment(alpha):
        if not any(alpha):
            return Q(1)
        if sum(alpha) % 2:
            return Q(0)
        i = next(i for i, a in enumerate(alpha) if a)
        remaining = list(alpha)
        remaining[i] -= 1
        out = Q(0)
        for j, count in enumerate(remaining):
            if count and cov[i][j]:
                rest = remaining.copy()
                rest[j] -= 1
                out += count * cov[i][j] * moment(tuple(rest))
        return out

    return lambda p: sum((c * moment(a) for a, c in p.terms.items()), Q(0))


def block_cov(a, b, c):
    """[[a,b],[b^T,c]]."""
    return [list(a[i]) + list(b[i]) for i in range(len(a))] + [
        [b[j][i] for j in range(len(a))] + list(c[i]) for i in range(len(c))
    ]


def gram(polynomials, evaluate):
    return [[evaluate(p * q) for q in polynomials] for p in polynomials]


def psd_exact(matrix):
    """Exact symmetric elimination; works for singular PSD matrices."""
    a = [list(map(Q, row)) for row in matrix]
    for i in range(len(a)):
        assert a[i][i] >= 0, (i, "negative pivot")
        if a[i][i] == 0:
            assert all(a[i][j] == 0 for j in range(i, len(a)))
            continue
        for j in range(i + 1, len(a)):
            for k in range(j, len(a)):
                a[j][k] -= a[i][j] * a[i][k] / a[i][i]
                a[k][j] = a[j][k]
    return True


def compute(rho, sign, step, label=Q(1)):
    rho, step, label = map(Q, (rho, step, label))
    assert -1 < rho < 1 and sign in (-1, 1)
    sigma = (1, sign)
    c = 1 + 2 * rho**2
    b = 9 + 2 * c**2
    a = step * label
    e = 1 - step * (27 + sign * b)
    kappa = a**2 * e
    R = [[Q(1), rho], [rho, Q(1)]]
    C = [[Q(3), c], [c, Q(3)]]
    D = [[9 + 3 * sign, 2 * sign * c], [2 * c, 3 + 9 * sign]]
    td = 405 + (1 + 2 * sign) * (81 + 36 * c**2)
    to = (270 + 162 * sign) * c + 12 * sign * c**3
    T = [[td, to], [to, td]]

    def bottom(n):
        u = [Poly.variable(n, i) for i in range(2)]
        xi = [Poly.variable(n, 2 + i) for i in range(2)]
        r = [xi[i] + sum(D[i][j] * u[j]**2 for j in range(2)) for i in range(2)]
        f = [u[i] + 4 * kappa * sum(
            sigma[j] * R[i][j] * u[j] * r[j] for j in range(2)
        ) for i in range(2)]
        return u, r, f

    zero = [[Q(0)] * 2 for _ in range(2)]
    eval_bottom4 = wick(block_cov(R, zero, T))
    u, r, f = bottom(4)
    M = [[eval_bottom4(u[i]**2 * f[j]**2) for j in range(2)] for i in range(2)]
    N = [[eval_bottom4(f[i]**2 * f[j]**2) for j in range(2)] for i in range(2)]
    J = [[eval_bottom4((f[j]**2).derivative(2 + i)) for j in range(2)] for i in range(2)]
    B = [[J[i][j] + 2 * kappa * sigma[i] * M[i][j] for j in range(2)] for i in range(2)]

    # Independent closed low-degree formula checks.
    A, B0, t = Q(9 + 3 * sign), 2 * sign * c, 4 * kappa
    ud = A * (3 + 3 * rho**2) + B0 * (1 + 5 * rho**2)
    uo = 6 * A * rho + B0 * (4 * rho + 2 * rho**3)
    jd, jo = 2 * t * (1 + t * ud), 2 * t * rho * (rho + t * uo)
    assert J == [[jd, jo], [sign * jo, sign * jd]]
    ld = A * (15 + 9 * rho**2 + 6 * rho**4) + B0 * (3 + 27 * rho**2)
    lo = A * (3 + 27 * rho**2) + B0 * (3 + 21 * rho**2 + 6 * rho**4)
    sd = (A**2 * (105 + 105 * rho**2 + 210 * rho**4)
          + 2 * A * B0 * (15 + 249 * rho**2 + 132 * rho**4 + 24 * rho**6)
          + B0**2 * (9 + 177 * rho**2 + 234 * rho**4)
          + td * (3 + rho**2 + 2 * rho**4) + 6 * sign * to * rho**2)
    so = (A**2 * (15 + 285 * rho**2 + 120 * rho**4)
          + 2 * A * B0 * (9 + 237 * rho**2 + 174 * rho**4)
          + B0**2 * (15 + 189 * rho**2 + 192 * rho**4 + 24 * rho**6)
          + td * (1 + 5 * rho**2) + 6 * sign * to * rho**2)
    md, mo = 3 + 2 * t * ld + t**2 * sd, c + 2 * t * lo + t**2 * so
    assert M == [[md, mo], [mo, md]]

    top_cov = block_cov(C, M, N)
    eval_top = wick(top_cov)
    v = [Poly.variable(4, i) for i in range(2)]
    g = [Poly.variable(4, i + 2) for i in range(2)]
    p = v[0]**2 + sign * v[1]**2
    z = [g[j] + p * sum(B[i][j] * v[i] for i in range(2)) for j in range(2)]
    K = [[eval_top(p**2 * v[i] * z[j]) for j in range(2)] for i in range(2)]
    L = [[eval_top(p**2 * z[i] * z[j]) for j in range(2)] for i in range(2)]
    pv = [[eval_top(p * v[i] * v[j]) for j in range(2)] for i in range(2)]
    p2 = 54 + 2 * sign * b
    E = [[2 * sigma[i] * M[i][j]
          + 4 * sigma[i] * sum(B[k][j] * pv[i][k] for k in range(2))
          + p2 * B[i][j] for j in range(2)] for i in range(2)]
    for i in range(2):
        for j in range(2):
            assert E[i][j] == eval_top((p * z[j]).derivative(i))
            assert eval_top((p * z[j]).derivative(i + 2)) == (
                3 * (1 + sign) if i == j else 0)

    top_responses = [v[0]**2, v[1]**2, z[0]**2, z[1]**2,
                     2 * a * p * v[0], 2 * a * p * v[1],
                     2 * a * (1 + e) * p * z[0], 2 * a * (1 + e) * p * z[1]]
    top_gram = gram(top_responses, eval_top)

    reverse_cov = block_cov(T, K, L)
    bottom_cov = block_cov(R, [[Q(0)] * 4 for _ in range(2)], reverse_cov)
    eval_bottom6 = wick(bottom_cov)
    u, r, f = bottom(6)
    eta = [Poly.variable(6, 4 + i) for i in range(2)]
    rnew = [eta[j] + sum(u[i]**2 * (E[i][j] + 2 * kappa * sigma[i] * K[i][j])
                         for i in range(2)) + 3 * (1 + sign) * f[j]**2
            for j in range(2)]
    bottom_responses = [u[0]**2, u[1]**2, f[0]**2, f[1]**2,
                        4 * a * u[0] * r[0], 4 * a * u[1] * r[1],
                        4 * a * (1 + e) * f[0] * rnew[0],
                        4 * a * (1 + e) * f[1] * rnew[1]]
    bottom_gram = gram(bottom_responses, eval_bottom6)

    d0 = 16 * a**2 * (td + 15 * A**2 + (2 * A * B0 + B0**2) * (3 + 12 * rho**2))
    o0 = 16 * a**2 * (rho * to + sign * (30 * A * B0 * rho
                         + (A**2 + B0**2) * (9 * rho + 6 * rho**3)))
    assert bottom_gram[4][4] == d0 and bottom_gram[4][5] == o0
    for name, matrix in (("bottom", bottom_gram), ("top", top_gram)):
        for i in range(4):
            for j in range(4, 8):
                assert matrix[i][j] == 0, (name, "mixed parity")
        for i in range(8):
            for j in range(8):
                assert matrix[i][j] == matrix[i ^ 1][j ^ 1], (name, "exchange")
        psd_exact(matrix)
    psd_exact(top_cov)
    psd_exact(bottom_cov)
    return dict(rho=rho, sign=sign, step=step, label=label, e=e, kappa=kappa,
                M=M, N=N, J=J, B=B, K=K, L=L, E=E,
                bottom_gram=bottom_gram, top_gram=top_gram)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rho", type=Q, default=Q(1, 2))
    parser.add_argument("--sign", type=int, choices=(-1, 1), default=1)
    parser.add_argument("--step", type=Q, default=Q(1, 100))
    parser.add_argument("--label", type=Q, default=Q(1))
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    result = compute(args.rho, args.sign, args.step, args.label)
    if args.full:
        print(json.dumps(result, default=str, indent=2))
    else:
        print("PASS: exact rational Wick algebra, derivative returns, sample exchange,")
        print("zero mixed forward/backward blocks, and positive semidefinite source/response Grams.")
        print(f"rho={args.rho}, s={args.sign}, h={args.step}, Y={args.label}")
        print("No sampled neurons, finite-width network, or training simulation was used.")
