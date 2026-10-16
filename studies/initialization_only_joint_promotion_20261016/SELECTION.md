# Independent relevance and placement selection

Date: 2026-10-16. Selector: `/root/joint_init_selector`.

**Decision: MERGE for assembly, with the scope below.** The two statements
justify preparing one joint addition to Part II, *Observable closure and
approximation theory*, Chapter 9, *Complete-trajectory compression*
(`docs/08b-trajectory-compression.qmd`, `ch-trajectory-compression`). The
smallest suitable destination is a subsection entitled **Stable compilation
from initialization** inside **Efficient initialization of the selected
models** (`sec-compression-efficient-setup`), after its existing exact-real
setup argument and before **Nonlinear feature learning preserved by
compression**. A new part or chapter is unwarranted.

This is a relevance decision for assembly, not a proof verdict, integration
approval, or permission to promote. I did not author or assemble either
source result. I received the neutral assignment and allowed paths, with no
inherited scientific discussion. The status summaries inside the supplied
result statements were visible; no referenced review report or history was
read, and those summaries are not evidence for this decision.

## Distinct value and overlap

The chapter already establishes the same approximation targets and retained
coordinate counts. Its `prp-compression-jets` constructs coefficients from
finitely many derivatives at time zero, expressly without a work or working
storage bound. Its `prp-compression-efficient-setup` already gives efficient
initialization from supplied dense matrices or a fresh implicitly sampled
Gaussian reference. That construction computes disposable numerical
continuations across the physical interval and counts exact-real arithmetic
and coordinates. It explicitly leaves finite-precision initialized features,
rank decisions, selector comparisons and transfer as additional obligations.

The proposed distinct contribution is therefore the conjunction of a direct
origin-coefficient construction, controlled rounding throughout compilation,
and finite bit-work and coefficient-precision bounds. Under their stated
contracts, both submissions claim supplied-dense setup work and peak bit
memory of `n^(2+o(1))` at separately fixed problem parameters, with
`O(log(en))` bits per fixed compiled coefficient. The temporary source
recurrence needs `O(log(en)^3)` bits. Harmonic's complete intermediate integer
length additionally has a dimension-dependent
`O(log(en)^(3d/2+2))` contribution from rational assembly. Those are meaningful
additions to the present chapter's computational contract.

The explicit clock, rounded-prefix stability and rational source selection
are shared mathematics; present them once. Then give two specializations:
Taylor supplies the existing adaptive-panel source nodes, while Harmonic
supplies quadrature values for the existing time--sphere expansion. Reuse
the established analytic source, interpolation, harmonic count and fitting
results wherever their hypotheses really match. Do not repeat the chapter's
entire approximation theorem or promote either result as a newly obtained
retained-state rate.

The phrase “initialization-only” needs care. The existing efficient rollout
also consumes only initial data and does not require externally supplied
trained states. The new distinction is that its recurrence is based at time
zero in an explicit analytic clock and does not advance successive dense
physical-time anchors. “Zero dense training steps” alone would obscure this
distinction. The new bit bound does not prove a smaller arithmetic count than
the existing near-quadratic exact-real initializer, and it does not establish
a finite-precision near-linear implicit-Gaussian variant.

## Exact useful scope

Use the maintained chapter's setup explicitly: fixed `m >= 2` training
examples on the radius-`sqrt(d)` sphere, fixed hidden depth `L >= 2`, Gaussian
first and hidden matrices, exactly zero readout, squared loss
`m^(-1) sum_a (f_n(x_a)-y_a)^2`, and physical gradient-flow mobilities
`(n,1,...,1,n)`. The activations are real on the real axis, holomorphic in a
fixed strip and have bounded first derivative there; their values need not
be bounded. With `gamma` the positive smallest eigenvalue of the population
initialized final-feature Gram, define `Y = ||y||_2/sqrt(m)` and
`lambda = gamma/m`; require `0 < lambda <= 1` and
`0 < Y/lambda <= beta^(-30L)`. The zero-label case is stationary.

Taylor's target remains the training inputs and a finite passive panel fixed
before initialization. Passive labels are absent, and later unseen-input
accuracy is outside its claim. Harmonic retains a genuine first-layer matrix
and the supremum over the whole input sphere, with no test-input list supplied
by the user. Both target the entire physical trajectory and fitted endpoint
with absolute prediction error at most `Y/n`. Neither adds a population limit,
raw-GD result, timewise discrepancy ratio, endpoint fluctuation lower bound,
generalization theorem, or empirical performance result.

Keep the different probability contracts visible. Taylor claims the existing
finite-panel source event and original accuracy/width qualifications with
deterministic numerical compilation on that event. Harmonic additionally
uses a quantitative event on a deterministic quadrature list growing with
width. Its eventual fixed-confidence qualification survives, but its actual
event and sufficient width threshold can change. The latter is not an
unchanged-event corollary of Taylor.

The computational statement requires supplied activation/domain and gap
certificates and access to real data and activation values at requested
accuracy. Analyticity does not provide an evaluator. Charge actual value
evaluation work and scratch separately; including them in `n^(2+o(1))`
requires the stated polynomial-in-precision representation assumption.
Setup constants may depend on every separately fixed problem parameter and
confidence. Keep them separate from the activation/depth-only constant in
the retained-size formulas, whose displayed sample, gap, label and dimension
powers must survive. The autonomous runtime remains an exact-real ODE using
the supplied data primitives; finite compiled coefficients do not imply a
finite-precision all-time integrator or a fully finite-bit input model.

## Interfaces that could decisively prevent promotion

These are review obligations exposed by the statements and current book,
not findings that their unread proofs fail.

1. The current source-to-runtime proposition requires exact initialized
   training features, exact initialized-image pairing and first-layer
   columns. Both new statements round initialized data, metrics and mixers.
   A complete strict-margin perturbation theorem must replace the exact
   hypotheses and carry fitting, residual cancellation and endpoint control
   through all those errors. Invoking the current proposition unchanged
   would be a decisive mismatch.
2. Taylor replaces the exact input-span reduction by a selected
   preactivation table evolved with the original input Gram. The assembled
   theorem must state these runtime variables and justify their panel
   equivalence and energy accounting without a smallest input singular-value
   assumption. Calling them the literally unchanged first-layer matrix
   construction would conceal a mathematical change.
3. Harmonic's finite-node clock certifies computation at quadrature nodes;
   the independent whole-sphere analytic approximation certifies decoding
   elsewhere. The new packet must prove the growing-list probability gate,
   passive backward control, actual shared quadrature grid and tolerances,
   and uniform first-layer error. A fixed-panel event or a finite-node
   approximation alone cannot establish the sphere supremum.
4. Finite bit bounds require controlled coefficient growth, rounded-prefix
   stability on the entire clock image, rational rank/selection arithmetic
   without a source-conditioning hypothesis, and computable enclosures for
   clock, degree and quadrature decisions. A bare analytic continuation
   existence statement, exact-real zero test, derivative oracle, or
   unsupplied function evaluator would not establish this contribution.
5. Both source statements refer to “the current paper” and study-local
   proof modules. The maintained authority is the Quarto chapter. The
   candidate must supply complete proofs and exact correspondences to its
   current assumptions, tolerances, domains and identifiers. No paper text,
   study link, internal PASS or presumed source equivalence can fill an
   unverified dependency in the established addition.

## Proportion and maintenance

The maintenance cost is substantial but justified if the new precision and
information contract is proved. Assemble one compiler theorem with a compact
comparison table, shared clock and rounding/selection lemmas, then the two
domain-specific consequences and one honest bit ledger. Keep the existing
exact-real supplied and implicit initializers: their sharper arithmetic
ledgers and fresh-reference coupling remain useful and are not superseded
by the new supplied-dense result.

Update the chapter's opening computational summary, headline provenance
paragraph and blanket “no finite-precision theorem” wording only as needed
to distinguish compilation from runtime integration. Retain all existing
approximation and exact-real theorem identifiers. No new global notation is
needed on the evidence available; local clock symbols must not silently
override the shared physical-time, layer and readout conventions. The new
statement belongs in the existing chapter, even if complete proofs require
several subordinate sections. This selection does not endorse a reusable
code promotion or numerical benchmark: neither was supplied for this gate.

## Actual read scope and limitations

Read completely: the shared `RESEARCH_WORKFLOW.md` (including Part 2);
`explain-with-canonical-notation/SKILL.md` and its
`references/neural-response-memory.md`; `solve-math-rigorously/SKILL.md`;
`docs/index.qmd`, `docs/notation.qmd`, `docs/_quarto.yml`; and the two assigned
final result statements, including their visible status paragraphs.

In `docs/08b-trajectory-compression.qmd`, read lines 1–241 (complete opening
and setup), 4699–4805 (transfer statement and beginning of its construction),
5380–7391 (complete initialized-jet, Harmonic, Taylor and efficient-setup
sections, including their proof bodies and cost ledgers), and 7914–7961
(headline assembly). Also searched that file's headings and the terms
initialized, initialization-only, numerical setup and rollout to locate
those passages. Earlier fitting, source-probability and dense-fluctuation
proofs, and the nonlinear-feature-learning section, were not audited. No
other chapter body, paper source, archived book, source proof module,
review report, study history, experiment or code was read. Missing complete
proof inputs are intentional at this selection gate and must be supplied
to the later complete candidate reviewers.

Metadata checks recorded HEAD
`99f81da53ffd64ad8d27ce89a45e3232b4eceb90`, an empty staged path list and
existing unrelated worktree changes. No existing file was edited, staged
or committed. The sole written artifact is this assigned report.

Input SHA-256 snapshots:

| Input | SHA-256 |
| --- | --- |
| `docs/index.qmd` | `8246e044093b241d51b5eb964d65932dbe5d4e7f97a61f1389c9f16eb5402a68` |
| `docs/notation.qmd` | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |
| `docs/_quarto.yml` | `3c49bb339e9a920ae11a3504d92cd8f4ad635ad68ecf339adf9ec290edb191c7` |
| `docs/08b-trajectory-compression.qmd` | `4b18d60c47f760e91d0077182b56c97484697753937c814d64264d52df2d03aa` |
| Taylor `STABLE_RESULT.md` | `b30eb8cf58cd9b3be6fc0574d9e73e06f7ab7fd769f22e2343b0a9991b263366` |
| Harmonic `RESULT.md` | `6b6e353c0dbcabf0bb78035b8cd1212ab1899c78bf302e015c19df21308e2848` |
