"""Bounded importance integration of one frozen six-step lower response tape.

No trajectory is rebuilt. Proposal training and independent validation are
separate. The known global coverage cost is reported, never inferred from ESS.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import resource
import shutil
import time

import numpy as np
import scipy
from scipy.optimize import minimize

from CIRCLE_STEIN_IO import load
from CIRCLE_STEIN_REPLAY import evaluate, freeze


LD = np.longdouble
LOG2PI = math.log(2 * math.pi)
LN10 = math.log(10)
PROBABILITIES = np.array([.2, .375, .375, .05])
SIZES = (4096, 16384, 65536)
SEEDS = ((2026102801, 2026102802),
         (2026102901, 2026102902),
         (2026103001, 2026103002))
JOINT_SEEDS = ((2026110101, 2026110102),
               (2026110201, 2026110202),
               (2026110301, 2026110302))


def lse(values, axis=None):
    values = np.asarray(values, dtype=LD)
    maximum = np.max(values, axis=axis, keepdims=True)
    if not np.all(np.isfinite(maximum)):
        raise FloatingPointError("nonfinite_log_sum_maximum")
    answer = maximum + np.log(np.sum(np.exp(values - maximum), axis=axis, keepdims=True))
    return np.squeeze(answer, axis=axis) if axis is not None else answer.item()


def dump(path, value):
    with Path(path).open("x") as stream:
        json.dump(value, stream, indent=2, allow_nan=False)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class Budget:
    def __init__(self):
        self.start = time.process_time()

    def check(self):
        if self.elapsed() >= 55:
            raise TimeoutError("soft_55_cpu_second_budget")

    def elapsed(self):
        return time.process_time() - self.start


def response_values(tape, nodes):
    replay = evaluate(tape, lower_nodes=nodes, dtype=LD, strict=True,
                      cancellation_tolerance=1e-8)
    fields = replay["lower"]["fields"][6]
    values = np.concatenate((fields["H1"], fields["D1"]), axis=1)
    if not np.all(np.isfinite(values)):
        raise FloatingPointError("nonfinite_selected_fields")
    indicator = max((entry["max_subtraction_roundoff_indicator"]
                     for entry in replay["diagnostics"]), default=0.)
    return values, indicator


def fit_proposal(tape, budget, objective_field="D1"):
    dimension = 2 + tape["steps"][-1]["reverse_factor"].shape[0]
    count = 0
    probes = []
    worst_indicator = 0.

    def objective_many(roots):
        nonlocal count, worst_indicator
        budget.check()
        roots = np.atleast_2d(np.asarray(roots, dtype=np.float64))
        if count + len(roots) > 300:
            raise RuntimeError("proposal_point_budget")
        count += len(roots)
        nodes = np.zeros((len(roots), dimension), dtype=LD)
        nodes[:, :2] = roots
        fields, indicator = response_values(tape, nodes)
        worst_indicator = max(worst_indicator, indicator)
        selected = fields[:, :3] if objective_field == "H1" else fields[:, 3:]
        with np.errstate(divide="ignore"):
            log_energy = lse(2 * np.log(np.abs(selected)), axis=1)
        answer = log_energy - np.sum(nodes[:, :2] ** 2, axis=1) / 2
        if not np.all(np.isfinite(answer)):
            raise FloatingPointError("nonfinite_proposal_objective")
        for point, value in zip(roots, answer):
            probes.append({"root": point.tolist(), "objective": float(value)})
        return np.asarray(answer, dtype=np.float64)

    radii = (8, 16, 24, 32, 40, 48)
    angles = 2 * math.pi * np.arange(16) / 16
    roots = np.concatenate([radius * np.column_stack((np.cos(angles), np.sin(angles)))
                            for radius in radii])
    objective = objective_many(roots)
    order = np.argsort(objective)[::-1]
    starts = [roots[order[0]]]
    for index in order[1:]:
        if min(np.linalg.norm(roots[index] - starts[0]),
               np.linalg.norm(roots[index] + starts[0])) > 3:
            starts.append(roots[index])
            break
    optimizations = []
    candidates = [(float(objective[order[0]]), roots[order[0]])]
    for start in starts[:2]:
        result = minimize(lambda point: -objective_many(point)[0], start,
                          method="Nelder-Mead",
                          options={"maxfev": 80, "xatol": 1e-4, "fatol": 1e-5})
        optimizations.append({"start": start.tolist(), "center": result.x.tolist(),
                              "objective": float(-result.fun), "evaluations": result.nfev,
                              "success": bool(result.success), "message": str(result.message)})
        candidates.append((float(-result.fun), result.x.copy()))
    best, center = max(candidates, key=lambda item: item[0])
    spacing = .05
    offsets = np.array([[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1],
                        [1, 1], [1, -1], [-1, 1], [-1, -1]]) * spacing
    f = objective_many(center + offsets)
    hessian = -np.array([[(f[1] - 2*f[0] + f[2]) / spacing**2,
                          (f[5]-f[6]-f[7]+f[8]) / (4*spacing**2)],
                         [(f[5]-f[6]-f[7]+f[8]) / (4*spacing**2),
                          (f[3] - 2*f[0] + f[4]) / spacing**2]])
    eigenvalues, eigenvectors = np.linalg.eigh(hessian)
    fallback = not np.all(np.isfinite(eigenvalues)) or eigenvalues[0] <= 1e-5
    if fallback:
        covariance = np.eye(2)
    else:
        covariance = (eigenvectors * np.clip(1/eigenvalues, .1, 16)) @ eigenvectors.T
    if not np.all(np.isfinite(covariance)):
        raise FloatingPointError("nonfinite_covariance")
    return {"dimension": dimension, "degree_bound": 729, "defensive_variance": 73.9,
            "objective_field": objective_field,
            "mixture_probabilities": PROBABILITIES.tolist(),
            "center": center.tolist(), "covariance": covariance.tolist(),
            "hessian_negative_objective": hessian.tolist(),
            "hessian_eigenvalues": eigenvalues.tolist(),
            "hessian_spacing": spacing, "identity_fallback": bool(fallback),
            "covariance_eigenvalue_clip": [.1, 16],
            "objective_at_center": best, "point_evaluations": count,
            "max_roundoff_indicator": worst_indicator,
            "optimizations": optimizations, "probes": probes,
            "fit_cpu_seconds": budget.elapsed()}


def sample_and_weight(proposal, count, seed):
    dimension = proposal["dimension"]
    rng = np.random.default_rng(seed)
    roots = proposal.get("root_components")
    if roots is None:
        roots = [{"probability": .375, "center": (sign*np.asarray(proposal["center"])).tolist(),
                  "covariance": proposal["covariance"]} for sign in (1, -1)]
    probabilities = np.array([.2] + [entry["probability"] for entry in roots] + [.05])
    if not np.isclose(np.sum(probabilities), 1, atol=1e-15, rtol=0):
        raise ValueError("Mixture probabilities do not sum to one")
    components = rng.choice(len(probabilities), size=count, p=probabilities)
    nodes = rng.normal(size=(count, dimension))
    for component, entry in enumerate(roots, 1):
        center = np.asarray(entry["center"])
        factor = np.linalg.cholesky(np.asarray(entry["covariance"]))
        mask = components == component
        nodes[mask, :2] = nodes[mask, :2] @ factor.T + center
    nodes[components == len(probabilities)-1] *= math.sqrt(proposal["defensive_variance"])
    if not np.all(np.isfinite(nodes)):
        raise FloatingPointError("nonfinite_sample")
    square = np.sum(nodes**2, axis=1)
    log_phi = -dimension * LOG2PI / 2 - square / 2
    log_components = np.empty((count, len(probabilities)))
    log_components[:, 0] = log_phi
    rest = np.sum(nodes[:, 2:] ** 2, axis=1)
    for component, entry in enumerate(roots, 1):
        covariance = np.asarray(entry["covariance"])
        logdet = np.linalg.slogdet(covariance)[1]
        inverse = np.linalg.inv(covariance)
        delta = nodes[:, :2] - np.asarray(entry["center"])
        quadratic = np.einsum("ni,ij,nj->n", delta, inverse, delta)
        log_components[:, component] = -dimension * LOG2PI / 2 - logdet / 2 - (quadratic + rest) / 2
    variance = proposal["defensive_variance"]
    log_components[:, -1] = -dimension * (LOG2PI + math.log(variance)) / 2 - square / (2 * variance)
    log_q = lse(log_components + np.log(probabilities), axis=1)
    log_ratio = np.asarray(log_phi, dtype=LD) - log_q
    weights = np.exp(log_ratio)
    if (not np.all(np.isfinite(log_components)) or not np.all(np.isfinite(log_q))
            or not np.all(np.isfinite(weights)) or np.any(weights <= 0)):
        raise FloatingPointError("sample_or_density_overflow_underflow")
    if np.any(weights > LD(5) * (1 + LD(1e-12))):
        raise FloatingPointError("central_component_density_bound")
    return nodes, log_ratio, components


def contribution_summary(log_values):
    count = len(log_values)
    total = lse(log_values)
    total_square = lse(2*log_values)
    ess = np.exp(2*total-total_square)
    rse = np.sqrt(max(LD(0), (LD(count)/ess - 1)/(count-1)))
    batches = np.array_split(log_values, 16)
    return {"log10_norm": float((total - math.log(count)) / LN10),
            "relative_standard_error_estimate": float(rse),
            "contribution_ess": float(ess),
            "largest_contribution_fraction": float(np.exp(np.max(log_values)-total)),
            "batch_log10_norms": [float((lse(batch)-math.log(len(batch)))/LN10) for batch in batches]}


def validate(tape, proposal, count, seed, budget, directory):
    started = time.process_time()
    budget.check()
    nodes, log_ratio, components = sample_and_weight(proposal, count, seed)
    log_contributions = np.empty((count, 6), dtype=LD)
    worst_indicator = 0.
    for start in range(0, count, 1024):
        budget.check()
        stop = min(count, start + 1024)
        fields, indicator = response_values(tape, nodes[start:stop])
        worst_indicator = max(worst_indicator, indicator)
        with np.errstate(divide="ignore"):
            log_contributions[start:stop] = 2 * np.log(np.abs(fields)) + log_ratio[start:stop, None]
    if np.any(np.isnan(log_contributions)) or np.any(np.isposinf(log_contributions)):
        raise FloatingPointError("nonfinite_importance_contribution")
    weights = np.exp(log_ratio)
    result = {"count": count, "seed": seed, "numerical_gates_pass": True,
              "normalized_weights": False, "weight_mean": float(np.mean(weights)),
              "weight_mean_standard_error": float(np.std(weights, ddof=1)/math.sqrt(count)),
              "log_weight_min": float(np.min(log_ratio)), "log_weight_max": float(np.max(log_ratio)),
              "component_counts": np.bincount(components, minlength=6 if "root_components" in proposal else 4).tolist(),
              "max_roundoff_indicator": worst_indicator, "observables": {}}
    for index, (field, sample) in enumerate((name, a) for name in ("H1", "D1") for a in range(3)):
        result["observables"][field + "_6_" + str(sample)] = contribution_summary(log_contributions[:, index])
    output = directory / ("validation_" + str(count) + "_" + str(seed))
    np.savez(output.with_suffix(".npz"), nodes=nodes, log_importance_ratio=log_ratio,
             mixture_component=components, log_weighted_squared_fields=log_contributions)
    result["arrays_sha256"] = sha(output.with_suffix(".npz"))
    result["cpu_seconds"] = time.process_time() - started
    dump(output.with_suffix(".json"), result)
    print(json.dumps({"stage": "validation", "count": count, "seed": seed,
                      "cpu_seconds": result["cpu_seconds"],
                      "log10_norms": {k: v["log10_norm"] for k, v in result["observables"].items()}}),
          flush=True)
    return result


def assess(runs):
    by_count = {n: [r for r in runs if r["count"] == n] for n in SIZES}
    if any(len(by_count[n]) != 2 for n in SIZES):
        return {"status": "INCONCLUSIVE_INCOMPLETE_BATCHES"}
    results = {}
    tolerance = math.log10(1.25)
    for name in runs[0]["observables"]:
        middle = [r["observables"][name] for r in by_count[16384]]
        last = [r["observables"][name] for r in by_count[65536]]
        def pooled(items):
            return float((lse(np.array([v["log10_norm"] for v in items])*LN10)-math.log(2))/LN10)
        replicate = abs(last[0]["log10_norm"] - last[1]["log10_norm"])
        resolution = abs(pooled(last) - pooled(middle))
        passed = (max(v["relative_standard_error_estimate"] for v in last) <= .1
                  and max(v["largest_contribution_fraction"] for v in last) <= .05
                  and replicate <= tolerance and resolution <= tolerance)
        results[name] = {"status": "EMPIRICALLY_STABLE_UNCERTIFIED" if passed else "NOT_STATISTICALLY_STABLE",
                         "replicate_log10_discrepancy": replicate,
                         "resolution_log10_discrepancy": resolution,
                         "pooled_final_log10_norm": pooled(last)}
    return {"status": "EMPIRICALLY_STABLE_UNCERTIFIED" if all(
        row["status"] == "EMPIRICALLY_STABLE_UNCERTIFIED" for row in results.values())
        else "NOT_STATISTICALLY_STABLE", "observables": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--reuse-d1-proposal", type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)
    resource.setrlimit(resource.RLIMIT_CPU, (60, 60))
    resource.setrlimit(resource.RLIMIT_AS, (2*1024**3, 2*1024**3))
    budget = Budget()
    script = Path(__file__).resolve()
    source_files = [script, script.with_name("CIRCLE_STEIN_REPLAY.py"),
                    script.with_name("CIRCLE_STEIN_CORE.py"), script.with_name("CIRCLE_STEIN_IO.py"),
                    script.with_name("TAIL_IMPORTANCE_EXPERIMENT.md")]
    hashes = {}
    for path in source_files:
        hashes[str(path)] = sha(path)
        shutil.copy2(path, args.out / path.name)
    run = load(args.source)
    tape = freeze(run)
    if tape["completed_steps"] != 6 or not tape["coefficient_bitwise_preserved"]:
        raise ValueError("Require the specified complete six-step exact-coefficient tape")
    dimension = 2 + tape["steps"][-1]["reverse_factor"].shape[0]
    if dimension != 20:
        raise ValueError("This frozen experiment requires dimension 20")
    log_B = 749*math.log(749)-729*math.log(729)-20*math.log(20)
    seeds_by_size = JOINT_SEEDS if args.reuse_d1_proposal else SEEDS
    manifest = {"kind": "frozen_lower_importance_experiment", "trajectory_rebuilt": False,
                "source": str(args.source.resolve()), "source_manifest_sha256": sha(args.source),
                "source_hashes": hashes, "proposal_training_point_budget": 300,
                "validation_sizes": list(SIZES), "validation_seeds": [list(x) for x in seeds_by_size],
                "cpu_budget_seconds": 60, "memory_limit_bytes": 2*1024**3,
                "numpy_version": np.__version__, "scipy_version": scipy.__version__,
                "longdouble_bits": np.finfo(LD).nmant+1,
                "thread_environment": {key: os.environ.get(key) for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS")},
                "coverage": {"degree": 729, "dimension": 20, "defensive_weight": .05,
                             "log10_B": log_B/LN10,
                             "log10_required_N_eps01_delta005_rank6":
                                 (log_B-math.log(.05)+math.log(6)-math.log(.05*.1**2))/LN10,
                             "certificate_met": False},
                "runs": []}
    if args.reuse_d1_proposal:
        manifest["reused_d1_proposal"] = str(args.reuse_d1_proposal.resolve())
        manifest["reused_d1_proposal_sha256"] = sha(args.reuse_d1_proposal)
    labels = [tuple(item) for item in run["geometry"]["lower"]["labels"]]
    gram = run["geometry"]["lower"]["gram"]
    manifest["source_reported_squared_norms"] = {
        name+"_6_"+str(a): float(gram[labels.index((name, 6, a)), labels.index((name, 6, a))])
        for name in ("H1", "D1") for a in range(3)}
    dump(args.out / "preregistered_manifest.json", {k: v for k, v in manifest.items() if k != "runs"})
    try:
        proposal = fit_proposal(tape, budget, "H1" if args.reuse_d1_proposal else "D1")
        if args.reuse_d1_proposal:
            old = json.loads(args.reuse_d1_proposal.read_text())
            if old["dimension"] != 20 or old["degree_bound"] != 729:
                raise ValueError("Mismatched reused D1 proposal")
            proposal["root_components"] = [
                {"field": field, "probability": .1875,
                 "center": (sign*np.asarray(source["center"])).tolist(),
                 "covariance": source["covariance"]}
                for field, source in (("H1", proposal), ("D1", old)) for sign in (1, -1)]
            proposal["mixture_probabilities"] = [.2, .1875, .1875, .1875, .1875, .05]
        dump(args.out / "proposal.json", proposal)
        print(json.dumps({"stage": "proposal_frozen", "center": proposal["center"],
                          "covariance": proposal["covariance"],
                          "evaluations": proposal["point_evaluations"],
                          "cpu_seconds": budget.elapsed()}), flush=True)
        for count, seeds in zip(SIZES, seeds_by_size):
            for seed in seeds:
                manifest["runs"].append(validate(tape, proposal, count, seed, budget, args.out))
        manifest["assessment"] = assess(manifest["runs"])
    except Exception as error:
        manifest["failure"] = {"type": type(error).__name__, "message": str(error),
                               "diagnostics": getattr(error, "diagnostics", {})}
        manifest["assessment"] = {"status": "INCONCLUSIVE_NUMERICAL_OR_BUDGET_FAILURE"}
    manifest["cpu_seconds"] = budget.elapsed()
    manifest["peak_rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    dump(args.out / "result.json", manifest)
    print(json.dumps({"stage": "complete", "assessment": manifest["assessment"],
                      "cpu_seconds": manifest["cpu_seconds"],
                      "failure": manifest.get("failure")}), flush=True)


if __name__ == "__main__":
    main()
