"""Numerical scoping of the actual six-wide seed, in the mobility metric."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvalsh


N = 6
SQ = np.sqrt(N)
X = np.array([[1., 0., .6], [0., 1., .8]])
Y = 4 * np.array([3., 4., -5.])
DIM = 2*N + N*N + N


def initial():
    rng = np.random.default_rng(20261123)
    return np.r_[rng.normal(size=(N, 2)).ravel() / SQ,
                 rng.normal(size=(N, N)).ravel() / SQ, np.zeros(N)]


def fields(t, p, output=False):
    A = p[:2*N].reshape(N, 2)*SQ
    W = p[2*N:-N].reshape(N, N)
    w = p[-N:]*SQ
    u = np.tanh(A @ X)
    v = np.tanh(W @ u)
    f = w @ v / N
    r = Y - f
    if output:
        return r
    q = w[:, None]*(1-v*v)
    dA = ((W.T @ q)*(1-u*u)*r) @ X.T / (3*SQ)
    dW = (q*r) @ u.T / (3*N)
    dw = v @ r / (3*SQ)
    return np.r_[dA.ravel(), dW.ravel(), dw]


def main():
    t = np.linspace(0, 35, 141)
    sol = solve_ivp(fields, (0,t[-1]), initial(), method="DOP853",rtol=2e-12,
                    atol=1e-13, t_eval=t)
    mu = []
    for theta in sol.y.T:
        jac = np.array([fields(0,theta + 1e-24j*e).imag*1e24 for e in np.eye(DIM)]).T
        mu.append(eigvalsh(jac)[-1])
    for k in [4, 12, 20, 40, 60, 80, 98, 120, 140]:
        delta = np.linalg.norm(fields(0,sol.y[:,k],True))
        print(f"t={t[k]:6.2f} delta={delta:10.3e} mu={mu[k]:9.3e} integral={np.trapz(mu[:k+1],t[:k+1]):8.4f}")


if __name__ == "__main__":
    main()
