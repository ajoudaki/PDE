"""Estimate useful integration times; this floating-point pilot proves no bounds."""
from pathlib import Path
import sys
from scipy.linalg import eigvalsh

import numpy as np
from scipy.integrate import solve_ivp


def main():
    x = np.array([[1, 0, .6], [0, 1, .8]])
    y = int(sys.argv[1]) * np.array([3, 4, -5])
    initial = np.loadtxt(Path(__file__).resolve().parents[2] / "data/generated/euler-three-escape/original-flow/initial.txt")

    def evaluate(z):
        a, w, out = z[:12].reshape(6, 2), z[12:48].reshape(6, 6), z[48:]
        u = np.tanh(a @ x)
        v = np.tanh(w @ u)
        r = y - v.T @ out / 6
        q = out[:, None] * (1 - v**2)
        da = ((w.T @ q) * (1 - u**2) * r) @ x.T / 3
        dw = (q * r) @ u.T / 18
        dz = np.r_[da.ravel(), dw.ravel(), v @ r / 3]
        if np.iscomplexobj(z):
            return dz
        return dz, np.linalg.norm(r), np.linalg.svd(v / np.sqrt(6), compute_uv=False)[-1], np.linalg.norm(w)

    times = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48, 56, 64, 80, 120, 160]
    sol = solve_ivp(lambda t, z: evaluate(z)[0], (0, 160), initial, t_eval=times,
                    method="LSODA", dense_output=True, rtol=1e-10, atol=1e-12)
    if not sol.success:
        raise RuntimeError(sol.message)
    scale = np.r_[np.full(12, np.sqrt(6)), np.ones(36), np.full(6, np.sqrt(6))]
    grid = np.r_[np.linspace(0, 3, 121), np.linspace(3.05, 10, 140), np.linspace(10.25, 40, 120)]
    values = []
    for t in grid:
        z = sol.sol(t)
        jac = np.array([evaluate(z + 1e-20j * v).imag / 1e-20 for v in np.diag(scale)]).T / scale[:, None]
        values.append(eigvalsh((jac + jac.T)/2, subset_by_index=(53, 53))[0])
    print("central lognorm integrals", [(t, np.trapz(np.array(values)[grid <= t], grid[grid <= t])) for t in [1, 2, 3, 4, 6, 8, 12, 40]])
    for t, state in zip(sol.t, sol.y.T):
        print(t, *evaluate(state)[1:])


if __name__ == "__main__":
    main()
