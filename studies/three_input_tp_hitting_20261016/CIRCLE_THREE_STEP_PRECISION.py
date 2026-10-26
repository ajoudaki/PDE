"""Extended-precision Cholesky backend for the unchanged third-step formulas.

The primary engine uses float64 eigensystems even for longdouble contractions.
At tiny steps this can lose the much smaller G2 innovation when subtracting
covariances. This wrapper changes only the Gaussian square-root coordinates:
L L.T=Sigma and inverse_root=L^{-1}, both computed in longdouble. Product
Gaussian quadrature is still degree-exact after any linear root transform.
No diagonal regularizer, response clipping or model change is performed.
The temporary backend replacement is single-process, not thread-safe.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
import CIRCLE_THREE_STEP as third


def factor(covariance, name, diagnostics, cutoff=1e-12):
    covariance = np.asarray(covariance, dtype=np.longdouble)
    covariance = (covariance + covariance.T) / 2
    values = np.linalg.eigvalsh(np.asarray(covariance, dtype=float))
    scale = max(float(np.max(abs(values))), np.finfo(float).tiny)
    diagnostics[name] = {'eigenvalues': values.tolist(),
        'relative_minimum': float(values[0] / scale),
        'backend': 'longdouble_unregularized_cholesky'}
    if values[0] <= cutoff * scale:
        raise third.NumericalGate(f'{name}: unresolved rank/conditioning in extended backend.')
    n = len(covariance)
    root = np.zeros_like(covariance)
    for i in range(n):
        for j in range(i + 1):
            value = covariance[i, j] - np.sum(root[i, :j] * root[j, :j])
            if i == j:
                if value <= 0:
                    raise third.NumericalGate(f'{name}: nonpositive Cholesky pivot.')
                root[i, j] = np.sqrt(value)
            else:
                root[i, j] = value / root[j, j]
    inverse = np.zeros_like(root)
    for j in range(n):
        for i in range(n):
            inverse[i, j] = ((1 if i == j else 0)
                - np.sum(root[i, :i] * inverse[:i, j])) / root[i, i]
    error = float(np.max(abs(root @ root.T - covariance)) / scale)
    inverse_error = float(np.max(abs(inverse @ root - np.eye(n))))
    diagnostics[name].update(factor_relative_error=error,
                             inverse_identity_error=inverse_error)
    if error > 2e-15 or inverse_error > 1e-10:
        raise third.NumericalGate(f'{name}: extended factor verification failed.')
    return root, inverse


def evaluate(row, extra_order=0):
    old_dtype, old_factor = third.DTYPE, third.full_rank_factor
    third.DTYPE, third.full_rank_factor = np.longdouble, factor
    try:
        return third.three_steps(['0', str(.2 * row['i']), str(.2 * row['j'])],
                                [row['y1'], row['y2'], row['y3']],
                                h=str(row['h']), extra_order=extra_order)
    finally:
        third.DTYPE, third.full_rank_factor = old_dtype, old_factor


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--original', type=Path, required=True)
    parser.add_argument('--reproduction', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise SystemExit('Output directory must be fresh.')
    args.out.mkdir(parents=True)
    rows = [json.loads(line) for line in (args.original / 'cases.jsonl').read_text().splitlines()]
    selected = {(r['h'], r['i'], r['j'], r['y2'], r['y3']): r
                for r in rows if r['status'] != 'computed'}
    if args.reproduction:
        comparisons = json.loads((args.reproduction / 'comparisons.json').read_text())
        lookup = {(r['h'], r['i'], r['j'], r['y2'], r['y3']): r for r in rows}
        for row in comparisons:
            if row['status'] != 'replicated':
                k = (row['h'], row['i'], row['j'], row['y2'], row['y3'])
                selected[k] = lookup[k]
    # The same preregistered validation stresses, now at the new factor backend.
    for i, j, y2, y3 in ((1, 16, 1, -1), (10, 21, -1, 1), (10, 21, 1, 1)):
        selected[(.1, i, j, y2, y3)] = dict(h=.1, i=i, j=j, y1=1, y2=y2, y3=y3)
    started = time.monotonic()
    report = {'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'engine_sha256': hashlib.sha256(Path(third.__file__).read_bytes()).hexdigest(),
              'cases': [], 'budget_seconds': 100}
    for k, row in sorted(selected.items()):
        if time.monotonic() - started > 95:
            report['stop_reason'] = 'budget_inconclusive'
            break
        out = {name: row[name] for name in ('h', 'i', 'j', 'y1', 'y2', 'y3')}
        try:
            base = evaluate(row)
            refined = evaluate(row, extra_order=1)
            f = np.array(base['predictions'])
            g = np.array(refined['predictions'])
            error = float(np.max(abs(f - g)))
            scaled = float(np.max(abs(f - g) / (1 + abs(g))))
            out.update(base=base, refined=refined, max_error=error, scaled_error=scaled,
                       status='replicated' if scaled <= 1e-8 else 'comparison_failed')
        except third.NumericalGate as error:
            out.update(status='inconclusive', reason=str(error))
        report['cases'].append(third.serializable(out))
        (args.out / 'summary.json').write_text(json.dumps(report, indent=2) + '\n')
        print(json.dumps({k: out[k] for k in ('h', 'i', 'j', 'status')}), flush=True)
    report['wall_seconds'] = time.monotonic() - started
    report['exit_status'] = 0
    (args.out / 'summary.json').write_text(json.dumps(report, indent=2) + '\n')


if __name__ == '__main__':
    main()
