"""Repeat the frozen baselines with live web source access enabled.

The original launcher and baseline artifacts remain unchanged. Only web search
mode changes; the same filesystem boundary excludes grading and parent context.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path

import run_theoretical_baselines as baseline


baseline.RUN = baseline.BASE / "theoretical_baselines_network_20261026_01"
original_config = baseline.config_text
original_prepare = baseline.prepare


def network_config(number: int) -> str:
    config = original_config(number)
    assert config.count('web_search = "disabled"') == 1
    return config.replace('web_search = "disabled"', 'web_search = "live"')


def network_prepare(number: int):
    destination = baseline.RUN / f"case_{number:02d}"
    if (destination / "run_metadata.json").exists():
        raise RuntimeError("A case already exists; preserve the attempt before rerunning.")
    result = original_prepare(number)
    dest, prompt, command, environment, meta = result
    check = subprocess.run(
        command + ["/usr/bin/python3", "-c",
                   "import os; assert os.listdir('/work') == ['prompt.md']; assert not os.path.exists('/home/amir/Codes/PDE'); print('prompt mount and host-path exclusion verified')"],
        env=environment, capture_output=True, text=True, timeout=15,
    )
    assert check.returncode == 0, check.stderr
    (dest / "isolation_check.txt").write_text(check.stdout)
    meta.update(
        web_search="live",
        external_source_access="live web search, page opening and supported document retrieval",
        isolation="mount namespace; only one prompt mounted from checkout; no rubric/outcome/parent history mounted; live web tools enabled; shell/apps disabled; ultra may expose automatic delegation in the same namespace",
        baseline_comparison="theoretical_baselines_20261026_01",
    )
    (dest / "run_metadata.json").write_text(json.dumps(meta, indent=2) + "\n")
    return result


baseline.config_text = network_config
baseline.prepare = network_prepare


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["preflight", "run", "history"])
    parser.add_argument("case", type=int, choices=[1, 2, 3])
    args = parser.parse_args()
    baseline.RUN.mkdir(parents=True, exist_ok=True)
    for source in [baseline.ROOT / "studies/life_skill_candidate_audit_20261025/run_theoretical_baselines.py", __file__]:
        source = Path(source)
        frozen = baseline.RUN / ("source_" + source.name)
        if frozen.exists():
            assert frozen.read_bytes() == source.read_bytes(), "Launcher changed during the run"
        else:
            shutil.copyfile(source, frozen)
    if args.action == "preflight":
        raise SystemExit(0 if baseline.preflight(args.case) else 1)
    if args.action == "history":
        raise SystemExit(baseline.run_rpc(args.case, seed_history=True))
    raise SystemExit(baseline.run(args.case))
