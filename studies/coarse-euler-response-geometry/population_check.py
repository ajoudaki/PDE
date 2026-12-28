"""Width-first population loss after one and two simultaneous Euler steps."""

import argparse
import json
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.special import ndtri, roots_hermitenorm
from scipy.stats import qmc

OUT = Path(__file__).resolve().parents[2] / "data/generated/coarse-euler-response-geometry/population-check"
getcontext().prec = 34


class Interval:
    """Outward decimal endpoints. Point arguments are integers or decimal strings."""

    def __init__(self, lo, hi=None):
        self.lo = Decimal(lo)
        self.hi = Decimal(lo if hi is None else hi)

    @staticmethod
    def outward(lo, hi):
        return Interval(lo.next_minus(), hi.next_plus())

    def __add__(self, other):
        return self.outward(self.lo + other.lo, self.hi + other.hi)

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        products = (self.lo * other.lo, self.lo * other.hi,
                    self.hi * other.lo, self.hi * other.hi)
        return self.outward(min(products), max(products))

    def __truediv__(self, other):
        assert other.lo > 0 or other.hi < 0
        return self * self.outward(1 / other.hi, 1 / other.lo)

    def sqrt(self):
        assert self.lo >= 0
        return self.outward(self.lo.sqrt(), self.hi.sqrt())

    def exp(self):
        return self.outward(self.lo.exp(), self.hi.exp())

    def tanh(self):
        # Evaluate at each endpoint using monotonicity in t and in exp(2t).
        def at(x):
            z = (Interval(2) * Interval(x)).exp()
            return (z - ONE) / (z + ONE)
        return Interval(at(self.lo).lo, at(self.hi).hi)

    def pair(self):
        return [str(self.lo), str(self.hi)]


ZERO = Interval(0)
ONE = Interval(1)
TWO = Interval(2)
# The displayed bounds also follow from the alternating arctan series in
# pi/4 = 4 atan(1/5) - atan(1/239). Verify them with rational arithmetic.
PI = Interval("3.1415926535897932384626433832795028",
              "3.1415926535897932384626433832795029")


def verify_pi():
    def series(x):
        s = sum((-1)**j * x**(2*j + 1)/(2*j + 1) for j in range(30))
        return s, s + x**61 / 61
    a, b = series(Fraction(1, 5))
    c, e = series(Fraction(1, 239))
    assert Fraction(PI.lo) <= 16*a - 4*e <= 16*b - 4*c <= Fraction(PI.hi)


def legendre_num(x):
    z = x*x
    return ((((6435*z - 12012)*z + 6930)*z - 1260)*z + 35)


def quadrature():
    # Isolate the eight simple roots of P8. Its scaling cancels.
    bins = [(18, 19), (52, 53), (79, 80), (96, 97)]
    positive = []
    for lower, upper in bins:
        a, b = Fraction(lower, 100), Fraction(upper, 100)
        assert legendre_num(a) * legendre_num(b) < 0
        for _ in range(100):
            c = (a+b)/2
            if legendre_num(c)*legendre_num(a) < 0:
                b = c
            else:
                a = c
        left = Interval(a.numerator) / Interval(a.denominator)
        right = Interval(b.numerator) / Interval(b.denominator)
        positive.append(Interval(left.lo, right.hi))
    roots = [-x for x in positive[::-1]] + positive
    weights = []
    for j, root in enumerate(roots):
        coefficients, denominator = [ONE], ONE
        for k, other in enumerate(roots):
            if j == k:
                continue
            denominator = denominator * (root-other)
            coefficients = ([ZERO]+coefficients)
            for i in range(len(coefficients)-1):
                coefficients[i] = coefficients[i] - other*coefficients[i+1]
        integral = sum((a*TWO/Interval(i+1) for i, a in enumerate(coefficients)
                        if i % 2 == 0), ZERO)
        weight = integral / denominator
        assert weight.lo > 0
        weights.append(weight)
    nodes, weighted_density = [], []
    gaussian_normalizer = (TWO*PI).sqrt()
    for panel in range(32):
        midpoint = Interval(-8) + Interval(2*panel+1) / Interval(4)
        for root, weight in zip(roots, weights):
            node = midpoint + root/Interval(4)
            density = (-(node*node)/TWO).exp() / gaussian_normalizer
            nodes.append(node)
            weighted_density.append(weight/Interval(4) * density)
    return nodes, weighted_density


def kernel(v, c, diagonal, nodes, weights):
    scale = v.sqrt()
    a = c/scale
    b = None if diagonal else (v-c*c/v).sqrt()
    second = [] if diagonal else [b*z for z in nodes]
    mass = sum(weights, ZERO)
    total = ZERO
    # Simultaneous reflection of both variables preserves the integrand.
    for x, wx in zip(nodes[len(nodes)//2:], weights[len(nodes)//2:]):
        first = (scale*x).tanh()
        if diagonal:
            integral = mass * first
        else:
            base = a*x
            integral = sum((wy*(base+by).tanh()
                            for by, wy in zip(second, weights)), ZERO)
        total = total + wx*first*integral
    # Bound for the exact scalar covariances anywhere in their input intervals.
    return TWO*total + Interval("-6.2e-11", "6.2e-11")


def certificate():
    verify_pi()
    nodes, weights = quadrature()
    def entries(v, correlations):
        return [kernel(v, c, j == 0, nodes, weights)
                for j, c in enumerate(correlations)]
    t = entries(ONE, [ONE, Interval(".6"), Interval(".8")])
    g = entries(t[0], t)
    y = [Interval(3), Interval(4), Interval(-5)]
    z = [y[0]*g[0]+y[2]*g[1], y[1]*g[0]+y[2]*g[2],
         y[0]*g[1]+y[1]*g[2]+y[2]*g[0]]
    a = sum((p*q for p, q in zip(y,z)), ZERO)/Interval(50)
    b = sum((p*p for p in z), ZERO)/Interval(50)
    levels = {}
    for name, level in [("0.64",Interval(".64")), ("1/3",ONE/Interval(3))]:
        rad = (a*a-b*(ONE-level)).sqrt()
        levels[name] = [((a-rad)/b).pair(),((a+rad)/b).pair()]
    values = {}
    for d in (".6", "1.2","20","40","80","150","300"):
        step = Interval(d)
        values[d] = (ONE-TWO*a*step+b*step*step).pair()
    return {"T_entries":[x.pair() for x in t], "G_entries":[x.pair() for x in g],
            "Gy":[x.pair() for x in z], "alpha":a.pair(), "beta":b.pair(),
            "roots":levels, "loss_fraction":values}


def gaussian_design(dimension, seed):
    uniform = qmc.Sobol(dimension, scramble=True, seed=seed).random_base2(16)
    return ndtri(uniform)


def two_step_benchmark():
    d = 1.2
    x = np.array([[1., 0., .6], [0., 1., .8]])
    y = np.array([3., 4., -5.])
    gram_x = x.T @ x
    # The enclosed covariances are used only for their midpoint in this benchmark.
    cert = json.loads((OUT / "certificate.json").read_text())
    def matrix_from_entries(key):
        s, u, v = [sum(map(float, pair))/2 for pair in cert[key]]
        return np.array([[s,0,u],[0,s,v],[u,v,s]])
    t = matrix_from_entries("T_entries")
    g = matrix_from_entries("G_entries")
    r = y - d*g@y
    nodes, weights = roots_hermitenorm(35)
    weights = weights / np.sqrt(2*np.pi)
    runs = []
    for replicate in range(8):
        # Independent scrambles for the three successive population integrals.
        h = gaussian_design(3, 2300+3*replicate) @ np.linalg.cholesky(t).T
        v = np.tanh(h)
        w = d*(v@y)
        b = w[:,None]*r[None,:]*(1-v*v)
        D = b.T@b / len(b)
        S = h.T@b / len(b)
        sample = gaussian_design(5, 2301+3*replicate)
        p = sample[:,:2]@x
        q = np.tanh(p)
        xi = sample[:,2:] @ np.linalg.cholesky(D).T
        u = q@np.linalg.solve(t,S) + xi
        q2 = np.tanh(p+d*((1-q*q)*u)@gram_x)
        C = q.T@q2 / len(q)
        E = xi.T@q2 / len(q)
        tc = np.linalg.solve(t,C)
        # Evaluate as a Gram matrix for greater numerical stability.
        innovation = q2-q@tc
        omega = innovation.T@innovation / len(q)
        h = gaussian_design(3, 2302+3*replicate) @ np.linalg.cholesky(t).T
        v = np.tanh(h)
        w = d*(v@y)
        b = w[:,None]*r[None,:]*(1-v*v)
        mean = h@tc + b@(np.linalg.solve(D,E)+d*C)
        w2 = w+d*(v@r)
        f2 = []
        for j in range(3):
            conditional_tanh = np.tanh(mean[:,j,None] +
                                       np.sqrt(omega[j,j])*nodes) @ weights
            f2.append(float(w2 @ conditional_tanh / len(w2)))
        runs.append({"F2":f2, "loss_fraction":float(np.sum((y-f2)**2)/50)})
    return {"d":d,"points_per_integral":65536, "replicates":runs}


def save(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT/name).write_text(json.dumps(data, indent=2)+"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["certificate", "two-step"])
    args = parser.parse_args()
    if args.mode == "certificate":
        save("certificate.json", certificate())
    else:
        save("two-step.json", two_step_benchmark())
