# Bounded importance sampling of the frozen sixth-step lower fields

Final status: the separately fitted H1 and D1 root-tail mixture met the
preregistered empirical-stability gates for all six selected sixth-step
squared norms. The status is EMPIRICALLY_STABLE_UNCERTIFIED. The first
D1-only mixture failed all three H1 norms; that failure and its prescribed
repair are retained below. Neither stage supplies a global-tail or full
historical-geometry certificate, and no population trajectory was rebuilt.

The following plan was persisted before implementation and validation.
Only CIRCLE_STEIN_IMPORTANCE.py, this report, and generated products in a
fresh tail_reliability_importance_* directory are owned by this subtask.
The prior tail-transport report also receives the requested exact-versus-
floating coefficient correction. No trajectory is rebuilt and no model is changed.

The source is the single saved result
data/generated/three_input_tp_hitting_20261016/tail_reliability_near6_exact_tape/result.json.
Its frozen replay has six updates, three samples, two initial Gaussian root
coordinates and eighteen reverse-source coordinates. The parameters are the
near case, angles (0,3.2,6.2), labels (1,-1,1), and h=0.1. All saved
coefficients are held fixed. The target observables are the six Gaussian
squared norms of H1_6 and D1_6, one per sample. The degree bounds are 486
and 729, respectively. The source's reported diagonals are recorded as a
comparison, not treated as the true Gaussian integrals.

The test asks whether a Gaussian pair fitted to the actual root-tail energy
can produce statistically stable estimates of these frozen norms at modest
sample count. The competing explanation is that a two-dimensional proposal
misses important modes, innovation-coordinate structure, or the different
energy locations of the two fields. Either outcome concerns this integration
witness; neither establishes exact population-trajectory accuracy or
50--100-step feasibility.

The proposal is fitted before any validation sample is drawn. Evaluate
log(sum_a D1_6**2) - ||root||**2/2 at zero reverse coordinates on radii
8,16,24,32,40,48 and sixteen equally spaced angles. Optimize at most two
selected starts by Nelder--Mead, with eighty evaluations each, and estimate
the final two-dimensional Hessian by centered differences of spacing 0.05.
The total function-point budget, including the 96 grid points and Hessian,
is at most 300. Antipodal symmetry supplies the second fitted center. Use
the inverse positive Hessian of the negative objective, clipping covariance
eigenvalues to [0.1,16]; use the identity covariance if the Hessian is not
positive definite with minimum eigenvalue greater than 1e-5. These choices
are fixed before validation and any fallback is explicitly recorded.

The full normalized mixture is 0.2 standard Gaussian, 0.375 at each fitted
root center with the fitted root covariance and standard-normal remaining
coordinates, and 0.05 defensive Gaussian with covariance 73.9 I_20.
The last covariance is 1 + 2*729/20. Every validation weight uses the full
mixture density; weights are never normalized or clipped. All response
evaluation uses numpy.longdouble. Nonfinite sample/density/response values,
zero raw weights, or the replay cancellation gate invalidate the batch.

Validation uses independent iid batches of sizes 4,096, 16,384 and 65,536,
with two distinct fixed seeds at each size. Report log10 norm estimates,
estimated relative standard errors, largest contribution fractions,
sixteen within-run batch estimates, replicate discrepancies, weight sums,
source hashes and numerical gates. The final empirical-stability threshold
for each observable requires both largest-batch relative standard errors at
most 0.1, largest contribution fractions at most 0.05, replicate estimates
within a factor 1.25, and the pooled largest-batch estimate within a factor
1.25 of the pooled middle-batch estimate. All numerical gates must pass.
Passing is labelled EMPIRICALLY_STABLE_UNCERTIFIED; failing these conditions
is NOT_STATISTICALLY_STABLE. This is no confidence certificate for missed
tails.

The universal defensive bound remains explicit: for degree 729 and dimension
20, log B = 749 log(749) - 729 log(729) - 20 log(20). The mixture's bound
is B/0.05. The report gives the required independent-sample count from the
proved relative-Gram theorem at relative error 0.1 and failure probability
0.05, using six as the rank upper bound. Actual batches do not claim that
certificate unless this required count is met.

The hard budget is sixty aggregate CPU seconds and two GiB resident/address
space. The script uses a sixty-second CPU resource limit, checks a
fifty-five-second soft budget between chunks, writes each finished batch
before continuing, and stops at the six prescribed batches or a failed gate.
There is no larger follow-up branch. A budget stop or numerical failure is
inconclusive and retains completed evidence. The code, exact invocation and
generated manifest will be added to this report after the run.

## First-stage executed result and limits

All 265 fitting-point evaluations and all six prescribed validation batches
completed. Total recorded CPU time was 1.8793 seconds; peak RSS was 115,452 KiB
(112.7 MiB). The platform's longdouble has 64 significand bits. No fitted
Hessian fallback was needed. The frozen root proposal has centers

    ±(35.90265440940857, -5.317539126738908)

and covariance

    [[0.5800995439138177, 0.06418470151758686],
     [0.06418470151758686, 0.9700385434961573]].

The target is the exact real-arithmetic interpretation of the saved numerical
response recipe, evaluated approximately in longdouble. The replay's
cancellation checks are numerical diagnostics, not a rigorous forward-error
certificate. No result below identifies these frozen coefficients with the
exact population trajectory.

| Field | Sample | Pooled final log10 squared norm | Final replicate discrepancy, dex | Middle-to-final discrepancy, dex | Empirical status |
|---|---:|---:|---:|---:|---|
| H1 at 6 | 0 | 84.67972 | 0.52296 | 1.40950 | Failed |
| H1 at 6 | 1 | 84.64618 | 0.52301 | 1.40949 | Failed |
| H1 at 6 | 2 | 84.71639 | 0.52288 | 1.40952 | Failed |
| D1 at 6 | 0 | 248.83325 | 0.002750 | 0.008481 | Stable, uncertified |
| D1 at 6 | 1 | 248.78297 | 0.002750 | 0.008481 | Stable, uncertified |
| D1 at 6 | 2 | 248.88821 | 0.002750 | 0.008481 | Stable, uncertified |

The pooled value is the logarithm of the arithmetic mean of the two
independent norm estimates, not the mean of their logarithms. The H1 entries
are retained to document instability; they are not reliable norm estimates.
For D1, the final replicate discrepancy is approximately 0.635 percent and
the middle-to-final discrepancy approximately 1.97 percent. The estimated
relative standard errors in the two final batches are 0.473--0.477 percent,
with contribution effective counts around 26,300--26,550. Their largest
single contributions are below 0.000442 of the norm estimates.

H1 behaves differently: its final estimated relative standard errors are
approximately 51 and 94 percent. Its contribution effective counts are
approximately 3.83 and 1.14 despite 65,536 samples. One point supplies about
93.5 percent of the second final estimate. The final estimates differ by a
factor about 3.33, and their pooled estimate shifts by a factor about 25.7
from the middle size. A proposal fitted to D1 does not adequately cover this
other degree/energy profile. This conclusion does not require assigning the
unobserved true H1 norm.

Raw importance-weight means in the final batches are 1.00029 and 0.99815,
with estimated standard errors 0.00781. They were never normalized. The
largest replay roundoff indicators there are 4.50e-12 and 1.30e-11, below
the fixed 1e-8 gate. All samples, mixture densities and response values passed
the finite-value gates. The six response norms are computed from the full
mixture density, including all four components, regardless of which component
generated an individual sample.

The known global guarantee remains unaffordable. Its defensive bound has
log10 B = 40.0379134. At error 0.1, failure probability 0.05, defensive
weight 0.05 and rank upper bound six, the sufficient iid count has
log10 N = 45.4181246, approximately 2.62e45. The largest executed batch is
65,536. Therefore the D1 result is EMPIRICALLY_STABLE_UNCERTIFIED, and
sample agreement does not exclude undiscovered modes. The H1 failure already
prevents claiming the complete requested frozen geometry.

The original saved central-rule diagonals were about 1.45--1.56 for H1 and
3.98--4.99 for D1. They were recorded solely as source diagnostics and played
no role in fitting the proposal or defining the integrals. The enormous
difference from the present tail estimates reinforces why those central-rule
numbers cannot serve as integration truth. No fitting, divergence or
population-law claim follows from the frozen-tape experiment.

The first campaign stopped under its preregistered rule. No larger sample
run or trajectory rebuild was launched. A later explicit bounded authorization
permits the single field-specific proposal repair preregistered below.

## Authorized second-stage preregistration

Before second-stage fitting or validation, the supervisor authorized exactly
one mechanism-directed repair: fit the H1 sixth-step summed squared energy
separately, reusing the complete first-stage D1 proposal. The same 96-point
root grid, two local starts, eighty evaluations each and nine Hessian probes
apply, with at most 300 new function-point evaluations. Hessian covariance
rules and all numerical gates remain unchanged. The hypothesis is that the
first-stage H1 failure comes from energy concentrated at a different root
radius, which a separate component can cover.

Freeze a mixture with total weights 0.2 central, 0.05 defensive, 0.375 for
the H1 antipodal pair and 0.375 for the D1 antipodal pair. Each member of
each pair therefore receives weight 0.1875. Remaining Gaussian coordinates
are standard normal in each fitted component. Use the complete six-component
mixture density for every raw weight. The defensive covariance remains
73.9 I_20 and the global coverage bound remains unchanged.

Use fresh independent seed pairs (2026110101,2026110102),
(2026110201,2026110202), and (2026110301,2026110302) at sizes 4,096,
16,384, and 65,536. Preserve the same empirical stability criteria, 60 CPU
second and two GiB bounds, immutable proposal before validation, and
per-batch evidence. No third follow-up is authorized. Either outcome is
reported alongside the first-stage H1 failure. Even agreement of both norm
families is not a full historical-geometry or global-tail certificate.

## Second-stage result: both selected norm families replicate

The additional H1 pilot used 229 point evaluations. Its fitted root centers are

    ±(27.411031025709505, -4.330674895957114)

with covariance

    [[0.6355547770187914, 0.05820889734506933],
     [0.058208897345069295, 0.969797590264878]].

No Hessian fallback was needed. This pair is well separated from the
D1-centered pair. Fitting both fields separately, before independent
validation, resolves the observed first-stage failure at the prescribed
empirical thresholds.

| Field | Sample | Pooled final log10 squared norm | Final replicate discrepancy, dex | Middle-to-final discrepancy, dex |
|---|---:|---:|---:|---:|
| H1 at 6 | 0 | 93.007304 | 0.003841 | 0.009158 |
| H1 at 6 | 1 | 92.973760 | 0.003840 | 0.009159 |
| H1 at 6 | 2 | 93.043979 | 0.003842 | 0.009157 |
| D1 at 6 | 0 | 248.830744 | 0.000973 | 0.001054 |
| D1 at 6 | 1 | 248.780464 | 0.000973 | 0.001055 |
| D1 at 6 | 2 | 248.885708 | 0.000972 | 0.001054 |

Every row passes all preregistered empirical gates. For H1, the final
replicate discrepancy is about 0.89 percent, and the resolution shift is
about 2.13 percent. For D1 they are about 0.224 and 0.243 percent.
The final H1 estimated relative standard errors are 1.014--1.023 percent;
its contribution effective counts are about 8,330--8,460 and its largest
single contribution is below 0.00147. D1 has estimated relative standard
errors 0.777--0.787 percent, effective counts about 12,960--13,230 and
largest contributions below 0.000853.

The final raw weight means are 0.99861 and 1.00624, each with estimated
standard error about 0.00782. The largest final replay roundoff indicator
is 8.83e-12, below the unchanged 1e-8 gate. No finite-value or replay gate
failed. The second campaign completed all six batches in 1.8708 CPU seconds
at 116,340 KiB peak RSS (113.6 MiB). Recorded CPU time across both campaigns
is 3.7501 seconds. Every Gaussian point and log weighted contribution is
retained in the corresponding NPZ file.

This is a concrete observed efficiency gain: proposals fitted from the
response circuits produce reproducible empirical estimates of six extremely
large frozen Gaussian norms at modest sample counts. The first-stage failure
also shows that a single response family's successful proposal cannot be
assumed to cover another family's energy. These data support the specific
field-adapted mixture mechanism. They do not prove global mode discovery,
the correctness of all historical Gram entries, exact population coefficients,
or feasibility at fifty or one hundred updates.

The global certificate is unchanged: its sufficient sample count is about
2.62e45. The reported success remains EMPIRICALLY_STABLE_UNCERTIFIED.
The authorized second stage is complete; no third proposal or validation
campaign was launched.

## Reproduction and retained evidence

From the repository root, using a new output path:

    PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
    python studies/three_input_tp_hitting_20261016/CIRCLE_STEIN_IMPORTANCE.py \
      data/generated/three_input_tp_hitting_20261016/tail_reliability_near6_exact_tape/result.json \
      --out data/generated/three_input_tp_hitting_20261016/tail_reliability_importance_pair_20261018_01

The executed output directory above contains the source snapshots, the
preregistered report snapshot and manifest, all proposal-search probes,
the frozen proposal, six batch JSON files and six NPZ files containing
Gaussian samples, component labels, raw log importance ratios and all six
log weighted squared fields. The final result manifest contains environment
versions, source hashes, array hashes, timings, numerical diagnostics and
the gate assessment.

The first-stage executed script SHA-256 is
00d7266d761904240091f9c64406569f2acb5b91b7188ac437a111e9b0cfea10.
The first-stage final result manifest SHA-256 is
8cb96d4372262e6f114c573b4a3a52c5edbf3bd58493ad84844997f0ce481d54.
A syntax error in the first invocation was corrected before any output
directory, fitting probe or validation sample was produced. No code was
changed between the compared validation batches.

The second stage used the command:

    PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
    python studies/three_input_tp_hitting_20261016/CIRCLE_STEIN_IMPORTANCE.py \
      data/generated/three_input_tp_hitting_20261016/tail_reliability_near6_exact_tape/result.json \
      --reuse-d1-proposal data/generated/three_input_tp_hitting_20261016/tail_reliability_importance_pair_20261018_01/proposal.json \
      --out data/generated/three_input_tp_hitting_20261016/tail_reliability_importance_joint_20261018_01

The current/second-stage script SHA-256 is
9ec757c22a9b4e5b553e619d350a642c6fceb1a1d082dede6429ca0dadfaba3d.
The second-stage final result manifest SHA-256 is
af05d1dabca5c20aeb723b597820a840d69a1df53657d3ce99b949abc86ba403.
The first-stage frozen source and outputs were retained unchanged. The new
output directory additionally records the reused D1 proposal path and hash.
Both stages froze their complete mixtures before independent validation.

The scientific input scope was the five previously assigned design/core
sources, the complete CIRCLE_STEIN_REPLAY.py and CIRCLE_STEIN_POINT_CERT.py,
and the single specified saved six-step result with its array payload.
No sibling scientific report, other study, finite neural network, or external
scientific source was used. No shared code or Git index was modified.
