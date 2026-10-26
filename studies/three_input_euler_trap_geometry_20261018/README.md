# Geometric characterization of positive-loss Euler traps

## Research contract

Started 2026-10-18. This is a new investigation of current-state geometry,
not a claim that canonical initialization reaches a bad state. Inputs are
three unit vectors in R^3, with no parallel or antiparallel pair, and fixed
real labels. Both hidden activations are z^2/sqrt(3). All three parameter
blocks train by the canonical muP Euler updates; the readout is averaged
by 1/n and the loss is ||f-y||^2/3.

The requested target is a non-circular necessary-and-sufficient condition
on the present full response state for future sufficiently small Euler
continuations to remain above positive loss. Exact stationarity, local
attraction, and arbitrary-state basin membership are distinct claims.
Pairwise historical Grams are not presumed to close nonlinear updates.
Finite-width and population statements, including the topology of a
neighborhood, must be distinguished explicitly.

Allowed research inputs: this study, the maintained docs/ and code/ with
their designated inputs, and verified primary external sources. No prior
study is imported. The model is supplied directly by the current task.
No numerical training campaign is authorized or planned.

## Results and precise boundary

The synthesis is [RESULT.md](RESULT.md). It contains the shared model,
proofs of the exact fixed-point criterion and full-rank collapse structure,
and links to the complete landscape and Euler-basin arguments.

- Exact, no rank assumption: a state is fixed by every positive Euler step
  precisely when its residual lies in the nullspace of the three-block
  tangent Gram.
- Exact, positive lower-feature Gram: every stationary sample is either
  fitted exactly or predicted as zero. The complete pointwise conditions
  account separately for zero and nonzero readout populations.
- Exact, finite width and full lower rank: all positive-loss local minima
  have a strict common readout sign and fit exactly the labels of that
  sign. Rank-deficient counterexamples prevent dropping the rank hypothesis.
- Conditional, actual all-block Euler: a test computed entirely from the
  present finite-width state certifies an open basin above a positive loss
  floor for every sufficiently small future step sequence. Divergent total
  step size gives convergence to that floor. Zero labels are covered.
- Conditional, nonatomic population geometry: full lower rank and localized
  finite-rank perturbations exclude positive-loss local minima in the stated
  forward finite-moment topology. This is not an Euler escape proof.
  Uniform-norm topology instead permits sign-protected minima.

The requested global necessary-and-sufficient characterization of all
nonstationary states' eventual bad basins is **not resolved**. Neither is
canonical Gaussian reachability, a width-uniform bad-basin probability,
nor unconditional fitting. Population restart domains and the topology are
explicit qualifications, not presumed consequences of moment bounds.

## Proof files and internal checks

- [STATIONARY_GEOMETRY.md](STATIONARY_GEOMETRY.md): independent prompt-only
  route `trap_stationary_geometry`; complete finite-width local landscape,
  degenerate examples, and topology comparisons.
- [EULER_BASIN.md](EULER_BASIN.md): route `trap_euler_basin`; guided after
  initial independent work by the sign-classification mechanism. Explicit
  constants, current-only certificate, and all-variable-step proof.
- [POPULATION_GEOMETRY.md](POPULATION_GEOMETRY.md): independent prompt-only
  route `trap_population_characterization`; exact population certificates,
  rare-set descent, topology/domain qualifications, and Gram counterexamples.
- [AUDIT_POPULATION.md](AUDIT_POPULATION.md): reconstruction of the frozen
  population and synthesis files; exact hashes and corrections recorded there.
- [AUDIT_EULER.md](AUDIT_EULER.md): separate reconstruction of the frozen
  Euler-basin proof; exact source hash and checked constants recorded there.

Root read and reconstructed all three complete route proofs, including the
normalization, full-rank separation, local-minimum descent paths, rare-set
operator lift, explicit Hessian bounds, and Euler segment/path-length
bootstrap. Mathematical and rendering corrections were made before the
final source freezes. Internal checks are scoped to the stated conditions;
they are not independent promotion reviews. No simulations or external
theorem dependencies are used, and no numerical reproduction is claimed.

Only this study's new files were written. Root owns README.md and RESULT.md;
each route owns its named proof and assigned audit. No book/paper changes,
promotion, Git staging, or commit was performed. The remaining research
obligation is global basin classification, including singular feature limits
and noncompact trajectories; no such conclusion may be inferred from the
local theorems.
