"""Exact-degree step-four building blocks, with explicit computation gates.

The complete backward pass at step three costs 12**3 * 4**3 upper nodes.
The step-four output, given the lower moments, costs 17**3 * 5**3 nodes.
Both counts follow analytic elimination of the newest Gaussian blocks.

The native Hermite lower pass removes the final factor 7**3, leaving
55**2 * 19**3 outer nodes. Its measured runtime and numerical conditioning
must still pass explicit gates. The much larger direct lower reference
refuses its default node budget. No full trajectory is run at import/main.

All rules are polynomial-exact in exact arithmetic. Floating arithmetic is
the sole numerical approximation; no positive covariance eigenvalue is
discarded, no ridge is added, and no source response or history is removed.
"""

import importlib.util
import itertools
from pathlib import Path
import sys

import numpy as np
from scipy.special import roots_hermitenorm

sys.dont_write_bytecode = True
_source = Path(__file__).with_name("CIRCLE_THREE_STEP.py")
_spec = importlib.util.spec_from_file_location("circle_three_specialized", _source)
_three = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_three)
DTYPE = np.longdouble
NumericalGate = _three.NumericalGate


def _checked_extra_order(extra_order):
    if isinstance(extra_order, (bool, np.bool_)) or not isinstance(extra_order, (int, np.integer)) or extra_order < 0:
        raise ValueError("extra_order must be a nonnegative integer.")
    return int(extra_order)


def normal_batches(orders, batch_size=4096, max_nodes=1_000_000):
    """Stream a product Gaussian rule, refusing an undeclared large cost."""
    count = int(np.prod(orders, dtype=object))
    if count > max_nodes:
        raise ValueError(f"Requested {count:,} exact quadrature nodes; "
                         f"max_nodes is {max_nodes:,}.")
    axes, masses = [], []
    for order in orders:
        x, w = roots_hermitenorm(order)
        axes.append(np.asarray(x, dtype=DTYPE))
        masses.append(np.asarray(w / np.sqrt(2 * np.pi), dtype=DTYPE))
    for start in range(0, count, batch_size):
        flat = np.arange(start, min(start + batch_size, count), dtype=np.int64)
        indices = np.unravel_index(flat, tuple(orders))
        values = np.column_stack([x[i] for x, i in zip(axes, indices)])
        weights = np.ones(len(flat), dtype=DTYPE)
        for w, i in zip(masses, indices):
            weights *= w[i]
        yield values, weights


def _weighted(weights, values):
    return np.tensordot(weights, values, axes=(0, 0))


def _gram(weights, left, right):
    return (left.T * weights) @ right


def _second_fourth(mean, covariance):
    """Second squares and pairwise fourth squares of a noncentral Gaussian."""
    diagonal = np.diagonal(covariance, axis1=-2, axis2=-1)
    second = mean**2 + diagonal
    fourth = (mean[:, :, None]**2 * mean[:, None, :]**2
              + mean[:, :, None]**2 * diagonal[:, None, :]
              + mean[:, None, :]**2 * diagonal[:, :, None]
              + 4 * mean[:, :, None] * mean[:, None, :] * covariance
              + diagonal[:, :, None] * diagonal[:, None, :]
              + 2 * covariance**2)
    return second, fourth


def prepare_step3(theta, labels, h="0.1", extra_order=0):
    """Construct the exact-degree step-three state, including backward three.

    This is the same source/conditioning construction as CIRCLE_THREE_STEP,
    with its final state exposed and the larger backward-three rule added.
    No pilot or grid is run implicitly.
    """
    extra_order = _checked_extra_order(extra_order)
    theta = np.asarray(theta, dtype=DTYPE)
    y = np.asarray(labels, dtype=DTYPE)
    tau = 2 * DTYPE(str(h)) / 3
    if theta.shape != (3,) or y.shape != (3,) or tau <= 0:
        raise ValueError("Three angles, three labels and positive h required.")
    if min(abs(np.sin(theta[a] - theta[b]))
           for a, b in itertools.combinations(range(3), 2)) <= DTYPE("1e-12"):
        raise ValueError("Coincident/antipodal pair outside current factorization.")
    xroot = np.column_stack((np.cos(theta), np.sin(theta)))
    C = xroot @ xroot.T
    initial = _three._helper.two_steps(C[None], y[None], h, DTYPE)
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
    root0, inverse0 = _three.full_rank_factor(S, "upper_initial", diagnostics)
    coefficient_a2 = inverse0 @ cross02
    innovation2 = covariance_g2 - coefficient_a2.T @ coefficient_a2
    root2, inverse2 = _three.full_rank_factor(
        innovation2, "upper_step2_innovation", diagnostics)
    d = y - r1
    state = dict(theta=theta, y=y, tau=tau, xroot=xroot, C=C, S=S,
                 f1=f1, f2=f2, r1=r1, r2=r2, d=d, alpha=alpha,
                 covariance_u=covariance_u, cross02=cross02,
                 covariance_g2=covariance_g2, gamma2=gamma2,
                 root0=root0, inverse0=inverse0, root2=root2,
                 inverse2=inverse2, coefficient_a2=coefficient_a2,
                 diagnostics=diagnostics)
    covariance_uv = np.zeros((3, 3), dtype=DTYPE)
    covariance_v = np.zeros((3, 3), dtype=DTYPE)
    beta = np.zeros((3, 3), dtype=DTYPE)
    output2 = np.zeros(3, dtype=DTYPE)
    for nodes, weights in normal_batches([9 + extra_order] * 3
                                        + [3 + extra_order] * 3):
        fields = upper_fields2(nodes, state, partials=True)
        z2, R = fields["z2"], fields["R"]
        delta1, delta2 = fields["delta1"], fields["delta2"]
        cross = _gram(weights, delta1, delta2)
        covariance_uv += cross / 3
        covariance_v += _gram(weights, delta2, delta2) / 3
        beta += _weighted(weights, fields["d_delta2"][:, :, :3])
        beta -= tau * r1[None, :] * cross.T
        output2 += tau / 3 * _weighted(weights, R[:, None] * z2**2)
    _three.close(output2, f2, "step2_output_crosscheck", diagnostics)
    root_u, inverse_u = _three.full_rank_factor(
        covariance_u, "lower_step1_source", diagnostics)
    coefficient_uv = inverse_u @ covariance_uv
    regression_uv = inverse_u.T @ coefficient_uv
    innovation_v = covariance_v - coefficient_uv.T @ coefficient_uv
    innovation_v = _three.check_psd(innovation_v, np.max(abs(covariance_v)),
                                    "lower_step2_conditional", diagnostics)
    kappa = 2 * tau * d.sum() / 9
    rmatrix = -2 * tau * C * r2[None, :]
    cross03 = np.zeros((3, 3), dtype=DTYPE)
    cross23 = np.zeros((3, 3), dtype=DTYPE)
    covariance_g3 = np.zeros((3, 3), dtype=DTYPE)
    response1 = np.zeros((3, 3), dtype=DTYPE)
    response2 = np.zeros((3, 3), dtype=DTYPE)
    for nodes, weights in normal_batches([19 + extra_order] * 2
                                        + [7 + extra_order] * 3):
        X = nodes[:, :2] @ xroot.T
        U = nodes[:, 2:] @ root_u.T
        Xsq = X**2
        P = X - 2 * tau * ((X * (U + Xsq @ alpha.T / 3) * r1) @ C.T)
        Psq = P**2
        mean_v = U @ regression_uv
        e2 = Xsq @ beta.T / 3
        mean3 = P + (P * (mean_v + e2 + kappa * Psq)) @ rmatrix.T
        affine3 = rmatrix[None, :, :] * P[:, None, :]
        affine3_cov = affine3 @ innovation_v
        variance3 = affine3_cov @ np.swapaxes(affine3, 1, 2)
        second3, fourth3 = _second_fourth(mean3, variance3)
        cross03 += _gram(weights, Xsq, second3) / 3
        cross23 += _gram(weights, Psq, second3) / 3
        covariance_g3 += _weighted(weights, fourth3) / 3
        dP_dU = -2 * tau * C[None, :, :] * r1[None, None, :] * X[:, None, :]
        factor = mean_v + e2 + 3 * kappa * Psq
        mean_derivative = dP_dU + (rmatrix[None, :, :] * factor[:, None, :]) @ dP_dU
        derivative_covariance = (affine3_cov * rmatrix[None, :, :]) @ dP_dU
        response1 += 2 / 3 * _weighted(
            weights, mean3[:, :, None] * mean_derivative + derivative_covariance)
        response2 += 2 / 3 * _weighted(weights, mean3[:, :, None] * affine3)
    gamma31 = response1 - tau * r1[None, :] * cross03.T
    gamma32 = response2 - tau * r2[None, :] * cross23.T
    coefficient_a3 = inverse0 @ cross03
    coefficient_b3 = inverse2 @ (cross23 - coefficient_a2.T @ coefficient_a3)
    coefficient_3 = np.vstack((coefficient_a3, coefficient_b3))
    innovation3 = covariance_g3 - coefficient_3.T @ coefficient_3
    innovation3 = _three.check_psd(innovation3, np.max(abs(covariance_g3)),
                                  "upper_step3_conditional", diagnostics)
    state.update(beta=beta, covariance_uv=covariance_uv, covariance_v=covariance_v,
                 root_u=root_u, inverse_u=inverse_u, coefficient_uv=coefficient_uv,
                 regression_uv=regression_uv, innovation_v=innovation_v,
                 kappa=kappa, rmatrix=rmatrix, cross03=cross03, cross23=cross23,
                 covariance_g3=covariance_g3, gamma31=gamma31, gamma32=gamma32,
                 coefficient_3=coefficient_3, innovation3=innovation3)
    state.update(complete_backward3(state, extra_order=extra_order))
    return state


def upper_fields2(nodes, state, partials=False):
    """Evaluate step-two fields; partials retain named G0 and G2 arguments."""
    tau, y, d, gamma2 = (state[k] for k in ("tau", "y", "d", "gamma2"))
    G = nodes[:, :3] @ state["root0"].T
    G2 = nodes[:, :3] @ state["coefficient_a2"] + nodes[:, 3:] @ state["root2"].T
    Y, R = G**2 @ y, G**2 @ d
    delta1 = 2 * tau / 3 * G * Y[:, None]
    z2 = G2 + delta1 @ gamma2.T
    delta2 = 2 * tau / 3 * R[:, None] * z2
    fields = dict(G=G, G2=G2, Y=Y, R=R, delta1=delta1, z2=z2, delta2=delta2)
    if partials:
        size = len(nodes)
        eye = np.eye(3, dtype=DTYPE)
        d_delta1 = np.zeros((size, 3, 6), dtype=DTYPE)
        d_delta1[:, :, :3] = 2 * tau / 3 * (
            eye[None] * Y[:, None, None]
            + 2 * G[:, :, None] * (G * y)[:, None, :])
        d_z2 = np.einsum("ab,nbc->nac", gamma2, d_delta1)
        d_z2[:, :, 3:] += eye[None]
        d_R = np.zeros((size, 6), dtype=DTYPE)
        d_R[:, :3] = 2 * G * d
        d_delta2 = 2 * tau / 3 * (
            z2[:, :, None] * d_R[:, None, :] + R[:, None, None] * d_z2)
        fields.update(d_delta1=d_delta1, d_delta2=d_delta2, d_z2=d_z2, d_R=d_R)
    return fields


def upper_fields3(nodes, state, partials=False):
    """Integrate G3 later; keep its conditional mean and formal old partials."""
    fields = upper_fields2(nodes, state, partials)
    R3 = fields["R"] - fields["z2"]**2 @ state["r2"]
    mean3 = (nodes @ state["coefficient_3"]
             + fields["delta1"] @ state["gamma31"].T
             + fields["delta2"] @ state["gamma32"].T)
    fields.update(R3=R3, mean3=mean3)
    if partials:
        d_R3 = fields["d_R"] - 2 * np.einsum(
            "na,nak,a->nk", fields["z2"], fields["d_z2"], state["r2"])
        # Crucial: NO derivative of nodes @ coefficient_3. The source G3
        # remains fixed in every formal old-source partial.
        d_z3 = (np.einsum("ab,nbk->nak", state["gamma31"], fields["d_delta1"])
                + np.einsum("ab,nbk->nak", state["gamma32"], fields["d_delta2"]))
        d_delta3_mean = 2 * state["tau"] / 3 * (
            mean3[:, :, None] * d_R3[:, None, :]
            + R3[:, None, None] * d_z3)
        fields.update(d_R3=d_R3, d_z3=d_z3, d_delta3_mean=d_delta3_mean)
    return fields


def complete_backward3(state, extra_order=0, max_nodes=1_000_000):
    """Return f3 and every coefficient needed for the full lower backward3.

    U=T1/sqrt(3), V=T2/sqrt(3), W=T3/sqrt(3). Returned D30,D32,D33 mean
      B3/sqrt(3) = W + (D30 X**2 + D32 P2**2 + D33 P3**2)/3.
    D30 and D32 include the trained-matrix transpose contributions.
    All reverse covariance blocks are scaled by 1/3 consistently.
    """
    extra_order = _checked_extra_order(extra_order)
    tau, K3 = state["tau"], state["innovation3"]
    f3 = np.zeros(3, dtype=DTYPE)
    cross13 = np.zeros((3, 3), dtype=DTYPE)
    cross23 = np.zeros((3, 3), dtype=DTYPE)
    covariance33 = np.zeros((3, 3), dtype=DTYPE)
    partials = np.zeros((3, 6), dtype=DTYPE)
    mean_R3 = DTYPE(0)
    for nodes, weights in normal_batches([12 + extra_order] * 3
                                        + [4 + extra_order] * 3,
                                        max_nodes=max_nodes):
        fields = upper_fields3(nodes, state, partials=True)
        R3, mean3 = fields["R3"], fields["mean3"]
        mean_delta3 = 2 * tau / 3 * R3[:, None] * mean3
        cross13 += _gram(weights, fields["delta1"], mean_delta3)
        cross23 += _gram(weights, fields["delta2"], mean_delta3)
        covariance33 += 4 * tau**2 / 9 * _weighted(
            weights, R3[:, None, None]**2
            * (mean3[:, :, None] * mean3[:, None, :] + K3[None]))
        partials += _weighted(weights, fields["d_delta3_mean"])
        mean_R3 += _weighted(weights, R3)
        f3 += tau / 3 * _weighted(
            weights, R3[:, None] * (mean3**2 + np.diag(K3)[None]))
    D30 = partials[:, :3] - tau * state["r1"][None, :] * cross13.T
    D32 = partials[:, 3:] - tau * state["r2"][None, :] * cross23.T
    D33 = np.eye(3, dtype=DTYPE) * (2 * tau / 3 * mean_R3)
    return dict(f3=f3, r3=f3 - state["y"], D30=D30, D32=D32, D33=D33,
                covariance_uw=cross13 / 3, covariance_vw=cross23 / 3,
                covariance_w=covariance33 / 3)


def lower4_integrands(X, U, V, mean_w, covariance_w, state):
    """Exactly eliminate W innovation at fixed (X,U,V).

    Returned source responses differentiate the ORIGINAL named U,V,W;
    regression coefficients and conditional means are never differentiated.
    """
    tau, C = state["tau"], state["C"]
    R1 = -2 * tau * C * state["r1"][None, :]
    R2 = -2 * tau * C * state["r2"][None, :]
    R3 = -2 * tau * C * state["r3"][None, :]
    P = X + (X * (U + X**2 @ state["alpha"].T / 3)) @ R1.T
    e2 = X**2 @ state["beta"].T / 3
    factor2 = V + e2 + state["kappa"] * P**2
    P3 = P + (P * factor2) @ R2.T
    e3 = (X**2 @ state["D30"].T + P**2 @ state["D32"].T
          + P3**2 @ state["D33"].T) / 3
    mean4 = P3 + (P3 * (mean_w + e3)) @ R3.T
    affine4 = R3[None] * P3[:, None, :]
    affine4_cov = affine4 @ covariance_w
    covariance4 = affine4_cov @ np.swapaxes(affine4, 1, 2)
    second4, fourth4 = _second_fourth(mean4, covariance4)
    dP = R1[None] * X[:, None, :]
    dP3_u = dP + (R2[None] * (V + e2 + 3 * state["kappa"] * P**2)[:, None, :]) @ dP
    dP3_v = R2[None] * P[:, None, :]
    responses = []
    for index, dP3 in enumerate((dP3_u, dP3_v)):
        de3 = 2 / 3 * (state["D33"][None] * P3[:, None, :]) @ dP3
        if index == 0:
            de3 += 2 / 3 * (state["D32"][None] * P[:, None, :]) @ dP
        derivative_mean = dP3 + (
            R3[None] * (mean_w + e3)[:, None, :]) @ dP3
        derivative_mean += (R3[None] * P3[:, None, :]) @ de3
        derivative_covariance = (affine4_cov * R3[None]) @ dP3
        responses.append(2 / 3 * (mean4[:, :, None] * derivative_mean
                                  + derivative_covariance))
    responses.append(2 / 3 * mean4[:, :, None] * affine4)
    return dict(second4=second4, fourth4=fourth4,
                historic_squares=(X**2, P**2, P3**2), responses=responses)


def lower_step4_reference(state, extra_order=0, max_nodes=1_000_000):
    """Guarded, expensive exact reference; default refuses 7.12 billion nodes.

    Production alternatives should return the same keys cross04, cross24,
    cross34, covariance_g4, gamma41, gamma42, gamma43.
    """
    extra_order = _checked_extra_order(extra_order)
    orders = [55 + extra_order] * 2 + [19 + extra_order] * 3 + [7 + extra_order] * 3
    count = int(np.prod(orders, dtype=object))
    if count > max_nodes:
        raise ValueError(f"lower4 requires {count:,} nodes; budget {max_nodes:,}. "
                         "Use polynomial contraction or explicitly budget this reference.")
    diagnostics = state["diagnostics"]
    root_v, inverse_v = _three.full_rank_factor(
        state["innovation_v"], "lower_step2_innovation_factor", diagnostics)
    coefficient_uw = state["inverse_u"] @ state["covariance_uw"]
    coefficient_vw = inverse_v @ (state["covariance_vw"]
                                  - state["coefficient_uv"].T @ coefficient_uw)
    coefficient_w = np.vstack((coefficient_uw, coefficient_vw))
    innovation_w = state["covariance_w"] - coefficient_w.T @ coefficient_w
    innovation_w = _three.check_psd(innovation_w, np.max(abs(state["covariance_w"])),
                                    "lower_step3_conditional", diagnostics)
    cross = [np.zeros((3, 3), dtype=DTYPE) for _ in range(3)]
    response = [np.zeros((3, 3), dtype=DTYPE) for _ in range(3)]
    covariance_g4 = np.zeros((3, 3), dtype=DTYPE)
    for nodes, weights in normal_batches(orders, max_nodes=max_nodes):
        X = nodes[:, :2] @ state["xroot"].T
        U = nodes[:, 2:5] @ state["root_u"].T
        V = nodes[:, 2:5] @ state["coefficient_uv"] + nodes[:, 5:] @ root_v.T
        mean_w = nodes[:, 2:] @ coefficient_w
        fields = lower4_integrands(X, U, V, mean_w, innovation_w, state)
        covariance_g4 += _weighted(weights, fields["fourth4"]) / 3
        for j in range(3):
            cross[j] += _gram(weights, fields["historic_squares"][j], fields["second4"]) / 3
            response[j] += _weighted(weights, fields["responses"][j])
    output = dict(cross04=cross[0], cross24=cross[1], cross34=cross[2],
                  covariance_g4=covariance_g4, lower_nodes=count)
    for j, residual in enumerate((state["r1"], state["r2"], state["r3"])):
        output[f"gamma4{j+1}"] = response[j] - state["tau"] * residual[None, :] * cross[j].T
    return output


def quadratic_affine_expectation(a, b, D, q, J, K, independent_variance):
    """E[(a+b.e+e'De)*((q+J e)**2+independent_variance)].

    Rows are batched; e is centered Gaussian with covariance K. D and K
    are common matrices, q has one column per output, J is (batch,out,dim).
    The formula is finite polynomial arithmetic, including singular K.
    """
    mean_quadratic = a + np.trace(D @ K)
    JK = J @ K
    variance = np.sum(JK * J, axis=2)
    linear = np.einsum("nai,ni->na", JK, b)
    quadratic = np.sum((JK @ D) * JK, axis=2)
    return (mean_quadratic[:, None] * (q**2 + variance + independent_variance[None])
            + 2 * q * linear + 2 * quadratic)


def upper_step4(state, lower4, extra_order=0, max_nodes=1_000_000):
    """Compute f4 from exact lower4 contractions, integrating G3 and G4.

    No source derivatives are needed here: gamma41,...,gamma43 must already
    include all lower source-response and trained-memory terms.
    """
    extra_order = _checked_extra_order(extra_order)
    diagnostics = state["diagnostics"]
    root3, inverse3 = _three.full_rank_factor(
        state["innovation3"], "upper_step3_innovation_factor", diagnostics)
    coefficient_a4 = state["inverse0"] @ lower4["cross04"]
    coefficient_b4 = state["inverse2"] @ (
        lower4["cross24"] - state["coefficient_a2"].T @ coefficient_a4)
    coefficient_old = np.vstack((coefficient_a4, coefficient_b4))
    coefficient_c4 = inverse3 @ (lower4["cross34"]
                                  - state["coefficient_3"].T @ coefficient_old)
    coefficient_all = np.vstack((coefficient_old, coefficient_c4))
    innovation4 = lower4["covariance_g4"] - coefficient_all.T @ coefficient_all
    innovation4 = _three.check_psd(innovation4, np.max(abs(lower4["covariance_g4"])),
                                   "upper_step4_conditional", diagnostics)
    # G4 conditional mean's coefficient of the ORIGINAL eta3 coordinates.
    regression4 = coefficient_c4.T @ inverse3
    K3 = state["innovation3"]
    D = -np.diag(state["r3"])
    f4 = np.zeros(3, dtype=DTYPE)
    for nodes, weights in normal_batches([17 + extra_order] * 3
                                        + [5 + extra_order] * 3,
                                        max_nodes=max_nodes):
        fields = upper_fields3(nodes, state)
        R3, mean3 = fields["R3"], fields["mean3"]
        mean_delta3 = 2 * state["tau"] / 3 * R3[:, None] * mean3
        q = (nodes @ coefficient_old + fields["delta1"] @ lower4["gamma41"].T
             + fields["delta2"] @ lower4["gamma42"].T
             + mean_delta3 @ lower4["gamma43"].T)
        J = (regression4[None] + 2 * state["tau"] / 3
             * R3[:, None, None] * lower4["gamma43"][None])
        a = R3 - mean3**2 @ state["r3"]
        b = -2 * mean3 * state["r3"][None]
        integrand = quadratic_affine_expectation(
            a, b, D, q, J, K3, np.diag(innovation4))
        f4 += state["tau"] / 3 * _weighted(weights, integrand)
    if not np.isfinite(f4).all():
        raise NumericalGate("Nonfinite fourth-step output.")
    predictions = np.vstack((np.zeros(3, dtype=DTYPE), state["f1"], state["f2"],
                              state["f3"], f4))
    return dict(predictions=predictions, losses=np.mean((predictions-state["y"])**2, axis=1),
                diagnostics=diagnostics, upper_nodes=(17+extra_order)**3*(5+extra_order)**3)


def algebra_checks():
    """Tiny deterministic Gaussian identity checks; no scientific rollout."""
    K = np.array([[2, .25], [.25, 1]], dtype=DTYPE)
    root = np.linalg.cholesky(np.asarray(K, dtype=float)).astype(DTYPE)
    a = np.array([.7], dtype=DTYPE)
    b = np.array([[.2, -.3]], dtype=DTYPE)
    D = np.array([[.1, .05], [.05, -.2]], dtype=DTYPE)
    q = np.array([[.4, -.8]], dtype=DTYPE)
    J = np.array([[[.2, .1], [-.1, .3]]], dtype=DTYPE)
    independent = np.array([.3, .1], dtype=DTYPE)
    formula = quadratic_affine_expectation(a, b, D, q, J, K, independent)[0]
    direct = np.zeros(2, dtype=DTYPE)
    fourth_check = np.zeros((2, 2), dtype=DTYPE)
    for nodes, weights in normal_batches([3, 3], max_nodes=9):
        eta = nodes @ root.T
        polynomial = a[0] + eta @ b[0] + np.einsum("ni,ij,nj->n", eta, D, eta)
        affine = q[0] + eta @ J[0].T
        direct += _weighted(weights, polynomial[:, None] * (affine**2 + independent))
        fourth_check += _weighted(weights, affine[:, :, None]**2 * affine[:, None, :]**2)
    _, fourth = _second_fourth(q, J @ K @ np.swapaxes(J, 1, 2))
    error = float(max(np.max(abs(formula-direct)), np.max(abs(fourth[0]-fourth_check))))
    if error > 1e-12:
        raise AssertionError(error)
    lower = lower_response_algebra_check()
    return dict(max_error=error, checked="two Gaussian polynomial identities", nodes=9,
                lower_response=lower)


def lower_response_algebra_check():
    """Check all nine source partials at one artificial algebraic state.

    This is not a trained-model configuration. Central differences hold the
    named W argument fixed, so they independently test the response rule's
    exclusion of conditional-regression derivatives.
    """
    state = {
        "tau": DTYPE(".2"),
        "C": np.array([[1, .2, -.3], [.2, 1, .1], [-.3, .1, 1]], dtype=DTYPE),
        "r1": np.array([.2, -.1, .3], dtype=DTYPE),
        "r2": np.array([-.1, .25, .2], dtype=DTYPE),
        "r3": np.array([.15, -.3, .05], dtype=DTYPE),
        "alpha": np.array([[.2, .1, -.1], [.05, .2, .03], [.1, -.1, .2]], dtype=DTYPE),
        "beta": np.array([[.1, -.2, .05], [.01, .2, .03], [-.1, .03, .2]], dtype=DTYPE),
        "kappa": DTYPE(".07"),
        "D30": np.array([[.1, -.1, .05], [.2, .1, -.1], [.03, .04, -.1]], dtype=DTYPE),
        "D32": np.array([[.04, .01, -.02], [.03, .07, -.01], [.01, -.05, .03]], dtype=DTYPE),
        "D33": np.eye(3, dtype=DTYPE) * DTYPE(".08"),
    }
    X = np.array([[.3, -.5, .7]], dtype=DTYPE)
    U = np.array([[.1, -.2, .15]], dtype=DTYPE)
    V = np.array([[-.15, .05, .2]], dtype=DTYPE)
    mean_w = np.array([[.08, -.06, .12]], dtype=DTYPE)
    root_w = np.array([[.2, 0, 0], [.05, .15, 0], [.03, -.02, .1]], dtype=DTYPE)
    covariance_w = root_w @ root_w.T
    fields = lower4_integrands(X, U, V, mean_w, covariance_w, state)

    def direct(u, v, w):
        tau, C = state["tau"], state["C"]
        P = X - 2 * tau * ((X * (u + X**2 @ state["alpha"].T / 3)
                            * state["r1"]) @ C.T)
        P3 = P - 2 * tau * ((P * (v + X**2 @ state["beta"].T / 3
                                  + state["kappa"] * P**2) * state["r2"]) @ C.T)
        e3 = (X**2 @ state["D30"].T + P**2 @ state["D32"].T
              + P3**2 @ state["D33"].T) / 3
        return P3 - 2 * tau * ((P3 * (w + e3) * state["r3"]) @ C.T)

    responses = [np.zeros((3, 3), dtype=DTYPE) for _ in range(3)]
    fourth = np.zeros((3, 3), dtype=DTYPE)
    step = DTYPE("1e-6")
    for nodes, weights in normal_batches([3, 3, 3], max_nodes=27):
        W = mean_w + nodes @ root_w.T
        Q = direct(U, V, W)
        fourth += _weighted(weights, Q[:, :, None]**2 * Q[:, None, :]**2)
        for source, c in itertools.product(range(3), range(3)):
            plus = [U.copy(), V.copy(), W.copy()]
            minus = [U.copy(), V.copy(), W.copy()]
            plus[source][:, c] += step
            minus[source][:, c] -= step
            difference = (direct(*plus)**2 - direct(*minus)**2) / (2 * step)
            responses[source][:, c] += _weighted(weights, difference) / 3
    fourth_error = float(np.max(abs(fourth - fields["fourth4"][0])))
    response_error = float(max(np.max(abs(responses[s] - fields["responses"][s][0]))
                               for s in range(3)))
    if fourth_error > 1e-12 or response_error > 1e-10:
        raise AssertionError((fourth_error, response_error))
    return dict(fourth_error=fourth_error, response_error=response_error,
                nodes=27, finite_difference_step=float(step))


def compile_lower4_native(build_dir, compiler="g++"):
    """Build the owned C++ source in an explicit, fresh generated directory."""
    import subprocess
    build_dir = Path(build_dir)
    build_dir.mkdir(parents=True, exist_ok=False)
    source = Path(__file__).with_name("CIRCLE_WICK_STEP4_HERMITE.cpp")
    library = build_dir / "lower4_hermite.so"
    command = [compiler, "-std=c++17", "-O3", "-fPIC", "-shared", "-fopenmp",
               str(source), "-o", str(library)]
    result = subprocess.run(command, text=True, capture_output=True, check=False)
    (build_dir / "compile.log").write_text(
        " ".join(command) + "\n" + result.stdout + result.stderr)
    if result.returncode:
        raise RuntimeError(f"Native compilation failed; see {build_dir / 'compile.log'}")
    return library


def _load_lower4_native(library):
    import ctypes
    native = ctypes.CDLL(str(Path(library).resolve()))
    native.lower4_real_size.restype = ctypes.c_int
    if native.lower4_real_size() != np.dtype(DTYPE).itemsize:
        raise RuntimeError("Native long-double ABI does not match NumPy.")
    pointer = np.ctypeslib.ndpointer(dtype=DTYPE, flags="C_CONTIGUOUS")
    native.lower4_node.argtypes = [pointer, pointer, pointer, pointer]
    native.lower4_node.restype = None
    native.lower4_integrate.argtypes = [pointer, ctypes.c_int, ctypes.c_int,
        pointer, pointer, pointer, pointer, ctypes.c_longlong, ctypes.c_double,
        ctypes.c_int, pointer, ctypes.POINTER(ctypes.c_longlong), ctypes.POINTER(ctypes.c_double)]
    native.lower4_integrate.restype = ctypes.c_int
    return native


def _native_parameters(state):
    """Independent-source factorization; no ridge, clipping, or rank removal."""
    diagnostics = state["diagnostics"]
    root_v, inverse_v = _three.full_rank_factor(
        state["innovation_v"], "native_lower_step2_innovation", diagnostics)
    coefficient_uw = state["inverse_u"] @ state["covariance_uw"]
    coefficient_vw = inverse_v @ (state["covariance_vw"]
                                  - state["coefficient_uv"].T @ coefficient_uw)
    coefficient_w = np.vstack((coefficient_uw, coefficient_vw))
    innovation_w = state["covariance_w"] - coefficient_w.T @ coefficient_w
    root_w, inverse_w = _three.full_rank_factor(
        innovation_w, "native_lower_step3_innovation", diagnostics)
    diagonal = state["D33"][0, 0]
    if np.any(state["D33"] != np.eye(3, dtype=DTYPE) * diagonal):
        raise ValueError("The specialized cubic kernel requires scalar D33, as in the exact model.")
    values = [state["xroot"]]
    values += [-2 * state["tau"] * state["C"] * state[key][None, :]
               for key in ("r1", "r2", "r3")]
    values += [state[key] for key in ("alpha", "beta", "D30", "D32")]
    values += [np.array([state["kappa"], diagonal/3], dtype=DTYPE),
               state["root_u"], state["coefficient_uv"], root_v,
               coefficient_uw, coefficient_vw, root_w, innovation_w]
    parameters = np.ascontiguousarray(np.concatenate([value.ravel() for value in values]), dtype=DTYPE)
    context = dict(root_v=root_v, inverse_v=inverse_v, coefficient_uw=coefficient_uw,
                   coefficient_vw=coefficient_vw, root_w=root_w, inverse_w=inverse_w,
                   innovation_w=innovation_w)
    return parameters, context


def lower_step4_hermite(state, library, max_seconds, threads=1,
                        node_limit=None, extra_order=0):
    """Native exact lower4 integral, or explicitly incomplete bounded profile.

    Source responses use Gaussian integration by parts only AFTER integration
    over all independent innovations. All three innovation roots must pass
    full-rank gates. No partial result is returned as a lower4 dictionary.
    `max_seconds` is mandatory; native workers check it every 128 nodes.
    """
    import ctypes
    extra_order = _checked_extra_order(extra_order)
    if not np.isfinite(max_seconds) or max_seconds <= 0 or not isinstance(threads, (int, np.integer)) or threads < 1:
        raise ValueError("Finite positive cooperative wall budget and positive integer worker count required.")
    native = _load_lower4_native(library)
    parameters, context = _native_parameters(state)
    nx, nu = 55 + extra_order, 19 + extra_order
    total = nx**2 * nu**3
    requested = total if node_limit is None else min(int(node_limit), total)
    if requested <= 0:
        raise ValueError("Positive node limit required.")
    xx, wx = roots_hermitenorm(nx)
    xu, wu = roots_hermitenorm(nu)
    xx, wx = np.asarray(xx, dtype=DTYPE), np.asarray(wx/np.sqrt(2*np.pi), dtype=DTYPE)
    xu, wu = np.asarray(xu, dtype=DTYPE), np.asarray(wu/np.sqrt(2*np.pi), dtype=DTYPE)
    result = np.zeros(63, dtype=DTYPE)
    visited, elapsed = ctypes.c_longlong(), ctypes.c_double()
    finished = native.lower4_integrate(parameters, nx, nu, xx, wx, xu, wu,
                                      requested, max_seconds, threads, result,
                                      ctypes.byref(visited), ctypes.byref(elapsed))
    status = dict(complete=bool(finished and requested == total),
                  visited_nodes=visited.value, requested_nodes=requested,
                  full_nodes=total, wall_seconds=elapsed.value, threads=threads,
                  extra_order=extra_order)
    if not status["complete"]:
        status["scope"] = "incomplete operation-rate profile; no lower moments accepted"
        return status
    if not np.isfinite(result).all():
        raise NumericalGate("Nonfinite native lower-four contraction.")
    cross04, cross24, cross34, covariance_g4, score_u, score_v, score_w = result.reshape(7, 3, 3)
    # L maps xi=(xi_U,xi_V,xi_W) to S=(U,V,W). Stein gives
    # E[xi Q_a^2] = L.T E[partial_S Q_a^2]. Solve L.T backwards.
    derivative_w = context["inverse_w"].T @ score_w
    derivative_v = context["inverse_v"].T @ (
        score_v - context["coefficient_vw"] @ derivative_w)
    derivative_u = state["inverse_u"].T @ (
        score_u - state["coefficient_uv"] @ derivative_v
        - context["coefficient_uw"] @ derivative_w)
    output = dict(status, cross04=cross04, cross24=cross24, cross34=cross34,
                  covariance_g4=covariance_g4)
    for j, (derivative, cross, residual) in enumerate(zip(
            (derivative_u, derivative_v, derivative_w),
            (cross04, cross24, cross34), (state["r1"], state["r2"], state["r3"])), 1):
        output[f"gamma4{j}"] = derivative.T / 3 - state["tau"] * residual[None, :] * cross.T
    return output


def native_conditional_algebra_check(library, profile_nodes=0, profile_seconds=5):
    """One artificial outer point; compare 343-node Gaussian integration.

    This checks native fourth moments, history moments, and innovation-score
    moments. It is an algebra check, not a population rollout or timed model
    pilot. A separate block-matrix identity checks the response solve.
    """
    native = _load_lower4_native(library)
    # Arbitrary polynomial coefficients exercise the same algebra without
    # computing any training trajectory or selecting a favorable data case.
    state = dict(tau=DTYPE(".2"), diagnostics={},
        xroot=np.array([[1,0],[.6,.8],[-.8,.6]], dtype=DTYPE),
        C=np.array([[1,.6,-.8],[.6,1,0],[-.8,0,1]], dtype=DTYPE),
        r1=np.array([.2,-.1,.3], dtype=DTYPE),
        r2=np.array([-.1,.25,.2], dtype=DTYPE),
        r3=np.array([.15,-.3,.05], dtype=DTYPE),
        alpha=np.array([[.2,.1,-.1],[.05,.2,.03],[.1,-.1,.2]], dtype=DTYPE),
        beta=np.array([[.1,-.2,.05],[.01,.2,.03],[-.1,.03,.2]], dtype=DTYPE),
        kappa=DTYPE(".07"),
        D30=np.array([[.1,-.1,.05],[.2,.1,-.1],[.03,.04,-.1]], dtype=DTYPE),
        D32=np.array([[.04,.01,-.02],[.03,.07,-.01],[.01,-.05,.03]], dtype=DTYPE),
        D33=np.eye(3, dtype=DTYPE)*DTYPE(".08"))
    root_u=np.array([[.2,0,0],[.05,.15,0],[.03,-.02,.1]],dtype=DTYPE)
    root_v=np.array([[.1,0,0],[.02,.12,0],[-.01,.03,.09]],dtype=DTYPE)
    root_w=np.array([[.08,0,0],[.01,.07,0],[.02,-.01,.06]],dtype=DTYPE)
    cuv=np.array([[.1,.02,-.01],[.01,.08,.02],[-.02,.01,.05]],dtype=DTYPE)
    cuw=np.array([[.03,.01,0],[.02,.04,-.01],[.01,-.01,.02]],dtype=DTYPE)
    cvw=np.array([[.04,.01,0],[-.01,.02,.01],[0,.01,.03]],dtype=DTYPE)
    state.update(root_u=root_u, inverse_u=np.asarray(np.linalg.inv(np.asarray(root_u,float)),dtype=DTYPE),
                 coefficient_uv=cuv, innovation_v=root_v@root_v.T,
                 covariance_uw=root_u@cuw,
                 covariance_vw=cuv.T@cuw+root_v@cvw,
                 covariance_w=cuw.T@cuw+cvw.T@cvw+root_w@root_w.T)
    parameters, context = _native_parameters(state)
    xi_x=np.array([.3,-.5],dtype=DTYPE)
    xi_u=np.array([.1,-.2,.15],dtype=DTYPE)
    result=np.zeros(63,dtype=DTYPE)
    native.lower4_node(parameters,xi_x,xi_u,result)
    reference=np.zeros((7,3,3),dtype=DTYPE)
    X=(xi_x@state["xroot"].T)[None]
    U=(xi_u@root_u.T)[None]
    tau,C=state["tau"],state["C"]
    R1=-2*tau*C*state["r1"][None]
    R2=-2*tau*C*state["r2"][None]
    R3=-2*tau*C*state["r3"][None]
    P=X+(X*(U+X**2@state["alpha"].T/3))@R1.T
    for nodes,weights in normal_batches([7,7,7],max_nodes=343):
        V=xi_u@cuv+nodes@context["root_v"].T
        mean_w=xi_u@context["coefficient_uw"]+nodes@context["coefficient_vw"]
        fields=lower4_integrands(X,U,V,mean_w,context["innovation_w"],state)
        for j in range(3):
            history=np.broadcast_to(fields["historic_squares"][j],fields["second4"].shape)
            reference[j]+=_gram(weights,history,fields["second4"])/3
        reference[3]+=_weighted(weights,fields["fourth4"])/3
        reference[4]+=xi_u[:,None]*_weighted(weights,fields["second4"])[None]
        reference[5]+=_gram(weights,nodes,fields["second4"])
        P3=P+(P*(V+X**2@state["beta"].T/3+state["kappa"]*P**2))@R2.T
        e3=(X**2@state["D30"].T+P**2@state["D32"].T+P3**2@state["D33"].T)/3
        mean4=P3+(P3*(mean_w+e3))@R3.T
        affine4=(R3[None]*P3[:,None,:])@context["root_w"]
        reference[6]+=2*_weighted(weights,mean4[:,:,None]*affine4).T
    error=float(np.max(abs(result.reshape(7,3,3)-reference)))
    # Test the exact orientation independently, with an arbitrary derivative.
    L=np.zeros((9,9),dtype=DTYPE)
    L[:3,:3]=root_u; L[3:6,:3]=cuv.T; L[3:6,3:6]=context["root_v"]
    L[6:,:3]=context["coefficient_uw"].T
    L[6:,3:6]=context["coefficient_vw"].T; L[6:,6:]=context["root_w"]
    derivative=np.arange(27,dtype=DTYPE).reshape(9,3)/31
    scores=L.T@derivative
    dw=context["inverse_w"].T@scores[6:]
    dv=context["inverse_v"].T@(scores[3:6]-context["coefficient_vw"]@dw)
    du=state["inverse_u"].T@(scores[:3]-cuv@dv-context["coefficient_uw"]@dw)
    solve_error=float(np.max(abs(np.vstack((du,dv,dw))-derivative)))
    if error>1e-11 or solve_error>1e-11:
        raise AssertionError((error,solve_error))
    result = dict(conditional_error=error,response_solve_error=solve_error,nodes=343,
                  scope="one artificial outer point; no model trajectory executed")
    if profile_nodes:
        if not 0 < profile_nodes <= 100_000 or not 0 < profile_seconds <= 10:
            raise ValueError("Artificial kernel profile limited to 100000 nodes and 10 seconds.")
        import ctypes
        xx,wx=roots_hermitenorm(55); xu,wu=roots_hermitenorm(19)
        xx,wx=np.asarray(xx,dtype=DTYPE),np.asarray(wx/np.sqrt(2*np.pi),dtype=DTYPE)
        xu,wu=np.asarray(xu,dtype=DTYPE),np.asarray(wu/np.sqrt(2*np.pi),dtype=DTYPE)
        integrals=np.zeros(63,dtype=DTYPE)
        visited,elapsed=ctypes.c_longlong(),ctypes.c_double()
        native.lower4_integrate(parameters,55,19,xx,wx,xu,wu,int(profile_nodes),
                                profile_seconds,1,integrals,ctypes.byref(visited),ctypes.byref(elapsed))
        result["artificial_profile"] = dict(nodes=visited.value,wall_seconds=elapsed.value,
            nodes_per_second=visited.value/elapsed.value,threads=1,
            scope="operation rate only; partial integrals discarded")
    return result


if __name__ == "__main__":
    import json
    print(json.dumps(algebra_checks()))
