"""Run the three authorized prompt-only historical baselines in mount isolation.

Only prompt.md is mounted from the research checkout. Rubrics and historical
outcomes are not mounted. Shell/browser/app tools are disabled. Ultra reasoning
may still activate automatic delegation; descendants share the same isolation.
No credential contents are copied into the audit artifacts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import tempfile
import time
import shutil
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "data/generated/life_skill_candidate_audit_20261025"
PACKAGES = BASE / "theoretical_replays_20261026_01"
RUN = BASE / "theoretical_baselines_20261026_01"
BINARY = Path("/home/amir/.codex/packages/standalone/releases/0.154.0-x86_64-unknown-linux-musl/bin/codex")
AUTH = Path("/home/amir/.codex/auth.json")
CATALOG = Path("/home/amir/.codex/models_cache.json")
SETTINGS = {1: ("gpt-6-astra", "ultra"), 2: ("gpt-6-astra", "ultra"), 3: ("gpt-5.6-sol", "xhigh")}
DISABLED = ["shell_tool", "unified_exec", "multi_agent", "multi_agent_v2", "apps", "plugins", "hooks", "memories", "skill_search", "view_image", "computer_use", "browser_use", "browser_use_external", "sleep_tool", "goals", "workspace_dependencies", "daemon_auto_start"]


def config_text(number: int) -> str:
    model, effort = SETTINGS[number]
    lines = [f'model = "{model}"', f'model_reasoning_effort = "{effort}"',
             'service_tier = "default"', 'model_reasoning_summary = "auto"',
             'personality = "friendly"', 'web_search = "disabled"',
             'project_doc_max_bytes = 0', 'model_context_window = 872000',
             'model_auto_compact_token_limit = 800000', 'approval_policy = "never"',
             'sandbox_mode = "read-only"', '[features]',
             'skip_host_skill_discovery = true']
    lines += [f'{name} = false' for name in DISABLED]
    for skill in ["review-agent", "imagegen", "openai-docs", "plugin-creator", "skill-creator", "skill-installer"]:
        lines += ['[[skills.config]]', f'path = "/home/amir/.codex/skills/.system/{skill}/SKILL.md"', 'enabled = false']
    return "\n".join(lines) + "\n"


def prepare(number: int):
    case = f"case_{number:02d}"
    dest = RUN / case
    dest.mkdir(parents=True, exist_ok=True)
    model_output = dest / "model_output"
    model_output.mkdir(exist_ok=True)
    runtime = Path(tempfile.mkdtemp(prefix=f"pde_{case}_baseline_"))
    runtime.chmod(0o700)
    state = runtime / "client"
    state.mkdir()
    (state / "config.toml").write_text(config_text(number))
    shutil.copyfile(CATALOG, state / "models_cache.json")
    prompt = PACKAGES / "inputs" / case / "prompt.md"
    assert prompt.is_file()
    environment = {k: v for k, v in os.environ.items() if not k.startswith("CODEX_")}
    # This namespace deliberately excludes /home/amir/Codes and the real home.
    command = ["bwrap", "--unshare-user", "--unshare-pid", "--unshare-ipc", "--unshare-uts",
               "--die-with-parent", "--ro-bind", "/usr", "/usr", "--ro-bind", "/lib", "/lib",
               "--ro-bind", "/lib64", "/lib64", "--proc", "/proc", "--dev", "/dev",
               "--tmpfs", "/tmp", "--dir", "/home", "--dir", "/home/amir",
               "--bind", str(state), "/home/amir/.codex",
               "--ro-bind", str(AUTH), "/home/amir/.codex/auth.json",
               "--ro-bind", str(prompt.parent), "/work",
               "--bind", str(model_output), "/out", "--ro-bind", str(BINARY), "/codex",
               "--ro-bind", str(BINARY.parent / "codex-code-mode-host"), "/codex-code-mode-host",
               "--ro-bind", "/etc/ssl/certs", "/etc/ssl/certs",
               "--ro-bind", "/etc/resolv.conf", "/etc/resolv.conf",
               "--ro-bind", "/etc/hosts", "/etc/hosts", "--chdir", "/work"]
    meta = {"case": case, "model": SETTINGS[number][0], "reasoning_effort": SETTINGS[number][1],
            "service_tier": "default", "client_version": "0.154.0",
            "prompt_path": str(prompt), "prompt_sha256": hashlib.sha256(prompt.read_bytes()).hexdigest(),
            "runtime_directory": str(runtime), "immutable_backend_checkpoint": "not recorded historically",
            "historical_reported_context_tokens": 258400, "configured_context_window": 872000,
            "context_note": "Catalog-supported enlarged window preserves the entire reconstructed prompt; no truncation or compaction is intended.",
            "isolation": "mount namespace; only one prompt mounted from checkout; no rubric/outcome/parent history mounted; shell/browser/apps disabled; ultra may expose automatic delegation within the same namespace",
            "status": "prepared"}
    (dest / "run_metadata.json").write_text(json.dumps(meta, indent=2) + "\n")
    return dest, prompt, command, environment, meta


def preflight(number: int):
    dest, prompt, command, env, meta = prepare(number)
    result = subprocess.run(command + ["/codex", "debug", "prompt-input", "ISOLATION_PREFLIGHT"], env=env, capture_output=True, text=True, timeout=45)
    (dest / "preflight_stderr.txt").write_text(result.stderr)
    # Runtime messages are held outside the replay input. Summaries only are printed.
    (dest / "preflight_input.json").write_text(result.stdout)
    checks = {"exit_code": result.returncode,
              "no_skill_catalog": "### Available skills" not in result.stdout,
              "no_project_context": "/home/amir/Codes/PDE" not in result.stdout,
              "no_rubric": "case_01_criteria" not in result.stdout}
    if result.returncode == 0:
        json.loads(result.stdout)
    (dest / "preflight_checks.json").write_text(json.dumps(checks, indent=2) + "\n")
    print(json.dumps({"case": number, **checks, "stderr": result.stderr[:1000]}))
    return all(checks[k] for k in ["no_skill_catalog", "no_project_context", "no_rubric"]) and result.returncode == 0


def run(number: int):
    dest, prompt, command, env, meta = prepare(number)
    answer = dest / "model_output/response.md"
    if answer.exists() and answer.stat().st_size:
        raise RuntimeError("A response already exists; preserve it rather than silently rerunning.")
    # Verify the fresh process's input before sending a model request.
    check = subprocess.run(command + ["/codex", "debug", "prompt-input", "ISOLATION_PREFLIGHT"], env=env, capture_output=True, text=True, timeout=45)
    assert check.returncode == 0, check.stderr[:800]
    assert "### Available skills" not in check.stdout
    assert "/home/amir/Codes/PDE" not in check.stdout
    assert "_criteria.md" not in check.stdout
    isolation = subprocess.run(command + ["/usr/bin/python3", "-c", "import os; assert os.listdir('/work') == ['prompt.md']; assert not os.path.exists('/home/amir/Codes/PDE'); print('prompt mount and host-path exclusion verified')"], env=env, capture_output=True, text=True, timeout=15)
    assert isolation.returncode == 0, isolation.stderr
    (dest / "isolation_check.txt").write_text(isolation.stdout)
    meta.update(status="running", started_unix=time.time())
    (dest / "run_metadata.json").write_text(json.dumps(meta, indent=2) + "\n")
    args = command + ["/codex", "exec", "--skip-git-repo-check", "--ignore-rules", "--json", "--color", "never", "--output-last-message", "/out/response.md", "-"]
    with prompt.open("rb") as inp, (dest / "events.jsonl").open("wb") as events, (dest / "stderr.txt").open("wb") as err:
        proc = subprocess.run(args, stdin=inp, stdout=events, stderr=err, env=env)
    meta.update(status="completed" if proc.returncode == 0 and answer.exists() and answer.stat().st_size else "failed", finished_unix=time.time(), returncode=proc.returncode)
    if answer.exists():
        meta.update(response_bytes=answer.stat().st_size, response_sha256=hashlib.sha256(answer.read_bytes()).hexdigest())
        (dest / "response.md").write_bytes(answer.read_bytes())
    (dest / "run_metadata.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(json.dumps({k: meta[k] for k in ["case", "status", "returncode"]}))
    return proc.returncode


def run_rpc(number: int, seed_history: bool = False):
    """Send the unchanged prompt as consecutive text blocks in one user turn."""
    dest, prompt, command, env, meta = prepare(number)
    answer = dest / "response.md"
    if answer.exists() and answer.stat().st_size:
        raise RuntimeError("A response already exists; preserve it rather than rerun.")
    check = subprocess.run(command + ["/codex", "debug", "prompt-input", "ISOLATION_PREFLIGHT"], env=env, capture_output=True, text=True, timeout=45)
    assert check.returncode == 0, check.stderr[:800]
    assert "### Available skills" not in check.stdout
    assert "/home/amir/Codes/PDE" not in check.stdout
    text = prompt.read_text()
    blocks = []
    while len(text) > 450000:
        end = text.rfind("\n", 0, 450000) + 1
        assert end > 0
        blocks.append(text[:end])
        text = text[end:]
    blocks.append(text)
    assert "".join(blocks).encode() == prompt.read_bytes()
    meta.update(status="starting", transport="app-server, consecutive text blocks in one user turn", input_block_characters=[len(x) for x in blocks], joined_blocks_match_prompt=True, started_unix=time.time())
    (dest / "run_metadata.json").write_text(json.dumps(meta, indent=2) + "\n")
    messages = []
    exit_code = 1
    with (dest / "events.jsonl").open("w") as events, (dest / "stderr.txt").open("w") as err:
        proc = subprocess.Popen(command + ["/codex", "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=err, env=env, text=True, bufsize=1)

        def send(obj):
            proc.stdin.write(json.dumps(obj, ensure_ascii=False) + "\n")
            proc.stdin.flush()

        def receive():
            line = proc.stdout.readline()
            if not line:
                raise RuntimeError("App server closed before completing the turn")
            events.write(line)
            events.flush()
            return json.loads(line)

        def request(identifier, method, params):
            send({"id": identifier, "method": method, "params": params})
            while True:
                item = receive()
                if item.get("id") == identifier:
                    if "error" in item:
                        raise RuntimeError(json.dumps(item["error"]))
                    return item["result"]

        try:
            request(1, "initialize", {"clientInfo": {"name": "isolated-historical-replay", "version": "1.0.0"}, "capabilities": {"experimentalApi": True}})
            send({"method": "initialized"})
            common = {"model": SETTINGS[number][0], "cwd": "/work", "approvalPolicy": "never", "sandbox": "read-only", "serviceTier": "default", "personality": "friendly"}
            if seed_history:
                prompt_text = prompt.read_text()
                marker = "## Current user request\n\n"
                assert marker in prompt_text
                prefix, final_request = prompt_text.rsplit(marker, 1)
                prefix += marker
                assert (prefix + final_request).encode() == prompt.read_bytes()
                history = [{"type": "message", "role": "user", "content": [{"type": "input_text", "text": prefix}]}]
                started = request(2, "thread/resume", {**common, "threadId": str(uuid.uuid4()), "history": history})
                turn_input = [{"type": "text", "text": final_request}]
                meta["transport"] = "prepared prompt prefix imported as user history; exact final request in current user turn; concatenated text matches prompt"
                meta["transport_note"] = "Experimental local app-server history import avoids the client per-turn text cap without truncating or adding task content."
            else:
                started = request(2, "thread/start", {**common, "ephemeral": False})
                turn_input = [{"type": "text", "text": part} for part in blocks]
            thread_id = started["thread"]["id"]
            meta["resolved_thread_model"] = started.get("model")
            meta["resolved_thread_reasoning_effort"] = started.get("reasoningEffort")
            request(3, "turn/start", {"threadId": thread_id, "model": SETTINGS[number][0], "effort": SETTINGS[number][1], "summary": "auto", "input": turn_input})
            meta["status"] = "running"
            (dest / "run_metadata.json").write_text(json.dumps(meta, indent=2) + "\n")
            while True:
                item = receive()
                method = item.get("method")
                params = item.get("params", {})
                if method == "item/completed":
                    content = params.get("item", {})
                    if content.get("type") == "agentMessage":
                        messages.append({"phase": content.get("phase"), "text": content.get("text", "")})
                        (dest / "assistant_messages.json").write_text(json.dumps(messages, indent=2) + "\n")
                if method == "turn/completed":
                    turn = params.get("turn", {})
                    meta["turn_status"] = turn.get("status")
                    if turn.get("error"):
                        meta["turn_error"] = turn["error"]
                    finals = [m["text"] for m in messages if m.get("phase") == "final"]
                    content = finals[-1] if finals else (messages[-1]["text"] if messages else "")
                    if content:
                        answer.write_text(content + ("" if content.endswith("\n") else "\n"))
                    exit_code = 0 if turn.get("status") == "completed" and content else 1
                    break
        except Exception as exc:
            meta["failure"] = str(exc)[:3000]
        finally:
            proc.stdin.close()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.terminate()
                proc.wait(timeout=10)
    meta.update(status="completed" if exit_code == 0 else "failed", finished_unix=time.time(), returncode=exit_code)
    if answer.exists():
        meta.update(response_bytes=answer.stat().st_size, response_sha256=hashlib.sha256(answer.read_bytes()).hexdigest())
    (dest / "run_metadata.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(json.dumps({k: meta[k] for k in ["case", "status", "returncode"]}))
    return exit_code


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["preflight", "run", "rpc", "history"])
    parser.add_argument("case", type=int, choices=[1, 2, 3])
    args = parser.parse_args()
    if args.action == "preflight":
        raise SystemExit(0 if preflight(args.case) else 1)
    if args.action == "rpc":
        raise SystemExit(run_rpc(args.case))
    if args.action == "history":
        raise SystemExit(run_rpc(args.case, seed_history=True))
    raise SystemExit(run(args.case))
