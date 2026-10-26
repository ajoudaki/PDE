"""Polynomial-exact Gaussian integration through two raw population Euler updates.

No neurons or weight matrices are sampled. Coefficients are batched over data
configurations; all Gaussian expectations use the finite Wick recurrence.
Floating-point arithmetic (float64 or longdouble) is the only approximation.
Scientific source: selected explicit TP RESULT.md (3)--(11).
"""

import argparse
import csv
from functools import lru_cache
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import platform
import time

import numpy as np


ZERO = (0, 0, 0)


def variable(i):
    key = list(ZERO)
    key[i] = 1
    return {tuple(key): 1}


def add(*polys):
    out = {}
    for p in polys:
        for key, value in p.items():
            out[key] = out.get(key, 0) + value
    return out


def scale(p, a):
    return {key: a * value for key, value in p.items()}


def mul(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            key = tuple(u + v for u, v in zip(a, b))
            out[key] = out.get(key, 0) + x * y
    return out


def derivative(p, i):
    out = {}
    for key, value in p.items():
        if key[i]:
            lower = list(key)
            lower[i] -= 1
            out[tuple(lower)] = key[i] * value
    return out


class Wick:
    """Batched three-dimensional Gaussian moment evaluator, singular-safe."""

    def __init__(self, cov):
        self.cov = cov
        self.moment = lru_cache(None)(self._moment)

    def _moment(self, powers):
        if not sum(powers):
            return 1
        if sum(powers) % 2:
            return 0
        i = next(i for i, count in enumerate(powers) if count)
        rest = list(powers)
        rest[i] -= 1
        out = 0
        for j, count in enumerate(rest):
            if count:
                smaller = rest.copy()
                smaller[j] -= 1
                out = out + count * self.cov[:, i, j] * self.moment(tuple(smaller))
        return out

    def __call__(self, p):
        return sum(value * self.moment(key) for key, value in p.items())


def two_steps(C, y, h, dtype=np.float64):
    """Return f0,f1,f2, losses and exact-degree diagnostic covariance blocks.

    C is (batch,3,3), y is (batch,3). Physical h, not tau, is supplied.
    Integrate U=T1/sqrt(3) conditionally first. This reduces all remaining
    Wick contractions to three variables and avoids a six-variable expansion.
    """
    C = np.asarray(C, dtype=dtype)
    y = np.asarray(y, dtype=dtype)
    tau = dtype(2) * dtype(str(h)) / dtype(3)
    batch = len(y)
    X = [variable(i) for i in range(3)]
    X2 = [mul(v, v) for v in X]
    S = (1 + 2 * C**2) / 3
    Q = (1 + 2 * S**2) / 3
    Ew = Wick(S)
    Ex = Wick(C)
    f1 = tau * np.einsum('bij,bj->bi', Q, y)
    r = f1 - y
    alpha = np.empty((batch, 3, 3), dtype=dtype)
    for a, c in itertools.product(range(3), repeat=2):
        alpha[:, a, c] = 2 * tau / 3 * (
            (y.sum(axis=1) if a == c else 0) + 2 * y[:, c] * S[:, a, c])
    Y = add(*(scale(X2[c], y[:, c]) for c in range(3)))
    Y2 = mul(Y, Y)
    V = np.empty_like(C)
    for a, b in itertools.product(range(3), repeat=2):
        V[:, a, b] = 4 * tau**2 / 27 * Ew(mul(mul(X[a], X[b]), Y2))

    # P_a = u_a(X) + sum_b v_ab(X) U_b, U independent of X.
    u = [add(X[a], *(scale(mul(X[b], X2[c]),
                -2 * tau / 3 * C[:, a, b] * r[:, b] * alpha[:, b, c])
            for b, c in itertools.product(range(3), repeat=2))) for a in range(3)]
    v = [[scale(X[b], -2 * tau * C[:, a, b] * r[:, b])
          for b in range(3)] for a in range(3)]
    M = [[add(*(scale(mul(v[a][i], v[b][j]), V[:, i, j])
                for i, j in itertools.product(range(3), repeat=2)))
          for b in range(3)] for a in range(3)]
    u2 = [mul(z, z) for z in u]
    p2mean = [add(u2[a], M[a][a]) for a in range(3)]
    cross = np.empty_like(C)  # Cov(G_initial_b, G2_a).
    newer = np.empty_like(C)
    gamma = np.empty_like(C)
    for a, b in itertools.product(range(3), repeat=2):
        cross[:, b, a] = Ex(mul(X2[b], p2mean[a])) / 3
        gamma[:, a, b] = -tau * r[:, b] * (
            4 * C[:, a, b] * Ex(mul(X[b], u[a])) / 3 + cross[:, b, a])
        fourth = add(mul(u2[a], u2[b]), mul(u2[a], M[b][b]),
                     mul(u2[b], M[a][a]),
                     scale(mul(mul(u[a], u[b]), M[a][b]), 4),
                     mul(M[a][a], M[b][b]), scale(mul(M[a][b], M[a][b]), 2))
        newer[:, a, b] = Ex(fourth) / 3

    # Conditional Gaussian identities integrate G2 without a matrix inverse.
    R = add(*(scale(X2[c], y[:, c] - r[:, c]) for c in range(3)))
    RY = mul(R, Y)
    RY2 = mul(R, Y2)
    f2 = np.empty_like(y)
    for a in range(3):
        line = add(*(scale(X[b], gamma[:, a, b]) for b in range(3)))
        direct = sum((y[:, c] - r[:, c]) * (
            S[:, c, c] * newer[:, a, a] + 2 * cross[:, c, a]**2)
                     for c in range(3))
        mixed_poly = mul(RY, line)
        mixed = sum(cross[:, c, a] * Ew(derivative(mixed_poly, c)) for c in range(3))
        memory = Ew(mul(RY2, mul(line, line)))
        f2[:, a] = tau / 3 * (direct + 4 * tau / 3 * mixed + 4 * tau**2 / 9 * memory)
    f = np.stack([np.zeros_like(y), f1, f2], axis=1)
    loss = np.mean((f - y[:, None, :])**2, axis=2)
    return {'f': f, 'loss': loss, 'lower_reverse_covariance_scaled': V,
            'upper_cross': cross, 'upper_new': newer, 'gamma': gamma}


def grid(dtype=np.float64):
    angles = np.arange(1, 32, dtype=dtype) * dtype('0.2')
    records, grams, labels = [], [], []
    for i, j in itertools.combinations(range(31), 2):
        theta = np.array([0, angles[i], angles[j]], dtype=dtype)
        if min(abs(np.sin(theta[a] - theta[b]))
               for a, b in itertools.combinations(range(3), 2)) <= dtype('1e-12'):
            continue
        C = np.cos(theta[:, None] - theta[None, :])
        for y2, y3 in itertools.product((-1, 1), repeat=2):
            records.append({'i': i + 1, 'j': j + 1, 'alpha': float(theta[1]),
                            'beta': float(theta[2]), 'y1': 1, 'y2': y2, 'y3': y3})
            grams.append(C)
            labels.append((1, y2, y3))
    return records, np.array(grams), np.array(labels, dtype=dtype)


def validation():
    from fractions import Fraction
    source = Path(__file__).with_name('TWO_STEP_CERTIFICATE.py')
    spec = importlib.util.spec_from_file_location('exact_oracle', source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    f_exact, _ = module.evaluate(Fraction(57, 1000))
    out = two_steps(np.eye(3)[None], [[4, 1, 1]], '0.0855', np.longdouble)
    reference = np.array([np.longdouble(v.numerator) / np.longdouble(v.denominator)
                          for v in f_exact])
    error = float(np.max(abs(out['f'][0, 2] - reference)))
    assert error < 1e-14, error
    records, C, y = grid(np.longdouble)
    # Fixed difficult and generic cases, including rank-two input Grams.
    C, y = C[[0, 59, 605, 1859]], y[[0, 59, 605, 1859]]
    base = two_steps(C, y, '.1', np.longdouble)['f']
    sign = two_steps(C, -y, '.1', np.longdouble)['f']
    perm = [0, 2, 1]
    swapped = two_steps(C[:, perm][:, :, perm], y[:, perm], '.1', np.longdouble)['f']
    d = np.array([1, -1, 1])
    flipped = two_steps(C * d[None, :, None] * d[None, None, :], y, '.1', np.longdouble)['f']
    symmetry_error = float(max(np.max(abs(sign + base)),
                               np.max(abs(swapped - base[:, :, perm])),
                               np.max(abs(flipped - base))))
    assert symmetry_error < 1e-14, symmetry_error
    return {'rational_oracle_max_error': error, 'symmetry_max_error': symmetry_error,
            'grid_representatives': len(records)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--precision', choices=['float64', 'longdouble'], default='float64')
    parser.add_argument('--halvings', type=int, default=5)
    args = parser.parse_args()
    if args.out.exists():
        raise SystemExit('Output directory must be fresh.')
    args.out.mkdir(parents=True)
    start = time.monotonic()
    tests = validation()
    dtype = getattr(np, args.precision)
    records, C, y = grid(dtype)
    report = {'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'python': platform.python_version(), 'numpy': np.__version__,
              'precision': args.precision, 'longdouble_bits': np.finfo(np.longdouble).nmant,
              'validation': tests, 'representatives': len(records), 'expanded_cases': 4 * len(records),
              'target': .2, 'physical_steps': [], 'source': 'full_population_TP_no_finite_network'}
    with (args.out / 'prefix.csv').open('w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=list(records[0]) + ['h', 'step', 'f1', 'f2', 'f3', 'loss'])
        writer.writeheader()
        for j in range(args.halvings + 1):
            h = dtype('.1') / 2**j
            result = two_steps(C, y, h, dtype)
            assert np.isfinite(result['f']).all()
            best = result['loss'].min(axis=1)
            worst = int(best.argmax())
            summary = {'h': float(h), 'hits_by_two': int((best <= dtype('.2') - dtype('1e-4')).sum()),
                       'worst_best_loss': float(best[worst]), 'worst_case': records[worst],
                       'max_prediction_magnitude': float(abs(result['f']).max())}
            report['physical_steps'].append(summary)
            print(json.dumps(summary), flush=True)
            for k, record in enumerate(records):
                for step in range(3):
                    row = dict(record, h=float(h), step=step, loss=float(result['loss'][k, step]))
                    row.update({f'f{a + 1}': float(result['f'][k, step, a]) for a in range(3)})
                    writer.writerow(row)
            file.flush()
    report['wall_seconds'] = time.monotonic() - start
    report['exit_status'] = 0
    report['csv_sha256'] = hashlib.sha256((args.out / 'prefix.csv').read_bytes()).hexdigest()
    (args.out / 'summary.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'wall_seconds': report['wall_seconds'], 'validation': tests}), flush=True)


if __name__ == '__main__':
    main()
