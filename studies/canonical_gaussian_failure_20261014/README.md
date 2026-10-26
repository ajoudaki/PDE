# Canonical Gaussian large-width failure conjecture

Started 2026-10-14. User-authorized sustained theoretical proof search.
No experiments are planned in the initial rounds. No promotion is requested.

## Exact target

Determine whether there exist two fixed nonaffine scalar activations, real on
the real axis and holomorphic on one common horizontal strip with bounded
first derivatives, three fixed unit inputs in R^3 with no parallel or
antiparallel pair, and fixed nonzero labels y, such that:

- The labels are exactly realizable at every sufficiently large width.
- The recursively defined Gaussian population top-feature Gram is positive
  definite.
- Under independent A_ij(0)~N(0,1), W_ij(0)~N(0,1/n), exactly w(0)=0, and
  the canonical two-hidden-layer network
  `f(x)=w^T phi_2(W phi_1(Ax))/n`, gradient flow of mean squared loss has
  mobilities `(n,1,n)` and trains all blocks.
- There are fixed p>0 and n0 such that at every n>=n0, with probability at
  least p, initial loss decreases strictly, both hidden feature maps on the
  training triple move, and the finite-width infinite-time loss is positive.

Activations, data, labels, and p must be independent of width and of the
initialization. Probability is under the unconditioned Gaussian law. Infinite
time is taken at each finite width before the width limit. The conjecture
does not demand a uniform positive lower bound on the terminal loss itself.

To prove the conjecture true, one complete admissible example suffices.
To prove it false requires ruling out the stated failure for every admissible
example; a single successful architecture does not refute an existential
failure conjecture. Both resolutions must be distinguished from the previous
question asking for one universally fitting architecture.

## Scope and method

Scientific inputs are the user's conjecture, maintained docs/ and any primary
external sources verified when needed. No other study's unpromoted findings
are dependencies. The root has historical exposure from earlier read-only
tasks; fresh scoped attempts are preferred and any inherited exposure must
be disclosed. No old_docs/ is permitted.

The user supplied no hard effort budget and explicitly requested persistence
until a rigorous resolution. Work proceeds in concrete rounds of construction,
derivation, and hostile checking. No partial route is represented as a full
resolution. An active task goal records this objective.

## Route registry

| Route | Mechanism | Required deliverable | Status |
|---|---|---|---|
| Population capture | A stable nonfitting population state reached from ordinary Gaussian initialization, with finite-width basin transfer | Uniform capture and infinite-time trapping | Suspended; fixed-width basins proved, uniform capture open |
| Escape/sign barrier | Invariant sign or geometric region forcing actual nonfitting escape | An event of nonvanishing Gaussian probability | Suspended; first-layer invariants do not protect readout signs |
| Analytic activation design | Fixed strip-admissible nonlinearities engineered for robust capture | A complete canonical construction | Suspended; hierarchical critical values do not close capture |
| Universal fitting | Residual dissipation, restart certificates, critical-point classification, and Gaussian corrective probes | Exact fitting with the probability needed to negate the conjecture | Main active direction; several sufficient theorems proved, universal bridge open |
| Noncompact or collective mechanism | Escape or a collective transition that survives rare corrective neurons | A new exact dynamical mechanism | Construction suspended; positive route still must exclude noncompact failure |

## Current result

No resolution yet. Scoped attempts produced the reports
`POPULATION_ROUTE.md`, `ESCAPE_ROUTE.md`, `STRUCTURAL_ROUTE.md`,
`HIERARCHY_ROUTE.md`, and `NONCOMPACT_ROUTE.md`. These are
internal derivations, not promoted results or independently audited complete
proofs of the conjecture. Root owns this README. No staging or commits have
been performed.

The user has explicitly redirected the main effort toward proving the
existential conjecture false. Construction branches are suspended. The
current positive proof target is recorded in `UNIVERSAL_FITTING_TARGET.md`:
rule out finite accumulated dissipation along the actual residual, with
probability tending to one, for every admissible fixed pair and triple.
The active scoped work concerns general energy identities, rank and
critical-point geometry, and quantitative Gaussian corrective reservoirs.
No parameter-boundedness assumption or interchange of the time and width
limits is permitted in this target.

The latest internally checked advance is `FINITE_P_RESULT.md`. For
bounded strip-admissible activations and orthogonal inputs, every fixed
readout bound `M` and loss floor `delta>0` admit a finite exponent `p`
and a finite horizon `T`, both independent of width, such that
`P(||w(T)||_{p,n} <= M and L_n(T) >= delta) -> 0`, where the norm is
`(n^{-1} sum_i |w_i|^p)^{1/p}`. This strengthens
`BOUNDED_HEAD_CANONICAL_EXCLUSION.md`, which used the maximum readout.
The proof includes unconditioned canonical Gaussian sampling and all
trained-layer feedback. The exponent may depend on `M,delta` and the
fixed problem; exponent two, exponent four, and one finite exponent
working for all bounds and thresholds remain open. Neither readout
moment boundedness nor exclusion of loss floors shrinking with width
is proved, so the full conjecture remains unresolved.

The follow-up `ALL_TIME_MOMENT_RESULT.md` clarifies the next proposed
bridge. Moment bounds for every fixed exponent do not automatically
compose with the finite-exponent exclusion, because their bounds may
grow with the exponent. Fixed-time moment concentration gives a precise
sufficient comparison. A separate new example with realizable orthogonal
data has an open canonical Gaussian fitting-escape basin at every fixed
width: loss tends to zero while every readout diverges. This refutes
almost-sure and expected all-time moment bounds even when restricted
to large widths. The basin probabilities need not survive the width
limit, so asymptotic moment tightness remains unresolved.

### Completed search rounds

1. **Positive-readout saturation.** Explicit sine activations give attracting
   positive-loss basins with positive Gaussian probability at every fixed
   width. The known neighborhoods do not give a probability bounded below
   uniformly in width. Positive initial readout velocities do not preserve
   readout signs; an exact canonical trajectory demonstrates a later sign
   change. Reopen only with a coupled capture or invariant argument that
   controls the corrective population.
2. **Infinitely many critical values.** A fixed strip-admissible activation
   supports attracting positive loss levels tending to zero. This addresses
   the possibility that the conjecture's finite-width floors shrink with
   width. Different occupied levels can instead provide enough feature
   directions for exact fitting, so collective selection of a bad level is
   still unproved. Reopen with a genuine selection mechanism.
3. **Nonnegative first-layer collapse.** For nonnegative periodic first
   features and `phi_2(z)=z^2/(1+z^2)`, two negative-label samples can be
   trapped at zero first features while a positive-label sample is fitted.
   Strict copositivity of `W^T diag(w) W` suffices for a local minimum and an
   attracting neighborhood. Gaussian restricted singular-value estimates
   permit copositivity with a small negative readout component. An exact
   entropy identity controls average cumulative readout depletion. It does
   not control the most negative readout: along an algebraically collapsing
   feature path, a large Gaussian row can accumulate an arbitrarily large
   adverse impulse. This is an obstruction to the proposed uniform bound,
   not a proof that every such trajectory escapes.
4. **Signed cancellation and angular attraction.** The escape route constructs
   strip-admissible signed activations whose adverse readout impulse is bounded
   along a prescribed algebraic feature collapse, including a trainable scalar
   row. This removes one tail obstruction in that reduced system. It does not
   prove the required collapse in the network. The structural route derives
   exact early readout growth bounds, an angular reduction of quadratic
   collapse, and an open attracting sector for a quartically flat first
   activation under the full finite-width flow. Gaussian capture remains
   unproved. Its proposed negative-backpropagation escape branch is obstructed
   by an exact coupled energy identity.
5. **Invariant and critical-tuning audits.** Natural quadratic balances reduce
   to first-column invariants that leave an interpolating readout accessible.
   The rank-two feature-scaling analogue forces an affine activation. A
   zero-copositivity-margin collapse state with invertible W is a saddle;
   a fluctuation argument around that boundary requires actual separatrix
   capture. These are restrictions on specific routes, not a universal
   no-failure theorem.
6. **Nonradial cancellation audit.** The scalar signed-impulse estimate does
   not extend to arbitrary collapsing feature vectors. Two fixed algebraic
   modes admit row coefficients whose adverse impulse grows without bound;
   this survives trainable-row feedback in the prescribed-feature model.
   Replication preserves the example with bounded full row norm. The exact
   derivation is in Section 11 of `STRUCTURAL_ROUTE.md`. It invalidates that
   proposed uniform estimate, not the full network construction.
7. **Shrinking-floor dynamics.** `HIERARCHY_ROUTE.md` constructs explicit bad
   minima with vanishing loss floors and diverging readouts. Old wells remain
   trapped under a fixed positive-definite feature metric until readout sign
   changes produce correctors. Alternating residual signs can release a well,
   but a projection identity prevents the proposed adjacent-extremum sequence
   from synchronizing at distinct projection states. Full first-layer coupling
   remains essential. Autonomous elimination through an oscillatory tail is
   also obstructed, as recorded in Section 7 of `POPULATION_ROUTE.md`.
8. **Softplus critical-point structure.** Section 12 of
   `STRUCTURAL_ROUTE.md` proves a transversality lemma for the three unit
   inputs. With softplus in the first layer and a nowhere-zero outer
   derivative, every finite positive-loss critical point with nonzero
   readout is a strict saddle. The proof gives an explicit mixed Hessian
   direction, and does not assume a nonsingular middle matrix. It does not
   prove bounded trajectories or saddle avoidance from the zero-readout
   initialization slice. Constant-feature rank-one critical points prevent
   a proposed stronger exclusion.
9. **Exact escape sector.** `NONCOMPACT_ROUTE.md` constructs an invariant
   sector of the full canonical all-block flow, with zero initial readout,
   admissible activations, realizable labels, and positive-definite Gaussian
   feature Grams, on which parameters diverge and the loss converges to a
   strictly positive constant. The sector itself has Gaussian probability
   zero. A nearly vertical row calculation exhibits corrective unstable
   directions, so neither a positive-measure basin nor uniform capture has
   been proved.

### Earlier constructive round

An earlier construction uses a nonnegative shifted first activation with a
true zero and a signed second activation of the form `phi_2(z)=z^2 P'(z)`,
where `P` is positive on the positive axis. A narrow positive spike is intended
to amplify a large positive readout population through the third sample,
while the other samples subsequently collapse toward the first-activation
zero. The isolated positive-sample stage and its Gaussian cone estimates are
recorded in `POPULATION_ROUTE.md`. The exact first-column balance may
force third-sample feature growth when the trained second-layer signal is
large. Equations (38)--(52) of `ESCAPE_ROUTE.md` now prove such a feature
boost for an actual single-sample flow with a smooth linear-growth second
activation, with exponentially high Gaussian probability. A weighted forcing
estimate is still needed to transfer it to the spike/negative-well activation.
The nonradial cancellation extension was disproved in the prescribed-feature
model, as recorded above. No all-time three-sample capture estimate follows
from the single-sample boost.

The decisive missing bridge remains simultaneous canonical training of all
three samples. A frozen feature vector, a prescribed collapse, a favorable
mean-field stage, or a fixed-width attracting sector cannot replace it. The
reports are working derivations and have not received complete independent
reviews. No training experiments have been run in this study.

### Live proof obligation

The current new candidate is `phi_1(z)=tanh(z)^(2k)` and
`phi_2(z)=tanh(z)^2`, with fixed integer `k`, orthogonal inputs and labels
`(-1,-1,Y)` for a large fixed positive `Y`. This is a candidate, not a
failure theorem. Both activations have even minima, so collapse can depend
on a collective quadratic form rather than the sign of each readout.
`EVEN_MINIMUM_CAPTURE.md` is the fresh candidate analysis;
`ESCAPE_ROUTE.md` and Section 14 of `STRUCTURAL_ROUTE.md` contain the
assigned full-flow identities and obstructions.

For the auxiliary quadratic outer activation, the first-feature potential
with derivative `2 phi_1 / phi_1'` is exactly
`Psi(a)=sinh(a)^2/(2k)`. Its Gaussian average is of order `1/k`.
This gives a possible small budget for the bad samples' movement of the
middle matrix. The missing estimate is preservation of a positive
quadratic form on nonnegative feature vectors despite negative readouts
and the simultaneously trained positive-label sample. The quadratic
outer calculation alone is not an admissible example; the actual
bounded-derivative outer activation must be treated without replacing
its dynamics.

The actual `tanh^2` calculation in `ESCAPE_ROUTE.md` now gives conditional
matrix-travel and average negative-readout budgets, with the required
derivative weights included. Two limitations are proved: ordinary
copositivity does not supply the derivative-weighted lower bound, and a
small average negative-readout mass does not control its effect on the
quadratic form. Section 14 of `STRUCTURAL_ROUTE.md` also gives an exact
full-flow example where one readout crosses zero despite arbitrarily
small normalized bad-feature energy and small middle-matrix travel.
These defeat those proposed sufficient estimates; they do not disprove
Gaussian capture for this activation pair.

`EVEN_MINIMUM_CAPTURE.md` additionally proves initial copositivity of
the derivative of the unweighted matrix with exponentially high
probability for sufficiently large fixed `Y`, using a verified Gaussian
cone bound robust to deleting a small row fraction. It constructs bad
local minima with mixed readout signs for the exact admissible pair.
Thus neither the initial geometry nor the mere presence of a negative
head settles capture. Preservation of the derivative-weighted estimate
and control of extreme readout depletion remain unproved.

### Checked finite-time advance

Sections 8.1--8.7 of `EVEN_MINIMUM_CAPTURE.md` now establish a
width-independent finite-time comparison and conditional tail argument for
the actual coupled flow. The coordinate
`q(a)=integral_1^{|a|} ds/g'(s)`, with `g=tanh^(2k)`, removes the
first derivative from the first-layer equation. Removing one first neuron
from the forward pass makes its initial Gaussian weight column independent
of the remaining dynamics. The resulting comparison is uniform even when
that neuron's initial first-layer coordinates are arbitrarily extreme.
It gives a sub-Gaussian bound on that neuron's displacement over every fixed
time interval, with constants depending on the interval but not on width.

Conditioning on rare initial first-feature patterns and using an expectation
bound for their failures proves survival of a positive fraction through the
fixed interval. Independence of their survival events is not assumed. The
survivors supply a bounded-norm separator for the entire feature paths,
which gives a positive conditional Gaussian probability of a second-layer
probe that remains saturated on the two bad samples and near zero on the
third. A full-flow comparison transfers that probe to an actual trained row.
The independent derivation at the end of `ESCAPE_ROUTE.md` gives the same
conditional first-neuron tail uniformly over the complete initial matrix A.

The frozen complete candidate file has SHA256
`5899c661bdebbd893c8200ad0c43e38e41634392ca4791da00d7e73efa385502`.
The fresh isolated review `FINITE_TIME_CAVITY_AUDIT.md`, SHA256
`1a3fff1302e56dff6a68cb154e5c7aa4aad403a9c5b7d99aa4afab8955f83896`,
read the complete file and found no substantive error in Sections 8.1--8.7.
Its small quantifier clarifications are part of the accepted statement:
independent canonical initialization, positive finite horizon, nonnegative
tail parameter, and a sufficiently large initial operator-norm cutoff.
The root also read the complete new proof, the complete audit and the
independent tail derivation. The audit checked Section 4's Gaussian cone
theorem only as quoted; it did not independently retrieve its external
proof. These are internally checked finite-time results, not a resolution
or promotion of the failure conjecture.

The exact remaining probabilistic hypothesis in this argument is event
(24) for parameters satisfying (25): the bulk must retain positive bad
residuals while its positive heads and middle-matrix operator norm remain
controlled long enough for the probe to become strongly negative. Crude
finite-time bounds grow too quickly to establish that event. Even if it is
established, the result is loss of copositivity at a finite time; recovery,
capture by another basin, and eventual fitting remain possible. The next
analysis in `EVEN_MINIMUM_ANGULAR_ESCAPE.md` tests the actual angular
dynamics near collapse instead of identifying noncopositivity with escape.

### Other current structural checks

Section 15 of `STRUCTURAL_ROUTE.md` constructs an open successful region on
the exact zero-readout slice whenever the outer activation has two distinct
critical values. For a periodic first activation, such a region exists in
every product of first-layer phase cells. Its probability may shrink with
width, so it does not contradict the conjecture.

`HIERARCHY_ROUTE.md` now gives an entire bounded-strip Hermite interpolation
activation with prescribed critical values and curvatures. It supports bad
local minima with mixed head signs and actual local synchronization under
the full flow. It does not supply a Gaussian capture mechanism. The exact
shared preactivation equation also shows that the largest initially occupied
scalar well need not remain the largest: other rows can push a critical
coordinate across its boundary. Thus neither a scalar maximum principle nor
the collective dissipation identity closes selection of a terminal level.
The root read these complete new sections and checked the stated local
conclusions; their global capture claims remain explicitly open.

The side conditions (initial descent, feature motion, realizability, and
global flow existence) are not the principal bottleneck. A complete positive
answer still requires an event of unconditioned Gaussian probability at least
one fixed `p>0`, for all sufficiently large widths, on which positive loss
persists for infinite time. A complete negative answer requires a universal
no-failure result. Neither an initial rank calculation, a population-time
limit, nor a fixed-width open basin proves either statement.

### Checked angular distinction

`EVEN_MINIMUM_ANGULAR_ESCAPE.md` now resolves the narrower angular question
in both directions. A matrix `S=P-L b b^T` can be noncopositive and still
have a nondegenerate positive angular minimum for the homogeneous potential
`(A^(2k))^T S A^(2k)`. The construction allows a Gaussian negative row `b`
and an adaptively chosen positive semidefinite part `P` of rank `n-1`.
It embeds into the exact canonical network and gives an open sector of
full-flow trajectories converging to positive loss. The shared parameters
move a finite total distance in this local argument. The sector is centered
at nonzero readouts; it supplies no probability under the required zero-head
initialization.

Conversely, if `P` has bounded operator norm and a fixed strictly positive
quadratic lower bound on nonnegative vectors, a sufficiently strong negative
Gaussian row makes every positive-valued angular stationary point a strict
saddle, with exponentially high probability. The sufficient negative-head
size is independent of width. This holds simultaneously for all adaptive
matrices `P` with those bounds; independence of `P` and the row is not
assumed. The constructive example evades this theorem because its positive
cone margin tends to zero. Neither assertion proves that the relevant
geometry persists along Gaussian training, or that a moving trajectory
avoids a saddle stable set.

The complete angular source is frozen at SHA256
`8af2517c4917368c5973489c99fa5697251e5608f3a3ec12181dd6cb2afb0984`.
The fresh isolated complete review `ANGULAR_COLLAPSE_AUDIT.md`, SHA256
`2836a82de6bf706cce3b4442aaa6f09711af8487a36d801c6379ce39ec88e73f`,
passes these claims. Two wording clarifications are accepted: apply the
inverse function theorem in the two active positive coordinates, rather
than differentiating the small parameter raised to a fractional power at
zero; and obtain positivity of the third output-kernel diagonal from
`f_3=Y>0`, hence a nonzero third top-feature column. The root read the full
proof and full audit. This is an internally checked partial result.

### Additional restrictions and the next mechanism

Section 16 of `STRUCTURAL_ROUTE.md` rules out universal smooth first
integrals depending only on `W,w` for a nonaffine analytic outer activation
with bounded real derivative. The claim quantifies over every label and
every initial parameter, so it does not exclude label-specific quantities,
first-layer-dependent quantities, or invariants restricted to the zero-head
reachable set. A separate exact construction shows that the determinant
sign of `W` can change from zero-head initialization.

The final appendix of `HIERARCHY_ROUTE.md` shows that every finite-time
state reached from a full-rank analytic start is connected to an exact fit
by a nonincreasing-loss path. This is a statement about loss sublevel
geometry, not about the actual gradient trajectory. `ZERO_HEAD_CONSTRUCTION.md`
also checks that a small singular value of the full square initial Gaussian
matrix does not by itself give a small singular value on the independent
three-dimensional sample-feature space.

`EXTERNAL_FAILURE_CHECK.md` checks primary landscape results against the
exact model. The applicable absence of suboptimal compact setwise strict
local minima does not exclude attraction to a non-strict bad set. Existing
wide-network bad-minimum constructions do not supply the stipulated
Gaussian probability. The root read these complete additions; none resolves
the conjecture.

The new mechanism under examination uses analytic stationary inflection
points on a lattice, with activation values reproducing the identity there.
For a rank-two unit-input triple, simultaneous lattice capture could force
all feature vectors into a common plane without requiring every neuron to
occupy the same scalar well. Local attracting sectors alone are insufficient.
The current bottleneck is global phase capture, followed by control under
the actual coupled dynamics and both readout signs. No capture theorem is
claimed and no numerical training experiments have been run.

### Lattice phase results and their exact limitation

Section 17 of `STRUCTURAL_ROUTE.md` and the independent prompt-only
derivation `LATTICE_TILTED_FLOW.md` prove an open running set for the
first, odd stationary-inflection activation. Its planar tilted flow has an
identity spatial return map on an open set of regular trajectories, so
local pinning cones do not give almost-everywhere pinning. An asymmetric
perturbation preserves the integer activation values and the local jets
while breaking that identity. The exact first variation of the return is
derived, but its sign is not established. A proposed persistent periodic
orbit argument was withdrawn: the glide half-map can exchange disconnected
running components and has no regular fixed point in the symmetric model.
The root read the full independent report.

Section 18 gives a different, fully resolved phase mechanism. For three
equilateral unit inputs summing to zero and
`phi_B(z)=z-sin(2*pi*z)/(2*pi)+B*(1-cos(2*pi*z))/(2*pi)`,
the periodic potential `V(A)=sum_a phi_B(A.x_a)` has only lattice local
minima when `B>sqrt(3)`. Its other critical points are explicitly classified
as two maxima and three saddles per cell. Consequently almost every initial
phase under `A'=-grad V(A)` converges to an integer lattice point. The
activation is entire with bounded derivative on every fixed horizontal
strip; its values on the lattice reproduce the identity. The root checked
the complete classification and convergence proof, which also received a
separate prompt-only calculation within the scoped attempt.

This phase theorem still does not give a canonical failure example. Under
a fixed positive normal residual, an already negative readout ascends this
potential and cannot converge to its zero-valued lattice. At the proposed
full-network lattice critical point, any negative readout supplies a
negative middle-layer Hessian direction. The Gaussian start has both signs
of initial readout velocity with high probability. A complete construction
must prove the necessary later sign correction, or use a different branch;
the phase theorem cannot assume it.

`POSITIVE_HEAD_INVARIANCE_FRESH.md` supplies a separate actual-flow check:
with `phi_1=tanh`, `phi_2=2+tanh`, and one fixed sufficiently small label
scale multiplying `(10,-1,-1)`, every readout initially has positive
velocity, yet a fixed positive fraction become negative at a fixed time
with probability tending to one. Its uniform finite-time comparison,
realizability and positive population Gram are proved, and the canonical
time normalization is explicit. This sharpens the warning about initial
signs; it is not a terminal-loss counterexample. The root read the full
derivation and checked its estimates.

### Population support obstruction: scope checked

`PARTIAL_HOMOGENEITY_SCOPE.md` checks the relevant primary partially
homogeneous population theorem and proves two conditional extensions for
the unregularized characteristic equations. A full zero-readout sheet is
a separating support, but a finite Gaussian sample is not that sheet.
On a compact parameter domain, convergence of the correlation forces in
the `C^1` norm and a uniform first-readout-moment bound rule out a nonzero
limiting correlation, with the stated regular-value and boundary conditions.
On all of Euclidean parameter space, a stronger uniform bound on every
readout gives a direct alternative without the radial-boundary or Sard
conditions. The root read the complete report and checked both new proofs.

A converging shared parameter can enter these statements when it produces
the required uniform dictionary and force convergence. The conclusion is
optimality for the limiting dictionary; its ability to fit the labels must
still be proved. Neither extension supplies a uniform particle approximation
when both the number of top neurons and their parameter dimension grow.
Even a valid theorem that finite-width terminal losses tend to zero would
not imply that the probability of a strictly positive terminal loss tends
to zero. The conjecture permits positive floors shrinking with width.

The next bounded test is an actual-flow finite-particle construction with
such shrinking floors, using a fixed analytic dictionary and zero readouts.
It is explicitly a test of this remaining mechanism, not a substitute for
embedding it in the stipulated dense two-hidden-layer network.

### Noncompact trajectories: exact results and capture gaps

`NONCOMPACT_INVERSE_TAIL.md` proves an exact zero-readout escape in the
invariant symmetric sector for the strip-admissible pair
`g(z)=z+epsilon*tanh(z)` and
`phi(z)=z/(1+z^2)^((q+1)/2)`, with `0<q<1/5`.
The first-layer scale grows as `t^(1/3)`, the middle scale as its fourth
root, and the limiting loss is strictly positive for the stated fixed
labels. Entry from exactly zero readout and the asymptotic rates are proved.
The same report derives exact coupled first-layer/middle-layer variations:
there are `n-1` modes growing exponentially in the first-layer scale to the
power `3/4`. Thus this escape is linearly unstable, and its initial symmetry
sector has Gaussian probability zero. This does not establish that the
departing nonlinear trajectories fit. The root read the complete report
and checked the balance identities, invariant-region estimates, canonical
factors, transverse equations, and architecture side conditions. A follow-up
examines unequal hidden channels inside the larger invariant sector.

`SHRINKING_FLOOR_TOY_FRESH.md` now has actual terminal theorems, superseding
its earlier conditional-only status. For the analytic dictionary
`h(theta)=sin^2(pi*theta)*(1,s,s^2)`, `s=(1+exp(theta))^(-1)`,
one zero-readout particle approaches its cell's right endpoint with
distance proportional to `t^(-1/5)` and readout proportional to `t^(2/5)`.
Its output converges to the projection onto the endpoint feature ray.
A strict, proved head-margin barrier extends this to an open basin at every
fixed width at least three, where the label is realizable and initial
feature rank is three almost surely. The resulting Gaussian lower bound is
`p_I^n`, which decays with width; its loss floor is fixed. The report also
proves actual sign crossings on other open Gaussian sets, so initial
positive head velocities do not establish capture. The root read and
checked the complete original report and continuation, including the
terminal-limit and rate arguments. These are dictionary results, not a
scalar-activation realization of the requested dense architecture.

The decisive outstanding requirements remain a fixed scalar activation
pair in the exact dense model and a failure event whose unconditioned
Gaussian probability is bounded below independently of width. Neither
the sector escape nor the dictionary basin supplies these requirements.

### Current positive direction: universal identities and a complete special case

The root has read the complete `CELL_EMBEDDING.md`, including its redirected
rank, criticality, and initial-motion sections. For every admissible pair
and triple, both initial sample-feature matrices have rank three almost
surely at every width at least three. Both hidden feature maps have nonzero
second time derivative almost surely. The proof covers rank-two inputs;
it uses independence of three nonaffine analytic ridge functions, then
conditional full Gaussian support at the second layer. Analyticity of the
flow gives full feature rank outside a discrete set of finite times.
Thus the conjecture's initial-descent and hidden-motion qualifiers are
automatic; terminal loss is the remaining probabilistic question.

Section 19 of `STRUCTURAL_ROUTE.md` gives exact energy, norm-balance, and
residual identities for arbitrary admissible activations. The root checked
the complete section, including an independent derivation of the tangent
kernel recorded in `UNIVERSAL_FITTING_TARGET.md`. A new complete positive
theorem says that if the residual remains parallel to its initial value,
then the zero-readout canonical flow fits exponentially and has finite
total parameter length. If `v=y/||y||` and
`q0=v^T Q2(0) v>0`, the residual norm is at most
`||y|| exp(-(2/3) q0 t)`, and the total length in the mobility metric is
at most `||y||/sqrt(q0)`. This proves boundedness in that case. The result
is automatic for one sample, but its fixed-direction hypothesis has not
been proved for general triples. The exact generalization identifies
residual rotation as the sole additional term in its convexity calculation.

`POSITIVE_RESERVOIR_ATTEMPT.md` also proves a conditional result for the
logistic dictionary toy: if its population flow fits, a fixed finite-time
neighborhood of initial parameters must develop negative heads. The root
read and checked the full cumulative-energy argument and finite-time
transfer. This does not prove its fitting hypothesis or finite-width
terminal fitting. It illustrates why a quantitative probability bound for
transported correctors remains necessary.

The active next steps are a restart theorem from small current loss,
architecture-specific control of residual rotation, and a sharper
classification of bounded bad critical states. The original universal
claim remains open; these results do not change its quantifiers or the
order of limits.

The restart and finite-critical-point calculations are now complete in
`POSITIVE_RESTART_ROUTE.md` and `UNIVERSAL_CRITICAL_ROUTE.md`. The root read
both complete reports and checked their proofs. The restart theorem gives
an explicit condition on the current loss, current feature Gram, and
current middle-layer operator norm that proves exponential fitting and
finite remaining parameter length. Energy bounds control the required
upper norms at each fixed time. Consequently one strict loss/Gram
inequality at a deterministic finite time, together with convergence of
those quantities in probability, would establish exact terminal fitting
with probability tending to one. The required entry inequality is not
proved for arbitrary activations and labels; population fitting alone
does not imply it.

The critical-point report classifies local minima whenever the first
feature matrix has rank three. It proves fitting for bounded trajectories
whose first features retain rank three at every accumulation point, when
the second activation has a nowhere-zero derivative. For general allowed
activations, it also shows why deterministic avoidance is insufficient:
`phi1=tanh`, `phi2=2+cos`, coordinate inputs, and `y=(2,13,3)` have a
positive-loss attracting manifold whose basin meets the zero-readout
initialization slice in an open set at every fixed width. The terminal
loss there is exactly `2`. The Gaussian probability is strictly positive
at each fixed width but is not bounded below uniformly in width. This is
an obstruction to a deterministic universal fitting proof, not a
resolution of the stated asymptotic conjecture. Further positive work
therefore targets rank collapse, residual-direction coercivity, and
quantitative Gaussian entry into a fitting basin.

The critical-point report now also closes the local rank-collapse gap for
the narrower class with invertible input matrix and nowhere-zero
derivatives of both activations. The first feature entries are valid
local coordinates in this case. Every finite positive-loss critical point
with a nonzero readout is a strict saddle, at any first-feature rank. An
explicit mixed second variation proves this, and the report gives lower
bounds on the number of unstable directions. The root checked the full
extension. This still needs saddle avoidance for the actual Gaussian
hidden-weight/zero-readout slice and control of unbounded trajectories;
neither follows from a full-dimensional random-initialization theorem.

The completed cone test in `POSITIVE_RESTART_ROUTE.md` shows that requiring
a solid residual cone to be invariant and uniformly coercive does not
weaken full-kernel coercivity: applying its conditions to each frozen
kernel forces the same minimum-eigenvalue lower bound. An exact PSD
example illustrates how small finite-system residual components can
eventually dominate despite population exponential fitting. It is an
obstruction to the proposed inference, not a canonical-network
counterexample. The root checked the complete continuation.

`UNIVERSAL_ROTATION_ROUTE.md` establishes two conditions forcing
nonintegrability of the squared readout norm without assumed boundedness,
then derives fitting under explicit trained-layer persistence hypotheses.
Its separate small-label bootstrap obtains persistence directly from
canonical initialization. The root checked the complete report, including
the width dependence of its Frobenius-norm constants. Its exact
transformed-coordinate calculation also excludes one proposed nonlinear
matrix-balance primitive; it does not exclude every possible invariant.

`BOUNDED_CRITICAL_LOSS_GAP.md` proves a width-independent positive gap
above zero among finite critical losses when the first-feature matrix
has rank three and outer preactivations lie in a fixed bounded interval.
The proof restricts to the nonzero residual coordinates and uses the
finite set of scalar activation critical values there. If the global
set of critical values is finite, as for `2+cos`, no preactivation bound
is needed. A precise probability bridge shows how convergence of terminal
loss values to zero would then imply exact fitting probability tending
to one, provided the stipulated finite critical accumulation points
occur with the required probability. Those additional trajectory claims
remain unproved. The root derived the result; a separate scoped internal
check passed, including inactive heads and empty critical-value sets.

`BOUNDED_CORRECTOR_PROBABILITY.md` proves a finite-horizon sampling
theorem for a fixed bounded smooth dictionary with zero readouts. For
each fixed readout bound and positive loss floor, a single initial
sampling event forces either departure from that readout bound or loss
below the floor by a deterministic time. Its probability bound decays
exponentially with width. The proof treats the empirical residual
adaptively through a transported zero-readout probe family; it assumes
neither population fitting nor a terminal convergence time. The root
read and checked the complete proof. This is a dictionary theorem;
its hypotheses do not yet hold for the coupled dense architecture.

`TAPE_GAUSSIAN_SUPPORT.md` removes the ambient-dimension obstacle for
one auxiliary part of that extension. Along an independent external
feature tape of bounded normalized energy, a Gaussian row has a
width-independent positive probability of tracking any probe with a
bounded initial Gaussian shift norm. An orthogonal projection on a
finite time grid gives the small-ball estimate; exact Volterra equations
give feature/readout stability. The root read and checked the complete
proof. Canonical energy supplies the required tape bounds, but its
dependence on the tested row cannot be ignored. The report explicitly
retains this boundary and identifies an order-one first-layer feedback
term omitted by an independent deleted-row probe.

The support report's completed uniform extension covers every
bounded-norm probe on one event of probability at least `1-J exp(-N p)`
for `N` independent Gaussian rows, with constants independent of ambient
width. This event permits adaptive residual and probe selection; it
still requires the feature tape to be independent of the tested rows.
`EXTERNAL_TAPE_CORRECTOR.md` supplies the matching deterministic
corrector statement for a time-varying tape under explicit first-Gram,
residual-action, and feature-action bounds. Its correctors live in a
three-dimensional subspace, and its block-local norm estimate avoids a
circular dependence of the required horizon on itself. The root read
and checked both extensions. Their combination is an external-tape
result. The response and reservoir results below now resolve a specific
finite-time transfer for bounded activations and orthogonal inputs;
bulk mean-square closeness alone remains insufficient.

`TOP_ROW_CAVITY_BRIDGE.md` proves a normalized bulk error of order
`sqrt(s/n)` after deleting predetermined `s=o(n)` top rows on a fixed
time interval, for orthogonal inputs. It also computes the order-one
initial acceleration mismatch of an independent trained-row probe.
`TAGGED_RESPONSE_ROUTE.md` includes the missing response through the
entire linearized cavity. For any fixed number of tagged rows, it proves
a joint error of order `sqrt(log(n)/n)` to conditionally iid Volterra
probes, with the row's own training and first-layer return both retained.
The Gaussian estimates precede the insertion of adaptive controls;
cross-tag return terms vanish for a fixed tag count. The root read and
checked the full proof. It requires bounded activations, bounded first
three derivatives, and orthogonal inputs, and concerns fixed finite time.

`MEMORY_PROBE_CORRECTOR.md` proves terminal fibers and forcing stability
for a general bounded response kernel. It also demonstrates why those
facts alone do not justify a local correcting-neuron argument: stored
memory can move a feature even on a block with zero tape action. Its
endpoint-pattern argument avoids that obstacle by suppressing feedback
from time zero. Bounded nonconstant outer activations have arbitrarily
flat near-extremal feature values whose eight sample patterns span
three-dimensional prediction space. An exact cumulative residual
identity forces one such constant pattern to accumulate a large head
when the loss has a fixed positive floor. The report's separate passive
response energy lemma is conditional and is not needed for the endpoint
argument.

`CONSTANT_FEATURE_RESERVOIR.md` constructs the required nearly constant
forcing paths for every bounded nonconstant analytic first activation
with orthogonal inputs. A single monotone activation branch supplies
two distinct endpoint values. Conditional column-cavity displacement
bounds preserve enough of eight initial feature patterns on each fixed
interval. Their averages yield bounded-norm Gaussian shifts realizing
every constant target in a fixed ball, with arbitrarily prescribed
fixed confidence. The norm and probability constants may deteriorate
severely with time; no infinite-time reservoir is claimed.

Combining those results, `BOUNDED_HEAD_CANONICAL_EXCLUSION.md` proves an
unconditional canonical probability statement for this bounded subclass:
for every fixed head bound `M` and loss floor `delta>0`, some deterministic
finite time `T` satisfies
`P(max_i |w_i(T)| <= M and L_n(T) >= delta) -> 0`.
The proof first fixes its time and feature accuracy, then the reservoir
confidence and Gaussian success probability, then a fixed number of
independent cavity probes, and finally increases width. It includes all
trained-layer feedback. A separate scoped check is recorded in
`CONSTANT_RESERVOIR_AUDIT.md`.

This excludes simultaneous width-independent uniform readout bounds and
a fixed positive terminal loss floor with nonvanishing probability.
It does not prove those readout bounds, exclude terminal losses shrinking
with width, or cover general nonorthogonal inputs and unbounded admitted
activations. The full existential conjecture remains unresolved.

`HEAD_ENERGY_BRIDGE.md` gives a precise way to replace the maximum-head
condition by normalized energy: along suitable geometric horizons, a
divergent sum of block lengths times correcting-neuron probabilities
would rule out every fixed positive loss floor. The proof uses the
exact cumulative residual balance, endpoint head increments, exchangeability,
and disjoint time costs. The root read and checked the full derivation.
The current explicit Gaussian support certificate does not satisfy the
required rate. A finite-energy stopped-head construction demonstrates
why positivity of each finite-horizon probability and bounded normalized
moments alone cannot supply that rate; it is an obstruction to that
inference, not a canonical-network counterexample.

### Finite normalized readout moments

The user's requested weakening of the maximum-readout hypothesis is
proved with a finite exponent chosen for each bound and loss threshold.
`FINITE_P_RESULT.md` states the result and its exact quantifiers.
`RESERVOIR_CONCENTRATION_PROOF.md` strengthens the constant-feature
reservoir to fixed positive survivor fractions with probability tending
to one. Its regular increment coordinates avoid unbounded random branch
coordinates. Replacing `k` first-layer initial rows changes a soft
survivor count by at most `C_T sqrt(k/n)`; changing the standard Gaussian
middle matrix has Lipschitz constant `C_T/sqrt(n)`. Hamming-distance
concentration and Gaussian concentration give a vanishing count variance.
The resulting constant-forcing seed norm and positive Gaussian support
probability are independent of a separate confidence parameter and of
the subsequently fixed tag count.

`FINITE_P_SAMPLING_ROUTE.md` then transfers conditional iid tagged probes
to a positive empirical fraction of actual large readouts. It first
holds an arbitrary sample size fixed while increasing width, and only
then increases the sample size. On the fixed-loss-floor event, a fixed
fraction `q>0` of readouts exceeds `B>M`, with probability tending to
one. Hence `||w(T)||_{p,n} >= B q^{1/p}`; choosing
`p > log(1/q)/log(B/M)` proves the exclusion for `M>0`.
The same exponent excludes an all-time normalized moment bound together
with a fixed positive terminal loss floor. Both statements retain the
bounded-activation and orthogonal-input assumptions.

`RESERVOIR_CONCENTRATION.md` contains a separate complete derivation and
an explicit check of both new proofs, including constant uniformity and
the order of limits. The sampling author also checked the complete root
concentration proof. The root read all new reports and checked the
concentration, empirical sampling, exponent selection, and exact transport
identities. These checks are internal, not promotion reviews.

`FINITE_P_FRESH_ROUTE.md` records exact second- and fourth-moment tail,
energy, and column-transport estimates. They improve instantaneous bounds
but do not establish a prescribed exponent two or four. The finite
exponent result above avoids an unproved time-rate condition by choosing
the exponent after fixing the horizon and its positive corrective mass.
No uniform finite exponent, moment boundedness, or complete fitting
theorem follows from this advance alone. No experiment was run.

### All-time moment-bound investigation

The user next requested all-time normalized moment bounds for every
finite exponent, with the aim of excluding fixed positive terminal loss
floors as width grows. The precise outcome is summarized in
`ALL_TIME_MOMENT_RESULT.md`.

`MOMENT_PROFILE_CLOSURE.md` proves that each fixed-time empirical
readout moment has variance at most `C_{T,p} n^{-1/2}+C_{T,p}e^{-cn}`.
As a consequence, even one nontrivial all-time quantile bound at a fixed
exponent gives a deterministic cap at every fixed horizon. Combining
this with the actual-neuron fraction theorem excludes a loss floor
`delta` if some finite exponent satisfies
`C_p < sup_T c_delta T q_delta(T)^{1/p}`. The right-hand profile
diverges with the exponent, but arbitrary finite bounds `C_p` need not
grow more slowly. An abstract Gaussian stopped-head construction obeys
all fixed moment bounds, finite energy, and the finite-exponent exclusion
while retaining a positive auxiliary loss floor; it is explicitly not
a canonical-network counterexample. The root read and checked the full
concentration, quantile, and profile argument.

`ALL_TIME_MOMENT_OBSTRUCTION.md` proves a different, fully canonical
statement. With `phi1=2+cos`, `phi2=(z-1)sech(z)`, orthogonal coordinate
inputs and labels `(1,0,0)`, an open set of width-one Gaussian hidden
initializations has `W,w -> +infinity` and loss tending to zero. Both
hidden layers move, the labels are exactly realizable even at width
one, and the Gaussian population Grams are positive definite. Thus
every positive readout moment has infinite all-time expectation there.
The original proof also constructs a replicated escaping sector at
every width, which by itself has Gaussian probability zero above one.

The new `ALL_WIDTH_FITTING_ESCAPE_ATTEMPT.md` goes beyond that sector:
it proves a nonlinear forward-invariant tube around a late portion
of the replicated trajectory. First-layer offsets and middle-row
differences contract; readout and within-row differences have finite
total drift. Two-sided tracking by the exact tangent-kernel quotient
retains the finite-readout correction that makes the mean middle
weight increase. The scalar zero-readout trajectory enters the tube,
so finite-time continuous dependence gives an open set of canonical
Gaussian hidden initializations at every fixed width. Every readout
diverges on that event while the loss tends to zero. Consequently
all-time expected readout moments are infinite at every width, even
if any fixed finite set of widths is discarded. The basin probability
may shrink with width, so this does not refute large-width asymptotic
tightness or produce a positive-loss failure.

The root checked the full fitting-escape proof and the complete
nonlinear tube extension. A separate scoped
adversarial check is in `ALL_TIME_MOMENT_OBSTRUCTION_AUDIT.md`, which
records the frozen candidate hash and confirms the vector field,
trapping inequalities, escape, fitting, realizability, Gaussian Grams,
replication, and probability scope. It is an internal check, not a
blind promotion review. The full-width extension also received a
complete separate check in `ALL_WIDTH_FITTING_ESCAPE_AUDIT.md`, with
no mathematical correction required. Its frozen audited hash is
`7db36b675bb8626d6557fae3831f5cfb7ec242fc78f4731b145700e7fb12c103`;
the original candidate-status line predates this completed audit.
The independently developed
`ALL_TIME_MOMENT_ATTEMPT.md` gives a width-one positive-loss escape,
but its labels are not realizable at that width. The realizable
fitting escape is the relevant obstruction to a blanket boundedness
claim. The root read and checked that additional derivation as well.

The remaining target is all-time moment tightness after the width
limit with a strong enough moment-growth profile, or a direct proof
excluding each fixed positive terminal loss floor. Neither follows
from finiteness of every individual moment. No experiment, external
application write, promotion, staging, or commit occurred in this round.
