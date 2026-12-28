"""Freeze two chronological cases and the one-example training boundary."""
from pathlib import Path
import hashlib
import json
import subprocess
import shutil
import time

import run_theoretical_baselines as common
import run_case1_context_replay as h

ROOT = common.BASE / "reporting_transfer_20261026_01"
PRE = Path("/home/amir/.codex/sessions/2026/10/04/rollout-2026-10-04T14-56-38-01a0f2b3-21e8-7f61-93d4-83aa424c3f9d_01a106fc-e242-7fc3-af5a-f7c4f9d75b03.jsonl.zst")
TARGET = Path("/home/amir/.codex/sessions/2026/10/04/rollout-2026-10-04T15-42-26-01a0f2b3-21e8-7f61-93d4-83aa424c3f9d_01a10726-d1ac-7852-a0fc-e8adb21d7c98.jsonl.zst")
SECOND = common.BASE / "reporting_single_thread_20261026_01"


def prepare():
    ROOT.mkdir(exist_ok=False)
    first = ROOT / "case1"
    second = ROOT / "case2"
    first.mkdir(); second.mkdir()
    raw = subprocess.check_output(["zstd", "-dc", str(PRE)])
    lines = raw.splitlines(keepends=True)
    rows = [json.loads(x) for x in lines]
    target_lines = subprocess.check_output(["zstd", "-dc", str(TARGET)]).splitlines(keepends=True)
    target = [json.loads(x) for x in target_lines]
    cap = target[0]["payload"]["history_base"]["end_byte_offset"]
    history = []
    provenance = []
    last_compaction = None
    offset = 0
    for number, (line, record) in enumerate(zip(lines, rows), 1):
        if offset >= cap: break
        assert offset + len(line) <= cap
        source = {"path": str(PRE), "line": number, "timestamp": record.get("timestamp")}
        payload = record.get("payload", {})
        if record["type"] == "compacted":
            history = payload["replacement_history"][:]
            provenance = [{**source, "replacement_index": i} for i in range(len(history))]
            last_compaction = source
        elif record["type"] == "response_item" and last_compaction:
            history.append(payload); provenance.append(source)
        offset += len(line)
    assert offset == cap and last_compaction["line"] == 15
    for number, record in enumerate(target[:4], 1):
        if record["type"] == "response_item":
            history.append(record["payload"])
            provenance.append({"path": str(TARGET), "line": number})
    assert len(history) == 224
    packet = json.loads((common.BASE / "memory_candidates_v2_thirty_20261025_01/C27/packet.json").read_text())
    examples = {n: next(x for x in packet["messages"] if x["index"] == n) for n in [411, 412, 413]}
    request = target[4]["payload"]
    answer = target[11]["payload"]
    correction = target[18]["payload"]
    assert all(examples[n]["original_payload"] == obj for n, obj in [(411, request), (412, answer), (413, correction)])
    calls = {x["call_id"] for x in history if x["type"] in ["function_call", "custom_tool_call"]}
    outputs = {x["call_id"] for x in history if x["type"] in ["function_call_output", "custom_tool_call_output"]}
    assert calls == outputs
    assert not any(x["type"] == "response_item" and x["payload"]["type"] in ["function_call", "custom_tool_call"] for x in target[5:12])
    base = target[0]["payload"]["base_instructions"]
    base = base["text"] if isinstance(base, dict) else base
    (first / "base_instructions.txt").write_text(base)
    for name, obj in [("history_before_request.json", history), ("request.json", request), ("original_answer.json", answer), ("original_correction.json", correction)]:
        h.save(first / name, obj)
    for n, name in [(412, "original_response.md"), (413, "original_feedback.txt")]:
        (first / name).write_text(examples[n]["text"] + "\n")
    h.save(first / "history_recovery.json", {
        "case": "C27 M411 -> M412; correction M413 excluded from baseline and included only for learning",
        "request_timestamp": examples[411]["timestamp_utc"], "model": "gpt-6-astra", "reasoning_effort": "ultra",
        "history_items": len(history), "tool_call_output_pairs": len(calls),
        "original_duration_seconds": 61.532, "original_tool_calls": 0, "original_subagents": 0,
        "last_compaction": last_compaction, "history_source_map": provenance,
        "source_logs": [{"path": str(PRE), "sha256": h.sha(PRE), "cutoff_bytes": cap},
                        {"path": str(TARGET), "sha256": h.sha(TARGET), "history_cutoff_line": 4}],
        "history_sha256": h.sha(first / "history_before_request.json"),
        "limitations": ["Historical compacted state and earlier helpers retained as prior context.",
                        "Current immutable model revision and generated tool context may differ.",
                        "No live project filesystem is supplied; original target used no tools."]})
    for name in ["history_before_request.json", "request.json", "base_instructions.txt", "history_recovery.json", "observation_plan.json", "original_response.md", "original_feedback.txt"]:
        shutil.copyfile(SECOND / name, second / name)
        assert h.sha(SECOND / name) == h.sha(second / name)
    h.save(ROOT / "protocol.json", {
        "frozen_unix": time.time(),
        "case1": "Chronologically earlier: October 4, C27 M411 -> M412, correction M413.",
        "case2": "Chronologically later: October 5, C29 M9 -> M10, correction M11.",
        "case1_checks": ["Explicit label condition or honest identification of its unavailable component.",
                         "Compression error and retained-storage inequalities with defined dependencies, separating proved bounds from new objectives.",
                         "Respond to goal confirmation without pretending the requested new joint theorem is proved."],
        "case2_checks": json.loads((SECOND / "observation_plan.json").read_text())["check"],
        "existing_case2_baseline": {"path": str(SECOND), "response_sha256": h.sha(SECOND / "response.md")},
        "creator_access": "Only case1 native pre-request history, exact request, original answer, and immediate correction; neutral creation instructions. No case2, grader criteria, replay outcomes, repository, parent chat or other agents.",
        "creator_web": "disabled; local computation only within namespace",
        "lesson_rule": "One generated lesson; freeze exact bytes and hash before both treatment runs; no edits or retries based on either outcome.",
        "conditions": ["case1_baseline", "case2_baseline_existing", "case1_skill", "case2_skill"],
        "evaluation_rule": "Single-thread isolated runs; same original settings and context within each pair; only frozen lesson added to treatment. Report per-case recurrence and correction, plus inaccuracies and unsupported claims.",
        "stopping_rule": "Three new evaluation draws plus one isolated creator; preserve failures; no outcome-selected retries.",
    })
    for directory in [first, second]:
        h.save(directory / "frozen_manifest.json", {p.name: h.sha(p) for p in directory.iterdir() if p.is_file()})
    print(json.dumps({"prepared": True, "first_history_items": len(history), "second_baseline_reused": True}), flush=True)


if __name__ == "__main__":
    prepare()
