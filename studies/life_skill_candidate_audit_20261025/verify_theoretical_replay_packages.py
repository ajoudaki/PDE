"""Check packaging and historical cutoffs without running any replay agent."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "data/generated/life_skill_candidate_audit_20261025"
PREP = BASE / "theoretical_replay_preparation_20261026_01"
OUT = BASE / "theoretical_replays_20261026_01"
PACKETS = BASE / "memory_candidates_v2_thirty_20261025_01"

CASES = (
    (1, "C27", 308, 15691, 317, 318),
    (2, "C27", 359, 18301, 368, 369),
    (3, "C29", 276, 8612, 277, 278),
)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


report = []
for number, packet_name, message_index, ordinal, answer_index, reaction_index in CASES:
    name = f"case_{number:02d}"
    input_dir = OUT / "inputs" / name
    prompt_file = input_dir / "prompt.md"
    rubric_file = OUT / "evaluation" / f"{name}_criteria.md"
    assert {p.name for p in input_dir.iterdir()} == {"prompt.md"}, name
    assert prompt_file.is_file() and rubric_file.is_file(), name
    prompt = prompt_file.read_text()

    packet = json.loads((PACKETS / packet_name / "packet.json").read_text())
    request = next(m for m in packet["messages"] if m["index"] == message_index)
    assert request["role"] == "user", name
    assert prompt.rstrip().endswith(request["text"].rstrip()), name
    assert ordinal == request["sources"][0]["ordinal"], name
    for later_index in (answer_index, reaction_index):
        later = next(m for m in packet["messages"] if m["index"] == later_index)
        assert later["text"][:220] not in prompt, (name, later_index)

    source_dir = PREP / f"case{number}_pre_response_sources"
    manifest = json.loads((source_dir / "manifest.json").read_text())
    assert manifest.get("request_cutoff_ordinal", ordinal) == ordinal, name
    records_by_path = {record["path"]: record for record in manifest["files"]}
    if number == 2:
        provenance = json.loads((OUT / "evaluation/case_02_provenance.json").read_text())
        selected_paths = [record["path"] for record in provenance["source_files"]]
    else:
        selected_paths = list(records_by_path)
    assert len(selected_paths) == len(set(selected_paths)), name
    seen_paths = set()
    for path in selected_paths:
        record = records_by_path[path]
        seen_paths.add(path)
        source_file = Path(record["recovered_path"])
        assert source_file.is_file(), (name, path)
        source = source_file.read_bytes()
        assert digest(source) == record["sha256"], (name, path)
        if "bytes" in record:
            assert len(source) == record["bytes"], (name, path)
        assert source.decode("utf-8").strip() in prompt, (name, path)
        for evidence in record.get("historical_hash_records", []):
            assert evidence["ordinal"] < ordinal, (name, path)
        for source_ordinal in record.get("source_ordinals", []):
            assert source_ordinal < ordinal, (name, path)

    if number == 1:
        labels = [int(x) for x in re.findall(r"===== BEGIN (?:User|Assistant) MESSAGE (\d+)", prompt)]
    elif number == 2:
        labels = [int(x) for x in re.findall(r"^### M(\d+) — (?:USER|ASSISTANT)", prompt, re.M)]
    else:
        labels = [int(x) for x in re.findall(r"^### M(\d+) — (?:User|Assistant)", prompt, re.M)]
    assert labels == sorted(set(labels)), name
    assert not any(x > message_index for x in labels), name

    report.append(
        {
            "case": name,
            "prompt_bytes": prompt_file.stat().st_size,
            "prompt_sha256": digest(prompt_file.read_bytes()),
            "verified_source_files": len(seen_paths),
            "visible_prior_messages": len(labels),
            "rubric_outside_input": True,
            "original_request_is_exact_suffix": True,
        }
    )

print(json.dumps({"no_replay_run": True, "cases": report}, indent=2))
