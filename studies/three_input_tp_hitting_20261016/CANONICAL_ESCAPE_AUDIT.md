# Scoped audit of canonical source support and escape geometry

**Final verdict: PASS after one finite-width normalization repair.** The
source-rank, both-sign support, quantitative gradient, and localized
negative-curvature claims are correct with their stated hypotheses. This
verdict certifies no general fitting or fixed-step escape theorem.

## Inputs, coverage, and independence

The complete original candidate `CANONICAL_ESCAPE_ATTACK.md`, lines 1–422,
was read at SHA256
`d5366f40bae074d344a27183fcbaac001cfdde74ef7cf8c329803c76b07bc460`.
The complete explicit dependency
`studies/three_input_explicit_tp_geometry_20261016/RESULT.md`, lines 1–512,
was reread at SHA256
`d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc`.
The repaired candidate paragraph and its surrounding argument were reread
at SHA256
`bd07c708bc514f5e55e279b42d0d655f33f866db729e5b741dc3cceb5b149c0c`.

No other research file, prior verdict, route, or history was opened for this
assignment. The reviewer had no authoring role in the candidate. This agent
does retain context from an earlier audit of the study, so this is an
author-independent scoped internal audit, not a claim of a fresh,
history-blind reviewer context. The canonical-notation skill, its neural
reference, and the rigorous-mathematics skill already read in this context
were applied. The supplied finite-program/source-response theorem is the
scientific premise; its external proof was not separately audited.

## Original defect and exact correction

Original-version verdict: **correction required in the finite-width
normalization argument**. Recheck of the repaired version: **PASS**.

The original Section 4 allowed both population bump moments
\(d_i=\mathbb E[w_tZ_a^{(2),t}\psi_i]\) to be zero and then selected
one normalized bump. It subsequently claimed that using the empirical
moments and normalizing
\(d_{2,n}\psi_1-d_{1,n}\psi_2\) yields convergent finite-width
coefficients. That does not follow: both empirical moments can tend to
zero while their ratio changes, so the normalized combination need not
approach the selected population bump. For example, a sequence with
\(d_{1,n}\ne0\), \(d_{2,n}=0\), and \(d_{1,n}\to0\) instead
selects the second bump. This was a real gap in the asserted finite-width
passage, although the population curvature formula was unaffected.

The repair chooses two nonnegative compact bumps on disjoint regions where
both the required readout sign and a fixed nonzero sign of
\(w_tZ_a^{(2),t}\) hold. At the canonical states under consideration,
the source history has a positive definite Gaussian covariance, and this
product is a nonzero polynomial. Its zero set has measure zero. Such regions
therefore exist and give \(d_1,d_2\ne0\). The resulting combination
has a strictly positive population squared norm because the supports are
disjoint. Its empirical coefficients and normalization now converge
continuously. The amended paragraph explicitly confines this construction
to the canonical states and retains the general population existence
argument. The repair resolves the defect.

## Checked mathematics

Write \(S_t\) for the lower-feature Gram, \(r_t=f_t-y\), and
\(V_t^G,V_t^T\) for the covariance matrices of the new Gaussian forward
and reverse sources after projection on their respective earlier source
histories. These are the candidate's definitions.

**Source-rank proposition.** The covariance of the reverse-source history
is the uncentered Gram of the upper backward fields. Its innovation
quadratic form is consequently their squared distance from the span of
earlier fields. Since \(w_t\) is measurable in the old forward sources,
the fresh forward innovation gives the conditional variance
\((4/3)w_t^2u^\top V_t^Gu\). This verifies inequality (1), including
the factor \(4/3\).

For the opposite direction, every lower feature through time \(t\)
depends only on \(X,T_1,\ldots,T_{t-1}\). The only new source in
\(B_t\) is its additive \(T_t\). Thus the lower update is conditionally
affine Gaussian, with covariance
\(J_t=(4\tau^2/3)CD_tV_t^TD_tC\), exactly as stated. Its feature's
conditional second-chaos component has squared norm
\((2/3)u^\top(J_t\circ J_t)u\). No projection onto older lower
features removes that component, proving (2).

The retained nonzero linear part of each lower preactivation makes
\(D_t\) invertible almost surely when all residual components are
nonzero. If \(V_t^T\succ0\), the three rows of
\(CD_t(V_t^T)^{1/2}\) are nonzero and pairwise nonproportional,
also for planar inputs. Their three rank-one outer products are independent,
so \(J_t\circ J_t\succ0\). The nonzero polynomial in the initial
reverse fields proves \(V_1^T\succ0\). The stated step interval makes
\(2I-\tau Q_0\succ0\), guaranteeing \(w_2\ne0\). Subsequent
readouts have a nonzero quadratic coefficient in the fresh preceding
forward source. These facts complete the alternating induction without a
missing initial case.

The exceptional-set argument is valid for fixed data with all labels
nonzero: each residual polynomial equals \(-y_a\ne0\) at zero step,
so it has finitely many roots. The union over finite times and samples is
countable. This gives generic steps in the specified interval, with no
time-uniform eigenvalue estimate or infinite-horizon width limit asserted.

**Both-sign readout support.** Caching the duplicate initial forward call
leaves a triangular polynomial map from distinct Gaussian sources to the
distinct upper preactivations, with identity diagonal blocks. Its polynomial
inverse is defined on the whole Euclidean source space. Full Gaussian
support therefore transfers to this preactivation history. The cumulative
readout formula (3) has the correct initial coefficient
\(2y-\tau Q_0y\). Setting later preactivation coordinates to zero
and enlarging a selected initial coordinate proves unbounded support of
each sign when those initial coefficients have both signs. Continuity
turns each selected value into a positive-probability event. No uniform
probability lower bound is obtained or claimed.

**Gradient lower bound.** The middle-block tangent energy is precisely
the expectation of the quadratic form with matrix \(S_t\) in the
vector \(\operatorname{diag}(r_t)\Delta^{(2),t}\). Substitution of
\(\Delta_a^{(2),t}=2w_tZ_a^{(2),t}/\sqrt3\) verifies its factor
\(4s_t/3\), where \(s_t=\lambda_{\min}(S_t)\). Cauchy–Schwarz gives

\[
f_{a,t}^2\le\frac13
\mathbb E[w_t^2(Z_a^{(2),t})^2]\,
\mathbb E[(Z_a^{(2),t})^2].
\]

This yields exactly \(E_t\ge(4s_t/M_t)\sum_a r_{a,t}^2f_{a,t}^2\).
The elementary inequality
\(\max(|f_a|,|f_a-y_a|)\ge|y_a|/2\) gives (6).
Under the explicitly assumed bounds on \(s_t,M_t\), any limiting
coordinate satisfies \(f_{a,*}(f_{a,*}-y_a)=0\). This also handles
zero labels directly through (5). The listed dropped-label loss values
and the conditional nature of this statement are correct.

**Localized curvature and constants.** With
\(q=(S_t^{-1})_{aa}\), the lower vector used in (8) has squared
population norm \(q\) and pairing \(\delta_{ac}\) with feature
\(c\). A unit-norm upper function \(\psi\) therefore gives a
unit-Frobenius middle-matrix direction and changes only preactivation
\(a\), by \(\psi/\sqrt q\). Orthogonality to
\(w_tZ_a^{(2),t}\) cancels the entire first-order output change.
If \(m=\mathbb E[w_t\psi^2]\), the remaining output increment is
exactly \(\varepsilon^2m/(\sqrt3q)\). Squaring the residual verifies
both coefficients in (9). Twice its quadratic coefficient is
\(4r_{a,t}m/(3\sqrt3q)\). The sign support gives
\(r_{a,t}m\le-|r_{a,t}|b\), and \(q\le1/s_t\) verifies both
inequality signs and constants in (10).

For each fixed finite \(b\), the functions are bounded and have compact
source support. The resulting directional statement is consequently
well-defined. Allowing arbitrarily large fixed \(b\) proves that these
population directional second derivatives have no finite lower bound.
It does not assert an infinite Hessian eigenvalue at a fixed finite width,
nor unbounded curvature along the actual gradient.

**Finite-width passage.** Polynomial inversion of the empirical
preactivation history gives polynomial source reconstructions whose fixed
moments converge under the supplied finite-program theorem. Their limiting
law is Gaussian. The characteristic-function remainder bound in the
candidate tends to zero as
\(\sigma^{2m}/(2^m m!)\) for each fixed scalar projection variance
\(\sigma^2\), so Gaussian moment determinacy is being used correctly.
Tightness and higher polynomial moments give weak convergence and the
needed uniform integrability. Compact smooth bumps and their weighted
moments therefore converge; no determinacy claim for general polynomial
images is needed. The empirical lower Gram is eventually invertible with
probability tending to one. With the repaired nondegenerate bump choice,
the finite-width cancellation and normalization are exact, and their
coefficients converge to (9). A compact support strictly inside the sign
region provides the required sign margin.

**Stationary-state consequence and scope.** Zero full tangent energy
with \(S\succ0\) implies \(r_awZ_a^{(2)}=0\) almost surely. A
nonzero residual then forces \(f_a=0\) and \(r_a=-y_a\).
Readout mass of the opposite sign supplies a strict variation of form (9),
so the stated positive-loss stationary state is not a local minimum.
This is a conditional geometric consequence, not an assertion that such a
state occurs at a finite canonical iterate or that the specified gradient
trajectory escapes it.

## Final assessment

No further mathematical defect was found in the repaired candidate. The
distinction between finite-stage support/curvature and an actual quantitative
escape estimate is maintained throughout. The candidate does not establish
a common-step descent bound, non-summable useful gradient energy, or finite
hitting. Only this audit file was written by the reviewer.
