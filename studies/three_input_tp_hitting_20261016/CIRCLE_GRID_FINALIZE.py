"""Aggregate the validated third-step prefix; never infer a later non-hit.

The input sweep has all 1860 representatives for each physical step. A row
is accepted only after higher-order reproduction, or after the separately
checked extended-precision backend passes its own order-refinement test.
This script performs no population integration and no model simulation.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

import numpy as np


def key(row):
    return row['h'], row['i'], row['j'], row['y2'], row['y3']


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--original', type=Path, required=True)
    parser.add_argument('--reproduction', type=Path, required=True)
    parser.add_argument('--precision', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise SystemExit('Output directory must be fresh.')
    paths = [args.original / 'cases.jsonl',
             args.reproduction / 'comparisons.json',
             args.precision / 'summary.json']
    rows = [json.loads(line) for line in paths[0].read_text().splitlines()]
    comparison_rows = json.loads(paths[1].read_text())
    precision_report = json.loads(paths[2].read_text())
    comparisons = {key(r): r for r in comparison_rows}
    precision = {key(r): r for r in precision_report['cases']}
    expected = {(h, i, j, y2, y3) for h in [.1/2**a for a in range(6)]
                for i in range(1, 32) for j in range(i+1, 32)
                for y2 in (-1, 1) for y3 in (-1, 1)}
    if len(rows) != len(expected) or {key(r) for r in rows} != expected:
        raise SystemExit('Original sweep does not cover the exact prescribed grid.')
    if len(comparison_rows) != len(expected) or set(comparisons) != expected:
        raise SystemExit('Reproduction does not cover the exact prescribed grid.')
    if len(precision) != len(precision_report['cases']) or not set(precision) <= expected:
        raise SystemExit('Duplicate or out-of-grid precision row.')
    if any(r['y1'] != 1 for r in rows) or any(r['y1'] != 1 for r in precision.values()):
        raise SystemExit('Noncanonical first label.')
    for directory in (args.original, args.reproduction, args.precision):
        if json.loads((directory / 'summary.json').read_text()).get('exit_status') != 0:
            raise SystemExit(f'Incomplete input run: {directory}')
    reproduction_report = json.loads((args.reproduction / 'summary.json').read_text())
    if reproduction_report['original_sha256'] != hashlib.sha256(paths[0].read_bytes()).hexdigest():
        raise SystemExit('Reproduction compared a different original file.')
    report = {'command': [sys.executable, *sys.argv],
              'scope': 'prefix through step three only; no longer-horizon conclusion',
              'ordered_configurations': 7440, 'representatives': 1860,
              'physical_steps': [.1 / 2**j for j in range(6)],
              'sources': {str(p): hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in [Path(__file__), *paths]},
              'counts': {}, 'unresolved': [], 'recovered': [],
              'precision_backend_crosschecks': [],
              'minimum_threshold_distance': None,
              'conservative_threshold_disagreements': 0,
              'conservative_first_hit_disagreements': 0}
    accepted = []
    for row in rows:
        k = key(row)
        comparison = comparisons.get(k, {})
        rescue = precision.get(k, {})
        if row['status'] == 'computed' and comparison.get('status') == 'replicated':
            result, method = row['result'], 'higher_order_reproduced'
        elif rescue.get('status') == 'replicated':
            result, method = rescue['refined'], 'extended_precision_reproduced'
            report['recovered'].append(dict(zip(('h', 'i', 'j', 'y2', 'y3'), k)))
        else:
            report['unresolved'].append(dict(h=k[0], i=k[1], j=k[2], y2=k[3], y3=k[4],
                original=row['status'], comparison=comparison.get('status'),
                precision=rescue.get('status')))
            continue
        if rescue.get('status') == 'replicated' and row['status'] == 'computed':
            old = np.asarray(row['result']['predictions'])
            new = np.asarray(rescue['refined']['predictions'])
            scaled_backend_error = float(np.max(abs(old-new)/(1+abs(new))))
            report['precision_backend_crosschecks'].append(dict(
                h=k[0], i=k[1], j=k[2], y2=k[3], y3=k[4],
                max_prediction_difference=float(np.max(abs(old - new))),
                scaled_prediction_difference=scaled_backend_error))
            if method == 'higher_order_reproduced' and scaled_backend_error > 1e-8:
                report['unresolved'].append(dict(h=k[0], i=k[1], j=k[2], y2=k[3], y3=k[4],
                    reason='Two separately reproduced backends disagree.'))
                continue
        predictions = np.asarray(result['predictions'], dtype=float)
        losses = np.asarray(result['losses'], dtype=float)
        labels = np.asarray([1, row['y2'], row['y3']])
        reconstructed = np.mean((predictions - labels)**2, axis=1)
        if predictions.shape != (4, 3) or losses.shape != (4,) or not np.all(np.isfinite(predictions)) or not np.allclose(
                reconstructed, losses, rtol=2e-12, atol=2e-12):
            raise ValueError(f'Prediction/loss consistency failed for {k}.')
        hit = np.flatnonzero(losses <= .2)
        safe_hit = np.flatnonzero(losses <= .2 - 1e-4)
        if bool(len(hit)) != bool(len(safe_hit)):
            report['conservative_threshold_disagreements'] += 1
        actual_first = int(hit[0]) if len(hit) else None
        safe_first = int(safe_hit[0]) if len(safe_hit) else None
        if actual_first != safe_first:
            report['conservative_first_hit_disagreements'] += 1
        margin = float(np.min(abs(losses - .2)))
        previous_margin = report['minimum_threshold_distance']
        report['minimum_threshold_distance'] = margin if previous_margin is None else min(margin, previous_margin)
        accepted.append(dict(h=row['h'], i=row['i'], j=row['j'],
            y1=1, y2=row['y2'], y3=row['y3'], validation=method,
            losses=losses.tolist(), first_hit=safe_first,
            first_hit_at_exact_threshold=actual_first,
            best_loss=float(min(losses))))
    for h in report['physical_steps']:
        selected = [r for r in accepted if r['h'] == h]
        hits = [r for r in selected if r['first_hit'] is not None]
        worst = max(selected, key=lambda r: r['best_loss']) if selected else None
        report['counts'][str(h)] = dict(validated=len(selected),
            unresolved=1860-len(selected), hits=len(hits),
            hits_at_exact_threshold=sum(r['first_hit_at_exact_threshold'] is not None for r in selected),
            equal_label_hits=sum(r['y2'] == r['y3'] == 1 for r in hits),
            mixed_label_hits=sum(not (r['y2'] == r['y3'] == 1) for r in hits),
            first_hit_histogram=dict(Counter(r['first_hit'] for r in hits)),
            worst_best_loss=worst['best_loss'] if worst else None,
            worst_case={k: worst[k] for k in ('i', 'j', 'y2', 'y3')} if worst else None)
    report['validated_rows'] = len(accepted)
    report['common_success_by_three'] = any(v['validated'] == v['hits'] == 1860
        for v in report['counts'].values())
    args.out.mkdir(parents=True)
    (args.out / 'validated_cases.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in accepted))
    (args.out / 'summary.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report))


if __name__ == '__main__':
    main()
