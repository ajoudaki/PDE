# Frozen population-function replay

`CIRCLE_STEIN_REPLAY.py` implements arbitrary-point evaluation of the existing
population solver's frozen response functions. The evaluator accepts either
Gaussian population independently and returns all physical fields, producer
bases, Gaussian sources and prediction integrands through the completed prefix.
It recomputes no population expectation, residual, source factor or QR fit.
This provides the function evaluator needed for independent tail quadrature;
it does not supply that quadrature or certify the original trajectory.

## Scope and mathematical construction

The model and notation are those of `GEOMETRY_FAST_RESULT.md`: three circle
inputs, quadratic activation, zero initial readout, simultaneous Euler, and
`tau=2h/3`. The implementation uses `Z1,H1,B,D1` for lower fields and
`w,Z2,H2,D2` for upper fields. These are scalar population functions evaluated
at integration records, not neural-network neurons or weight matrices.

For a completed solver run, freeze its residual vectors, forward and reverse
source factors, both Stein-coordinate coefficient blocks, and the historical
H1/H1 and D2/D2 inner-product blocks actually used in the recurrence. Let
`R[:,a]` denote the current producer's source-factor column. If the causal QR
basis currently has `j` directions and the current producer `U` adds direction
`j`, its pointwise definition is

\[
e_j(z)=\frac{U(z)-\sum_{i<j}R_{ia}e_i(z)}{R_{ja}},
\qquad R_{ja}>0.
\]

Here `U` is the relevant H1 or D2 scalar function at its sample/time, and `z`
is a point in that producer's Gaussian population. The coefficients are held
fixed. This triangular construction preserves the producer basis and its
paired Gaussian coordinates; a new QR fit at the new points would define a
different approximation and is not performed.

For lower points, evaluate the Euler update of Z1, H1, the causal forward
basis, reverse source T, B using frozen reverse Stein/history coefficients,
and D1. For upper points, evaluate the Euler update of w, forward source G,
Z2 using the already-built reverse basis and frozen forward Stein/history
coefficients, H2, D2, and the new reverse basis. All cross-population dependence
has already entered the frozen coefficients. Consequently the two populations
can be evaluated independently, with different numbers of points or in chunks.
Induction on time, and within each QR block on its producer columns, proves
that these are the same real-arithmetic functions as the frozen recurrence.

The initial reverse block is identically zero. The initial forward-time-one
alias `H1_1=H1_0` is reused without another QR append. Other exact aliases use
their original history indices. A declared zero or duplicate producer must
also agree pointwise at the new points: a zero or duplicate observed only on
the original quadrature support does not establish a global identity.
Contradictions raise `ReplayFailure`; a small positive innovation is never
silently removed.

## API and serialization

```python
import CIRCLE_STEIN_REPLAY as replay
import CIRCLE_STEIN_IO as result_io

tape = replay.freeze(result)
fields = replay.evaluate(tape, lower_nodes=new_lower, upper_nodes=new_upper)
lower_values = fields["lower"]["values"]
lower_labels = fields["lower"]["labels"]
upper_sources = fields["upper"]["sources"]
prediction_integrands = fields["prediction_integrands"]  # point,time,sample

# The destination directory must exist and be empty of these output names.
result_io.save(path_to_new_manifest, tape)
restored = result_io.load(path_to_new_manifest)
fields = replay.evaluate(restored, upper_nodes=new_upper)
```

Lower coordinates are the two initial independent Gaussian coordinates,
followed by the retained reverse innovations. Upper coordinates are the
retained forward innovations. Only actual retained ranks are required.
Physical `values` and `labels` use the core's ordering, including the constant
function. Sources use three sample columns per completed time; lower sources
are T and upper sources are G. `fields` also exposes dictionaries by time and
the final producer-basis values. `raw_prediction_integrands` always gives wH2;
`prediction_integrands` respects the frozen `conditional_newest` setting.

`freeze` works without `state`: completed records, physical Grams and source
factors suffice. It excludes incomplete terminal predictions and carries the
originating failure metadata. It never converts an originating numerical
failure into a successful whole-horizon result.

The small additions to `CIRCLE_STEIN_CORE.py` preserve the actual HH and DD
blocks in completed records as `replay_forward_history` and
`replay_reverse_history`. They use JSON-compatible lists so existing streamed
record callbacks retain their contract; Python float conversion preserves
the original float64 coefficient bits. A resulting tape reports
`coefficient_bitwise_preserved=True`. No Euler arithmetic is changed.

Legacy records lack these dedicated blocks. Their physical Grams contain the
same mathematical inner products, so `freeze` slices those blocks without
reintegration. Different BLAS matrix shapes can change the final summation
bits; legacy tapes therefore report `coefficient_bitwise_preserved=False`
when a historical reuse block was needed. This limitation is explicit even
when a pointwise comparison is excellent.

## Numerical conditioning and limits

Triangular replay can be much less stable than producer-space QR at the
original nodes. For each new basis direction define the subtraction numerator
`u=U-sum_i R_i e_i`, positive pivot `d=R_j`, and
`A=abs(U)+sum_i abs(R_i e_i)`. The diagnostic is

\[
\text{indicator}(z)=\frac{\varepsilon A(z)}{d+|u(z)|}.
\]

This estimates a local subtraction-rounding scale in e relative to `1+abs(e)`.
The default gate is `1e-8`. It is a diagnostic, not a forward-error bound:
it omits accumulation from earlier basis errors, source-coefficient errors,
matrix-product length factors and subsequent nonlinear amplification. A small
indicator cannot certify correct tail values. The scaled denominator avoids
rejecting every ordinary zero of a well-conditioned basis function.

By default, any exceeded cancellation gate raises `ReplayFailure` after the
requested arithmetic. `strict=False` exposes the diagnostic fields with
`numerical_gates_pass=False` for investigation. Nonfinite arithmetic, invalid
pivots and contradicted exact identities always fail. `dtype=np.longdouble`
widens replay arithmetic while retaining the original float64 coefficients,
input trigonometric values and normalization constants. It does not repair
coefficient error. Wider arithmetic should be checked against independent
precision or enclosure methods before being used as reliable tail evidence.

For M fresh points and K completed steps, fixed-depth arithmetic costs
`O(M K^2)` and the all-history fields/bases require `O(M K)` storage. The
coefficient tape costs `O(K^2)`. No polynomial expansion, formal-source AD
array, network, weight matrix or source-covariance inverse is introduced.
This is a fixed-resolution operation count, not a certified tail-cost bound.

## Executed checks

Run from the repository root:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  python studies/three_input_tp_hitting_20261016/CIRCLE_STEIN_REPLAY.py
```

Thirteen deterministic checks pass. Two tiny two-update implementation
fixtures, using 160 lower and 173 upper records with seed 203841, cover both
values of `conditional_newest`. Every physical field and producer basis agrees
with the producer state to maximum scaled pointwise error
`3.285977279222377e-14`, using denominator `1+abs(reference)`. Predictions and
both source orientations agree. Additional checks cover independent
population/chunk evaluation, state-free extraction, float64/longdouble replay,
pickle-free saved-tape roundtrip, explicit legacy provenance, nonfinite tail
points, exact-alias reuse and contradictory aliases/zeros. A manufactured
positive pivot `1e-14` produces a local indicator above `1e-3` and is flagged.
The final test execution used 0.041 CPU seconds; repeated development checks
and the saved-result check below remained far below the authorized 20 CPU
seconds. These are implementation checks, not new research trajectories.

Under the supervisor's additional authorization, one previously saved result
was loaded from
`data/generated/three_input_tp_hitting_20261016/stein_performance_only_gaussian12_near_h001_100_npz/result.json`.
With seed 203842, four new standard-Gaussian points per population were
replayed through all 100 updates in both float64 and longdouble. Loading,
freezing and four replay calls used 0.365 CPU seconds. Results:

| Population/arithmetic | Completed replay | Largest local indicator | Gate |
|---|---:|---:|---|
| Lower/float64 | 100 updates | `2.975397987139967e-7` | FAIL |
| Lower/longdouble | 100 updates | `1.4528308765732119e-10` | PASS |
| Upper/float64 | 100 updates | `1.5043776538809181e-10` | PASS |
| Upper/longdouble | 100 updates | `7.345594013076898e-14` | PASS |

The lower failure is driven by forward time 3, sample 2, pivot
`9.567280209083956e-10`. The lower maximum absolute physical field changes
from `1.2097582775206308` to `1.2097582889797778` between arithmetic formats.
This demonstrates a concrete arithmetic limitation and its detection; four
ordinary Gaussian points do not audit rare tails or the saved trajectory's
integration error. This legacy tape explicitly lacks bit-preserved historical
coefficients. No claim of reliable 100-step geometry follows.

Actual scientific inputs were the four assigned files
`CIRCLE_STEIN_CORE.py`, `CIRCLE_STEIN_IO.py`, `GEOMETRY_FAST_RESULT.md`, and
`STEIN_IMPLEMENTATION_RESULT.md`, plus the single subsequently authorized
saved result. Shared workflow and canonical-notation instructions were read.
No other study or linked scientific report was consulted. The supervisor
owns broader theory and tail-integration analysis; this file is a scoped
implementation result, not an independent promotion review.

Checked source SHA256 values:

- Replay: `8ac36f3f7fc319bda152adde02bc30026dbd3ab7ef8ddaf4634c92065e6e2a69`.
- Core with coefficient hooks: `73bc524a4ce6ab4080d7ccc4872a80c769a293b42a5b3c9cd3c1594935dba3aa`.
- I/O: `24c5130a26f95770ccd527f17172b8e0124044bf38bff5899fc5e51a4b158e25`.
