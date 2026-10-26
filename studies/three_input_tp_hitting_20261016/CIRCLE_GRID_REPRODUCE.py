"""Fresh higher-order reproduction, using an exact circle-reflection symmetry.

Reflect angles about beta/2 and reverse the sample list. The triple
(0,alpha,beta) becomes (0,beta-alpha,beta); reversing labels and applying
their new first sign gives (1,y2*y3,y3). Thus the original prediction is
y3 times the reversed transformed prediction. This is an input isometry,
sample permutation and global label reversal, not changed dynamics.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import platform
import sys
import time

import numpy as np
import CIRCLE_GRID_EXACT as exact
import CIRCLE_GRID_THREE as driver
import CIRCLE_THREE_STEP as third


def key(row):
    return row['i'], row['j'], row['y2'], row['y3']


def reflected(k):
    i, j, y2, y3 = k
    return j - i, j, y2 * y3, y3


def canonical(k):
    return min(k, reflected(k))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--original', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--workers', type=int, default=3)
    parser.add_argument('--max-seconds', type=float, default=1400)
    parser.add_argument('--wait-for-original', action='store_true')
    args = parser.parse_args()
    if args.wait_for_original:
        wait_start = time.monotonic()
        while True:
            try:
                original_summary = json.loads((args.original / 'summary.json').read_text())
            except (FileNotFoundError, json.JSONDecodeError):
                original_summary = {}
            if original_summary.get('exit_status') == 0:
                break
            if time.monotonic() - wait_start > 1200:
                raise SystemExit('Original did not finish; no reproduction started.')
            time.sleep(1)
    if args.out.exists():
        raise SystemExit('Output directory must be fresh.')
    args.out.mkdir(parents=True)
    records, _, _ = exact.grid()
    unique = {canonical(key(row)) for row in records}
    assert len(unique) == 945, len(unique)
    reps = [dict(i=i, j=j, alpha=.2*i, beta=.2*j, y1=1, y2=y2, y3=y3)
            for i, j, y2, y3 in sorted(unique)]
    tasks = [(row, .1 / 2**j, 'float64', 1) for j in range(6) for row in reps]
    started = time.monotonic()
    report = {'command': [sys.executable, *sys.argv], 'cwd': os.getcwd(),
              'python': platform.python_version(), 'numpy': np.__version__,
              'canonical_cases_per_step': len(reps), 'expanded_cases_per_step': len(records),
              'extra_quadrature_order': 1, 'precision': 'float64',
              'sources': {str(p): hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in (Path(__file__), Path(driver.__file__), Path(third.__file__), Path(exact.__file__))},
              'stop_reason': 'completed', 'evaluations': 0}
    outputs = {}
    with ProcessPoolExecutor(max_workers=args.workers) as executor, \
            (args.out / 'canonical_cases.jsonl').open('w') as file:
        for offset in range(0, len(tasks), 4 * args.workers):
            if time.monotonic() - started >= args.max_seconds:
                report['stop_reason'] = 'budget_inconclusive'
                break
            for value in executor.map(driver.evaluate, tasks[offset:offset + 4 * args.workers]):
                file.write(json.dumps(value) + '\n')
                outputs[(value['h'], key(value))] = value
                report['evaluations'] += 1
            file.flush()
            report['wall_seconds'] = time.monotonic() - started
            (args.out / 'summary.json').write_text(json.dumps(report, indent=2) + '\n')
            if report['evaluations'] % (40 * args.workers) < 4 * args.workers:
                print(json.dumps({'done': report['evaluations'], 'seconds': report['wall_seconds']}), flush=True)
    max_prediction_error = 0.
    max_scaled_error = 0.
    max_loss_error = 0.
    comparisons = []
    for line in (args.original / 'cases.jsonl').read_text().splitlines():
        previous = json.loads(line)
        k = key(previous)
        replica = outputs.get((previous['h'], canonical(k)))
        if replica is None:
            status = 'unexecuted_replica'
        elif previous['status'] != 'computed' or replica['status'] != 'computed':
            status = 'numerically_inconclusive'
        else:
            pred = np.array(replica['result']['predictions'])
            if k != canonical(k):
                pred = k[3] * pred[:, ::-1]
            old = np.array(previous['result']['predictions'])
            error = float(abs(pred - old).max())
            scale = float((abs(pred - old) / (1 + abs(old))).max())
            loss_error = float(abs(np.array(replica['result']['losses']) -
                                   np.array(previous['result']['losses'])).max())
            max_prediction_error = max(max_prediction_error, error)
            max_scaled_error = max(max_scaled_error, scale)
            max_loss_error = max(max_loss_error, loss_error)
            old_hit = min(previous['result']['losses']) <= .2 - 1e-4
            new_hit = min(replica['result']['losses']) <= .2 - 1e-4
            status = 'replicated' if scale <= 1e-8 and old_hit == new_hit else 'comparison_failed'
        comparisons.append(dict(h=previous['h'], i=k[0], j=k[1], y2=k[2], y3=k[3], status=status))
    report['comparison_counts'] = {s: sum(row['status'] == s for row in comparisons)
                                   for s in sorted({row['status'] for row in comparisons})}
    report['max_prediction_error'] = max_prediction_error
    report['max_scaled_prediction_error'] = max_scaled_error
    report['max_loss_error'] = max_loss_error
    report['wall_seconds'] = time.monotonic() - started
    report['exit_status'] = 0
    report['original_sha256'] = hashlib.sha256((args.original / 'cases.jsonl').read_bytes()).hexdigest()
    report['replica_sha256'] = hashlib.sha256((args.out / 'canonical_cases.jsonl').read_bytes()).hexdigest()
    (args.out / 'comparisons.json').write_text(json.dumps(comparisons) + '\n')
    (args.out / 'summary.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
