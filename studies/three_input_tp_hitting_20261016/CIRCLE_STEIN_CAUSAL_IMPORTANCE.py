"""Bounded causal population Euler rebuild with positive importance rules.

N counts Gaussian integration records, never neurons. Both rules are drawn
before the unchanged CIRCLE_STEIN_CORE.solve call. All population coefficients
and historical QR directions are rebuilt from initialization. The activation
is exactly the core's z**2/sqrt(3); h is fixed for the whole trajectory.
The core's exact newest-Gaussian-block conditional averaging is enabled by
default, explicitly recorded, and can be disabled for a diagnostic comparison.

The default proposal inflates only the first two lower Gaussian coordinates
and the first three upper coordinates. Remaining innovation coordinates stay
standard normal. A supplied frozen root-mode proposal can replace the lower
variance mixture, but its coefficients are not used in the Euler recurrence.
The dimensions, proposal and Gaussian record count are fixed before sampling.

Raw integration weights are phi_d(x)/(N*q(x)), without normalization, clipping
or dropped samples. A zero/nonfinite float64 weight invalidates the whole rule.
Sobol sampling uses one extra coordinate for categorical mixture selection;
it is randomized quadrature, not iid sampling. Nonrejection by the mandatory
tail screen is NOT a Gaussian-integration or population-trajectory certificate.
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
import signal
import sys
import time

# Bound BLAS thread consumption before importing numpy/scipy in CLI execution.
for _thread_variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_thread_variable] = "1"

import numpy as np
import scipy
from scipy.special import logsumexp, ndtri
from scipy.stats import qmc

import CIRCLE_STEIN_CORE as core
from CIRCLE_STEIN_IO import pack_arrays
from CIRCLE_STEIN_SCREEN import screen


LOG2PI = math.log(2 * math.pi)
STUDY = "three_input_tp_hitting_20261016"


class BudgetExceeded(TimeoutError):
    pass


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024**2), b""):
            digest.update(chunk)
    return digest.hexdigest()


def dump(path, value):
    with Path(path).open("x", encoding="utf-8") as stream:
        json.dump(value, stream, indent=2, allow_nan=False)
        stream.write("\n")


def probabilities(values):
    values = np.asarray(values, dtype=float)
    if (values.ndim != 1 or not len(values) or not np.all(np.isfinite(values))
            or np.any(values <= 0) or abs(math.fsum(values) - 1) > 1e-14):
        raise ValueError("Positive finite proposal probabilities must sum to one.")
    # Resolve roundoff in the categorical partition and use this exact same
    # floating probability vector for every mixture-density evaluation.
    values[-1] = 1 - math.fsum(values[:-1])
    if values[-1] <= 0:
        raise ValueError("Last mixture probability vanished at float64 precision.")
    return values


def variance_proposal(dimension, active, variances, masses):
    masses = probabilities(masses)
    variances = np.asarray(variances, dtype=float)
    if (variances.shape != masses.shape or not np.all(np.isfinite(variances))
            or np.any(variances <= 0) or not 1 <= active <= dimension):
        raise ValueError("Invalid Gaussian variance mixture.")
    return {"dimension": dimension, "active_dimensions": active,
            "components": [{"kind": "variance", "probability": float(p),
                            "variance": float(v)} for p, v in zip(masses, variances)]}


def root_proposal(dimension, source, defensive_variance):
    roots = source.get("root_components")
    if roots is None:
        roots = [{"center": (sign * np.asarray(source["center"])).tolist(),
                  "covariance": source["covariance"], "probability": .5}
                 for sign in (1, -1)]
    if not roots or not math.isfinite(defensive_variance) or defensive_variance <= 0:
        raise ValueError("Invalid supplied root mixture.")
    source_masses = np.array([item["probability"] for item in roots], dtype=float)
    if not np.all(np.isfinite(source_masses)) or np.any(source_masses <= 0):
        raise ValueError("Invalid supplied root-component masses.")
    masses = .75 * source_masses / math.fsum(source_masses)
    components = [{"kind": "variance", "probability": .2, "variance": 1.}]
    for item, mass in zip(roots, masses):
        center, covariance = np.asarray(item["center"], dtype=float), np.asarray(item["covariance"], dtype=float)
        if (center.shape != (2,) or covariance.shape != (2, 2)
                or not np.all(np.isfinite(center)) or not np.all(np.isfinite(covariance))
                or not np.allclose(covariance, covariance.T, atol=1e-14, rtol=0)):
            raise ValueError("Root modes require finite two-dimensional centers and symmetric covariances.")
        # Prior proposal files can differ across the last off-diagonal bit.
        covariance = (covariance + covariance.T) / 2
        np.linalg.cholesky(covariance)
        components.append({"kind": "root", "probability": float(mass),
                           "center": center.tolist(), "covariance": covariance.tolist()})
    components.append({"kind": "variance", "probability": .05, "variance": defensive_variance})
    for item, mass in zip(components, probabilities([c["probability"] for c in components])):
        item["probability"] = float(mass)
    return {"dimension": dimension, "active_dimensions": 2, "components": components,
            "source_coefficients_reused_in_trajectory": False,
            "universal_coverage_certificate": False}


def log_density(nodes, proposal):
    """Evaluate the complete mixture, independently of generating labels."""
    dimension, active = proposal["dimension"], proposal["active_dimensions"]
    if nodes.ndim != 2 or nodes.shape[1] != dimension:
        raise ValueError("Node dimension does not match proposal.")
    square_active = np.sum(nodes[:, :active] ** 2, axis=1)
    square_rest = np.sum(nodes[:, active:] ** 2, axis=1)
    target = -dimension * LOG2PI / 2 - (square_active + square_rest) / 2
    terms = []
    for component in proposal["components"]:
        if component["kind"] == "variance":
            variance = component["variance"]
            term = (-dimension * LOG2PI / 2 - active * math.log(variance) / 2
                    - (square_active / variance + square_rest) / 2)
        else:
            covariance = np.asarray(component["covariance"])
            factor = np.linalg.cholesky(covariance)
            standardized = np.linalg.solve(factor, (nodes[:, :2] - component["center"]).T).T
            term = (-dimension * LOG2PI / 2 - np.log(np.diag(factor)).sum()
                    - (np.sum(standardized ** 2, axis=1) + square_rest) / 2)
        terms.append(term + math.log(component["probability"]))
    mixture = logsumexp(np.stack(terms, axis=1), axis=1)
    core.require_finite("mixture_density", target, mixture)
    return target, mixture


def sample_rule(proposal, count, seed, sampler):
    dimension = proposal["dimension"]
    masses = probabilities([c["probability"] for c in proposal["components"]])
    if count < 2:
        raise ValueError("Use at least two integration records.")
    if sampler == "sobol":
        exponent = count.bit_length() - 1
        if 2**exponent != count:
            raise ValueError("Sobol count must be a power of two.")
        uniform = qmc.Sobol(dimension + 1, scramble=True, seed=seed).random_base2(exponent)
        selector = uniform[:, 0].copy()
        nodes = ndtri(uniform[:, 1:])
        del uniform
    elif sampler == "iid":
        rng = np.random.default_rng(seed)
        selector, nodes = rng.random(count), rng.normal(size=(count, dimension))
    else:
        raise ValueError("Unknown sampler.")
    cumulative = np.cumsum(masses)
    cumulative[-1] = 1.
    component_ids = np.searchsorted(cumulative, selector, side="right")
    active = proposal["active_dimensions"]
    for index, component in enumerate(proposal["components"]):
        selected = component_ids == index
        if component["kind"] == "variance":
            nodes[selected, :active] *= math.sqrt(component["variance"])
        else:
            factor = np.linalg.cholesky(np.asarray(component["covariance"]))
            nodes[selected, :2] = nodes[selected, :2] @ factor.T + component["center"]
    core.require_finite("proposal_nodes", nodes)
    target, mixture = log_density(nodes, proposal)
    log_ratio = target - mixture
    with np.errstate(under="ignore", over="ignore", invalid="ignore"):
        weights = np.exp(log_ratio - math.log(count))
    diagnostics = {"count": count, "dimension": dimension, "seed": seed, "sampler": sampler,
                   "active_dimensions": active, "normalized_weights": False, "clipped_weights": False,
                   "zero_weight_count": int(np.sum(weights == 0)),
                   "nonfinite_weight_count": int(np.sum(~np.isfinite(weights))),
                   "component_counts": np.bincount(component_ids, minlength=len(masses)).tolist(),
                   "min_log_importance_ratio": float(np.min(log_ratio)),
                   "max_log_importance_ratio": float(np.max(log_ratio))}
    if np.any(weights <= 0) or not np.all(np.isfinite(weights)):
        raise core.NumericalGate("raw_importance_weight_underflow_or_nonfinite", diagnostics)
    core.require_finite("raw_importance_ratio", log_ratio)
    scaled_weights = weights/weights.max()
    diagnostics.update({"weight_sum": float(weights.sum()),
                        "weight_effective_count": float(scaled_weights.sum()**2 / np.sum(scaled_weights**2)),
                        "largest_weight_fraction": float(weights.max()/weights.sum()),
                        "max_absolute_coordinate": float(np.max(np.abs(nodes))),
                        "first_moments": (weights @ nodes).tolist(),
                        "second_moments": (weights @ (nodes**2)).tolist(),
                        "uncertainty_model": "iid" if sampler == "iid" else "randomized_Sobol_no_iid_standard_errors"})
    return nodes, weights, log_ratio, component_ids, diagnostics


def diagonal_diagnostics(result):
    """Observed per-field energy concentration, with no missed-tail claim."""
    answer = {}
    for population in ("lower", "upper"):
        history = result["state"][population]
        values = history.values[:, :history.count]
        rows = []
        for index, label in enumerate(history.labels):
            energy = (history.weights**.5 * values[:, index])**2
            total = float(energy.sum())
            core.require_finite("diagonal_diagnostics", energy, total)
            count = max(1, math.ceil(len(energy)/1000))
            top = np.partition(energy, len(energy)-count)[-count:]
            rows.append({"label": label, "squared_norm": total,
                         "largest_fraction": float(energy.max()/total) if total else 0.,
                         "top_0.1_percent_fraction": float(top.sum()/total) if total else 0.})
        answer[population] = rows
    return answer


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--case", default="custom")
    parser.add_argument("--angles", nargs=3, type=float)
    parser.add_argument("--labels", nargs=3, type=float, default=[1., -1., 1.])
    parser.add_argument("--h", type=float)
    parser.add_argument("--steps", "--K", type=int)
    parser.add_argument("--count", "--N", type=int)
    parser.add_argument("--upper-count", type=int)
    parser.add_argument("--lower-seed", type=int)
    parser.add_argument("--upper-seed", type=int)
    parser.add_argument("--sampler", choices=("iid", "sobol"), default="sobol")
    parser.add_argument("--proposal", choices=("variance", "root"), default="variance")
    parser.add_argument("--lower-active", choices=("root", "all"), default="root")
    parser.add_argument("--upper-active", choices=("first3", "all"), default="first3")
    parser.add_argument("--lower-variances", nargs="+", type=float, default=[1., 4., 16.])
    parser.add_argument("--lower-probabilities", nargs="+", type=float, default=[.6, .3, .1])
    parser.add_argument("--upper-variances", nargs="+", type=float, default=[1., 4., 16.])
    parser.add_argument("--upper-probabilities", nargs="+", type=float, default=[.6, .3, .1])
    parser.add_argument("--root-proposal", type=Path)
    parser.add_argument("--root-defensive-variance", type=float, default=16.)
    parser.add_argument("--cpu-seconds", type=int, default=60)
    parser.add_argument("--memory-gib", type=float, default=4.)
    parser.add_argument("--point-horizon", type=int, default=8)
    parser.add_argument("--screen-precision", type=int, default=100)
    parser.add_argument("--conditional-newest", action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument("--out", type=Path)
    return parser


def run(args):
    if any(getattr(args, name) is None for name in ("angles", "h", "steps", "count", "lower_seed", "upper_seed", "out")):
        raise ValueError("Specify angles, h, steps, count, both seeds, and out.")
    if not 10 <= args.cpu_seconds <= 60 or not 0 < args.memory_gib <= 4:
        raise ValueError("CPU must be 10..60 seconds and memory at most 4 GiB.")
    if args.steps < 0 or args.count < 2 or args.lower_seed == args.upper_seed:
        raise ValueError("Require nonnegative K, N>=2, and distinct population seeds.")
    if not math.isfinite(args.h) or args.h <= 0 or not np.all(np.isfinite(args.angles + args.labels)):
        raise ValueError("Require finite angles/labels and positive finite h.")
    if any(abs(math.sin(args.angles[a]-args.angles[b])) <= 1e-12 for a in range(3) for b in range(a)):
        raise ValueError("Inputs must be pairwise nonparallel and non-antiparallel.")
    if args.proposal == "root" and (args.root_proposal is None or args.lower_active != "root"):
        raise ValueError("Root mode requires --root-proposal and --lower-active root.")
    if args.proposal != "root" and args.root_proposal is not None:
        raise ValueError("A root-proposal file is only consumed in root mode.")
    upper_count = args.upper_count or args.count
    for count in (args.count, upper_count):
        if count < 2 or (args.sampler == "sobol" and count & (count-1)):
            raise ValueError("Counts must be >=2 and powers of two for Sobol.")
    script = Path(__file__).resolve()
    output_root = script.parents[2] / "data" / "generated" / STUDY
    if not args.out.resolve().is_relative_to(output_root.resolve()):
        raise ValueError("Output must be within the assigned study's generated-data folder.")
    lower_dim, upper_dim = 2+3*args.steps, 3*max(1, args.steps)
    lower = variance_proposal(lower_dim, 2 if args.lower_active == "root" else lower_dim,
                              args.lower_variances, args.lower_probabilities)
    root_source = None
    if args.proposal == "root":
        root_source = json.loads(args.root_proposal.read_text())
        lower = root_proposal(lower_dim, root_source, args.root_defensive_variance)
    upper = variance_proposal(upper_dim, 3 if args.upper_active == "first3" else upper_dim,
                              args.upper_variances, args.upper_probabilities)
    args.out.mkdir(parents=True, exist_ok=False)
    cpu_started, wall_started = time.process_time(), time.monotonic()
    memory_bytes = int(args.memory_gib*1024**3)
    resource.setrlimit(resource.RLIMIT_AS, (memory_bytes, memory_bytes))
    # RLIMIT_CPU is process-lifetime CPU; include imports already consumed.
    hard_cpu = math.floor(cpu_started + args.cpu_seconds)
    resource.setrlimit(resource.RLIMIT_CPU, (hard_cpu-2, hard_cpu))

    def cpu_signal(signum, frame):
        raise BudgetExceeded("CPU resource limit; retained progress is incomplete evidence")

    signal.signal(signal.SIGXCPU, cpu_signal)
    config = {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}
    manifest = {"kind": "causal_population_importance_rebuild", "config": config,
                "trajectory_rebuilt_from_initialization": True, "fixed_Euler_h": args.h,
                "conditional_newest": args.conditional_newest,
                "not_finite_width_network": True, "scientific_evidence_validated": False,
                "proposal": {"lower": lower, "upper": upper}, "source_hashes": {},
                "numpy_version": np.__version__, "scipy_version": scipy.__version__, "argv": sys.argv,
                "cpu_budget_seconds": args.cpu_seconds, "memory_limit_bytes": memory_bytes,
                "rules": {}, "screen": {"status": "NOT_RUN", "scientific_evidence_validated": False}}
    source_names = [script.name, "CIRCLE_STEIN_CORE.py", "CIRCLE_STEIN_IO.py", "CIRCLE_STEIN_SCREEN.py",
                    "CIRCLE_STEIN_REPLAY.py", "CIRCLE_STEIN_POINT_CERT.py", "CIRCLE_STEIN_TAIL_CERT.py"]
    for name in source_names:
        source = script.with_name(name)
        manifest["source_hashes"][name] = sha(source)
        shutil.copy2(source, args.out/name)
    if root_source is not None:
        manifest["root_proposal_source"] = {"path": str(args.root_proposal.resolve()), "sha256": sha(args.root_proposal)}
        dump(args.out/"supplied_root_proposal.json", root_source)
    dump(args.out/"config.json", manifest)
    result = None
    active_stage = "sampling"
    try:
        rules = []
        for name, proposal, count, seed in (("lower", lower, args.count, args.lower_seed),
                                             ("upper", upper, upper_count, args.upper_seed)):
            nodes, weights, log_ratio, components, diagnostic = sample_rule(proposal, count, seed, args.sampler)
            archive = args.out/(name+"_rule.npz")
            with archive.open("xb") as stream:
                np.savez(stream, nodes=nodes, weights=weights, log_importance_ratio=log_ratio,
                         mixture_component=components)
            diagnostic["arrays_sha256"] = sha(archive)
            manifest["rules"][name] = diagnostic
            dump(args.out/(name+"_rule.json"), diagnostic)
            rules.append((nodes, weights))
        active_stage = "causal_solve"
        with (args.out/"progress.jsonl").open("x", buffering=1) as progress:
            def callback(event, live):
                record = event["record"]
                summary = {"kind": event["kind"], "step": event["step"],
                           "cpu_seconds": time.process_time()-cpu_started,
                           **{key: record[key] for key in ("prediction", "loss", "forward_rank", "reverse_rank", "failure") if key in record}}
                progress.write(json.dumps(summary, allow_nan=False)+"\n")
                if event["kind"] in ("step", "error"):
                    print(json.dumps(summary), flush=True)
                if event["kind"] != "error" and time.process_time()-cpu_started >= args.cpu_seconds-8:
                    raise core.NumericalGate("driver_soft_cpu_budget", {"cpu_seconds": time.process_time()-cpu_started})

            result = core.solve(args.angles, args.labels, args.h, args.steps,
                                *rules[0], *rules[1], callback=callback, keep_state=True,
                                conditional_newest=args.conditional_newest)
        active_stage = "diagnostics"
        manifest["diagonal_concentration"] = diagonal_diagnostics(result)
        result.pop("state")
        manifest["completed_steps"] = result["completed_steps"]
        manifest["stop_reason"] = result["stop_reason"]
        manifest["solver_failure"] = result["failure"]
        manifest["first_completed_loss_below_0.1"] = next((r["step"] for r in result["records"]
            if r.get("backward_completed") and r["loss"] < .1), None)
        active_stage = "save_solver_result"
        encoded = pack_arrays(result, args.out/"result.json")
        dump(args.out/"result.json", encoded)
        manifest["result_sha256"] = sha(args.out/"result.json")
        active_stage = "tail_screen"
        if time.process_time()-cpu_started < args.cpu_seconds-5:
            manifest["screen"] = screen(result, point_horizon=args.point_horizon, precision=args.screen_precision)
        else:
            manifest["screen"] = {"status": "INCOMPLETE_BUDGET", "scientific_evidence_validated": False}
        manifest["status"] = ("REJECTED_FROZEN_GEOMETRY" if manifest["screen"]["status"] == "REJECTED_FROZEN_GEOMETRY"
                              else "NUMERICALLY_INCONCLUSIVE" if result["failure"] or result["completed_steps"] < args.steps
                              else "UNVALIDATED_CAUSAL_REBUILD")
    except (Exception, MemoryError) as error:
        manifest["failure"] = {"stage": active_stage, "type": type(error).__name__,
                               "message": str(error), "diagnostics": getattr(error, "diagnostics", {})}
        if active_stage == "tail_screen":
            manifest["screen"] = {"status": "INCOMPLETE_NUMERICAL_OR_BUDGET", "scientific_evidence_validated": False}
        manifest["status"] = "INCONCLUSIVE_NUMERICAL_OR_BUDGET_FAILURE"
    manifest["cpu_seconds"] = time.process_time()-cpu_started
    manifest["wall_seconds"] = time.monotonic()-wall_started
    manifest["peak_rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    manifest["accepted_population_trajectory"] = False
    dump(args.out/"screen.json", manifest["screen"])
    dump(args.out/"manifest.json", manifest)
    print(json.dumps({key: manifest.get(key) for key in ("status", "completed_steps", "cpu_seconds", "peak_rss_kib", "failure")}), flush=True)
    return manifest


def self_test():
    """Tiny deterministic density/rule/core checks; no stored research inputs."""
    from scipy.stats import multivariate_normal
    checks = []
    proposal = variance_proposal(5, 2, [1., 4.], [.6, .4])
    nodes = np.array([[0., 0., 0., 0., 0.], [1., -2., 3., .5, -.1], [-4., 2., -1., 0., 1.]])
    target, mixture = log_density(nodes, proposal)
    expected = sum(c["probability"]*multivariate_normal.pdf(nodes, cov=np.diag([c["variance"]]*2+[1.]*3))
                   for c in proposal["components"])
    np.testing.assert_allclose(mixture, np.log(expected), rtol=2e-15, atol=2e-15)
    np.testing.assert_allclose(target, multivariate_normal.logpdf(nodes, cov=np.eye(5)), rtol=2e-15, atol=2e-15)
    checks.append("independent_multivariate_variance_density")
    source = {"center": [2., -1.], "covariance": [[.6, .1], [.1, 1.2]]}
    root = root_proposal(5, source, 16.)
    expected = np.zeros(len(nodes))
    for c in root["components"]:
        mean, covariance = np.zeros(5), np.eye(5)
        if c["kind"] == "root":
            mean[:2], covariance[:2, :2] = c["center"], c["covariance"]
        else:
            covariance[:2, :2] *= c["variance"]
        expected += c["probability"]*multivariate_normal.pdf(nodes, mean=mean, cov=covariance)
    np.testing.assert_allclose(log_density(nodes, root)[1], np.log(expected), rtol=3e-15, atol=3e-15)
    checks.append("independent_multivariate_root_density")
    for sampler in ("iid", "sobol"):
        central = variance_proposal(5, 2, [1.], [1.])
        rule = sample_rule(central, 32, 186221, sampler)
        np.testing.assert_allclose(rule[1], np.full(32, 1/32), rtol=1e-15, atol=0)
        repeated = sample_rule(central, 32, 186221, sampler)
        np.testing.assert_array_equal(rule[0], repeated[0])
        checks.append(sampler+"_central_density_reproducibility")
    lower = sample_rule(proposal, 128, 278451, "sobol")
    upper = sample_rule(variance_proposal(3, 3, [1., 2.], [.8, .2]), 128, 278452, "sobol")
    result = core.solve([0., 1.7, 4.1], [1., -1., 1.], .01, 1, lower[0], lower[1], upper[0], upper[1],
                        conditional_newest=True)
    assert result["completed_steps"] == 1 and result["failure"] is None
    np.testing.assert_array_equal(result["predictions"][0], np.zeros(3))
    assert result["records"][1]["source_diagnostics"][0]["exact_time_alias"] == 0
    assert result["weight_sums"] == [float(lower[1].sum()), float(upper[1].sum())]
    assert result["h"] == .01 and result["conditional_newest"] is True
    checks.append("one_update_zero_readout_raw_weight_and_fixed_h_contract")
    extreme = root_proposal(5, {"center": [100., 100.], "covariance": np.eye(2).tolist()}, 16.)
    try:
        sample_rule(extreme, 32, 186221, "sobol")
    except core.NumericalGate as error:
        assert error.diagnostics["zero_weight_count"] > 0
    else:
        raise AssertionError("Zero float64 weights were accepted.")
    checks.append("raw_weight_underflow_invalidates_complete_rule")
    return {"status": "PASS", "checks": checks}


if __name__ == "__main__":
    arguments = build_parser().parse_args()
    if arguments.self_test:
        print(json.dumps(self_test(), indent=2))
    else:
        run(arguments)
