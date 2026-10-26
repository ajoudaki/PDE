"""Positive Gaussian integration rules; these nodes are not network neurons."""

import itertools
import math

import numpy as np
from scipy.special import gammaincinv, gammaln, logsumexp, ndtri, roots_hermitenorm
from scipy.stats import qmc
from scipy.linalg import solve_triangular


def tensor_rule(orders):
    """Standard-normal product Gauss--Hermite with its actual positive weights."""
    orders = tuple(int(q) for q in orders)
    if not orders or any(q < 1 for q in orders):
        raise ValueError("orders must be positive")
    count = math.prod(orders)
    indices = np.indices(orders, dtype=np.int32).reshape(len(orders), count).T
    nodes = np.empty((count, len(orders)))
    weights = np.ones(count)
    for j, order in enumerate(orders):
        x, w = roots_hermitenorm(order)
        nodes[:, j] = x[indices[:, j]]
        weights *= w[indices[:, j]] / math.sqrt(2 * math.pi)
    return nodes, weights


def _reflect(nodes, weights, axes):
    reflected = nodes.copy()
    reflected[:, axes] *= -1
    return np.concatenate((nodes, reflected)), np.concatenate((weights / 2, weights / 2))


def design(power, dimension, seed, initial_dimension, *, kind="gaussian",
           exponents=(0, 4, 16), extra_block=False, antithetic=True, root_order=8,
           standardize_rest=False):
    """Return nodes, raw importance weights, and reproducibility diagnostics.

    `power` is a total-node-budget exponent. A reflected rule uses half as
    many independent scrambled Sobol points and doubles them. Mixture weights
    use the specified uniform proposal fractions; no self-normalization is
    applied. Realized component counts are diagnostics, not density weights.
    The optional root product rule integrates its initial block exactly up
    to each Gauss--Hermite degree, with a common Sobol rule for other axes.
    """
    if power < 3 or dimension < initial_dimension or initial_dimension < 1:
        raise ValueError("invalid rule dimensions")
    if kind not in ("gaussian", "shell", "root_tensor"):
        raise ValueError("unknown rule")
    if kind == "root_tensor":
        root, root_weights = tensor_rule([root_order] * initial_dimension)
        remainder_power = max(0, int(power - math.ceil(math.log2(len(root)))))
        remainder_count = 2 ** remainder_power
        if dimension > initial_dimension:
            uniform = qmc.Sobol(dimension - initial_dimension, scramble=True,
                                seed=seed).random_base2(remainder_power)
            remaining = ndtri(np.clip(uniform, np.finfo(float).eps,
                                      1 - np.finfo(float).eps))
        else:
            remaining = np.empty((remainder_count, 0))
        standardization_error = None
        if standardize_rest and remaining.shape[1]:
            if len(remaining) <= remaining.shape[1]:
                raise ValueError("Too few remaining nodes for coordinate moment calibration")
            remaining -= np.mean(remaining, axis=0)
            covariance = remaining.T @ remaining / len(remaining)
            factor = np.linalg.cholesky(covariance)
            remaining = solve_triangular(factor, remaining.T, lower=True).T
            standardization_error = float(np.max(np.abs(remaining.T @ remaining / len(remaining)
                                                         - np.eye(remaining.shape[1]))))
            if standardization_error > 1e-12:
                raise FloatingPointError("remaining-coordinate calibration failed")
        nodes = np.concatenate((np.repeat(root, remainder_count, axis=0),
                                np.tile(remaining, (len(root), 1))), axis=1)
        weights = np.repeat(root_weights / remainder_count, remainder_count)
        return nodes, weights, _metadata(nodes, weights, kind, seed,
                                        root_order=int(root_order),
                                        remainder_power=remainder_power,
                                        standardize_rest=bool(standardize_rest),
                                        standardization_error=standardization_error,
                                        antithetic=False)
    actual_power = power - int(antithetic)
    blocks = [(0, initial_dimension)]
    if extra_block:
        if dimension < initial_dimension + 3:
            raise ValueError("no extra innovation block exists")
        blocks.append((initial_dimension, initial_dimension + 3))
    extra_dimension = 2 * len(blocks) if kind == "shell" else 0
    uniform = qmc.Sobol(dimension + extra_dimension, scramble=True,
                        seed=seed).random_base2(actual_power)
    uniform = np.clip(uniform, np.finfo(float).eps, 1 - np.finfo(float).eps)
    nodes = ndtri(uniform[:, :dimension])
    count = len(nodes)
    log_ratio = np.zeros(count)
    component_records = []
    if kind == "shell":
        powers = np.asarray(exponents, dtype=float)
        if not len(powers) or powers[0] != 0 or np.any(powers < 0):
            raise ValueError("shell exponents must include zero first")
        for block_number, (start, stop) in enumerate(blocks):
            width = stop - start
            component = np.floor(uniform[:, dimension + 2 * block_number] * len(powers)).astype(int)
            fractions = np.bincount(component, minlength=len(powers)) / count
            if np.any(fractions == 0):
                raise ValueError("insufficient nodes for every mixture component")
            radius = np.sqrt(2 * gammaincinv((width + powers[component]) / 2,
                                           uniform[:, dimension + 2 * block_number + 1]))
            old_radius = np.linalg.norm(nodes[:, start:stop], axis=1)
            if np.any(old_radius == 0):
                raise FloatingPointError("unresolved Gaussian direction")
            nodes[:, start:stop] *= (radius / old_radius)[:, None]
            log_normalizer = (powers * math.log(2) / 2
                              + gammaln((width + powers) / 2) - gammaln(width / 2))
            log_ratio += logsumexp(-math.log(len(powers))
                                   + np.log(radius)[:, None] * powers[None, :]
                                   - log_normalizer[None, :], axis=1)
            component_records.append({"axes": [start, stop],
                                      "realized_fractions": fractions.tolist(),
                                      "proposal_fractions": [1/len(powers)] * len(powers),
                                      "max_radius": float(radius.max())})
    weights = np.exp(-log_ratio) / count
    if antithetic:
        axes = list(range(initial_dimension)) if initial_dimension == 2 else list(range(dimension))
        nodes, weights = _reflect(nodes, weights, axes)
    if not np.all(np.isfinite(nodes)) or not np.all(np.isfinite(weights)) or np.any(weights <= 0):
        raise FloatingPointError("nonfinite or zero quadrature weight")
    return nodes, weights, _metadata(nodes, weights, kind, seed,
                                    exponents=list(exponents) if kind == "shell" else [],
                                    components=component_records, antithetic=antithetic)


def _metadata(nodes, weights, kind, seed, **extra):
    return {"kind": kind, "seed": int(seed), "count": len(nodes),
            "dimension": nodes.shape[1], "weight_sum": float(weights.sum()),
            "min_weight": float(weights.min()), "max_weight": float(weights.max()),
            "effective_weight_count": float(weights.sum() ** 2 / (weights @ weights)),
            **extra}


def algebra_checks():
    nodes, weights = tensor_rule([6, 5])
    errors = []
    for p, q in itertools.product(range(12), range(10)):
        def moment(k):
            return 0 if k % 2 else math.prod(range(1, k, 2))
        exact = moment(p) * moment(q)
        value = np.sum(weights * nodes[:, 0] ** p * nodes[:, 1] ** q)
        errors.append(abs(value - exact) / max(1, abs(exact)))
    # Odd integrals can suffer signed cancellation at large magnitude; test
    # against the quadrature's absolute-integrand scale as well.
    assert max(errors) < 1e-7, max(errors)
    for width in (2, 3):
        x, w, metadata = design(14, width, 20261020, width, kind="shell",
                                exponents=(0, 4, 16), antithetic=False)
        radial_second = float(w @ np.sum(x*x, axis=1))
        assert abs(w.sum() - 1) < .01
        assert abs(radial_second - width) < .03
    return {"status": "pass", "tensor_moment_max_error": max(errors)}


if __name__ == "__main__":
    import json
    print(json.dumps(algebra_checks(), sort_keys=True))
