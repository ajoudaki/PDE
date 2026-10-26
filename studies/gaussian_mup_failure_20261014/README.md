# Canonical Gaussian μP failure with three samples

This new study investigates the user's 2026-10-14 existence conjecture: fixed strip-holomorphic nonlinear activations with bounded first derivatives, three unit inputs in R³ distinct up to sign, fixed realizable nonzero labels, positive definite initial population feature Gram, and a width-uniform positive probability of positive infinite-time training loss under exact two-hidden-layer μP gradient flow. The initialization is unconditioned iid canonical Gaussian with exactly zero readout. Both hidden representations must move and the initial loss must decrease strictly. Infinite time is taken at each finite width before width increases.

Status: the original conjecture remains unresolved by this investigation. After the user requested a harder continuation, further independent routes examined collective basins, mixed critical-value levels, first-layer rank collapse, and dense matrix dynamics. They produced additional exact reductions and obstructions, but no width-uniform probability bound or universal convergence theorem. No numerical training experiments were run. A finite enumeration checked Gaussian pairing coefficients in a diagnostic proof. No result has been promoted to the maintained book or code.

Inputs: the user's full mathematical statement, maintained `docs/index.qmd` and `docs/notation.qmd`, relevant established book sections as inspected, required proof/research/notation skills, and primary external literature if verified. No other study is an input. The user model keeps its first-layer normalization Ax and its exact zero readout; these override differing book conventions.

Root owns this README and `initial_geometry.md`. Three independent prompt-only scoped agents investigated (1) construction, owning `collapse_obstruction.md`; (2) convergence/no-go, owning `fixed_width_traps.md` and `vanishing_loss_traps.md`; and (3) trap geometry, owning `structural_checks.md`. Their first-round scientific inputs excluded each other's approaches and repository research. Cross-pollination occurred only after first-round outputs were frozen. Fresh isolated agents check the complete frozen mathematical inputs, without study history or prior verdicts, in `core_review.md` and `hierarchy_review.md`. Root alone would perform Git transactions; none were performed. Existing concurrent changes remain untouched.

Required resolution: a complete construction satisfying every quantifier with a width-uniform Gaussian probability bound, or a theorem excluding every admissible construction. Fixed-width bad minima, exponentially rare initialization events, numerical plateaus, compact-time limits, small-label convergence, and initial positive definiteness alone do not resolve the question.

## Results and evidence

| Claim | Mathematical status and exact scope | Evidence |
|---|---|---|
| Original existence conjecture | Open in this study: neither true nor false established | Missing common positive lower bound on the entire failure event |
| Initial geometry | Proved: for the question's three inputs and nonaffine analytic first activation, both recursive Grams are positive definite; at every n≥3, both empirical feature matrices have rank three almost surely. Hence any labels are realizable and nonzero labels give strict initial descent | [Initial geometry](initial_geometry.md) |
| Automatic nontrivial feature motion | Proved and independently reconstructed: for every admissible fixed setup and n≥4, both hidden feature matrices have nonzero second derivative at initialization almost surely. The full requested failure probability therefore equals the probability of positive limiting loss | [Automatic motion](automatic_motion.md), [isolated review](automatic_motion_review.md) |
| Fixed-width failure | Proved construction with phi1=tanh, phi2=3+cos, inputs e1,e2,e3, labels (1,1,5): for every n≥3 there is a Gaussian-positive open event with limiting loss exactly 1 and nonzero acceleration of both feature matrices | [Fixed-width traps](fixed_width_traps.md) |
| Vanishing positive trap losses | Proved construction with one fixed admissible activation and labels (1,1,2), possessing infinitely many attracting manifolds with strictly positive losses tending to zero. Each basin intersects the exact zero-readout plane at every n≥3 | [Vanishing-loss traps](vanishing_loss_traps.md) |
| Obvious common-well events | Proved: the union of the all-neuron/common-well initialization boxes in that hierarchy has probability tending to zero. This is NOT a bound on the full attraction basins or full failure probability | [Probability calculation](vanishing_loss_traps.md#the-unresolved-probability-quantifier) |
| Readout positivity | Falsified as a general invariant: positive labels and positive bounded activations can yield negative readouts starting from zero, robustly on a Gaussian-positive open set | [Structural checks](structural_checks.md) |
| Finite stationary-loss spectrum | Proved, conditional on rank-three first features at a finite stationary point and finitely many second-activation critical values; the possible positive stationary losses have a width-independent gap | [Structural checks](structural_checks.md) |
| Complete collapse to A=0 | Proved obstruction: with nonconstant labels and n≥2, an A=0 point predicting their mean is not a local minimum, including cancellation and zero-readout degeneracies | [Collapse obstruction](collapse_obstruction.md) |
| Mixed levels in the constructed hierarchy | Proved conditional endpoint obstruction: if readouts stay bounded and feature rows converge to the constructed symmetric levels, two distinct levels imply zero loss. The common limiting feature vector also fits; a positive-loss endpoint in this class requires all rows at one identical finite level | [Hierarchy continuation](hierarchy_round3.md) |
| Rank loss cannot replace outer criticality in a substantial subclass | Proved: for independent inputs and a first activation satisfying phi1·phi1''<0 at every critical point, every local minimum has w·phi2'=0 on samples with nonzero residual, even if H1 loses rank. If phi2' never vanishes, all local minima fit | [Rank-loss obstruction](no_go_round3.md) |
| Equal-column finite collapse | Proved under explicit conditions: a row with equal preactivations on opposite-sign residual samples yields a descent direction, including a cubic direction when the quadratic coefficient vanishes. Gaussian critical-interval confinement supplies such rows with high probability | [Collective-basin route](wide_basin_round3.md) |
| Dense matrix near-null mechanism with linear first activation | Diagnostic only: a conserved matrix and elementary Gaussian moments imply AᵀA/n is bounded below uniformly in time with high probability. Exactly linear phi1 is inadmissible; no all-time extension to nonlinear perturbations was established | [Linear diagnostic](collective_metric_round4.md) |
| Dense effective-readout mechanism with linear second activation | Diagnostic only: typical Gaussian top weights immediately create a positive fraction of negative effective readouts. The synchronized first-layer extremum reference trajectory approaches a strict saddle with high probability. Exactly linear phi2 is inadmissible | [Reverse-layer diagnostic](reverse_metric_round4.md) |
| Positive-loss escape at infinity | Exact shallow symmetric diagnostic: with phi=sqrt(1+s²), the indicated rank-two inputs, and labels c(1,1,sqrt2)−d(1,1,−sqrt2), c>d>0, zero-readout trajectories at every nonzero symmetric first-row initialization diverge with shrinking readout and positive limiting loss. An open basin is proved within the restriction; no full-network or Gaussian-probability lift is proved | [Noncompact route](noncompact_round5.md) |
| Rank-two cone and tail tuning | Exact admissible feature-cone construction and frozen-residual scalar identity. The evolving-residual escape theorem shows why the scalar diagnostic's separatrix cannot be used to exclude an open basin in actual training | [Dependent-input route](dependent_inputs_round5.md), [correction by full residual feedback](noncompact_round5.md) |

The fixed-width and hierarchy constructions retain the exact initialization plane, original block mobilities, nonlinear activations, and actual hidden feature motion. Their basin probabilities are strictly positive separately at each width; no lower bound uniform in width is claimed. The base trajectories with exactly stationary hidden features are only centers used to construct open basins. Perturbations with explicitly nonzero feature accelerations supply the required nontrivial feature motion.

The finite-width flow is globally defined and has a nonnegative limiting loss by its energy identity. A sufficient fitting condition is divergence of the time integral of the smallest readout-Gram eigenvalue, but initial positive definiteness does not give that condition.

The distinction between exact failure and small loss is essential: even a theorem that the endpoint loss converges to zero in probability as width grows would not show that the probability of a strictly positive endpoint loss tends to zero. The hierarchy supplies actual admissible positive-loss traps approaching zero, rather than only an abstract logical example.

## Checks and provenance

The starting checkout HEAD was `99f81da53ffd64ad8d27ce89a45e3232b4eceb90`. Only this new study folder was edited. No Git index changes, commits, worktrees, or maintained scientific files were made.

All proofs use elementary finite-dimensional differentiation, analytic-function properties, Gaussian full support, and local Taylor/energy estimates. No unverified external optimization theorem is imported. The core and hierarchy reviews record exact file hashes and reconstruction results. The root also reconstructed the tensor-independence argument, checked the feature-acceleration formulas, and checked the collapsed-point descent proof.

Internal checking on 2026-10-14:

- [Core review](core_review.md): PASS for the fixed-width failure construction and initial geometry/conditional fitting. It reconstructed every mathematical implication and the Gaussian event. Presentation corrections to [initial_geometry.md](initial_geometry.md) were rechecked in the report's addendum.
- [Hierarchy review](hierarchy_review.md): PASS for the hierarchy, the common-well probability bound, and the structural results. Its explicit chain-rule completion connecting hidden parameter acceleration to second-layer feature acceleration was incorporated into the sign-change example and rechecked in an addendum.
- The collapse obstruction was checked directly by the root after fixing a missing displayed addition sign and inline delimiters. Its source SHA256 is 2b24a30ed292b0bb40bbba1f5928a0bca86f12ae40cc1be9d5fa660df197afe1. No separate isolated review or formal verification is claimed for that auxiliary result.

These checks establish only the stated partial claims. They do not establish the original conjecture, authorize promotion, or provide any width-uniform failure probability.

The resumed search used fresh scoped routes for collective basin capture, hierarchy compatibility, and probability obstructions. Their new proofs were read and checked by the root. The automatic-motion reduction received a separate isolated complete reconstruction; its report records the frozen versions and any recheck. No independent review of the other continuation notes is claimed. The finite critical-loss-spectrum proposition in the hierarchy continuation reproduces an earlier structural result and is not counted as a new theorem.

A final fresh pair of prompt-only routes examined noncompact dynamics and rank-two input geometry. Their exact shallow escape theorem corrects a tempting but invalid inference from a frozen limiting residual: a vanishing tangential residual remains decisive after multiplication by diverging features. The root checked the complete sublevel proof, zero-readout entry argument, cone inequality, and scalar diagnostic. These are limited-model results and have not received separate isolated review.

Two further primary papers were screened: Chen--Vanden-Eijnden--Bruna's [feature-learning convergence paper](https://arxiv.org/pdf/2204.10782) fixes the readout weights and the initial embedding in its main model; [arXiv:2205.09860](https://arxiv.org/pdf/2205.09860) concerns noisy, regularized mean-field training. Neither supplies the required theorem for the exact fully trained flow. These screenings are not proof dependencies.

External literature screening included Chizat–Bach's [2018 optimal-transport paper](https://proceedings.neurips.cc/paper_files/paper/2018/file/a1afc58c6ca9540d057299ec3016d726-Paper.pdf) and Petit–Poon–Peyré's [2026 shallow-model paper](https://arxiv.org/pdf/2605.10775). Their inspected results have distinct shallow-model and convergence/support hypotheses. They are contextual screening, not proof dependencies or a claim about the exhaustive literature status of this conjecture. Maintained book theorem statements were screened for scope; no unproved extension of their activation, label, initialization, or limit-order conditions was used.

Reproduction is by direct verification of the linked complete proofs and the frozen-hash review reports. There are no experimental data, simulation settings, or numerical outcomes to reproduce.

## Remaining authorized research

The highest-leverage unresolved step is a width-uniform estimate for full attraction basins under unconditioned Gaussian initialization, including configurations whose neurons start in different activation wells and the coupled motion of the first layer. The established local neighborhoods are inadequate. To disprove the conjecture, one must show that the probabilities of its full joint event have liminf zero for every admissible fixed setup. Exact asymptotic fitting with probability tending to one along a width subsequence for each setup would suffice, but is stronger than the necessary event statement. Approximate fitting or absence of one selected trap is insufficient.

No candidate full resolution is ready for promotion or presentation as a true-or-false answer. Further work must introduce a mechanism addressing this probability/long-time step, rather than repeat fixed-width trap constructions.

The automatic-motion theorem makes the central quantifier especially explicit: a positive answer requires one fixed setup with liminf over widths of P[L_n(infinity)>0] strictly positive. A negative answer requires this liminf to be zero for every admissible fixed setup. The added collapse and diagnostic results cover only specified subclasses and mechanisms. Neither side of this final quantifier has been proved.

### Route disposition after the resumed search

| Route | Exact result | Unresolved step / condition for reopening |
|---|---|---|
| Collective capture at finite critical points | Fixed-width basins exist; separate-neuron attraction and initial box bounds do not control dense coupling | An all-time bound on full Gaussian attraction basins, including rare escape-capable rows |
| Infinite critical-value hierarchy | Mixed constructed symmetric levels fit under bounded-readout feature convergence | A compatible family of mixed levels, or a proof of collective synchronization with uniform probability |
| First-layer rank collapse | Specific finite-collapse mechanisms are ruled out by descent directions or critical-point conditions | Activations outside the stated sign condition, noncompact collapse, or a genuinely different rank-two mechanism |
| Dense matrix diagnostics | Exact all-time covariance protection for a linear bottom; sign mixing and saddle reference path for a linear top | A valid all-time nonlinear argument; finite-time perturbation alone is insufficient |
| Noncompact feature cones | Exact positive-loss escape and zero-readout entry in a shallow symmetric restriction | A full two-hidden-layer trapping region and a width-uniform unconditioned Gaussian entry probability |

No route supplies a complete candidate proof. The investigation does not assert that the conjecture is false, true, or known to be open in the literature.
