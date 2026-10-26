"""Bounded, reproducible grid driver for polynomial-exact step-three integration."""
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
import CIRCLE_THREE_STEP as third


def evaluate(task):
    record, h, precision, extra = task
    third.DTYPE = getattr(np, precision)
    try:
        value = third.three_steps(['0', str(.2 * record['i']), str(.2 * record['j'])],
                                 [record['y1'], record['y2'], record['y3']],
                                 h=str(h), extra_order=extra)
        return third.serializable(dict(record, h=h, status='computed', result=value))
    except (third.NumericalGate, FloatingPointError, np.linalg.LinAlgError) as error:
        return dict(record, h=h, status='inconclusive_numerical_gate', reason=str(error))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--precision', choices=['float64', 'longdouble'], default='float64')
    parser.add_argument('--halvings', type=int, nargs='+', default=[0])
    parser.add_argument('--workers', type=int, default=3)
    parser.add_argument('--extra-order', type=int, default=0)
    parser.add_argument('--max-seconds', type=float, default=1200)
    parser.add_argument('--limit', type=int)
    args = parser.parse_args()
    if args.out.exists():
        raise SystemExit('Output directory must be fresh.')
    if args.workers not in range(1, 5) or any(j not in range(6) for j in args.halvings):
        raise SystemExit('Outside preregistered worker or step bounds.')
    args.out.mkdir(parents=True)
    records, _, _ = exact.grid()
    if args.limit is not None:
        records = records[:args.limit]
    tasks = [(record, .1 / 2**j, args.precision, args.extra_order)
             for j in args.halvings for record in records]
    began = time.monotonic()
    report = {'command': [sys.executable, *sys.argv], 'cwd': os.getcwd(),
              'python': platform.python_version(), 'numpy': np.__version__,
              'precision': args.precision, 'extra_order': args.extra_order,
              'workers': args.workers, 'planned_evaluations': len(tasks),
              'sources': {str(path): hashlib.sha256(path.read_bytes()).hexdigest()
                          for path in (Path(__file__), Path(exact.__file__), Path(third.__file__))},
              'counts': {}, 'stop_reason': 'completed', 'validity':
              'degree-exact floating quadrature; requires separate numerical reproduction'}
    with ProcessPoolExecutor(max_workers=args.workers) as executor, \
            (args.out / 'cases.jsonl').open('w') as file:
        # Small chunks allow timely budget checks and bounded queued work.
        done = 0
        for offset in range(0, len(tasks), 4 * args.workers):
            if time.monotonic() - began >= args.max_seconds:
                report['stop_reason'] = 'budget_inconclusive'
                break
            for value in executor.map(evaluate, tasks[offset:offset + 4 * args.workers]):
                file.write(json.dumps(value) + '\n')
                key = str(value['h'])
                count = report['counts'].setdefault(key, {'tested': 0, 'computed': 0,
                    'numerically_inconclusive': 0, 'hits': 0, 'equal_hits': 0,
                    'mixed_hits': 0, 'max_first_hitting_step': None,
                    'worst_best_loss': None, 'worst_case': None})
                count['tested'] += 1
                if value['status'] == 'computed':
                    count['computed'] += 1
                    losses = value['result']['losses']
                    hit = next((k for k, loss in enumerate(losses) if loss <= .2 - 1e-4), None)
                    if hit is not None:
                        count['hits'] += 1
                        count['equal_hits' if value['y2'] == value['y3'] == 1 else 'mixed_hits'] += 1
                        count['max_first_hitting_step'] = max(count['max_first_hitting_step'] or 0, hit)
                    best = min(losses)
                    if count['worst_best_loss'] is None or best > count['worst_best_loss']:
                        count['worst_best_loss'] = best
                        count['worst_case'] = {k: value[k] for k in ('i', 'j', 'y1', 'y2', 'y3')}
                else:
                    count['numerically_inconclusive'] += 1
                done += 1
            file.flush()
            report['wall_seconds'] = time.monotonic() - began
            (args.out / 'summary.json').write_text(json.dumps(report, indent=2) + '\n')
            if done % (20 * args.workers) < 4 * args.workers or done == len(tasks):
                print(json.dumps({'done': done, 'elapsed': report['wall_seconds'],
                                  'counts': report['counts']}), flush=True)
    report['wall_seconds'] = time.monotonic() - began
    report['exit_status'] = 0
    report['cases_sha256'] = hashlib.sha256((args.out / 'cases.jsonl').read_bytes()).hexdigest()
    (args.out / 'summary.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
