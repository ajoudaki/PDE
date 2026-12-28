"""Check the three analytic width-four stationary witnesses in scaled parameters."""
import json
from itertools import combinations
from pathlib import Path

import numpy as np

from experiment import X, Y


def gradient(theta):
    n = 4
    A = theta[:8].reshape(n, 2) * np.sqrt(n)
    W = theta[8:24].reshape(n, n)
    w = theta[24:] * np.sqrt(n)
    Q = np.tanh(A @ X)
    V = np.tanh(W @ Q)
    F = V.T @ w / n
    residual = F - Y
    B = w[:, None] * (1 - V**2) * residual
    back = (W.T @ B) * (1 - Q**2)
    grad = np.concatenate(((back @ X.T / np.sqrt(n)).ravel(),
                           (B @ Q.T / n).ravel(), V @ residual / np.sqrt(n)))
    return F, (2/3) * grad


def witness(a, b):
    n = 4
    sigma = np.sign(Y[a] * Y[b])
    f = Y.copy()
    f[a] = (Y[a] + sigma * Y[b]) / 2
    f[b] = sigma * f[a]
    c, = set(range(3)) - {a, b}
    arow = np.linalg.solve(np.array([X[:, a], X[:, b] - sigma * X[:, a]]), [1., 0.])
    A = np.outer([1., 2., 1., 2.], arow)
    Q = np.tanh(A @ X)
    H = np.zeros((n, 3))
    H[:, a] = [1., 2., 0., 0.]
    H[:, b] = sigma * H[:, a]
    H[:, c] = [0., 0., 1., 2.]
    W = H @ np.linalg.pinv(Q)
    derivative = 1 - np.tanh(H[:, a])**2
    constraints = np.array([np.tanh(H[:, a]), H[:, a] * derivative,
                            np.tanh(H[:, c]), H[:, c] * derivative])
    w = np.linalg.solve(constraints, [n*f[a], 0., n*f[c], 0.])
    theta = np.concatenate((A.ravel()/np.sqrt(n), W.ravel(), w/np.sqrt(n)))
    F, grad = gradient(theta)
    hessian = np.column_stack([gradient(theta + 1e-23j * unit)[1].imag / 1e-23
                               for unit in np.eye(len(theta))])
    symmetry_error = np.max(np.abs(hessian-hessian.T))
    eigenvalues = np.linalg.eigvalsh((hessian + hessian.T) / 2)
    negative = int(np.sum(eigenvalues < -1e-7))
    rank = np.linalg.matrix_rank(Q)
    if (max(np.linalg.norm(F-f), np.linalg.norm(grad), symmetry_error) > 1e-9
            or negative < n-rank):
        raise ArithmeticError("Witness did not pass gradient/Hessian checks")
    return dict(pair=[a+1,b+1], F=F.tolist(), ratio=float(np.sum((Y-F)**2)/50),
                gradient_norm=float(np.linalg.norm(grad)), lower_rank=int(rank),
                hessian_symmetry_error=float(symmetry_error), negative_count=negative,
                lowest_eigenvalues=eigenvalues[:negative].tolist())


if __name__ == "__main__":
    results = [witness(a,b) for a,b in combinations(range(3),2)]
    print(json.dumps(results, indent=2))
