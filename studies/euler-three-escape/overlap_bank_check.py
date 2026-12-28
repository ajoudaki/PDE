"""Replay selected fixed-bank and live-refresh data and check the derivative oracle."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import os
from pathlib import Path
import subprocess
import sys

from overlap_integration import ROOT


def replay(src, folder):
    rows, step, seed, strength, *settings = src.stem.split('-')
    cmd = [sys.executable, str(Path(__file__).with_name('overlap_bank.py')), folder,
           rows, step, seed, strength]
    times = []
    for s in settings:
        if s == 'defect':
            cmd.append('--defect')
        elif s.startswith('refresh'):
            cmd.extend(['--refresh', s.removeprefix('refresh')])
        else:
            times.append(s)
    if times:
        cmd.extend(['--snapshots', *times])
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL,
                   env={**os.environ, 'OPENBLAS_NUM_THREADS': '2', 'PYTHONDONTWRITEBYTECODE': '1'})
    if src.read_bytes() != (ROOT/folder/src.name).read_bytes():
        raise ValueError(f'replay discrepancy for {src.name}')
    with src.open() as source:
        records = list(csv.DictReader(source))
    if 'defect' in settings:
        for field in ('lower', 'middle', 'readout'):
            if float(records[0][field]) > 2e-6:
                raise ValueError(f'nonzero launch defect in {src.name}')
            last = float(records[-1][field])
            direct = float(records[-1][f'oracle_{field}'])
            if abs(last - direct) > 2e-6 + .08*max(last, direct):
                raise ValueError(f'independent terminal {field} oracle mismatch in {src.name}')
    return src.name


if __name__ == '__main__':
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('source')
    parser.add_argument('destination')
    args = parser.parse_args()
    inputs = sorted((ROOT/args.source).glob('[0-9]*.csv'))
    if not inputs:
        raise ValueError('empty input grid')
    with ThreadPoolExecutor(max_workers=4) as pool:
        for name in pool.map(lambda src: replay(src, args.destination), inputs):
            print('matched', name, flush=True)
