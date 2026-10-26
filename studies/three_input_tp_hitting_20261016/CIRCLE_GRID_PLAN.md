# Population Euler circle-grid experiment — preregistration

Date: 2026-10-17. This is an explicitly authorized empirical continuation
of this study's fitting question, not a proof of fitting or nonfitting.

## Fixed scientific contract

Use the canonical model and full Gaussian-source recursion (17)–(22) in
the user-selected `three_input_explicit_tp_geometry_20261016/RESULT.md`,
SHA256 `d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc`.
Both activations are z²/sqrt(3); the independent Gaussian first and middle
weights and zero readout, simultaneous raw Euler updates, and all three
trainable blocks are unchanged. Physical step h corresponds to tau=2h/3.
Loss is the **unhalved mean squared error** ||f-y||²/3, initially one.
The target in the user's final sentence, loss <= 1/5, takes precedence over
the earlier mention of 1/2.

Inputs have angles 0, alpha, beta on the unit circle. Use exactly
alpha,beta in {0.2j: j=1,...,31}, ending at 6.2 radians, as announced in
the initial response. This includes the user's stricter possible reading
ending at 6.0; report the exact grid rather than call 6.2 equal to 2pi-0.2.
Exclude coincident or antipodal pairs: test absolute determinant > 1e-12
for each pair. No near-parallel exclusion or minimum projective angle of
0.2 is imposed. Include all eight label vectors in {-1,+1}³. Exact sample
permutation and global label-sign symmetries may reduce arithmetic, with
the reductions proved and checked. The expected reduced count is 465
angle pairs times four label choices = 1860; expanded count is 7440.

One common h is sought. Try h=0.1/2^j for j=0,...,5 in that order. For
each configuration the success metric is its *first* hitting update;
later loss rebound does not erase an earlier hit. A successful campaign
must exhibit a common h and K covering every admissible configuration.

## Hypotheses and fidelity

H1: one tested common step reaches the threshold on the entire finite grid.
H0: at least one configuration does not hit within the tested, numerically
valid prefix. H0 is not a statement about all horizons or all steps.
Inability to calculate the prefix reliably is a third, inconclusive outcome.
No finite-width neural network, frozen kernel, truncated moment hierarchy,
freshly reinitialized matrix, adaptive optimizer, or Gaussian-tail clipping
may replace the requested population recursion.

## Implementation and numerical gates

First implement exact polynomial Gaussian-moment arithmetic through two
updates for general input Gram and labels. Validate against the existing
exact rational orthogonal oracle at h=171/2000, y=(4,1,1), independently
evaluated first-step kernel, all permitted symmetries, and higher precision.
Polynomial-exact Gauss–Hermite integration, with a proved degree count, is
also allowed; floating arithmetic is still declared and checked.

A direct integration implementation of the *same* full-history population
recursion may extend the prefix to at most 12 updates. Any sampling count
there is an integration resolution, never a neural-network width. Such an
approximation cannot establish success merely by returning a small loss.
It must match exact early-step outputs, preserve conditioning/reuse terms,
pass covariance positivity/rank checks, and reproduce hitting predictions
within 1e-4 absolute and relative tolerance at doubled integration resolution
and an independent scramble. Use fixed scramble seeds 20261017 and 20261018;
allowed integration resolutions are powers of two from 12 through 18.
Any material Gaussian-tail sensitivity, singular-regression instability,
overflow, or failed replication makes that prefix inconclusive. No clipping
of responses is allowed. Success requires loss at least 1e-4 below 1/5;
borderline cases require higher-precision exact evaluation or are inconclusive.

## Branches, budget, and stopping

Run early-step oracles and feasibility benchmarks first. If an exact later
prefix is practical, prefer it over sampling. Select representative validity
stresses before the campaign: smallest projective separation with opposed
labels, an approximately equally spaced triple, and all equal labels. Do
not use approximation pilots as independently confirmed scientific evidence.
If a common step fails the finite hitting test, halve it as requested.
If it fails numerical validity, preserve the failure and first attempt the
predeclared precision/resolution refinement; do not report optimizer failure.

Bound the current campaign to 40 minutes of executed experiment wall time,
12 GiB peak memory per process, four concurrent processes, six step choices,
and twelve updates. Feasibility may terminate an exact representation before
twelve updates; record the maximum *actually reliable* prefix. A timeout or
resource cap is inconclusive, not a counterexample. Stop on a replicated
full-grid success or exhaustion of these bounds. No further scientific
branch is authorized by a favorable partial result alone.

## Evidence and reproducibility

Keep code in this flat study folder; each run writes a fresh directory under
`data/generated/three_input_tp_hitting_20261016/`. Record commands, source
hashes, Python/library versions, precision, seeds, configuration identifiers,
per-step predictions/losses, failures, runtime, and exit status. Reproduce
claimed full-grid outputs in a fresh directory. Report grid coverage and
numerical validity separately. This finite-grid experiment cannot remove
the small-label qualification or prove the continuum fitting conjecture.
