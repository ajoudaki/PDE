# Joint initialization-only compilation: promoted to Chapter 9

## Scope and authority

Requested on 2026-10-16: assemble the current Taylor and Harmonic
initialization-only results into one joint study for promotion to the
maintained Quarto book. The user thereby places the final positive proofs
in `taylor_local_rollout_initialization_20261016` and
`harmonic_initialization_clock_20261016` in scope. Superseded Taylor
local-rollout attempts are not scientific inputs. Current `docs/`, the
maintained `code/` source tree for the standalone edition, shared instructions,
and required skills are permitted. No other studies or archived book material
are inputs; the paper is not a scientific dependency of this package.

The candidate must retain each method's observable domain, retained-state
powers, small-label/activation/data assumptions, complete-trajectory and
endpoint contract. Setup work, peak setup memory, working precision,
retained fixed-coefficient precision, evaluator resources, statistical
width gates, and numerical runtime integration are distinct claims.
The preparation request authorized no new research campaign, training
experiments, paper edits or live integration. On 2026-10-16, after receiving
the concrete reviewed r6 package, the user explicitly replied **"I approve"**.
This authorizes promotion of that unchanged package into the book; paper
edits and unrelated repository changes remain outside scope.

## Work and promotion gates

Coordinator `/root` owns candidate assembly, this record, source mapping,
and verification. The fresh selector's [decision](SELECTION.md) is MERGE
inside Part II, Chapter 9, **Efficient initialization of the selected
models**, under **Stable compilation from initialization**. No new chapter
or part is proposed. Two different fresh complete scientific reviewers have
passed the frozen mathematical candidate and all necessary dependency bodies.
A separate fresh integration reviewer has accepted the final presentation
round and its complete proposed edition. Prior internal verdicts do not substitute
for these gates. All review assignments, hashes, and original reports will
be retained here. Generated isolated edition and render outputs belong in
`data/generated/initialization_only_joint_promotion_20261016/`.

Status: **promoted; correspondence and rebuild checks passed**. Final presentation
round r6 passed full edition validation and a fresh complete integration
review with no required corrections. The two complete scientific reviews
cover r3's mathematics, preserved exactly through r6's presentation changes.
Round r1's two complete reviews required a localized source-encoding fix;
their reports and inputs are preserved. Round r3 passed both complete
scientific reviews; its separate integration review required presentation
repairs; a complete r4 review found additional desktop reflows, now repaired
without mathematical changes in r5/r6. [Corrections](CORRECTIONS.md)
records the exact correspondence. The approved r6 chapter has now been
applied byte-for-byte to `docs/08b-trajectory-compression.qmd`; all other
maintained book/code inputs remain unchanged.

## Promoted addition and source provenance

The joint proposition preserves the original all-time `Y/n` error and
retained-coordinate rates. It supplies both methods from one origin-clock
recurrence with zero dense physical-time steps and `n^(2+o(1))` setup bit
work and peak bit memory at separately fixed parameters. Taylor retains its
declared-panel scope; Harmonic retains the whole sphere. Evaluator costs,
Harmonic's growing-list probability gate, temporary precision and exact-real
runtime semantics are explicitly separate. There is no new claim about
finite-precision infinite-time integration or an implicit near-linear
finite-bit compiler.

The self-contained new book text is assembled from:

- [Proposition and scope](COMPILER_STATEMENT.qmd), coordinator;
- [Shared clock and rounded coefficient proof](CLOCK_PROOF.qmd),
  `/root/joint_init_clock_author`;
- [Taylor and Harmonic source adapters](SOURCE_ADAPTERS.qmd), coordinator;
- [Shared rational assembly and nonlinear transfer](ASSEMBLY_PROOF.qmd),
  `/root/joint_init_assembly_author`;
- [Combined cost ledger and conclusion](COMPILER_COMPLETION.qmd), coordinator.

Research inputs are only Taylor's final `STABLE_RESULT.md`,
`CLOCK_CONSTRUCTION.md`, `ROUNDING_CLOCK_JETS.md`, `STABLE_ASSEMBLY.md`, and
Harmonic's `RESULT.md`, `FINITE_NODE_CLOCK.md`, `SPATIAL_RECONSTRUCTION.md`,
`WHOLE_SPHERE_ASSEMBLY.md`, in the two explicitly authorized studies above.
They are translated into current book dependencies; the proposed book text
contains no dependency on those studies or the paper. The supplied-dense
and implicit exact-real rollout results already in the book are preserved.

The current frozen [addition](ADDITION_r6.qmd),
[complete proposed chapter](CANDIDATE_r6.qmd), and
[input hashes and scoped replacements](INPUTS_r6.json) identify the final
presentation round r6. The unchanged mathematical content was reviewed under
the [r3 scientific input hashes](INPUTS_r3.json) and
[neutral scientific review assignment](REVIEW_ASSIGNMENT_r3.md);
see full [review A](SCIENTIFIC_REVIEW_r3_A.md) and
[review B](SCIENTIFIC_REVIEW_r3_B.md). The
[integration assignment](INTEGRATION_ASSIGNMENT_r6.md) defines the final
independent review's distinct old/new reading scope. Its complete
[integration report](INTEGRATION_REVIEW_r6.md) accepts the package.
[Build validation](BUILD_VALIDATION.md) records successful full HTML, PDF,
editable-LaTeX and standalone recompilation checks, together with the
actual nonblocking rendering limitations. User approval of this concrete
r6 addition was received before any live book edit.
`assemble_candidate.py --round <fresh-name>` recreates a fresh proposed
edition from the pre-promotion maintained sources and the five modules,
without editing the live book. It refuses to overwrite earlier review
packets or runs. After promotion, the maintained chapter already contains
the addition; do not rerun this historical assembler on the promoted chapter.
Rebuild the current book directly instead.

Entry HEAD: `99f81da53ffd64ad8d27ce89a45e3232b4eceb90`.
The shared index was empty; pre-existing dirty files and untracked studies
are preserved. The promotion transaction includes only the approved
chapter and this joint study's source/review records, never unrelated edits
or generated products.

## Approved live integration

Immediately before application, all 144 maintained dependencies matched
the r6 manifest. The coordinator and a scoped mechanical checker,
`/root/joint_promotion_correspondence`, checked the correspondence. After
application, the live chapter is byte-identical to `CANDIDATE_r6.qmd`,
SHA-256 `c47b83939a6eced21e93b0feffb78b4fd191bd3bed03733b49d74b19974c4877`.
All six reviewed contextual replacements occur exactly once; the other
143 maintained inputs remain at their reviewed hashes. No mathematical
change, new dependency or additional scope was introduced.

Fresh full-project builds from the promoted sources completed under
`data/generated/initialization_only_joint_promotion_20261016/promotion.7XGUkN/live/`.
The prior complete scientific and integration reviews remain attached to
the identical approved text. No paper source or PDF is changed by this task.

The first direct live HTML invocation failed before rendering because
Quarto could not read an inherited cache directory,
`docs/.quarto/quarto-session-temp5c25a09e88bc581b`, owned by another user.
Its failed console log remains in `promotion.7XGUkN/html.console.log`.
No permissions, ownership or cache contents were changed. Instead, the
144 tracked `docs/` and `code/` inputs were copied (not the repository or
Git metadata) into `promotion.7XGUkN/live/edition/`. Both the live files and
the clean source snapshot match every reviewed expected hash, with the
approved candidate hash substituted for Chapter 9.

The live-source rebuild uses Quarto 1.8.27 and the same Chromium/XeLaTeX
environment as the passing r6 validation. From the clean `edition/docs/`,
for each of `html`, `pdf` and `latex`, the command is:

```sh
/tmp/pde-compression-quarto.CoMrum/quarto-1.8.27/bin/quarto render . --to FORMAT --no-execute --output-dir RUN/FORMAT --log RUN/FORMAT.jsonl --log-format json-stream
```

Here `RUN` is the absolute `promotion.7XGUkN/live` path above, and `FORMAT`
is replaced by the corresponding format. `QUARTO_CHROMIUM` points to
`/tmp/radial-viewer-browser/browsers/chromium_headless_shell-1161/chrome-linux/headless_shell`;
`XDG_CACHE_HOME` and `XDG_DATA_HOME` are respectively `RUN/cache` and
`RUN/xdg-data`. Each combined output is retained in `RUN/FORMAT.console.log`.

All three full-book renders completed successfully (the fail-fast,
pipefail-enabled build loop returned zero). Final checks found no blocking
reference/citation/identifier/build errors and no source-bundle mismatches
in HTML, PDF or LaTeX. All 109 new HTML targets and LaTeX labels are present.
The rebuilt HTML chapter is byte-identical to the independently inspected
r6 artifact. The editable-LaTeX document body is also byte-identical; the
only export difference is the order of independent theorem declarations
in the preamble. The PDF retains the reviewed 1,844-page count. Known
nonblocking typography warnings remain as recorded in the r6 report;
no warning-free or new whole-book proof audit is asserted.

Final artifact SHA-256 values:

- HTML chapter: `b9bc8d00dde8edb70c02c76cd32773ff7d8c900bab1b960298e3130c4835f224`.
- PDF: `d7c55b9b08ac6e5686d5d29685b4df33606c756284e275adb34c2a2b2d4c78ae`.
- Editable LaTeX: `f6c6d58e8147583e6d54a8bbcae1f52a951bddd32ded7b0ee1f580f498bf127d`.

The final maintained-file check still matches all 144 expected hashes
(the approved candidate for Chapter 9, the unchanged reviewed hashes for
every other input). `git diff --check` passes for the promoted chapter.
The scoped promotion commit is identifiable in this file's Git history
by message **Promote stable initialization-only compilation for Taylor and Harmonic**.
The initial all-staged whitespace check reported existing trailing spaces
and final blank lines in frozen review packets and historical build notes.
Those evidence files are retained byte-for-byte to preserve their reviewed
hashes; the promoted chapter's changed lines and this current record pass
the scoped whitespace check. This is an evidence-formatting limitation,
not a changed scientific input or a failed book build.
Book integration is complete.

## Paper integration (authorized continuation)

The user subsequently requested integration of these established results
into the compression paper. This is a continuation of the same result's
integration, not a new research direction. The scientific source is now
the maintained Chapter 9; active `paper/` sources are explicitly in scope.
No archived paper, other study or new experiment is an input.

Coordinator `/root` owns all live manuscript edits. A scoped proof author
prepares `PAPER_COMPILATION.tex` and `PAPER_PROOF_MAPPING.md` here; a separate
reader inventories current interfaces in `PAPER_INTERFACE_MAP.md`. Neither
edits the live paper. The adaptation must keep existing theorem bounds,
the two exact-real rollout routes, empirical provenance and all new
finite-bit qualifications distinct. Paper integration and its scoped checks
are complete; book text is unchanged.

Entry HEAD is `108d315b740d8ac2d5d25947cadc4af7b42ed57f`. The pre-existing
129-page `paper/main.pdf` modification is preserved with the complete active
TeX sources and bibliography under
`data/generated/initialization_only_joint_promotion_20261016/paper-integration.04V4lX/before/`.
Unrelated worktree changes remain untouched. No new Git commit or push is
requested for this paper-integration turn.

### Assembled paper and checks

The adaptation is in `paper/compact_initialization_only.tex`, with the main
statement `cp:initialization-only` (Proposition 2.3) and its proof in Appendix I.
`PAPER_PROOF_MAPPING.md` maps every component to the established chapter and
the reused in-paper proofs. The draft `PAPER_COMPILATION.tex` has SHA-256
`01eed3ed7192e1142f8be3bfb7653ca8f098c54a05cf2ec02ddc12124e5a44d3`;
the live module differs only by a final blank line and has hash
`03cb5fde66659223c8297afef39e3ac6ddda699197a6f736002a402d11764fa3`.
No study/book citation supplies a missing mathematical proof in the paper.

The main text, selected-model interface, appendix roadmap and old rollout
section now distinguish the new finite-bit, zero-dense-step compiler from
the existing exact-real rollout alternatives and from the generic
existence-only jet statement. Experiments are explicitly still rollout-based.
No experiment, figure, bibliography, or established book file was changed.

From `paper/`, the build command was:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  -outdir=/home/amir/Codes/PDE/data/generated/initialization_only_joint_promotion_20261016/paper-integration.04V4lX/build main.tex
```

It exited zero and produced 146 pages (main paper through page 17,
appendix from page 18). The final log has no undefined references or
citations, duplicate labels, overfull or underfull boxes. Existing
nonblocking warnings about `\atopwithdelims` and adjusted float placement
remain. A source scan also found no duplicate or unresolved labels.
Pages 8, 89 and 103 were rendered and visually inspected: the new main
table, appendix opening and cost ledgers fit without clipping or large gaps.

Bytewise preservation checks found all ten untouched TeX modules identical
to the entry snapshot. All six labelled headline size/error/width equation
environments and the old four-row rollout table are unchanged. The book
chapter remains at SHA-256
`c47b83939a6eced21e93b0feffb78b4fd191bd3bed03733b49d74b19974c4877`.
The new compiler keeps the explicit additional Harmonic finite-list gate,
supplied-evaluator costs, local precision qualifications and exact-real
runtime semantics; it does not strengthen the runtime integration contract.

Two fresh independent readers, `paper_origin_independent` and
`paper_transfer_independent`, checked the complete new module and
main-text interface against the frozen current chapter and the reused
paper proof bodies. Their input snapshot is
`paper-integration.04V4lX/review-input/` in this study's generated directory.
Neither received this record, prior reports or study history. Their reports,
[PAPER_AUDIT_ORIGIN.md](PAPER_AUDIT_ORIGIN.md) and
[PAPER_AUDIT_TRANSFER.md](PAPER_AUDIT_TRANSFER.md), both return scoped PASS,
with no required correction. The coordinator read both reports completely
and verified their frozen hashes against the live sources. These are
scoped checks of the paper addition and its dependencies, not a new
whole-paper proof audit. The second review also executed exact-rational
selector, metric and rounding-margin spot checks; the coordinator inspected
and reran that check successfully (exit zero). These support, but do not
replace, the mathematical proofs.

The reviewed source files remained unchanged after freezing. After checking
that the pre-existing PDF still matched the saved entry snapshot, the new
compiled PDF was published as `paper/main.pdf`. Its SHA-256 is
`8dc55b552690f4b81085db900a8f5d432f52bcdae64e47e159a4803cda90749c`.
The two report hashes are respectively
`eedd55d0115214580070deb96432bf33cc24d421431c4fd4bf4bea5e2f0ad226`
and `30d9b9c5f4f949fdc75c1f8005b93a175cdc83a9f1b6ac09e5b6286f346f2b74`.
The original 129-page PDF remains recoverable in `before/`. The updated
paper README records the current build and supersedes its stale 122-page
publication/pending-experiments description without altering experiments.
No Git staging, commit or push was performed in this integration turn.
