"""Verify a final round differs from reviewed r3 only in presentation."""
from pathlib import Path
import argparse
import hashlib
import re

study = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--round", default="r4")
version = parser.parse_args().round
old = (study / "ADDITION_r3.qmd").read_text()
new = (study / f"ADDITION_{version}.qmd").read_text()

titles = {
    "sec-compression-setup-taylor": "Taylor from real source nodes",
    "sec-compression-setup-harmonic": "Harmonic from positive coefficient quadrature",
    "sec-compression-setup-geometry-cost": "Scalar geometry, global coefficients, and selection",
}
for target, title in titles.items():
    new = new.replace(f"[{title}](#{target})", f"@{target}")

def canonical_display(match):
    body = match.group(1)
    for token in (r"\begin{aligned}", r"\end{aligned}",
                  r"\begin{gathered}", r"\end{gathered}",
                  r"\begin{split}", r"\end{split}", r"\\", "&",
                  r"\qquad", r"\quad", r"\left.", r"\right.",
                  r"\left", r"\right", r"\bigl", r"\bigr", r"\,", r"\!", "{}"):
        body = body.replace(token, "")
    body = re.sub(r"\s+", "", body)
    return "$$" + body + "$$"

old = re.sub(r"\$\$(.*?)\$\$", canonical_display, old, flags=re.S)
new = re.sub(r"\$\$(.*?)\$\$", canonical_display, new, flags=re.S)
assert old == new, "Unexpected non-presentation difference"
for name in ("r3", version):
    path = study / f"ADDITION_{name}.qmd"
    print(path.name, hashlib.sha256(path.read_bytes()).hexdigest())
print("PASS: exactly the same prose, section targets and mathematical tokens after presentation repairs")
