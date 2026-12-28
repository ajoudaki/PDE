"""Direct Gaussian-field and response-derivative recursion at fixed Euler horizon."""
import json
import sys
from pathlib import Path

import numpy as np

from tp_history import gaussian_points, X, Y

D = 75
STEP = .15
KX = X.T @ X


class GaussianField:
    """An orthonormal factor of the Gram of the supplied quadrature functions."""

    def __init__(self, z):
        self.z = z
        self.basis = np.empty_like(z, order="F")
        self.factor = np.zeros((D, D))
        self.rank = 0

    def columns(self, k, x):
        for j, col in enumerate(x.T):
            old = self.basis[:, :self.rank]
            residual = col.copy()
            se = self.factor[:, 3*k+j]
            for _ in range(2):
                coef = old.T @ residual / len(col)
                se[:self.rank] += coef
                residual -= old @ coef
            size = np.linalg.norm(residual) / np.sqrt(len(col))
            if size > 1e-13:
                self.basis[:, self.rank] = residual / size
                se[self.rank] = size
                self.rank += 1
        return self.z[:, :self.rank] @ self.factor[:self.rank, 3*k:3*k+3]


def response(jet, coeff, k, n):
    field = (jet[:, :len(coeff)] @ coeff).reshape(n, D, 3)
    field[:, 3*k:3*k+3, :] += np.eye(3)
    return field


def compute(power, seed, out, target_basis=None):
    n = 2**power
    source = gaussian_points(power, D+2, seed)
    target_points = gaussian_points(power, D, seed+1)
    if target_basis is not None:
        orthogonal = np.linalg.qr(np.asarray(target_basis, dtype=float))[0]
        target_points = (target_points @ orthogonal) @ orthogonal.T
    fq = GaussianField(target_points)
    fb = GaussianField(source[:, 2:])
    qp = np.zeros((n, D), order="F")
    bp = np.zeros_like(qp, order="F")
    jq = np.zeros((n*D, D), order="F")
    jb = np.zeros_like(jq, order="F")
    p, w = source[:, :2]@X, np.zeros(n)
    jp = np.zeros((n, D, 3))
    jw = np.zeros((n, D))
    upper, lower = np.zeros((D, D)), np.zeros((D, D))
    fs, vs, zero = [], [], None
    for k in range(25):
        j = 3*k
        idx = slice(j, j+3)
        q = np.tanh(p)
        gq = 1-q*q
        qp[:, idx] = q
        dquery = jp*gq[:, None, :]
        jq[:, idx] = dquery.reshape(n*D, 3)
        upper[:j, idx] = dquery.mean(axis=0)[:j] + STEP * qp[:, :j].T@q/n
        noise = fq.columns(k, q)
        h = noise + bp[:, :j]@upper[:j, idx]
        jh = response(jb, upper[:j, idx], k, n)
        v = np.tanh(h)
        vs.append(v)
        f = v.T@w/n
        r = Y-f
        fs.append(f)
        if k == 24:
            break
        gv = 1-v*v
        b = (gv*w[:, None])*r
        bp[:, idx] = b
        db = (jw[:, :, None]*gv[:, None, :] - jh*(2*v*gv*w[:, None])[:, None, :])*r
        jb[:, idx] = db.reshape(n*D, 3)
        lower[:j+3, idx] = db.mean(axis=0)[:j+3]
        lower[:j, idx] += STEP*bp[:, :j].T@b/n
        u = fb.columns(k, b) + qp[:, :j+3]@lower[:j+3, idx]
        ju = response(jq, lower[:j+3, idx], k, n)
        jw = jw + STEP*np.einsum('ntj,nj->nt', jh, gv*r)
        jp = jp + STEP*((ju*gq[:, None, :] - jp*(2*q*gq*u)[:, None, :]) @ KX)
        w, p = w+STEP*(v@r), p+STEP*((gq*u)@KX)
        if k == 0:
            zero = np.max(abs(p-source[:, :2]@X))
    frozen = np.array(json.loads((out.parent.parent/'entry-adjoint-zero.json').read_text())['ten_thousandths'])/10000
    signed = vs[23].T@vs[24]/n - frozen[23]
    direct = np.linalg.norm(fs[-1]-np.array([2.9665,3.9399,-4.7822]))
    if zero != 0 or max(abs(fs[1]-STEP*(vs[0].T@vs[0]/n)@Y)) > 1e-11:
        raise ArithmeticError('initialization or first-step convention failed')
    residuals = Y-np.array(fs)
    np.savez(out.with_suffix('.npz'), factor=fq.factor, upper=upper, residuals=residuals)
    defects = []
    transported = vs[-1].copy()
    for v, c in zip(vs[-2::-1], frozen[::-1]):
        defects.append(v.T @ transported / n - c)
        transported -= STEP * (v @ c)
    stack_norm = np.linalg.norm(np.vstack(defects), ord=2)
    return dict(power=power, seed=seed, stack_norm=stack_norm, predictions=np.array(fs).tolist(), last_cross=(signed+frozen[23]).tolist(),
                block_error=np.linalg.norm(signed,ord=2), endpoint_deviation=direct,
                rank=[fq.rank,fb.rank], zero_clock=zero)


def upper_features(z, factor, upper, residuals):
    """Upper row path with fixed model coefficients and supplied Gaussian coordinates."""
    n = len(z)
    drive = z@factor
    history = np.zeros((n, D))
    w = np.zeros(n)
    for k in range(25):
        j = 3*k
        idx = slice(j,j+3)
        v = np.tanh(drive[:, idx] + history[:, :j]@upper[:j, idx])
        if k == 24:
            return v23, v
        history[:, idx] = w[:, None] * (1-v*v)*residuals[k]
        w += STEP*(v@residuals[k])
        if k == 23:
            v23 = v.copy()


if __name__ == '__main__':
    out = Path(sys.argv[1])
    power, seed = int(sys.argv[2]), int(sys.argv[3])
    if out.exists() or out.with_suffix('.npz').exists():
        raise FileExistsError(out)
    basis = json.loads(Path(sys.argv[4]).read_text())['basis'] if len(sys.argv)>4 else None
    result = compute(power, seed, out, target_basis=basis)
    out.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(result['predictions'][-1], result['block_error'],result['endpoint_deviation'])
