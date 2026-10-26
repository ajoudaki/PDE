# Hard-configuration causal tail-integration test

Date: 2026-10-18. This is the user's authorized continuation of the same
population-Euler investigation. The question is whether the tail-aware
implementation can now produce credible first hitting of loss 0.2 (primary)
or 0.5 (secondary) on the hardest previously identified circle cases.
Initial unhalved mean squared loss is one. No all-grid or theorem claim is
intended. No finite networks, weight matrices, clipped responses, deleted
positive innovations, modified activations or optimizer substitutions.

Before the first run, fix pilot lower seeds to
2026101800 + 100*case_index + 10*step_index, with case order
(worst,clustered,near), step order (.1,.05,.025,.0125), and zero-based
indices. Upper seeds are lower seeds plus 10000. Refinement seeds use the
same formula plus 1000 and 2000; root-mode seeds are 2026104800 and
2026104810, again with upper seeds plus 10000.

The model remains two quadratic hidden activations z^2/sqrt(3), zero initial
readout, canonical Gaussian muP initialization, simultaneous Euler with
mobilities (n,1,n), and each finite update count fixed before width infinity.
Each run has one fixed physical step h. Numerical integration points are not
neurons. The whole coefficient history must be recomputed from initialization
using each new integration rule; replaying old fixed coefficients is not a
new training trajectory.

The existing exact newest-upper-Gaussian averaging option is enabled for
predictions and the corresponding reverse Stein coefficient. This changes
the numerical integration variance, not the Euler equations or activation.

## Cases fixed before new runs

All labels are (1,-1,1), and all angles are in radians:

- worst: (0,2.8,5.6), largest accepted minimum loss through three at h=0.1;
- clustered: (0,0.4,0.8), worst early case at several smaller grid steps;
- near: (0,3.2,6.2), prior near-antipodal stress with exact fourth-step reference.

The selection is based on existing validated finite-prefix data, not a claim
that these maximize all-time difficulty. Mixed (0,2,4.2), same labels, is a
separate implementation calibration because it already reaches 0.5 at four.

## Competing explanations

Tail-aware causal reintegration may recover substantial loss reduction that
central-node rules could not validate. Alternatively, the integration can
remain inaccurate, become ill-conditioned, or encounter huge moments before
fitting. A failed numerical gate is inconclusive about fitting, never a
negative example. A low displayed loss without valid geometry is not a hit.

## Method and numerical gates

Use unchanged CIRCLE_STEIN_CORE.solve with fresh positive importance rules
for both populations. A new wrapper records source snapshots, settings,
nodes, raw full-mixture weights, all historical geometry, costs and automatic
tail screening. A variance mixture broadens lower initial root coordinates
and upper initial Gaussian coordinates; newer coordinates retain their
standard Gaussian proposal. Scrambled Sobol points may reduce numerical
noise but are not iid samples and earn no iid confidence interval. Weights
are never normalized or clipped. All causal coefficients are rebuilt.

Default broad mixtures use variances (1,4,16) and probabilities (.6,.3,.1),
in the lower first two and upper first three coordinates. The latest frozen
near-case root-mode proposal may also be reused as an integration proposal,
not as a source of Euler coefficients: central mass .2, fitted mass .75,
root-only defensive mass .05 with variance 16. Its success is not assumed
to transfer to a different trajectory or step. Arithmetic underflow,
overflow or an unresolved producer innovation stops that run without repair
by clipping or discarding the offending node.

Prediction checks against accepted exact early references retain absolute
and relative tolerances 1e-4. Complete physical/source/cross geometry uses
normalized entry error 1e-4. A candidate first hit must have margin 1e-4,
pass the available exact-prefix checks, reproduce across independent scramble
and larger resolution through that hit, and have no tail-certificate
contradiction through that hit. Nonrejection is still not a positive global
tail certificate. Thus even a fully passing empirical candidate remains
numerical evidence, not a theorem or certified trajectory.

## Precommitted branches and budgets

1. Run twelve broad-rule pilots: three hard cases, h in
   (.1,.05,.025,.0125), requested horizon 12, N=32768 per population.
   Seeds are fixed by case and h index before sampling.
2. Run the near case at h=.1 and .05 with the previously fitted root-mode
   mixture, horizon 8, N=65536. This tests whether the demonstrated frozen-law
   repair helps when the history is rebuilt. It does not reuse that history.
3. For each hard case, select the pilot h with the lowest raw loss before any
   reported arithmetic failure or tail contradiction (tie: larger h), then
   repeat from initialization at N=131072 and N=262144 with fresh scrambles.
   This selection is calibration, not independent confirmation. Retain all
   failed pilots. Do not call a selected run accurate because it looks best.
4. Only if a hard case completes horizon 12 and passes its refinement and
   early-reference checks without a tail contradiction, extend that fixed h
   to 50 updates at the two larger resolutions. If both pass through a hit,
   stop there; otherwise the numerical limitation is the outcome.

An optional mixed calibration at horizon 4, h=.1, N=131072 is permitted.
At most 28 research trajectories, 20 aggregate CPU minutes, 60 CPU seconds
per trajectory including screening, 4 GiB per process, and at most two
concurrent numerical processes. Small deterministic unit checks and reading
existing exact references are separate. No new proposal or broad angle sweep
is a post-hoc branch. Stop at completion, failed terminal validity gates,
or the first hard resource cap. Failures are retained in fresh generated
directories with prefix hard_tail_20261018.

Root owns this plan, analysis and synthesis. The scoped implementation agent
owns CIRCLE_STEIN_CAUSAL_IMPORTANCE.py. A separate agent identified hard
cases from the already permitted study evidence. Independent implementation
checking will precede any accepted numerical claim. No shared-book/paper
change, Git staging or commit is requested.
