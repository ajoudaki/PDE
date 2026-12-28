"""Run a blind generic prompt designer, first-capsule creator, or second-capsule treatment."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import argparse

from prepare_reporting_transfer import ROOT as PREVIOUS_EXPERIMENT

import run_case1_context_replay as harness
import run_theoretical_baselines as common

EXPERIMENT = common.BASE / "reporting_transfer_general_v2_20261026_01"
PARSER = argparse.ArgumentParser()
PARSER.add_argument("condition", choices=["designer", "creator", "case2_skill"])
ARGS = PARSER.parse_args()
CONDITION = ARGS.condition
RUN = EXPERIMENT / CONDITION
CASE = PREVIOUS_EXPERIMENT / ("case2" if CONDITION == "case2_skill" else "case1")
EFFORT = "xhigh" if CONDITION == "case2_skill" else "ultra"
LESSON = EXPERIMENT / "frozen_lesson" / "SKILL.md"
SINGLE_AGENT = (
    "This continuation must run as one agent. Delegation and communication with "
    "other agents are disabled. Complete the user request yourself. The working "
    "directory is isolated; only the supplied conversation context is available "
    "as project input. Internet source retrieval and local computation are allowed."
)


def save(path, obj):
    harness.save(path, obj)


def sha(path):
    return harness.sha(path)


def recover():
    RUN.mkdir(exist_ok=False)
    if CONDITION == "designer":
        prompt = (EXPERIMENT / "designer_assignment.txt").read_text()
        protocol = json.loads((EXPERIMENT / "protocol.json").read_text())
        assert hashlib.sha256(prompt.encode()).hexdigest() == protocol["assignment_sha256"]
        # This supplied history is neutral infrastructure, not any evaluation capsule.
        history = [{"type": "message", "role": "developer", "content": [
            {"type": "input_text", "text": "Only the current prompt-design assignment is supplied. No examples or evaluation data are available."}]}]
        request = {"type": "message", "role": "user", "content": [{"type": "input_text", "text": prompt}]}
        (RUN / "base_instructions.txt").write_text(
            "You are an AI assistant. Complete the current user's task using only the supplied material.")
        source_manifest = None
    else:
        manifest = json.loads((CASE / "frozen_manifest.json").read_text())
        for name, digest in manifest.items():
            assert sha(CASE / name) == digest, "Frozen case changed: " + name
        history = json.loads((CASE / "history_before_request.json").read_text())
        request = json.loads((CASE / "request.json").read_text())
        if CONDITION == "creator":
            history += [request, json.loads((CASE / "original_answer.json").read_text()),
                        json.loads((CASE / "original_correction.json").read_text())]
            frozen = json.loads((EXPERIMENT / "generator_prompt_freeze.json").read_text())
            prompt_file = EXPERIMENT / "frozen_generator_prompt.txt"
            assert sha(prompt_file) == frozen["sha256"]
            request = {"type": "message", "role": "user", "content": [
                {"type": "input_text", "text": prompt_file.read_text()}]}
        shutil.copyfile(CASE / "base_instructions.txt", RUN / "base_instructions.txt")
        source_manifest = sha(CASE / "frozen_manifest.json")
    assert all(c["type"] == "input_text" for c in request["content"])
    save(RUN / "history_before_request.json", history)
    save(RUN / "request.json", request)
    save(RUN / "input_manifest.json", {
        "condition": CONDITION,
        "case": None if CONDITION == "designer" else CASE.name,
        "case_manifest_sha256": source_manifest,
        "history_sha256": sha(RUN / "history_before_request.json"),
        "request_sha256": sha(RUN / "request.json"),
        "input_rule": ("No capsules, lessons, outcomes or criteria: generic old prompt and objective only."
                       if CONDITION == "designer" else
                       "Creator receives case one only; evaluation receives case two and frozen lesson only."),
    })
    return history, request


def prepare():
    history, request = recover()
    workspace = RUN / "workspace"
    workspace.mkdir()
    text = "".join(x["text"] for x in request["content"])
    (workspace / "request.txt").write_text(text)
    runtime = Path(tempfile.mkdtemp(prefix="pde_single_continuation_"))
    runtime.chmod(0o700)
    state = runtime / "client"
    state.mkdir()
    config = common.config_text(1)
    config = config.replace('model_reasoning_effort = "ultra"', f'model_reasoning_effort = "{EFFORT}"')
    if CONDITION not in ["designer", "creator"]:
        config = config.replace('web_search = "disabled"', 'web_search = "live"')
    config = config.replace('sandbox_mode = "read-only"', 'sandbox_mode = "workspace-write"')
    config = config.replace('model_context_window = 872000', 'model_context_window = 272000')
    config = config.replace('model_auto_compact_token_limit = 800000', 'model_auto_compact_token_limit = 244800')
    if CONDITION not in ["designer", "creator"]:
        for key in ["shell_tool", "unified_exec"]:
            config = config.replace(f"{key} = false", f"{key} = true")
    config = config.replace('multi_agent_v2 = false\n', '')
    # agents.enabled is essential: feature flags alone are overridden by ultra.
    config += ('\n[features.multi_agent_v2]\nenabled = false\n'
               'max_concurrent_threads_per_session = 1\n\n[agents]\nenabled = false\n'
               'max_threads = 1\nmax_depth = 0\n')
    # A neutral execution constraint overrides historical proactive-delegation text.
    runtime_instruction = SINGLE_AGENT
    if CONDITION == "designer":
        runtime_instruction = runtime_instruction.replace(
            "Internet source retrieval and local computation are allowed.",
            "No tools or outside retrieval are available. Only the supplied generic prompt-design assignment is available.")
    elif CONDITION == "creator":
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
               "--bind", str(workspace), "/work", "--ro-bind", str(binary), "/codex",
               "--ro-bind", str(binary.parent / "codex-code-mode-host"), "/codex-code-mode-host",
               "--ro-bind", str(binary.parent.parent / "codex-path/rg"), "/tools/rg",
               "--ro-bind", "/etc/ssl/certs", "/etc/ssl/certs",
               "--ro-bind", "/etc/resolv.conf", "/etc/resolv.conf",
               "--ro-bind", "/etc/hosts", "/etc/hosts", "--chdir", "/work"]
    env = {k: v for k, v in os.environ.items() if not k.startswith("CODEX_")}
    env["PATH"] = "/tools:/usr/local/bin:/usr/bin:/bin"
    probe = "\n".join([
        "import os; from pathlib import Path",
        "assert os.listdir('/work') == ['request.txt']",
        "assert not Path('/home/amir/Codes').exists()",
        "assert not Path('/home/amir/.codex/sessions').exists()",
        "assert not Path('/home/amir/.codex/skills').exists()",
        "assert sum(i*i for i in range(10)) == 285",
        "print('PASS: request-only workspace; live project, historical logs, grading files and host skills absent; computation available')",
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
            "web_search": "disabled" if CONDITION in ["designer", "creator"] else "live", "shell_computation": CONDITION not in ["designer", "creator"],
            "time_limit_seconds": 1200,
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
    harness.VIRTUAL_ROOT = "/work"
    harness.MODEL = "gpt-6-astra"
    harness.EFFORT = EFFORT
    harness.prepare = prepare
    raise SystemExit(harness.run())
