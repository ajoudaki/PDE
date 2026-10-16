"""Render and check a frozen proposal without touching maintained sources."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import subprocess
import time

STUDY = Path(__file__).resolve().parent
ROOT = STUDY.parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--round", required=True)
    parser.add_argument("--quarto", required=True)
    parser.add_argument("--chromium", required=True)
    args = parser.parse_args()
    manifest = json.loads((STUDY / f"INPUTS_{args.round}.json").read_text())
    edition = Path(manifest["edition"])
    run = edition.parent
    logs = run / "validation_logs"
    if logs.exists():
        raise SystemExit("Refusing to overwrite a validation run")
    logs.mkdir()
    env = os.environ.copy()
    env.update(QUARTO_CHROMIUM=args.chromium,
               XDG_CACHE_HOME=str(run / ".xdg/cache"),
               XDG_DATA_HOME=str(run / ".xdg/data"))
    for variable in ("XDG_CACHE_HOME", "XDG_DATA_HOME"):
        Path(env[variable]).mkdir(parents=True, exist_ok=True)
    expected = dict(manifest["frozen_book_and_code_inputs"])
    expected["docs/08b-trajectory-compression.qmd"] = manifest["candidate_sha256"]

    def check_sources():
        changed = [name for name, value in expected.items()
                   if sha(edition / name) != value]
        if changed:
            raise RuntimeError(f"Frozen source changed: {changed}")

    results = {"commands": [], "sources": expected}

    def command(name, argv, cwd):
        started = time.monotonic()
        print(f"START {name}", flush=True)
        with (logs / f"{name}.console.log").open("w") as stream:
            code = subprocess.run(argv, cwd=cwd, env=env, stdout=stream,
                                  stderr=subprocess.STDOUT, check=False).returncode
        record = {"name": name, "argv": argv, "cwd": str(cwd),
                  "exit_code": code, "seconds": time.monotonic() - started}
        results["commands"].append(record)
        (logs / "results.json").write_text(json.dumps(results, indent=2) + "\n")
        print(f"END {name}: {code}, {record['seconds']:.1f}s", flush=True)
        if code:
            raise RuntimeError(f"{name} failed; inspect retained log")

    check_sources()
    command("quarto-version", [args.quarto, "--version"], edition / "docs")
    command("chromium-version", [args.chromium, "--version"], edition / "docs")
    command("xelatex-version", ["/usr/bin/xelatex", "--version"], edition / "docs")
    for fmt in ("html", "pdf", "latex"):
        target = run / "artifacts" / fmt
        if target.exists():
            raise RuntimeError(f"Refusing to reuse artifact directory: {target}")
        command(fmt, [args.quarto, "render", ".", "--to", fmt, "--no-execute",
                      "--output-dir", str(target), "--log", str(logs / f"{fmt}.jsonl"),
                      "--log-format", "json-stream"], edition / "docs")
        check_sources()
    latex = run / "artifacts/latex/book-latex"
    tex = latex / "DTDL.tex"
    if not tex.exists():
        raise RuntimeError("Editable LaTeX output DTDL.tex is missing")
    for index in range(1, 4):
        command(f"recompile-{index}", ["/usr/bin/xelatex", "-interaction=nonstopmode",
                                      "-halt-on-error", "-file-line-error", "DTDL.tex"], latex)
    check_sources()
    missing = []
    for fmt in ("html", "pdf", "latex"):
        target = run / "artifacts" / fmt
        for name, value in expected.items():
            # The established source bundler omits this Git-only dotfile.
            if name == "docs/.gitignore":
                continue
            bundled = target / name
            if not bundled.exists() or sha(bundled) != value:
                missing.append(f"{fmt}:{name}")
    results["bundle_mismatches"] = missing
    warnings = {}
    pattern = re.compile(r"undefined references|undefined citations|could not find|unable to resolve|duplicate identifier|Suppressing empty link|LaTeX Error|^!", re.I)
    for name in ("html", "pdf", "latex", "recompile-3"):
        found = [line for line in (logs / f"{name}.console.log").read_text().splitlines()
                 if pattern.search(line)]
        if found:
            warnings[name] = found
    results["warning_scan"] = warnings
    results["artifacts"] = {
        str(path.relative_to(run)): sha(path)
        for path in [run / "artifacts/pdf/DTDL.pdf", tex, latex / "DTDL.pdf"]}
    results["source_check"] = "all frozen source hashes unchanged"
    results["bundle_exclusions"] = ["docs/.gitignore: Git-only dotfile intentionally omitted by the established bundler"]
    (logs / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps({"bundle_mismatches": missing, "warning_scan": warnings,
                      "source_check": results["source_check"]}, indent=2), flush=True)
    if missing or warnings:
        raise SystemExit("Inspect validation findings before acceptance")


if __name__ == "__main__":
    main()
