# Three-input finite-Euler hitting after explicit TP closure

Latest hard-configuration test (2026-10-18):
[HARD_TAIL_RESULT.md](HARD_TAIL_RESULT.md) records twenty new attempts on
the worst early grid, clustered and near-antipodal cases. Eighteen causal
rebuilds at four pilot step sizes and larger validation resolutions do not
produce an accepted loss below 0.5 or 0.2; their accuracy/horizon checks fail.
Two fitted-tail proposal attempts stop before Euler because float64 weights
underflow. Attractive pilot reductions disappear under refinement. This is
an inconclusive fitting experiment and a numerical-method limitation, not a
nonfitting or population-divergence theorem. The plan, complete failures,
reference extraction, implementation audit and reproduction are linked there.

Latest numerical-reliability outcome (2026-10-18):
[TAIL_RELIABILITY_RESULT.md](TAIL_RELIABILITY_RESULT.md) supersedes any
optimistic interpretation of the six/100-step fast-solver outputs. Verified
one-sided Gaussian norm bounds reject the six-step candidate's frozen
geometry, and reject the 100-step performance configuration by step eleven.
Arbitrary-point replay, outward-rounded tail checks and automatic fail-closed
screening are implemented. A subsequent field-adapted importance sampler
reproduced six selected frozen sixth-step norms empirically in 3.75 CPU
seconds across both proposal campaigns; the first proposal's failure on
forward features is retained. These estimates remain uncertified. Efficient
certified 50–100-step integration remains open; no fitting theorem or
exact-population divergence follows from these frozen-circuit checks.

Started 2026-10-16 for the user's explicit request to use the just-completed
finite-step geometry machinery to return to the fitting question. This is a
new fitting study, distinct from computing the geometry alone. The user
specifically selects that machinery as the input to this investigation;
therefore the permitted source is
`studies/three_input_explicit_tp_geometry_20261016/RESULT.md` and its cited
maintained dependency `docs/02-gaussian-reuse.qmd`. No other study is an input.

## Contract

Three unit inputs in R^3, no pair parallel or antiparallel, any fixed real
labels. Both hidden activations are z^2/sqrt(3). Canonical independent
Gaussian first/middle weights, exactly zero initial readout, simultaneous
Euler with block mobilities (n,1,n), loss ||f-y||^2/3. For every such dataset,
seek one step h>0 and finite integer K, independent of width, whose fixed
finite-program population loss at K is at most 1/2. Each (h,K) is fixed
before width tends to infinity. The trivial initial-loss case is included.

No frozen layers, adaptive steps, altered initialization, clipping,
small-label premise, or assumed population-flow convergence may replace
this contract. Positive definiteness at each finite step, a conditional
descent bound, exact computation, and special-data fitting are not the
requested general hitting theorem.

## Work plan and ownership

Root owns this README and synthesis. Three independent scoped proof routes
will investigate algebraic step selection, a descent/potential mechanism,
and a persistent source/geometry mechanism. Each receives the same exact
contract and selected explicit source, without other routes' arguments.
Each owns only its assigned flat report. No stochastic training campaign,
shared-book change, main compression-note change, or Git mutation is planned.
Exact deterministic algebra verification is in scope. The current bounded
round uses at most three workers plus root; audit effort is reserved for a
complete candidate. Stop honestly if a theorem-strength gap remains.

## Outcome and check status

The general hitting theorem is still open. [RESULT.md](RESULT.md) records
the exact contract, checked finite-stage statements and missing implication.
No negative fitting example was obtained. In particular, no conclusion in
this study removes a small-label hypothesis from the compression results.

The three initially independent routes are complete:

- [ALGEBRA_ROUTE.md](ALGEBRA_ROUTE.md): each fixed-count common-step loss
  polynomial has an attained strict improvement; optimizing the common step
  at successive counts does not supply a monotone induction. Explicit
  counterchecks distinguish scalar crossings and label rescaling from fitting.
- [POTENTIAL_ROUTE.md](POTENTIAL_ROUTE.md): every finite nonfitting state has
  strict local descent, with an exact degree-fourteen trial-step loss
  polynomial and discrete homogeneous energy identities. On actual mixed-label
  data the current Gram need not dominate its initial value even at tiny step.
- [SOURCE_ROUTE.md](SOURCE_ROUTE.md): quantitative positive finite-stage
  feature-Gram bounds, an exact innovation bound, and the limitation of using
  fixed input degree and preserved source jets alone. The guaranteed curvature
  lower bound is summable, and the concentration example is not a reachable
  trajectory counterexample.

[INITIAL_DIRECTION.md](INITIAL_DIRECTION.md) is a root-derived supplement:
the label-weighted feature-Gram quadratic form increases to second order
at the first hidden update, even though a diagonal entry can decrease.
Its direct finite-network gradient identity isolates the later missing
history-alignment control. This supplement is outside the frozen isolated
audit packet and does not prove hitting.

Root read all reports completely and checked their nontrivial algebra and
proofs. Exact standard-library rational calculations verified the optimized
linear-example minima and the neural small-step Gram coefficient -72. An
optional SymPy attempt failed due to missing installation; no result depends
on it. No stochastic experiments were conducted.

[AUDIT.md](AUDIT.md) records a fresh isolated audit of all three complete
route reports, RESULT.md and the selected explicit-geometry source. Root
read that report completely. The audit caught two omitted addition signs
in the synthesis displays; both were repaired and reread before acceptance.
The corrected finite-stage claims passed, explicitly without resolving the
general hitting target. Its exact-arithmetic checks independently reproduced
the six small-step Gram coefficients, their value -72 on the stated labels,
and the optimized linear minima. No promotion or external-theorem audit is
claimed. The root-only INITIAL_DIRECTION supplement is outside this packet.

Audited RESULT.md SHA256:
4d8e28b720764daea326f6ec6fd1ae926820b23471b7644e01f71f3162eb7f3d.
Full audit SHA256:
cbbf8cdd2da829673769c964379de374bec7af2d1fee46eb6de1609a67a2c975.

The selected source was read at SHA256
d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc.
POTENTIAL_ROUTE.md is frozen at
916e0ee502859e09560dbd08cd7d2f7f55d9ebd1dbed190ea0e7aa449e8168dc;
SOURCE_ROUTE.md at
7b4c22fb872ae3c5ac605cacaa7727e1f7a8274d847c07077d3ec03eaa47b3ea.

The highest-leverage outstanding obligation is a reachable-state estimate
that forces enough cumulative descent with one common Euler step. Another
proof of finite-step nondegeneracy, or closure at another finite order, does
not by itself reopen a route. No main-document update or commit was requested
or performed. The bounded proof-search round is complete, with the target
unresolved rather than conditionally declared solved.

## Authorized full-history-potential continuation

The user's next request explicitly continues this fitting investigation
through a richer potential of the complete forward/backward response
history, not only the last feature Gram. The new target is a finite,
causally evaluable potential P_t >= L_t and a single contraction factor
rho in (0,1), independent of width and step index, such that
P_{t+1} <= rho P_t while P_t >= 1/2. The fixed common Euler step and
rho may depend on the fixed data. The state includes both-layer source
polynomials and covariances, all historical pairings and trained-memory
coefficients; pairwise Grams alone are not silently assumed closed.
Potential finiteness and an initial bound must be proved rather than
defined using an unknown future hitting time. No stochastic experiment,
optimizer alteration, shared-document edit, or commit is authorized here.

Root owns the full-history synthesis. Independent scoped attempts use
separate HISTORY_ALIGNMENT.md, HISTORY_DISTANCE.md, and HISTORY_RATE.md
reports. They will test actual candidate potentials and keep identities,
conditional contraction, and the unconditional target distinct.

### Full-history continuation outcome

[FULL_HISTORY_POTENTIAL.md](FULL_HISTORY_POTENTIAL.md) is the current
consolidated continuation report. It does not supersede the frozen earlier
finite-stage audit or claim that its open theorem has been resolved. The
new report defines a nonnegative, full three-block historical distance and
the potential P=L+D/[16(1+B)], with the explicit initial comparator norm
B=y^T Q_0^{-1}y. Its exact drift gives a direct negative residual term,
signed past-current hidden work, comparator feature drift, and the exact
Euler remainder. The proposed sufficient contraction invariant is stated
and proved sufficient, but is not proved along every canonical trajectory.
The general finite-step hitting target remains open.

The continuation reports are:

- [HISTORY_ALIGNMENT.md](HISTORY_ALIGNMENT.md): full-history candidate,
  exact drift, conditional fixed-factor contraction, and favorable initial
  orthogonal-input calculation. A subsequent exact planar, fixed-label,
  arbitrarily-small-step example disproves the stronger proposed invariant
  that its signed history work is always nonpositive. It does not disprove
  the weaker drift budget or fitting itself. A final bounded check of a
  Gaussian dual-Hermite interpolating comparator also gives adverse initial
  alignment on the same data, so that particular change of comparator does
  not repair the sign. This final extension was root-checked but is outside
  the frozen independent-audit inputs.
- [HISTORY_DISTANCE.md](HISTORY_DISTANCE.md): exact common historical
  interpolants exist at every finite prefix, but a hard-constraint distance
  has a positive jump on an actual pre-hitting trajectory. Soft constraints
  remove that particular discontinuity. The full-tangent inverse-distance
  candidate has an exact Hessian and discrete increment; its all-step sign
  is unproved.
- [HISTORY_RATE.md](HISTORY_RATE.md): full-gradient creation, historical
  alignment, residual rotation and exact finite-Euler energy terms. Its
  local extension proves a coefficient-four initialization inequality for
  the trained middle layer at general geometry and for the complete network
  at orthogonal geometry; neither is an all-step invariant. Finite rational
  checks elsewhere in the report are labeled as checks, not proofs.

The consolidated report also observes that the tangent inverse-distance
route does not logically need a uniform full-Gram gap: a proved decrease
of that residual-specific distance, together with nonincreasing loss,
would suffice by the same finite distance-budget argument. That decrease
has not been established.

Root read the complete route reports, checked the drift identities and
conditional implications, and independently verified the planar
counterexample's coefficient reduction and exact rational linear algebra.
No stochastic experiments were run. A scoped independent internal check,
[HISTORY_ALIGNMENT_AUDIT.md](HISTORY_ALIGNMENT_AUDIT.md), verified the
anchored candidate, conditional contraction, orthogonal quartic, planar
counterexample, strict crossing bound and the consolidated tangent-distance
observation. Its frozen hashes delimit the checked inputs. Other route
extensions are not silently included in that audit. The check does not
supply the missing trajectory invariant and is not a promotion review.

No changes to maintained book, paper, integrated compression results, or
Git index were made in this continuation. No commit was requested or made.

## Authorized positive/negative continuation

The user explicitly asks to continue the same unconditional hitting target
by alternating attempts at an actual canonical failure mechanism and a
positive invariant. The step and horizon may depend on all fixed data,
but not on width. A failure for one chosen step, an off-trajectory bad
state, a rare finite-width basin, or failure of a particular potential
does not negate this existence statement. No new numerical training
campaign is authorized; exact deterministic algebra remains in scope.

The bounded concurrent round has three complementary assignments:
UNCONDITIONAL_HISTORY_BUDGET.md seeks a signed cumulative-work or corrected
potential estimate; CANONICAL_ESCAPE_ATTACK.md attacks reachable
positive-residual limits and turns genuine obstructions into positive
lemmas; EULER_TAIL_OBSTRUCTION.md tests whether polynomial Gaussian tails
obstruct the actual fixed-step model. The first two start in fresh scoped
contexts; the tail route continues the earlier source-route context and
is not labeled a blind independent attempt. Root explores the shared
finite-step and variational structure and owns the synthesis. Completed
candidates will be cross-checked before any unconditional claim. No
shared-document change or Git mutation is planned.

### Positive/negative continuation outcome

The current synthesis is
[POSITIVE_NEGATIVE_CONTINUATION.md](POSITIVE_NEGATIVE_CONTINUATION.md).
The original general common-step hitting question remains unresolved,
and no nonfitting canonical counterexample was obtained. The new results
do not change any compression theorem or remove its small-label condition.

The route registry for this round is:

- **Comparator alignment:**
  [UNCONDITIONAL_HISTORY_BUDGET.md](UNCONDITIONAL_HISTORY_BUDGET.md)
  proves a finite, initialization-only degree-four comparator that repairs
  the first adverse signed history term for every admissible geometry and
  nonzero labels. It also computes the exact cost of orthogonal halfspace
  corrections; their best improvement is only their own second-order
  innovation energy. The local subproblem is complete. The global route
  remains blocked on a reachable cumulative-work bound. Reopen with a
  proved signed/amortized estimate, not merely positive innovation.
- **Canonical escape:**
  [CANONICAL_ESCAPE_ATTACK.md](CANONICAL_ESCAPE_ATTACK.md)
  proves full cached source rank for generic steps with nonzero labels,
  both-sign readout support for mixed labels, an actual tangent-energy
  inequality, and normalized loss-decreasing variations at the actual
  finite-stage states. The finite-stage claims are complete. The fitting
  route remains blocked on quantitative actual-gradient escape: the
  sign populations may become arbitrarily rare. Reopen with persistent
  usable mass or a direct nonsummable-progress estimate.
- **Quadratic Gaussian tails:**
  [EULER_TAIL_OBSTRUCTION.md](EULER_TAIL_OBSTRUCTION.md)
  proves an exact cubic leading-coefficient recursion, factorial moment
  and actual-gradient lower bounds, and an unconditional fit-or-label-
  crossing alternative for orthogonal inputs with positive labels. Its
  gradient-divergence conclusion has explicit extra nonvanishing
  hypotheses. Crossing and moment growth are not negative fitting
  examples. This bounded route is complete; reopen only with control
  after signs change or a conclusion addressing every permitted step.
- **Moving feature-span balance:**
  [MOVING_SUBSPACE_BALANCE.md](MOVING_SUBSPACE_BALANCE.md)
  is a final cross-pollinated extension of the escape route. It isolates
  the exact extra term omitted by a frozen-feature invariant and gives a
  finite-width bound, plus an actual first-update obstruction to one
  lower-energy-only payment. Root checked its derivation and constants;
  it is outside the frozen independent audit packet. An amortized signed
  transport bound remains unproved.

Root read all four reports in full and checked their substantive algebra.
A bounded exact rational check independently reproduced the comparator's
orthogonal coefficient 6500/147. No stochastic experiment was run.

Two author-independent scoped internal audits were completed in existing
reviewer contexts, not represented as fresh history-blind reviews:

- [CANONICAL_ESCAPE_AUDIT.md](CANONICAL_ESCAPE_AUDIT.md) found a real
  empirical-normalization degeneracy in the original finite-width bump
  construction. The nonzero-moment support selection was repaired and
  rechecked. The corrected candidate hash is
  bd07c708bc514f5e55e279b42d0d655f33f866db729e5b741dc3cceb5b149c0c.
- [BUDGET_TAIL_AUDIT.md](BUDGET_TAIL_AUDIT.md) independently recomputed
  all reported comparator rational values and checked the new proofs.
  Its explicit-history-definition and step-index clarifications were
  incorporated and rechecked. Final budget hash:
  b021a3e260b704d993705965e4bfe9a6714e5ae1c4b1d6833883a78774bffe71.
  Final tail hash:
  ec6ecbdc35da73d1e7f3e4df2fd3b61e6d086fda5e20f29e4c6f32b35ff80fa0.
  A quoted older numerical hard-history bound is outside that audit's
  assigned proof inputs and is not used by the new synthesis.

The selected explicit-geometry source remains the finite TP premise;
the external master theorem was not independently re-audited here.
A primary-source literature screen supplied no theorem used in these
derivations. No paper, maintained-book, integrated-compression, index,
or commit changes were made. The bounded continuation ends with the
requested theorem still open, not with a conditional result relabeled
as its resolution.

## Renewed unconditional search

The user's latest request explicitly continues the same target. A new bounded
round uses three fresh, independently scoped routes before cross-pollination:
STEP_SHOOTING.md tests common-step algebraic/topological selection;
TRANSPORT_HYPOCOERCIVITY.md tests compensation of the moving-feature-span
term; TAIL_SELECTED_FITTING.md tests whether the actual Gaussian-tail
mechanism forces fitting or a genuine obstruction with the required
quantifiers. Root examines a direct residual-specific invariant and screens
applicable primary-source convergence arguments. The scientific source
boundary is unchanged. No stochastic campaign, optimizer modification,
shared-document change, or commit is authorized. Exact algebra is allowed.
Each route owns only its named file; root owns synthesis and this README.
Candidate conclusions require reconstruction and scoped checking before
acceptance; unchanged finite-stage positivity is not a new resolution.

### Renewed search results

The current synthesis is [RENEWED_SEARCH.md](RENEWED_SEARCH.md). The
universal common-step fitting question remains open. A new exact positive
certificate does settle one previously unresolved concrete instance:

- [TWO_STEP_CERTIFICATE.md](TWO_STEP_CERTIFICATE.md) proves that orthogonal
  inputs with labels (4,1,1), physical step 171/2000, and two updates have
  population loss below 1737/10000. Continuity gives an open neighborhood
  of geometries and labels, including nonorthogonal inputs, at the same
  step and count. This supersedes only the earlier statements that this
  particular unequal-label instance was unresolved, not the general status.
  [TWO_STEP_CERTIFICATE.py](TWO_STEP_CERTIFICATE.py) evaluates the selected
  source's two-step formula by exact rational Wick contraction. Root's
  bounded check used thirteen distinct rational steps for one dataset,
  below its forty-point cap; no random training simulation was used.
- [TAIL_FOLLOWUP.md](TAIL_FOLLOWUP.md) proves a quantitative full-loss
  reduction with one common step below every prescribed cap, for positive
  labels and input Grams orientable to nonnegative entries. The gain does
  not reach the target for arbitrary labels, and reselection cannot be
  restarted while keeping the same step and learned state.
- [TAIL_SELECTED_FITTING.md](TAIL_SELECTED_FITTING.md) proves that for
  orthogonal inputs and positive labels, every sufficiently small common
  step reaches a fixed positive output level in at most
  2 log_3(1/tau)+O(1) updates, where tau=2h/3. The physical time vanishes,
  and an upper-feature second moment diverges at least as
  1/(tau log(1/tau)). This excludes bounded-feature, continuous small-step
  population approximation, not every finite fitting witness.
- [STEP_SHOOTING.md](STEP_SHOOTING.md) proves a uniform small-step
  two-update obstruction for labels (R,0,0), and a next-update loss rebound
  along common-step choices that fit the first label at update two. It
  does not exclude other steps or later recovery.
- [TRANSPORT_HYPOCOERCIVITY.md](TRANSPORT_HYPOCOERCIVITY.md) identifies
  signed cumulative moving-feature transport as an endpoint complementary
  matrix energy and writes that endpoint as historical Schur complements.
  The full-state balance alone does not give the missing coercive bound.
- [ADVERSE_TRANSPORT.md](ADVERSE_TRANSPORT.md) then proves an actual
  negative transport asymptotic, -(4850/1357)(tau R)^4, along the canonical
  target-matching family with losses 1/2<L2<L1<L0. The initial-matrix terms
  are controlled by an elementary Gaussian operator-norm bound valid for
  adaptive projectors. This rules out a universal favorable transport sign
  before hitting, not the existence of another fitting path or an integrated
  balance allowing negative terms. Root read and reconstructed the full
  proof; this extension is outside the frozen isolated audit packets.

Root read the candidate reports completely and independently reconstructed
the exact projection and rebound constants. [RENEWED_AUDIT.md](RENEWED_AUDIT.md)
is a fresh scoped audit of the frozen shooting and tail baseline, with no
material defect found conditional on the supplied population-program
identification. Its inputs and hashes are in that report. It did not
independently certify the underlying tensor-program master theorem. The
box-selection extension was checked by root against its complete derivation;
it is outside that frozen packet.
[TWO_STEP_CERTIFICATE_AUDIT.md](TWO_STEP_CERTIFICATE_AUDIT.md) passed the
new certificate after independently recomputing its complete rational
predictions using a different contraction arrangement. It also checked the
neighborhood and width-limit consequences, conditional on the same source
identification. Root read the complete audit before accepting the result.

Cross-pollination began only after the first candidates were frozen. The
tail route disclosed accidental exposure to a sibling's short status
summary and is not represented as a blind independent attempt. A limited
primary-source applicability screen is documented in the synthesis; no
external convergence theorem was imported. No compression result, paper,
maintained book, Git index, or commit was changed.

## Common-step continuation on 2026-10-17

The user requests another attempt at the same unconditional target, not a
new special-case certificate. Three fresh scoped routes now attack distinct
remaining mechanisms: QUARTIC_GLOBAL.md uses the finite-dimensional
quartic predictor and its trainable factorization; COMMON_STEP_TOPOLOGY.md
tests nested selection of one common step beyond a first box exit; and
ALL_STEPS_OBSTRUCTION.md seeks a genuine negative invariant with all-step
and all-horizon quantifiers. Root tests post-crossing residual dynamics and
whether historical geometry supplies a cumulative, rather than instantaneous,
descent estimate. Input scope and the model contract are unchanged. Each
agent owns only its named flat file; root owns this record and synthesis.
No stochastic campaign, shared-document change, or commit is planned.
Exact deterministic verification is allowed. Candidate claims must survive
reconstruction; the universal question is not resolved by another local
lemma, finite-stage positivity, or instance-specific success.

### Common-step continuation outcome

The universal target is still open. The updated
[RENEWED_SEARCH.md](RENEWED_SEARCH.md) distinguishes the new proved
route-level statements from that unchanged status:

- [COMMON_STEP_TOPOLOGY.md](COMMON_STEP_TOPOLOGY.md) proves actual
  output growth before any overprediction, forced next-update overshoot
  of a fitted label while another remains below target, and an explicit
  shrinking bound on all common steps retaining a strict underprediction
  box. Signed energy balances still leave the Euler remainder uncontrolled.
  Its separate scalar cubic-iteration theorem selects a final fourth-moment
  jump with bounded earlier fourth moments, but proves that the penultimate
  twelfth moment diverges. It also proves uniformly vanishing individual
  historical-feature overlaps, without controlling projection onto their
  whole span. These root-checked scalar results test a mechanism, not
  network fitting.
- [ALL_STEPS_OBSTRUCTION.md](ALL_STEPS_OBSTRUCTION.md) extends the
  orthogonal one-large-label shooting branch to every fixed update count.
  Fitting that label leaves transverse outputs growing with a power of
  its size approaching 3/7, while normalized upper features align. The
  coefficient calculation proves suppression exponential in 2^K, but
  using it would leave the proved fixed-K, large-tau-times-label regime.
  No fixed-data all-step counterexample or universal fitting step results.
- [QUARTIC_GLOBAL.md](QUARTIC_GLOBAL.md) gives the explicit quartic
  predictor lift and its missing even factor moments. Its stationary
  classification and Euler energy defects recover earlier facts and do
  not constitute new convergence theorems.

Root read and reconstructed the complete route derivations. The fixed-K
shooting baseline was independently checked by another author in
[ALL_STEPS_OBSTRUCTION_AUDIT.md](ALL_STEPS_OBSTRUCTION_AUDIT.md), whose
frozen input hash and non-history-blind internal-review status are explicit.
Its later coefficient extension is root-checked but outside that frozen
packet. The topology report is internally checked, not independently
reviewed. The finite TP identification remains a supplied premise.

After the independent starts, root suggested a small-step/growing-count
fresh-source mechanism to the two relevant routes. Its application to the
network remains unproved: no upper history-moment estimate controls the
signed transverse updates and Gaussian-reuse corrections through fitting.
This cross-pollination supplied hypotheses, not inherited proof conclusions.
No stochastic training campaign, integrated-compression or maintained-book
change, Git index mutation, or commit was made.

## Authorized circle-grid empirical continuation (2026-10-17)

The user now explicitly requests a population-only numerical experiment:
three circle inputs on a 0.2-radian grid, labels in {-1,+1}, and one common
Euler step/count attaining unhalved mean squared error at most 1/5. This
changes the earlier prohibition on a numerical campaign for this scoped
experiment only. [CIRCLE_GRID_PLAN.md](CIRCLE_GRID_PLAN.md) freezes the exact
grid, full TP model, step-halving schedule, numerical validity gates and
resource limits before implementation. No finite-width network simulation
or replacement dynamics is authorized. Root owns campaign code and synthesis;
reused scoped agents advise on integration and check symmetry/oracle details.
Their reused contexts are not represented as blind independent reviews.
No maintained-document change or commit is requested.

### Circle-grid empirical outcome

[CIRCLE_GRID_RESULT.md](CIRCLE_GRID_RESULT.md) records the completed bounded
campaign. The requested common step/count is **not established**. The
population-only Wick/conditional-Gaussian implementation covers all 7440
ordered labeled configurations (1860 symmetry representatives) through
update three, for h=0.1/2^j, j=0,...,5. Higher-order reproduction and
extended-precision recovery validate all 11160 representative/step pairs.
Hits by update three number 203 at h=0.1, 84 at h=0.05, and zero at the
remaining steps, all with equal labels. This is an early-prefix statement,
not a failure-to-fit conclusion; the smaller steps have shorter physical
horizons at the same update count.

The longer full-history population quadrature failed its predeclared
accuracy and replication checks, including comparison with exact early
steps. Its apparent hits are rejected as evidence, and no longer full-grid
sweep is claimed. No finite-width network, frozen kernel, covariance ridge,
or truncated-history model replaced the intended dynamics. Source audits,
commands, hashes, raw failures, recovery runs and final aggregates are linked
from the report; generated evidence is confined to this study's namespace.
The unresolved task is a reliable longer-horizon population integrator and
then the common h,K test, not another interpretation of the three-step
counts. No maintained theory, integrated compression statement, or Git index
was changed, and no commit was made.

## Authorized integrator repair (2026-10-18)

The user requests the quickest practical correction to the population-only
implementation so that updates four through six can be computed reliably.
[CIRCLE_REPAIR_PLAN.md](CIRCLE_REPAIR_PLAN.md) freezes a small weighted-Gaussian
integration repair, exact-prefix controls, numerical acceptance criteria,
conditional grid extension and a fifteen-minute executed-compute budget.
The previous failed quadrature results are retained. Root owns new repair
code and the current record; scoped reused agents inspect numerical and
algebraic details without claiming independent fresh proof searches.

### Integrator repair outcome

[CIRCLE_REPAIR_RESULT.md](CIRCLE_REPAIR_RESULT.md) supersedes the previous
blanket three-update numerical boundary for the tested stresses, not for
the full grid. Positive-weight integration, exact-prefix source anchoring,
legal singular-innovation factoring and analytic newest-block averaging
produce a reproduced fourth-update mixed-label hit of 1/2 and a reproduced
fifth update on the near-antipodal stress. The latter remains above 1/2,
so four or five updates at h=0.1 do not suffice for the complete grid.
The independent exact-prefix and replication tolerances are unchanged.

Six-update accuracy is still unresolved: both repaired variants fail the
later reproduction gates. Their large, inconsistent values are integration
diagnostics, not nonfitting or divergence evidence. The full-grid count
remains 829/1860 hitting 1/2 by three; no later full-grid count is claimed.
The record contains the static algebra audit, degree-exact conditional
moment tests, failed calibrations, raw runs and source provenance. No
maintained theory or integrated compression document was changed or committed.

## Direct quadratic/Wick continuation (2026-10-18)

The user renews the experiment with an explicit requirement to implement the
attached polynomial/source-covariance induction. [WICK_CONTINUATION_PLAN.md](WICK_CONTINUATION_PLAN.md)
fixes the model, 1/2 first-hitting target, exact-polynomial route, validation
and resources. Root owns the literal backend and synthesis; two fresh scoped
agents study factorized contraction and a specialized fourth update. The
previous numerical sampler is not the backend for this continuation. The
existence of a fitting common step/count is a target, not an assumption.

The current checkpoint is [WICK_CONTINUATION_RESULT.md](WICK_CONTINUATION_RESULT.md):
a compiled, quadratic-specific Hermite contraction completes and reproduces
the fourth update on two preselected mixed-label cases without Gaussian
sampling. One first reaches one half at update four; the near-coincident case
does not. Independent sparse and specialized source-Gram checks and scoped
implementation audits passed, with documented numerical qualifications.
The all-grid common step/count is not established. A general polynomial-DAG
tensor evaluator now independently reproduces the fourth update, including
the mixed-label hit, after correcting polynomial-space roundoff and source
factorization. Its nodal fifth-update outputs fail refinement and are rejected.
A stronger-norm Hermite-coefficient implementation also reproduces update four
but its fifth-update trials have stopped at resource or orthogonality gates.
A streamed finite-Gaunt product passes the earlier raw allocation barrier;
the final tighter trials nevertheless reach their time limits in fifth-source
orthogonalization, without producing a fifth prediction. Their partial prefixes
are retained, not counted as fitting evidence.
The exact-polynomial and approximate-tensor evidence are explicitly separated
in the result note. No later full-grid count or common hitting count is claimed.

## Direct response-geometry algorithm design (2026-10-18)

The user asks for a much more efficient population-only implementation, aiming
at 50--100 Euler steps, and explicitly suggests computing numerical response
inner products without expanding higher moments. This is a theoretical
algorithm-design continuation of the same investigation, not authorization
to reinterpret failed numerical trajectories or to launch another grid sweep.
The canonical dynamics, complete histories, and zero-readout initialization
are fixed. No neurons or dense weight matrices may be constructed.

Root owns `GEOMETRY_FAST_RESULT.md`. Three fresh scoped agents examine exact
coefficient reduction, causal evaluation, and adaptive direct integration;
their files are `GEOMETRY_FAST_EXACT.md`, `GEOMETRY_FAST_CAUSAL.md`, and
`GEOMETRY_FAST_ADAPTIVE.md`. Their initial scientific input is the user-supplied
all-history TP derivation. The existing `CIRCLE_REPAIR_RESULT.md` was then
added to scope so that its already-tested newest-block integration is not
misrepresented as a new method. No other study is added to scope.

The design must distinguish exact changes of representation, conditional
integration complexity, and demonstrated numerical performance. In particular,
Gaussian Stein identities in a producer-function orthonormal basis are being
checked as a way to eliminate formal source-derivative arrays without changing
matrix-reuse corrections. Response-aware importance integration is a separate
candidate for the remaining Gaussian integrals. The acceptance question is
whether these remove the earlier bottlenecks; an algebraically exact recursion
alone is not evidence of a reliable 50--100-step computation. No new trajectory
experiment, maintained-document change, Git-index change, or commit is part
of this design pass.

### Direct geometry design outcome

[GEOMETRY_FAST_RESULT.md](GEOMETRY_FAST_RESULT.md) proves the exact
producer-isometry/Stein substitution for both Gaussian-reuse contractions,
including singular covariances. It removes formal source-derivative histories
and supports a direct retained-rule sweep with O(N m^2 K^2) arithmetic and
O(N m K + m^2 K^2) memory, where N is numerical integration resolution, not
network width. Adaptive replays and precision are additional; N is not proved
small. A complete 50--100-step solver remains unvalidated.

The non-author causal agent checked the algebra, indexing and cost
qualifications. `GEOMETRY_STEIN_CHECK.py` additionally passes 455 exact-rational
scalar checks on 65 polynomial fixtures with four rank patterns, with no Euler
trajectory computation. The companion adaptive note proves a degree-independent
conditional Gram-sampling estimate and a concrete tail-saddle variance bound;
finding and certifying suitable proposals for the actual training response
functions remains open. Existing exact fourth-step and approximate fifth-step
evidence is unchanged. No full-grid count, common hitting time, or new fitting
theorem follows from this representation improvement.

## Authorized derivative-free implementation (2026-10-18)

The user now asks whether the direct geometry method can be implemented
robustly and efficiently. [STEIN_IMPLEMENTATION_PLAN.md](STEIN_IMPLEMENTATION_PLAN.md)
freezes the canonical population-only model, exact-prefix and full-geometry
checks, tail-aware integration variants, conditional longer-horizon tests and
hard resource limits before implementation. Root owns integration/validation
and synthesis; a scoped agent owns the core and another checks the frozen
method and implementation. No finite network or full-grid fitting sweep is
part of this campaign.

### Derivative-free implementation outcome

[STEIN_IMPLEMENTATION_RESULT.md](STEIN_IMPLEMENTATION_RESULT.md) records the
implemented core, positive integration rules, complete historical geometry,
validation tools, binary output and bounded tests. Complete physical geometry
through two agrees with independent polynomial references to about 1e-14 on
all three prescribed cases; the mixed-label cases also pass prediction/source
references through three. A performance-only 100-update run completes in
3.36 CPU seconds including output, at 355.4 MiB peak RSS, without constructing
neurons or dense matrices. It is not accuracy-validated.

The later integration limitation remains explicit: the near case's six-step
geometry agrees across two innovation resolutions/scrambles at fixed root
order eight, but root-order changes do not pass; the mixed case fails the
independent fourth-step prediction tolerance even after refinement. These
outputs do not alter the full-grid count or establish a common fitting horizon.
The new solver removes the algebraic expansion/derivative-history bottleneck,
not the unresolved tail-integration problem. No maintained document or Git
commit is part of this outcome.
