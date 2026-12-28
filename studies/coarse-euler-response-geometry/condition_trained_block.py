"""Average initial target coordinates before measuring trained cross-time errors."""
import json
import sys
from pathlib import Path

import numpy as np

from correlated_fields import D, STEP, upper_features
from tp_history import gaussian_points


def conditional(frozen, c23, p, seed):
    tail = gaussian_points(6, D-p, seed)
    # Two independent randomized integrations for every fixed outer point.
    norms, sqa, cov, split = [], np.zeros((3,3)), np.zeros((3,3)), 0.
    for idx, z in enumerate(tail):
        means = []
        for j in range(2):
            points = np.empty((512,D))
            points[:, :p] = gaussian_points(9, p, seed+2*idx+j+1)
            points[:, p:] = z
            v, v_next = upper_features(points, **frozen)
            means.append(v.T @ v_next / len(v) - c23)
        mean = (means[0]+means[1])/2
        sqa += mean.T@mean
        cross = means[0].T@means[1]
        cov += (cross+cross.T)/2
        norms.append(np.linalg.norm(mean, ord=2))
        split += np.linalg.norm(means[0]-means[1], ord=2)**2
    return dict(integrated=p, outer_rows=len(tail), inner_rows=512, seed=seed,
                mean_norm=np.mean(norms), largest_norm=max(norms),
                rms=np.sqrt(np.linalg.eigvalsh(sqa/len(tail))[-1]),
                debiased_squared_eigenvalues=np.linalg.eigvalsh(cov/len(tail)).tolist(),
                rms_split_difference=np.sqrt(split/len(tail)))


def check_direction(frozen, seed):
    # Verify the analytic first variation of the upper response, independently
    # of the source moment recursion used to obtain the coefficients.
    rng = np.random.default_rng(seed)
    z = rng.standard_normal((16,D))
    direction = rng.standard_normal((16,D))
    noise = z@frozen['factor']
    dn = direction@frozen['factor']
    history = np.zeros_like(noise)
    delta = np.zeros_like(noise)
    w, dw = np.zeros(len(z)), np.zeros(len(z))
    for k, r in enumerate(frozen['residuals']):
        j, sl = 3*k, slice(3*k,3*k+3)
        coef=frozen['upper'][:j,sl]
        v = np.tanh(noise[:,sl]+history[:,:j]@coef)
        dv = (1-v*v)*(dn[:,sl]+delta[:,:j]@coef)
        if k==24:
            break
        delta[:,sl]=(dw[:,None]*(1-v*v)-2*w[:,None]*v*dv)*r
        history[:,sl]=w[:,None]*(1-v*v)*r
        dw+=STEP*(dv@r)
        w+=STEP*(v@r)
    eps=1e-6
    plus=upper_features(z+eps*direction,**frozen)[1]
    minus=upper_features(z-eps*direction,**frozen)[1]
    error=np.max(abs(dv-(plus-minus)/(2*eps)))
    if error>1e-5:
        raise ArithmeticError('Gate derivative check failed')
    return error


if __name__=='__main__':
    path=Path(sys.argv[1])
    c=np.array(json.loads((path.parent.parent/'entry-adjoint-zero.json').read_text())['ten_thousandths'][-1])/10000
    result={}
    for power, seed in ((12,48161),(13,60373)):
        with np.load(path.parent/f'run{power}.npz') as data:
            f=dict(data)
        result[str(power)] = dict(check=check_direction(f,seed),runs=[conditional(f,c,p,seed+1000*p) for p in (3,6)])
    with path.open('x') as stream:
        json.dump(result,stream,indent=2,allow_nan=False)
    print(result)
