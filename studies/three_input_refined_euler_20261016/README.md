# Three-input quadratic population Euler: all sufficiently fine steps

Opened 2026-10-16 for the user's three-sample refinement-uniform fitting
question. This is a new study; other studies are not scientific inputs.

## Contract

Two hidden layers, both with phi(z)=z^2/sqrt(3). Unit inputs x_1,x_2,x_3
in R^3 (or their intrinsic span), no parallel or antiparallel pair. Arbitrary
fixed real labels y_1,y_2,y_3. Initial first weights iid N(0,1), middle
entries iid N(0,1/n), independent; exactly zero stored readout as in the
user's population setup. Forward model is
f(x)=w^T phi(W phi(Ax))/n. Full mean squared loss is
L=(1/3) sum_a(f(x_a)-y_a)^2. Simultaneous raw Euler uses block mobilities
(n,1,n). Every fixed finite number of updates is taken to width infinity
first, with all data and the step fixed.

Target: for each admissible dataset with nonzero labels, there exist
h_*>0 and finite T_*, independent of width, such that for every
0<h<=h_* there is an integer k>=1 with kh<=T_* and population loss
L_k(h)<=L_0/2. Stronger target replaces L_0/2 by arbitrary epsilon>0.
The statement is interpreted as hitting by the horizon, not being below
half-loss at every early iterate, which would fail already at initialization.
Constants may depend on the fixed dataset. No common finite k across all
h->0 is required; k is O(1) only with respect to width for each fixed h.
The user explicitly clarified that all Euler programs are finite and admitted
by TP. No population-flow construction or Euler-to-flow convergence is part
of the target or a prerequisite for it. The issue is quantitative control of
the actual discrete updates.

Forbidden substitutes: frozen layers, changed step rule, fitting only a
special geometry or sign pattern as the universal conclusion, conditional
Gram gap, or an independently refreshed Gaussian matrix at each update.
Exact finite-history TP identification is not itself a fitting theorem.

### Continuation: finite-step existence milestone

The latest request explicitly asks for existence of a finite constant step
size and finite number of steps. The continuation prioritizes
for every admissible dataset, there exist h>0 and finite K, independent of
width, with L_K<=min(L_0/2,1/2). This includes both the relative half-loss
and absolute 1/2 readings. The earlier all-sufficiently-small-step theorem
above is retained as a strictly stronger target, not silently inferred from
this existential milestone. No flow limit, adaptive step schedule, frozen
layer, or changed optimizer is an admissible substitute.

New independent prompt-only routes own QUANTITATIVE_GEOMETRY.md,
TENSOR_FACTOR_ROUTE.md, and STEP_SELECTION_ROUTE.md respectively. They
attack quantitative full-history induction, quartic factorization, and
constant-step selection. The lead owns their subsequent reconciliation and
is separately examining finite Gaussian polynomial geometric estimates.
No experiment or Git mutation is authorized by this continuation.

## Inputs, ownership, and checking

Permitted sources: this prompt, this study's own artifacts, maintained docs/
and code/. Root read AGENTS.md, research workflow Part 1, docs/index.qmd and
docs/notation.qmd, rigorous-proof and conjecture-investigation skills, and
canonical notation plus its neural-network reference. No other studies or
archived book inputs are allowed. Root owns README and synthesis. Scoped
routes own separately assigned flat proof files. No stochastic experiments,
shared-book edits, or Git writes are planned.

## Current status

The arbitrary-label existential, all-sufficiently-small-step, and
arbitrary-accuracy targets remain open. The current continuation has not
proved a successful constant step and finite horizon for every admissible
dataset. `RESULT.md` gives the current synthesis, exact full-history
potential identity, and the missing quantitative estimate.

Internally checked results:

- `POSITIVE_ROUTE.md`: both hidden feature Grams are strictly positive
  definite at every fixed finite population Euler step, for arbitrary labels
  and every admissible triple, including planar triples. The proof uses
  Gaussian support and preserved lowest polynomial degrees in the complete
  history. `POSITIVE_AUDIT.md` independently checked the proof and supplied
  an inverse-free source-rule specialization, now incorporated in the route.
- `HISTORY_GEOMETRY.md`: exact history calculus and the first two full updates.
  A separate scoped algebra check verified the explicit one-step angular-gap
  contraction recorded in RESULT.md. It is not a repeated contraction result.
- `NEGATIVE_ROUTE.md`: for orthogonal equal-positive-label data, a fixed
  prediction threshold below the label is crossed within O(log(1/h)) finite
  steps. `TAIL_AUDIT.md` independently checked the comparison. Crossing may
  fit or overshoot; no exclusion of later return is proved.
- `QUANTITATIVE_GEOMETRY.md`: explicit complete-history Gram bounds,
  common top-layer readout comparators, exact singular Schur and readout
  potential identities. The comparator norm bound grows rapidly with the
  finite horizon. `QUANTITATIVE_AUDIT.md` independently passed every claimed
  result at source hash
  `8e057c319bb6475f6310fa426ad19d4ef7df774be873df7fec10cf1971c45713`.
  It also checked a nonvanishing exact-comparator norm increment and a
  reachable first-layer Gram decrease. Neither is a fitting counterexample.
- `COMPARATOR_DRIFT.md`: two exact rational canonical-trajectory witnesses
  disprove the helpful fixed-initial-comparator sign. For the mixed-label
  witness, optimal one-step loss is also more than half its initial value.
  `COMPARATOR_DRIFT_AUDIT.md` independently rederived all hidden-layer
  factors, checked the Gaussian transpose source, and executed
  `comparator_drift_check.py` successfully. Its frozen proof hash is
  `1c68b2b57210d961c9da971d92d3edc90c7d934e6d69edc1ebd0d64341e38018`;
  code hash is
  `4bd2f88b9feb146e3c65d5fcf54265d27dd47f8518d3a92b12e96a6c56e67ca1`.
  This supersedes the open universal sign suggestion in Section 6 of
  the frozen quantitative route, not that route's other results.

Reproduce the two exact witnesses from the repository root with
`python studies/three_input_refined_euler_20261016/comparator_drift_check.py`.
Only the Python standard library is required. Sign checks use rational
arithmetic; no finite-width neural simulation or stochastic diagnostic is
used. The author run's complete output is under
`data/generated/three_input_refined_euler_20261016/comparator_drift_exact_20261016/stdout.txt`.
The lead read both new complete proofs, the exact script, and both complete
isolated audit reports, then reran the exact script successfully (exit zero,
all assertions passed). The synthesis and README passed a direct trailing
whitespace scan. The scoped Git whitespace check also returned zero; because
this study is untracked, that Git check alone does not inspect new file bodies.

`STEP_SELECTION_ROUTE.md` and `TENSOR_FACTOR_ROUTE.md` give exact first-step
criteria, polynomiality and small-label finite-program statements; they were
read and checked by the lead, not separately isolated-audited. These do not
upgrade the arbitrary-label target. The lead also checked
`STEP_TOPOLOGY_ROUTE.md`: its artificial polynomial countermodel defeats a
continuity-only reduction, not the canonical training law. A variable final
step cannot be used as a constant-step witness.

`OVERSHOOT_ROUTE.md` records a further bounded finite-step diagnostic: large
output alone cannot imply a universal no-return region, because explicit
arbitrary states can return exactly to fitting in one step. Those states
are not shown reachable from the prescribed initialization. This note was
read and algebraically checked by the lead, not independently audited, and
does not change the target status.

No stable bad basin under canonical Gaussian initialization, persistent
positive loss, uniform finite-time halving, or geometric Lyapunov contraction
has been proved. Fixed-step positivity is not substituted for these claims.
The source/grading result and threshold result are distinct, not contradictory.
The highest-leverage open issue is to control the actual history comparator
and Euler correction jointly, or replace them by a different reachable-state
potential with a proved cumulative decrease. The full-history identities
are not themselves that estimate.

The maintained dependency is docs/02-gaussian-reuse.qmd, SHA256
a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708.
Frozen original input hashes and review coverage are in the two audit reports.
No stochastic diagnostics were run, no other study's mathematics was read,
and no shared book or Git-index mutation was made. These are internal study
results, not promotion-reviewed additions to the maintained book.
