# Uniform-step population Euler fitting over separated input pairs

## Contract

Opened 2026-10-15 for the user's stronger uniform-configuration question.
This is a new investigation: one common step and step count over a compact
family, rather than a separately tuned fitting step for each dataset.

Two hidden layers with phi(z)=z^2/sqrt(3), canonical independent Gaussian
first weights N(0,1), mixer entries N(0,1/n), exactly zero readout, output
w^T phi(W phi(Ax))/n, mean squared loss on two samples, and simultaneous
Euler mobilities (n,1,n). Unit inputs have correlation c with
|c|<=1-delta, fixed 0<delta<=1. Labels are (y,s*y), with fixed y>0 and
s=±1. Width tends to infinity for each fixed finite update count.

Target: for each delta,y,epsilon>0, find one h>0 and integer T, depending
only on delta,y,epsilon, such that population loss at update T is at most
epsilon for every allowed correlation and both sign patterns. Prefer a
stronger h independent of epsilon and a uniform geometric estimate, if true.
Do not replace this by angle-specific h, a menu of h values, readout-only
training, changed optimization, a conditional Gram gap, or a finite grid.
No uniformity over unbounded label magnitudes is silently assumed.

## Sources and work allocation

Scientific inputs: the user's model/target and the established docs/ and
code/ only, together with this new study's own artifacts. Other studies are
not research inputs. Required skills: conjecture investigation, rigorous
mathematics, canonical notation and its neural-network reference.
Root owns README and synthesis. Fresh prompt-only routes will own separate
flat files. No stochastic experiments are authorized or planned. Exact
symbolic verification is permitted as mathematical checking, not simulation.
No shared book edits or Git mutations are planned.

## Status

The common-step fitting target remains open: no proof or counterexample is
claimed. [RESULT.md](RESULT.md) is the current synthesis. Separation supplies
a uniform initial gap, and coefficient positivity gives a uniform lower
Euler gain for both label signs up to the first overshoot. This proves
target-or-overshoot, not accuracy. A common upper gain controlling overshoot
is missing.

The prompt-only routes are [GEOMETRY_ROUTE.md](GEOMETRY_ROUTE.md),
[POSITIVE_ROUTE.md](POSITIVE_ROUTE.md), and
[OBSTRUCTION_ROUTE.md](OBSTRUCTION_ROUTE.md). The coordinator checked their
population-transfer obligations against the maintained finite-program theorem
in `docs/02-gaussian-reuse.qmd` (complete relevant statement/proof), including
polynomial maps, zero Gaussian readout, causal feedback, gradient contractions,
and fixed-step moment convergence. Its source SHA256 at this check is
`a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708`.

Additional exact findings: (i) one-step minimax error has an explicit positive
floor; (ii) any fixed finite step-count ceiling has a positive error floor
over a nontrivial correlation interval; (iii) there are reachable bounded-loss
population states with unbounded tangent gain; and (iv) population Euler
interpolants are not equicontinuous at physical time zero as the step shrinks.
The last two are genuine quadratic-Gaussian tail obstructions to proof
shortcuts. None disproves accuracy-dependent uniform finite stopping.

[PARTIAL_AUDIT.md](PARTIAL_AUDIT.md) records a completed isolated internal
audit of the two positive routes, the fixed-program bridge, and the
non-equicontinuity corollary. It found no invalidating defect, supplies the
continuity/feedback details, and records its frozen input hashes. These
partial results are internally checked, not promoted. The finite-step
polynomial obstruction route was checked by the coordinator, not included
in that isolated audit. No experiment, shared-file edit, or commit was
performed.

[TAIL_DECAY_ADDENDUM.md](TAIL_DECAY_ADDENDUM.md) additionally proves a
necessary condition on any strictly underfitting, constant-step equal-label
trajectory: its residual ratio tends to zero and its signed-output tangent
gain increases to exactly `1/(2h)`. A strict eventual safety margin is
impossible for such a trajectory. This does not disprove a geometric upper
error bound or uniform finite stopping. This later addendum was checked by
its author and the coordinator, not included in the isolated audit.

The decisive remaining obligation is to control the actual forward gain near
the first target crossing for one common physical step, or prove a positive
worst-case error floor jointly over every step size and step count. Loss bounds,
compactness of the angle interval, and pointwise tuned roots do not supply that
obligation. Further work should address that bottleneck, not re-label the
target-or-overshoot estimate as fitting.
