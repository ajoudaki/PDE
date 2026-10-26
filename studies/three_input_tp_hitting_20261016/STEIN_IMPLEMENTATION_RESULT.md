# Population geometry solver implementation and accuracy limits

Subsequent tail audit: [TAIL_RELIABILITY_RESULT.md](TAIL_RELIABILITY_RESULT.md)
now mathematically rejects the six-step near-case frozen geometry and the
100-step performance configuration. Their historical timings remain genuine
performance measurements, not accuracy evidence. The early exact-reference
comparisons below retain only their stated prefix scope. The runner now
performs automatic one-sided tail screening.

## Main result

The derivative-free population Euler recurrence is implemented without a
finite neural network, dense weight matrices, expanded response polynomials,
or formal source-derivative histories. The implementation retains every
historical response and both matrix-reuse corrections.

The arithmetic is efficient: a performance-only 100-update run with 4,096
integration records in each population completed in **3.36 CPU seconds**,
including array output, at **355.4 MiB peak RSS** on this host. It used one
BLAS/OpenMP thread. This is not a validated 100-step population trajectory.
Its source-covariance integration discrepancies already exceed the accuracy
tolerance. Computing the recurrence cheaply and integrating it accurately
remain different requirements.

Independent polynomial references validate complete response geometry through
two updates on all three prescribed cases, and predictions and Gaussian-source
geometry through three on the two mixed-label cases. Degree-exact integration
fixtures agree through two to a maximum normalized Gram error of
`1.10e-14`. Approximate longer runs expose a remaining integration limitation:
increasing the number of innovation points can leave an error in the initial
Gaussian-coordinate integration unresolved. **Reliable 50--100-step geometry
is not established.**

This is an internally checked implementation result, not a promoted theorem,
a fitting result for the full input grid, or evidence of population divergence.

## Fixed model and numerical target

There are three unit-circle inputs, no pair parallel or antiparallel, with
two hidden layers and activation `phi(z)=z^2/sqrt(3)` in both. Initialization
is canonical Gaussian with zero readout; all blocks train under simultaneous
Euler with mobilities `(n,1,n)`. The unhalved mean squared loss uses coefficient
`tau=2h/3`. The primary physical step is `h=0.1`. The 100-step benchmark alone
uses `h=0.01`, explicitly as a performance test, not a comparison at the same
physical step or a gradient-flow experiment.

The three preselected cases are:

| Case | Circle angles in radians | Labels |
|---|---|---|
| Mixed | `(0,2,4.2)` | `(1,-1,1)` |
| Near | `(0,3.2,6.2)` | `(1,-1,1)` |
| Equal | `(0,2,4.2)` | `(1,1,1)` |

`N` denotes numerical integration records per population, never network
width. `K` denotes Euler updates and `m` sample count; the executable currently
fixes `m=3`. Width has already been sent to infinity at every finite `K`.

Here `Z1,Z2` are preactivations, `H1=Z1^2/sqrt(3)` and
`H2=Z2^2/sqrt(3)` are activations, and `w` is the readout. The upper backward
response is `D2=2w Z2/sqrt(3)`; `B` is its matrix-mediated lower backward
preactivation, and `D1=2Z1 B/sqrt(3)`. Prediction is the upper-population
expectation of `w H2`, separately for each sample. Time and sample indices
are suppressed in these field names.

The lower probability space retains `1,Z1,H1,B,D1` at every sample and time;
the upper retains `1,w,Z2,H2,D2`. Geometry includes all same-population
historical inner products, means, source Grams, and named-source/physical
cross products. The scalar laws and their integration records are retained,
not merely a bare covariance matrix. No Gaussian approximation to the
nonlinear responses is made.

For a reference Gram, the entrywise error criterion is

    abs(computed_ij-reference_ij) /
        sqrt((1+reference_ii)(1+reference_jj)) <= 1e-4.

Cross matrices use their corresponding source and physical diagonals.
Predictions must satisfy both absolute and relative error `<=1e-4`, with
relative denominator `max(1e-12,abs(reference))`. Reproduction checks use the
larger of the two reference-diagonal normalizations. Small loss error alone
does not validate the geometry. All coverage limits appear in the reports.

## Implementation and safeguards

`CIRCLE_STEIN_CORE.py` implements the exact function-law recurrence in
[GEOMETRY_FAST_RESULT.md](GEOMETRY_FAST_RESULT.md), with numerical integration
as its first approximation. The producer-space Stein identity replaces a
contracted Gaussian derivative by a Gaussian-coordinate/response inner
product. The source factor and its producer basis always use the same
positive discrete integration metric.

The implementation uses twice-reorthogonalized weighted producer QR, rather
than subtracting nearly equal covariance blocks or inverting a covariance.
It checks reconstruction, orthogonality, finiteness and innovation resolution.
It caches only proven exact dependencies: the repeated initial forward call
and zero initial backward fields. It does not erase a small positive source
innovation, clip responses, add a ridge, normalize raw importance weights,
truncate history, or change the Euler update.

For every source orientation the output separately records the producer
Gram, its factor reconstruction, and the source Gram actually integrated on
the receiving rule. A correct factor reconstruction does not imply the
receiving rule integrates its Gaussian coordinates accurately.

`CIRCLE_STEIN_RULES.py` supplies positive Gauss--Hermite, scrambled Sobol
Gaussian, and explicitly normalized radial-shell importance rules. Shell
densities use their specified uniform mixture probabilities, not empirical
component counts, including when two independent coordinate blocks are tilted.
The tested root-product refinement uses eight Gauss--Hermite points per
initial coordinate and a separate Sobol rule for innovation coordinates.
Centering and a nonsingular triangular transform make the latter's first two
moments exact. This remains approximate Gaussian quadrature at higher orders;
it is not an unbiased importance estimator. All actual record counts are saved.

Optional newest-block averaging integrates predictions and the reverse Stein
cross term analytically over the newest forward Gaussian block. It does not
replace the producer Gram by a different metric. The optional positive
Hermite-weight calibration is experimental: it rejects nonpositive corrected
weights rather than clipping them. One attempted shell calibration was rejected.

`CIRCLE_STEIN_RUN.py` preserves source snapshots, hashes, rules, seeds,
environment, streamed progress, incomplete results and explicit failure
diagnostics. A checked-prefix pass cannot masquerade as completion of the
requested horizon. Its reference validation remains limited to the reference's
declared physical/source/prediction horizons even when the run is longer.
`CIRCLE_STEIN_REPRO.py` additionally verifies exact label ordering, coverage,
all physical/source/cross geometry, and independent fourth-step predictions.

`CIRCLE_STEIN_IO.py` writes arrays to an uncompressed, pickle-free NPZ archive
with shape, dtype and SHA256 verification. This avoids huge Python-list/JSON
copies. Existing output files are never overwritten. The reader accepts both
legacy inline results and the new format. `cost.json` measures through final
result serialization; interpreter imports and writing that tiny cost record
are excluded. Earlier inline-result timings cover setup and the core, but
exclude final JSON serialization, and are labelled accordingly.

## Numerical evidence

All run directories below are under
`data/generated/three_input_tp_hitting_20261016/`. The complete record,
including unsuccessful pilots and reference limits, is
`stein_implementation_assessment.json`, generated by
`CIRCLE_STEIN_ASSESS.py` from saved results rather than new trajectories.

### Independent algebra and early geometry

The literal Wick adapter constructs physical geometry independently of the
new Stein solver. Three two-step reference cases and two complete backward-three
reference cases are retained in `stein_oracle_two_*` and
`stein_oracle_three_{mixed,near}`. The latter use native finite polynomial
contraction and take about 12.4 CPU seconds each. Physical Grams stop at two;
sources and predictions continue through three. Source/physical cross terms
include source time three paired with physical history through two.

The degree-exact two-step fixture uses lower orders
`(10,10,4,4,4,2,2,2)` and upper orders `(7,7,7,3,3,3)`, with 51,200 and 9,261
nodes. Every requested Gram and cross term agrees with the literal reference
within `1.10e-14` normalized error on all three cases. This validates the
implemented recurrence through two; it is not a scalable exact integration
method. The NPZ output-path rerun of the mixed case takes 0.094 CPU seconds
including serialization, at 130.5 MiB peak RSS.

The eight-point root-product rules with calibrated innovation mean/covariance
also pass the independent early reference on all three cases. On the two
mixed-label cases, tests include predictions and source geometry through
three and complete physical geometry through two. At `N=2^18` both separately
scrambled runs pass those limits. This is a meaningful numerical check of
reuse terms and backward geometry, not just prediction fitting.

### Longer geometry and the remaining integration error

| Test | Result | Interpretation |
|---|---|---|
| Near case, six updates, root order eight, `N=2^18` versus `2^20`, different scrambles | Maximum geometry discrepancy `2.94e-5`; prediction absolute discrepancy `5.89e-7`; fourth prediction agrees with its independent reference within `9.05e-7` | Passes this numerical comparison, not a tail certificate |
| Near case, root order six versus eight, six updates, different scrambles | Geometry discrepancy `5.78e-3`; prediction discrepancy `1.99e-4` | Fails full-geometry tolerance; the initial-root integration axis is unresolved |
| Mixed case, four updates, root order eight, `N=2^18` versus `2^20` | Geometry discrepancy `3.05e-4` | Fails full-geometry refinement |
| Mixed case, four updates, root order eight, `N=2^20` versus independent fourth-step reference | Prediction absolute error `2.15e-4` | Fails the absolute prediction tolerance despite passing every early reference check |

The root-order comparison changes the scramble too, so it is not a clean
quantitative estimate of root-order error alone. Its discrepancy is nonetheless
much larger than the tested order-eight innovation-resolution discrepancy.
Together with the independent mixed fourth-step failure, it prevents claiming
that the present rule is generally accurate merely because larger Sobol
batches agree. No complete independent physical-three or later Gram oracle
was computed in this campaign.

Initial-root Hermite calibration makes its prescribed low-degree anchors
exact, but a Gaussian-node calibration still fails later reference checks.
A wider shell mixture with exponents `(0,8,32,128)` is rejected because its
linear weight correction produces nonpositive weights. The simpler Gaussian
and shell pilots also fail the early accuracy thresholds at their tested
resolutions. These failures are retained; none is evidence that the population
Euler dynamics diverges or fails to fit.

### Performance only at one hundred updates

The final reproducible benchmark is
`stein_performance_only_gaussian12_near_h001_100_npz`:

| Quantity | Measured value |
|---|---:|
| Updates and physical step | `K=100`, `h=0.01` |
| Integration records | 4,096 in each population |
| Setup and core CPU time | 2.940 seconds |
| CPU time including all result output | 3.364 seconds |
| Wall time including all result output | 3.369 seconds |
| Peak resident memory | 355.4 MiB |
| Binary arrays | 56,492,446 bytes |
| JSON manifest and scalar diagnostics | 4,276,926 bytes |

All 100 forward/backward updates completed and every historical Gram was
formed. The source-factor reconstruction errors are approximately `2e-15`,
but the receiver-rule source-covariance discrepancies are `1.14e-3` and
`2.47e-3`, already above `1e-4`. There is no resolution/tail validation of
the longer predictions. Its loss values therefore supply no fitting,
nonfitting, convergence-rate, or common-grid hitting claim. The performance
success establishes that arithmetic and output allocation no longer impose
a three- or four-step ceiling; it does not establish an accurate 100-step solver.

## Cost and qualifications

With fixed positive rules containing at most `N` nodes per population, the
retained-history computation at depth two costs

    arithmetic:  O(N m^2 K^2),
    peak memory: O(N m K + m^2 K^2).

Each step appends `O(m)` response/basis columns and pairs them with `O(mt)`
older columns, costing `O(Nm^2t)` at step `t`. The all-history geometry itself
contains `O(m^2K^2)` entries. At `m=3` these become `O(NK^2)` and
`O(NK+K^2)`. Binary output has the geometry's quadratic size and avoids
additional Python objects per array entry.

These are fixed-resolution real-arithmetic costs. Rule construction,
calibration, independent validation, adaptation/replay and additional
precision are extra. There is no bound here saying the required `N` remains
small as `K` grows. A 4,096-point timing cannot be substituted for the cost
of a tolerance-certified trajectory. Likewise, the experiments do not supply
a matched cost/accuracy speedup factor over the previous derivative-based
solver; they measure the new implementation directly.

The campaign used 34 recorded invocations, including reference computations,
failed pilots and two performance-only executions, within the frozen
60-invocation limit. Recorded CPU totals sum to 94.12 seconds; older inline
outputs exclude final serialization, so that sum is not an end-to-end total.
All processes stayed within the prescribed resource limits. No full grid or
finite network was run.

## Checks and current research state

The implementation has 17 persistent core/runner regression tests, 14
comparison/coverage checks and eight array-I/O checks. They pass, including
both reuse sums, canonical time indexing, exact aliases, small-positive-rank
rejection, positive weights, missing coverage, nonfinite values, reordered
geometry and corrupted output archives. These are distinct from the
independent polynomial trajectory references. The scoped static audit is
[STEIN_IMPLEMENTATION_AUDIT.md](STEIN_IMPLEMENTATION_AUDIT.md).

| Claim | Status |
|---|---|
| Stein substitution preserves the full population law | Exact identity from the prior derivation |
| New implementation reproduces complete early geometry | Internally checked through the stated reference horizons |
| One hundred recurrence updates are computationally affordable at fixed small `N` | Demonstrated by a performance-only benchmark |
| Current quadrature generally gives accurate later geometry | Not established; several prescribed checks fail |
| All admissible input configurations reach loss one half | Unchanged and open |

The decisive remaining task is accurate integration of the actual historical
response functions, including their high-amplitude Gaussian tails, with
error checks that survive changes to both root and innovation resolution.
Removing derivative arrays solves a representation-cost problem, not this
integration problem. The bounded campaign stops at that distinction rather
than extending unvalidated loss curves.

## Reproduction

From the repository root, run the deterministic tests:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m unittest discover \
  -s studies/three_input_tp_hitting_20261016 -p 'CIRCLE_STEIN_*TEST.py'
OPENBLAS_NUM_THREADS=1 python studies/three_input_tp_hitting_20261016/CIRCLE_STEIN_IO.py
OPENBLAS_NUM_THREADS=1 python studies/three_input_tp_hitting_20261016/CIRCLE_STEIN_REPRO.py --self-test
```

A bounded early-reference run, using a fresh output directory:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python \
  studies/three_input_tp_hitting_20261016/CIRCLE_STEIN_RUN.py \
  --case mixed --steps 2 --rule exact_two \
  --oracle data/generated/three_input_tp_hitting_20261016/stein_oracle_three_mixed/result.json \
  --out data/generated/three_input_tp_hitting_20261016/stein_user_two_step_check
```

For saved data use `CIRCLE_STEIN_IO.load(path_to_result_json)`. The optional
`--power`, `--root-order`, `--standardize-rest`, `--conditional-newest` and
`--calibrate-root` options are numerical integration choices; none is a
change to neural width or to the canonical Euler equations. The research
workflow's separate algebra, accuracy and performance criteria determine
the claim levels above. No maintained book, paper, integrated compression
theorem, Git index, or commit was changed by this implementation work.
