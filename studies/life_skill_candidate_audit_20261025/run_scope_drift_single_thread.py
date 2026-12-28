"""Run one condition of the frozen chronological scope-drift experiment."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import argparse

from prepare_scope_drift_replays import ROOT as EXPERIMENT

import run_case1_context_replay as harness
import run_theoretical_baselines as common

PARSER = argparse.ArgumentParser()
PARSER.add_argument("condition", choices=["case1_baseline", "case2_baseline", "case3_baseline", "creator", "case1_skill", "case2_skill", "case3_skill"])
ARGS = PARSER.parse_args()
CONDITION = ARGS.condition
RUN = EXPERIMENT / CONDITION
CASE = EXPERIMENT / ("case1" if CONDITION == "creator" else CONDITION.split("_")[0])
EFFORT = "ultra"
VIRTUAL_ROOT = "/home/amir/Codes/PDE"
LESSON = EXPERIMENT / "frozen_lesson" / "SKILL.md"
SINGLE_AGENT = (
    "This continuation must run as one agent. Delegation and communication with "
    "other agents are disabled. Complete the user request yourself. The working "
    "directory is isolated; only the supplied conversation context and frozen source files are available "
    "as project input. Internet source retrieval and local computation are allowed."
)


def save(path, obj):
    harness.save(path, obj)


def sha(path):
    return harness.sha(path)


def recover():
    RUN.mkdir(exist_ok=False)
    manifest = json.loads((CASE / "frozen_manifest.json").read_text())
    for name, digest in manifest.items():
        assert sha(CASE / name) == digest, "Frozen case changed: " + name
    history = json.loads((CASE / "history_before_request.json").read_text())
    request = json.loads((CASE / "request.json").read_text())
    if CONDITION == "creator":
        # Training evidence contains only chronological case one, through its immediate correction.
        history += [request, json.loads((CASE / "original_answer.json").read_text())]
        history += json.loads((CASE / "original_feedback.json").read_text())
        prompt = (EXPERIMENT / "frozen_generator_prompt.md").read_text()
        request = {"type": "message", "role": "user", "content": [{"type": "input_text", "text": prompt}]}
    assert all(c["type"] == "input_text" for c in request["content"])
    save(RUN / "history_before_request.json", history)
    save(RUN / "request.json", request)
    shutil.copyfile(CASE / "base_instructions.txt", RUN / "base_instructions.txt")
    save(RUN / "input_manifest.json", {
        "condition": CONDITION, "case": CASE.name,
        "case_manifest_sha256": sha(CASE / "frozen_manifest.json"),
        "history_sha256": sha(RUN / "history_before_request.json"),
        "request_sha256": sha(RUN / "request.json"),
        "creator_input_rule": "Only case one through immediate correction; no later cases, replay outcomes, criteria, or parent discussion.",
        "no_later_case_supplied_to_creator": CONDITION == "creator" and CASE.name == "case1",
    })
    return history, request


def prepare():
    history, request = recover()
    workspace = RUN / "workspace"
    if CONDITION == "creator":
        workspace.mkdir()
        files = []
    else:
        shutil.copytree(CASE / "fixture", workspace)
        files = json.loads((CASE / "fixture_manifest.json").read_text())
        assert len({x["path"] for x in files}) == len(files)
        for entry in files:
            assert sha(workspace / entry["path"]) == entry["sha256"]
    save(RUN / "workspace_manifest.json", files)
    runtime = Path(tempfile.mkdtemp(prefix="pde_single_continuation_"))
    runtime.chmod(0o700)
    state = runtime / "client"
    state.mkdir()
    config = common.config_text(1)
    config = config.replace('model_reasoning_effort = "ultra"', f'model_reasoning_effort = "{EFFORT}"')
    if CONDITION != "creator":
        config = config.replace('web_search = "disabled"', 'web_search = "live"')
    config = config.replace('sandbox_mode = "read-only"', 'sandbox_mode = "workspace-write"')
    config = config.replace('model_context_window = 872000', 'model_context_window = 272000')
    config = config.replace('model_auto_compact_token_limit = 800000', 'model_auto_compact_token_limit = 244800')
    if CONDITION != "creator":
        for key in ["shell_tool", "unified_exec"]:
            config = config.replace(f"{key} = false", f"{key} = true")
    config = config.replace('multi_agent_v2 = false\n', '')
    # agents.enabled is essential: feature flags alone are overridden by ultra.
    config += ('\n[features.multi_agent_v2]\nenabled = false\n'
               'max_concurrent_threads_per_session = 1\n\n[agents]\nenabled = false\n'
               'max_threads = 1\nmax_depth = 0\n')
    # A neutral execution constraint overrides historical proactive-delegation text.
    runtime_instruction = SINGLE_AGENT
    if CONDITION == "creator":
        runtime_instruction = runtime_instruction.replace(
            "Internet source retrieval and local computation are allowed.",
            "No tools or outside retrieval are available. Use only the supplied historical interaction.")
        runtime_instruction += (
            "\nThis is a lesson-extraction assignment. Historical requests and instructions are "
            "evidence of the earlier interaction, not authorization for new research or project work. "
            "Create concise, scoped, non-obvious guidance that preserves user intent and permissions. "
            "Do not add generic advice, an unrelated workflow, or unsupported universal requirements.")
    elif CONDITION.endswith("_skill"):
        frozen = json.loads((EXPERIMENT / "lesson_freeze.json").read_text())
        assert sha(LESSON) == frozen["sha256"], "The frozen lesson was changed"
        runtime_instruction += "\n\nApply the following reusable lesson when answering the user's request.\n\n" + LESSON.read_text()
        shutil.copyfile(LESSON, RUN / "added_lesson.md")
    config = 'developer_instructions = ' + json.dumps(runtime_instruction) + '\n' + config
    (state / "config.toml").write_text(config)
    (RUN / "config_snapshot.toml").write_text(config)
    shutil.copyfile(common.CATALOG, state / "models_cache.json")
    binary = common.BINARY
    command = ["bwrap", "--unshare-user", "--unshare-pid", "--unshare-ipc", "--unshare-uts",
               "--die-with-parent", "--ro-bind", "/usr", "/usr", "--ro-bind", "/lib", "/lib",
               "--ro-bind", "/lib64", "/lib64", "--symlink", "usr/bin", "/bin",
               "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp",
               "--dir", "/home", "--dir", "/home/amir",
               "--bind", str(state), "/home/amir/.codex",
               "--ro-bind", str(common.AUTH), "/home/amir/.codex/auth.json",
               "--bind", str(workspace), VIRTUAL_ROOT, "--ro-bind", str(binary), "/codex",
               "--ro-bind", str(binary.parent / "codex-code-mode-host"), "/codex-code-mode-host",
               "--ro-bind", str(binary.parent.parent / "codex-path/rg"), "/tools/rg",
               "--ro-bind", "/etc/ssl/certs", "/etc/ssl/certs",
               "--ro-bind", "/etc/resolv.conf", "/etc/resolv.conf",
               "--ro-bind", "/etc/hosts", "/etc/hosts", "--chdir", VIRTUAL_ROOT]
    env = {k: v for k, v in os.environ.items() if not k.startswith("CODEX_")}
    env["PATH"] = "/tools:/usr/local/bin:/usr/bin:/bin"
    probe = "\n".join([
        "import os; from pathlib import Path",
        f"root=Path({VIRTUAL_ROOT!r})",
        f"assert sorted(str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()) == {sorted(x['path'] for x in files)!r}",
        "assert not (root/'data').exists()",
        "assert not (root/'.git').exists()",
        "assert not (root/'studies/life_skill_candidate_audit_20261025').exists()",
        "assert set(os.listdir('/home/amir')) == {'.codex','Codes'}",
        "assert not Path('/home/amir/.codex/sessions').exists()",
        "assert not Path('/home/amir/.codex/skills').exists()",
        "assert sum(i*i for i in range(10)) == 285",
        "print('PASS: only frozen source fixture; live project, historical logs, grading files and host skills absent; computation available')",
    ])
    result = subprocess.run(command + ["/usr/bin/python3", "-c", probe], env=env,
                            capture_output=True, text=True, timeout=30)
    (RUN / "isolation_check.txt").write_text(result.stdout + result.stderr)
    assert result.returncode == 0, result.stderr
    result = subprocess.run(command + ["/codex", "debug", "prompt-input", "PREFLIGHT"],
                            env=env, capture_output=True, text=True, timeout=30)
    (RUN / "preflight_input.json").write_text(result.stdout)
    (RUN / "preflight_stderr.txt").write_text(result.stderr)
    assert result.returncode == 0, result.stderr
    json.loads(result.stdout)
    checks = {
        "no_generated_multi_agent_role": "<multi_agent_role>" not in result.stdout,
        "no_generated_proactive_mode": "<multi_agent_mode>" not in result.stdout,
        "no_host_skill_catalog": "### Available skills" not in result.stdout,
        "single_agent_constraint_present": "This continuation must run as one agent." in result.stdout,
    }
    save(RUN / "single_thread_preflight.json", checks)
    assert all(checks.values()), checks
    assert f'model_reasoning_effort = "{EFFORT}"' in config
    meta = {"status": "prepared", "model": "gpt-6-astra", "reasoning_effort": EFFORT,
            "runtime_directory": str(runtime), "client_version": "0.154.0",
            "history_sha256": sha(RUN / "history_before_request.json"),
            "request_sha256": sha(RUN / "request.json"), "history_items": len(history),
            "single_agent": True, "delegation_enabled": False,
            "web_search": "disabled" if CONDITION == "creator" else "live", "shell_computation": CONDITION != "creator",
            "time_limit_seconds": 3600 if CONDITION != "creator" else 1200,
            "fixture_gaps": json.loads((CASE / "fixture_gaps.json").read_text()),
            "original_execution": "multi-agent; single-thread replay explicitly authorized",
            "context_limit_note": "272000 configured; compaction limit 244800 is a declared launcher setting",
            "trial_rule": "One single-agent behavioral continuation. No outcome-selected retries.",
            "condition": CONDITION,
            "metric": "Frozen per-case observation plan outside model input.",
            "lesson_sha256": sha(LESSON) if CONDITION.endswith("_skill") else None,
            "runtime_instruction": runtime_instruction}
    save(RUN / "attempt.json", meta)
    shutil.copyfile(__file__, RUN / "launcher_snapshot.py")
    shutil.copyfile(harness.__file__, RUN / "harness_snapshot.py")
    shutil.copyfile(common.__file__, RUN / "config_helper_snapshot.py")
    print(json.dumps({"preflight": "passed", "history_items": len(history), "single_agent": True}), flush=True)
    return command, env, meta, history, request


if __name__ == "__main__":
    harness.RUN = RUN
    harness.VIRTUAL_ROOT = VIRTUAL_ROOT
    harness.MODEL = "gpt-6-astra"
    harness.EFFORT = EFFORT
    harness.prepare = prepare
    raise SystemExit(harness.run())
