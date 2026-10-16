"""Assemble a frozen Chapter 9 proposal; never write the live book.

Run from the repository root with a fresh --round name. The snapshot copies
the tracked docs/code source trees, not the repository or its Git metadata.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[2]
STUDY = Path(__file__).resolve().parent
CHAPTER = Path("docs/08b-trajectory-compression.qmd")
MODULES = ["COMPILER_STATEMENT.qmd", "CLOCK_PROOF.qmd", "SOURCE_ADAPTERS.qmd",
           "ASSEMBLY_PROOF.qmd", "COMPILER_COMPLETION.qmd"]

REPLACEMENTS = [
    ("or a finite-precision guarantee. The selected constructions also attain",
     "or a finite-precision all-time runtime guarantee. The selected constructions also attain"),
    ("implicitly, for both Harmonic and Taylor. The original initialized-jet\ncompiler remains an alternative without a work bound.",
     "implicitly, for both Harmonic and Taylor. A further initialization-only compiler\nuses no dense training steps and has near-quadratic bit work and peak bit memory\nfor a supplied dense realization; its finite-precision scope is stated in\n@prp-initonly-compiler. The general initialized-jet existence construction\nremains available separately."),
    ("@prp-compression-efficient-setup supplies separate arithmetic and peak-memory\nbounds, but no finite-precision theorem.",
     "@prp-compression-efficient-setup supplies separate exact-arithmetic and peak-memory\nbounds. @prp-initonly-compiler additionally bounds the bit work and precision of\ninitialization-only compilation, not of infinite-time numerical integration."),
    ("efficient-setup results below. All computational statements concern their\nspecified exact-real primitives, not empirical performance.",
     "efficient-setup results below. The rollout routines use their specified\nexact-real primitives; the initialization-only compiler has a separate bit-cost\nguarantee. Neither is an empirical performance claim."),
    ("pairing hypotheses. Their replacement by finite-precision values would\nrequire an additional perturbation theorem, as would finite-precision\nrank decisions, barrier comparisons and infinite-time runtime evolution.\nThe bounds here count real coordinates and operations, not bits.",
     "pairing hypotheses. The bounds in this rollout section count real coordinates\nand operations, not bits. The following initialization-only compiler supplies\nthe additional perturbation and rational-selection arguments for rounded setup\narrays; it does not supply an indefinitely rounded runtime evolution."),
    ("initialized-jet provenance alternative; the efficient alternatives have\ntheir own execution proofs. Here we verify the original asymptotic",
     "initialized-jet provenance alternative; the efficient rollout alternatives and\n@prp-initonly-compiler have their own execution proofs. Here we verify the original asymptotic"),
]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--round", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9_-]+", args.round):
        raise SystemExit("Use a plain lowercase round identifier")
    packet = STUDY / f"CANDIDATE_{args.round}.qmd"
    addition = STUDY / f"ADDITION_{args.round}.qmd"
    manifest = STUDY / f"INPUTS_{args.round}.json"
    build = ROOT / "data/generated" / STUDY.name / args.round
    if any(p.exists() for p in (packet, addition, manifest, build)):
        raise SystemExit("Refusing to overwrite a frozen packet or generated run")
    original = (ROOT / CHAPTER).read_text()
    text = original
    for before, after in REPLACEMENTS:
        if text.count(before) != 1:
            raise SystemExit(f"Expected exactly one replacement target: {before!r}")
        text = text.replace(before, after)
    modules = []
    for name in MODULES:
        raw = (STUDY / name).read_bytes()
        if any(byte < 32 and byte not in (9, 10) for byte in raw):
            raise SystemExit(f"Unexpected control byte in {name}")
        modules.append(raw.decode().rstrip())
    added = "\n\n".join(modules) + "\n\n"
    anchor = "## Nonlinear feature learning preserved by compression {#sec-compression-nonlinear-learning}"
    if text.count(anchor) != 1:
        raise SystemExit("Insertion anchor mismatch")
    text = text.replace(anchor, added + anchor)
    ids = re.findall(r"\{#([^}\s]+)", text)
    if len(ids) != len(set(ids)):
        raise SystemExit("Duplicate candidate identifiers")
    added_ids = set(re.findall(r"\{#([^}\s]+)", added))
    referenced = set(re.findall(r"@((?:eq|lem|prp|thm|sec|cor|def|rem)-[\w-]+)", added))
    if referenced - set(ids):
        raise SystemExit(f"Missing local references: {sorted(referenced-set(ids))}")
    if any(word in added for word in ("studies/", "old_docs/", "paper/")):
        raise SystemExit("Candidate has an external study/paper dependency")
    if set(re.findall(r"\{#([^}\s]+)", original)) - set(ids):
        raise SystemExit("An established identifier disappeared")
    packet.write_text(text)
    addition.write_text(added)
    edition = build / "edition"
    edition.mkdir(parents=True)
    tracked = subprocess.check_output(
        ["git", "ls-files", "-z", "--", "docs", "code"], cwd=ROOT
    ).decode().split("\0")
    files = {}
    for relative in filter(None, tracked):
        src = ROOT / relative
        dst = edition / relative
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        files[relative] = digest(src)
    (edition / CHAPTER).write_text(text)
    details = {
        "round": args.round,
        "head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip(),
        "authors": ["/root", "/root/joint_init_clock_author", "/root/joint_init_assembly_author"],
        "selector": "/root/joint_init_selector",
        "original_chapter_sha256": digest(ROOT / CHAPTER),
        "candidate_sha256": digest(packet), "addition_sha256": digest(addition),
        "modules": {name: digest(STUDY / name) for name in MODULES},
        "frozen_book_and_code_inputs": files,
        "new_ids": sorted(added_ids),
        "existing_scientific_dependencies": sorted(referenced - added_ids),
        "edition": str(edition),
        "source_replacements": REPLACEMENTS,
    }
    manifest.write_text(json.dumps(details, indent=2) + "\n")
    print(json.dumps({"candidate": str(packet), "addition": str(addition),
                      "manifest": str(manifest), "edition": str(edition),
                      "added_lines": len(added.splitlines()), "new_ids": len(added_ids)}, indent=2))


if __name__ == "__main__":
    main()
