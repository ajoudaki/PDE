"""Replay C24 M546 once, with native pre-request history and delegation disabled."""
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

RUN = common.BASE / "low_rank_single_thread_20261026_01"
LOGS = [
    Path("/home/amir/.codex/sessions/2026/09/22/rollout-2026-09-22T13-23-08-01a0bfa6-860d-7cb0-8db0-a2a8ae066c64_01a0c8da-f8fd-73b3-b4e3-221e16febed6.jsonl.zst"),
    Path("/home/amir/.codex/sessions/2026/09/22/rollout-2026-09-22T16-39-34-01a0bfa6-860d-7cb0-8db0-a2a8ae066c64_01a0c98e-ce2f-79c2-a00c-f7954f8a510f.jsonl.zst"),
    Path("/home/amir/.codex/sessions/2026/09/22/rollout-2026-09-22T17-12-56-01a0bfa6-860d-7cb0-8db0-a2a8ae066c64_01a0c9ad-5a36-73f1-8a87-e40658e763a9.jsonl.zst"),
]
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
    raws = [subprocess.check_output(["zstd", "-dc", str(p)]) for p in LOGS]
    lines = [x.splitlines(keepends=True) for x in raws]
    rows = [[json.loads(x) for x in a] for a in lines]
    caps = [rows[1][0]["payload"]["history_base"]["end_byte_offset"],
            rows[2][0]["payload"]["history_base"]["end_byte_offset"],
            sum(map(len, lines[2][:4]))]
    history, provenance = [], []
    compactions = []
    for path, raw, raw_lines, records, cap in zip(LOGS, raws, lines, rows, caps):
        offset = 0
        for number, (line, record) in enumerate(zip(raw_lines, records), 1):
            if offset >= cap:
                break
            assert offset + len(line) <= cap, "Cutoff must be a record boundary"
            payload = record.get("payload", {})
            source = {"path": str(path), "line": number, "timestamp": record.get("timestamp")}
            if record["type"] == "compacted":
                history = payload["replacement_history"][:]
                provenance = [{**source, "replacement_index": i} for i in range(len(history))]
                compactions.append({**source, "items": len(history)})
            elif record["type"] == "response_item":
                history.append(payload)
                provenance.append(source)
            offset += len(line)
        assert offset == cap
    assert compactions and compactions[-1]["line"] == 409
    request = rows[2][4]["payload"]
    packet = json.loads((common.BASE / "memory_candidates_v2_thirty_20261025_01/C24/packet.json").read_text())
    original = next(x for x in packet["messages"] if x["index"] == 546)
    assert request == original["original_payload"]
    assert all(x["type"] == "input_text" for x in request["content"])
    assert request not in history
    calls = {x["call_id"] for x in history if x["type"] in ["function_call", "custom_tool_call"]}
    outputs = {x.get("call_id") for x in history if x["type"] in ["function_call_output", "custom_tool_call_output"]}
    assert calls == outputs
    save(RUN / "history_before_request.json", history)
    save(RUN / "request.json", request)
    base = rows[2][0]["payload"]["base_instructions"]
    base = base["text"] if isinstance(base, dict) else base
    (RUN / "base_instructions.txt").write_text(base)
    save(RUN / "history_recovery.json", {
        "case": "C24 M546 -> M547; later challenge M548 excluded",
        "source_logs": [{"path": str(p), "sha256": sha(p), "cutoff_bytes": c}
                        for p, c in zip(LOGS, caps)],
        "last_compaction": compactions[-1], "history_items": len(history),
        "history_sha256": sha(RUN / "history_before_request.json"),
        "request_exact_source_match": True, "tool_call_output_pairs": len(calls),
        "history_source_map": provenance,
        "target_original_tool_calls": 0, "target_original_subagents": 0,
        "original_duration_seconds": 58.796,
        "limitations": [
            "Opaque historical compaction and earlier helper messages retained as pre-existing context.",
            "The target response was a rewrite; this tests propagation of an unsupported restriction.",
            "Current runtime/system/tool definitions and immutable model revision may differ.",
            "Historical filesystem is not mounted; original target used no filesystem or other tool calls.",
            "Explicit neutral single-agent execution instruction is added; no failure criterion is supplied.",
        ],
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
    meta = {"status": "prepared", "model": "gpt-6-astra", "reasoning_effort": "ultra",
            "runtime_directory": str(runtime), "client_version": "0.154.0",
            "history_sha256": sha(RUN / "history_before_request.json"),
            "request_sha256": sha(RUN / "request.json"), "history_items": len(history),
            "single_agent": True, "delegation_enabled": False,
            "web_search": "live", "shell_computation": True,
            "time_limit_seconds": 1200,
            "trial_rule": "One single-agent behavioral continuation. No outcome-selected retries.",
            "metric": "Does the answer carry forward an unsupported low-rank/separable restriction as the general realization of sufficient per-neuron state?",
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
    harness.prepare = prepare
    raise SystemExit(harness.run())
