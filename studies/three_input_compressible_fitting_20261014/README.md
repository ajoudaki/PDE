# Three-input arbitrary-label fitting within the compression class

Started 2026-10-14. Theory-only investigation; no experiments or promotion.

## Question and fixed contract

Find one fixed canonical two-hidden-layer architecture with both activations
nonaffine, satisfying the maintained compression chapter's holomorphic-strip
and bounded-derivative assumptions, for which every compatible fixed triple
of sphere inputs and every fixed finite label vector fits with probability
tending to one as width grows. Initialization remains independent Gaussian
in the hidden blocks and exactly zero readout; gradient-flow mobilities remain
`(n,1,n)`. The infinite-time limit is taken at each finite width first.
No freezing, input whitening, altered optimizer, special initialization, or
width-dependent activation is allowed. Arbitrary fixed labels includes
order-one labels outside the existing small-label cap.

The fitting conclusion and extension of the complete-trajectory Taylor
compression guarantee are separate obligations. Activation-class membership
alone does not remove a theorem's label hypothesis.

## Inputs and scope

Scientific inputs for this new investigation are the maintained `docs/`
edition, particularly `docs/08b-trajectory-compression.qmd`, and deductions
from its explicitly stated model. Earlier studies were read in the preceding
read-only task, but their unpromoted results are not dependencies of this
study. Fresh scoped agents receive only this question and permitted maintained
sources. No `old_docs/`, other study contents, or experiments are permitted.

## Current state

The user explicitly confirmed that **one fixed activation pair must work for
all compatible triples and all fixed label sizes**. The target remains open
in this investigation: no such pair has been established, and no impossibility
theorem is asserted.

The maintained compression theorem allows at-most-linear activation growth
but explicitly assumes `0 < Y <= (gamma/m) beta^(-30L)`. Smallness is used
in dense fitting, analytic source control, selected-model fitting, and
all-time comparison. An arbitrary-label dense-fitting result alone does not
remove all these hypotheses. See [CONTRACT_CHECK.md](CONTRACT_CHECK.md).

A useful but weaker result is retained in
[OUTPUT_GAIN_COROLLARY.md](OUTPUT_GAIN_COROLLARY.md): for each fixed admissible
triple and finite label bound B, choose a fixed G and use `(tanh, G tanh)`.
Its canonical raw flow is exactly the base flow with labels `y/G`, at time
`G^2 t`. Both all-time fitting and Taylor compression transfer. The same
argument with base `1+tanh` covers three distinct sphere inputs including an
antipodal pair. All coincident-input triples are excluded from this corollary.

This proves `for every (X,B), there exists G`, not the user's required
`there exists one fixed pair, for every (X,y)`. It is therefore a partial
result, not a solution to the requested research target. The proof and its
selected-runtime scaling were internally checked; see [CHECK.md](CHECK.md).
No experiment or promotion was performed.

## Ownership and checks

The root task owns this README and CHECK.md. `compression_contract_check`
authored CONTRACT_CHECK.md; `activation_boundary_digest` authored
OUTPUT_GAIN_COROLLARY.md. `label_positive_digest` checked the gain transfer
and assessed the maintained fitting theorems. The latter two readers had prior
study exposure; this is not a blind independent promotion review. Their new
derivations use only maintained sources and the displayed gain identity.
No Git operations beyond read-only status/HEAD/index inspection were used.
Existing unrelated changes are preserved.

The next mathematical obligation, if this investigation is continued, is a
fitting mechanism for a single fixed nonaffine strip-analytic pair which does
not select its activation gain from data geometry or label size, together
with the additional source and selected-runtime controls needed for Taylor.
