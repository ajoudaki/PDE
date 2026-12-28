"""Reconcile the matched runs and report the evidence for the original triplet."""
import csv
import statistics
from pathlib import Path
from original_probe import ROOT

GRID = ((128,51,1), (128,51,2), (128,117,1), (256,51,1), (256,117,1))


def read(folder, name):
    with (ROOT / folder / name).open() as file:
        return list(csv.DictReader(file))


def at(rows, mark):
    (row,) = [r for r in rows if mark in r['hit'].split('|')]
    return row


def summarize(scale):
    records = []
    for n, seed, refine in GRID:
        name = f'{n}-{seed}-{refine}.csv'
        def group(folder):
            return [r for r in read(folder, name) if float(r['s']) == scale]
        base, sign, modes = (group(folder) for folder in ('original-first','original-sign','original-modes'))
        assert len(base) == len(sign) == len(modes)
        for a,b,c in zip(base,sign,modes,strict=True):
            assert all(a[key] == b[key] for key in a)
            assert all(b[key] == c[key] for key in b)
        entry, lower = at(modes,'0.01'), at(modes,'1e-06')
        late = at(modes,'1e-10')
        (rep,) = group('original-replay')
        assert int(rep['entry']) == int(entry['k']) and int(rep['exit']) == int(lower['k'])
        assert abs(float(rep['gram_share'])+float(rep['feature_share'])-1) < 1e-9
        assert float(rep['max_error']) < 3e-14
        cap = group('original-capture')[-1]
        assert float(cap['ratio']) > 1
        records.append(dict(live=float(rep['elapsed']),frozen=float(entry['tail_continuous']),
                            printed_tail=float(late['rel']),hidden_share=float(rep['feature_share']),
                            readout_energy=float(rep['energy_readout']),third=float(lower['residual_third']),
                            slow=float(lower['slow_residual']),lam1=float(lower['lambda1']),
                            lam2=float(lower['lambda2']),cap_time=float(cap['t']),cap_loss=float(cap['rel'])))
    print(f's = {scale}')
    for key in records[0]:
        values = [r[key] for r in records]
        print(f'  {key:16} {min(values):.7g}  {statistics.median(values):.7g}  {max(values):.7g}')


if __name__ == '__main__':
    print('Five matched runs per scale. Columns are minimum, median, maximum.')
    for scale in (1,4,16,64):
        summarize(scale)
