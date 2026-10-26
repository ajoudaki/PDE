# Scoped audit of the frozen lower-circuit certificate

The corrected `certify()` implementation gives valid one-sided Hermite lower
bounds for the real-arithmetic lower circuit defined by the frozen floating
coefficients, under the generated-input and full-new-block assumptions below.
The version first supplied for audit had a substantive rounding defect in its
coefficient recurrence. The supervisor corrected it during this audit. Numerical
certificate output from the earlier version must be regenerated.

This is a scoped implementation and mathematical audit, not a promotion review
or a validation of any population trajectory. The complete scientific inputs
were `CIRCLE_STEIN_TAIL_CERT.py`, `TAIL_RELIABILITY_THEORY.md`,
`CIRCLE_STEIN_REPLAY.py`, and `CIRCLE_STEIN_CORE.py`. No research history,
trajectory results, other study, or other review was read. No trajectory,
quadrature, or neural network was run. The repository instructions, canonical
notation skill and neural-network reference, and rigorous-math skill were read.

The audited corrected certificate had SHA-256
`133755ea53fbdbcbe94401005f5844df118f23f2714bc6d5b88f54edcd8872e1`.
The other input digests were:

| Input | SHA-256 |
| --- | --- |
| `TAIL_RELIABILITY_THEORY.md` | `aa08ef45b5aa7b5d2b77b5f635c886c9c6107fb26b99d1dcfe16198396b74f77` |
| `CIRCLE_STEIN_REPLAY.py` | `8ac36f3f7fc319bda152adde02bc30026dbd3ab7ef8ddaf4634c92065e6e2a69` |
| `CIRCLE_STEIN_CORE.py` | `73bc524a4ce6ab4080d7ccc4872a80c769a293b42a5b3c9cd3c1594935dba3aa` |

## Defect found and corrected

The original recurrence contained

```python
C[a, j] * entry["residual"][j] * c[j] * b[j]
```

Its first two operands are NumPy floating scalars. Their product was rounded in
float64 before entering `Interval`. The resulting interval therefore enclosed
the rounded product rather than the exact product of the two frozen floating
coefficients. This violates the stated real-arithmetic target. Increasing the
Decimal precision cannot recover the information lost in that multiplication.

An exact rational test used the binary64 numbers `0.1` and `0.3`. Their exact
product as real numbers is

\[
\frac{19471113219505603967277331424215}
     {649037107316853453566312041152512}.
\]

The pre-interval float64 product was instead the point value
`0.0299999999999999988897769753748434595763683319091796875`.
Subtracting the exact product gave a point interval strictly below zero,
approximately `-1.665334536937734749e-18`, although the intended two-term
expression was identically zero. Thus a cancellation could produce a spurious
nonzero coefficient and invalidate the Hermite certificate. The existing twelve
primitive arithmetic self-tests passed despite this defect because all their
operations started with interval operands.

The corrected expression begins with `Interval(C[a, j])`. Every subsequent
multiplication is then outward rounded, including multiplication by the residual.
The same exact-cancellation test now contains zero. No other unprotected product
of separate frozen coefficients was found in the corrected certificate path.

Retain a regression test that exercises the actual coefficient-update expression
with NumPy scalar coefficients and exact signed cancellation. A primitive
`Interval(x) * Interval(y)` test alone does not guard against this failure.

## Target and coefficient recurrence

Let \(s\) be the stored binary64 value `math.sqrt(3.)`, let \(a\) be the
separately rounded binary64 value `2 / s`, and let \(\tau\), \(C\), residuals,
QR factors, and Stein blocks be the frozen numerical coefficients. Both the
replay and certificate use these values. In particular, \(a\) is a separate
frozen constant; silently replacing it by the real quotient \(2/s\) would
change the target. The input coordinates and \(C\) are obtained by the same
float64 trigonometric and matrix operations as in the replay. Their values are
not the exact real trigonometric functions of the stored angles.

Write \(Z_a^t\) for a lower preactivation in this real-arithmetic frozen
circuit and \(H_a^t=(Z_a^t)^2/s\). All lower initial and innovation
coordinates are independent standard Gaussians. For either initial coordinate
\(\eta\), put

\[
d_t=3^{t-1},\qquad c_{a,t}=[\eta^{d_t}]Z_a^t,\qquad t\ge1.
\]

These coefficients are deterministic because the total degree in all Gaussian
coordinates is at most \(d_t\). The time-zero lower backward field is zero,
so \(Z^1=Z^0\) and the initialized coefficient is the corresponding frozen
input component.

At time one the initial three-row forward factor must be used in its entirety:
the time-zero and time-one features coincide. At later times, the current
three-row new block \(R_t\) is upper triangular and nonsingular. In row-vector
notation the producer relation is

\[
H^{t\top}=e_{\mathrm{old}}^\top R_{\mathrm{old},t}
                  +e_{\mathrm{new}}^\top R_t.
\]

For \(t\ge2\), old basis functions have total degree at most
\(2d_{t-1}<2d_t\). Therefore their coefficient at \(\eta^{2d_t}\) is zero.
If \(p_j=c_{j,t}^2/s\), the new basis coefficient row \(q\) satisfies

\[
qR_t=p,\qquad
q_j=\frac{p_j-\sum_{i<j}q_i(R_t)_{ij}}{(R_t)_{jj}}.
\]

This is precisely the orientation implemented by `triangular_row_solve`.
Off-diagonal entries inside the new block must be retained, as they are here.
The reverse Stein block \(J_t\) gives the leading backward coefficient
\(b=qJ_t\). The linear transpose source and historical learned terms have
strictly smaller degree, so the Euler update gives

\[
c_{a,t+1}=-\tau a\sum_j C_{aj}r_{j,t}c_{j,t}b_j.
\]

This proves both the degree bound and the implemented recurrence by induction.
It requires no exact Stein identity and allows arbitrary signs, numerical Stein
errors, and exact cancellations. At time one the same argument uses the whole
initial basis and all initial reverse Stein rows.

The function rejects a nontriangular or nonpositive-pivot three-by-three block,
or a reverse block of another shape. Such cases need a different coefficient
replay; the present interface does not establish a certificate for them. This
audit assumes an unmodified completed output of the supplied core, not an
arbitrarily forged tape with inconsistent initialization or alias metadata.

## Interval, logarithmic, and factorial bounds

Binary floating coefficients are converted exactly by `Decimal.from_float`.
Interval addition, subtraction, multiplication, and division use directed
endpoint arithmetic. The four-corner quotient is valid when its denominator
interval excludes zero. Negation, absolute values, and endpoint selections do
not introduce rounding. Decimal's correctly rounded logarithm is bracketed by
the adjacent representable values. The code fails on nonfinite intervals rather
than issuing a certificate from them.

For a coefficient interval \(I\), `min_abs()` is a valid lower bound for
the absolute value of every member of \(I\); it returns zero when the interval
contains zero. The scale chosen after an update is a positive Decimal upper
bound on all absolute interval endpoints. It need not equal the unknown exact
maximum. Dividing by this fixed scale and adding its enclosed logarithm preserves
the representation \(c=e^\lambda u\). Homogeneity of the recurrence gives
\(\lambda_{t+1}=3\lambda_t+\log(\text{scale})\). Interval dependence can
weaken the result but does not invalidate enclosure. When the scale is exactly
zero, every coefficient is exactly zero and resetting the irrelevant log scale
is valid.

For a polynomial \(P\) of total degree at most \(n\), the coefficient
\([\eta^n]P=A\) gives
\(\mathbb E[P\operatorname{He}_n(\eta)]=n!A\).
This follows by \(n\) Gaussian integrations by parts; the boundary terms vanish
for polynomials. The same identity applied to the monic Hermite polynomial gives
\(\mathbb E[\operatorname{He}_n^2]=n!\). Cauchy–Schwarz then yields
\(\mathbb E[P^2]\ge n!A^2\). In the present frozen circuit,

\[
g_{a,t}:=\mathbb E[(H_a^t)^2]
\ge \frac{(2d_t)!}{s^2}c_{a,t}^4.
\]

The denominator is correctly implemented as \(s^2\), not silently replaced
by the exact integer 3. For every integer \(k\ge1\), monotonicity of the
logarithm gives

\[
\log(k!)=\sum_{j=2}^k\log j
\ge\int_1^k\log x\,dx=k\log k-k+1.
\]

Thus the implemented lower endpoint of

\[
k\log k-k+1-2\log s
 +4\bigl(\lambda+\log(\operatorname{minabs}I)\bigr),
\qquad k=2d_t,
\]

is a valid lower bound on \(\log g_{a,t}\) whenever `min_abs()` is positive.
No factorial or exponential of the huge scale is needed. A coefficient interval
containing zero supplies no positive bound. Reporting two directions separately
is conservative; it does not double-count their Hermite projections.

## Diagonal rejection and limits

Let \(Q\ge0\) be the reported feature norm, \(g\) its true Gaussian value
for this same frozen circuit, and \(L\le g\) the certified bound. For
\(0<\varepsilon<1\),

\[
L>\frac{Q+\varepsilon}{1-\varepsilon}
\quad\Longrightarrow\quad
\frac{|Q-g|}{1+g}>\varepsilon.
\]

Indeed the threshold exceeds \(Q\), and \((g-Q)/(1+g)\) is increasing
for \(g\ge Q\). The implementation compares the lower endpoint for
\(\log L\) with the upper endpoint for the threshold logarithm. The strict
comparison therefore has the required direction. Here the tolerance means
\(|Q-g|/(1+g)\); it is not the difference between two separately normalized
Gram entries \(Q/(1+Q)\) and \(g/(1+g)\).

A rejection concerns the reported number as an approximation to the exact
Gaussian integral of the frozen recipe. It does not decompose that discrepancy
into quadrature error and pointwise floating evaluation error. In particular,
the replay's subtraction indicator is a diagnostic, not a verified global
roundoff bound. The history-provenance flag accurately notes when a legacy
record reconstructed historical coefficients from Gram blocks. Those lower
degree coefficients do not alter this leading coefficient calculation, but the
whole frozen recipe still has the recorded provenance limitation.

The result does not certify the exact population coefficients, exact-circle
trajectory, prediction or hitting-time accuracy, or absence of other tail
contributions. `NOT_REJECTED_NOT_CERTIFIED` is the appropriate nonrejection
status. No claim about all possible initial directions follows from two probes.

## Checks performed

The supplied twelve exact-rational primitive interval checks passed. The
rounding-leak and signed-cancellation checks described above distinguished the
original and corrected update expressions.

An independent exact rational polynomial fixture used three Gaussian variables,
the frozen binary64 constants, both initial coordinate directions, non-diagonal
triangular QR factors, mixed-sign Stein blocks, linear transpose sources, and
old-feature terms. At degrees 3 and 9, twelve extracted leading coefficients
matched the QR recurrence exactly. Twelve total-degree checks and twelve
interval-containment checks also passed, for 36 assertions. This was an algebra
fixture; it did not evaluate or fit a population trajectory. These checks support
the derivation and corrected arithmetic, not any uninspected result file.

## Additional audit: point-value norm certificate

The separately assigned point-value audit added the complete
`CIRCLE_STEIN_POINT_CERT.py` and `TAIL_TRANSPORT_DESIGN.md` to the scientific
input scope. The inserted one-point section of the latter was also read after
it became available. No new experiment results were read. The audited point
implementation had SHA-256
`9111a443149b8d6ed19af2f68a7a4af0fe095c20eaaed19d6df66bc786204521`;
the expanded design file had SHA-256
`64419a87e357641f315a0cb42f31a1266aa7cab006410200941dd51893d2a41e`.

No soundness defect was found in this point implementation for completed
core-generated tapes with its supported producer blocks, finite probe points,
and \(0<\varepsilon<1\). It proves a lower bound for the frozen circuit's
norm, independently of whether a leading monomial is present in either initial
coordinate direction.

For completeness, let \(P\) be a polynomial of total degree at most \(D\)
in \(d\) independent standard Gaussian coordinates. Set \(s=\sqrt\rho\)
for \(0<\rho<1\), only within this Gaussian-kernel derivation. Gaussian
smoothing \(T_s v(z)=\mathbb E[v(sz+\sqrt{1-s^2}Y)]\) multiplies a Hermite
polynomial of total degree \(n\) by \(s^n\), as follows by substituting in
its exponential generating function. Therefore the polynomial
\(v=T_s^{-1}P\) exists and satisfies
\(\|v\|_2^2\le\rho^{-D}\|P\|_2^2\). Completing the square in the
Gaussian density of \(sz+\sqrt{1-s^2}Y\) gives the squared norm of its
density relative to standard Gaussian measure:

\[
\|k_s(z,\cdot)\|_2^2
=(1-\rho^2)^{-d/2}
 \exp\!\left(\frac{\rho}{1+\rho}\|z\|^2\right).
\]

Cauchy–Schwarz applied to \(P(z)=\langle k_s(z,\cdot),v\rangle\) proves

\[
\|P\|_2^2\ge |P(z)|^2\exp(-\log K),\qquad
\log K=-D\log\rho-\frac d2\log(1-\rho^2)
            +\frac{\rho}{1+\rho}\|z\|^2.
\]

This is exactly the formula implemented. It applies to every point, including
points chosen adaptively; no probability or independence condition is required
for selecting a probe. The final lower-population dimension is conservative
for every checkpoint because adjoining unused independent Gaussian coordinates
does not change the norm and increases the displayed kernel bound. Setting an
active coordinate to zero does not remove it from the dimension; the code does
not make that mistake.

The optimum for \(D,d>0\) solves

\[
\frac{d\rho^2}{1-\rho^2}
 +\frac{\|z\|^2\rho}{(1+\rho)^2}=D.
\]

Its left side is strictly increasing on \((0,1)\), from zero to infinity.
The approximate bisection in `rho_choice` is therefore correctly oriented.
More importantly, it is only a choice procedure: every returned floating value
strictly between zero and one defines a valid kernel bound. The floating
evaluation of the optimization objective and of `float(radius)**2` cannot
invalidate the proof. The actual kernel computation uses an interval product
of the same frozen floating radius used in the point, so the squared radius
in the certificate is enclosed. At extremely large degrees the hard upper
limit `1-1e-15` can make the bound loose; it does not make it false.

`lower_at` agrees with the real-arithmetic lower recipe: its Euler update uses
the previous residual and \(C_{ja}\); QR substitution retains all prior
columns including earlier new columns; the source contraction uses the reverse
factor; and the learned-history sum uses times \(1,\ldots,t-1\) with the
corresponding residual and reverse-history row. Every multiplication involving
two separately saved coefficients occurs after an interval operand is present.
The frozen binary64 values of `sqrt3` and `2 / sqrt3` retain their separate
roles. The only accepted time alias is time one to time zero, consistent with
the zero initial backward field. The generated-input assumption remains
necessary: this small evaluator does not duplicate every metadata consistency
check of the general replay when given a forged tape.

The bounds used for \(t\ge1\), with \(d_t=3^{t-1}\), are

\[
\deg Z_a^t\le d_t,\qquad
\deg H_a^t\le2d_t,\qquad
\deg B_a^t\le2d_t,\qquad
\deg\Delta_a^{(1),t}\le3d_t.
\]

The first bound starts at time one because the initial backward field is zero.
The producer basis consists of frozen scalar linear combinations of present
and historical features; adding the linear Gaussian source and historical
features gives the bound for \(B\). Multiplication by \(Z\) gives the
backward-response bound, and the next Euler update closes the induction.
No smaller degree based on the values of the zero probe coordinates is used.

For an interval point value, `min_abs()` bounds \(|P(z)|\) from below.
Subtracting the interval kernel logarithm from its squared logarithmic lower
bound selects the upper kernel endpoint in the lower result. The subsequent
threshold comparison has the same valid orientation as the Hermite certificate.
In particular, the lower bound does not depend on pointwise dominance of a
particular monomial.

One distinction in the newly inserted design section should be preserved when
implementing its optional newest-source variance refinement. Equation (5e)
uses \(4/3\), appropriate for the exact mathematical coefficient
\(2/\sqrt3\). For the actual binary64 frozen recipe, the exact multiplier is
\(a^2\), where \(a\) is the separately frozen floating value `2 / sqrt3`.
The current point implementation does not use that refinement, so this
distinction does not affect its validity.

The first inspection identified missing explicit parameter validation. The
final integration reread confirmed that `point_certificate` now validates
integer precision at least 40, finite \(0<\varepsilon<1\), and a nonempty
collection of finite nonnegative probe radii. The original read and hash
capture overlapped that edit; the recorded point-code hash above is the
validated version. This supersedes the initial missing-validation finding.

One robustness limitation remains: `lower_at` returns only after replaying the
whole requested tape. A late arithmetic overflow discards earlier usable point values
for that radius, even if an earlier checkpoint could already reject a norm.
The catch records a failure and returns nonacceptance, so it does not create a
false positive certificate, but incremental evaluation would preserve more
decisive evidence.

Independent exact-rational scalar checks covered all four lower fields at
steps zero through three: 48 interval enclosures passed with non-diagonal QR
blocks, mixed-sign coefficients, nonzero innovation coordinates, and both
history updates. A synthetic tape passed through the actual point-certificate
wrapper at radii 0, 2, and 8 produced 108 rows without arithmetic failures;
time-one linear-field bounds were checked against their exact Gaussian norms.
Thirty-six checks of the trial \(\rho\) covered degrees through \(3^{99}\)
and dimensions through 302, all strictly within \((0,1)\). These were small
algebra fixtures, not population runs. No result file or claimed rejection time
was validated by this audit.

## Final integration and evidence audit

This subsequent assignment explicitly added `CIRCLE_STEIN_SCREEN.py`,
`CIRCLE_STEIN_RUN.py`, `TAIL_RELIABILITY_RESULT.md`, three final certificate
JSON files, and their two source exact-capture tapes to the allowed scope.
Those files were inspected only after the mathematical and implementation
audits above. The certificate functions were reevaluated on the fixed saved
tapes; no new population trajectory or quadrature was run. The preceding
statement about not validating result files applies to the earlier audit
phases, not to this final evidence check.

The default screen has no positive-acceptance return path. It returns either
`REJECTED_FROZEN_GEOMETRY` or `NOT_CERTIFIED`, always with
`scientific_evidence_validated=False`. Unsupported input blocks and caught
arithmetic or metadata failures become inconclusive checks. A point replay
with failed radii has an explicit `incomplete_point_checks` flag. Its
`through_step` identifies the requested checked tape horizon and should be
read together with that flag; it does not certify successful evaluation at
every radius. The runner invokes this screen before result serialization and
again explicitly leaves scientific validation false.

The top-coefficient test receives the entire completed horizon. The point test
receives a tape prefix ending at `min(completed_steps, 8)` by default. Freezing
that prefix also truncates the retained coefficient sequence and Gaussian
dimension to its final rank, even though the input result still contains the
full geometry. An actual screen invocation on the saved 100-step tape
returned top-coefficient coverage through 100, point coverage through 8, and
first contradiction at 11. This bounded default limits exposure to very late
point-replay overflow; the public point-certificate function still has the
whole-requested-tape limitation described above.

The reference comparison separately records checked-entry accuracy, reference
coverage, completed horizon, and numerical failure. Three small synthetic
fixtures verified that an accurate truncated prefix does not pass overall
reference validation, an empty comparison does not pass, and a complete run
with a shorter geometry reference preserves that component's explicit shorter
limit. A reference pass is therefore an agreement claim only on the exposed
reference limits; it is not positive tail certification of later times.

Both source result manifests and both NumPy archive digests matched the
certificate provenance. The source records contained dedicated forward and
reverse history coefficients at every completed step; `freeze()` confirmed
bit-preserved coefficient capture. Every reported norm in the three reviewed
certificates matched its labeled diagonal in the source Gram exactly.

Reevaluation using the current certificate functions exactly reproduced all
432 rows of the six-step point certificate at 100 digits, all 432 rows at
200 digits, and all 600 rows of the 100-step top-coefficient certificate at
200 digits. Every positive contradiction was independently checked against
its logged lower bound and tolerance threshold. The interval self-test now
passes 14 assertions, including the signed frozen-coefficient regressions.

The reviewed headline witnesses are:

| Frozen-law witness | Reported squared norm | Certified base-ten log lower bound |
| --- | ---: | ---: |
| Step 6, sample 3, lower feature, radius 32 | 1.5571265709316358 | 68.71698958509173... |
| Step 6, sample 3, lower backward response, radius 32 | 4.9947824098213855 | 217.3550074252105... |
| Step 11, sample 1, lower feature, first coordinate direction | 1.0862782008474516 | 45261.37534989661... |

The point witnesses use dimension 20 and degree bounds 486 and 729. Both point
certificates contain 33 contradictions, first at step 6. The 200-digit
top-coefficient certificate contains 516 contradictions, first at step 11.
The report's rounded numerical headlines are conservative relative to these
values. Its approximately 0.26 CPU-second point-certificate cost matches the
100-digit record, which reports 0.257705397 CPU seconds. Other performance
tables, compiled replay claims, separate quadrature diagnostics, and global
test-suite counts were outside this final evidence assignment and were not
independently revalidated here.

The report explicitly confines these enormous norm bounds to the frozen
numerical recipe and labels steps 6 and 11 as detection times, not as claims
that earlier prefixes were accurate. It does not claim exact-population
divergence, fitting failure, or impossibility of efficient integration. One
interpretive boundary remains essential: a rejection measures the total
discrepancy of the reported norm from the true frozen-law norm. It does not
apportion that discrepancy between quadrature coverage and floating-point
evaluation of the quadrature integrand, or identify all missing energy as
lying outside a specified ball. The headline lower bounds need none of those
stronger assertions.

Reviewed final implementation and report snapshots:

| File | SHA-256 |
| --- | --- |
| `CIRCLE_STEIN_SCREEN.py` | `06a66022f6566509a38cc25d8332a597aec7897954ef32e9ab1727309e305ddf` |
| `CIRCLE_STEIN_RUN.py` | `b1e5c89ca973cea2f586a1f65262ee009896993d5d8619249860319e346ea9c2` |
| `CIRCLE_STEIN_TAIL_CERT.py` | `306bf922e41720f248fc62d4d018e7f5d2df78d67218d7ae6b2fe5e3032e8923` |
| `CIRCLE_STEIN_POINT_CERT.py` | `9111a443149b8d6ed19af2f68a7a4af0fe095c20eaaed19d6df66bc786204521` |
| `TAIL_RELIABILITY_RESULT.md` | `aa23dbf4030750fabc2c273c58b37d35f7691018e6cbc6c1c930630f304d38dd` |

Reviewed generated certificate digests, all under
`data/generated/three_input_tp_hitting_20261016/`:

| File | SHA-256 |
| --- | --- |
| `tail_reliability_final_tail_reliability_near6_exact_tape_point_certificate_p100.json` | `5e775415dbb01c2b8cb64659aee6d4bc4b76d8bc6ea61417ab979d6809651ccd` |
| `tail_reliability_final_tail_reliability_near6_exact_tape_point_certificate_p200.json` | `45bc46d4d83a78df9592cc124296a06a3b11b368d8594e255a0980631bf53686` |
| `tail_reliability_final_tail_reliability_near100_exact_tape_certify_p200.json` | `b9b50c13a5b5460f70868d19c60bda983733de6fa14c016210e90064f0eebef5` |

The six-step source manifest digest is
`a219609b13b78b70a2959d071083b45863be8b9bf0579928209341218e82128f`
and its archive digest is
`f22b1b29d346cad7ff9dd16e138283070c19a45edee6f08f5640043241ca74f2`.
The 100-step source manifest digest is
`bb083431094d2ecb731e2804cc4d8b49bfe95ecde978df87e51b8bc5f17bdb7f`
and its archive digest is
`d8981ce52d4952846d88347d865e0b9360398d9b902df7d105e7304e6cf90514`.

## Bounded importance-sampling implementation audit

This final, separate assignment covered the complete current
`CIRCLE_STEIN_IMPORTANCE.py`, `TAIL_IMPORTANCE_EXPERIMENT.md`, and the saved
products of `tail_reliability_importance_pair_20261018_01/` and
`tail_reliability_importance_joint_20261018_01/` in the study's generated-data
directory. The first-stage source snapshot was reconciled against the complete
current source. The Gaussian coverage derivation already audited above was
available. No new trajectory, response integration, proposal-fitting campaign,
or validation campaign was run. Diagnostics reconstructed existing samples
from their saved seeds and recomputed quantities from the saved arrays. A
separate prompt-only mathematical check independently verified the estimator,
variance, pooling, and coverage formulas without reading experiment results.

No substantive mixture-density, raw-weight, contribution-statistics, pooling,
or empirical-assessment error was found for these executed campaigns. Both
saved assessments reproduce: the first proposal fails all three H1 empirical
gates while passing D1; the joint proposal passes all six selected norms,
with the explicit status `EMPIRICALLY_STABLE_UNCERTIFIED`.

Write \(z=(x,u)\in\mathbb R^2\times\mathbb R^{18}\), let
\(\gamma_d\) be the standard Gaussian density, and let
\(\varphi_2(x;\mu_k,\Sigma_k)\) be the fitted two-dimensional Gaussian
density. The implemented proposal is

\[
q(z)=0.2\gamma_{20}(z)
 +\sum_k\pi_k\varphi_2(x;\mu_k,\Sigma_k)\gamma_{18}(u)
 +0.05\varphi_{20}(z;0,73.9I),\qquad \sum_k\pi_k=0.75.
\]

The first campaign has two fitted components, each of mass 0.375; the second
has four, each of mass 0.1875. Sampling chooses the component first, applies
the corresponding Cholesky transformation to the first two coordinates for
fitted components, and scales all twenty coordinates for the defensive
component. The log density includes the correct root determinant, root
Mahalanobis quadratic, remaining standard-normal quadratic, and full-dimensional
defensive determinant. It sums all component densities with their mixture
probabilities, independently of the realized component label. Antipodal pairing
and the quality of the fitted centers affect efficiency; their accuracy is not
needed for the importance identity.

For a fixed selected field \(F\), exact arithmetic and iid sampling from this
fixed proposal give

\[
Y_i=\frac{\gamma_{20}(Z_i)}{q(Z_i)}F(Z_i)^2,\qquad
\widehat g=\frac1N\sum_iY_i,\qquad
\mathbb E_q\widehat g=\|F\|_{L^2(\gamma_{20})}^2.
\]

The code uses these raw ratios and divides the summed contributions by \(N\).
It neither divides by the sum of weights nor clips weights. The central
component gives \(\gamma_{20}/q\le5\), consistent with the implemented
diagnostic. Because every selected field is a fixed polynomial,
\(\mathbb E_q[Y_i^2]\le5\mathbb E_{\gamma_{20}}[F^4]<\infty\), so the
ordinary finite-variance sample-standard-error formula is well defined in
the ideal-arithmetic model.

For positive finite contribution sum, define
\(S=\sum_iY_i\) and \(S_2=\sum_iY_i^2\). The reported formulas satisfy

\[
\mathrm{ESS}=\frac{S^2}{S_2},\qquad
\widehat{\mathrm{RSE}}^2
=\frac{s_Y^2/N}{\widehat g^2}
=\frac{N/\mathrm{ESS}-1}{N-1},\qquad
s_Y^2=\frac{S_2-S^2/N}{N-1}.
\]

The largest-contribution fraction is \(\max_iY_i/S\). The implementation
uses logarithmic arithmetic to control the range of these computations.
The two equal-size replicates are pooled by the arithmetic mean of their norm
estimates, implemented with log-sum-exp; their logarithms are not averaged.
Absolute log discrepancies correctly implement a symmetric factor-1.25
comparison. The final gate checks both final estimated relative standard errors,
both final largest-contribution fractions, the final replicate discrepancy,
and the middle-to-final pooled discrepancy. The executed driver reaches this
assessment only after every batch has passed its numerical gates; the helper
itself presumes those validated input records.

Proposal fitting uses deterministic evaluations of the already frozen law.
Each complete mixture is saved before its validation loop and is unchanged
between that campaign's batches. The second proposal is informed by the
first campaign, but uses fresh seed streams. Thus the intended iid/unbiased
argument for the second stage is conditional on its preceding history and
chosen proposal. The two campaigns as an adaptive whole are not unconditionally
independent. Distinct pseudorandom seeds implement the usual simulation
independence convention; they are not a mathematical independence certificate.
No validation sample is fed back into its own campaign's proposal or frozen
response coefficients.

The saved-array audit verified all twelve NPZ digests and all referenced source
snapshot hashes. It reconstructed all 172,032 existing sample coordinates,
component labels, and raw log ratios in each campaign exactly, for 344,064
samples total. An independently written longdouble full-mixture density formula
agreed with recorded log ratios within \(4.97\times10^{-13}\) for the first
campaign and \(5.54\times10^{-13}\) for the second. Directly rescaled
contribution arrays reproduced every mean, relative standard error, ESS, maximum
fraction, and all sixteen within-run batch means. The largest relative summary
difference was \(2.15\times10^{-16}\). Raw weight means, standard errors,
component counts, and all twelve saved batch records were also
consistent; the campaign assessments matched exactly. These are numerical
consistency checks, not verified global error bounds for float64 mixture
densities or longdouble response evaluation. The response fields at all these
points were not independently reevaluated in this audit phase.

For this fixed six-feature span, the existing degree bound gives
\(D=729\), \(d=20\), and

\[
B=\frac{749^{749}}{729^{729}20^{20}},\qquad M=B/0.05.
\]

The ideal iid relative-Gram theorem requires
\(N\ge r(M-1)/(\delta\varepsilon^2)\), where \(r\le6\) is the rank.
The script records the slightly larger sufficient count
\(6M/(0.05\cdot0.1^2)\), deliberately dropping the negative term.
Its base-ten logarithm 45.41812464 and approximate value
\(2.6189\times10^{45}\) are correct. The displayed bound is for this fixed
selected Gram and ideal sampling/evaluation arithmetic; applying it as a
numerical certificate would additionally require controlled arithmetic. The
executed batches do not claim to meet it. Failure to meet a sufficient bound
does not itself prove an estimate inaccurate.

The report preserves the first-stage H1 failure and accurately labels the
second-stage result as empirical. Approximately 1% H1 and 0.8% D1 are
**estimated relative standard errors**, not proved relative errors or upper
confidence bounds. Agreement and contribution ESS do not exclude an
unobserved mode. The follow-up provides evidence that separate H1 and D1 root
components resolve the observed first-stage instability at the chosen gates;
it does not establish complete mode discovery, accuracy of all historical
geometry, exact population coefficients, or 50–100-step feasibility.

Reviewed hashes:

| Artifact | SHA-256 |
| --- | --- |
| Current `CIRCLE_STEIN_IMPORTANCE.py` and second-stage snapshot | `9ec757c22a9b4e5b553e619d350a642c6fceb1a1d082dede6429ca0dadfaba3d` |
| First-stage `CIRCLE_STEIN_IMPORTANCE.py` snapshot | `00d7266d761904240091f9c64406569f2acb5b91b7188ac437a111e9b0cfea10` |
| `TAIL_IMPORTANCE_EXPERIMENT.md` | `8b84ea047ed991f0b5f856ec1231e8cc5bde3a0fb2841c255ca1aa928fb41d47` |
| First-stage `result.json` | `8cb96d4372262e6f114c573b4a3a52c5edbf3bd58493ad84844997f0ce481d54` |
| Second-stage `result.json` | `af05d1dabca5c20aeb723b597820a840d69a1df53657d3ce99b949abc86ba403` |
| First-stage `proposal.json` | `d787d0b9953e4c4a7603ccc3f6fe57b1fac5132fd2e1beb0811540eb76950669` |
| Second-stage `proposal.json` | `6a222c303adadcaafee1bd84b13937d9f336faae8b2d7a0c77324616364ee420` |
