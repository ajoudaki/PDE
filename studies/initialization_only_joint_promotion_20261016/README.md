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
No further integration is pending; changes to the paper require a separate
request.
