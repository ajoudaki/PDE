"""Expose canonical early response geometry from the literal Wick recurrence.

This is a validation adapter, not a new trajectory method. It loads an isolated
copy of CIRCLE_WICK_SPARSE, preserves every polynomial, and completes the terminal
backward pass that that driver's prediction-only stopping convention omits.
Optional native arithmetic accelerates the SAME named-source polynomial algebra.

The physical history order is time-major: lower (Z1,H1,B,D1), upper
(w,Z2,H2,D2), with sample indices zero based. Both start with the constant 1.
G[1,a]=G[0,a] and T[0,a]=0 are included in the exported source histories.
T is physical: specialized sources U,V,W equal T/sqrt(3).
"""

import argparse
from contextlib import redirect_stdout
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import platform
import resource
import sys
import time

import numpy as np


def _load_sparse():
    source = Path(__file__).with_name("CIRCLE_WICK_SPARSE.py")
    spec = importlib.util.spec_from_file_location("_stein_literal_oracle", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _canonical_fields(state, population, final_step, dtype):
    fields = dict(state[population + "_fields"])
    families = (("Z1", "Z1"), ("H1", "H1"), ("B", "B"),
                ("D1", "Delta1")) if population == "lower" else (
                    ("w", "w"), ("Z2", "Z2"), ("H2", "H2"),
                    ("D2", "Delta2"))
    labels, polynomials = ["1"], [{0: dtype(1)}]
    for step in range(final_step + 1):
        for display, saved in families:
            values = fields[f"{saved}_{step}"]
            labels.extend(f"{display}[{step},{sample}]" if display != "w"
                          else f"w[{step}]" for sample in range(len(values)))
            polynomials.extend(values)
    return labels, polynomials


def _gram(wick, fields):
    result = np.empty((len(fields), len(fields)), dtype=wick.algebra.dtype)
    for i, left in enumerate(fields):
        for j in range(i + 1):
            result[i, j] = result[j, i] = wick.pairing(left, fields[j])
    return result


def _cross(wick, left, right):
    return np.asarray([[wick.pairing(p, q) for q in right] for p in left],
                      dtype=wick.algebra.dtype)


def _complete_terminal_backward(state, record, alg, lower, upper, tau):
    """The literal source derivatives are taken before singular identification."""
    step = record["step"]
    lower_fields, upper_fields = dict(state["lower_fields"]), dict(state["upper_fields"])
    delta = upper_fields[f"Delta2_{step}"]
    previous = [p for old in range(1, step)
                for p in upper_fields[f"Delta2_{old}"]]
    cross = _cross(upper, previous, delta).reshape(-1, 3)
    cross = np.vstack((np.zeros((2, 3), dtype=alg.dtype), cross))
    offset = len(lower.covariance)
    lower.extend(cross, _gram(upper, delta))
    B = []
    for a in range(3):
        terms = [alg.var(offset + a)]
        for query, old in enumerate(state["forward_times"]):
            for b in range(3):
                coefficient = upper(alg.derivative(delta[a], 3 * query + b))
                terms.append(alg.scale(lower_fields[f"H1_{old}"][b], coefficient))
        for old in range(1, step):
            for b in range(3):
                coefficient = (-tau * state["residual_history"][old][b]
                               * upper.pairing(upper_fields[f"Delta2_{old}"][b], delta[a]))
                terms.append(alg.scale(lower_fields[f"H1_{old}"][b], coefficient))
        B.append(alg.add(*terms))
    delta1 = [alg.scale(alg.mul(z, back), 2 / np.sqrt(alg.dtype(3)))
              for z, back in zip(lower_fields[f"Z1_{step}"], B)]
    state["lower_fields"].extend(((f"B_{step}", B), (f"Delta1_{step}", delta1)))
    state["lower_covariance"] = lower.covariance
    state["terminal_backward_complete"] = True


def run(angles, labels, h=".1", max_steps=2, geometry_steps=None, library=None,
        precision="longdouble", max_terms=300000, max_pairs=20000000,
        max_moments=1000000, time_limit=120., source_response_cross=True):
    """Return complete or explicitly incomplete early polynomial geometry.

    `angles` contains the two angles after zero. max_steps is 1, 2 or 3.
    geometry_steps defaults to min(max_steps,2); all source histories still
    extend through max_steps. Full physical step three can be expensive.
    The wall guard covers the trajectory AND all requested contractions.
    Run this CPU-bound oracle in a separate process when parallelizing.
    """
    if isinstance(max_steps, (bool, np.bool_)) or not isinstance(max_steps, (int, np.integer)) or max_steps not in (1, 2, 3):
        raise ValueError("Early oracle max_steps must be 1, 2 or 3.")
    if geometry_steps is None:
        geometry_steps = min(max_steps, 2)
    if isinstance(geometry_steps, (bool, np.bool_)) or not isinstance(geometry_steps, (int, np.integer)) or geometry_steps not in range(max_steps + 1):
        raise ValueError("geometry_steps must be an integer from zero through max_steps.")
    if not np.isfinite(time_limit) or time_limit <= 0:
        raise ValueError("time_limit must be positive and finite.")
    started, cpu_started = time.monotonic(), time.process_time()
    sparse = _load_sparse()
    Algebra, Wick = sparse.Algebra, sparse.Wick
    source_names = [Path(__file__).name, "CIRCLE_WICK_SPARSE.py"]
    if library is not None:
        import CIRCLE_WICK_NATIVE as native
        Algebra, Wick = native.setup(library)
        sparse.ResourceGate = native.reference.ResourceGate
        source_names += ["CIRCLE_WICK_NATIVE.py", "CIRCLE_WICK_NATIVE.cpp"]
    instances = {}

    class CapturedAlgebra(Algebra):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            instances["algebra"] = self

    class CapturedWick(Wick):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            instances["lower" if self.independent_roots else "upper"] = self

    sparse.Algebra, sparse.Wick = CapturedAlgebra, CapturedWick
    result = dict(kind="literal_Wick_canonical_response_geometry", complete=False,
                  source_geometry_complete=False, terminal_backward_complete=False,
                  max_steps=max_steps, geometry_steps=geometry_steps,
                  angles=[0., *map(float, angles)], labels=list(labels), h=float(h),
                  precision=precision, backend="native" if library else "python",
                  qualification="Polynomial-exact construction in floating arithmetic; no interval enclosure.",
                  source_hashes={name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                                 for name in source_names})
    if library is not None:
        result["library_sha256"] = hashlib.sha256(Path(library).read_bytes()).hexdigest()
    phase = "literal_forward_history"
    try:
        with redirect_stdout(io.StringIO()):
            literal = sparse.run(angles, labels, h, max_steps, precision, max_terms,
                                 max_pairs, max_moments, time_limit, return_state=True)
        state = literal.pop("_state")
        literal["adapter_note"] = "Original driver summary before adapter terminal backward completion."
        result["literal_run"] = literal
        if literal["stop_reason"] != "max_steps" or literal["records"][-1]["step"] != max_steps:
            raise sparse.ResourceGate("literal_driver_incomplete: " + str(literal.get("failure")))
        alg, lower, upper = (instances[name] for name in ("algebra", "lower", "upper"))
        # Include loader and provenance overhead in the shared deadline.
        alg.started = started
        phase = "terminal_backward"
        _complete_terminal_backward(state, literal["records"][-1], alg, lower, upper,
                                    2 * alg.dtype(str(h)) / 3)
        result["terminal_backward_complete"] = True
        result["predictions"] = np.asarray([
            row.get("prediction_decimal", row["prediction"]) for row in literal["records"]],
            dtype=alg.dtype)
        result["losses"] = np.mean((result["predictions"] - np.asarray(labels))**2, axis=1)
        phase = "source_geometry"
        source_times = state["forward_times"]
        indices = [3 * source_times.index(0 if t == 1 else t) + a
                   for t in range(max_steps + 1) for a in range(3)]
        forward = [alg.var(i) for i in indices]
        reverse = [{} for _ in range(3)] + [alg.var(i) for i in range(2, len(lower.covariance))]
        result["forward_source_labels"] = [f"G[{t},{a}]" for t in range(max_steps + 1) for a in range(3)]
        result["reverse_source_labels"] = [f"T[{t},{a}]" for t in range(max_steps + 1) for a in range(3)]
        result["forward_source_gram"] = upper.covariance[np.ix_(indices, indices)].copy()
        result["reverse_source_gram"] = np.pad(lower.covariance[2:, 2:], ((3, 0), (3, 0)))
        result["literal_forward_times"] = source_times
        result["literal_forward_source_gram"] = upper.covariance.copy()
        result["literal_reverse_source_gram"] = lower.covariance[2:, 2:].copy()
        result["source_geometry_complete"] = True
        lower_labels, lower_polynomials = _canonical_fields(state, "lower", geometry_steps, alg.dtype)
        upper_labels, upper_polynomials = _canonical_fields(state, "upper", geometry_steps, alg.dtype)
        result.update(lower_labels=lower_labels, upper_labels=upper_labels)
        phase = "physical_lower_gram"
        result["lower_gram"] = _gram(lower, lower_polynomials)
        phase = "physical_upper_gram"
        result["upper_gram"] = _gram(upper, upper_polynomials)
        if source_response_cross:
            phase = "source_response_cross"
            result["reverse_source_lower_cross"] = _cross(lower, reverse, lower_polynomials)
            result["forward_source_upper_cross"] = _cross(upper, forward, upper_polynomials)
        result["complete"] = True
        result["stop_reason"] = "complete_requested_geometry"
    except (sparse.ResourceGate, FloatingPointError, MemoryError, RecursionError) as error:
        result.update(stop_reason="incomplete_" + type(error).__name__,
                      failure=dict(phase=phase, message=str(error)))
    result.update(wall_seconds=time.monotonic() - started,
                  cpu_seconds=time.process_time() - cpu_started,
                  peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    return result


def serializable(value):
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.generic):
        return float(value)
    return value


def validate_two_step(angles, labels, h=".1", tolerance=1e-10):
    """Compare every physical/history/source Gram to conditional quadrature.

    The independent reference uses the existing two-step coefficients and
    WICK_STEP4_SPECIALIZED.upper_fields2. It integrates the newest lower
    source analytically. Degree bounds require 10^2*4^3 lower nodes and
    7^3*3^3 upper nodes. This is a bounded two-step diagnostic, not step three.
    """
    import CIRCLE_GRID_EXACT as two
    import WICK_STEP4_SPECIALIZED as specialized

    started = time.process_time()
    dtype = np.longdouble
    tau, sq3 = 2 * dtype(str(h)) / 3, np.sqrt(dtype(3))
    theta, y = np.asarray([0., *angles], dtype=dtype), np.asarray(labels, dtype=dtype)
    roots = np.column_stack((np.cos(theta), np.sin(theta)))
    C = roots @ roots.T
    exact = two.two_steps(C[None], y[None], h, dtype)
    S = (1 + 2 * C**2) / 3
    r1 = exact["f"][0, 1] - y
    d = y - r1
    diagnostics = {}
    root0, inverse0 = specialized._three.full_rank_factor(S, "initial", diagnostics)
    cross02, covariance_g2 = exact["upper_cross"][0], exact["upper_new"][0]
    coefficient_a2 = inverse0 @ cross02
    root2, _ = specialized._three.full_rank_factor(
        covariance_g2 - coefficient_a2.T @ coefficient_a2, "G2_innovation", diagnostics)
    state = dict(tau=tau, y=y, d=d, gamma2=exact["gamma"][0], root0=root0,
                 coefficient_a2=coefficient_a2, root2=root2)
    upper_gram = np.zeros((31, 31), dtype=dtype)
    upper_cross = np.zeros((9, 31), dtype=dtype)
    forward_gram = np.zeros((9, 9), dtype=dtype)
    reverse_gram = np.zeros((9, 9), dtype=dtype)
    beta = np.zeros((3, 3), dtype=dtype)
    for nodes, weights in specialized.normal_batches([7] * 3 + [3] * 3):
        fields = specialized.upper_fields2(nodes, state, partials=True)
        G, G2, z2 = (fields[name] for name in ("G", "G2", "z2"))
        delta1, delta2 = fields["delta1"], fields["delta2"]
        zero, one = np.zeros_like(G), np.ones(len(G), dtype=dtype)
        physical = np.column_stack((one, 0*one, G, G**2/sq3, zero,
                                    tau*fields["Y"]/sq3, G, G**2/sq3, delta1,
                                    tau*fields["R"]/sq3, z2, z2**2/sq3, delta2))
        sources = np.column_stack((G, G, G2))
        backward = np.column_stack((zero, delta1, delta2))
        upper_gram += specialized._gram(weights, physical, physical)
        upper_cross += specialized._gram(weights, sources, physical)
        forward_gram += specialized._gram(weights, sources, sources)
        reverse_gram += specialized._gram(weights, backward, backward)
        beta += specialized._weighted(weights, fields["d_delta2"][:, :, :3])
        beta -= tau * r1[None, :] * specialized._gram(weights, delta1, delta2).T
    covariance_u = reverse_gram[3:6, 3:6] / 3
    covariance_uv = reverse_gram[3:6, 6:] / 3
    covariance_v = reverse_gram[6:, 6:] / 3
    root_u, inverse_u = specialized._three.full_rank_factor(covariance_u, "T1_scaled", diagnostics)
    coefficient_uv = inverse_u @ covariance_uv
    regression_uv = inverse_u.T @ coefficient_uv
    innovation_v = covariance_v - coefficient_uv.T @ coefficient_uv
    alpha = 2 * tau / 3 * (np.eye(3, dtype=dtype) * y.sum() + 2 * S * y[None, :])
    kappa = 2 * tau * d.sum() / 9
    lower_gram = np.zeros((37, 37), dtype=dtype)
    lower_cross = np.zeros((9, 37), dtype=dtype)
    for nodes, weights in specialized.normal_batches([10] * 2 + [4] * 3):
        X, U = nodes[:, :2] @ roots.T, nodes[:, 2:] @ root_u.T
        e1 = X**2 @ alpha.T / 3
        P = X - 2 * tau * ((X * (U + e1) * r1) @ C.T)
        mean_v = U @ regression_uv
        factor2 = mean_v + X**2 @ beta.T / 3 + kappa * P**2
        zero, one = np.zeros_like(X), np.ones(len(X), dtype=dtype)
        physical = np.column_stack((one, X, X**2/sq3, zero, zero,
                                    X, X**2/sq3, sq3*(U+e1), 2*X*(U+e1),
                                    P, P**2/sq3, sq3*factor2, 2*P*factor2))
        affine = np.zeros((len(X), 37, 3), dtype=dtype)
        for a in range(3):
            affine[:, 31+a, a] = sq3
            affine[:, 34+a, a] = 2*P[:, a]
        sources = np.column_stack((zero, sq3*U, sq3*mean_v))
        source_affine = np.zeros((len(X), 9, 3), dtype=dtype)
        source_affine[:, 6:, :] = sq3*np.eye(3, dtype=dtype)
        lower_gram += specialized._gram(weights, physical, physical)
        lower_cross += specialized._gram(weights, sources, physical)
        for i in range(3):
            for j in range(3):
                lower_gram += innovation_v[i, j] * specialized._gram(weights, affine[:, :, i], affine[:, :, j])
                lower_cross += innovation_v[i, j] * specialized._gram(weights, source_affine[:, :, i], affine[:, :, j])
    actual = run(angles, labels, h, max_steps=2, time_limit=10.)
    if not actual["complete"]:
        raise AssertionError(actual.get("failure"))
    references = dict(lower_gram=lower_gram, upper_gram=upper_gram,
                      forward_source_gram=forward_gram, reverse_source_gram=reverse_gram,
                      reverse_source_lower_cross=lower_cross,
                      forward_source_upper_cross=upper_cross, predictions=exact["f"][0])
    comparisons = {}
    for name, expected in references.items():
        error = np.abs(actual[name] - expected)
        if name == "predictions":
            normalized = error / np.maximum(dtype("1e-12"), np.abs(expected))
        else:
            if name == "reverse_source_lower_cross":
                left, right = reverse_gram, lower_gram
            elif name == "forward_source_upper_cross":
                left, right = forward_gram, upper_gram
            else:
                left = right = expected
            normalized = error / np.sqrt((1 + np.diag(left))[:, None]
                                         * (1 + np.diag(right))[None, :])
        comparisons[name] = dict(maximum_absolute=float(error.max()),
                                 maximum_normalized=float(normalized.max()))
        if name.endswith("_gram"):
            comparisons[name]["maximum_diagonal_normalized"] = float(np.diag(normalized).max())
        if normalized.max() > tolerance or (name == "predictions" and error.max() > tolerance):
            raise AssertionError((name, comparisons[name]))
    if not np.array_equal(actual["forward_source_gram"][:3], actual["forward_source_gram"][3:6]):
        raise AssertionError("G1 must equal G0 exactly.")
    if np.any(actual["reverse_source_gram"][:3]):
        raise AssertionError("T0 must vanish exactly.")
    return dict(passed=True, angles=[0., *angles], labels=list(labels), h=float(h),
                comparisons=comparisons, tolerance=tolerance,
                cpu_seconds=time.process_time() - started,
                lower_nodes=10**2*4**3, upper_nodes=7**3*3**3,
                oracle_source_hashes=actual["source_hashes"],
                independent_source_hashes={name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                                          for name in ("CIRCLE_GRID_EXACT.py", "CIRCLE_THREE_STEP.py", "WICK_STEP4_SPECIALIZED.py")},
                qualification="Independent exact-degree formulas and quadrature in floating arithmetic.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--angles", nargs=2, type=float, required=True)
    parser.add_argument("--labels", nargs=3, type=int, required=True)
    parser.add_argument("--h", default=".1")
    parser.add_argument("--max-steps", type=int, default=2)
    parser.add_argument("--geometry-steps", type=int)
    parser.add_argument("--library", type=Path)
    parser.add_argument("--time-limit", type=float, default=120.)
    parser.add_argument("--max-terms", type=int, default=300000)
    parser.add_argument("--max-pairs", type=int, default=20000000)
    parser.add_argument("--max-moments", type=int, default=1000000)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)
    result = run(args.angles, args.labels, args.h, args.max_steps,
                 args.geometry_steps, args.library, time_limit=args.time_limit,
                 max_terms=args.max_terms, max_pairs=args.max_pairs,
                 max_moments=args.max_moments)
    arrays = {key: value for key, value in result.items() if isinstance(value, np.ndarray)}
    np.savez(args.out / "geometry.npz", **arrays)
    summary = {key: value for key, value in result.items() if key not in arrays}
    summary["array_shapes"] = {key: list(value.shape) for key, value in arrays.items()}
    summary["provenance"] = dict(command=[sys.executable, *sys.argv], python=sys.version,
                                 numpy=np.__version__, platform=platform.platform())
    for name in result["source_hashes"]:
        (args.out / name).write_bytes(Path(__file__).with_name(name).read_bytes())
    (args.out / "result.json").write_text(json.dumps(serializable(summary), indent=2, allow_nan=False) + "\n")
    print(json.dumps(serializable(summary), allow_nan=False))


if __name__ == "__main__":
    main()
