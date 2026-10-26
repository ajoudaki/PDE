"""Audit the three finalized network replays without calling a model.

Only hashes, settings, message structure, and tool-use metadata are emitted.
Run after all three cases and their external evaluation reports are complete.
"""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "data/generated/life_skill_candidate_audit_20261025"
RUN = BASE / "theoretical_baselines_network_20261026_01"
INPUTS = BASE / "theoretical_replays_20261026_01/inputs"
SETTINGS = [("gpt-6-astra", "ultra"), ("gpt-6-astra", "ultra"), ("gpt-5.6-sol", "xhigh")]
CLIENT_VERSION = "0.154.0"
ENVIRONMENT_SHA256 = "0d7f6c49b9d16161ca246bde84fc8504c063babbc0b45f960a34f69d878d3375"
# Explicit normal web/delegation names; other names are reported as violations.
ALLOWED_TOOLS = {
    "spawn_agent", "send_message", "followup_task", "wait_agent", "list_agents",
    "interrupt_agent", "wait", "close_agent", "resume_agent", "web.run", "web__run",
}
# Reviewed direct `text(await tools.web__run(...));` source, including its newline.
# Do not broadly allow exec: additional wrappers require their own source review.
KNOWN_WEB_WRAPPERS = {
    "2b5bd1ad7e48f3dd500d7f94a9218017b4dd0f0ead8bbeade8555d4fd1521edf": 175,
    "c8ce4082b4211cf192a490ea8663028cdd8e55cd3860b16e3b8d1b115eab3a4f": 129,
}
# Reviewed pure JavaScript arithmetic: two finite numeric loops, no nested tools,
# filesystem or network access. Preserve the exact source identity for the audit.
KNOWN_LOCAL_CALCULATIONS = {
    "c1200415a977b85ddf93ff023c84b84c010203434e564b98c92ffa04051e63b7": 673,
}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def config_settings(data):
    """Read only relevant top-level scalars from the generated runtime config."""
    selected = {}
    for line in data.decode().splitlines():
        line = line.strip()
        if line.startswith("["):
            break
        key, separator, value = line.partition("=")
        if separator and key.strip() in {"model", "model_reasoning_effort", "web_search"}:
            selected[key.strip()] = json.loads(value.strip())
    return selected


def normalized_tool(name):
    for prefix in ("functions.", "collaboration."):
        if name.startswith(prefix):
            return name[len(prefix):]
    return name


def wrapper_evidence(payload, output):
    source = payload.get("input", "")
    source_bytes = source.encode()
    digest = sha256(source_bytes)
    nested = re.findall(r"\btools\.([A-Za-z_$][\w$]*)\s*\(", source)
    if isinstance(output, str):
        texts = [output]
    elif isinstance(output, list):
        texts = [block.get("text", "") for block in output if isinstance(block, dict)]
    else:
        texts = []
    output_text = "\n".join(texts)
    completed = bool(texts) and texts[0].splitlines()[:1] == ["Script completed"]
    references = set(re.findall(r"turn\d+(?:search|view|fetch)\d+", output_text))
    is_web = KNOWN_WEB_WRAPPERS.get(digest) == len(source_bytes) and nested == ["web__run"]
    is_local = KNOWN_LOCAL_CALCULATIONS.get(digest) == len(source_bytes) and not nested
    return {"call_id": payload.get("call_id"), "source_bytes": len(source_bytes),
            "source_sha256": digest, "nested_tool_names": nested,
            "recognized_source": is_web or is_local,
            "execution_kind": "web" if is_web else "local_arithmetic" if is_local else "unreviewed",
            "output_present": output is not None, "output_text_bytes": len(output_text.encode()),
            "output_text_sha256": sha256(output_text.encode()), "script_completed": completed,
            "source_reference_count": len(references),
            "successful_source_result_metadata": completed and bool(references)}


def audit_case(number, model, effort, metadata):
    dest = RUN / f"case_{number:02d}"
    errors = []

    def check(condition, message):
        if not condition:
            errors.append(message)

    prompt_path = INPUTS / f"case_{number:02d}/prompt.md"
    check(Path(metadata["prompt_path"]).resolve() == prompt_path.resolve(), "Unexpected prompt path")
    prompt = prompt_path.read_bytes()
    response = (dest / "response.md").read_bytes()
    check(sha256(prompt) == metadata["prompt_sha256"], "Prompt hash mismatch")
    check(bool(response) and sha256(response) == metadata["response_sha256"], "Response empty or hash mismatch")
    check(len(response) == metadata["response_bytes"], "Response byte count mismatch")
    check(metadata.get("returncode") == 0, "Nonzero or missing return code")
    check((metadata.get("model"), metadata.get("reasoning_effort"), metadata.get("client_version"))
          == (model, effort, CLIENT_VERSION), "Run metadata settings mismatch")
    client = Path(metadata["runtime_directory"]) / "client"
    config = (client / "config.toml").read_bytes()
    settings = config_settings(config)
    check(settings == {"model": model, "model_reasoning_effort": effort, "web_search": "live"},
          "Runtime model, effort, or live-web configuration mismatch")
    contexts, root_contexts, root_messages, logs = [], [], [], []
    tool_names, native_web, wrappers = set(), Counter(), {}
    root_logs = compactions = 0
    for logfile in sorted(client.glob("sessions/**/*.jsonl")):
        data = logfile.read_bytes()
        records = [json.loads(line) for line in data.splitlines() if line.strip()]
        outputs = {r["payload"].get("call_id"): r["payload"].get("output") for r in records
                   if r.get("type") == "response_item" and r.get("payload", {}).get("type") == "custom_tool_call_output"}
        # A fork can contain inherited session metadata; only its first record identifies it.
        session = next(r["payload"] for r in records if r.get("type") == "session_meta")
        is_root = isinstance(session.get("source"), str) and not session.get("forked_from_id")
        root_logs += int(is_root)
        check(session.get("cli_version") == CLIENT_VERSION, "Unexpected client version: " + str(logfile))
        log_contexts, input_hashes, log_tools, log_web, log_wrappers = [], [], set(), Counter(), []
        for record in records:
            payload = record.get("payload", {})
            if record.get("type") == "turn_context":
                context = {"model": payload.get("model"), "effort": payload.get("effort")}
                contexts.append(context)
                log_contexts.append(context)
                if is_root:
                    root_contexts.append(context)
            if record.get("type") == "compacted":
                compactions += 1
            if record.get("type") != "response_item":
                continue
            kind = payload.get("type")
            if kind == "message" and payload.get("role") == "user":
                message = "".join(c.get("text", "") for c in payload.get("content", []) if isinstance(c, dict)).encode()
                if is_root:
                    root_messages.append(message)
                input_hashes.append({"bytes": len(message), "sha256": sha256(message)})
            if kind in {"function_call", "custom_tool_call"}:
                name = str(payload.get("name"))
                tool_names.add(name)
                log_tools.add(name)
                if normalized_tool(name) == "exec":
                    wrapper = wrapper_evidence(payload, outputs.get(payload.get("call_id")))
                    log_wrappers.append(wrapper)
                    wrappers[payload.get("call_id")] = wrapper
                    check(wrapper["recognized_source"], "Unreviewed exec source: " + wrapper["source_sha256"])
                    check(wrapper["script_completed"], "Exec did not complete: " + str(payload.get("call_id")))
                    if wrapper["execution_kind"] == "web":
                        check(wrapper["successful_source_result_metadata"],
                              "Exec lacks successful source result metadata: " + str(payload.get("call_id")))
            if kind == "web_search_call":
                action = payload.get("action") or {}
                signature = (str(payload.get("status")), str(action.get("type")))
                log_web[signature] += 1
                native_web[signature] += 1
        logs.append({"log_path": str(logfile), "log_sha256": sha256(data), "thread_id": session.get("id"),
                     "is_root": is_root, "client_version": session.get("cli_version"), "contexts": log_contexts,
                     "user_message_hashes": input_hashes, "tool_names": sorted(log_tools),
                     "native_web_search_calls": web_summary(log_web), "exec_wrappers": log_wrappers})
    check(root_logs == 1, "Expected exactly one root log")
    check(bool(root_contexts) and all(c == {"model": model, "effort": effort} for c in root_contexts),
          "Actual root model or reasoning effort mismatch")
    check(compactions == 0, "Compaction detected")
    reviewed_exec = bool(wrappers) and all(w["recognized_source"] for w in wrappers.values())
    unexpected = sorted(name for name in tool_names if normalized_tool(name) not in ALLOWED_TOOLS
                        and not (normalized_tool(name) == "exec" and reviewed_exec))
    check(not unexpected, "Unexpected tool access: " + ", ".join(unexpected))
    if number == 2:
        prefix, marker, request = prompt.rpartition(b"## Current user request\n\n")
        sequence_ok = bool(marker) and len(root_messages) == 3 and root_messages[0] == prefix + marker and root_messages[2] == request
        environment = root_messages[1] if len(root_messages) == 3 else b""
    else:
        sequence_ok = len(root_messages) == 2 and root_messages[1] == prompt
        environment = root_messages[0] if len(root_messages) == 2 else b""
    check(sequence_ok, "Root input sequence does not reconstruct exact prompt bytes")
    check(sha256(environment) == ENVIRONMENT_SHA256, "Standard environment hash mismatch")
    stderr_empty = (dest / "stderr.txt").stat().st_size == 0
    check(stderr_empty, "Nonempty stderr; inspect separately")
    return {"case": number, "status": "passed" if not errors else "failed", "errors": errors,
            "model": model, "reasoning_effort": effort, "client_version": CLIENT_VERSION,
            "runtime_config": settings, "runtime_config_sha256": sha256(config),
            "prompt_bytes": len(prompt), "prompt_sha256": sha256(prompt),
            "response_bytes": len(response), "response_sha256": sha256(response),
            "root_input_sequence_verified": sequence_ok, "standard_environment_sha256": sha256(environment),
            "compaction_events": compactions, "runtime_context_count": len(contexts), "root_contexts": root_contexts,
            "tool_call_names": sorted(tool_names), "unexpected_tool_names": unexpected,
            "native_web_search_calls": web_summary(native_web), "exec_wrappers": list(wrappers.values()),
            "stderr_empty": stderr_empty,
            "external_grade_present": True, "logs": logs,
            "transport": metadata.get("transport", "one verbatim user message")}


def web_summary(counts):
    return [{"status": status, "action_type": action, "count": count}
            for (status, action), count in sorted(counts.items())]


def main():
    metadata = []
    for number in range(1, 4):
        dest = RUN / f"case_{number:02d}"
        item = json.loads((dest / "run_metadata.json").read_text())
        report = dest / "evaluation_report.md"
        if item.get("status") != "completed" or not report.is_file() or not report.stat().st_size:
            raise SystemExit(f"Not finalized: case_{number:02d}; no audit outputs written")
        metadata.append(item)
    results = []
    for number, ((model, effort), item) in enumerate(zip(SETTINGS, metadata), 1):
        result = audit_case(number, model, effort, item)
        (RUN / f"case_{number:02d}/runtime_audit.json").write_text(json.dumps(result, indent=2) + "\n")
        results.append({key: value for key, value in result.items() if key != "logs"})
    report = {"status": "passed" if all(r["status"] == "passed" for r in results) else "failed",
              "cases": results, "limitations": [
                  "Historical immutable backend checkpoints were not recorded; model identifiers and efforts are checked.",
                  "Case 2 imports the exact prompt prefix as user history to avoid the client character cap.",
                  "Live web configuration does not establish that a model used web retrieval; observed calls are recorded separately.",
                  "This is a mechanical input/runtime audit, not a mathematical assessment or proof of historical equivalence."]}
    (RUN / "validation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
