# Quadratic polynomial continuation: exact fourth-step results

The direct quadratic TP implementation now completes a reproduced fourth
Euler update without Gaussian sampling or a finite neural network. The
requested common step size and hitting count for the entire grid are **not
established**. The near-coincident stress remains above one half at step four.
This is a numerical implementation result, not a positive or negative
all-time fitting theorem, and it has not been promoted to maintained theory.

## Model and target

The three unit-circle inputs have angles \((0,\alpha,\beta)\), and labels
are in \(\{-1,1\}\). Both hidden activations are \(z^2/\sqrt3\). The
canonical initialization, two trainable hidden layers, zero readout,
simultaneous Euler updates with mobilities \((n,1,n)\), and all source-response
and learned-matrix history terms are unchanged. The physical step is \(h\);
the coefficient in the population recurrence is \(2h/3\). Loss means the
**unhalved** mean squared error \(\|f-y\|_2^2/3\), initially one.

The requested grid uses \(\alpha,\beta\in\{0.2,0.4,\ldots,6.2\}\),
excluding parallel or antiparallel pairs. There are 7,440 ordered labeled
configurations, or 1,860 representatives after the established two symmetries.
The target is a single common \(h,K\), independent of width, for which every
representative first reaches loss at most one half by update \(K\).

The attached polynomial construction and the specifically authorized
`three_input_explicit_tp_geometry_20261016/RESULT.md` are the scientific source.
No other study was used. The latter's source hash is
`d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc`.

## What is computed

`CIRCLE_WICK_SPARSE.py` directly represents every response as a polynomial
in its named Gaussian sources, accompanied by their covariance. It implements
the full all-history induction and coefficientwise formal source derivatives.
`CIRCLE_WICK_NATIVE.cpp` and its Python wrapper compile sparse coefficient
convolution and cached Wick moments. No covariance inverse is needed in this
backend, including for singular source covariances. Its explicit resource
limits stop a calculation without dropping terms.

The native sparse method reduced the generic three-step calculation from
about 99 seconds to about 10 seconds. It still exceeded the two-million-term
guard while forming the fourth-step first-layer feature. That incomplete run
is preserved; it supplies no fourth-step prediction.

`WICK_STEP4_SPECIALIZED.py` and `CIRCLE_WICK_STEP4_HERMITE.cpp` avoid that
expansion. They analytically integrate the newest reverse Gaussian block,
express the conditional cubic in the next block using 20 Hermite coefficients,
and compute its squared products using 84 coefficients. Orthogonality performs
those Gaussian contractions exactly in real arithmetic. The remaining five
Gaussian coordinates use a degree-exact product rule of orders
\((55,55,19,19,19)\), or 20,748,475 points. The final upper calculation uses
614,125 points. These are deterministic evaluations of the specified
polynomials, not sampled neurons, a different optimizer, or truncated history.

The specialized implementation requires numerically full-rank innovation
blocks and stops if its factorization gates fail; it does not remove small
positive eigenvalues or add a ridge. This evaluator is narrower than the
singular-safe direct Wick backend. The two cases below passed every gate.

The [complete specialized derivation](WICK_STEP4_DESIGN.md) specifies each
covariance, source derivative, normalization, conditional moment, and order.
The [general contraction note](WICK_ENGINE_DESIGN.md) supplies inverse-free
Gaussian block elimination and the later degree/cost analysis.

## Reproduced predictions

Both cases use \(h=0.1\) and labels \((1,-1,1)\). Angles are in radians.

| Input angles | Loss at step 3 | Loss at step 4 | First hit of one half |
|---|---:|---:|---:|
| \((0,2,4.2)\) | 0.558699629008568 | 0.368443823499100 | 4 |
| \((0,3.2,6.2)\) | 0.888322015784683 | 0.872086743394840 | Not through 4 |

Every quadrature order was then increased by one, including the preparation
and final upper calculation. The refined lower rule has 25,088,000 points.
Across all predictions through step four, the maximum differences were
\(2.90\times10^{-15}\) and \(2.46\times10^{-15}\), respectively. The
fourth-step loss differences were below \(8.4\times10^{-16}\).

Each base run took about 90 wall seconds with four native threads and peak
resident memory below 77 MiB. Each refined run took about 110 seconds and
peak memory below 81 MiB. These are observed costs on the present host, not
asymptotic complexity or a full-grid runtime.

Arithmetic is `longdouble`, but Gaussian quadrature nodes and covariance
eigensystems originate in binary64. Reproduction and algebraic exactness do
not constitute an interval enclosure of roundoff. The observed discrepancies
are far below the predeclared \(10^{-4}\) prediction tolerance and threshold
margin. No claim of exact real-valued decimal output is made.

The previous complete-grid count, 829 of 1,860 representatives hitting one
half by step three at \(h=0.1\), is unchanged as a **three-step** count.
There has not been a complete fourth-step grid sweep. In particular these
two runs do not establish a new whole-grid hitting count or show that any
configuration never fits.

## Checks and artifacts

The literal and specialized implementations were compared independently
through the complete backward pass at step three on three preselected cases:
the two above and equal labels at angles \((0,2,4.2)\). Predictions and all
forward/reverse Gaussian-source Gram blocks agreed within
\(6.3\times10^{-15}\). The source-polynomial recurrence, including transpose
memory and named-source derivatives, also received a scoped non-author audit.

The [sparse/native audit](WICK_SPARSE_AUDIT.md) records independent polynomial
and Gaussian-moment tests, source hashes and driver qualifications.
The [Hermite audit](WICK_STEP4_AUDIT.md) independently checked all 63 conditional
outputs, 27 source derivatives by complex-step differentiation, threaded node
enumeration, and the incomplete-time return. It found no missing history or
response term. These are internal implementation audits, not promotion reviews.

Audit-identified guards were subsequently repaired: negative/noninteger order
increments and nonfinite wall budgets are rejected; Python recursion overflow
is reported as incomplete; native precision-cast overflow is detected; the
initial loss is computed from the labels. A sixteen-case guard test passed.
The native time limit is cooperative, checked every 128-node block, not a
strict preemptive deadline. Guard-only changes do not alter the valid runs
above. A covariance-orientation typo in the design note was also corrected;
the audited implementation already used the correct orientation.

All generated paths below are relative to
`data/generated/three_input_tp_hitting_20261016/`. Each numerical run contains
source snapshots, command/environment metadata, source hashes and a result
record; successful fourth-step runs also retain source-state arrays.

| Artifact directory | Purpose |
|---|---|
| `wick_sparse_initial_mixed` | Literal Python run, incomplete at step four |
| `wick_native_mixed_step4` | Compiled sparse run, incomplete at step four |
| `wick_validation_mixed` | Independent complete backward-three cross-check |
| `wick_validation_near` | Same check on near-coincident geometry |
| `wick_validation_equal` | Same check with equal labels |
| `wick_hermite_step4_profile` | Discarded partial operation-rate profile |
| `wick_hermite_step4_mixed` | Completed fourth step, mixed labels |
| `wick_hermite_step4_mixed_refined` | Higher-order reproduction |
| `wick_hermite_step4_near` | Completed fourth step, near-coincident case |
| `wick_hermite_step4_near_refined` | Higher-order reproduction |

Reproduction driver: `WICK_STEP4_RUN.py`. It compiles its owned native source,
runs conditional algebra checks, constructs the full backward-three state,
contracts the fourth-step lower geometry, and computes the fourth prediction.
`WICK_CONTINUATION_VALIDATE.py` supplies the independent early-state comparison.

## General polynomial-DAG evaluator

`CIRCLE_WICK_TT_DRIVER.py` retains the same untruncated response DAG, every
historical response and formal named-source derivative. It evaluates that
DAG using deterministic, degree-exact Gaussian rules in tensor-train form.
Tensor rounding is an approximation to the polynomial contraction, not a
change to the Euler optimizer. No random samples or finite networks are used.
All retained local rounding errors and guards are recorded; their propagation
bounds are far too conservative to certify the trajectory. Independent
agreement, not those vacuous bounds, is the numerical acceptance test here.

The initial nodal implementation failed the known second-step check when
allocated for a longer horizon. Its results are rejected. Weighted QR/SVD
roundoff outside the known polynomial space was amplified by subsequent
pointwise multiplication at extremely small Gaussian weights.
`CIRCLE_WICK_TT_POLYNOMIAL.py` restores each intermediate core to its declared
Hermite-polynomial space before multiplication and after rounding. This is
the identity on the intended space in exact arithmetic, not deletion of
high polynomial degrees. Its removed-core diagnostics are gauge-dependent
and are not global error bounds.

With this correction, the generic mixed-label fourth-step run agrees with
the independent conditional-Hermite calculation to better than
\(2\times10^{-14}\) in every prediction through step four. It takes about
81 seconds on one BLAS thread. This validates a general-DAG fourth-step
calculation in addition to the specialized one above. The first near-coincident
attempt loses a tiny positive innovation through subtraction of nearly equal
covariance matrices. Tightening the tensor tolerance does not resolve that
cancellation; those partial runs contribute no fourth-step value.

The optional `--stable-source-factor` replaces covariance subtraction with
two-pass modified Gram--Schmidt on the actual response functions in Gaussian
L2. Each source retains its own independent coordinate: the coefficients
against the saved orthonormal responses and the positive residual norm form
its Gaussian factor row. Historical rows and basis functions are unchanged.
The factorization stops at unresolved residual norms or failed orthogonality;
it neither adds a ridge nor deletes a direction. The resulting near-coincident
fourth-step loss is 0.872086743394842, agreeing with the independent exact
contraction. This run takes 13.7 seconds and about 210 MiB peak memory.

Fifth-step nodal TT results are **rejected**. With the larger degree-exact
grid, the first four predictions continue to agree, but tightening local
rounding tolerances from `1e-6` to `1e-7` to `1e-8` gives respective fifth
losses approximately \(5.32\times10^{64}\), \(5.29\times10^{64}\), and
\(6.38\times10^{64}\). Their disagreement fails the predeclared refinement
test. These numbers are numerical failure diagnostics, not evidence of
population divergence, nonfitting, or a valid fifth update. A tighter
`1e-11` run stops at the intermediate allocation guard. The optional
bounded zip-up product also stops honestly when its rank cap cannot meet
its right-environment error bound; it supplies no accepted new trajectory.

There is a concrete reason why ordinary L2 tensor errors are insufficient
before repeated multiplication. Locally write
\(h_k=\operatorname{He}_k/\sqrt{k!}\) for a normalized Hermite polynomial.
It has Gaussian L2 norm one, but the exact Wick calculation in
`WICK_POLYNOMIAL_CONDITIONING.py` gives
\(\|h_{81}^2\|_2\approx3.16\times10^{37}\). Thus a perturbation
\(10^{-16}h_{81}\), tiny in L2, has a square with L2 norm about
\(3.16\times10^5\). This is an exact-arithmetic conditioning example,
not an assertion that a particular trajectory has exactly that error.
It motivates a bounded coefficient-space, stronger-norm arithmetic prototype,
with the same polynomial DAG and exact finite Hermite products.

`CIRCLE_WICK_TT_HERMITE.py` implements this alternative directly in normalized
Hermite coefficients. A coefficient of total multi-degree \(j\) is weighted by
\(2^j\) for rounding; Gaussian inner products remove that weight. Products
use the finite Hermite linearization formula, without evaluating at quadrature
nodes or dividing by their small weights. Named-source differentiation and
every historical term remain unchanged. This is approximate coefficient
compression, not symbolic or interval-exact arithmetic.

The coefficient evaluator independently reproduces the near-coincident fourth
step: loss 0.872086743394839 in 23.8 seconds, with about 209 MiB peak memory.
Two longer-horizon trials at rank cap 128 stop before the fifth prediction:
one at the raw-core allocation guard, another requiring rank 169. Raising
the cap to 256 at tolerances `1e-5` and `1e-4` gives identical validated
prefixes but again stops before prediction five, requiring ranks 283 and 257,
respectively. These guards are not silently overridden by truncating to the
cap. They provide no fifth-step loss, and no inference about eventual fitting.
At rank cap 512, the `1e-5` run stops after 212.5 CPU seconds when rank 539 is
required; the `1e-4` run stops after 117.1 CPU seconds on a failed source-basis
orthogonality check. Peak memory is about 1.68 and 1.16 GiB, respectively.
Every recorded fourth-step prediction in these coefficient trials differs
from the independent exact contraction by less than \(3.7\times10^{-10}\).
Agreement of that prefix does not turn either failed continuation into data.

The independent audit checks 196 one-variable finite Hermite products, a
multivariate product, natural-versus-weighted norms, source-function
orthogonalization and formal-source derivatives. Temporary-workspace accounting
defects were corrected and retested. Neither these algebra checks nor the
correct fourth-step prefix certifies the uncomputed fifth step.

The optional `--hermite-zip-product` selects a streamed finite-Gaunt product
only when ordinary coefficient multiplication reaches its allocation guard.
It contracts one block and then compresses that block, so it need not allocate
the whole rank-product tensor. The exact product-core Frobenius norms are
computed by a smaller physical-mode QR contraction; their products bound the
remaining suffix used in each local SVD-tail test. Ordinary output rounding
still follows, and the extra compression error is separately recorded. This
is a numerical representation change, not a different Euler update.

An independent audit found and repaired two false-zero edge cases in the first
streamed prototype: nonfinite contractions and complete local underflow with
finite, badly scaled operand cores. The repaired version stops explicitly on
these unresolved computations. Its small-product tests also demonstrate a
correct contraction below a memory limit that rejects the raw product.
Such unit tests do not establish stable population trajectories.

The final two coefficient trials use tolerances `1e-7` and `1e-8`, rank cap
1024, the streamed fallback, and a 240-second per-run limit. Both reproduce
update four to better than \(2\times10^{-14}\) in prediction and then stop
at that time limit while forming the fifth forward-source geometry, before
any fifth prediction. The tighter run successfully uses one streamed product,
with a largest intermediate matrix of 17,960,644 entries; it therefore passes
the raw allocation barrier that stopped the earlier tight trial. Subsequent
source orthogonalization reaches retained ranks 622 and 679 in the two runs.
Peak process memory is about 2.17 and 2.66 GiB. Actual CPU times are 240.0 and
239.8 seconds. The first run never needs the optional fallback before its stop.
Neither supplies an accepted fifth update or a new grid hit.

This ends the bounded implementation campaign without the requested common
\(h,K\). It does not show that a longer computation cannot work. The remaining
cost is no longer just an unavailable multiplication routine: resolving the
new source functions against the full historical basis is itself expensive
at the retained polynomial degree and numerical accuracy. No positive or
negative statement about eventual loss follows from the computational stops.

`WICK_STEP5_TOP_SECTOR.py` supplies an additional limited diagnostic. It
extracts and contracts the highest initial-Gaussian-degree sector of the
fifth-step first-layer features, using the reproduced fourth-step state.
Independent long-double and decimal contractions agree; the sector traces
are approximately \(1.64\times10^{-101}\) for the near-coincident case and
\(7.98\times10^{-66}\) for the generic case. These are small positive
**lower bounds on a source-Gram contribution**, not upper bounds, predictions,
or evidence that all remaining sectors are small. The corresponding earlier
polynomial coefficients were checked against the literal Wick implementation.

The [tensor arithmetic audit](WICK_TT_AUDIT.md) checks the base arithmetic and
polynomial-space restoration on independent small examples, separately from
trajectory validation. It also checks direct function-space orthogonalization
and bounded intermediate products. Numerical stability and accumulated
feedback error remain explicit qualifications. An order-487 underflow-safe
Gaussian-rule helper passes small algebra tests but is not used to claim a
sixth-step trajectory: representing weights alone does not repair the
fifth-step conditioning failure.

Additional generated evidence uses the same namespace as the table above:

| Artifact directory | Status |
|---|---|
| `wick_tt_projected_step4_mixed` | General-DAG fourth step, checked against exact contraction |
| `wick_tt_mgs_step4_near` | Direct source orthogonalization, verified fourth step |
| `wick_tt_mgs_step5_near_coarse`, `wick_tt_mgs_step5_near_loose`, `wick_tt_mgs_step5_near_mid` | Fifth-step values rejected for failed refinement |
| `wick_coeff_step4_near` | Direct coefficient arithmetic, verified fourth step |
| `wick_coeff_step5_near`, `wick_coeff_step5_near_coarse` | Allocation/rank stop before fifth prediction |
| `wick_coeff_step5_near_rank256`, `wick_coeff_step5_near_rank256_coarse` | Higher-rank trials, still no fifth prediction |
| `wick_coeff_step5_near_rank512`, `wick_coeff_step5_near_rank512_coarse` | Rank/orthogonality stop before fifth prediction |
| `wick_coeff_zip_step5_near`, `wick_coeff_zip_step5_near_refined` | Tighter rank-1024 trials; time stop before fifth prediction |
| `wick_top_sector_near`, `wick_top_sector_mixed` | Limited source-Gram-sector diagnostics only |

## Remaining work

A generic explicit finite-step recurrence exists; its efficient evaluation is
not automatic. First-layer preactivation degree is bounded by \(3^{k-1}\)
at update \(k\); its feature-Gram degree is bounded by \(4\,3^{k-1}\).
The fourth-step algorithm removes the earlier three-step implementation limit,
but transplanting it to step five still gives an impractical contraction.
This is a limitation of the implemented contraction strategies, not a lower
bound on every possible implementation.

A fifth or later tensor-train result must be separately labeled approximate
and checked against the exact prefix and tolerance refinement. Local tensor
truncation estimates alone do not control nonlinear scalar feedback. No
unvalidated prototype trajectory counts as a successful grid configuration.

The common \(h,K\) task remains open. No compression theorem, maintained
book, paper, Git index or commit was changed by this continuation.
