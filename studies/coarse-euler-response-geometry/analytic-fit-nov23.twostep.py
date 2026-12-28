"""Targeted two-update diagnostic on the effective-step scale of a saturated readout."""
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import ndtri, roots_hermitenorm
from scipy.stats import qmc


out = Path(__file__).resolve().parents[2] / "data/generated/coarse-euler-response-geometry"
initial = json.loads((out / "population-check/certificate.json").read_text())
a_lo, a_hi = map(Fraction, initial["alpha"])
b_lo, b_hi = map(Fraction, initial["beta"])
assert 1 - a_hi**2/b_lo > Fraction(".0310056")
assert 1 - a_lo**2/b_hi < Fraction(".03100582")
assert a_lo/b_hi > Fraction("82.56425") and a_hi/b_lo < Fraction("82.56428")

g_bounds, g13_bounds, g23_bounds = [tuple(map(Fraction, pair)) for pair in initial["G_entries"]]
z1, z2, z3 = [tuple(map(Fraction, pair)) for pair in initial["Gy"]]
assert z1[0] > 0 and z2[0] > 0 and z3[1] < 0
c3_upper = 50 * b_hi * g_bounds[1] + 2 * z3[1] * (g13_bounds[0] * z1[0] + g23_bounds[0] * z2[0])
step_cap = Fraction("2.85")
assert 8*a_lo - 12*step_cap*b_hi > 0
squared_readout = 200*a_hi*step_cap**2 - 200*b_lo*step_cap**3 + c3_upper*step_cap**4
assert squared_readout < Fraction("4.292")**2
assert (5 - Fraction("4.292"))**2 > Fraction(1, 2)


def covariance(name):
    s, u, v = [sum(map(float, pair))/2 for pair in initial[name]]
    return np.array([[s, 0, u], [0, s, v], [u, v, s]])


x = np.array([[1, 0, .6], [0, 1, .8]])
y = np.array([3, 4, -5])
T, G = covariance("T_entries"), covariance("G_entries")
nodes, weights = roots_hermitenorm(35)
weights /= np.sqrt(2*np.pi)


def integrate(power, seed):
    def normals(dim, shift):
        return ndtri(qmc.Sobol(dim, scramble=True, seed=seed+shift).random_base2(power))
    h0 = normals(3, 0) @ np.linalg.cholesky(T).T
    v0 = np.tanh(h0)
    lower = normals(5, 1)
    p = lower[:, :2] @ x
    q = np.tanh(p)
    h = normals(3, 2) @ np.linalg.cholesky(T).T
    v = np.tanh(h)

    def prediction(d):
        r = y-d*(G@y)
        # Remove the deterministic diagonal factor d*r from B to avoid
        # conditioning problems as an individual residual approaches zero.
        b0 = (v0@y)[:, None]*(1-v0*v0)
        C = b0.T @ b0 / len(b0)
        M = np.linalg.solve(T, h0.T @ b0 / len(b0))
        eta = lower[:, 2:] @ np.linalg.cholesky(C).T
        u = (q@M + eta)*(d*r)
        q2 = np.tanh(p + d*((1-q*q)*u)@(x.T@x))
        cross = q.T@q2 / len(q2)
        coeff = np.linalg.solve(T, cross)
        delta = q2 - q@coeff
        variance = np.mean(delta**2, axis=0)
        response = np.linalg.solve(C, eta.T@q2 / len(q2))
        b = (v@y)[:, None]*(1-v*v)
        mean = h@coeff + b@(response + (d*d*r)[:, None]*cross)
        w2 = d*(v@(y+r))
        return np.array([np.mean(w2*(np.tanh(mean[:, j, None] + np.sqrt(variance[j])*nodes)@weights))
                         for j in range(3)])
    return prediction


def fraction(f):
    return float(np.sum((y-f)**2)/50)


if __name__ == "__main__":
    print("one-step minimum range", float(1-a_hi**2/b_lo), float(1-a_lo**2/b_hi))
    print("minimizing step range", float(a_lo/b_hi), float(a_hi/b_lo))
    lower_scale = (5-1/np.sqrt(2)) / (2*np.sqrt(y@G@y))
    trial = integrate(13, 2300)
    best = minimize_scalar(lambda d: fraction(trial(d)), bounds=(lower_scale, 4*lower_scale),
                           method="bounded", options={"xatol": .02, "maxiter": 16})
    print("coarse scale interval, minimizing sample step, sample fraction", lower_scale,
          4*lower_scale, best.x, best.fun)
    d_one = (y@G@y)/((G@y)@(G@y))
    for seed in (2303, 2306):
        ev = integrate(16, seed)
        for step in (best.x, d_one, 2*d_one):
            f = ev(step)
            print("held-out seed, step, prediction, loss fraction", seed, step, f, fraction(f))
