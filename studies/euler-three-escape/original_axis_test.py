"""Can the cone estimate explain the observed residual direction before local capture?"""
import csv
import numpy as np
from original_probe import X, Y, GRAM, ROOT


def run(s):
    n, seed = 128, 51
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(n,2)) @ X
    W = rng.normal(size=(n,n)) / np.sqrt(n)
    w = np.zeros(n)
    y = s*Y
    eta = (2/3)*.03/(1+s)
    marks = iter((.001, 1e-6, 1e-10))
    mark = next(marks)
    for k in range(round(48/(1.5*eta))+1):
        H = np.tanh(a)
        U = np.tanh(W @ H)
        r = y-w @ U/n
        b = w[:,None]*(1-U**2)
        c = W.T @ b
        d = np.linalg.norm(r)
        if d*d <= (y@y)*mark:
            p0 = np.linalg.norm(w)/np.sqrt(n)
            Qe = np.linalg.norm(W,2)
            Me = max(abs(w))
            gamma = (5*s-d)/2
            ell = p0*np.expm1(2*d/gamma)
            P = p0+ell
            Q = 1+Qe+ell
            M = Me+2*np.sqrt(3)*P**2*d/gamma**2
            Astar = 2*np.sqrt(3)*Q*P**3*d/gamma**2
            Bstar = ell+Me*(ell+Qe*Astar)
            Bs = np.minimum(P,np.sqrt(np.mean(b**2,axis=0))+Bstar)
            Cs = np.minimum(Q*Bs,np.sqrt(np.mean(c**2,axis=0))+ell*Bs+Qe*Bstar)
            cross = Cs[2]*np.linalg.norm(Cs[:2]*np.array([.6,.8]))
            Z = np.sqrt(3)*P*(1+Q**2)
            E = 3*Q*P**3 + M*Z**2/2 + np.sqrt(3)*Z
            L = 2*np.sqrt(3)*E*d+(3+np.sqrt(3)*P*Z)**2
            yield dict(s=s,k=k,mark=mark,observed=np.linalg.norm(r[:2])/d,
                       max_angle_at_eta_zero=min((5*s-d)/(20*s),(gamma/P)**2/(4*cross)),
                       max_step_at_angle_zero=(gamma/P)**2/L,actual_eta=eta)
            mark = next(marks,None)
            if mark is None:
                return
        w += eta*(U@r)
        W += (eta/n*(b*r)) @ H.T
        a += eta*((c*(1-H**2))*r) @ GRAM
    raise RuntimeError('Incomplete threshold history')


if __name__ == '__main__':
    folder=ROOT/'original-axis'
    folder.mkdir(exist_ok=True)
    rows=[r for s in (1,4,16,64) for r in run(s)]
    with (folder/'128-51-1.csv').open('x') as out:
        writer=csv.DictWriter(out,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
