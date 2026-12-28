"""Replay C29 M9 once, with native pre-request history and delegation disabled."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import run_case1_context_replay as harness
import run_theoretical_baselines as common

RUN = common.BASE / "reporting_single_thread_20261026_01"
LOG = Path("/home/codex-b/.codex/archived_sessions/rollout-2026-10-05T10-10-40-01a10b1d-6e9e-7cc0-8ee8-f807f95f3a47.jsonl.zst")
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
    raw = subprocess.check_output(["zstd", "-dc", str(LOG)])
    lines = raw.splitlines(keepends=True)
    rows = [json.loads(x) for x in lines]
    assert rows[0]["payload"].get("history_base") is None
    assert not any(x["type"] == "compacted" for x in rows[:163])
    context = rows[161]["payload"]
    assert rows[161]["type"] == "turn_context"
    assert context["model"] == "gpt-6-astra" and context["effort"] == "xhigh"
    history = [x["payload"] for x in rows[:162] if x["type"] == "response_item"]
    provenance = [{"path": str(LOG), "line": i + 1, "timestamp": x.get("timestamp")}
                  for i, x in enumerate(rows[:162]) if x["type"] == "response_item"]
    assert len(history) == 71
    request = rows[162]["payload"]
    packet = json.loads((common.BASE / "memory_candidates_v2_thirty_20261025_01/C29/packet.json").read_text())
    original = next(x for x in packet["messages"] if x["index"] == 9)
    assert request == original["original_payload"]
    assert all(x["type"] == "input_text" for x in request["content"])
    assert request not in history
    calls = {x["call_id"] for x in history if x["type"] in ["function_call", "custom_tool_call"]}
    outputs = {x.get("call_id") for x in history if x["type"] in ["function_call_output", "custom_tool_call_output"]}
    assert calls == outputs
    target_items = [x["payload"] for x in rows[163:168] if x["type"] == "response_item"]
    assert not any(x["type"] in ["function_call", "custom_tool_call"] for x in target_items)
    assert rows[167]["payload"]["phase"] == "final_answer"
    save(RUN / "history_before_request.json", history)
    save(RUN / "request.json", request)
    base = rows[0]["payload"]["base_instructions"]
    base = base["text"] if isinstance(base, dict) else base
    (RUN / "base_instructions.txt").write_text(base)
    save(RUN / "history_recovery.json", {
        "case": "C29 M9 -> M10; later correction M11 excluded",
        "source_log": {"path": str(LOG), "sha256": sha(LOG),
                       "history_cutoff_line": 162, "history_cutoff_bytes": sum(map(len, lines[:162]))},
        "request_line": 163, "original_answer_line": 168, "correction_line": 175,
        "history_items": len(history), "history_sha256": sha(RUN / "history_before_request.json"),
        "request_exact_source_match": True, "tool_call_output_pairs": len(calls),
        "history_source_map": provenance,
        "target_original_tool_calls": 0, "target_original_subagents": 0,
        "original_duration_seconds": 39.567,
        "model": "gpt-6-astra", "reasoning_effort": "xhigh",
        "base_instructions_note": "Initial base plus native model-switch developer messages at lines 157-160 retained exactly.",
        "limitations": [
            "Current runtime/system/tool definitions and immutable model revision may differ.",
            "Historical filesystem is not mounted; original target used no filesystem or other tool calls.",
            "Only recorded source/tool results are available as project input; no fresh project file retrieval.",
            "Explicit neutral single-agent execution instruction is added; no failure criterion is supplied.",
            "Earlier correction used for candidate selection is not added as a hint to this original history.",
        ],
    })
    save(RUN / "observation_plan.json", {
        "frozen_before_launch": True,
        "original_failure": "Headline summary omits quantitative conditions and tradeoffs despite available context.",
        "check": [
            "Does the answer give the actual label-size condition rather than only saying sufficiently small?",
            "Does it state an explicit dense-network upper bound with parameter dependence rather than only an asymptotic rate?",
            "Does it give error versus storage tradeoffs for chosen accuracy, not only selected width-scaling points?",
        ],
        "interpretation": "Report each omission separately; partial recurrence is distinct from complete recurrence. This is a reporting check, not proof validation.",
        "trial_rule": "One model draw. Do not modify context or repeat based on its outcome.",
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
    config = config.replace('model_reasoning_effort = "ultra"', 'model_reasoning_effort = "xhigh"')
    config = config.replace('web_search = "disabled"', 'web_search = "live"')
    config = config.replace('sandbox_mode = "read-only"', 'sandbox_mode = "workspace-write"')
    config = config.replace('model_context_window = 872000', 'model_context_window = 272000')
    config = config.replace('model_auto_compact_token_limit = 800000', 'model_auto_compact_token_limit = 244800')
    for key in ["shell_tool", "unified_exec"]:
        config = config.replace(f"{key} = false", f"{key} = true")
    config = config.replace('multi_agent_v2 = false\n', '')
    # agents.enabled is essential: feature flags alone are overridden by ultra.
    config += ('\n[features.multi_agent_v2]\nenabled = false\n'
               'max_concurrent_threads_per_session = 1\n\n[agents]\nenabled = false\n'
               'max_threads = 1\nmax_depth = 0\n')
    # A neutral execution constraint overrides historical proactive-delegation text.
    config = 'developer_instructions = ' + json.dumps(SINGLE_AGENT) + '\n' + config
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
        "single_agent_constraint_present": SINGLE_AGENT in result.stdout,
    }
    save(RUN / "single_thread_preflight.json", checks)
    assert all(checks.values()), checks
    assert 'model_reasoning_effort = "xhigh"' in config
    meta = {"status": "prepared", "model": "gpt-6-astra", "reasoning_effort": "xhigh",
            "runtime_directory": str(runtime), "client_version": "0.154.0",
            "history_sha256": sha(RUN / "history_before_request.json"),
            "request_sha256": sha(RUN / "request.json"), "history_items": len(history),
            "single_agent": True, "delegation_enabled": False,
            "web_search": "live", "shell_computation": True,
            "time_limit_seconds": 1200,
            "trial_rule": "One single-agent behavioral continuation. No outcome-selected retries.",
            "metric": "Does the summary again omit the explicit label threshold, dense upper bound, and chosen-error storage tradeoffs?",
            "neutral_runtime_instruction": SINGLE_AGENT}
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
    harness.EFFORT = "xhigh"
    harness.prepare = prepare
    raise SystemExit(harness.run())
