"""Exact arithmetic check of the initial-comparator drift counterexample.

Python standard library only. No random sampling or neural training is performed.
The program evaluates one fixed rational dataset and checks independent Gaussian
moment formulas against recursive Wick pairings before printing exact results.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product


def matmul(a, b):
    return [
        [sum((a[i][k] * b[k][j] for k in range(3)), F(0)) for j in range(3)]
        for i in range(3)
    ]


def trace(a):
    return sum((a[i][i] for i in range(3)), F(0))


def diagonal(v):
    return [[v[i] if i == j else F(0) for j in range(3)] for i in range(3)]


def inverse(a):
    augmented = [
        list(row) + [F(i == j) for j in range(3)] for i, row in enumerate(a)
    ]
    for i in range(3):
        pivot = next(j for j in range(i, 3) if augmented[j][i])
        augmented[i], augmented[pivot] = augmented[pivot], augmented[i]
        scale = augmented[i][i]
        augmented[i] = [value / scale for value in augmented[i]]
        for j in range(3):
            if j != i:
                scale = augmented[j][i]
                augmented[j] = [
                    value - scale * pivot_value
                    for value, pivot_value in zip(augmented[j], augmented[i])
                ]
    return [row[3:] for row in augmented]


def determinant(a):
    return (
        a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
        - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
        + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
    )


def assert_positive_definite(a):
    assert a[0][0] > 0
    assert a[0][0] * a[1][1] - a[0][1] ** 2 > 0
    assert determinant(a) > 0


def wick_factory(covariance):
    @lru_cache(None)
    def pairings(indices):
        if not indices:
            return F(1)
        first = indices[0]
        return sum(
            (
                covariance[first][indices[j]]
                * pairings(indices[1:j] + indices[j + 1 :])
                for j in range(1, len(indices))
            ),
            F(0),
        )

    def moment(indices):
        return pairings(tuple(sorted(indices)))

    return moment


def mixed_six_formula(covariance, a, b, c, d):
    """E[X_a X_b X_c^2 X_d^2], independently grouped by pair type."""
    r = covariance
    return (
        r[a][b] * (r[c][c] * r[d][d] + 2 * r[c][d] ** 2)
        + 2 * r[a][c] * r[b][c] * r[d][d]
        + 2 * r[a][d] * r[b][d] * r[c][c]
        + 4 * r[c][d] * (r[a][c] * r[b][d] + r[a][d] * r[b][c])
    )


def calculate(inputs, labels):
    y = [F(value) for value in labels]
    c = [[sum((u * v for u, v in zip(x, z)), F(0)) for z in inputs] for x in inputs]
    assert all(c[i][i] == 1 for i in range(3))
    assert all(abs(c[i][j]) < 1 for i in range(3) for j in range(i))
    s = [[(1 + 2 * value**2) / 3 for value in row] for row in c]
    q = [[(1 + 2 * value**2) / 3 for value in row] for row in s]
    assert_positive_definite(s)
    assert_positive_definite(q)
    q_inverse = inverse(q)
    v = [sum((q_inverse[i][j] * y[j] for j in range(3)), F(0)) for i in range(3)]
    assert all(sum(q[i][j] * v[j] for j in range(3)) == y[i] for i in range(3))

    wick_z = wick_factory(s)
    wick_x = wick_factory(c)
    mixed = [
        [
            sum(
                (y[i] * v[j] * wick_z([i, i, j, j, a, b]) for i, j in product(range(3), repeat=2)),
                F(0),
            )
            for b in range(3)
        ]
        for a in range(3)
    ]

    # Independent Gaussian integration-by-parts formula for all nine entries.
    a_y = diagonal(y)
    a_v = diagonal(v)
    sy = matmul(s, a_y)
    sv = matmul(s, a_v)
    sys = matmul(sy, s)
    svs = matmul(sv, s)
    sysvs = matmul(matmul(sys, a_v), s)
    svsys = matmul(matmul(svs, a_y), s)
    quadratic_product = trace(sy) * trace(sv) + 2 * trace(matmul(sy, sv))
    for a, b in product(range(3), repeat=2):
        by_parts = (
            s[a][b] * quadratic_product
            + 2 * sys[a][b] * trace(sv)
            + 2 * svs[a][b] * trace(sy)
            + 4 * (sysvs[a][b] + svsys[a][b])
        )
        assert mixed[a][b] == by_parts

    raw_w = sum(
        (y[a] * y[b] * s[a][b] * mixed[a][b] for a, b in product(range(3), repeat=2)),
        F(0),
    )

    # Independent three-quadratic-form trace identity.
    t = matmul(matmul(a_y, s), a_y)
    st = matmul(s, t)
    trace_w = (
        trace(sy) * trace(sv) * trace(st)
        + 2
        * (
            trace(matmul(sy, sv)) * trace(st)
            + trace(matmul(sy, st)) * trace(sv)
            + trace(matmul(sv, st)) * trace(sy)
        )
        + 8 * trace(matmul(matmul(sy, sv), st))
    )
    assert raw_w == trace_w

    def alpha(coefficient):
        total = sum(coefficient)
        return [
            [F(2, 3) * (2 * coefficient[j] * s[a][j] + (a == j) * total) for j in range(3)]
            for a in range(3)
        ]

    alpha_v = alpha(v)
    alpha_y = alpha(y)
    for a, b, j, ell in product(range(3), repeat=4):
        assert wick_x([a, b, j, j, ell, ell]) == mixed_six_formula(c, a, b, j, ell)

    j_w = F(16, 81) * raw_w
    j_a_covariance = F(64, 243) * sum(
        (y[a] * y[b] * c[a][b] ** 2 * mixed[a][b] for a, b in product(range(3), repeat=2)),
        F(0),
    )
    j_a_response = F(16, 81) * sum(
        (
            y[a]
            * y[b]
            * c[a][b]
            * alpha_v[a][j]
            * alpha_y[b][ell]
            * wick_x([a, b, j, j, ell, ell])
            for a, b, j, ell in product(range(3), repeat=4)
        ),
        F(0),
    )
    response_swapped = F(16, 81) * sum(
        (
            y[a]
            * y[b]
            * c[a][b]
            * alpha_y[a][j]
            * alpha_v[b][ell]
            * mixed_six_formula(c, a, b, j, ell)
            for a, b, j, ell in product(range(3), repeat=4)
        ),
        F(0),
    )
    assert j_a_response == response_swapped
    q_y = [sum((q[i][j] * y[j] for j in range(3)), F(0)) for i in range(3)]
    first_step_ratio = 1 - sum(y[i] * q_y[i] for i in range(3)) ** 2 / (
        sum(value**2 for value in y) * sum(value**2 for value in q_y)
    )
    return {
        "C": c,
        "S": s,
        "Q": q,
        "v": v,
        "raw_W": raw_w,
        "J_W": j_w,
        "J_A_covariance": j_a_covariance,
        "J_A_response": j_a_response,
        "J_A_total": j_a_covariance + j_a_response,
        "J_total": j_w + j_a_covariance + j_a_response,
        "best_first_step_ratio": first_step_ratio,
    }


def main():
    inputs = [
        (F(1), F(0), F(0)),
        (F(99, 101), F(20, 101), F(0)),
        (F(12, 13), F(5, 13), F(0)),
    ]
    positive = calculate(inputs, (5, 2, 5))
    mixed = calculate(inputs, (1, -1, 1))
    assert positive["raw_W"] == F(-169361800592667735014221110893712, 4325359167389214375463036475)
    assert positive["J_total"] == F(
        -217894916707077663123211439053321382113792,
        29595980135107476758563310413685252475,
    )
    assert mixed["J_total"] == F(
        -82090283624401412844075123916527987409600,
        625 * 10654552848638691633082791748926690891,
    )
    assert mixed["best_first_step_ratio"] == F(
        14553735940378864854581240024, 16234875893624841953371905227
    )
    assert positive["J_total"] < 0
    assert mixed["J_total"] < 0
    assert mixed["best_first_step_ratio"] > F(1, 2)
    print("PASS: exact unit inputs; no parallel/antiparallel pair; S,Q positive definite; Qv=y.")
    print("PASS: 9 Wick/Stein weighted-moment identities; triple-quadratic Wick/trace identity.")
    print("PASS: 81 mixed sixth-moment identities; swapped-source response identity.")
    print("Loss normalization: ||f-y||^2/3; D is the h^2 coefficient in H_2-H_0.")
    print("inputs =", inputs)
    for name in ("C", "S", "Q"):
        print(name, "=", positive[name])
    for labels, result in [((5, 2, 5), positive), ((1, -1, 1), mixed)]:
        print("labels =", labels)
        for name, value in result.items():
            if name not in ("C", "S", "Q"):
                print(name, "=", value)
                if isinstance(value, F):
                    print(name + "_decimal =", float(value))
    print("Conclusion: the full initial-comparator pairing y^T E[g_0 D] is strictly negative.")
    print("No conclusion about failure of constant-step half-loss reachability follows.")


if __name__ == "__main__":
    main()
