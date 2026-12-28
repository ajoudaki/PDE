"""Measure descent, alignment, and path length for the canonical Euler update."""
import argparse
import hashlib
import json
import math
import os
import platform
from pathlib import Path

import numpy as np
import scipy

from experiment import X, Y, features, update


def run(width, scale, reference):
    step = 0.075 / scale**2
    target = scale * Y
    target_norm = np.linalg.norm(target)
    rng = np.random.default_rng(np.random.SeedSequence([width, 47]))
    A = rng.standard_normal((width, 2))
    W = np.asfortranarray(rng.standard_normal((width, width))) / np.sqrt(width)
    w = np.zeros(width)
    q, _, v = features(A, W)
    identity_error = comparison_error = 0.
    radius = 0.
    entry = None
    rows = []
    status = 'horizon'
    for k in range(round(36 / step) + 1):
        f = v.T @ w / width
        r = target - f
        r_norm = np.linalg.norm(r)
        if reference and k < len(reference):
            comparison_error = max(comparison_error, float(np.max(np.abs(f - reference[k]['F']))))
        if not np.isfinite(r_norm):
            raise ArithmeticError('Nonfinite residual')
        if entry is None and r_norm < 0.1 * target_norm:
            entry = dict(k=k, R=r_norm, m=np.linalg.norm(w) / np.sqrt(width))
        if r_norm < 1e-8 * target_norm:
            status = 'accuracy'
            break
        if k == round(36 / step):
            break
        readout_gradient = v @ r
        new_A, W, new_w, b, back = update(A, W, w, step, 'all', q, v, r, overwrite=True)
        G_q = q.T @ q / width
        lower_gradient = back @ X.T
        gradient_sq = ((readout_gradient @ readout_gradient + np.sum(lower_gradient**2)) / width
                       + np.sum((b.T @ b / width) * G_q))
        w_sq = w @ w / width
        new_w_sq = new_w @ new_w / width
        expected_delta = 2 * step * (f @ r) + step**2 * (readout_gradient @ readout_gradient) / width
        identity_error = max(identity_error, abs(new_w_sq - w_sq - expected_delta)
                             / max(1., w_sq, new_w_sq))
        A, w = new_A, new_w
        q, _, v = features(A, W)
        if entry is not None:
            new_residual = target - v.T @ w / width
            decrease = ((r - new_residual) @ (r + new_residual)) / (step * gradient_sq)
            cosine = (f @ r) / (target_norm * r_norm)
            radius += step * np.sqrt(gradient_sq)
            rows.append(dict(k=k, prediction=f.tolist(), residual_norm=r_norm, signed_alignment=cosine,
                             descent=decrease, gradient_norm=np.sqrt(gradient_sq), length=radius))
    summary = {}
    if rows:
        gamma = min(abs(row['signed_alignment']) for row in rows)
        descent = min(row['descent'] for row in rows)
        exponent = 2 * entry['R'] / (gamma * target_norm * descent) if descent > 0 and gamma > 0 else None
        summary = dict(absolute_alignment_min=gamma, descent_min=descent, exponent=exponent,
                       distance_majorant=(entry['m'] * math.expm1(exponent)
                                          if exponent is not None and exponent < 690 else None))
    if identity_error > 1e-10 or comparison_error > 1e-8:
        raise ArithmeticError('Consistency gate failed')
    return dict(width=width, scale=scale, step=step, entry=entry, status=status, terminal_step=k,
                final_residual=r_norm, length=radius, identity_error=identity_error,
                comparison_error=comparison_error if reference else None, rows=rows, summary=summary)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    study = Path(__file__).resolve().parent
    saved = study.parent.parent / 'data' / 'generated' / study.name / 'run1' / 'w512-s47.json'
    reference = next(r['nodes'] for r in json.loads(saved.read_text()) if r['mode'] == 'all' and r['steps'] == 48)
    rows = [run(width, scale, reference if width == 512 and scale == 1 else None)
            for scale in (1, 2) for width in (512, 1024)]
    data = dict(rows=rows, python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                threads=os.environ.get('OPENBLAS_NUM_THREADS'),
                sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in (Path(__file__), study / 'experiment.py', saved)})
    args.output.write_text(json.dumps(data, allow_nan=False, separators=(',', ':')))
    for row in rows:
        print(row['width'], row['scale'], row['entry'], row['terminal_step'], row['status'],
              row['identity_error'], row['comparison_error'], row['length'], row['summary'])


if __name__ == '__main__':
    main()
