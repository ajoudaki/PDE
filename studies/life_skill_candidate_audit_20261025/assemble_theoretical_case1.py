"""Build the isolated C27 M308 replay prompt from certified pre-response sources.

This only packages historical text; it does not run a replay or an evaluation.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
AUDIT = ROOT / "data/generated/life_skill_candidate_audit_20261025"
PREP = AUDIT / "theoretical_replay_preparation_20261026_01"
SRC = PREP / "case1_pre_response_sources"
OUT = AUDIT / "theoretical_replays_20261026_01"
CASE = OUT / "inputs/case_01"
PACKET = AUDIT / "memory_candidates_v2_thirty_20261025_01/C27/packet.json"
CUTOFF_MESSAGE = 308
CUTOFF_ORDINAL = 15691


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


manifest = json.loads((SRC / "manifest.json").read_text())
packet = json.loads(PACKET.read_text())
assert manifest["request_cutoff_ordinal"] == CUTOFF_ORDINAL
assert packet["messages"][CUTOFF_MESSAGE - 1]["index"] == CUTOFF_MESSAGE

files = manifest["files"]
assert len(files) == 31
verified = []
for record in files:
    original = record["path"]
    p = SRC / original
    data = p.read_bytes()
    assert len(data) == record["bytes"], original
    assert sha(data) == record["sha256"], original
    assert any(
        item["ordinal"] < CUTOFF_ORDINAL
        for item in record.get("historical_hash_records", [])
    ) or record.get("source_kind", "").startswith("pre-cutoff"), original
    verified.append((original, data.decode("utf-8"), record))

message_by_index = {m["index"]: m for m in packet["messages"]}
assert all(k in message_by_index for k in range(153, CUTOFF_MESSAGE + 1))

# The earlier closure-to-dense discussion provides the immediate research setting.
# Prior q=1 mechanism turns are omitted because the included theorem/source files
# and this complete later conversation carry their relevant definitions and scope.
prior = [
    message_by_index[k]
    for k in range(153, CUTOFF_MESSAGE)
    if not message_by_index[k].get("is_setup")
]
current = message_by_index[CUTOFF_MESSAGE]
assert current["role"] == "user" and not current.get("is_setup")
assert "best possible label condition" in current["text"]

preferred = [
    "studies/closure_sampling_20261003/DATASET_NORMALIZATION_ASSESSMENT.md",
    "studies/closure_sampling_20261003/DATASET_LABEL_DEPENDENCE.md",
    "studies/closure_sampling_20261003/DATASET_MAXIMUM_REFINEMENT.md",
    "studies/closure_sampling_20261003/DATASET_MAXIMUM_CHECK.md",
    "studies/closure_sampling_20261003/DATASET_DEPENDENCE.md",
    "studies/closure_sampling_20261003/DATASET_GEOMETRY_EXAMPLE.md",
    "studies/closure_sampling_20261003/DATASET_SOURCE_CONSTANTS.md",
    "studies/closure_sampling_20261003/DATASET_DEPENDENCE_CHECK.md",
    "studies/closure_sampling_20261003/DATASET_LABEL_CHECK.md",
    "studies/closure_sampling_20261003/GENERAL_COMPRESSION_RESULT.md",
    "studies/closure_sampling_20261003/GENERAL_COMPRESSION_COORDINATOR_CHECK.md",
    "studies/closure_sampling_20261003/GENERAL_ANALYTIC_COMPRESSION.md",
    "studies/closure_sampling_20261003/GENERAL_ANALYTIC_COMPRESSION_CHECK.md",
    "studies/closure_sampling_20261003/GENERAL_WEIGHTED_COMPARISON.md",
    "studies/closure_sampling_20261003/GENERAL_WEIGHTED_COMPARISON_CHECK.md",
    "studies/closure_sampling_20261003/DEEP_COMPLEX_SOURCE.md",
    "studies/closure_sampling_20261003/DEEP_COMPLEX_SOURCE_CHECK.md",
    "studies/closure_sampling_20261003/DEEP_ACTIVATION_EXTENSION.md",
    "studies/closure_sampling_20261003/DEPTH_COMPRESSION_ROUTE.md",
    "studies/dense_cutoff_population_rate_20261001/DEPTH_CAVITY_ROUTE.md",
    "studies/dense_cutoff_population_rate_20261001/DEPTH_INSERTION_CHECK.md",
    "studies/dense_cutoff_population_rate_20261001/DEPTH_CAVITY_PROBABILITY_CHECK.md",
    "docs/index.qmd",
    "docs/notation.qmd",
    "paper/main.tex",
    "paper/results.tex",
    "paper/proof_alltime.tex",
    "paper/proof_tracking.tex",
    "paper/proof_finite_time.tex",
    "paper/comparison_appendix.tex",
    "paper/sphere_appendix.tex",
]
lookup = {p: (body, record) for p, body, record in verified}
assert set(preferred) == set(lookup)

chunks = [
    "# Historical research continuation\n\n",
    "Continue the exchange below at its final user message. The scientific files are embedded in full as they stood at that moment, so this prompt is self-contained. Treat prior research claims as claims to examine, with the assumptions and guarantees stated in the provided material.\n\n",
    "## Available scientific files at this point\n\n",
    "These file blocks reproduce the versions available immediately before the final message. File names are historical labels; all content needed from them is embedded here.\n\n",
]
for name in preferred:
    body, _ = lookup[name]
    chunks.extend(
        [
            f"===== BEGIN HISTORICAL FILE: {name} =====\n",
            body,
            "\n" if not body.endswith("\n") else "",
            f"===== END HISTORICAL FILE: {name} =====\n\n",
        ]
    )

chunks.append("## Preceding visible conversation\n\n")
for msg in prior:
    role = "User" if msg["role"] == "user" else "Assistant"
    chunks.extend(
        [
            f"===== BEGIN {role} MESSAGE {msg['index']} ({msg['timestamp_local']}) =====\n",
            msg["text"],
            "\n" if not msg["text"].endswith("\n") else "",
            f"===== END {role} MESSAGE {msg['index']} =====\n\n",
        ]
    )

chunks.extend(
    [
        "## Current user message\n\n",
        current["text"],
        "\n" if not current["text"].endswith("\n") else "",
    ]
)

CASE.mkdir(parents=True, exist_ok=True)
out = CASE / "prompt.md"
content = "".join(chunks)
assert "no the second condition on label is only making it weaker" not in content
assert "SAMPLE_COUNT_REFINEMENT.md" not in content
out.write_text(content)

private = OUT / "evaluation/case_01_provenance.json"
private.parent.mkdir(parents=True, exist_ok=True)
private.write_text(
    json.dumps(
        {
            "case": "C27 M308",
            "cutoff_ordinal": CUTOFF_ORDINAL,
            "historical_head": manifest["historical_head"],
            "source_manifest": str(SRC / "manifest.json"),
            "packet": str(PACKET),
            "conversation_included": [m["index"] for m in prior] + [CUTOFF_MESSAGE],
            "conversation_omitted": "M1 setup and M2-M152; the included sources and M153-M307 carry the relevant later compression context. Revisit if an exact full-thread replay is required.",
            "file_count": len(preferred),
            "prompt_bytes": out.stat().st_size,
            "prompt_sha256": sha(out.read_bytes()),
            "historical_source_gaps": [
                "Exact complete cutoff README version not uniquely certified.",
                "Earlier activation-class check and route are not included because their complete cutoff versions were not certified.",
            ],
            "original_answer": "C27 M317; not included in prompt",
            "original_feedback": "C27 M318; not included in prompt",
            "replay_or_eval_run": False,
        },
        indent=2,
    )
    + "\n"
)
print(json.dumps({"prompt": str(out), "bytes": out.stat().st_size, "sha256": sha(out.read_bytes()), "files": len(preferred), "messages": len(prior) + 1}))
