"""Residual-signed first-layer convex hulls on dense simultaneous Euler paths."""
import itertools
import json
import sys
from pathlib import Path

import numpy as np

from experiment import X, Y, features, update


def distance(gram):
    """Enumerate faces of a triangle in its Gram metric and verify projection."""
    choices = list(np.eye(3))
    for i, j in itertools.combinations(range(3), 2):
        edge = choices[i] - choices[j]
        denominator = edge @ gram @ edge
        if denominator > 0:
            choices.append(choices[j] + np.clip(-edge @ gram[:, j] / denominator, 0, 1) * edge)
    directions = np.array([[1., 0., -1.], [0., 1., -1.]])
    base = choices[2]
    a = np.linalg.lstsq(directions @ gram @ directions.T, -directions @ gram @ base, rcond=None)[0]
    interior = base + a @ directions
    if interior.min() >= 0:
        choices.append(interior)
    p = min(choices, key=lambda p: p @ gram @ p)
    squared = p @ gram @ p
    if (gram @ p).min() < squared - 1e-10:
        raise ArithmeticError('Hull projection failed')
    return float(np.sqrt(max(0., squared)))


def run(n, s, d):
    rng = np.random.default_rng(np.random.SeedSequence([n, 83]))
    A = rng.standard_normal((n, 2))
    W = np.asfortranarray(rng.standard_normal((n, n))) / np.sqrt(n)
    w = np.zeros(n)
    y = s*Y
    q, _, v = features(A, W)
    start, history = None, []
    for k in range(int(round(30/d))+1):
        f = v.T @ w / n
        r = y - f
        magnitude = np.linalg.norm(r)
        if start is None and magnitude < 0.1*np.linalg.norm(y):
            start = k
        if magnitude < 1e-7*np.linalg.norm(y) or k == int(round(30/d)):
            break
        if k == 0:
            initial_A, initial_W, initial_w = A.copy(), W.copy(), w.copy()
        new_A, W, new_w, b, back = update(A, W, w, d, 'all', q, v, r, overwrite=True)
        gram = q.T @ q / n
        grad2 = np.linalg.norm(v @ r)**2/n + np.linalg.norm(back @ X.T)**2/n + np.sum(gram*(b.T @ b/n))
        if k == 0:
            increment = (np.linalg.norm(new_A-initial_A)**2 + np.linalg.norm(new_w-initial_w)**2)/n + np.linalg.norm(W-initial_W)**2
            np.testing.assert_allclose(increment, d*d*grad2, rtol=1e-11)
        A, w = new_A, new_w
        q, _, v = features(A, W)
        if start is not None:
            rr = y - v.T @ w / n
            signs = np.sign(r)
            if np.any(signs == 0):
                raise ArithmeticError('Exact residual zero in experiment')
            hull = distance(signs[:,None]*gram*signs)
            history.append(dict(k=k, hull=hull, sigma=float(np.sqrt(np.linalg.eigvalsh(gram)[0])),
                                sign=signs.tolist(), alignment=float(f@r/(np.linalg.norm(y)*magnitude)),
                                descent=float((rr+r)@(r-rr)/(d*grad2))))
    changes = [b['hull']-a['hull'] for a,b in zip(history,history[1:]) if a['sign']==b['sign']]
    return dict(n=n,s=s,d=d,start=start,end=k,relative_error=float(magnitude/np.linalg.norm(y)),
                minimum={field:min(row[field] for row in history) for field in ('hull','sigma','alignment','descent')},
                worst_change=min(changes), signs=sorted(set(str(row['sign']) for row in history)),
                max_hull=max(row['hull'] for row in history), records=history)


if __name__ == '__main__':
    np.testing.assert_allclose(distance(np.eye(3)), 1/np.sqrt(3))
    np.testing.assert_allclose(distance(np.diag([1.,-1.,1.]) @ np.ones((3,3)) @ np.diag([1.,-1.,1.])), 0., atol=1e-9)
    rows = [run(n,s,base/s**2) for n in (256,512) for s in (1,4) for base in (.15,.075)]
    path = Path(sys.argv[1])
    with path.open('x') as stream:
        json.dump(rows,stream,allow_nan=False)
    for row in rows:
        print(*(row[k] for k in ('n','s','d','start','end','relative_error','minimum','worst_change','signs')))
