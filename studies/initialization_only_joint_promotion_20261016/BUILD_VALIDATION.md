# Final proposed-edition validation

The final candidate is **r6**. This record concerns the isolated proposed
edition, not a live book change or a whole-book scientific audit. Complete
HTML, PDF and editable-LaTeX renders, followed by three independent XeLaTeX
passes on the packaged export, all returned exit code zero. The validation
wrapper also returned zero. The separate final
[integration review](INTEGRATION_REVIEW_r6.md) is **ACCEPT**, with no
required corrections.

## Reproduction and environment

Before live promotion, a fresh snapshot was assembled from the repository
root with the following commands. These are historical proposal-build
instructions: after promotion, the live chapter already contains the
addition, so the guarded assembler must not be rerun on that chapter.
The live-build commands and evidence are recorded in the study README.

```sh
python studies/initialization_only_joint_promotion_20261016/assemble_candidate.py --round fresh_round
python studies/initialization_only_joint_promotion_20261016/validate_edition.py --round fresh_round --quarto /tmp/pde-compression-quarto.CoMrum/quarto-1.8.27/bin/quarto --chromium /tmp/radial-viewer-browser/browsers/chromium_headless_shell-1161/chrome-linux/headless_shell
```

Replace `fresh_round` with an unused lowercase round name.
The scripts refuse to overwrite prior packets or validation runs. The
tool paths are local transient installations; a reproduction elsewhere
must supply equivalent tools. Versions used were Quarto 1.8.27, Chromium
134.0.6998.35 and XeLaTeX from TeX Live 2022/dev/Debian. No new package was
installed. Chromium required approved sandbox escalation. XDG caches/data
were directed into the study's generated run, not the user's home.

The standalone snapshot contains all 144 tracked current `docs/` and `code/`
inputs, with only the reviewed candidate replacing Chapter 9. The full
Quarto project was rendered with `--no-execute`, separate output trees,
and JSON/console logs. There is no newly proposed production code, empirical
result or experiment recipe requiring a separate reproduction campaign.

Final evidence is under
`data/generated/initialization_only_joint_promotion_20261016/r6/`:

| Check | Exit | Seconds |
|---|---:|---:|
| Complete HTML edition | 0 | 78.05 |
| Complete PDF edition | 0 | 181.49 |
| Complete editable-LaTeX export | 0 | 132.47 |
| Standalone XeLaTeX pass 1 | 0 | 14.85 |
| Standalone XeLaTeX pass 2 | 0 | 14.90 |
| Standalone XeLaTeX pass 3 | 0 | 14.90 |

`validation_logs/results.json` records every exact argument, working directory,
exit code and elapsed time. The final results are `bundle_mismatches=[]`,
`warning_scan={}`, and all frozen source hashes unchanged. The sole declared
source-bundle exclusion is the Git-only `docs/.gitignore`, which remains
covered by the frozen-source hash check. The established bundler deliberately
omits hidden files. All scientific and code source bundle hashes match.

Artifact SHA-256 values:

- `artifacts/pdf/DTDL.pdf`:
  `ae49aa0dbb991fcbbf2132fa8bde26939ec5ebbb0190980a6db199a70c2f9706`
- `artifacts/latex/book-latex/DTDL.tex`:
  `efcb2dc1f97d2c94973e4c098cf174eabb0e7e683d9330930b2292fe040fba2f`
- `artifacts/latex/book-latex/DTDL.pdf`:
  `40e09b8517a0d961a16ca206f2c0a7411f661c65d07ef3fa2353f788a7c0f506`

## Interpretation and preserved evidence

The warning scan checks unresolved references/citations, empty hyperlinks,
duplicate identifiers and fatal errors. An empty critical scan is **not**
a claim that the large pre-existing book has no typographic warnings.
The integration reviewer inspected the actual new source, HTML/PDF/LaTeX,
links, tables, equations and preservation separately. All 104 new HTML
displays passed at both desktop widths; all 35 new PDF pages were visually
inspected and raster-matched the standalone LaTeX output. The new TeX scope
has 57 deprecated `\\rm` warnings and two recoverable `split`-to-`aligned`
diagnostics; their displays were verified readable. These are disclosed
nonblocking limitations, not an assertion of a warning-free build.
General mobile-layout
and whole-book visual certification are not claimed.

Before the final full render, the coordinator's chapter-only preflight
checked all 104 new displays at 1440px and 1280px, with no visible-text/tag
collision or column overflow. Actual screenshots of repaired formulas
were inspected. Final-edition checks by the fresh integration reviewer are
independent of that preflight. Neither substitutes for the complete
scientific reviews of r3 or the exact presentation correspondence checked
by `check_presentation.py --round r6`.

Earlier rejected presentation packets, their complete reviews and failed
helper outcomes remain preserved; see `CORRECTIONS.md`. In particular the
r3 wrapper's wrong export-path assumption and subsequent dotfile mismatch
are not relabelled as successful checks. The final helper fixes those
validation issues explicitly. The final proposed source has no study,
historical report or paper dependency.

The final coordinator comparison against all 144 original maintained
inputs found no differences. Live book and code remain unchanged at
HEAD `99f81da53ffd64ad8d27ce89a45e3232b4eceb90`; pre-existing unrelated
worktree changes are preserved. No Git mutation was performed.
