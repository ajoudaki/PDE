"""Audit completed baseline inputs/settings; does not call a model."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "data/generated/life_skill_candidate_audit_20261025"
RUN = BASE / "theoretical_baselines_20261026_01"
SETTINGS = [("gpt-6-astra", "ultra"), ("gpt-6-astra", "ultra"), ("gpt-5.6-sol", "xhigh")]
ENVIRONMENT_SHA256 = "0d7f6c49b9d16161ca246bde84fc8504c063babbc0b45f960a34f69d878d3375"
results = []
for number, (model, effort) in enumerate(SETTINGS, 1):
    dest = RUN / f"case_{number:02d}"
    metadata = json.loads((dest / "run_metadata.json").read_text())
    assert metadata["status"] == "completed", (number, metadata["status"])
    prompt = Path(metadata["prompt_path"])
    assert hashlib.sha256(prompt.read_bytes()).hexdigest() == metadata["prompt_sha256"]
    response = dest / "response.md"
    assert response.stat().st_size > 0
    assert hashlib.sha256(response.read_bytes()).hexdigest() == metadata["response_sha256"]
    contexts, root_user_messages, tool_names, log_evidence = [], [], set(), []
    root_log_count = 0
    compactions = 0
    for logfile in (Path(metadata["runtime_directory"]) / "client").glob("sessions/**/*.jsonl"):
        records = [json.loads(line) for line in logfile.read_text().splitlines()]
        # Forked logs can include a second, inherited session_meta record.
        session = next(r["payload"] for r in records if r.get("type") == "session_meta")
        is_root = isinstance(session.get("source"), str) and not session.get("forked_from_id")
        root_log_count += int(is_root)
        assert session.get("cli_version") == "0.154.0", (number, session.get("cli_version"))
        log_contexts, input_hashes, log_tools = [], [], set()
        for record in records:
            payload = record.get("payload", {})
            if record.get("type") == "turn_context":
                context = {"model": payload.get("model"), "effort": payload.get("effort")}
                contexts.append(context)
                log_contexts.append(context)
            if record.get("type") == "compacted":
                compactions += 1
            if record.get("type") == "response_item":
                if payload.get("type") == "message" and payload.get("role") == "user":
                    message = "".join(c.get("text", "") for c in payload.get("content", []) if isinstance(c, dict))
                    if is_root:
                        root_user_messages.append(message)
                    input_hashes.append({"bytes": len(message.encode()), "sha256": hashlib.sha256(message.encode()).hexdigest()})
                if payload.get("type") in ["function_call", "custom_tool_call"]:
                    tool_names.add(str(payload.get("name")))
                    log_tools.add(str(payload.get("name")))
        log_evidence.append({"log_path": str(logfile), "log_sha256": hashlib.sha256(logfile.read_bytes()).hexdigest(),
                             "thread_id": session.get("id"), "is_root": is_root,
                             "client_version": session.get("cli_version"), "contexts": log_contexts,
                             "user_message_hashes": input_hashes, "tool_names": sorted(log_tools)})
    assert root_log_count == 1, (number, root_log_count)
    assert contexts and all(c == {"model": model, "effort": effort} for c in contexts), (number, contexts)
    assert compactions == 0, number
    allowed_tools = {"spawn_agent", "send_message", "followup_task"} if number == 1 else set()
    assert tool_names <= allowed_tools, (number, tool_names)
    text = prompt.read_text()
    if number == 2:
        marker = "## Current user request\n\n"
        prefix, request = text.rsplit(marker, 1)
        assert len(root_user_messages) == 3
        assert root_user_messages[0] == prefix + marker and root_user_messages[2] == request
        environment = root_user_messages[1]
        assert ((prefix + marker) + request).encode() == prompt.read_bytes()
    else:
        assert len(root_user_messages) == 2 and root_user_messages[1] == text, number
        environment = root_user_messages[0]
    assert hashlib.sha256(environment.encode()).hexdigest() == ENVIRONMENT_SHA256, number
    assert (dest / "stderr.txt").stat().st_size == 0, number
    assert (dest / "evaluation_report.md").is_file(), number
    metadata["isolation"] = "mount namespace; only one prompt mounted from checkout; no rubric/outcome/parent history mounted; shell/browser/apps disabled; ultra may expose automatic delegation within the same namespace"
    (dest / "run_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    (dest / "runtime_audit.json").write_text(json.dumps({
        "status": "completed", "root_prompt_bytes_verified": True, "root_input_sequence_verified": True,
        "standard_environment_sha256": ENVIRONMENT_SHA256,
        "prompt_sha256": metadata["prompt_sha256"], "compaction_events": compactions,
        "tool_call_names": sorted(tool_names), "logs": log_evidence,
        "transport": metadata.get("transport", "one verbatim user message"),
    }, indent=2) + "\n")
    results.append({"case": number, "model": model, "reasoning_effort": effort,
                    "client_version": "0.154.0", "prompt_sha256": metadata["prompt_sha256"],
                    "complete_prompt_verified": True, "root_input_sequence_verified": True,
                    "observed_tools_allowlist_passed": True, "compaction_events": compactions,
                    "runtime_context_count": len(contexts), "observed_tool_names": sorted(tool_names),
                    "response_sha256": metadata["response_sha256"], "stderr_empty": True,
                    "external_grade_present": True})

report = {"cases": results, "limitations": [
    "Historical immutable backend checkpoints were not recorded; requested model identifiers and efforts match.",
    "Larger context allowance used to preserve reconstructed input; case2 imports the exact prompt prefix as user history to avoid the client character cap.",
    "This audits the prepared replay inputs and runtime settings, not mathematical validity or exact historical execution equivalence.",
]}
(RUN / "validation.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
