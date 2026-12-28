"""Bounded predeclaration and screening for the rigorous initialization prefix.

Use one Gaussian draw, seed 20261123, n=6 and s=4. Try constant h=1/20
first. If a bounded 12000-step screen fails the derivative-stability or tail
entry test, halve h twice; only then try s=1 at the same three steps. Use
the earliest (or nearby) entry with a strictly positive quantitative capture
margin. Float screening selects the entry, interval arithmetic certifies the
original map. For the exact prefix use a rational-open box in original A,W
around the draw, w=0. Increase arithmetic precision, or decrease the open
box radius, when wrapping requires it. Stop at a proven exact prefix and
tail or the ten-minute computational budget. No resampling.
"""

from pathlib import Path
import sys

import numpy as np

from original_capture import certificate

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/generated/euler-three-escape/original-prefix"
OUT.mkdir(parents=True, exist_ok=True)
N = 6
SEED = 20261123
X = np.array([[1.,0.,.6],[0.,1.,.8]])
G = X.T @ X

def screen():
    rng = np.random.default_rng(SEED)
    A0 = rng.normal(size=(N,2))
    W0 = rng.normal(size=(N,N))/np.sqrt(N)
    for s in (4,1):
        for hden in (20,40,80):
            A,W = A0.copy(),W0.copy()
            w = np.zeros(N)
            eta = 2/(3*hden)
            for k in range(12001):
                a = A@X
                H = np.tanh(a)
                U = np.tanh(W@H)
                r = s*np.array([3.,4.,-5.])-w@U/N
                b = w[:,None]*(1-U**2)
                c = W.T@b
                if k%10==0 and np.linalg.norm(r)<0.1:
                    result=certificate(r,H,U,b,c,a,w,W,W0,np.max(abs(w)),eta)
                    if result['ratio']>1.05:
                        print('screen',s,hden,k,'R',result['radius'],'ratio',result['ratio'],'residual',np.linalg.norm(r),flush=True)
                        np.savez(OUT/'screen.npz',A0=A0,W0=W0,s=s,hden=hden,k=k,R=result['radius'])
                        return
                w += eta*(U@r)
                W += eta/N*((b*r)@H.T)
                A += eta*((c*(1-H**2)*r)@X.T)
            print('no entry',s,hden,np.linalg.norm(r),flush=True)
    sys.exit(1)

if __name__=='__main__':
    screen()
