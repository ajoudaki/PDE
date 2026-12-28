"""Conditional Gaussian step-two law and importance sampling of its rare active features."""
import sys
from pathlib import Path

import numpy as np
from search import digest, write

P = np.array([[1.,.04,.06],[.04,1.,.08],[.06,.08,1.]])
L = np.array([.5,1.,1.5])
ALPHA = 1/3
CONTRAST = np.array([[1.,-1.,0.],[1.,1.,-2.]]).T / np.sqrt([2.,6.])
COUNT = 262144


def covariance(a,b):
    return a.T@b / len(a)


def integrate(seed):
    rng = np.random.default_rng(seed)
    a = rng.multivariate_normal(np.zeros(3),P,COUNT)
    q = np.tanh(a)
    cq = covariance(q,q)
    z = rng.multivariate_normal(np.zeros(3),cq,COUNT)
    v = np.tanh(z)
    gate = 1-v*v
    proj = v@L
    D = proj[:,None]*gate
    cd = covariance(D,D)
    J = covariance(gate,gate)*L[None,:] - np.diag(2*np.mean(D*v,axis=0))
    t = covariance(v,v)@L
    residual = L-ALPHA*t
    H = q@J.T + rng.multivariate_normal(np.zeros(3),cd,COUNT)
    drift = ((1-q*q)*residual*H)@P
    result = []
    for label_scale in (8,32,128,512,2048):
        power = (ALPHA*label_scale)**2
        q2 = np.tanh(a + power*drift)
        corr = covariance(q,q2)
        base = np.linalg.solve(cq,corr)
        innovation = q2-q@base
        adjoint = np.linalg.solve(cd,covariance(H,innovation))
        S = covariance(innovation,innovation)
        gram_q2 = covariance(q2,q2)
        for importance in ([False,True] if label_scale<=32 else [True]):
            if importance:
                prefix = rng.multivariate_normal(np.zeros(2),cq[:2,:2],COUNT)
                coeff = np.linalg.solve(cq[:2,:2], cq[:2,2])
                mean = prefix@coeff
                sd = np.sqrt(cq[2,2]-cq[:2,2]@coeff)
                tau = rng.standard_cauchy(COUNT)*10
                endpoint = (tau/power - np.tanh(prefix)@L[:2])/L[2]
                valid = abs(endpoint)<1
                x = np.column_stack([prefix[valid],np.arctanh(endpoint[valid])])
                density = np.exp(-.5*((x[:,2]-mean[valid])/sd)**2)/(sd*np.sqrt(2*np.pi))
                weight = density*(np.pi*10*(1+(tau[valid]/10)**2)) / (power*L[2]*(1-endpoint[valid]**2))
            else:
                x = rng.multivariate_normal(np.zeros(3),cq,COUNT)
                weight = np.ones(COUNT)
            V = np.tanh(x)
            U = V@L
            Drow = U[:,None]*(1-V*V)
            z2 = (x@base + Drow@adjoint + power*(Drow*residual)@corr +
                  rng.multivariate_normal(np.zeros(3),S,len(x)))
            new = np.tanh(z2)
            contrast = new@CONTRAST
            g = (contrast.T*weight)@contrast/COUNT
            gates = np.exp(-abs(z2))
            gates = (2*gates/(1+gates*gates))**2
            w2 = np.sqrt(power)*(V@(L+residual))
            weighted = w2[:,None]*gates
            middle = ((weighted.T*weight)@weighted/COUNT)*gram_q2
            result.append(dict(seed=seed,scale=label_scale,importance=importance,
                               transverse=np.linalg.eigvalsh(g).tolist(),
                               rescaled=(power*np.linalg.eigvalsh(g)).tolist(),
                               middle=np.linalg.eigvalsh(middle).tolist(),
                               initial_innovation=np.linalg.eigvalsh(S).tolist()))
    return result


if __name__=="__main__":
    out=Path(sys.argv[1]); out.mkdir(exist_ok=False,parents=True)
    write(out/"rare.json",[row for seed in (113,271) for row in integrate(seed)])
    write(out/"manifest.json",dict(source=digest(__file__),results=digest(out/"rare.json"),
                                   imported=digest(Path(__file__).with_name("search.py")),status="complete"))
