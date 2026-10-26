# Minimal population-integrator repair — 2026-10-18

The user explicitly requests a quick implementation repair, continuing the
circle-grid experiment, not a new fitting theorem. Root owns this plan,
implementation and synthesis. Reused scoped agents inspect the integration
and conditioning algebra; their checks are not blind reviews. The canonical
model and selected explicit TP source are unchanged. No finite network,
frozen features, history truncation, clipping, ridge or altered Euler step
is permitted. No shared document or Git-index mutation is requested.

## Decision and smallest repair

The existing general full-history loop reaches six updates, but its Gaussian
integration misses important polynomial moments. Test a weighted integration
interface, retaining every source derivative and historical term. The first
candidate replaces inverse-normal Sobol sampling by a positive Gaussian
importance mixture that deliberately resolves larger initial Gaussian
coordinates. Every expectation, Gram and least-squares projection must use
the correct density-ratio weights, without self-normalization. A conditional
radial Gaussian quadrature is the permitted fallback if the mixture fails
the early exact checks; both change integration only, not the model.

H1: this small integration repair resolves the previous numerical discrepancy
and gives reproducible updates four through six. H0: the discrepancy persists
at the bounded resolutions. A failed integration check is inconclusive about
training, not an example of nonfitting.

## Frozen tests and acceptance

Use physical h=0.1 and the same three stresses: angles (0,3.2,6.2), labels
(1,-1,1); angles (0,2,4.2), labels (1,1,1) and (1,-1,1). Check all predictions
through step three against the checked polynomial-exact implementation, not
only the first step. Test integration powers 12,14,16,18 and, only if errors
are decreasing and resource bounds allow, 19. Seeds are 20261018,20261019.
Mixture scales are either (1,2) or (1,1.5,2,3); changes between them are
numerical pilots, not independent replication. Radial orders, if used, are
16,32,64 with the integration-node count reported explicitly.

Keep the prior 1e-4 absolute and relative prediction agreement criterion
for the known prefix. For later steps require agreement at two resolutions
and independent scrambles, at 1e-4 absolute and relative tolerance, with
no conditioning/rank/overflow failure. Threshold classification additionally
requires all replications to stay at least 1e-4 on the same side of 1/2 (and
record 1/5 separately). This is empirical numerical validation, not an
interval certificate. Do not loosen a tolerance after observing a result.

If a design passes these gates on all three stresses, freeze its settings
and attempt the remaining 1031 h=0.1 representatives not already known to
hit 1/2 by three, with fresh reproduction. A partial or timed-out grid
cannot establish full-grid success. If the repair only passes earlier
steps or selected cases, report that restricted result explicitly.

## Budget and evidence

At most 15 minutes cumulative executed numerical-work wall time for this
repair campaign, 10 GiB peak RSS per process, three concurrent numerical
processes, and 40 numerical invocations. First run small correctness pilots;
do not expand a numerically invalid configuration to the full grid. Stop
when a validated repair has been demonstrated or these bounds are exhausted.
Use fresh output directories in this study's generated namespace, preserve
failed attempts, source hashes, commands, versions, precision, seeds and
per-step diagnostics. Add deterministic tests for weighted integration and
weighted projection. Preserve the old source/results as the baseline.

### Implementation clarification (before further radial tests)

The repaired code also carries the available exact prefix through forward
step two (source covariance, response coefficients and residuals), factors
innovations by rectangular SVD without requiring full rank, and integrates
the newest upper Gaussian innovation analytically for predictions. Its
historical-covariance-preserving extension is a control-variate estimator;
independent step-three oracle checks, not the overwritten step-one/two
outputs, validate its accuracy. These are integration changes only. All
original error and replication gates remain unchanged. Subsequent radial
tests and the second prescribed mixture use this same anchored code.
Report the largest numerically validated prefix for each stress even if
the complete six-step validation fails; do not launch the grid unless its
precondition above is met.

### Last bounded implementation refinement

Because prediction-only conditioning leaves integration noise in the source
Grams, also test analytic conditioning of each newest Gaussian block in
the reverse covariance, forward covariance and response moments. Upper
backward fields are affine in that block; next lower preactivations are
affine, so the needed Gaussian moments have degree at most four. Retain
sampled fields for all future history, and preserve formal-source derivatives
before conditioning. This is another integration variance reduction, not
history truncation or a change to Euler. Use the same prescribed stresses,
designs, budgets and acceptance gates. No further method branches or grid
expansion are allowed if this refinement fails six-step validation.
