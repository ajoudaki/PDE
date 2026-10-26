"""Population Euler through step three by degree-exact Gaussian quadrature.

Scientific inputs: selected explicit-geometry RESULT.md (3)--(22), and the
same-study CIRCLE_GRID_EXACT.py two-step coefficient evaluator. No finite
network, random samples, source clipping, or moment truncation is used.
Floating arithmetic, including eigendecomposition and quadrature nodes, is
the only approximation; "degree-exact" refers to exact arithmetic.

Degree proof. Write U=T1/sqrt(3), V=T2/sqrt(3). The step-two lower
preactivation P is cubic in X and linear in U. The next preactivation is
P3_a=P_a+sum_b R_ab P_b(V_b+e_b+kappa P_b**2), where R_ab=-2*tau*C_ab*r2_b
and e_b=sum_c beta_bc X_c**2/3. Conditional on U, V is Gaussian. P3 is
affine in its innovation, with conditional mean of block degrees <=9 in X
and <=3 in U. Its conditional fourth moments have block degrees <=36,12.
Thus 19 nodes per independent X coordinate and 7 per U coordinate suffice.
Circle X has two independent coordinates: 19**2*7**3=123823 lower nodes.

Upper w3 has degree <=6, Z2,3 degree <=5, so its output integrand has
degree <=16. After integrating G3 conditionally on (G0,G2), its degree in
the G2 innovation is <=4, and its degree in G0 <=16. Consequently
9**3*3**3=19683 upper nodes suffice. The polynomial source-response
derivatives are taken BEFORE either conditional substitution: covariance
terms in E[P3*dP3] are retained. No covariance is differentiated.

All three-dimensional source blocks must be numerically full rank at the
configured relative threshold. Ill-conditioned or materially indefinite
blocks raise NumericalGate rather than silently modifying the model.
The final G3 innovation need not be factored; its positivity is checked.
The pilot is restricted to the three preselected validity stresses in
CIRCLE_GRID_PLAN.md, with one quadrature-order refinement. It is a
feasibility/validity pilot, not a grid-success claim.
"""

import argparse
from functools import lru_cache
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import platform
import sys
import time

import numpy as np
from scipy.special import roots_hermitenorm

sys.dont_write_bytecode = True
_path = Path(__file__).with_name("CIRCLE_GRID_EXACT.py")
_spec = importlib.util.spec_from_file_location("circle_two_step_helper", _path)
_helper = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_helper)

DTYPE = np.longdouble


class NumericalGate(RuntimeError):
    """The requested unmodified population computation is numerically unresolved."""


def weighted(weights, values):
    return np.tensordot(weights, values, axes=(0, 0))


def normal_rule(orders):
    """Product standard-normal Gaussian rule, without random draws."""
    return _normal_rule(tuple(orders), np.dtype(DTYPE).name)


@lru_cache(maxsize=8)
def _normal_rule(orders, dtype_name):
    """Cache only fixed quadrature designs; no scientific state is reused."""
    axes, weights = [], []
    for order in orders:
        x, w = roots_hermitenorm(order)
        axes.append(np.asarray(x, dtype=DTYPE))
        weights.append(np.asarray(w / np.sqrt(2 * np.pi), dtype=DTYPE))
    indices = np.array(list(itertools.product(*(range(n) for n in orders))))
    nodes = np.column_stack([x[indices[:, i]] for i, x in enumerate(axes)])
    combined = np.ones(len(nodes), dtype=DTYPE)
    for i, w in enumerate(weights):
        combined *= w[indices[:, i]]
    if abs(combined.sum() - 1) > DTYPE("2e-13"):
        raise NumericalGate("Quadrature weight normalization failed.")
    return nodes, combined


def full_rank_factor(covariance, name, diagnostics, cutoff=1e-12):
    """Stable spectral square root and inverse square root; no rank guessing."""
    covariance = np.asarray(covariance, dtype=DTYPE)
    covariance = (covariance + covariance.T) / 2
    values, vectors = np.linalg.eigh(np.asarray(covariance, dtype=np.float64))
    scale = max(float(np.max(abs(values))), np.finfo(float).tiny)
    diagnostics[name] = {"eigenvalues": values.tolist(),
                         "relative_minimum": float(values[0] / scale)}
    if values[0] <= cutoff * scale:
        raise NumericalGate(f"{name}: unresolved rank/conditioning; "
                            f"relative minimum {values[0] / scale:.3g}.")
    values = np.asarray(values, dtype=DTYPE)
    vectors = np.asarray(vectors, dtype=DTYPE)
    root = vectors * np.sqrt(values)[None, :]
    inverse_root = (vectors / np.sqrt(values)[None, :]).T
    error = np.max(abs(root @ root.T - covariance)) / scale
    diagnostics[name]["factor_relative_error"] = float(error)
    if error > DTYPE("2e-12"):
        raise NumericalGate(f"{name}: eigendecomposition reconstruction failed.")
    return root, inverse_root


def check_psd(covariance, reference_scale, name, diagnostics):
    covariance = (covariance + covariance.T) / 2
    values = np.linalg.eigvalsh(np.asarray(covariance, dtype=np.float64))
    diagnostics[name] = {"eigenvalues": values.tolist()}
    # The scale includes the two matrices whose subtraction formed this
    # covariance. Small negative eigenvalues are reported, never clipped.
    if values[0] < -1e-10 * max(float(reference_scale), 1e-30):
        raise NumericalGate(f"{name}: materially negative covariance eigenvalue.")
    return covariance


def close(actual, reference, name, diagnostics, tolerance=2e-9):
    error = float(np.max(abs(actual - reference)))
    scale = 1 + float(np.max(abs(reference)))
    diagnostics[name] = error
    if error > tolerance * scale:
        raise NumericalGate(f"{name}: error {error:.3g} exceeds {tolerance * scale:.3g}.")


def three_steps(theta, labels, h="0.1", extra_order=0):
    """Return the unmodified population f0,...,f3 on one circle configuration."""
    started = time.monotonic()
    theta = np.asarray(theta, dtype=DTYPE)
    y = np.asarray(labels, dtype=DTYPE)
    tau = 2 * DTYPE(str(h)) / 3
    if tau <= 0:
        raise ValueError("This evaluator requires a positive physical step.")
    xroot = np.column_stack((np.cos(theta), np.sin(theta)))
    C = xroot @ xroot.T
    if min(abs(np.sin(theta[a] - theta[b]))
           for a, b in itertools.combinations(range(3), 2)) <= DTYPE("1e-12"):
        raise ValueError("Coincident or antipodal pair is outside the preset grid.")
    initial = _helper.two_steps(C[None], y[None], h, DTYPE)
    f1, f2 = initial["f"][0, 1], initial["f"][0, 2]
    r1, r2 = f1 - y, f2 - y
    S = (1 + 2 * C**2) / 3
    alpha = 2 * tau / 3 * (np.eye(3, dtype=DTYPE) * y.sum()
                                + 2 * S * y[None, :])
    covariance_u = initial["lower_reverse_covariance_scaled"][0]
    cross02 = initial["upper_cross"][0]
    covariance_g2 = initial["upper_new"][0]
    gamma2 = initial["gamma"][0]
    diagnostics = {}

    # The six quadrature coordinates are independent, not neurons.
    root0, inverse0 = full_rank_factor(S, "upper_initial", diagnostics)
    coefficient_a2 = inverse0 @ cross02
    innovation2 = covariance_g2 - coefficient_a2.T @ coefficient_a2
    root2, inverse2 = full_rank_factor(innovation2, "upper_step2_innovation", diagnostics)
    upper_nodes, upper_weights = normal_rule(
        [9 + extra_order] * 3 + [3 + extra_order] * 3)
    G = upper_nodes[:, :3] @ root0.T
    G2 = upper_nodes[:, :3] @ coefficient_a2 + upper_nodes[:, 3:] @ root2.T
    Gsq = G**2
    Y = Gsq @ y
    d = y - r1
    R = Gsq @ d
    line = G @ gamma2.T
    delta1 = 2 * tau / 3 * G * Y[:, None]
    z2 = G2 + delta1 @ gamma2.T
    delta2 = 2 * tau / 3 * R[:, None] * z2
    f2_quadrature = tau / 3 * weighted(upper_weights, R[:, None] * z2**2)
    close(f2_quadrature, f2, "step2_output_crosscheck", diagnostics)
    covariance_u_check = (delta1.T * upper_weights) @ delta1 / 3
    close(covariance_u_check, covariance_u, "step1_source_crosscheck", diagnostics)
    covariance_uv = (delta1.T * upper_weights) @ delta2 / 3
    covariance_v = (delta2.T * upper_weights) @ delta2 / 3

    # Formal partial in G_i holds G2 and all coefficients fixed.
    beta = np.empty((3, 3), dtype=DTYPE)
    delta_cross = (delta1.T * upper_weights) @ delta2
    for a, c in itertools.product(range(3), repeat=2):
        dz = 2 * tau / 3 * (
            gamma2[a, c] * Y + 2 * y[c] * G[:, c] * line[:, a])
        derivative = 2 * tau / 3 * (
            2 * d[c] * G[:, c] * z2[:, a] + R * dz)
        beta[a, c] = weighted(upper_weights, derivative) - tau * r1[c] * delta_cross[c, a]

    root_u, inverse_u = full_rank_factor(covariance_u, "lower_step1_source", diagnostics)
    coefficient_uv = inverse_u @ covariance_uv
    regression_uv = inverse_u.T @ coefficient_uv
    innovation_v = covariance_v - coefficient_uv.T @ coefficient_uv
    innovation_v = check_psd(innovation_v, np.max(abs(covariance_v)),
                             "lower_step2_conditional", diagnostics)
    lower_nodes, lower_weights = normal_rule(
        [19 + extra_order] * 2 + [7 + extra_order] * 3)
    X = lower_nodes[:, :2] @ xroot.T
    U = lower_nodes[:, 2:] @ root_u.T
    Xsq = X**2
    e1 = Xsq @ alpha.T / 3
    P = X - 2 * tau * ((X * (U + e1) * r1) @ C.T)
    Psq = P**2
    cross02_check = (Xsq.T * lower_weights) @ Psq / 3
    g2_check = (Psq.T * lower_weights) @ Psq / 3
    xp = (X.T * lower_weights) @ P
    gamma_check = -tau * r1[None, :] * (4 * C * xp.T / 3 + cross02_check.T)
    close(cross02_check, cross02, "step2_cross_covariance_check", diagnostics)
    close(g2_check, covariance_g2, "step2_new_covariance_check", diagnostics)
    close(gamma_check, gamma2, "step2_response_check", diagnostics)

    mean_v = U @ regression_uv
    e2 = Xsq @ beta.T / 3
    kappa = 2 * tau * d.sum() / 9
    rmatrix = -2 * tau * C * r2[None, :]
    mean3 = P + (P * (mean_v + e2 + kappa * Psq)) @ rmatrix.T
    affine3 = rmatrix[None, :, :] * P[:, None, :]
    affine3_cov = affine3 @ innovation_v
    variance3 = affine3_cov @ np.swapaxes(affine3, 1, 2)
    diagonal3 = np.diagonal(variance3, axis1=1, axis2=2)
    second3 = mean3**2 + diagonal3
    cross03 = (Xsq.T * lower_weights) @ second3 / 3
    cross23 = (Psq.T * lower_weights) @ second3 / 3
    covariance_g3 = np.empty((3, 3), dtype=DTYPE)
    for a, b in itertools.product(range(3), repeat=2):
        fourth = (mean3[:, a]**2 * mean3[:, b]**2
                  + mean3[:, a]**2 * diagonal3[:, b]
                  + mean3[:, b]**2 * diagonal3[:, a]
                  + 4 * mean3[:, a] * mean3[:, b] * variance3[:, a, b]
                  + diagonal3[:, a] * diagonal3[:, b]
                  + 2 * variance3[:, a, b]**2)
        covariance_g3[a, b] = weighted(lower_weights, fourth) / 3

    # These are derivatives in the ORIGINAL named independent formal source
    # arguments. In particular regression_uv is NOT differentiated.
    dP_dU = -2 * tau * C[None, :, :] * r1[None, None, :] * X[:, None, :]
    factor = mean_v + e2 + 3 * kappa * Psq
    mean_derivative = dP_dU + (rmatrix[None, :, :] * factor[:, None, :]) @ dP_dU
    derivative_covariance = (affine3_cov * rmatrix[None, :, :]) @ dP_dU
    response1 = 2 / 3 * weighted(
        lower_weights, mean3[:, :, None] * mean_derivative + derivative_covariance)
    response2 = 2 / 3 * weighted(lower_weights, mean3[:, :, None] * affine3)
    gamma31 = response1 - tau * r1[None, :] * cross03.T
    gamma32 = response2 - tau * r2[None, :] * cross23.T

    # Condition the new source on the SIX independent upper coordinates,
    # avoiding inversion of the nearly dependent (G0,G2) covariance block.
    coefficient_a3 = inverse0 @ cross03
    coefficient_b3 = inverse2 @ (cross23 - coefficient_a2.T @ coefficient_a3)
    coefficient_3 = np.vstack((coefficient_a3, coefficient_b3))
    innovation3 = covariance_g3 - coefficient_3.T @ coefficient_3
    innovation3 = check_psd(innovation3, np.max(abs(covariance_g3)),
                            "upper_step3_conditional", diagnostics)
    z3_mean = (upper_nodes @ coefficient_3 + delta1 @ gamma31.T
               + delta2 @ gamma32.T)
    readout3_scaled = R - z2**2 @ r2
    f3 = tau / 3 * weighted(
        upper_weights, readout3_scaled[:, None]
        * (z3_mean**2 + np.diag(innovation3)[None, :]))
    predictions = np.vstack((np.zeros(3, dtype=DTYPE), f1, f2, f3))
    if not np.isfinite(predictions).all():
        raise NumericalGate("Nonfinite prediction.")
    losses = np.mean((predictions - y[None, :])**2, axis=1)
    return {
        "theta": [float(v) for v in theta], "labels": [float(v) for v in y],
        "h": float(DTYPE(str(h))), "tau": float(tau),
        "predictions": predictions.tolist(), "losses": losses.tolist(),
        "best_loss_by_three": float(losses.min()),
        "lower_nodes": len(lower_nodes), "upper_nodes": len(upper_nodes),
        "extra_order": extra_order, "diagnostics": diagnostics,
        "wall_seconds": time.monotonic() - started,
    }


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serializable(item) for item in value]
    if isinstance(value, np.generic):
        return float(value)
    return value


def pilot(out, seconds=295):
    if out.exists():
        raise ValueError("Pilot output directory must be fresh.")
    out.mkdir(parents=True)
    started = time.monotonic()
    cases = [
        ("small_projective_gap_opposed", ["0", ".2", "3.2"], [1, 1, -1]),
        ("approximately_equispaced_mixed", ["0", "2.0", "4.2"], [1, -1, 1]),
        ("approximately_equispaced_equal", ["0", "2.0", "4.2"], [1, 1, 1]),
    ]
    report = {
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "helper_sha256": hashlib.sha256(_path.read_bytes()).hexdigest(),
        "python": platform.python_version(), "numpy": np.__version__,
        "arithmetic": "longdouble sums; float64 eigensystems and quadrature roots",
        "target": .2, "physical_h": .1, "cases": [],
        "scope": "degree-exact population step-three feasibility pilot",
    }
    try:
        for name, theta, labels in cases:
            if time.monotonic() - started >= seconds:
                raise TimeoutError("Preset pilot wall budget exhausted.")
            entry = {"name": name}
            try:
                base = three_steps(theta, labels)
                print(json.dumps({"name": name, "stage": "base",
                                  "losses": serializable(base["losses"]),
                                  "wall_seconds": base["wall_seconds"]}), flush=True)
                entry["base"] = base
                if time.monotonic() - started >= seconds:
                    raise TimeoutError("Preset pilot wall budget exhausted before refinement.")
                refined = three_steps(theta, labels, extra_order=1)
                error = float(np.max(abs(np.array(base["predictions"], dtype=DTYPE)
                                         - np.array(refined["predictions"], dtype=DTYPE))))
                entry.update(refined=refined, refinement_max_prediction_error=error)
                if error > 1e-8 * (1 + float(np.max(abs(np.array(refined["predictions"]))))):
                    raise NumericalGate(f"Quadrature refinement mismatch {error:.3g}.")
                entry["status"] = "passed_numerical_gates"
            except NumericalGate as error:
                entry.update(status="inconclusive_numerical_gate", error=str(error))
            report["cases"].append(entry)
            (out / "summary.json").write_text(
                json.dumps(serializable(report), indent=2) + "\n")
            print(json.dumps({"name": name, "status": entry["status"],
                              "elapsed": time.monotonic() - started}), flush=True)
        report["exit_status"] = 0
    except BaseException as error:
        report.update(exit_status=1, error=repr(error))
        raise
    finally:
        report["wall_seconds"] = time.monotonic() - started
        (out / "summary.json").write_text(
            json.dumps(serializable(report), indent=2) + "\n")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pilot-out", type=Path, required=True)
    args = parser.parse_args()
    pilot(args.pilot_out)
