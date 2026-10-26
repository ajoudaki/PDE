# Correlated-triple screen: preregistration

This newly authorized screen guides proof search only. It does not estimate
the large-width failure probability or identify an infinite-time limit.

## Decision question and competing mechanisms

Does changing input geometry preserve or remove the observed slow-collapse
mechanism, and do standard tanh/tanh networks exhibit a reproducible candidate
plateau or decreasing late-time exponential rate under large mixed labels?
The competing explanation is ordinary fitting with a small positive rate,
or a long transient before fitting. A finite horizon cannot distinguish these
asymptotically; a surviving candidate triggers mathematical analysis only.

Use the exact two-hidden-layer canonical Gaussian model, zero readout,
loss mean(r^2), mobilities (n,1,n), and all trained blocks. No frozen-layer
substitution or input whitening. Inputs are unit vectors, absorbing x/sqrt(d).

## Fixed screen configurations

At width 48 and seed 271013, use four input triples:

1. The three coordinate vectors in R^3.
2. Planar unit vectors at angles 0, 60, and 120 degrees.
3. Planar unit vectors at angles 0, 30, and 60 degrees.
4. A rank-three unit triple with all pairwise inner products 0.8,
   realized by the positive Cholesky factor of that Gram.

For every geometry, use these four activation/label choices:

1. tanh/tanh, labels (20,-10,15).
2. tanh/tanh, labels (0,0,20).
3. sin(10z)^2/tanh(z)^2, labels (0,0,20).
4. tanh(z)^2/(1+tanh(z)^2), labels (0,0,20);
   the slash separates layers, not an activation quotient.

This gives sixteen screened trajectories. Use the same Gaussian random
generator seed for the matched width-48 cases. The cases were selected before
execution; no geometry or label search is permitted within this batch.

## Metrics and numerical gates

Integrate to physical time 200 or the stated floor/budget using float64
DOP853, rtol 2e-8, atol 1e-10, at 101 logarithmically spaced checkpoints
including zero. Integrate dissipation as an additional coordinate.

Record loss divided by initial loss, predictions/residuals, instantaneous
rate -L'/L, effective power -t L'/L, both feature Gram minimum eigenvalues,
total tangent minimum eigenvalue, first/second feature RMS displacement,
readout signs and norms, parameter norms, and accumulated energy defect.
The total kernel must use the actual nonorthogonal input Gram.

Validity gates: all quantities finite; maximum energy defect at most
2e-5 max(1,L(0)); sampled loss increases at most 1e-7 max(1,L(0));
kernel-versus-velocity dissipation agreement within 1e-10 times one plus
their magnitudes. Solver failures and capped incomplete trajectories are
reported, never silently treated as horizon endpoints.

Early fitting: normalized loss at most 1e-12. A candidate plateau has
normalized terminal loss at least 1e-5 and terminal instantaneous rate
at most 1e-4. A candidate slow window has loss above the numerical floor,
at least a fourfold late-time span, effective powers in [0.2,3], and
power coefficient of variation at most 0.35. A regular-rate window has
rate coefficient of variation at most 0.20 and at least a doubling of
effective power. Anything else is inconclusive. These are screening labels,
not declarations of asymptotic rates.

## Precommitted replication and terminal stop

Among numerically valid cases above normalized loss 1e-12, select at most
two tanh/tanh and at most two other cases with largest terminal normalized
loss; break ties by the listed configuration order. For each selected case,
run (i) the same width and seed with tolerances ten times tighter and
(ii) width 96 with seed 271014 and the original tolerances.
There are at most eight additional trajectories, hence at most 24 total.

Same-width tolerance agreement requires terminal normalized losses within
max(1e-9, 0.02 times the larger normalized loss), and instantaneous rates
within max(1e-8, 0.05 times the larger rate), at the common horizon. If the
solutions reach different stopping floors, classify as fitted, not a rate
replication. Failure of these gates makes the corresponding trend
numerically inconclusive. The larger-width run is a sensitivity check,
not a statistical replicate or a probability estimate.

Hard limits: one CPU thread; at most 30 wall seconds per screened run and
45 seconds per validation run; at most eight minutes total numerical runtime;
at most 24 trajectories; no additional branch after outcomes are observed.
The implementation must enforce the global limit and preserve skipped,
failed and capped cases. Stop after this campaign regardless of outcome.

## Provenance and evidence interpretation

Preserve source, source hash, environment, exact commands, all configurations,
seeds, raw checkpoint data, final states and actual stopping reasons in a
fresh directory under data/generated/three_input_activation_boundary_20261013/.
Do not overwrite the earlier diagnostic.

Before scientific runs, check the analytical velocity by finite differences
of the loss in a few deterministic directions at a nonzero-readout state,
including a nonorthogonal triple. This is a code validity check, not an
additional training trajectory.

Only a numerical hypothesis can change status. No observed plateau,
power-law-looking window, or successful finite input grid closes the requested
infinite-time canonical-Gaussian theorem.
