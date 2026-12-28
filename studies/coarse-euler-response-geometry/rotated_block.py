"""Integrate signed trained responses along six selected rather than chronological coordinates."""
import json
import sys
from pathlib import Path

import numpy as np

from correlated_fields import D, STEP, upper_features
from tp_history import gaussian_points


def active_basis(frozen, seed):
    z=gaussian_points(12,D,seed)
    n=len(z)
    q=frozen['factor']
    noise=z@q
    b=np.zeros((n,D))
    jb=np.zeros((n*D,D),order="F")
    w=np.zeros(n)
    dw=np.zeros((n,D))
    for k,r in enumerate(frozen['residuals']):
        j=3*k
        sl=slice(j,j+3)
        coef=frozen['upper'][:j,sl]
        v=np.tanh(noise[:,sl]+b[:,:j]@coef)
        dv=((jb[:,:j]@coef).reshape(n,D,3)+q[:,sl])*(1-v*v)[:,None,:]
        if k==24:
            break
        if k==23:
            old,grad_old=v.copy(),dv.copy()
        jb[:,sl]=((dw[:,:,None]*(1-v*v)[:,None,:]-dv*(2*w[:,None]*v)[:,None,:])*r).reshape(n*D,3)
        b[:,sl]=w[:,None]*(1-v*v)*r
        dw+=STEP*np.einsum('ntj,j->nt',dv,r)
        w+=STEP*(v@r)
    gram=np.zeros((D,D))
    for i in range(3):
        for t in range(3):
            jac=grad_old[:,:,i]*v[:,t,None]+dv[:,:,t]*old[:,i,None]
            gram+=jac.T@jac/n
    eig,vec=np.linalg.eigh(gram)
    return vec[:,::-1],eig[::-1]


def integrate(frozen, rotation, c, seed):
    args=dict(frozen)
    args['factor']=rotation.T@args['factor']
    p=6
    tail=gaussian_points(6,D-p,seed)
    mean_norm,prod,noise=[],np.zeros((3,3)),[]
    for idx,z in enumerate(tail):
        means=[]
        for j in range(2):
            points=np.empty((2048,D))
            points[:,:p]=gaussian_points(11,p,seed+2*idx+j+1)
            points[:,p:]=z
            a,b=upper_features(points,**args)
            means.append(a.T@b/len(points)-c)
        pair=means[0].T@means[1]
        prod+=(pair+pair.T)/2
        mean_norm.append(np.linalg.norm((means[0]+means[1])/2,ord=2))
        noise.append(np.linalg.norm(means[0]-means[1],ord=2))
    return dict(mean_norm=np.mean(mean_norm),largest_norm=max(mean_norm),
                split_moment_eigenvalues=np.linalg.eigvalsh(prod/len(tail)).tolist(),
                split_rms=np.linalg.norm(noise)/np.sqrt(len(tail)))


if __name__=='__main__':
    p=Path(sys.argv[1])
    power,seed=int(sys.argv[2]),int(sys.argv[3])
    with np.load(p.parent/f'run{power}.npz') as f:
        frozen=dict(f)
    c=np.array(json.loads((p.parent.parent/'entry-adjoint-zero.json').read_text())['ten_thousandths'][-1])/10000
    q=frozen['factor']
    endpoint=np.linalg.qr(np.column_stack([q[:,:3],q[:,72:]]),mode='complete')[0]
    active,eig=active_basis(frozen,seed)
    output=dict(terminal=integrate(frozen,endpoint,c,seed+1),active=integrate(frozen,active,c,seed+2),
                residual_gradient_fraction=eig[6:].sum()/eig.sum())
    with p.open('x') as f:
        json.dump(output,f,indent=2)
    print(output)
