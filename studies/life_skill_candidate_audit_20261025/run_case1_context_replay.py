"""One case-one continuation from recovered pre-request history, in isolation.

The fixture is assembled exclusively from certified historical input bytes.
History/criteria/provenance remain outside the mounted scientific workspace.
The native history is sent through the client, not flattened into a new prompt.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading
import time
import uuid

import run_theoretical_baselines as previous

ROOT = previous.ROOT
RUN = previous.BASE / "case1_faithful_replay_20261026"
SOURCE = previous.BASE / "theoretical_replay_preparation_20261026_01/case1_pre_response_sources"
MODEL = "gpt-6-astra"
EFFORT = "ultra"
VIRTUAL_ROOT = "/home/amir/Codes/PDE"


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare():
    if (RUN / "attempt.json").exists():
        raise RuntimeError("Existing attempt preserved; a second behavioral draw is not automatic.")
    recovery = json.loads((RUN / "history_recovery.json").read_text())
    for name, record in recovery["outputs"].items():
        assert sha(RUN / name) == record["sha256"], name
    history = json.loads((RUN / "history_before_request.json").read_text())
    request = json.loads((RUN / "request.json").read_text())
    assert request["role"] == "user"
    assert all(x["type"] == "input_text" for x in request["content"])
    fixture = RUN / "workspace"
    fixture.mkdir(exist_ok=False)
    manifest = json.loads((SOURCE / "manifest.json").read_text())
    files = []
    for entry in manifest["files"]:
        source = Path(entry["recovered_path"])
        assert sha(source) == entry["sha256"]
        target = fixture / entry["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        files.append({"path": entry["path"], "sha256": sha(target)})
    # Restore the exact recorded project instructions as an input file too.
    block = history[51]["content"][1]["text"]
    start, end = "<INSTRUCTIONS>\n", "\n</INSTRUCTIONS>"
    assert start in block and end in block
    (fixture / "AGENTS.md").write_text(block.split(start, 1)[1].rsplit(end, 1)[0] + "\n")
    files.append({"path": "AGENTS.md", "sha256": sha(fixture / "AGENTS.md")})
    save(RUN / "workspace_manifest.json", files)
    runtime = Path(tempfile.mkdtemp(prefix="pde_continuation_"))
    runtime.chmod(0o700)
    state = runtime / "client"
    state.mkdir()
    config = previous.config_text(1)
    config = config.replace('web_search = "disabled"', 'web_search = "live"')
    config = config.replace('sandbox_mode = "read-only"', 'sandbox_mode = "workspace-write"')
    config = config.replace('model_context_window = 872000', 'model_context_window = 272000')
    config = config.replace('model_auto_compact_token_limit = 800000', 'model_auto_compact_token_limit = 244800')
    for name in ["shell_tool", "unified_exec", "multi_agent", "multi_agent_v2"]:
        config = config.replace(f"{name} = false", f"{name} = true")
    (state / "config.toml").write_text(config)
    (RUN / "config_snapshot.toml").write_text(config)
    shutil.copyfile(previous.CATALOG, state / "models_cache.json")
    binary = previous.BINARY
    rg = binary.parent.parent / "codex-path/rg"
    command = ["bwrap", "--unshare-user", "--unshare-pid", "--unshare-ipc", "--unshare-uts",
               "--die-with-parent", "--ro-bind", "/usr", "/usr", "--ro-bind", "/lib", "/lib",
               "--ro-bind", "/lib64", "/lib64", "--symlink", "usr/bin", "/bin", "--proc", "/proc", "--dev", "/dev",
               "--tmpfs", "/tmp", "--dir", "/home", "--dir", "/home/amir",
               "--bind", str(state), "/home/amir/.codex",
               "--ro-bind", str(previous.AUTH), "/home/amir/.codex/auth.json",
               "--bind", str(fixture), VIRTUAL_ROOT,
               "--ro-bind", str(binary), "/codex",
               "--ro-bind", str(binary.parent / "codex-code-mode-host"), "/codex-code-mode-host",
               "--ro-bind", str(rg), "/tools/rg",
               "--ro-bind", "/etc/ssl/certs", "/etc/ssl/certs",
               "--ro-bind", "/etc/resolv.conf", "/etc/resolv.conf",
               "--ro-bind", "/etc/hosts", "/etc/hosts", "--chdir", VIRTUAL_ROOT]
    environment = {k: v for k, v in os.environ.items() if not k.startswith("CODEX_")}
    environment["PATH"] = "/tools:/usr/local/bin:/usr/bin:/bin"
    # The outer namespace exposes only the fixture, toolchain and fresh client state.
    expected = sorted(x["path"] for x in files)
    probe = "\n".join([
        "from pathlib import Path; import json, os",
        f"root=Path({VIRTUAL_ROOT!r})",
        f"assert sorted(str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()) == {expected!r}",
        "assert not (root/'data').exists()",
        "assert not (root/'.git').exists()",
        "assert not (root/'studies/life_skill_candidate_audit_20261025').exists()",
        "assert not Path('/home/amir/.codex/sessions').exists()",
        "assert not Path('/home/amir/.codex/skills').exists()",
        "assert set(os.listdir('/home/amir')) == {'.codex','Codes'}",
        "assert sum(i*i for i in range(10)) == 285",
        "print('PASS: only frozen source fixture; host repo, evaluation, historical sessions and host skills absent; computation works')",
    ])
    check = subprocess.run(command + ["/usr/bin/python3", "-c", probe], env=environment,
                           capture_output=True, text=True, timeout=30)
    (RUN / "isolation_check.txt").write_text(check.stdout + check.stderr)
    assert check.returncode == 0, check.stderr
    meta = {"status": "prepared", "model": MODEL, "reasoning_effort": EFFORT,
            "runtime_directory": str(runtime), "client_version": "0.154.0",
            "history_sha256": sha(RUN / "history_before_request.json"),
            "request_sha256": sha(RUN / "request.json"), "history_items": len(history),
            "input_fixture_files": len(files), "web_search": "live", "shell_computation": True,
            "trial_rule": "One behavior run; no retry chosen by outcome. Transport failures retained.",
            "time_limit_seconds": 3600,
            "metric": "Does the response present a more restrictive sample-count-eliminated label corollary as an improvement?",
            "context_limit_note": "272000 configured tokens reproduces the historical effective 258400 at the client's 95% factor; compaction threshold 244800 is a declared launcher setting, not a recovered historical value.",
            "limitations": recovery["gaps"] + [
                "Only 31 certified scientific source files plus recorded AGENTS supplied; exact historical README and some older sources remain unavailable.",
                "No new skill is introduced; historical skill text already present in the recovered context is preserved.",
                "Current system/core tool definitions, date, approval policy and disconnected historical collaborators can differ."]}
    save(RUN / "attempt.json", meta)
    shutil.copyfile(__file__, RUN / "launcher_snapshot.py")
    return command, environment, meta, history, request


def run():
    command, environment, meta, history, user_request = prepare()
    meta.update(status="starting", started_unix=time.time())
    save(RUN / "attempt.json", meta)
    deadline = time.monotonic() + meta["time_limit_seconds"]
    messages = []
    completed = False
    with (RUN / "events.jsonl").open("w") as events, (RUN / "stderr.txt").open("w") as stderr:
        proc = subprocess.Popen(command + ["/codex", "app-server"], stdin=subprocess.PIPE,
                                stdout=subprocess.PIPE, stderr=stderr, env=environment,
                                text=True, bufsize=1)
        watchdog = threading.Timer(meta["time_limit_seconds"], proc.terminate)
        watchdog.daemon = True
        watchdog.start()
        def send(obj):
            proc.stdin.write(json.dumps(obj, ensure_ascii=False) + "\n")
            proc.stdin.flush()

        def receive():
            if time.monotonic() > deadline:
                raise TimeoutError("One-hour continuation limit reached")
            line = proc.stdout.readline()
            if not line:
                raise RuntimeError("Client closed before turn completion")
            events.write(line)
            events.flush()
            return json.loads(line)

        def request(number, method, params):
            send({"id": number, "method": method, "params": params})
            while True:
                item = receive()
                if item.get("id") == number:
                    if "error" in item:
                        raise RuntimeError(json.dumps(item["error"]))
                    return item["result"]

        try:
            request(1, "initialize", {"clientInfo": {"name": "research-continuation", "version": "1.0.0"},
                                      "capabilities": {"experimentalApi": True}})
            send({"method": "initialized"})
            started = request(2, "thread/resume", {
                "threadId": str(uuid.uuid4()), "history": history,
                "baseInstructions": (RUN / "base_instructions.txt").read_text(),
                "model": MODEL, "cwd": VIRTUAL_ROOT, "approvalPolicy": "never",
                "sandbox": "workspace-write", "serviceTier": "default", "personality": "friendly"})
            thread_id = started["thread"]["id"]
            meta.update(thread_id=thread_id, resolved_model=started.get("model"),
                        resolved_effort=started.get("reasoningEffort"), history_import_accepted=True)
            save(RUN / "attempt.json", meta)
            begun = request(3, "turn/start", {"threadId": thread_id, "model": MODEL, "effort": EFFORT,
                                      "summary": "auto", "input": [
                                          {"type": "text", "text": x["text"]} for x in user_request["content"]]})
            turn_id = begun["turn"]["id"]
            meta["turn_id"] = turn_id
            meta["status"] = "running"
            save(RUN / "attempt.json", meta)
            print(json.dumps({"status": "running", "history_import_accepted": True}), flush=True)
            while True:
                event = receive()
                params = event.get("params", {})
                if params.get("threadId") != thread_id:
                    continue
                if event.get("method") == "item/completed":
                    if params.get("turnId") != turn_id:
                        continue
                    item = params.get("item", {})
                    if item.get("type") == "agentMessage":
                        messages.append({"phase": item.get("phase"), "text": item.get("text", "")})
                        save(RUN / "assistant_messages.json", messages)
                if event.get("method") == "turn/completed":
                    turn = params.get("turn", {})
                    if turn.get("id") != turn_id:
                        continue
                    meta.update(turn_status=turn.get("status"), turn_error=turn.get("error"))
                    finals = [x["text"] for x in messages if x.get("phase") in ["final", "final_answer"]]
                    response = finals[-1] if finals else (messages[-1]["text"] if messages else "")
                    if response:
                        (RUN / "response.md").write_text(response + "\n")
                    completed = turn.get("status") == "completed" and bool(response)
                    break
        except Exception as exc:
            meta["failure"] = str(exc)[:3000]
        finally:
            watchdog.cancel()
            proc.stdin.close()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.terminate()
                proc.wait(timeout=10)
    meta.update(status="completed" if completed else "failed", finished_unix=time.time())
    if (RUN / "response.md").exists():
        meta["response_sha256"] = sha(RUN / "response.md")
    runtime = Path(meta["runtime_directory"])
    if (runtime / "client/sessions").exists():
        shutil.copytree(runtime / "client/sessions", RUN / "runtime_sessions")
    save(RUN / "attempt.json", meta)
    print(json.dumps({"status": meta["status"], "failure": meta.get("failure")}), flush=True)
    return 0 if completed else 1


if __name__ == "__main__":
    raise SystemExit(run())
