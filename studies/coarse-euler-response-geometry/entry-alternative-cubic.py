"""Generate complete cubic trials; decide their final-query obstruction by integers."""
import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite_e import hermegauss


class PolynomialRows:
    def __init__(self, dimension, order):
        self.indices = []
        for degree in (1, 3):
            for variables in itertools.combinations_with_replacement(range(dimension), degree):
                self.indices.append(tuple(variables.count(j) for j in range(dimension)))
        grid, weight = hermegauss(order)
        weight /= math.sqrt(2*math.pi)
        coords = np.array(np.meshgrid(*([grid]*dimension), indexing="ij")).reshape(dimension, -1)
        weights = np.prod(np.array(np.meshgrid(*([weight]*dimension), indexing="ij")), axis=0).ravel()
        he = [np.ones_like(coords), coords, (coords**2-1)/np.sqrt(2),
              (coords**3-3*coords)/np.sqrt(6)]
        self.values = np.array([np.prod([he[i][k] for k,i in enumerate(alpha) if i], axis=0)
                                for alpha in self.indices]).T.copy()
        self.integrals = self.values.T*weights
        self.error = np.max(np.abs(self.integrals@self.values-np.eye(len(self.indices))))

    def evaluate(self, coefficients):
        return self.values@coefficients

    def project(self, rows):
        return self.integrals@rows


def basis(x):
    q, r = np.linalg.qr(x)
    pivot = float(np.min(np.abs(np.diag(r))))
    if pivot < 1e-6:
        raise ValueError(f"anchor QR pivot is {pivot}")
    return q, pivot


def trial(order):
    src, tgt = PolynomialRows(5, order), PolynomialRows(3, order)
    if max(src.error, tgt.error)>1e-9:
        raise ValueError("cubic polynomial integration check failed")
    x = np.array([[1, 0, .6], [0, 1, .8]])
    y = np.array([3, 4, -5])
    p = np.zeros((len(src.indices), 3))
    p[:2] = x
    w = np.zeros(len(tgt.indices))
    # First degree coefficients have coordinate order a1,a2,Y1,Y2,Y3 or Z1,Z2,Z3.
    returned = [bool(sum(alpha[2:])) for alpha in src.indices]
    qs, bs, nodes = [], [], []
    pivots = []
    for k in range(25):
        gate = np.tanh(src.evaluate(p))
        q = src.project(gate)
        if k == 0:
            q[returned] = 0
            forward, pivot = basis(q)
            pivots.append(pivot)
            middle = np.zeros((len(tgt.indices), len(src.indices)))
            middle[:3] = forward.T
        h = middle@q
        for qi, bi in zip(qs, bs):
            h += .15*bi@(qi.T@q)
        vrows = np.tanh(tgt.evaluate(h))
        v = tgt.project(vrows)
        pred = v.T@w
        nodes.append(pred.tolist())
        if k == 24:
            break
        residual = y-pred
        b = tgt.project((1-vrows**2)*tgt.evaluate(w)[:, None])*residual
        if k == 1:
            backward, pivot = basis(b)
            pivots.append(pivot)
            middle[:, 2:5] += backward
        u = middle.T@b
        for qi, bi in zip(qs, bs):
            u += .15*qi@(bi.T@b)
        p += .15*src.project((1-gate**2)*src.evaluate(u))@(x.T@x)
        w += .15*v@residual
        qs.append(q)
        bs.append(b)

    scale = 10**8
    rounded = lambda c: np.rint(c*scale).astype(np.int64).tolist()
    return dict(order=order, source=src.indices, target=tgt.indices, scale=scale,
                basis_errors=[src.error,tgt.error], pivots=pivots,
                predictions=nodes, q=rounded(q), w=rounded(w), v=rounded(v))


def rational_check(record):
    scale = record["scale"]
    denominator = scale**4
    w, q, v = record["w"], record["q"], record["v"]
    w2 = sum(a*a for a in w)
    residual = [t*scale**2-sum(a*row[j] for a,row in zip(w,v))
                for j,t in enumerate([3,4,-5])]
    center2 = sum(t*t for t in residual)
    missing2 = [sum(row[j]**2 for row,idx in zip(q,record["source"]) if any(idx[2:]))
                for j in range(3)]
    floor2 = w2*sum(missing2)
    # Exact decision sqrt(center2)+sqrt(floor2) > sqrt(denominator/2).
    rhs = denominator-2*(center2+floor2)
    excluded = rhs<0 or 16*center2*floor2>rhs**2
    def outward_sqroot_ratio(n):
        # Report enclosing endpoints in units of 10^-8, using integers only.
        down = math.isqrt((n*10**16)//denominator)
        return [down,down+1]
    return dict(scale=10**8, residual=outward_sqroot_ratio(center2),
                missing_output_charge=outward_sqroot_ratio(floor2),
                missing_query_per_column=[outward_sqroot_ratio(t*scale**2) for t in missing2],
                charge_alone_exceeds_threshold=2*floor2>denominator,
                excluded=excluded)


def rank_obstruction(record):
    """Sylvester tests on the frozen, readout-weighted Gram of unresolved modes."""
    denominator = record["scale"]**4
    w2 = sum(a*a for a in record["w"])
    rows = [r for r,alpha in zip(record["q"], record["source"]) if any(alpha[2:])]
    gram = [[w2*sum(r[i]*r[j] for r in rows) for j in range(3)] for i in range(3)]
    dimension, hundredths = (2,190) if record["order"] == 7 else (3,74)
    a = [[100*gram[i][j] - (hundredths*denominator if i == j else 0)
          for j in range(dimension)] for i in range(dimension)]
    minors = [a[0][0], a[0][0]*a[1][1]-a[0][1]**2]
    if dimension == 3:
        minors.append(sum(a[0][i]*(a[1][(i+1)%3]*a[2][(i+2)%3]-
                                    a[1][(i+2)%3]*a[2][(i+1)%3]) for i in range(3)))
    return dict(order=record["order"], dimension=dimension, threshold_hundredths=hundredths,
                positive_definite=all(x>0 for x in minors), integer_leading_minors=minors)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--check-rank":
        records = json.loads(Path(sys.argv[2]).read_text())["trials"]
        print(json.dumps([rank_obstruction(r) for r in records], indent=2))
        sys.exit()
    path = Path(sys.argv[1])
    rows = [trial(order) for order in (7,9)]
    for row in rows:
        row["check"] = rational_check(row)
    diff = np.linalg.norm(np.array(rows[0]["predictions"][-1])-rows[1]["predictions"][-1])
    with path.open("x") as out:
        json.dump(dict(trials=rows, center_difference=diff),out,indent=2)
    for row in rows:
        print(row["order"],row["predictions"][-1],row["check"],row["basis_errors"],row["pivots"])
    print("endpoint difference",diff)
