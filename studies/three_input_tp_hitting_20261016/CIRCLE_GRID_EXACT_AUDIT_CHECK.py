"""Bounded deterministic audit: direct six-source Wick oracle and grid checks."""
import importlib.util
import itertools
import json
from functools import lru_cache
from pathlib import Path
import time

import numpy as np

START = time.monotonic()
SOURCE = Path(__file__).with_name('CIRCLE_GRID_EXACT.py')
spec = importlib.util.spec_from_file_location('candidate', SOURCE)
candidate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)
D = np.longdouble


def var(i, dimension):
    key = [0] * dimension
    key[i] = 1
    return {tuple(key): D(1)}


def psum(*polys):
    result = {}
    for p in polys:
        for key, value in p.items():
            result[key] = result.get(key, D(0)) + value
    return {key: value for key, value in result.items() if value != 0}


def pmul(p, q):
    result = {}
    for a, av in p.items():
        for b, bv in q.items():
            key = tuple(x + y for x, y in zip(a, b))
            result[key] = result.get(key, D(0)) + av * bv
    return {key: value for key, value in result.items() if value != 0}


def smul(s, p):
    return {key: s * value for key, value in p.items() if s * value != 0}


def wick(cov):
    @lru_cache(None)
    def moment(key):
        if not any(key):
            return D(1)
        if sum(key) % 2:
            return D(0)
        i = next(i for i, value in enumerate(key) if value)
        reduced = list(key)
        reduced[i] -= 1
        total = D(0)
        for j, multiplicity in enumerate(reduced):
            if multiplicity:
                smaller = reduced.copy()
                smaller[j] -= 1
                total += multiplicity * cov[i, j] * moment(tuple(smaller))
        return total
    return lambda p: sum((value * moment(key) for key, value in p.items()), D(0))


def direct(C, y, h):
    tau = D(2) * D(h) / D(3)
    S = (1 + 2 * C**2) / 3
    Q = (1 + 2 * S**2) / 3
    r = tau * Q @ y - y
    alpha = np.array([[2 * tau / 3 * ((sum(y) if a == c else 0)
                         + 2 * y[c] * S[a, c]) for c in range(3)] for a in range(3)])
    g0 = [var(a, 3) for a in range(3)]
    g02 = [pmul(g, g) for g in g0]
    Y0 = psum(*(smul(y[a], g02[a]) for a in range(3)))
    E0 = wick(S)
    V = np.array([[4 * tau**2 / 27 * E0(pmul(pmul(g0[a], g0[b]), pmul(Y0, Y0)))
                   for b in range(3)] for a in range(3)])
    lower = np.zeros((6, 6), dtype=D)
    lower[:3, :3], lower[3:, 3:] = C, V
    E1 = wick(lower)
    X = [var(a, 6) for a in range(3)]
    U = [var(a + 3, 6) for a in range(3)]
    X2 = [pmul(x, x) for x in X]
    P = []
    for a in range(3):
        pieces = [X[a]]
        for b in range(3):
            pieces.append(smul(-2 * tau * C[a, b] * r[b], pmul(X[b], U[b])))
            for c in range(3):
                pieces.append(smul(-2 * tau / 3 * C[a, b] * r[b] * alpha[b, c],
                                   pmul(X[b], X2[c])))
        P.append(psum(*pieces))
    P2 = [pmul(p, p) for p in P]
    cross = np.array([[E1(pmul(X2[b], P2[a])) / 3 for a in range(3)] for b in range(3)])
    newer = np.array([[E1(pmul(P2[a], P2[b])) / 3 for b in range(3)] for a in range(3)])
    gamma = np.array([[-tau * r[b] * (4 * C[a, b] * E1(pmul(X[b], P[a])) / 3
                                           + cross[b, a]) for b in range(3)] for a in range(3)])
    upper = np.block([[S, cross], [cross.T, newer]])
    E2 = wick(upper)
    G = [var(a, 6) for a in range(3)]
    G2 = [pmul(g, g) for g in G]
    Y = psum(*(smul(y[a], G2[a]) for a in range(3)))
    R = psum(*(smul(y[a] - r[a], G2[a]) for a in range(3)))
    Z = [psum(var(a + 3, 6), *(smul(2 * tau / 3 * gamma[a, b], pmul(G[b], Y))
                             for b in range(3))) for a in range(3)]
    f = np.array([tau / 3 * E2(pmul(R, pmul(z, z))) for z in Z])
    return {'f': f, 'lower_reverse_covariance_scaled': V,
            'upper_cross': cross, 'upper_new': newer, 'gamma': gamma}


result = {'built_in_validation': candidate.validation()}
records, C, y = candidate.grid(D)
records64, C64, y64 = candidate.grid(np.float64)
assert [(r['i'], r['j'], r['y1'], r['y2'], r['y3']) for r in records] == [
       (r['i'], r['j'], r['y1'], r['y2'], r['y3']) for r in records64]
result['independently_generated_gram_max_abs_difference'] = float(abs(C - C64).max())
base = candidate.two_steps(C, y, '.1', D)
lo = candidate.two_steps(C64, y64, '.1', np.float64)
result['float64_longdouble_prediction_max_abs'] = float(abs(lo['f'] - base['f']).max())
result['float64_longdouble_loss_max_abs'] = float(abs(lo['loss'] - base['loss']).max())
result['hitting_decisions_equal'] = bool(np.array_equal(
    lo['loss'].min(axis=1) <= .1999, base['loss'].min(axis=1) <= D('.1999')))
assert result['float64_longdouble_prediction_max_abs'] < 1e-12
assert result['hitting_decisions_equal']

# Independently materialize the complete requested ordered grid.
full = {(i, j, labels) for i in range(1, 32) for j in range(1, 32) if i != j
        for labels in itertools.product((-1, 1), repeat=3)}
expanded = set()
for record in records:
    i, j = record['i'], record['j']
    labels = (record['y1'], record['y2'], record['y3'])
    for sign in (-1, 1):
        z = tuple(sign * a for a in labels)
        expanded.add((i, j, z))
        expanded.add((j, i, (z[0], z[2], z[1])))
assert expanded == full
result['representatives'] = len(records)
result['expanded_unique_cases'] = len(expanded)
result['minimum_pair_determinant'] = float(min(abs(np.sin(D('.2') * j)) for j in range(1, 32)))

# Full reduced batch: both orbit-generating symmetries.
neg = candidate.two_steps(C, -y, '.1', D)
perm = [0, 2, 1]
swapped = candidate.two_steps(C[:, perm][:, :, perm], y[:, perm], '.1', D)
result['full_batch_global_sign_error'] = float(abs(base['f'] + neg['f']).max())
result['full_batch_swap_error'] = float(abs(swapped['f'] - base['f'][:, :, perm]).max())
assert max(result['full_batch_global_sign_error'], result['full_batch_swap_error']) < 1e-14

chosen = [0, 59, 605, 1859]
direct_errors = {}
for index in chosen:
    check = direct(C[index], y[index], '.1')
    for key, value in check.items():
        target = base[key][index, 2] if key == 'f' else base[key][index]
        error = float(abs(value - target).max())
        direct_errors[key] = max(direct_errors.get(key, 0.), error)
assert max(direct_errors.values()) < 1e-14
result['six_source_direct_oracle_errors'] = direct_errors

# All sample permutations and individual input sign flips on fixed cases.
error = 0.
Cs, ys, fs = C[chosen], y[chosen], base['f'][chosen]
for perm in itertools.permutations(range(3)):
    perm = list(perm)
    current = candidate.two_steps(Cs[:, perm][:, :, perm], ys[:, perm], '.1', D)['f']
    error = max(error, float(abs(current - fs[:, :, perm]).max()))
for signs in itertools.product((-1, 1), repeat=3):
    d = np.array(signs)
    current = candidate.two_steps(Cs * d[None, :, None] * d[None, None, :], ys, '.1', D)['f']
    error = max(error, float(abs(current - fs).max()))
assert error < 1e-14
result['selected_all_permutations_input_signs_error'] = error

S = (1 + 2 * C**2) / 3
upper = np.concatenate((np.concatenate((S, base['upper_cross']), axis=2),
                        np.concatenate((base['upper_cross'].transpose(0, 2, 1), base['upper_new']), axis=2)), axis=1)
for name, cov in [('input', C), ('lower_reverse', base['lower_reverse_covariance_scaled']), ('upper', upper)]:
    eigenvalues = np.linalg.eigvalsh(np.asarray(cov, dtype=np.float64))
    scale = np.maximum(1., abs(cov).max(axis=(1, 2)).astype(np.float64))
    minimum = float((eigenvalues[:, 0] / scale).min())
    assert minimum > -1e-12
    result[name + '_min_scaled_eigenvalue'] = minimum
result['input_rank_two_null_eigenvalue_max_abs'] = float(abs(np.linalg.eigvalsh(np.asarray(C, dtype=np.float64))[:, 0]).max())
assert result['input_rank_two_null_eigenvalue_max_abs'] < 1e-14
result['remaining_prescribed_steps'] = []
for halving in range(1, 6):
    h = D('.1') / 2**halving
    precise = candidate.two_steps(C, y, h, D)
    ordinary = candidate.two_steps(C64, y64, h, np.float64)
    error = float(abs(precise['f'] - ordinary['f']).max())
    loss_error = float(abs(precise['loss'] - ordinary['loss']).max())
    same_hits = np.array_equal(precise['loss'].min(axis=1) <= D('.1999'),
                               ordinary['loss'].min(axis=1) <= .1999)
    kernel = (11 + 8 * C**2 + 8 * C**4) / 27
    first = (2 * h / 3) * np.sum(kernel * y[:, None, :], axis=2)
    first_error = float(abs(first - precise['f'][:, 1]).max())
    upper = np.concatenate((np.concatenate((S, precise['upper_cross']), axis=2),
                            np.concatenate((precise['upper_cross'].transpose(0, 2, 1), precise['upper_new']), axis=2)), axis=1)
    eigenvalues = np.linalg.eigvalsh(np.asarray(upper, dtype=np.float64))
    covariance_scale = np.maximum(1., abs(upper).max(axis=(1, 2)).astype(np.float64))
    eigen_min = float((eigenvalues[:, 0] / covariance_scale).min())
    assert error < 1e-12 and loss_error < 1e-12 and same_hits
    assert first_error < 1e-14 and eigen_min > -1e-12
    result['remaining_prescribed_steps'].append({
        'h': str(h), 'prediction_max_abs': error, 'loss_max_abs': loss_error,
        'independent_first_step_error': first_error,
        'same_hitting_decisions': bool(same_hits),
        'upper_min_scaled_eigenvalue': eigen_min})
result['seconds'] = time.monotonic() - START
result['numpy'] = np.__version__
result['longdouble_mantissa_bits'] = np.finfo(D).nmant
print(json.dumps(result, indent=2))
