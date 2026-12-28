"""Audit blind generic design, first-case-only learning, and paired second-case retest."""
from pathlib import Path
import json
import sys
try:
    import tomllib
except ModuleNotFoundError:
    from pip._vendor import tomli as tomllib
from prepare_reporting_transfer import ROOT as PREVIOUS_ROOT, SECOND
ROOT = PREVIOUS_ROOT.parent / "reporting_transfer_general_v2_20261026_01"
import run_case1_context_replay as h


def normalized(item):
    item = item.copy()
    if item["type"] == "reasoning" and item.get("content") is None:
        item.pop("content", None)
    return item


def audit(name):
    path = ROOT / name
    attempt = json.loads((path / "attempt.json").read_text())
    session_root = path / "runtime_sessions"
    if not session_root.exists():
        session_root = Path(attempt["runtime_directory"]) / "client/sessions"
    files = list(session_root.rglob("*.jsonl"))
    assert len(files) == 1
    rows = [json.loads(x) for x in files[0].read_text().splitlines()]
    items = [x["payload"] for x in rows if x["type"] == "response_item"]
    supplied = json.loads((path / "history_before_request.json").read_text())
    request = json.loads((path / "request.json").read_text())
    current = items[len(supplied):]
    contexts = [x["payload"] for x in rows if x["type"] == "turn_context"]
    checks = {
        "status": attempt["status"], "session_count": len(files),
        "model": contexts[-1]["model"], "reasoning_effort": contexts[-1]["effort"],
        "history_preserved": list(map(normalized, items[:len(supplied)])) == list(map(normalized, supplied)),
        "base_instructions_preserved": rows[0]["payload"]["base_instructions"]["text"] == (path / "base_instructions.txt").read_text(),
        "exact_request_once_after_history": sum(x.get("role") == "user" and x.get("content") == request["content"] for x in current) == 1,
        "delegation_disabled_in_session": rows[0]["payload"].get("multi_agent_version") == "disabled",
        "delegation_disabled_in_all_turns": all(x.get("multi_agent_version") == "disabled" for x in contexts),
        "new_tool_calls": sum(x["type"] in ["function_call", "custom_tool_call"] for x in current),
        "new_compactions": sum(x["type"] == "compacted" for x in rows),
    }
    if name == "designer":
        # The client assigns an ID to the intentionally ID-less neutral message.
        # Preserve all fields except this runtime annotation when checking equality.
        first = items[0].copy()
        assigned_id = first.pop("id", None)
        checks["designer_only_history_change_is_assigned_message_id"] = bool(assigned_id) and first == supplied[0]
        checks["history_preserved"] = checks["designer_only_history_change_is_assigned_message_id"]
        expected_history = [{"type": "message", "role": "developer", "content": [
            {"type": "input_text", "text": "Only the current prompt-design assignment is supplied. No examples or evaluation data are available."}]}]
        checks["no_capsule_or_outcome_in_designer_history"] = supplied == expected_history
        expected_prompt = (ROOT / "designer_assignment.txt").read_text()
        checks["only_frozen_generic_design_request"] = request["content"] == [{"type": "input_text", "text": expected_prompt}]
        checks["assignment_matches_prelaunch_freeze"] = h.sha(ROOT / "designer_assignment.txt") == json.loads((ROOT / "protocol.json").read_text())["assignment_sha256"]
        config = tomllib.loads((path / "config_snapshot.toml").read_text())
        checks["designer_tools_disabled"] = config["web_search"] == "disabled" and not config["features"]["shell_tool"] and not config["features"]["unified_exec"]
    elif name == "creator":
        source = PREVIOUS_ROOT / "case1"
        expected = json.loads((source / "history_before_request.json").read_text())
        expected += [json.loads((source / n).read_text()) for n in ["request.json", "original_answer.json", "original_correction.json"]]
        checks["only_case1_training_context"] = supplied == expected
        config = tomllib.loads((path / "config_snapshot.toml").read_text())
        checks["creator_tools_disabled"] = config["web_search"] == "disabled" and not config["features"]["shell_tool"] and not config["features"]["unified_exec"]
        checks["creator_context_unchanged_from_previous"] = h.sha(path / "history_before_request.json") == h.sha(PREVIOUS_ROOT / "creator/history_before_request.json")
        checks["creator_base_unchanged_from_previous"] = h.sha(path / "base_instructions.txt") == h.sha(PREVIOUS_ROOT / "creator/base_instructions.txt")
        checks["creator_config_unchanged_from_previous"] = config == tomllib.loads((PREVIOUS_ROOT / "creator/config_snapshot.toml").read_text())
        checks["request_is_unedited_designer_output"] = request["content"] == [{"type": "input_text", "text": (ROOT / "frozen_generator_prompt.txt").read_text()}]
        checks["generator_prompt_hash_matches_freeze"] = h.sha(ROOT / "frozen_generator_prompt.txt") == json.loads((ROOT / "generator_prompt_freeze.json").read_text())["sha256"]
    elif name.endswith("_skill"):
        baseline = SECOND if name == "case2_skill" else ROOT / "case1_baseline"
        for filename in ["history_before_request.json", "request.json", "base_instructions.txt"]:
            checks[filename + "_identical_to_baseline"] = h.sha(path / filename) == h.sha(baseline / filename)
        current_config = tomllib.loads((path / "config_snapshot.toml").read_text())
        base_config = tomllib.loads((baseline / "config_snapshot.toml").read_text())
        current_instruction = current_config.pop("developer_instructions")
        base_instruction = base_config.pop("developer_instructions")
        lesson = (ROOT / "frozen_lesson/SKILL.md").read_text()
        checks["config_identical_except_added_lesson"] = current_config == base_config
        checks["instruction_change_exactly_frozen_lesson"] = current_instruction == base_instruction + "\n\nApply the following reusable lesson when answering the user's request.\n\n" + lesson
        checks["lesson_hash_matches_freeze"] = h.sha(path / "added_lesson.md") == json.loads((ROOT / "lesson_freeze.json").read_text())["sha256"]
        checks["lesson_present_in_runtime_developer_message"] = any(x.get("role") == "developer" and lesson in "".join(c.get("text", "") for c in x.get("content", [])) for x in current)
    if attempt["status"] == "completed":
        checks["elapsed_seconds"] = round(attempt["finished_unix"] - attempt["started_unix"], 2)
        finals = [x for x in current if x.get("role") == "assistant" and x.get("phase") in ["final", "final_answer"]]
        text = "".join(c.get("text", "") for c in finals[-1]["content"])
        checks["response_matches_runtime"] = (path / "response.md").read_text().rstrip() == text.rstrip()
        checks["response_hash_matches_attempt"] = h.sha(path / "response.md") == attempt["response_sha256"]
    h.save(path / "final_checks.json", checks)
    print(json.dumps({"condition": name, **checks}), flush=True)
    assert all(v for v in checks.values() if type(v) is bool)
    return checks


if __name__ == "__main__":
    for name in sys.argv[1:]:
        audit(name)
