"""Complete validation at Quarto's actual book-latex export location.

The original r3 wrapper correctly ran all three renders, then expected the
TeX file one directory too high. Keep that record intact; this continuation
checks the actual packaged export and completes its standalone recompilation.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess
import time

STUDY = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--round", required=True)
    args = parser.parse_args()
    manifest = json.loads((STUDY / f"INPUTS_{args.round}.json").read_text())
    edition = Path(manifest["edition"])
    run = edition.parent
    logs = run / "validation_logs"
    record = logs / "completion.json"
    if record.exists():
        raise SystemExit("Refusing to overwrite continuation evidence")
    prior = json.loads((logs / "results.json").read_text())
    assert all(any(c["name"] == fmt and c["exit_code"] == 0
                   for c in prior["commands"]) for fmt in ("html", "pdf", "latex"))
    expected = dict(manifest["frozen_book_and_code_inputs"])
    expected["docs/08b-trajectory-compression.qmd"] = manifest["candidate_sha256"]
    assert all(sha(edition / name) == value for name, value in expected.items())
    latex = run / "artifacts/latex/book-latex"
    tex = latex / "DTDL.tex"
    assert tex.is_file()
    result = {"commands": [], "tex": str(tex), "tex_sha256": sha(tex)}
    for index in range(1, 4):
        argv = ["/usr/bin/xelatex", "-interaction=nonstopmode", "-halt-on-error",
                "-file-line-error", "DTDL.tex"]
        started = time.monotonic()
        print(f"START standalone recompile {index}", flush=True)
        with (logs / f"standalone-recompile-{index}.console.log").open("w") as stream:
            code = subprocess.run(argv, cwd=latex, stdout=stream,
                                  stderr=subprocess.STDOUT, check=False).returncode
        result["commands"].append({"argv": argv, "cwd": str(latex),
                                   "exit_code": code, "seconds": time.monotonic()-started})
        record.write_text(json.dumps(result, indent=2) + "\n")
        print(f"END standalone recompile {index}: {code}", flush=True)
        if code:
            raise SystemExit("Inspect preserved standalone compile log")
    result["bundle_mismatches"] = [f"{fmt}:{name}" for fmt in ("html", "pdf", "latex")
        for name, value in expected.items()
        if not (run / "artifacts" / fmt / name).is_file()
        or sha(run / "artifacts" / fmt / name) != value]
    pattern = re.compile(r"undefined references|undefined citations|could not find|unable to resolve|duplicate identifier|LaTeX Error|^!", re.I)
    result["warnings"] = {name: [line for line in (logs / name).read_text().splitlines()
                                  if pattern.search(line)]
        for name in ("html.console.log", "pdf.console.log", "latex.console.log",
                     "standalone-recompile-3.console.log")}
    result["source_hashes_unchanged"] = all(sha(edition / name) == value
                                           for name, value in expected.items())
    result["artifacts"] = {str(path.relative_to(run)): sha(path) for path in
        (run / "artifacts/pdf/DTDL.pdf", tex, latex / "DTDL.pdf")}
    record.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2), flush=True)
    if result["bundle_mismatches"] or any(result["warnings"].values()) or not result["source_hashes_unchanged"]:
        raise SystemExit("Inspect retained validation findings")


if __name__ == "__main__":
    main()
