"""Reproduce the exact-prefix numerical agreement and coverage summaries."""
import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path


def analyze(first, second):
    with (first / 'prefix.csv').open() as file:
        a = list(csv.DictReader(file))
    with (second / 'prefix.csv').open() as file:
        b = list(csv.DictReader(file))
    assert len(a) == len(b)
    identity = ('i', 'j', 'y1', 'y2', 'y3', 'h', 'step')
    numeric = ('f1', 'f2', 'f3', 'loss')
    for left, right in zip(a, b):
        assert all(left[key] == right[key] for key in identity)
    max_error = max(abs(float(left[key]) - float(right[key]))
                    for left, right in zip(a, b) for key in numeric)
    assert max_error < 1e-12, max_error
    grouped = collections.defaultdict(list)
    for row in b:
        grouped[float(row['h'])].append(row)
    result = {'compared_rows': len(a), 'max_absolute_difference': max_error,
              'summaries': [], 'inputs': {str(folder): hashlib.sha256(
                  (folder / 'prefix.csv').read_bytes()).hexdigest() for folder in (first, second)}}
    for h, rows in sorted(grouped.items(), reverse=True):
        first_hit = {}
        minima = {}
        for row in rows:
            case = tuple(row[key] for key in ('i', 'j', 'y1', 'y2', 'y3'))
            loss = float(row['loss'])
            minima[case] = min(minima.get(case, float('inf')), loss)
            if loss <= .2 - 1e-4:
                first_hit.setdefault(case, int(row['step']))
        result['summaries'].append({
            'h': h, 'tested_representatives': len(minima), 'hits': len(first_hit),
            'equal_sign_hits': sum(case[2:] == ('1', '1', '1') for case in first_hit),
            'mixed_sign_hits': sum(case[2:] != ('1', '1', '1') for case in first_hit),
            'max_first_hitting_step': max(first_hit.values(), default=None),
            'worst_prefix_minimum': max(minima.values())})
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('first', type=Path)
    parser.add_argument('second', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise SystemExit('Output must be fresh.')
    result = analyze(args.first, args.second)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
