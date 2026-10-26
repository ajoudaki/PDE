#!/usr/bin/env python3
"""Build the content-only talk and extract its speaker notes. No network needed."""
from pathlib import Path
import re
import subprocess

SOURCE_DIR = Path(__file__).resolve().parent
ROOT = SOURCE_DIR.parents[1]
OUTPUT = ROOT / "data/generated/compression_talk_content_20261012/draft_v1"


def braced(text, start):
    """Read one balanced TeX argument starting at an opening brace."""
    assert text[start] == "{"
    depth = 1
    i = start + 1
    while depth:
        if i >= len(text):
            raise ValueError("Unclosed TeX argument")
        if text[i] == "\\" and i + 1 < len(text) and text[i + 1] in "{}":
            i += 2
            continue
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
        i += 1
    return text[start + 1:i - 1], i


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    source = (SOURCE_DIR / "slides.tex").read_text()
    pieces = source.split("\\begin{frame}")[1:]
    assert len(pieces) == 13, f"Expected 13 slides, got {len(pieces)}"
    notes = []
    total_seconds = 0
    for number, piece in enumerate(pieces, 1):
        title, _ = braced(piece, 0)
        timing = re.search(r"\\slidetime\{([^}]+)\}", piece).group(1)
        begin, end = timing.split("--")
        to_seconds = lambda value: sum(int(v) * f for v, f in zip(value.split(":"), (60, 1)))
        assert to_seconds(begin) == total_seconds, "Noncontiguous slide timing"
        total_seconds = to_seconds(end)
        marker = piece.index("\\talknotes{") + len("\\talknotes")
        body, _ = braced(piece, marker)
        notes.append(
            ("\\clearpage\n" if number > 1 else "")
            + f"\\section*{{{number:02d}. {title}}}\n"
            + f"\\textit{{Planned time: {timing}}}\\par\\medskip\n"
            + body.strip() + "\n"
        )
    assert total_seconds == 24 * 60
    notes_tex = r"""\documentclass[11pt,a4paper]{article}
\usepackage[margin=23mm]{geometry}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath,amssymb,parskip}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{2em}
\hypersetup{pdftitle={Compression talk: speaker notes}}
\begin{document}
""" + "\n".join(notes) + "\\end{document}\n"
    (OUTPUT / "speaker_notes.tex").write_text(notes_tex)
    for filename, jobname in [(SOURCE_DIR / "slides.tex", "compression_talk"),
                              (OUTPUT / "speaker_notes.tex", "speaker_notes")]:
        for run in (1, 2):
            result = subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                 "-no-shell-escape", f"-jobname={jobname}",
                 f"-output-directory={OUTPUT}", str(filename)],
                cwd=SOURCE_DIR, text=True, stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
            )
            (OUTPUT / f"{jobname}.build{run}.txt").write_text(result.stdout)
            if result.returncode:
                raise RuntimeError(result.stdout[-6000:])
    for name in ("compression_talk", "speaker_notes"):
        log = (OUTPUT / f"{name}.log").read_text()
        warnings = [line for line in log.splitlines()
                    if "Overfull" in line or "Warning:" in line]
        print(f"{name}.pdf: " + ("; ".join(warnings) if warnings else "no layout/compiler warnings"))
    print(f"13 slides, {total_seconds // 60} minutes + 1 minute buffer")
    print(OUTPUT)


if __name__ == "__main__":
    main()
