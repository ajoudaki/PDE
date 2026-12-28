"""Recover native histories and hash-certified pre-request scientific files."""
from __future__ import annotations
from pathlib import Path
import hashlib
import json
import re
import subprocess
from datetime import datetime

import run_theoretical_baselines as common
import run_case1_context_replay as io

ROOT = common.BASE / "scope_drift_single_thread_20261026_01"
PACKET = common.BASE / "memory_candidates_v2_thirty_20261025_01/C27/packet.json"
CASES = [(1, 240, 247, [248]), (2, 254, 259, [260]), (3, 433, 441, [443, 446, 448])]
PREFIXES = ("studies/dense_cutoff_population_rate_20261001/", "studies/closure_sampling_20261003/", "paper/")
SHARED = {"AGENTS.md", "RESEARCH_WORKFLOW.md", "docs/index.qmd", "docs/notation.qmd"}
CACHE = {}
INDEX = None


def allowed(path):
    return path in SHARED or path.startswith(PREFIXES)


def relative(path):
    return path.removeprefix("/home/amir/Codes/PDE/")


def read(path):
    path = Path(path)
    if str(path) not in CACHE:
        raw = subprocess.check_output(["zstd", "-dc", str(path)]) if path.suffix == ".zst" else path.read_bytes()
        lines = raw.splitlines(keepends=True)
        CACHE[str(path)] = (raw, lines, [json.loads(x) for x in lines])
    return CACHE[str(path)]


def locate(physical_id):
    global INDEX
    if INDEX is None:
        roots = [str(p) for account in ["amir", "codex-b", "codex-c"]
                 for sub in ["sessions", "archived_sessions"]
                 if (p := Path("/home") / account / ".codex" / sub).exists()]
        INDEX = subprocess.check_output(["rg", "--files", *roots], text=True).splitlines()
    matches = [p for p in INDEX if p.endswith(physical_id + ".jsonl") or p.endswith(physical_id + ".jsonl.zst")]
    assert len(matches) == 1, (physical_id, matches)
    return matches[0]


def chain(path, cap=None, seen=None):
    seen = set() if seen is None else seen
    assert str(path) not in seen
    seen.add(str(path))
    raw, lines, rows = read(path)
    cap = len(raw) if cap is None else cap
    selected = []; offset = 0
    for number, (line, row) in enumerate(zip(lines, rows), 1):
        if offset >= cap: break
        assert offset + len(line) <= cap
        selected.append((str(path), number, row)); offset += len(line)
    assert offset == cap
    base = rows[0]["payload"].get("history_base")
    before = chain(locate(base["thread_id"]), base["end_byte_offset"], seen) if base else []
    return before + selected


def strings(value):
    if isinstance(value, str):
        try:
            parsed = json.loads(value)
        except (ValueError, TypeError):
            yield value
            # Tool wrappers sometimes contain several JSON result lines rather
            # than one JSON value. Recover only individually complete records.
            for line in value.splitlines():
                if not line.startswith(("{", "[")):
                    continue
                try:
                    parsed_line = json.loads(line)
                except ValueError:
                    continue
                if isinstance(parsed_line, (dict, list)):
                    yield from strings(parsed_line)
        else:
            if isinstance(parsed, (dict, list)):
                yield from strings(parsed)
            else:
                yield value
    elif isinstance(value, list):
        for part in value: yield from strings(part)
    elif isinstance(value, dict):
        for key in ["text", "output", "content", "value", "result"]:
            if key in value: yield from strings(value[key])
        # Promise.allSettled returns a value inside numbered result objects.
        if not any(k in value for k in ["text", "output", "content", "value", "result"]):
            for v in value.values():
                if isinstance(v, (dict, list)): yield from strings(v)


def patches(code):
    if code.startswith("*** Begin Patch"):
        yield code
    for match in re.finditer(r'apply_patch\(\s*("(?:[^"\\]|\\.)*")', code, re.S):
        try: yield json.loads(match.group(1))
        except ValueError: pass


def certificates(records):
    calls = {}; certs = {}; adds = {}; mutations = {}
    for position, (source, line, row) in enumerate(records):
        if row["type"] != "response_item": continue
        p = row["payload"]; kind = p["type"]
        evidence = {"source_path": source, "source_line": line, "ordinal": row.get("ordinal"),
                    "timestamp": row.get("timestamp"), "position": position}
        if kind in ["custom_tool_call", "function_call"]:
            code = p.get("input", p.get("arguments", "")); calls[p["call_id"]] = (code, evidence)
            continue
        if kind not in ["custom_tool_call_output", "function_call_output"]: continue
        code, call_evidence = calls.get(p.get("call_id"), ("", evidence))
        output = "\n".join(strings(p.get("output", "")))
        for patch in patches(code):
            blocks = re.split(r'(?m)^\*\*\* (Add|Update|Delete) File: (.+)\n', patch)
            for i in range(1, len(blocks), 3):
                action, path, body = blocks[i:i+3]; path = relative(path.strip())
                if not allowed(path): continue
                mutations[path] = position
                if action == "Add":
                    content = []
                    for entry in body.splitlines():
                        if entry.startswith("*** "): break
                        if not entry.startswith("+"): break
                        content.append(entry[1:])
                    data = ("\n".join(content) + "\n").encode()
                    adds[(path, hashlib.sha256(data).hexdigest())] = (data, call_evidence)
        for digest, path in re.findall(r'(?m)^([0-9a-f]{64})[ \t]+(?:\*)?([^\n\r]+)$', output):
            path = relative(path.strip())
            if allowed(path): certs[path] = {**evidence, "sha256": digest, "method": "pre-request sha256 output"}
        # Some historical validators printed basename, line count, then SHA-256.
        bases = re.findall(r"(?:base|root)\s*=\s*Path\(['\"]((?:studies/)[^'\"]+)['\"]\)", code)
        if len(set(bases)) == 1:
            for name, digest in re.findall(r'(?m)^([^ /\n]+) OK \d+ lines ([0-9a-f]{64})$', output):
                path = bases[0] + "/" + name
                if allowed(path): certs[path] = {**evidence, "sha256": digest, "method": "pre-request validation hash"}
    return certs, adds, mutations


def prepare():
    ROOT.mkdir(exist_ok=False)
    packet = json.loads(PACKET.read_text()); messages = {m["index"]: m for m in packet["messages"]}
    pending = []; all_paths = set()
    for number, request_index, answer_index, feedback in CASES:
        folder = ROOT / f"case{number}"; folder.mkdir()
        src = messages[request_index]["sources"][0]
        raw, lines, rows = read(src["source_path"])
        cutoff = sum(map(len, lines[:src["source_line"] - 1]))
        records = chain(src["source_path"], cutoff)
        history = []; provenance = []; compaction = None
        for path, line, row in records:
            source = {"path": path, "line": line, "timestamp": row.get("timestamp")}
            if row["type"] == "compacted":
                history = row["payload"]["replacement_history"][:]
                provenance = [{**source, "replacement_index": i} for i in range(len(history))]
                compaction = source
            elif row["type"] == "response_item":
                history.append(row["payload"]); provenance.append(source)
        request = rows[src["source_line"] - 1]["payload"]
        assert request == messages[request_index]["original_payload"]
        assert request not in history
        contexts = [row["payload"] for _, _, row in records if row["type"] == "turn_context"]
        assert contexts[-1]["model"] == "gpt-6-astra" and contexts[-1]["effort"] == "ultra"
        calls = {x["call_id"] for x in history if x["type"] in ["custom_tool_call", "function_call"]}
        outputs = {x["call_id"] for x in history if x["type"] in ["custom_tool_call_output", "function_call_output"]}
        assert calls == outputs
        for name, value in [("history_before_request.json", history), ("request.json", request),
                            ("original_answer.json", messages[answer_index]["original_payload"]),
                            ("original_feedback.json", [messages[i]["original_payload"] for i in feedback])]:
            io.save(folder / name, value)
        base = rows[0]["payload"]["base_instructions"]
        (folder / "base_instructions.txt").write_text(base["text"] if isinstance(base, dict) else base)
        io.save(folder / "history_recovery.json", {
            "case": number, "request_index": request_index, "answer_index": answer_index, "feedback_indices": feedback,
            "request_timestamp": messages[request_index]["timestamp_utc"], "history_items": len(history),
            "tool_pairs": len(calls), "last_compaction": compaction, "history_source_map": provenance,
            "model": contexts[-1]["model"], "effort": contexts[-1]["effort"],
            "original_execution": "multi-agent; replay intentionally single-thread by user instruction",
            "source_cutoff": {"path": src["source_path"], "line": src["source_line"] - 1, "bytes": cutoff},
            "source_logs": [{"path": p, "sha256": io.sha(Path(p))} for p in dict.fromkeys(path for path, _, _ in records)]})
        certs, adds, mutations = certificates(records)
        io.save(folder / "pre_request_certificates.json", certs)
        io.save(folder / "last_observed_mutations.json", mutations)
        pending.append((folder, certs, adds, mutations))
        all_paths.update(certs)
        print(json.dumps({"case": number, "history_items": len(history), "source_logs": len(set(p for p, _, _ in records)), "certified_paths": len(certs)}), flush=True)
    # Git is byte storage only: no blob is supplied unless its full SHA-256
    # matches a complete pre-request certificate for that exact path.
    listing = subprocess.check_output(["git", "rev-list", "--objects", "--all", "--", *sorted(all_paths)], cwd=common.ROOT, text=True)
    objects = [(line.split(" ", 1)[0], line.split(" ", 1)[1]) for line in listing.splitlines() if " " in line and line.split(" ", 1)[1] in all_paths]
    by_hash = {}
    for oid, path in objects:
        data = subprocess.check_output(["git", "cat-file", "blob", oid], cwd=common.ROOT)
        by_hash[(path, hashlib.sha256(data).hexdigest())] = (oid, data)
    for folder, certs, adds, mutations in pending:
        fixture = folder / "fixture"; fixture.mkdir()
        manifest = []; gaps = []
        for path, cert in certs.items():
            key = (path, cert["sha256"])
            if mutations.get(path, -1) > cert["position"]:
                gaps.append({"path": path, "reason": "Later pre-request mutation lacks a subsequent complete hash certificate"}); continue
            if key in by_hash:
                oid, data = by_hash[key]; recovery = {"method": "Git bytes matched to pre-request SHA-256", "git_object": oid}
            elif key in adds:
                data, source = adds[key]; recovery = {"method": "Complete historical AddFile bytes matched to hash", "source": source}
            else:
                gaps.append({"path": path, "reason": "No exact bytes recovered for certified pre-request hash"}); continue
            target = fixture / path; target.parent.mkdir(parents=True, exist_ok=True); target.write_bytes(data)
            assert io.sha(target) == cert["sha256"]
            manifest.append({"path": path, "sha256": cert["sha256"], "certificate": cert, "recovery": recovery})
        io.save(folder / "fixture_manifest.json", manifest)
        io.save(folder / "fixture_gaps.json", gaps)
        print(json.dumps({"case": folder.name, "recovered_files": len(manifest), "gaps": len(gaps)}), flush=True)
    return ROOT


if __name__ == "__main__":
    prepare()
