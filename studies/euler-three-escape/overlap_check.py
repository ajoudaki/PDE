"""Reconstruct the window test solely from saved 3-by-3 population quadratures."""
import csv
import sys

import numpy as np

from overlap_integration import ROOT, ConditionalActions


def gaussian_oracle():
    n = 8192
    forward = ConditionalActions(n, 10, 241)
    reverse = ConditionalActions(n, 10, 243, extra=2)
    # With H=1, W0 H has unit variance, and W0* W0 H has mean 1
    # and variance 1 (transpose response plus independent Gaussian).
    ones = np.ones((n, 1))
    z = forward.apply(ones, reverse, 0.)
    p = reverse.apply(z, forward, 0.)
    assert abs((z.T @ z / n).item()-1) < .003
    assert abs(np.mean(p)-1) < .003 and abs(np.var(p)-1) < .005
    np.testing.assert_allclose((p.T @ ones/n).item(), (z.T @ z/n).item(), atol=1e-12)
    # Repeated query is resolved by the basis, with no further Gaussian draw.
    zz = forward.apply(ones, reverse, 1.e-11)
    assert forward.size==1
    np.testing.assert_allclose(zz, z, atol=1e-12)


def table(row, prefix):
    return np.array([float(row[f'{prefix}{i}{j}']) for i in (1,2,3) for j in (1,2,3)]).reshape(3,3)


def check(folder):
    gaussian_oracle()
    results=[]
    for f in sorted(folder.glob('summary-*.csv')):
        with f.open() as src:
            row=next(csv.DictReader(src))
        with (folder/f.name.replace('summary','tables')).open() as src:
            controls = {r['table']:table(r,'m') for r in csv.DictReader(src)}
        sv=controls['snapshot_readout']
        sm=controls['snapshot_lower']*controls['snapshot_backward']
        with (folder/f.name.replace('summary','nodes')).open() as src:
            gain=[]
            for r in csv.DictReader(src):
                cv=table(r,'V')
                cm=table(r,'b')*table(r,'H')
                lv=cv+cv.T-sv
                lower=lv+cm+cm.T-sm
                gain.append(np.linalg.eigvalsh(lower)[0])
                v=np.linalg.eigvalsh(lv)[0]
                np.testing.assert_allclose([v,gain[-1]],[float(r['read']),float(r['gain'])],atol=1e-13,rtol=1e-13)
        np.testing.assert_allclose([float(row['h'])*sum(gain[:-1]),v],[float(row['area']),float(row['read'])],atol=2e-13,rtol=1e-13)
        results.append(row)
    assert len(results)==10
    with (folder/'grid.csv').open('x',newline='') as dst:
        wr=csv.DictWriter(dst,fieldnames=list(results[0]));wr.writeheader();wr.writerows(results)
    print('Gaussian adjoint oracle and 27-entry table reconstruction passed across ten runs.')


if __name__=='__main__':
    check(ROOT/sys.argv[1])
