# Independent integration review — frozen r5

## Verdict

**REQUIRES CORRECTION; integration acceptance is blocked.** The complete assigned integration review is finished. One required correction remains: the HTML input-bit-length equation has a visible equation-number collision at both requested desktop widths and intrudes into the contents sidebar at 1280 pixels. The source mathematics need not change to repair it.

The final HTML, PDF and editable-LaTeX builds succeed; source preservation and bundle checks pass. I found no additional required correction in the assigned scientific integration scope. This is neither a fresh whole-book proof audit nor a certification of material outside that scope. No required input was missing.

## Independence and exact coverage

Reviewer: isolated integration agent `joint_init_integration_r5`, distinct from the authors, assembler, selector and scientific reviewers. I used the neutral assignment, frozen r5 inputs and their specified frozen source/render trees, current assembly/validation scripts, and required process/skill instructions. I did not read the study README, author modules, source studies, prior packets or reviews, selection/scientific-review findings, Git history, or live scientific sources. Operational messages about artifact availability and browser loading did not supply a scientific verdict. I made no changes to frozen or established inputs.

I read completely:

- `INTEGRATION_ASSIGNMENT_r5.md`, `ADDITION_r5.qmd` lines 1–2110, the manifest and all six before/after replacements, and both `assemble_candidate.py` and `validate_edition.py`.
- Frozen `edition/docs/index.qmd`, `edition/docs/notation.qmd`, and `edition/docs/_quarto.yml`.
- The canonical-notation skill and its neural-network reference, the rigorous-mathematics skill, and repository isolated-review/promotion process rules. These informed the notation/interface checks, not an expansion into other studies.

Scientific reading in `CANDIDATE_r5.qmd` was precisely:

| Lines | Coverage |
|---|---|
| 1–246 | Chapter setup and headline theorem through the initialization/fitting boundary |
| 4601–5388 | Complete selected-dynamics section |
| 5389–5904 | Complete original initialized-jet/compiler, Harmonic and Taylor constructions |
| 5905–7396 | Complete original efficient-setup section |
| 7397–9506 | Entire new addition, exactly corresponding to addition lines 1–2110 |
| 10029–10076 | Complete final headline assembly |
| 662–759 | Necessary additional source-coefficient definitions, including the kernel and finite source set |
| 2046–2334 | Necessary additional finite-panel domain lemma/proof and public-bound reduction |
| 3219–3255 | Necessary additional polynomial-width source-gate setup |
| 3298–3385 | Necessary additional finite-source statement and opening proof context; not its whole proof |

The six replacements occur exactly once each, starting at candidate lines 15, 20, 226, 243, 7383 and 10038; their surrounding text was read. The unread old scientific complement is **247–661, 760–2045, 2335–3218, 3256–3297, 3386–4600, and 9507–10028**. The immediate rendered entry into the last range was inspected only as placement context. Other frozen book chapters and maintained code were hash-checked, not scientifically read. There is no maintained-code/API modification or empirical performance claim requiring a code execution audit here.

For rendered material I inspected the actual new HTML section, its hierarchy, all 104 display equations and 142 local/relative links through rendered-DOM checks, and targeted screenshots of the theorem/table and potentially wide equations at 1440×1000 and 1280×1000. I visually inspected every PDF page 991–1025, covering the entire addition and both adjoining boundaries. I read the editable export's new section at `DTDL.tex` lines 58683–60862 completely, with immediate boundary context. I read `results.json` and the complete final HTML/PDF/LaTeX render console logs; the lengthy standalone recompile logs were scanned in full programmatically for critical diagnostics, with final-pass opening/closing and diagnostic context inspected directly. This is not a claim to have manually read every unrelated whole-book warning.

## Required correction R1: HTML equation collision

**Location:** `ADDITION_r5.qmd` lines 1233–1239; candidate lines 8629–8635; ID `eq-initonly-rational-input-bits`, rendered equation (212).

The nested `aligned` expression puts the first row in an unmarked alignment column and begins the second row with `&+`. Consequently the second row is shifted right instead of continuing beneath the first. At 1440 pixels, the final `log(1/η)` and closing bracket visibly overlap `(212)`. At 1280 pixels, the right-hand terms and bracket also extend into the right contents-sidebar region. This is an actual visible-text collision, not merely overlap between large KaTeX container boxes. The rest of the 104 displays produced no equation-number text collision in the same scan, and no KaTeX parse errors occurred.

Evidence:

- [1440-pixel screenshot](/home/amir/Codes/PDE/data/generated/initialization_only_joint_promotion_20261016/r5/integration/1440-eq-initonly-rational-input-bits.png)
- [1280-pixel screenshot](/home/amir/Codes/PDE/data/generated/initialization_only_joint_promotion_20261016/r5/integration/1280-eq-initonly-rational-input-bits.png)
- [Rendered-text measurements](/home/amir/Codes/PDE/data/generated/initialization_only_joint_promotion_20261016/r5/integration/browser_checks.json)

Required remedy: repair this equation's local alignment/line breaks, preserving its mathematical expression and ID, then render and inspect the corrected artifact at both widths. Consistent left alignment of the two rows is a plausible minimal repair, but its output must be checked. No redesign of shared mobile styles is requested. The r5 artifacts remain frozen and unmodified. A corrected frozen revision needs renewed integration review; any accompanying scientific change also requires renewed scientific review.

## Scientific integration and preservation

The new section is placed coherently under efficient initialization in Chapter 9, after the exact-arithmetic rollout setup. Its comparison table, proposition, clock/source lemmas, adapters, rational assembly and completion argument form a readable hierarchy. Its approximately 35 PDF pages are substantial but proportionate to the new compiler claim and the existing chapter. It does not simply restate the old existence construction or silently turn the old exact-arithmetic rollout into a bit-complexity theorem.

The integration checks found the following distinctions explicitly maintained:

- Canonical residual `r=f-y`, physical time, and the established `1/n` and `1/sqrt(n)` normalizations remain consistent. The relation `c_C=-r_C` is explicit where old and new interfaces meet.
- Finite-bit initialization compilation is distinguished from subsequent exact-real selected dynamics. The all-time and endpoint statements do not claim indefinitely rounded numerical integration.
- Dense initialization-based clock samples are not positive-time dense training steps. Temporary source-series data are charged and discarded rather than hidden in retained storage.
- Taylor's predeclared finite-panel table is distinguished from Harmonic's retained full first-layer matrix and ability to evaluate unseen sphere inputs. Evaluator, supplier, certificate and retained-data costs are not silently free; bit-length assertions concern the compiled fixed entries, not arbitrary real data.
- Rational selection/rank decisions are made on rounded rational inputs, not by an oracle for exact rank of arbitrary real matrices. Exact intermediate adjoint/metric identities are kept separate from the controlled defects relative to the unrounded dense reference and final rounded arrays.
- The Harmonic growing finite-list probability gate is stated in addition to the original sphere event; its eventual-width qualification is not conflated with Taylor's polynomial gate. Original retained-dimension powers, including the fourth power of the label/width/gap factor, remain intact.
- The six replacements appropriately narrow old finite-precision disclaimers and identify the new compiler separately. They preserve the original headline theorem's scientific scope and the distinction between existence, exact-arithmetic setup and bit-cost compilation.

Removing the unique addition and reversing the six unique replacements reconstructs the original chapter byte-for-byte at the manifest's SHA-256. Every frozen source hash matches its expected value (candidate substituted only for the chapter), and every distributed HTML/PDF/LaTeX source bundle matches; the intentionally undistributed `docs/.gitignore` is excluded from the latter check. Thus older scientific text outside the six explicit replacements is preserved exactly, including unread older sections.

## Render/build outcomes

The actual final results record exit code 0 for HTML, PDF and LaTeX renders and all three standalone XeLaTeX recompilations. Tool versions were Quarto 1.8.27, Chromium 134.0.6998.35 and XeLaTeX/TeX Live 2022. The first standalone pass reports unresolved references, which clear on subsequent passes; the final pass has no undefined-reference/citation or LaTeX-error diagnostic in the critical scan. The validator's `warning_scan` is empty, but **this is not a warning-free build**: the whole-book final recompile contains 241 overfull-box warnings and additional underfull/deprecated-command diagnostics. These do not justify certifying or repairing unrelated old content. No overfull diagnostic mapped to the inspected new LaTeX source interval in the scan.

All 109 new IDs occur once as actual HTML `id` attributes and once as LaTeX labels. All 142 links in the new HTML section resolve to their local or bundled target. Native theorem/proof and equation structures render, the section navigation is coherent, and the comparison table is readable at both widths (749- and 678-pixel content widths respectively). No display text leaves the overall viewport; that fact does **not** excuse R1's collision with the equation number/sidebar inside the viewport.

The entire new primary-PDF section is readable: no missing equations, clipped table entries or lost qualifications were observed. The table uses somewhat more than the ordinary text width but remains within the page. The editable export contains the complete addition and compiles successfully; the entire extracted text of its final recompiled PDF is identical to the primary PDF's extracted text. The distinct PDF hashes therefore are not treated as a content discrepancy. I did not perform a whole-book visual comparison.

Optional editorial improvements, not acceptance gates: remove duplicated wording such as “Equation Equation” before native references, and consider local line-break polish for a few awkward but readable PDF math breaks. These do not affect the mathematical reading or replace R1.

## Hash record

All values below are SHA-256 of actual reviewed files. Paths in the first table are relative to the study except frozen `docs/` entries, which are relative to `r5/edition/`.

| File | SHA-256 |
|---|---|
| `INTEGRATION_ASSIGNMENT_r5.md` | `c432043ac1c9048180dac0563fd71bc0ecc68a49ad0ed6e933613f02a7797fae` |
| `INPUTS_r5.json` | `11284ee2ca24f3544f53cf690dac4be17e101a8b124e180447cdc3da799c4dfc` |
| `ADDITION_r5.qmd` | `3aff8976b301e0d0fc263ab8b5658c4fb2f810bbfaeef7d8d26186d03bce719c` |
| `CANDIDATE_r5.qmd` | `c61d695ec9508a721e19d4223d764bfacf79114bb95852c2a76049044312c47e` |
| Reconstructed original chapter | `4b18d60c47f760e91d0077182b56c97484697753937c814d64264d52df2d03aa` |
| `assemble_candidate.py` | `4034c2970681209c37e8e2e10999bce06c2a1f5bf0aa7d921b00992b12ca3040` |
| `validate_edition.py` | `013f7c3f0b1966d0ab35bbdec33cc0c2ebef4ff5609ffef05edc883506984e18` |
| `docs/index.qmd` | `8246e044093b241d51b5eb964d65932dbe5d4e7f97a61f1389c9f16eb5402a68` |
| `docs/notation.qmd` | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |
| `docs/_quarto.yml` | `3c49bb339e9a920ae11a3504d92cd8f4ad635ad68ecf339adf9ec290edb191c7` |

Final outputs, relative to `r5/`:

| File | SHA-256 |
|---|---|
| `artifacts/html/08b-trajectory-compression.html` | `43a69c6e58e4690e07cdd57e60efdcec8fd44825f7813996f7bd1d2a0bf41cd8` |
| `artifacts/pdf/DTDL.pdf` | `05502d4f3d24297f7fc2ca9a319a5facbe8a22a5e0591ce8e3bba6ebd2d56a5c` |
| `artifacts/latex/book-latex/DTDL.tex` | `7198f0aa8467f688e61ad7594a24c6f837f2f6225fa24e2b8661298d1f76b77c` |
| `artifacts/latex/book-latex/DTDL.pdf` | `cad09c1a3e3d3f70c9563f116f53ceee55dfdb4be6d848d6424def5f5bba42b4` |
| `validation_logs/results.json` | `f56a52f4e2eb5910fdad7dc07f01d9d8f8b0e834fbf6af27141f9a55b702e12b` |

The six console-log hashes and their diagnostic summaries are recorded in [final_checks.json](/home/amir/Codes/PDE/data/generated/initialization_only_joint_promotion_20261016/r5/integration/final_checks.json). The input reconstruction and individual replacement records are in [source_checks.json](/home/amir/Codes/PDE/data/generated/initialization_only_joint_promotion_20261016/r5/integration/source_checks.json).

## Reproducible inspection record

Reviewer scratch is confined to `data/generated/initialization_only_joint_promotion_20261016/r5/integration/`. The principal commands/checks were:

```text
node data/generated/initialization_only_joint_promotion_20261016/r5/integration/check.cjs
pdftotext -layout <r5>/artifacts/pdf/DTDL.pdf <r5>/integration/pdf.txt
pdftoppm -f 991 -l 1025 -scale-to 950 -png <r5>/artifacts/pdf/DTDL.pdf <r5>/integration/page
pdftotext -layout <r5>/artifacts/latex/book-latex/DTDL.pdf <r5>/integration/latex-pdf.txt
node data/generated/initialization_only_joint_promotion_20261016/r5/integration/final_checks.cjs
```

Here `<r5>` denotes the study's generated r5 directory, not a shell variable used for destructive operations. `check.cjs` uses the supplied Playwright installation and Chromium executable, loads the actual file URL with `domcontentloaded`, waits for actual KaTeX readiness and fonts, and inspects text ranges rather than relying on whole-equation boxes. Screenshots and the 35 inspected PDF-page images remain in scratch. Browser launch required sandbox approval; no assets were installed or substituted. The final checks were made after all render/recompile processes completed.

Completion: full assigned reading, preservation, interface, render and final-log scope completed. **One required formatting correction; r5 is not accepted for integration.**
