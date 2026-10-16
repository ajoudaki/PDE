# Independent integration review of the frozen r3 edition

Reviewer: `/root/joint_init_integration_r3`. Date: 2026-10-16.

## Verdict and completion

**REQUEST CHANGES — integration is not accepted.** Two presentation corrections are required: two HTML displays overlap their equation numbers, and four PDF/LaTeX section references have empty reference text and suppressed links. These are observable defects in the actual completed outputs, not scientific objections inferred from a build warning alone. Both are described precisely below. No scientific change is requested by this report.

The assigned source review and render inspection are complete. The coordinator confirmed that all three Quarto renders and all three standalone XeLaTeX passes had finished before this verdict. I inspected the final actual records and artifacts myself. Successful render exit codes do not remove the defects found by inspecting the output. A corrected frozen packet needs a fresh complete integration review; a scientific change would additionally reopen the scientific review gate.

## Isolation and actual read coverage

I received the neutral `INTEGRATION_ASSIGNMENT_r3.md` and worked as a fresh isolated integration reviewer. My identity differs from the authors and selector recorded in `INPUTS_r3.json`, and from the separately assigned scientific reviewers. I did not read the study README, earlier versions, source studies, author modules, selection reports, scientific-review reports, prior verdicts, project history, or live scientific sources. The coordinator supplied only operational completion information and permitted the mechanical continuation script and its logs. There was no exposure to another reviewer's findings.

I read and applied the complete canonical-notation skill, its neural-network reference, and the rigorous-mathematics skill. I also read the repository's scoped-delegation/isolation rules and the independent scientific/integration-review requirements in `RESEARCH_WORKFLOW.md`; I did not perform author startup.

Scientific source coverage, using `CANDIDATE_r3.qmd` line numbers:

- Lines 1–246: chapter introduction, setup, headline theorem, qualifications and proof architecture, stopping before the initialization/fitting section.
- Lines 4601–5388: the entire selected-dynamics section, including selection, the portable source interface, the full fitting and comparison proofs, coefficients and inventory.
- Lines 5389–5904: the full original initialized-jet compiler, Harmonic construction and Taylor construction.
- Lines 5905–7396: the entire original efficient-initialization section, including numerical source construction, both adapters, implicit Gaussian execution and complete work/storage ledgers, stopping at the addition.
- All 2066 lines of `ADDITION_r3.qmd`, corresponding exactly to candidate lines 7397–9462. This includes every statement, proof and cost/evaluator qualification.
- Lines 9985–10032: the complete final headline-assembly section.
- All six old/new replacements in `INPUTS_r3.json` and their exact candidate occurrences, starting at lines 15, 20, 226, 243, 7383 and 9994.
- Complete frozen `edition/docs/index.qmd`, `edition/docs/notation.qmd`, and `edition/docs/_quarto.yml`.

I read `assemble_candidate.py`, `validate_edition.py`, and the subsequently permitted `finish_validation.py` completely. The frozen trees were also processed mechanically for hashes, identifiers, references and rendering; those mechanical checks are not a claim to have read all their scientific content. No additional established scientific dependency was fetched beyond the assigned scope.

Unread scientific complement: candidate lines 247–4600 (the original initialization/fitting, analytic-source, Legendre, dense-fluctuation and polynomial-width proof sections) and the nonlinear-feature-learning proof material at lines 9463–9984 were not audited. I saw the opening of that latter section in the immediately adjacent PDF/LaTeX render context to check the insertion boundary, not its full proof. Other book chapters, the outlook, maintained implementation bodies and reproduction inputs were not scientifically reviewed. The PDF contact sheet includes the immediate old-section context on pages 1024–1025 only for placement. This is not a fresh whole-book proof or visual certification.

## Required corrections

### R1. Two new HTML formulas overlap their numbers

At a standard 1500 × 1100 desktop viewport, the content column is 749 CSS pixels wide. In the actual Chromium render:

| Display | Source location | Actual paragraph width / scroll width | Observed defect |
|---|---|---|---|
| `eq-initonly-parameter-norm` | Addition 213–218; candidate 7609–7614 | 749 / 857 px | The one-line parameter tuple and norm extend past the text column, and equation number (174) lies on top of the norm formula. |
| `eq-initonly-integrable-comparison` | Addition 1809–1814; candidate 9205–9210 | 749 / 790 px | The integral inequality extends past the text column, and equation number (246) lies on top of its final factor. |

The relevant containing elements have `overflow-x: visible`; this is not a safely scrollable formula. The page itself remains 1500 pixels wide, so the absence of page-wide horizontal overflow does not detect the defect. Screenshots `r3/integration/html-parameter-norm.png` and `html-integral.png` show the actual collisions. `browser_checks.json` records the paragraph geometry. The auxiliary text-node collision detector did not identify these collisions and is not the basis for this finding; the screenshot and overflow measurements are decisive.

Required correction: introduce sensible multiline alignment for these two formulas while keeping their mathematical content and identifiers unchanged, then inspect the actual HTML again. The PDF's existing wrapping already makes these formulas readable, so the correction must also preserve that output.

### R2. Four section references disappear in PDF/LaTeX

The book has `number-sections: false`. These four new native section references are exported as `Section~\ref{...}`, whose reference value is empty:

| Addition line | Candidate line | Target | PDF page | Exported TeX warning location |
|---|---|---|---|---|
| 710 | 8106 | `sec-compression-setup-taylor` | 1002 | 59431 |
| 787 | 8183 | `sec-compression-setup-harmonic` | 1004 | 59510 |
| 926 | 8322 | `sec-compression-setup-geometry-cost` | 1006 | 59652 |
| 2014 | 9410 | `sec-compression-setup-geometry-cost` | 1023 | 60759 |

The final standalone console log reports `Package hyperref Warning: Suppressing empty link` at all four locations. I inspected the actual PDF text: page 1002 says “calculation in Section .”; page 1004 says “rules of Section .”; page 1006 says “explicit in Section .”; the final occurrence likewise lacks the identifying text. The HTML references display the target titles correctly, so the chapter HTML link-existence test alone cannot catch this.

Required correction: use explicit descriptive local links to these existing section identifiers, as already used by older chapter passages, or another cross-format named-reference mechanism that works with unnumbered sections. Verify both the rendered reference text and a usable target in the PDF/LaTeX export. Preserve all existing identifiers and the part/chapter hierarchy.

## Source integration and mathematical interfaces

Within the specified scope, I found no additional integration-level mathematical objection. This conclusion does not replace the independent complete scientific reviews.

Placement is appropriate: the addition is a subsection of “Efficient initialization of the selected models,” after the exact-real rollout ledger and before the existing nonlinear-feature-learning section. The HTML DOM confirms that parent section, and the new subsection has a table-of-contents anchor. The book remains in its established three-part structure, with Chapter 9 in Part II. The addition occupies PDF pages 991–1024 and approximately one quarter of the original chapter's source-line count. Its length is substantial but tracks distinct obligations: origin clock, stable finite prefixes, source adapters, rational assembly, transfer and total cost. It does not create a competing chapter or repeat the whole existing theory.

The existing exact-real rollout guarantees remain identifiable and separate from the new supplied-dense, initialization-only bit-cost guarantee. The summaries do not upgrade the existing near-linear implicit-Gaussian initializer to a bit model. The new proposition expressly separates the accuracy of the exact-real autonomous ODE from indefinitely rounded numerical runtime, raw GD, fixed-machine precision and population-limit claims. The same distinctions are retained in all six summary replacements.

The addition preserves the chapter's zero stored-readout initialization, normalized inputs, physical-time convention, loss, mobilities and explicit neuron normalization. Its normalized parameter tuple agrees with the existing field. The residual convention is reconciled explicitly: the older deficit is `c_C = -r_C`, and the cancellation variables change signs consistently. Selected metrics and metric adjoints are typed separately from ordinary dense Euclidean norms.

The new assembly explains the exact intermediate rational pairing and the errors introduced by map/metric/mixer rounding; it does not silently invoke the old exact-isometry hypotheses after rounding. It states the changed initial Gram estimate, retains the strict fitting margin, and constructs a reference with zero comparison initial data. Taylor's first-preactivation table has an explicit update using the original input pairings and a proof-only matrix increment, while Harmonic retains a genuine first matrix. Thus their different passive-input guarantees are visible in both construction and statement.

The retained-state counts include fixed arrays, moving arrays, data and workspace separately from temporary compilation storage. The label/gap powers are preserved before squaring ranks. The extra finite-list probability gate for Harmonic's growing quadrature list is explicit and does not claim a polynomial whole-sphere onset. Evaluator and real-data access costs are charged; arbitrary real retained data are not asserted to have finite descriptions. The logarithmic retained-entry claim is limited to compiled fixed numerical coefficients, and the metric inverse is a runtime solve rather than a falsely short stored rational inverse.

## Preservation, artifacts and actual checks

`r3/integration/check_sources.py` removes the unique exact addition and reverses each of the six replacement strings exactly once. The resulting original chapter has SHA-256
`4b18d60c47f760e91d0077182b56c97484697753937c814d64264d52df2d03aa`, exactly the manifest's original hash. Thus there are no undeclared changes to older chapter text. The candidate and frozen chapter hashes match, and all 144 frozen docs/code source hashes match their expected values. This establishes byte preservation, including the scientifically unread complement, without claiming its re-review.

The same script parses the complete rendered chapter HTML, resolves local file/fragment links, and checks new identifiers. It found no duplicate chapter HTML IDs, no broken local chapter links and no missing new identifiers. Native theorem and equation links resolve in HTML. The actual browser found six new theorem blocks (one proposition and five lemmas), six proof blocks, no KaTeX error elements, no unrendered math elements and no page JavaScript errors. The proposition table and sampled metric/assembly/completion layouts are readable apart from R1. Screenshots and machine outputs are retained under `r3/integration/`.

I inspected the complete new PDF span through contact sheets covering pages 991–1024, adjacent old/new context through page 1025, and full-resolution opening/table pages 991–992. Targeted PDF text inspection confirmed R2. A bounding-box scan of pages 991–1025 found all extracted words between approximately 81.73 and 530.69 points on 612-point pages, with no text outside the broad safe margins. This scan does not prove absence of every glyph collision; the visual checks supply the layout evidence. The final standalone PDF's extracted new-section text is identical to the Quarto PDF's corresponding text.

I inspected the editable export's new-section boundaries, theorem/table construction, relevant equation and section-reference expansions, and completion proof. It is a standalone `DTDL.tex` under `artifacts/latex/book-latex/`. The new addition spans export lines 58683–60814 approximately; the next established section begins at line 60816. Theorem/proof environments are present and terminate before the next older section.

The recorded Quarto commands were full-project `quarto render . --to html`, `--to pdf`, and `--to latex`, each with `--no-execute`, its own output directory and JSON-stream log. They all returned 0 (80.7 s, 180.3 s and 133.3 s). Versions are Quarto 1.8.27, Chromium 134.0.6998.35 and XeTeX 3.141592653-2.6-0.999993 / TeX Live 2022/dev/Debian. Each standalone pass used `/usr/bin/xelatex -interaction=nonstopmode -halt-on-error -file-line-error DTDL.tex` in `artifacts/latex/book-latex`; all three returned 0 and produced 1844 pages.

I read the short render console logs and final JSON records, scanned all standalone console logs mechanically, and inspected the final output and all warnings attributable to the new export span. The final log has no undefined references, missing characters or LaTeX errors. It does have the four empty-link warnings above; the validation helper's narrower warning pattern misses them. The final whole-book log also has 241 overfull and 32 underfull box reports, outside the new export span, and repeated old-font-command warnings, including within the addition. These counts are not a whole-book layout verdict. Two new `split` displays provoke amsmath's automatic recovery to `aligned`, at export lines 59345 and 59416; their rendered mathematics is readable.

The original validation wrapper did **not** finish successfully: after the successful renders it looked for `artifacts/latex/DTDL.tex`, whereas packaging placed the file under `book-latex/`. The permitted continuation compiled the actual file successfully. Its final bundle validation also returned nonzero because `docs/.gitignore` is absent from each of the three packaged source bundles. All scientific/book/code source files match; the missing file only ignores Quarto intermediates and `DTDL.tex`. I classify that omission as non-scientific packaging metadata, not loss of maintained scientific content, but do not report a clean helper exit.

Principal diagnostic commands were the retained Python source/link and PDF-bound checks, a Playwright script using the local headless Chromium executable, `pdftotext -layout` and `-bbox`, `pdftoppm`, contact-sheet generation, `sha256sum`, and targeted final-log/export inspection. Initial browser launch under the process sandbox failed with `sandbox_host_linux.cc: Operation not permitted`; the authorized local-browser escalation succeeded. No external scientific source or network data was used. I changed only this report and my assigned `r3/integration/` scratch.

## Exact hashes

All values below were calculated from the actual files, not accepted from a prior report.

| File | SHA-256 |
|---|---|
| `INTEGRATION_ASSIGNMENT_r3.md` | `218181a5c54b508532d99ab20f644cfda5aa27031399dedcea58b6965450cb20` |
| `INPUTS_r3.json` | `7eef47c633cb072f91b993b3edb5f9993150d1f58e28b10632c486c9bb32cd3c` |
| `ADDITION_r3.qmd` | `e32c777248e935bd1a9db4096338fc0c9d4d6f791daf0406cea83d41445d3d58` |
| `CANDIDATE_r3.qmd` and frozen Chapter 9 | `599633a9cf88267b79aaf9812269c2f9759ecbbc4e4eb33d1b8eeb0cbaef6933` |
| Frozen `docs/index.qmd` | `8246e044093b241d51b5eb964d65932dbe5d4e7f97a61f1389c9f16eb5402a68` |
| Frozen `docs/notation.qmd` | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |
| Frozen `docs/_quarto.yml` | `3c49bb339e9a920ae11a3504d92cd8f4ad635ad68ecf339adf9ec290edb191c7` |
| `assemble_candidate.py` | `4034c2970681209c37e8e2e10999bce06c2a1f5bf0aa7d921b00992b12ca3040` |
| `validate_edition.py` | `5712d536984620518748dbacc95f464bccebe456cf35ae466b3e2ae1089b4609` |
| `finish_validation.py` | `a8985a81caab10242586031e68aa8ba7621e24c3539d53362422a025d2c0ea19` |
| Chapter HTML | `0dd3bb37246a41e57cf6b3124748be5ac2a5f9ad1689ac8da78b5bdb65e8a739` |
| Quarto PDF | `16ab67abc42d564f8d1adef4ba1b7c82b5a279f7e4f1f40a42ebde1a03841e63` |
| Editable `book-latex/DTDL.tex` | `9d8ee21a4d5e12517ce213c611f22fa76d4a93cc3af984cc639628efde0946f4` |
| Standalone recompiled PDF | `71cda12b67a0d442a2d9ff46086f006541d5d60e27d66041c512d9a63ee4c329` |
| `validation_logs/results.json` | `b3f408b78e7d78fcaf5288f6da6cd50965b68c9becc36e65b267ad774b2076bd` |
| `validation_logs/completion.json` | `e4da9f877e8cc1320a467bc171c8479f87aa4cf016b182dc6d67eb4939eefde4` |
| `html.console.log` | `8abd333326d910c95cd092f007493884422ffd4ab0b4ebc4d773c15c82642161` |
| `pdf.console.log` | `9de1a7d3e5613b1ea0523620da5085079b0e2e8ef25b66503a3b82fc1a8f2993` |
| `latex.console.log` | `62d839bed7961f310554d3c63894bc46ba0957c540e3e14193a81d97d1d33073` |
| `standalone-recompile-3.console.log` | `593cb7c309c3541b8232f9cb4dc5cd04ad4000030bb075833552b8d93c8b3a0d` |

## Optional maintenance improvements

The two recoverable new `split` environments can use a natively accepted aligned form. This would remove amsmath recovery warnings without changing the mathematics. The validation helpers should discover the actual export location, distinguish packaging metadata from required scientific sources, and inspect empty-link warnings as well as undefined references. These are useful maintenance improvements; they do not substitute for fixing and freshly reviewing R1 and R2.
