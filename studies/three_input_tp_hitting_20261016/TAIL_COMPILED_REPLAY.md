# Compiling frozen contractions into physical producers

`CIRCLE_STEIN_COMPILED.py` removes pointwise producer-basis reconstruction.
It compiles the frozen Stein contractions and learned-memory terms into
coefficients of selected historical H1/D2 functions, using Decimal scalar
triangular solves. The construction preserves the frozen real-arithmetic
recipe, including approximate quadrature coefficients and exact aliases.

The implementation works and is faster on a four-point, 100-step replay, but
it does **not** generally improve numerical conditioning. On that saved
example, expressing the corrections in nearly dependent physical producers
creates substantial late cancellation. Compiled float64 and longdouble differ
by up to `1.89e-5` in scaled physical-field values. The compiled lower-population
local gate fails even in longdouble. This is a useful alternate evaluator and
an adverse numerical result, not a reliable-tail solution.

## Exact frozen construction

Use the source notation of `CIRCLE_STEIN_CORE.py` and the tape from
`CIRCLE_STEIN_REPLAY.freeze`. All source factors, residuals, both Stein blocks
and historical H1/H1 and D2/D2 inner-product blocks are held fixed. The model
remains quadratic, simultaneous Euler, with `tau=2h/3`. Neither Gaussian
population is reintegrated during compilation or evaluation.

At a fixed time, retain only producer columns that actually introduced QR
pivots. Write these physical functions as a row vector U and their paired
orthonormal-basis functions as a row vector e. Selecting their original
source-factor columns gives the nonsingular upper-triangular matrix R such
that

\[
U(z)=e(z)R.
\]

For any recorded Stein coefficient block J with three output columns,

\[
e(z)J=U(z)V,\qquad RV=J.
\]

Thus scalar back substitution computes V once; no basis function must be
reconstructed separately at any new point. R is assembled from the existing
source-factor pivots. No covariance inverse, new QR or source-derivative array
is used.

For the lower correction at time t, let `U_H` contain the H1 pivot producers
through time t, let `R_H` be their factor, and let `J_reverse` be the frozen
reverse Stein block. Each nonzero historical H1 producer has an exact mapping
`p_H(s,b)` to its selected pivot producer; exact duplicates share that mapping.
Define its learned-memory coefficient matrix explicitly by

\[
(M_H)_{ja}=\sum_{s=1}^{t-1}\sum_{b=0}^2
  \mathbf 1_{\{p_H(s,b)=j\}}\,r_{b,s}
  \left\langle D^{(2),s}_b,D^{(2),t}_a\right\rangle_{\rm frozen}.
\]

Exactly zero producers contribute nothing. For the upper correction,
`U_D,R_D` use D2 pivot producers only through time `t-1`, `J_forward` is the
frozen forward Stein block, and

\[
(M_D)_{ja}=\sum_{s=1}^{t-1}\sum_{b=0}^2
  \mathbf 1_{\{p_D(s,b)=j\}}\,r_{b,s}
  \left\langle H^{(1),s}_b,H^{(1),t}_a\right\rangle_{\rm frozen}.
\]

Compile

\[
V_H=R_H^{-1}J_{\rm reverse}-\tau M_H,
\qquad
V_D=R_D^{-1}J_{\rm forward}-\tau M_D.
\]

The notation denotes triangular solves, not explicit matrix inversion. The
physical equations become

\[
B^t=T_t+U_HV_H,\qquad Z^{(2),t}=G_t+U_DV_D.
\]

The Gaussian sources G and T and every remaining pointwise Euler operation
are unchanged. At time zero the reverse producer vector is empty; all initial
backward fields remain zero. The identity `H1_1=H1_0` is merged by its exact
pivot mapping, so later memory sums beginning at time one retain the correct
contribution. All skipped zero/duplicate producers are checked again at new
points. No exact-population Stein identity is substituted for an approximately
computed Stein block. A regression deliberately changes one such block and
checks that both replay implementations preserve that change.

These substitutions establish exact equality of the frozen real-arithmetic
recurrences by induction. They do not imply bitwise equality of different
floating-point evaluation orders or accuracy of the original integration.

## API, precision and output

```python
import numpy as np
import CIRCLE_STEIN_REPLAY as replay
import CIRCLE_STEIN_COMPILED as compiled_replay

tape = replay.freeze(result)
compiled = compiled_replay.compile_tape(
    tape, digits=60, verify_digits=90, output_dtype=np.longdouble)
fields = compiled_replay.evaluate(
    compiled, lower_nodes=new_lower, upper_nodes=new_upper,
    dtype=np.longdouble)
```

The default compile pass solves at 60 and 90 Decimal digits. Every original
float64 coefficient is imported by `Decimal.from_float`, preserving its exact
binary value. Historical coefficients are combined at the selected Decimal
precision. The two compiled matrices are compared entrywise with denominator
`1+abs(higher_precision_value)` before converting the higher-precision result
to longdouble. A discrepancy above the default `1e-30` raises a failure.
This is a numerical precision comparison, not an interval certificate. The
output conversion and subsequent pointwise arithmetic still round.

`evaluate` accepts either population separately, with the same Gaussian
coordinate layout as the ordinary replay. It returns all physical-field
values/labels, their time-indexed dictionaries, both source histories when
both populations are provided, and raw/conditionally averaged prediction
integrands. It intentionally does **not** return producer-basis values:
`producer_basis_returned=False`. Complete physical/source Gram matrices can
be integrated from these values with a separately chosen positive rule.
Producing those Grams does not require reconstructing a basis.

Compiled tapes are plain dictionaries/lists/NumPy arrays and roundtrip through
`CIRCLE_STEIN_IO`. Original coefficient provenance and failures are retained.
The legacy 100-step tape still has `coefficient_bitwise_preserved=False` for
the reason described in `TAIL_REPLAY_ENGINE.md`; compilation does not repair
its missing last-bit history information.

For each physical contraction `value=source+U V`, a local numerical indicator
uses

\[
\gamma_{r+1}\,
\frac{|\mathrm{source}|+|U|\,|V|}{1+|\mathrm{value}|},
\qquad
\gamma_{r+1}=\frac{(r+1)\varepsilon}{1-(r+1)\varepsilon},
\]

where r is the number of retained physical producers. It includes the local
dot/add length but excludes upstream field error, source-construction error,
coefficient-conversion error and subsequent nonlinear amplification. It is
not a forward-error certificate, and it is not the same diagnostic as the
ordinary replay's basis-subtraction indicator. A failed gate raises by default;
`strict=False` returns diagnostic fields with `numerical_gates_pass=False`.
An unchecked compilation precision also prevents a positive gate result.

For m samples, K times and N fresh points, compilation requires
`O(m^3 K^3)` scalar arithmetic, with precision-dependent bit cost. Evaluation
requires `O(N m^2 K^2)` arithmetic and `O(N m K)` physical storage; scalar
tapes require `O(m^2 K^2)` storage. Compilation trades repeated pointwise
triangular work for a single scalar computation, but coefficients in the
nonorthogonal physical-producer coordinates may be large and ill-conditioned.

## Executed implementation checks

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  python studies/three_input_tp_hitting_20261016/CIRCLE_STEIN_COMPILED.py
```

Ten checks pass. The two tiny two-update fixtures use seed 203841, 160 lower
and 173 upper Gaussian records, and both `conditional_newest` settings.
Against the solver's retained physical state, the maximum pointwise error
scaled by `1+abs(reference)` is `3.916477822367663e-15`. At independent points,
compiled longdouble and ordinary longdouble replay agree to
`8.16573795564423e-18` on physical fields, and source arrays agree exactly.
Prediction integrands reproduce the original predictions. Additional tests
cover Decimal precision comparison, preservation of an intentionally perturbed
Stein coefficient, absence of basis output, rejection of off-rule zero/alias
contradictions, saved compiled-tape roundtrip and failure-gate enforcement.
The final test used 0.041 CPU seconds. No new research trajectory was run.

## Saved 100-step comparison

Only the authorized saved result
`data/generated/three_input_tp_hitting_20261016/stein_performance_only_gaussian12_near_h001_100_npz/result.json`
was read. Compilation used 60 and 90 Decimal digits, longdouble coefficient
storage, one BLAS/OpenMP thread and a 45-CPU-second stop limit. It completed in
7.125 CPU seconds. Largest scaled coefficient discrepancies were `9.54e-51`
for H producers and `3.20e-51` for D producers.

Seed 203842 selected four new standard-Gaussian points for each population.
Both evaluation representations and both arithmetic formats completed all
100 updates. The full load/compile/comparison used 7.510 CPU seconds, well
inside the authorized 60-CPU-second budget. Results below use the default
local threshold `1e-8`:

| Population and representation | Arithmetic | Largest local indicator | Gate | Replay CPU seconds |
|---|---|---:|---|---:|
| Lower, basis reconstruction | float64 | `2.9754e-7` | FAIL | 0.0204 |
| Lower, basis reconstruction | longdouble | `1.4528e-10` | PASS | 0.0265 |
| Lower, compiled physical | float64 | `5.0555e-4` | FAIL | 0.0058 |
| Lower, compiled physical | longdouble | `2.4685e-7` | FAIL | 0.0075 |
| Upper, basis reconstruction | float64 | `1.5044e-10` | PASS | 0.0220 |
| Upper, basis reconstruction | longdouble | `7.3456e-14` | PASS | 0.0288 |
| Upper, compiled physical | float64 | `2.1915e-8` | FAIL | 0.0080 |
| Upper, compiled physical | longdouble | `1.0701e-11` | PASS | 0.0100 |

The worst compiled contractions occur at time 99 in both populations.
The compiled float64/longdouble scaled physical-field discrepancy is
`1.886936705830409e-5` lower and `5.384401195867047e-8` upper. Ordinary
longdouble versus compiled longdouble differs by `6.414865828649947e-9`
lower and `3.567645918185965e-11` upper. Neither longdouble evaluator is a
certified reference. Nonetheless the much greater precision sensitivity of
compiled float64, together with its failed local gates, directly refutes a
general cancellation-improvement claim for this representation.

This bounded check samples ordinary Gaussian points; it does not cover rare
tail mass, validate the saved trajectory, or establish that compilation helps
all parameter cases. The representation is retained because it exposes an
exact alternate arithmetic route and makes its limitations measurable.

Scientific inputs were the assigned core, I/O, ordinary replay and the one
authorized saved result. No other report, theory result or study was read.
Canonical notation and the already-read shared workflow guided this scoped
implementation. No shared core file, Git index or commit was changed in this
subtask.

Checked source SHA256:

- Compiled implementation: `3d7e85fc6515cd77b6c7ef9341e4c545b29d20f5453d03d96da0db114b9a8c9e`.
- Ordinary replay: `8ac36f3f7fc319bda152adde02bc30026dbd3ab7ef8ddaf4634c92065e6e2a69`.
- Core: `73bc524a4ce6ab4080d7ccc4872a80c769a293b42a5b3c9cd3c1594935dba3aa`.
