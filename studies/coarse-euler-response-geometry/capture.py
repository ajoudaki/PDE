"""Check a sufficient attraction-ball condition at predetermined states of dense GD."""
import argparse
import hashlib
import json
import os
import platform
from pathlib import Path

import numpy as np
import scipy

from experiment import X, Y, features, update


STEPS = (13, 24, 48, 96, 192, 384, 768)
RADII = np.logspace(-12, 0, 121)
SLOPE = 4 / (3 * np.sqrt(3))  # Lipschitz constant of tanh prime.


def rms(values):
    return np.sqrt(np.mean(values**2, axis=0))


def clipping_bound(values, size):
    """Bound rms(values * derivative_change) given its rms size and unit supremum."""
    scale = rms(values)
    levels = scale * np.array([0., .5, 1., 2., 4., 8., 16., 32.])
    tails = [rms(np.maximum(np.abs(values) - t, 0)) for t in levels]
    return np.min(levels[:, None] * size + np.array(tails)[:, None], axis=0)


def certificate(W, W_initial, w, Q, V, e, d):
    n = len(w)
    B = w[:, None] * (1 - V**2)
    U = W.T @ B
    C = U * (1 - Q**2)
    gram = (V.T @ V / n + (B.T @ B / n) * (Q.T @ Q / n)
            + (C.T @ C / n) * (X.T @ X))
    eig = np.linalg.eigvalsh(gram)
    if eig[0] < -1e-10:
        raise ArithmeticError('Tangent Gram fails PSD check')
    tangent = np.sqrt(eig[-1])
    mu = min(eig[0], 2 / d - eig[-1])
    W_upper = 6 + np.linalg.norm(W - W_initial)
    size_h = (W_upper + 1) * RADII
    size_b = RADII + clipping_bound(w, np.minimum(1, SLOPE * size_h))
    squared_variation = np.zeros_like(RADII)
    for col in range(X.shape[1]):
        rms_b = rms(B[:, col])
        size_u = W_upper * size_b + RADII * (rms_b + size_b)
        size_c = size_u + clipping_bound(U[:, col], np.minimum(1, SLOPE * RADII))
        size_middle = size_b + rms_b * RADII
        squared_variation += size_h**2 + size_middle**2 + size_c**2
    delta = np.sqrt(squared_variation)
    alpha = mu - delta * (2 * tangent + delta)
    capacity = RADII * alpha / (tangent + delta)
    j = np.argmax(capacity)
    residual = np.linalg.norm(e)
    pass_ratio = residual / capacity[j] if capacity[j] > 0 else None
    return dict(spectrum=eig.tolist(), residual=residual, W_upper=W_upper, mu=mu,
                selected_radius=RADII[j], tangent_variation=delta[j], alpha=alpha[j],
                contraction=1-d*alpha[j], residual_capacity=capacity[j], pass_ratio=pass_ratio,
                pass_with_margin=bool(pass_ratio is not None and pass_ratio < 1 - 1e-9
                                      and d*alpha[j] > 1e-9),
                rms_w=rms(w), rms_b=rms(B).tolist(), rms_u=rms(U).tolist())


def run(n, d, seed, run1_dir):
    rng = np.random.default_rng(np.random.SeedSequence([n, seed]))
    A = rng.standard_normal((n, 2))
    W0 = np.asfortranarray(rng.standard_normal((n, n))) / np.sqrt(n)
    W = W0.copy(order='F')
    initial_norm = np.linalg.norm(W0, ord=2)
    if initial_norm >= 6 - 1e-9:
        raise ArithmeticError('Initial operator-norm premise failed')
    w = np.zeros(n)
    comparison = None
    if n == 512:
        saved = json.loads((run1_dir / f'w{n}-s{seed}.json').read_text())
        row, = [r for r in saved if r['mode'] == 'all' and abs(r['d']-d) < 1e-12]
        comparison = row['nodes']
    max_diff = 0.
    checkpoints = {}
    for k in range(STEPS[-1] + 1):
        Q, _, V = features(A, W)
        F = V.T @ w / n
        e = Y - F
        if not np.all(np.isfinite(e)):
            raise FloatingPointError('Invalid residual')
        if comparison and k < len(comparison):
            max_diff = max(max_diff, np.max(np.abs(F - comparison[k]['F'])))
        if k in STEPS:
            checkpoints[k] = certificate(W, W0, w, Q, V, e, d)
        if k < STEPS[-1]:
            A, W, w, _, _ = update(A, W, w, d, 'all', Q, V, e, overwrite=True)
    if max_diff > 1e-8:
        raise ArithmeticError('Stored prefix comparison failed')
    return dict(n=n, d=d, seed=seed, measured_initial_operator_norm=initial_norm,
                max_comparison_error=max_diff if comparison else None, checkpoints=checkpoints)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    generated = Path(__file__).resolve().parents[2] / 'data/generated/coarse-euler-response-geometry'
    if args.output.exists():
        raise FileExistsError(args.output)
    rows = []
    for n in (512, 1024):
        for d in (.075, .15):
            row = run(n, d, 47, generated / 'run1')
            rows.append(row)
            print(n, d, [(k, a['pass_with_margin']) for k, a in row['checkpoints'].items()], flush=True)
    provenance = {p: hashlib.sha256(Path(__file__).with_name(p).read_bytes()).hexdigest()
                  for p in ('capture.py', 'experiment.py')}
    result = dict(rows=rows, python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                  openblas_threads=os.environ.get('OPENBLAS_NUM_THREADS'), sha256=provenance)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')


if __name__ == '__main__':
    main()
