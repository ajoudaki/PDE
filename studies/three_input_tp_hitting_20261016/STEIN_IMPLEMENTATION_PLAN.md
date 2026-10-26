# Derivative-free population solver: implementation and validation plan

Frozen before implementation, 2026-10-18. This continues the user's requested
direct response-geometry algorithm. It does not authorize finite networks,
dense weight matrices, changed Euler updates, clipped responses, truncated
history, a covariance ridge, or a new full-grid fitting campaign. Root owns
integration rules, orchestration, validation and synthesis; a scoped agent
owns the core derivative-free solver. A second scoped agent audits the method
and implementation without authoring that core.

## Decision and hypotheses

H1: producer-space orthogonalization, Stein reuse corrections, and explicit
tail-aware integration yield a faster implementation which passes complete
early-geometry checks and extends the validated numerical horizon.
H0: the algebra is implementable and faster, but tail integration or source
conditioning still prevents reliable longer trajectories. An invalid
calculation is inconclusive about population fitting or divergence.

The model is the prior two-hidden-layer population Euler system with
phi(z)=z^2/sqrt(3), three unit-circle inputs, zero readout, canonical Gaussian
initialization and simultaneous mobilities (n,1,n). Unhalved MSE is initially
one for the prescribed sign labels; tau=2h/3. All histories are retained.
There is no n-sized network object. N below means integration resolution.

## Testbed and matched control

Use the three preselected cases already checked by exact polynomial methods:
angles (0,2,4.2) with labels (1,1,1) and (1,-1,1), and angles (0,3.2,6.2)
with labels (1,-1,1). Primary physical step is h=0.1. A separately labelled
h=0.05 and h=0.01 robustness branch is allowed if h=0.1's longer integrations
fail; it must not be interpreted as validating the h=0.1 trajectory.

Check the complete forward/backward step-three source geometry against the
existing literal Wick implementation. Check predictions through step four on
the two mixed-label cases against the reproduced conditional-Hermite oracle.
Where available, compare full physical-response Grams against an independent
early polynomial contraction. The existing derivative-based weighted solver
is the matched cost/accuracy baseline, not the reference truth for later steps.

## Numerical design

Implement the exact Stein-producer recurrence from GEOMETRY_FAST_RESULT.md.
Use positive integration weights, incremental producer-space reorthogonalization,
and explicit residual/orthogonality gates. Cache exactly repeated calls by
their known causal identities; do not remove small nonzero innovations.
Prefer pointwise residual functions to covariance-Schur subtraction.
Keep all requested response histories and expose their Grams and source factors.

Integration variants are a standard scrambled Sobol Gaussian rule as a control,
and explicit importance mixtures with Gaussian radial powers. Tilting a
k-dimensional block by radius^p gives squared radius chi-square(k+p), with
an analytic density ratio. Prescribed exponent sets are (0,4,16), (0,8,32,128)
and (0,8,32,128,512); equal mixture weights are the initial choice. Apply these
to the initial lower 2D and upper 3D blocks first. A final permitted refinement
applies the same normalized family to one additional early innovation block
when the initial-root mixtures fail. Record all pilots and final settings.
No unknown future trajectory or norm is used to construct the proposals.

Before trajectory pilots, also use a degree-exact two-step product-rule
fixture: lower independent-coordinate orders (10,10,4,4,4,2,2,2), upper
(7,7,7,3,3,3). These cover every physical Gram through two under the quadratic
recurrence. Compare with the literal Wick oracle at 1e-10 normalized error;
this is an implementation check, not a scalable method. A root-only product
variant with orders4,6,8 and Sobol remaining coordinates is a permitted
positive-weight initial-anchor/control rule; its later expectations remain
approximate and must pass the same numerical gates.

Implementation audit refinement, frozen before its pilots: a root-product
rule may calibrate its remaining coordinates to exact zero mean and identity
second moment by a nonsingular centered triangular transformation of its
fixed nodes, retaining all positive weights. It remains approximate Gaussian
cubature at higher degrees; the transformation and moment defect are recorded.
An alternative fixed-node initial-root Hermite moment calibration may adjust
weights linearly, but must reject any nonpositive weight and report every
anchor defect. Neither is an unbiased importance estimator after calibration;
neither may change the Euler equations or acceptance thresholds. These are
implementation accuracy corrections, not new fitting testbeds or grid branches.

Allowed additional algebraic variance reduction: analytically integrate the
newest Gaussian block in its known affine/quadratic expressions, and exact
initial Gaussian low-degree terms/control variates. Such changes must retain
every reuse term, distinguish anchor checks from independent accuracy checks,
and be recorded before their pilot. Do not tune residuals or predictions to
the validation oracle.

## Acceptance criteria

Early oracle: each prediction absolute error <=1e-4 and relative error <=1e-4
(relative denominator max(1e-12,abs(reference))). Source and physical Gram
errors use |Ahat_ij-Aij|/sqrt((1+Aii)(1+Ajj)) <=1e-4. Record both maximum
normalized error and diagonal errors. A correct prediction alone does not
validate the response geometry.

Beyond the oracle, require agreement at two resolutions and two independent
scrambles under the same thresholds, no nonfinite/factorization/orthogonality
gate failure, and explicit tail coverage diagnostics. Such agreement is
numerical reproduction, not a rigorous enclosure or proof of missed-tail
absence. Loss-threshold classification additionally requires a 1e-4 margin.

Use integration powers 10,12,14,16,18, optionally20 only after improvement
at the preceding resolutions. Seeds are 20261020 and20261021. Unit tests
check singular/duplicate producers, weights, radial moments, both reuse terms,
Euler time indices, and output geometry. They are separate from trajectories.

## Conditional branches and hard limits

Begin with algebra tests and two/four-step pilots. Only after the relevant
early prefix passes run 6,8,12 steps; only after the same trajectory passes
those gates extend to 25,50,100. A performance-only longer run is allowed
solely to measure operation/memory scaling, must be labelled unvalidated,
and must stop on nonfinite or rank failures. Never count it as scientific data.

At most 30 cumulative CPU minutes of numerical trajectories, 60 trajectory
invocations, 8 GiB peak RSS per process, and two concurrent trajectory runs.
Initial per-run ceiling 120 CPU seconds; up to240 seconds for a prescribed
refinement after a useful earlier prefix. Unit checks and source inspection
are not trajectory invocations. Preserve incomplete runs and stop at the first
hard aggregate limit or when the candidate's longest validated prefix and
decisive unresolved failure have been established. No full-grid sweep.

Generated records belong under data/generated/three_input_tp_hitting_20261016/
with fresh stein_* run names. Retain commands, source hashes/snapshots, versions,
precision, seeds, proposal parameters, raw results, failed checks, CPU/wall
times and peak RSS. Code and unique method arguments remain in the study.
No maintained-book/paper edit, Git staging or commit is requested.
