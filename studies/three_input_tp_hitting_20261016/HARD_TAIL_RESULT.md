# Hard configurations: causal tail-aware test remains inconclusive

## Outcome

The new test did **not** establish loss below 0.5 or 0.2 on any of the three
preselected hard configurations. Twenty attempts were recorded: eighteen
causal population computations and two fitted-tail attempts stopped before
Euler by importance-weight underflow. No finite neural network was built.

The broader rules initially show modest loss reduction, but the longer
prefixes fail numerical, tail-consistency or replication checks. In particular,
two apparently better pilot losses disappear when the trajectories are
rebuilt at higher integration resolution. No result here is a nonfitting or
divergence theorem. The experiment exposes the continuing limits of this
numerical implementation, not a limit on what the canonical model can learn.

The successful fixed-function integration in
[TAIL_IMPORTANCE_EXPERIMENT.md](TAIL_IMPORTANCE_EXPERIMENT.md) retains its
empirical, six-selected-norm scope. It did not establish a working causal
training solver; this experiment directly tests that missing bridge.

## Model, cases and target

There are three unit-circle inputs at the listed angles, in radians, with
labels (1,-1,1). Both hidden activations are z^2/sqrt(3). Gaussian
initialization, exactly zero initial readout, simultaneous Euler and block
mobilities (n,1,n) are unchanged. Each finite step count is fixed before width
tends to infinity. No continuous-flow limit is taken. The physical step is
fixed within each run, and its sample-update coefficient is 2h/3.

Loss is the unhalved mean squared error

\[
\mathcal L_k=\frac13\sum_{a=1}^3(f_{a,k}-y_a)^2,
\qquad \mathcal L_0=1.
\]

First hitting 0.2 was the primary target and 0.5 the secondary target, with
the existing 1e-4 numerical classification margin. A later rebound would
not erase a genuinely validated earlier hit.

| Case | Angles | Reason for selection | Existing independently reproduced checkpoint at h=0.1 |
|---|---|---|---|
| Worst early grid case | (0,2.8,5.6) | Largest minimum loss through update three in the accepted h=0.1 grid | Loss 0.9210767059 at three |
| Clustered | (0,0.4,0.8) | Worst early case at several smaller steps | Loss 0.9188472432 at three |
| Near-antipodal | (0,3.2,6.2) | Established difficult stress with a separate fourth-step polynomial reference | Loss 0.8720867434 at four |

These are hard cases identified from finite-prefix evidence, not a proof of
an all-time difficulty ranking. Their inputs are pairwise neither parallel
nor antiparallel. The exact binary64 grid angles are retained in
[HARD_TAIL_REFERENCES.json](HARD_TAIL_REFERENCES.json), including provenance
and predictions through three for all twelve case/step combinations.

## What was actually computed

[HARD_TAIL_PLAN.md](HARD_TAIL_PLAN.md) fixed the campaign before new samples.
The new wrapper [CIRCLE_STEIN_CAUSAL_IMPORTANCE.py](CIRCLE_STEIN_CAUSAL_IMPORTANCE.py)
calls the unchanged population core from initialization for every rule.
Every residual, history contraction, source coefficient and producer basis
is recomputed. Old learned coefficients are never replayed as a training run.

The primary positive importance mixture uses variances (1,4,16), with masses
(.6,.3,.1), in the first two lower Gaussian coordinates and the first three
upper Gaussian coordinates. Other innovation coordinates remain standard
normal. Separate scrambled Sobol rules sample the two populations; they are
randomized quadrature, not iid samples with iid error bars. Every weighted
expectation uses the complete mixture denominator and the raw density ratio
divided by the record count. No weight normalization, clipping, neuron matrix,
history truncation or removal of positive source directions is used.

The existing exact newest-Gaussian averaging is enabled for predictions and
the associated reverse Stein coefficient. It removes one integration variance
source without changing the target population equations; remaining moments
still need numerical integration.

Executed schedule:

1. Twelve pilots: all three cases at h=0.1,0.05,0.025,0.0125, with 32,768
   records per population and requested horizon twelve.
2. Two near-case attempts at h=0.1 and 0.05, requested horizon eight and
   65,536 records, using the previously fitted feature/backward root modes.
   Only their sampling centers/covariances were reused. Central and fitted
   masses were .2 and .75, with .05 root-only Gaussian defensive mass of
   variance 16. Both attempts stopped during rule generation, as detailed below.
3. Six larger-resolution reruns, from initialization with fresh scrambles:
   131,072 and 262,144 records for each case. The predeclared calibration
   rule selected h=0.0125 for the worst case, 0.1 for clustered, and 0.025
   for near. Selection used the lowest raw loss before a *detected* failure;
   it did not treat that prefix as accurate. This deliberately exposes
   selection effects when an attractive pilot value is a numerical artifact.

None completed horizon twelve with the required validation. The conditional
50-update extension was therefore not launched. The optional easier mixed
calibration was unnecessary to decide this hard-case campaign and was not run.

## Refinement rejects the apparent improvements

The following are raw computed losses at the same step, **not accepted
population loss values**:

| Case and fixed step | Euler update | Pilot, 32,768 records | Fresh 131,072-record run | Fresh 262,144-record run |
|---|---:|---:|---:|---:|
| Worst, h=0.0125 | 7 | 0.81400845 | 0.97294976 | 0.97294455 |
| Near, h=0.025 | 7 | 0.74874420 | 0.92794358 | 0.92797235 |
| Clustered, h=0.1 | 6 | 0.84675173 | 0.84704098 | 0.84586538 |

The first two pilot reductions do not reproduce. The clustered values look
closer, but the full geometry is not: its two refined lower physical Grams
have a normalized entry disagreement of one by update six, and both runs'
frozen geometry is rejected by the tail screen at that update. At update
eight, the other pairs also disagree catastrophically in predictions and
geometry. Large predictions then encountered in these rejected runs are
retained only as diagnostics, not evidence of exact population divergence.

Even earlier, the strict accuracy requirements were not met. All eighteen
computed trajectories fail the available three-update reference prediction
test, which requires both absolute and relative errors at most 1e-4. The
largest early relative errors of the six refinement runs range from
1.98e-4 to 8.47e-4. Full physical/source/cross geometry refinement already
fails at initialization: maximum normalized pair disagreements are about
2.40e-4, 1.69e-4 and 5.59e-4 for the three pairs. Those modest early errors
must not be relabeled exact merely because later errors are much larger.

None of the eighteen trajectories records even an unvalidated completed-step
loss below 0.5. No positive hitting claim therefore depends solely on the
strictness of the tolerance. Every trajectory encounters an arithmetic or
source-direction-resolution failure at update six through nine; none reaches
its requested twelve complete updates. Ten of these eighteen runs additionally
receive a rigorous frozen-geometry rejection. Nonrejection of the others
is not a positive accuracy certificate.

## Why the fitted-tail attempts did not yet transfer

The previous fixed-function experiment used longdouble response evaluation
and logarithmic accumulation. The current coupled core uses float64 positive
integration weights. Reusing the fitted root modes at approximately 27 and
36 standard deviations produces Gaussian density ratios so small that some
weights underflow when represented as float64 and divided by 65,536.

The two attempts found 44 and 51 zero weights, respectively, with minimum
log density ratios approximately -757.45 and -768.96. Their policy correctly
rejected the whole rule, before any Euler update. No nodes were dropped and
no zero weights were replaced by a numerical floor. The saved manifests
distinguish this startup failure from a failed training trajectory.

Consequently this campaign does not establish that the fitted proposal is
mathematically ineffective. It demonstrates that the existing fixed-function
precision strategy has not been integrated into the causal core. Merely
sampling the same remote regions without weighted/scaled arithmetic is
insufficient. Widening or rescaling arithmetic would still leave proposal
coverage, source conditioning and causal integration-error control to check.

## Reproduction, costs and check status

All twenty fresh directories have prefix `hard_tail_20261018_` under this
study's generated namespace. Each records the frozen proposals/configuration,
source hashes/snapshots and status. Completed rules retain nodes and raw
weights; causal runs retain prediction progress and full result arrays.
Failed attempts remain in the inventory. Source code was unchanged between
the compared runs.

The driver hash is
`713ed9f9ffe21e33505c1c775e062b6370d8be6db7741b36e5dfa2d9aa420c6a`;
the unchanged core hash is
`73bc524a4ce6ab4080d7ccc4872a80c769a293b42a5b3c9cd3c1594935dba3aa`.

[HARD_TAIL_ANALYZE.py](HARD_TAIL_ANALYZE.py) reconstructs the recorded summary,
early-reference comparisons, prefix comparisons and calibration selections:

    PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
    python studies/three_input_tp_hitting_20261016/HARD_TAIL_ANALYZE.py \
      --out data/generated/three_input_tp_hitting_20261016/hard_tail_20261018_summary_REPRO.json

The existing final aggregate is
`data/generated/three_input_tp_hitting_20261016/hard_tail_20261018_summary.json`.
The output path must be fresh. Its per-run configuration supplies the complete
command arguments for rebuilding each trajectory in a new directory.

Recorded in-wrapper CPU time totals 35.46 seconds; the largest recorded
single-run time is 5.83 seconds. These timers exclude imports/proposal parsing
before the wrapper timer and final JSON writes; they are not process-lifetime
or wall-clock research costs. Maximum recorded process RSS is 1,311,328 KiB,
approximately 1.25 GiB. At most two numerical processes ran concurrently.
No execution approached the per-run or aggregate resource ceiling.

Six deterministic wrapper tests and the independent implementation review in
[HARD_TAIL_AUDIT.md](HARD_TAIL_AUDIT.md) found no blocking mixture-weight or
causal-rebuild defect. The audit keeps implementation correctness distinct
from numerical accuracy. A separate final audit independently recomputed all
twenty manifests, eighteen result archives, selections and refinement
comparisons; the aggregate also reproduces byte-for-byte with the command
above. The analysis explicitly records unaccepted raw
losses, early-reference failures, incomplete horizons and tail contradictions.
No loss accuracy, fitting theorem, global nonfitting example or 50-step
feasibility follows from a passing implementation check.

No maintained book, paper or compression theorem was changed. No staging,
commit or promotion was requested or performed. The present bounded test
ends with the desired low-loss result unestablished.
