# Circle-grid population Euler experiment

Follow-up: [the integrator repair](CIRCLE_REPAIR_RESULT.md) validates selected
fourth/fifth-update prefixes. It does not change this report's full-grid
counts or establish a six-update sweep.

## Status

The requested common step and hitting count have **not been established**.
This report records a bounded population-only experiment, not a nonfitting
counterexample. The full prescribed grid is numerically validated through
three updates for all six step sizes. No step size reaches the target on
the entire grid within that prefix. The longer-run integration branch
failed its numerical accuracy gates, so the requested longer-horizon
experiment remains incomplete. An explicit TP recurrence has not, by
itself, supplied a practical validated long-horizon integrator.

## Model, grid, and success criterion

Use two hidden layers, activation z²/sqrt(3) in both, canonical independent
Gaussian first/middle weights, exactly zero initial readout, and simultaneous
Euler updates with block mobilities (n,1,n). Each finite step count is fixed
before taking width to infinity. No finite-width network is simulated.
The exact population recurrence is the user-selected
[explicit geometry result](../three_input_explicit_tp_geometry_20261016/RESULT.md),
SHA256 d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc.

The inputs are

\[
x_1=(1,0),\qquad x_2=(\cos\alpha,\sin\alpha),\qquad
x_3=(\cos\beta,\sin\beta),
\]

where alpha and beta are distinct members of {0.2j: j=1,...,31}. Thus the
last grid angle is 6.2 radians. This resolves the nonintegral endpoint by
using all positive integer multiples of 0.2 below 2pi; the alternative
reading ending at 6.0 is a subset. All eight sign vectors y in {-1,+1}³
are included. No distinct grid inputs are exactly antipodal. The minimum
absolute pair determinant is approximately 0.05837414, so the numerical
exclusion threshold 1e-12 removes no admissible distinct pair. In particular,
the grid spacing is not a 0.2-radian lower bound on projective separation.

Loss is the **unhalved** mean squared error

\[
\mathcal L_k=\frac13\sum_{a=1}^3(f_{a,k}-y_a)^2,
\qquad \mathcal L_0=1.
\]

The target is 1/5, the user's final specified target. A common physical step
h and count K succeed if every configuration has some k <= K with
loss <= 1/5. A later rebound does not erase that first hit. The physical
steps tested are 0.1, 0.05, 0.025, 0.0125, 0.00625, and 0.003125; the
population update coefficient is 2h/3, not h.

Swapping samples 2 and 3 and reversing every label are exact symmetries.
They reduce 31·30·8 = 7440 ordered configurations to 465·4 = 1860
representatives, each with y1=+1 and alpha<beta. No label pattern is omitted.

## Validated early-step results

Each row covers all 1860 representatives, hence all 7440 ordered labeled
configurations. Hits are counted over updates zero through three, not just
at the final update. All displayed hits clear the conservative 0.1999 gate;
using the exact 0.2 threshold gives the same counts and first-hit indices.

| Physical step h | Hits by update 3 | Of those, mixed-label hits | Largest minimum loss over updates 0–3 |
|---:|---:|---:|---:|
| 0.1 | 203 / 1860 | 0 | 0.9210767059 |
| 0.05 | 84 / 1860 | 0 | 0.9559796842 |
| 0.025 | 0 / 1860 | 0 | 0.9767375226 |
| 0.0125 | 0 / 1860 | 0 | 0.9879525688 |
| 0.00625 | 0 / 1860 | 0 | 0.9938538365 |
| 0.003125 | 0 / 1860 | 0 | 0.9968935908 |

At h=0.1, 194 representatives first hit at update two and nine at update
three. At h=0.05, all 84 first hit at update three. Every hit has three
equal labels, including the globally sign-reversed configurations. The
closest accepted per-step loss to 0.2 is 0.00019737797925786782 away.
There are no unresolved numerical cases in this three-step table.

The primary sweep and higher-order reflection reproduction agree on
11141 representative/step-size pairs. Their maximum prediction discrepancy
is 8.261e-14 and maximum loss discrepancy is 1.248e-13. Nineteen additional
pairs were flagged by at least one ordinary-precision covariance check
(sixteen in the primary sweep, with three additional flags in reproduction).
All nineteen were recovered using the unregularized extended-precision
backend at both quadrature orders. Including three validation controls,
the largest refinement discrepancy in those 22 runs was 6.131e-15.
The accepted aggregate therefore contains all 11160 required pairs.

These are checked floating-arithmetic population calculations, not
interval-certified inequalities and not an empirical result for later
updates. In particular, this table does **not** show that any configuration
is stuck, that no common h,K exists, or that halving h cannot help.

## Methods and numerical boundary

[CIRCLE_GRID_PLAN.md](CIRCLE_GRID_PLAN.md) was written before implementation.
It precommits the grid, step-halving schedule, threshold, validity checks,
six-step-choice cap, at-most-twelve-update cap, and forty-minute cumulative
executed-experiment wall budget. A computational or numerical failure is
inconclusive, never a declaration that optimization is stuck.

1. [CIRCLE_GRID_EXACT.py](CIRCLE_GRID_EXACT.py) evaluates updates zero, one,
   and two using finite Wick contractions. Conditional integration reduces
   the needed Gaussian polynomials to three variables without dropping a
   response or a learned-matrix term. Float64 and extended-precision full
   sweeps are independently regenerated in fresh directories. Their maximum
   prediction/loss discrepancy is 1.5544e-15. The rational oracle and an
   independently implemented six-source contraction also agree.
2. [CIRCLE_THREE_STEP.py](CIRCLE_THREE_STEP.py) extends this to update three
   by conditional Gaussian integration and polynomial-exact Gauss–Hermite
   rules. It uses 19²·7³ = 123823 lower and 9³·3³ = 19683 upper integration
   nodes. These are Gaussian integration nodes, not neurons. The source
   derivatives are taken before conditioning, with their covariance terms
   retained. Degrees and all scale factors were reconstructed in
   [CIRCLE_THREE_STEP_AUDIT.md](CIRCLE_THREE_STEP_AUDIT.md). Floating roots,
   factorizations, and arithmetic remain numerical approximations; there
   is no interval certificate.
3. [CIRCLE_POPULATION_QMC.py](CIRCLE_POPULATION_QMC.py) implements the
   complete longer finite-step population recursion with Gaussian-source
   quadrature, full response history, and formal source Jacobians. It draws
   no dense weight matrix and is not finite-width training. Its numerical
   integration was tested only on the preregistered stresses, and was
   rejected for scientific hitting claims after accuracy checks failed.

The exact-prefix code uses a conservative success margin 1e-4 below 1/5;
the final aggregation also checks distance to the actual 1/5 threshold.
Rank, covariance positivity, exact second-step agreement, and refinement
checks are retained in the raw records. No covariance ridge, clipping,
hidden-layer freezing, or change of optimizer is used.

The full third-step reproduction uses 20²·8³ = 204800 lower and
10³·4³ = 64000 upper nodes. It additionally uses the exact circle reflection
theta -> beta-theta followed by reversing the sample order: a representative
(alpha,beta;1,y2,y3) maps to (beta-alpha,beta;1,y2*y3,y3), and its prediction
maps back by reversal and multiplication by y3. This pairs the 1860 cases
into 945 orbits and still reproduces every original case. It does not
discard nearly parallel inputs or difficult label patterns.

For small h, subtraction in a conditional covariance can lose its small
positive innovation in ordinary precision. The independently checked
[CIRCLE_THREE_STEP_PRECISION.py](CIRCLE_THREE_STEP_PRECISION.py) retries
flagged cases with an unregularized extended-precision Cholesky factor and
forward substitution. It retains the same full-rank gate and verifies both
factor reconstruction and the inverse identity. A recovered case must
again agree under both quadrature orders. This changes Gaussian coordinates
and arithmetic precision, not the population recurrence; it adds no ridge
and clips neither covariances nor responses.

The six steps have different physical horizons when only three updates are
computed. Thus a smaller step's lower hit count is **not** evidence that
step halving cannot help with a larger update count. No extrapolation from
these prefixes to all times is made.

## Longer-run integration did not meet the acceptance criterion

The direct population integrator completed six updates on three fixed
stresses. It did not justify a full-grid longer-run sweep. At 262144
integration points, its maximum second-step prediction errors against
the Wick oracle were:

| Angles; labels | Scramble 20261017 | Scramble 20261018 |
|---|---:|---:|
| (0,3.2,6.2); (1,-1,1) | 1.531e-4 | 1.625e-4 |
| (0,2.0,4.2); (1,1,1) | 4.459e-4 | 5.285e-4 |
| (0,2.0,4.2); (1,-1,1) | 1.738e-4 | 1.242e-4 |

All exceed even the predeclared absolute 1e-4 gate. At update three, for
the equal-label/equispaced case, the first scramble has maximum prediction
error approximately 0.00701 against polynomial-exact quadrature. At update
six the two scrambles differ in a prediction by up to 0.254 for equal
labels and 0.0182 for the mixed-label/equispaced case. An apparent
low-resolution hit for the latter changed into a non-hit under a different
scramble. Those outputs are not evidence either of hitting or nonfitting.

The numerical obstruction is real: the full-history recurrence is explicit,
but its lower-source polynomial degree can triple per update. Typical
Gaussian quadrature samples need not resolve the resulting high moments.
This is a limitation of the present integration implementation, not a proof
that the population dynamics is unstable or cannot fit. The experiment
does not identify a common successful h,K or rule out their existence.

In particular, an explicit finite-step formula is not a small, closed
recurrence on the current three-by-three feature Gram. The evolving source
polynomials and their Gaussian moments are part of the required state.
Replacing that state by a frozen initial kernel, or by a moment closure,
would answer a different question and was not done here.

## Evidence and reproduction

All generated evidence is under
`data/generated/three_input_tp_hitting_20261016/`:

- `circle_exact_20261017_a/` and `circle_exact_20261017_b/`: regenerated
  float64 and extended-precision two-step sweeps, with raw CSVs and hashes.
- `circle_comparison_20261017/`: 33480-row exact-prefix comparison.
- `circle_three_float64_20261017/`: complete ordered records for each
  attempted representative/step-size pair and its numerical gates.
- `circle_three_reproduced_20261017/`: fresh higher-order reproduction
  and all 11160 symmetry-expanded comparisons.
- `circle_precision_final_20261017/`: all nineteen flagged pairs and three
  controls, each recomputed at both orders with extended-precision factors.
- `circle_validated_20261017/`: final coverage, recovery, threshold-margin,
  and first-hitting summaries, plus every accepted representative trajectory.
- `three_step_pilot_20261017_01/`: three preset polynomial-exact controls
  and one quadrature refinement each.
- `qmc_pilot_summary_20261017/`: all nineteen completed integration pilots,
  source hashes, commands, precision, seeds, and numerical failure outcomes.
  Early conditioning and comparator-interface failures were preserved;
  they were not silently converted into successful experiments.

The main third-step sweep took 920.741 seconds; its higher-order reproduction
took 796.630 seconds; final precision recovery took 24.353 seconds. The
separate two-step sweeps took 1.414 and 3.248 seconds. The nineteen completed
longer-integration pilots recorded 54.586 integration seconds in total and
at most 2152192 KiB peak RSS. Small validation and implementation pilots are
retained separately. The campaign stayed within its forty-minute cumulative
executed-experiment budget; this was not a forty-minute cap on authoring or
review time. The longer branch stopped at its predeclared numerical
accuracy/resolution gate, not on a finding of nonconvergence. Its maximum
executed update count was six; its maximum accepted full-grid count was
three, not the permitted ceiling of twelve.

Source audits are
[CIRCLE_GRID_EXACT_AUDIT.md](CIRCLE_GRID_EXACT_AUDIT.md) and
[CIRCLE_THREE_STEP_AUDIT.md](CIRCLE_THREE_STEP_AUDIT.md). Both were performed
by a non-author in a reused context, explicitly not blind and not promotion
reviews. Root read both complete reports and independently reconstructed
the conditioning and derivative formulas. Their checked scopes do not
extend to the rejected longer-run quadrature or to a fitting theorem.
Durable independent check sources are CIRCLE_GRID_EXACT_AUDIT_CHECK.py and
CIRCLE_THREE_STEP_AUDIT_CHECK.py.

The same non-author separately checked the precision wrapper and the final
aggregation logic. The wrapper review was read-only; it did not substitute
for the recorded numerical refinements. The aggregation review caught a
threshold-margin reporting defect and a coverage check that initially only
counted keys. Both were corrected before aggregation: accepted hits use
1/5-1e-4, the exact prescribed grid is checked, first-hit timing at both
thresholds is retained, the prefix shapes are enforced, and discrepancies
between two independently reproduced numerical backends remain unresolved.
The corrected aggregator was reread without a remaining substantive finding.
Its reviewed SHA256 is
9bb04e479a07d0df767d34b4c201c1e2e03b8945b1b4b0d556f01eec5f4ef82f;
the precision wrapper's reviewed SHA256 is
da3c87a3d2850a5f1f34d174f34a7c4b56733dbc490182a04f4a924166d1be09.
These are internal code checks, not independent confirmation of a fitting
theorem. Actual aggregate counts are generated from the preserved run files.

Run from the repository root, using fresh output directories:

```sh
OPENBLAS_NUM_THREADS=1 python studies/three_input_tp_hitting_20261016/CIRCLE_GRID_EXACT.py --out data/generated/three_input_tp_hitting_20261016/NEW_EXACT --precision longdouble
OPENBLAS_NUM_THREADS=1 python studies/three_input_tp_hitting_20261016/CIRCLE_GRID_THREE.py --out data/generated/three_input_tp_hitting_20261016/NEW_THREE --halvings 0 1 2 3 4 5 --workers 3 --max-seconds 1050
OPENBLAS_NUM_THREADS=1 python studies/three_input_tp_hitting_20261016/CIRCLE_GRID_REPRODUCE.py --original data/generated/three_input_tp_hitting_20261016/NEW_THREE --out data/generated/three_input_tp_hitting_20261016/NEW_REPRODUCTION --workers 3 --max-seconds 1250
OPENBLAS_NUM_THREADS=1 python studies/three_input_tp_hitting_20261016/CIRCLE_THREE_STEP_PRECISION.py --original data/generated/three_input_tp_hitting_20261016/NEW_THREE --reproduction data/generated/three_input_tp_hitting_20261016/NEW_REPRODUCTION --out data/generated/three_input_tp_hitting_20261016/NEW_PRECISION
OPENBLAS_NUM_THREADS=1 python studies/three_input_tp_hitting_20261016/CIRCLE_GRID_FINALIZE.py --original data/generated/three_input_tp_hitting_20261016/NEW_THREE --reproduction data/generated/three_input_tp_hitting_20261016/NEW_REPRODUCTION --precision data/generated/three_input_tp_hitting_20261016/NEW_PRECISION --out data/generated/three_input_tp_hitting_20261016/NEW_VALIDATED
```

The maintained book, paper, integrated compression theorem, and Git index
are unchanged. No commit was requested or made.
