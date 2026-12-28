"""Keep the normalized prediction response explicit as squared loss becomes small."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

from experiment import X, Y
from gaussian_capture import StableHistory, diagnostic, rms
from tp_history import gaussian_points


def tanh_secant(old, change):
    out = np.empty_like(old)
    small = abs(change)<.01
    delta = change[small]
    t = np.tanh(delta)
    scale = np.ones_like(t)
    np.divide(t,delta,out=scale,where=delta!=0)
    v = np.tanh(old[small])
    out[small] = (1-v*v)*scale/(1+v*t)
    out[~small] = (np.tanh(old[~small]+change[~small])-np.tanh(old[~small]))/change[~small]
    return out


def run(power,seed,archive):
    n,d,K=2**power,.15,96
    z=gaussian_points(power,2+3*K,seed)
    fwd=StableHistory(gaussian_points(power,3*K,seed+1))
    bwd=StableHistory(z[:,2:])
    pre=z[:,:2]@X
    q=np.tanh(pre)
    h=fwd.apply(q,bwd)
    w=np.zeros(n)
    mag=np.linalg.norm(Y)
    direction=Y/mag
    oldq,oldb=np.empty((n,3*K),order='F'),np.empty((n,3*K),order='F')
    wcap,M,consistency=0.,6.,0.
    rates=[]
    remainders=[]
    nodes=[]
    for k in range(K+1):
        v=np.tanh(h)
        residual=mag*direction
        consistency=max(consistency,float(np.linalg.norm(Y-v.T@w/n-residual)))
        b=w[:,None]*(1-v*v)
        p=3*max(0,k-1)
        qq,bb=oldq[:,:p],oldb[:,:p]
        u=bwd.apply(b,fwd)+d*qq@(bb.T@b/n) if k else np.zeros_like(q)
        if k in (24,60,72,84,96):
            nodes.append(dict(k=k,**diagnostic(q,v,b,u,w,residual,M,wcap)))
        if k==K:
            break
        step=d*mag
        dp=((1-q*q)*u*direction)@(X.T@X)
        dq=tanh_secant(pre,step*dp)*dp
        next_q=np.tanh(pre+step*dp)
        raw=fwd.apply(dq,bwd) if k else np.zeros_like(q)
        dh=raw+d*(bb@(qq.T@dq/n))+(b*direction)@(q.T@next_q/n)
        dv=tanh_secant(h,step*dh)*dh
        dw=v@direction
        new_w=w+step*dw
        response=(v.T@dw + dv.T@new_w)/n
        if k>=24:
            c = (1-q*q)*u
            Gq = q.T@q/n
            Gb = b.T@b/n
            tangent = v.T@v/n + Gb*Gq + (c.T@c/n)*(X.T@X)
            eig = np.linalg.eigvalsh(tangent)
            middle = np.sqrt(max(0.,np.sum(Gb*Gq*direction[:,None]*direction)))
            curvature = (rms(dw)*rms(dh)
                         + (.5*4/(3*np.sqrt(3)))*(np.mean(abs(w[:,None])*dh**2,axis=0)
                                                   + np.mean(abs(u)*dp**2,axis=0))
                         + rms(b)*middle*rms(dq))
            bend = np.linalg.norm(response-tangent@direction)
            bound = step*np.linalg.norm(curvature)
            if bend>bound+1e-10:
                raise ArithmeticError('Taylor bound fails')
            linear = max(abs(1-d*eig[0]), abs(1-d*eig[-1]))
            remainders.append(dict(k=k,bend=float(bend),bound=float(bound),lower=float(eig[0]),
                                   upper=float(eig[-1]),factor=float(linear+d*bound)))
        rotated=direction-d*response
        factor=np.linalg.norm(rotated)
        if not 0<factor<10:
            raise ArithmeticError('Degenerate or nonfinite radial update')
        rates.append(float(factor))
        if k:
            oldq[:,p:p+3],oldb[:,p:p+3]=q,b*residual
            M+=d*np.sqrt(max(0.,np.sum(((b*residual).T@(b*residual)/n)*(q.T@q/n))))
        wcap+=d*np.linalg.norm(residual,1)
        w,h,pre,q=new_w,h+step*dh,pre+step*dp,next_q
        mag,direction=mag*factor,rotated/factor
    if consistency>1e-8 or abs(archive['checks'][0]['norm']-nodes[0]['norm'])>.015:
        raise ArithmeticError('Prediction comparison failed')
    if not .5<mag/archive['checks'][-1]['norm']<2:
        raise ArithmeticError('Terminal comparison failed')
    low,high=0.,1.
    for _ in range(50):
        mid=(low+high)/2
        if np.prod(np.array(rates[24:])+d*mid)/np.sqrt(2)<1.9e-6:
            low=mid
        else:
            high=mid
    err=[fwd.orthogonality_error(),bwd.orthogonality_error(),float(np.max(abs(
         fwd.basis[:,:fwd.rank].T@bwd.images[:,:bwd.rank]/n - fwd.images[:,:fwd.rank].T@bwd.basis[:,:bwd.rank]/n)))]
    if max(err)>1e-8:
        raise ArithmeticError('Gram consistency check failed')
    return dict(power=power,seed=seed,nodes=nodes,rates=rates,remainders=remainders,consistency=consistency,
                errors=err,ranks=[fwd.rank,bwd.rank],omitted=[len(fwd.omitted),len(bwd.omitted)],
                upper_rate=max(rates[24:]),suffix_product=float(np.prod(rates[24:])),
                normalized_error_allowance=low,sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=='__main__':
    path=Path(sys.argv[1])
    power=int(sys.argv[2])
    archive=json.loads((path.parent/f'gaussian-capture-{2**power}.json').read_text())
    result=run(power,{13:28003,14:29009}[power],archive)
    with path.open('x') as stream:
        json.dump(result,stream,allow_nan=False,indent=2)
    print(power,result['consistency'],result['upper_rate'],result['suffix_product'],result['normalized_error_allowance'])
