"""Full two-sided Gaussian recursion with a fixed terminal capture diagnostic."""
import hashlib
import json
import platform
import sys
from pathlib import Path

import numpy as np
import scipy

from capture import RADII, SLOPE, clipping_bound, rms
from experiment import X, Y
from tp_history import QueryHistory, gaussian_points


class StableHistory(QueryHistory):
    def __init__(self, innovations):
        super().__init__(innovations)
        self.omitted = []

    def apply(self, Q, opposite):
        n = len(Q)
        result = np.empty_like(Q)
        for j, column in enumerate(Q.T):
            basis = self.basis[:,:self.rank]
            resid = column.copy()
            coef = np.zeros(self.rank)
            for _ in range(2):
                h = basis.T @ resid/n
                coef += h
                resid -= basis@h
            scale = np.linalg.norm(resid)/np.sqrt(n)
            ob = opposite.basis[:,:opposite.rank]
            oi = opposite.images[:,:opposite.rank]
            conditional = self.images[:,:self.rank]@coef
            if scale <= 1e-12*max(1.,rms(column)):
                result[:, j] = conditional + ob@(oi.T@resid/n)
                self.omitted.append(float(scale))
                continue
            direction = resid/scale
            noise = self.innovations[:,self.rank]
            image = noise + ob@((oi.T@direction-ob.T@noise)/n)
            result[:,j] = conditional+scale*image
            self.basis[:,self.rank], self.images[:,self.rank] = direction,image
            self.rank += 1
            self.pivots.append(float(scale))
        return result


def diagnostic(q, v, b, u, w, residual, M, wcap):
    n = len(w)
    c = u*(1-q*q)
    gram = v.T@v/n + (b.T@b/n)*(q.T@q/n) + (c.T@c/n)*(X.T@X)
    eig = np.linalg.eigvalsh(gram)
    assert eig[0] >= -1e-10
    S = np.sqrt(eig[-1])
    h = (M+1)*RADII
    db = RADII+clipping_bound(w,np.minimum(1,SLOPE*h))
    squared = np.zeros_like(RADII)
    for i in range(3):
        bound = rms(b[:,i])
        dc = M*db+RADII*(bound+db)+clipping_bound(u[:,i],np.minimum(1,SLOPE*RADII))
        squared += h**2+(db+bound*RADII)**2+dc**2
    delta = np.sqrt(squared)
    alpha = min(eig[0],2/.15-eig[-1])-delta*(2*S+delta)
    cap = RADII*alpha/(S+delta)
    j = np.argmax(cap)
    R = np.linalg.norm(residual)
    return dict(norm=float(R),spectrum=eig.tolist(),radius=RADII[j],alpha=alpha[j],capacity=cap[j],
                ratio=R/cap[j] if cap[j]>0 else None,M=M,wcap=wcap,
                tail100=rms(np.maximum(abs(u)-100.,0.)).tolist())


def run(power, seed, archived):
    n, step, K = 2**power, .15, 96
    z = gaussian_points(power,2+3*K,seed)
    fwd = StableHistory(gaussian_points(power,3*K,seed+1))
    bwd = StableHistory(z[:,2:])
    pre = z[:,:2]@X
    w = np.zeros(n)
    oldq, oldb = np.empty((n,3*K),order='F'), np.empty((n,3*K),order='F')
    window = []
    first = None
    M, wcap = 6., 0.
    for k in range(K+1):
        q = np.tanh(pre)
        if k != 1:
            raw = fwd.apply(q,bwd)
        p = 3*max(0,k-1)
        qq,bb = oldq[:,:p],oldb[:,:p]
        v = np.tanh(raw+step*(bb@(qq.T@q/n)))
        F = v.T@w/n
        residual = Y-F
        b = w[:,None]*(1-v*v)
        if k:
            u = bwd.apply(b,fwd) + step*(qq@(bb.T@b/n))
        if first is None and residual@residual<.5:
            first = k
        if k in (24,60,72,84,96):
            if k == 24 and np.linalg.norm(F-archived)>.03:
                raise ArithmeticError(f'Step 24 fails archive comparison {F}')
            window.append(dict(k=k,F=F.tolist(),**diagnostic(q,v,b,u,w,residual,M,wcap)))
        if k==K:
            break
        if k:
            pre += step*((1-q*q)*u*residual)@(X.T@X)
            oldq[:,p:p+3],oldb[:,p:p+3] = q,b*residual
            M += step*np.sqrt(max(0.,np.sum(((b*residual).T@(b*residual)/n)*(q.T@q/n))))
        wcap += step*np.linalg.norm(residual,1)
        w += step*(v@residual)
    lhs=fwd.basis[:,:fwd.rank].T@bwd.images[:,:bwd.rank]/n
    rhs=fwd.images[:,:fwd.rank].T@bwd.basis[:,:bwd.rank]/n
    errors=[fwd.orthogonality_error(),bwd.orthogonality_error(),float(np.max(abs(lhs-rhs)))]
    if max(errors)>1e-8:
        raise ArithmeticError('Gaussian replay consistency check failed')
    return dict(power=power,seed=seed,first=first,checks=window,errors=errors,
                ranks=[fwd.rank,bwd.rank],omitted=[len(fwd.omitted),len(bwd.omitted)],
                max_dropped=[max(fwd.omitted,default=0.),max(bwd.omitted,default=0.)])


if __name__ == '__main__':
    path = Path(sys.argv[1])
    root = Path(__file__).resolve().parents[2]/'data/generated/coarse-euler-response-geometry'
    ref = np.array(json.loads((root/'one-percent-a/points65536.json').read_text())['nodes'][-1]['F'])
    power=int(sys.argv[2])
    result = run(power,{13:28003,14:29009}[power],ref)
    result.update(numpy=np.__version__,scipy=scipy.__version__,python=platform.python_version(),
                  sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    with path.open('x') as stream:
        json.dump(result,stream,allow_nan=False,indent=2)
    print(result['power'],result['ranks'],result['omitted'],[(r['k'],r['norm'],r['ratio']) for r in result['checks']])
