"""Differentiate trained terminal observables through the full simultaneous suffix."""
import hashlib
import json
import platform
import sys
from pathlib import Path

import numpy as np
import torch

from experiment import X, Y, features, update
from suffix import prefix_basis


def anchor(n):
    rng = np.random.default_rng(np.random.SeedSequence([n, 47]))
    A = rng.standard_normal((n, 2))
    W = np.asfortranarray(rng.standard_normal((n, n))) / np.sqrt(n)
    w = np.zeros(n)
    qs, bs = [], []
    for k in range(25):
        q, _, v = features(A,W)
        r = Y-v.T@w/n
        qs.append(q)
        bs.append(w[:,None]*(1-v*v))
        if k < 24:
            A,W,w,_,_ = update(A,W,w,.15,'all',q,v,r,overwrite=True)
    P, _, _ = prefix_basis(qs)
    B, _, _ = prefix_basis(bs)
    omitted = W-W@P@P.T
    omitted = omitted-B@(B.T@omitted)
    stored = Path(__file__).resolve().parents[2]/'data/generated/coarse-euler-response-geometry/run1/w512-s47.json'
    row, = [r for r in json.loads(stored.read_text()) if r['mode']=='all' and r['d']==.15]
    np.testing.assert_allclose(Y-r,np.array(row['nodes'][24]['F']),rtol=0,atol=1e-8)
    return tuple(torch.tensor(z.copy(),dtype=torch.float64) for z in (A,W-omitted,w,P,B,omitted))


def evaluate(anchor_state, alpha, derivatives):
    A, base, w, P, B, omitted = anchor_state
    matrix = (base+alpha*omitted).requires_grad_(derivatives)
    W = matrix
    n = len(w)
    x, y = torch.tensor(X.copy()), torch.tensor(Y.copy())
    for k in range(37):
        q = torch.tanh(A@x)
        v = torch.tanh(W@q)
        F = v.T@w/n
        b = w[:,None]*(1-v*v)
        c = (1-q*q)*(W.T@b)
        if k == 36:
            break
        residual = y-F
        A = A+.15*((c*residual)@x.T)
        W = W+(.15/n)*((b*residual)@q.T)
        w = w+.15*(v@residual)
    gram = v.T@v/n + (b.T@b/n)*(q.T@q/n)+(c.T@c/n)*(x.T@x)
    indices = torch.triu_indices(3,3)
    obs = torch.cat((F,gram[indices[0],indices[1]]))
    out = dict(alpha=alpha,values=obs.detach().tolist(),residual=float(torch.linalg.norm(y-F).detach()),
               spectrum=torch.linalg.eigvalsh(gram).detach().tolist())
    if derivatives:
        signed, nuclear, total = [], [], []
        for i in range(len(obs)):
            grad, = torch.autograd.grad(obs[i], matrix, retain_graph=(i<len(obs)-1))
            projected = grad - B@(B.T@grad)
            projected = projected-(projected@P)@P.T
            signed.append(float(torch.sum(grad*omitted)))
            nuclear.append(float(torch.linalg.svdvals(projected).sum()))
            total.append(float(torch.linalg.svdvals(grad).sum()))
        bound = 6.00001*np.array(nuclear)
        out.update(signed=signed, projected_nuclear=nuclear, full_nuclear=total,
                   output_bound=float(np.linalg.norm(bound[:3])),
                   gram_bound=float(np.sqrt(bound[3:]**2 @ [1.,2.,2.,1.,2.,1.])))
    return out


if __name__ == '__main__':
    torch.set_num_threads(2)
    state = anchor(512)
    omission_norm = float(torch.linalg.matrix_norm(state[-1],ord=2))
    assert omission_norm < 6.00001
    rows = [evaluate(state,a,True) for a in (0.,.5,1.)]
    side = [evaluate(state,a,False)['values'] for a in (.499,.501)]
    derivative = (np.array(side[1])-np.array(side[0]))/.002
    error = np.max(np.abs(derivative-np.array(rows[1]['signed'])))
    if error>1e-8:
        raise ArithmeticError(f'Directional derivative mismatch {error}')
    data = dict(rows=rows, operator_norm=omission_norm, difference_error=float(error),torch=torch.__version__,
                numpy=np.__version__,python=platform.python_version(),sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    with Path(sys.argv[1]).open('x') as stream:
        json.dump(data,stream,allow_nan=False,indent=2)
    for r in rows:
        print(r['alpha'],r['residual'],r['output_bound'],r['gram_bound'],r['spectrum'],flush=True)
