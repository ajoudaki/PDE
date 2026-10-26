"""Frozen-law lower-root quadrature challenge, not a trajectory certificate.

Root quadrature order varies while the remaining Gaussian nodes and all
response coefficients stay fixed. Batching bounds memory. This tool reports
all lower physical diagonals and input-root radius, never a fitting verdict.
No node standardization, clipping or importance-weight normalization occurs.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path
import resource
import time

import numpy as np
from scipy.special import ndtri, roots_hermitenorm
from scipy.stats import qmc

from CIRCLE_STEIN_IO import load
from CIRCLE_STEIN_REPLAY import evaluate, freeze, ReplayFailure


def probe(tape, order, innovation_power=7, seed=20261025, batch_size=2048):
    start = time.process_time()
    dimension = tape["steps"][-1]["reverse_factor"].shape[0]
    uniform = qmc.Sobol(dimension, scramble=True, seed=seed).random_base2(innovation_power)
    innovations = ndtri(uniform)
    x, w = roots_hermitenorm(order)
    w = w / math.sqrt(2 * math.pi)
    root = np.array(np.meshgrid(x, x, indexing="ij")).reshape(2, -1).T
    root_weights = (w[:, None] * w[None, :]).reshape(-1)
    count = len(root) * len(innovations)
    diagonal = None
    worst = 0.
    for begin in range(0, count, batch_size):
        ids = np.arange(begin, min(begin+batch_size, count))
        root_ids, innovation_ids = ids // len(innovations), ids % len(innovations)
        nodes = np.column_stack((root[root_ids], innovations[innovation_ids]))
        weights = (root_weights[root_ids] / len(innovations)).astype(np.longdouble)
        replay = evaluate(tape, lower_nodes=nodes, dtype=np.longdouble, strict=True)
        values = replay["lower"]["values"]
        addition = np.sum(weights[:, None] * values * values, axis=0, dtype=np.longdouble)
        if not np.all(np.isfinite(addition)):
            raise FloatingPointError("Nonfinite integrated norm")
        diagonal = addition if diagonal is None else diagonal + addition
        worst = max(worst, *(row["max_subtraction_roundoff_indicator"] for row in replay["diagnostics"]))
    return {"order": order, "count": count, "innovation_power": innovation_power,
            "seed": seed, "root_max_radius": float(np.max(np.linalg.norm(root, axis=1))),
            "labels": replay["lower"]["labels"],
            "diagonal_decimal": [str(value) for value in diagonal],
            "worst_local_roundoff_indicator": worst,
            "cpu_seconds": time.process_time() - start,
            "qualification": "Frozen-circuit quadrature diagnostic, not Gaussian-tail or population-trajectory certification"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result", type=Path)
    parser.add_argument("--orders", type=int, nargs="+", default=[8, 12, 16, 24, 32])
    parser.add_argument("--innovation-power", type=int, default=7)
    parser.add_argument("--seed", type=int, default=20261025)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (120, 120))
    resource.setrlimit(resource.RLIMIT_AS, (8*1024**3, 8*1024**3))
    if args.out.exists():
        raise FileExistsError(args.out)
    result = load(args.result)
    tape = freeze(result)
    answer = {"source_result": str(args.result.resolve()),
              "source_manifest_sha256": hashlib.sha256(args.result.read_bytes()).hexdigest(),
              "source_arrays_sha256": result.get("arrays_sha256"),
              "kind": "frozen_lower_root_challenge", "completed_steps": tape["completed_steps"],
              "legacy_history_coefficients": not tape["coefficient_bitwise_preserved"], "probes": []}
    for order in args.orders:
        try:
            entry = probe(tape, order, args.innovation_power, args.seed)
        except (ReplayFailure, FloatingPointError) as error:
            entry = {"order": order, "failure": str(error),
                     "diagnostics": getattr(error, "diagnostics", {})}
        answer["probes"].append(entry)
        print(json.dumps({key: entry[key] for key in ("order", "count", "cpu_seconds", "failure") if key in entry}), flush=True)
        if "failure" in entry:
            break
    answer["peak_RSS_KiB"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    with args.out.open("x") as stream:
        json.dump(answer, stream, indent=2, allow_nan=False)
