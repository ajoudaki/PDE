# Isolated audit of the finite-step hitting investigation

Verdict: **PASS for the corrected finite-stage claims, within the supplied
exact-recurrence scope. The general fixed-step hitting target remains open.**
No proof or counterexample to that target is certified by this audit.

## Scope, complete coverage, and hashes

This was a fresh scoped mathematical audit. The following five scientific
inputs were read completely, including all formulas and qualifications:

| Input | Lines read | SHA256 of audited version |
|---|---:|---|
| `three_input_tp_hitting_20261016/RESULT.md` | 1–188 | `4d8e28b720764daea326f6ec6fd1ae926820b23471b7644e01f71f3162eb7f3d` |
| `three_input_tp_hitting_20261016/POTENTIAL_ROUTE.md` | 1–263 | `916e0ee502859e09560dbd08cd7d2f7f55d9ebd1dbed190ea0e7aa449e8168dc` |
| `three_input_tp_hitting_20261016/SOURCE_ROUTE.md` | 1–442 | `7b4c22fb872ae3c5ac605cacaa7727e1f7a8274d847c07077d3ec03eaa47b3ea` |
| `three_input_tp_hitting_20261016/ALGEBRA_ROUTE.md` | 1–249 | `4f877f91b66a0e8cd124937d55150d9dd7df490c9d148bc62bff726369eece26` |
| Selected dependency `three_input_explicit_tp_geometry_20261016/RESULT.md` | 1–512 | `d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc` |

Paths in this table are relative to `studies/`. The complete original
summary was read; its two corrected displays were reread afterward.
Its original SHA256 was
`b10f4f6c4e33fdc2dc566f65e9f473ee1e7dd8be02a7cc0b951f47dc3fe75af1`.
The other four scientific inputs were unchanged during this audit.

The canonical-notation skill, its complete neural-network reference, and
the rigorous-mathematics skill were read and applied. No study README,
history, other study material, or separate prior audit was read. References
inside the supplied dependency were not followed. In particular, the
finite Gaussian-program/source-response theorem invoked by that dependency
is an assumed scientific input here, not independently re-proved by
inspecting the maintained book. The verdict checks the present deductions
against the supplied exact recurrence. It is not a promotion review.

## Defects found and repaired

The original summary omitted two addition signs: before the middle-layer
term in its tangent matrix, and before the higher-order sum in its loss
polynomial. Without those signs, the displayed formulas were incorrect.
The lead agent repaired both, and the corrected displays were verified
against `POTENTIAL_ROUTE.md`. No substantive mathematical defect remains
in the audited versions. Cosmetic trailing whitespace was disregarded.

## Mathematical checks

Write \(H_a^{(\ell),t}=(Z_a^{(\ell),t})^2/\sqrt3\) for the population
feature at layer \(\ell\), sample \(a\), and step \(t\). Its lower and
upper Gram entries are
\(S_{ab,t}=\mathbb E_1[H_a^{(1),t}H_b^{(1),t}]\) and
\(Q_{ab,t}=\mathbb E_2[H_a^{(2),t}H_b^{(2),t}]\).

**Source degrees and singular support.** For three nonparallel input
lines, the matrices \(x_ax_a^\top\) are independent: a two-term dependence
identifies two lines, and a three-term dependence equates a rank-two
positive combination with a rank-one matrix. In the supplied recurrence,
the linear homogeneous part of \(Z_a^{(1),t}\) is \(X_a\); all increments
have degree at least two. The upper readout has no terms below degree two,
so the linear part of \(Z_a^{(2),t}\) is its current source \(G_{a,t}\).
Thus the corresponding feature quadratic parts are
\(X_a^2/\sqrt3\) and \(G_{a,t}^2/\sqrt3\). All coefficients are held
fixed in this ordinary source-degree argument.

A centered singular Gaussian has full support on its supporting linear
subspace. A polynomial zero almost surely is zero everywhere on that
subspace by continuity; restriction to every line through the origin
then makes each homogeneous component zero separately. Consequently
the lower feature Gram \(S_t\) is positive definite. The current upper
source covariance is exactly \(S_t\), so its three coordinates have
full support and their squares are independent. This proves \(Q_t\succ0\)
without requiring an invertible complete historical covariance.

**Tangent normalization and local descent.** With residual
\(r=f-y\), the supplied directions are
\(u=\sum_a r_ah_a^{(2)}\),
\(D=n^{-1}\sum_a r_a\delta_a^{(2)}h_a^{(1)\top}\), and
\(V=\sum_a r_a\delta_a^{(1)}x_a^\top\).
The three finite-width directional contributions converge to

\[
K_{ab}=Q_{ab}
+S_{ab}\mathbb E_2[\Delta_a^{(2)}\Delta_b^{(2)}]
+C_{ab}\mathbb E_1[\Delta_a^{(1)}\Delta_b^{(1)}].
\]

Their normalization gives
\(r^\top Kr=\lim(\|u\|^2/n+\|D\|_F^2+\|V\|_F^2/n)\).
The additional terms are positive semidefinite Schur products, hence
\(K\succeq Q\). Along a fresh affine trial update, successive forward
degrees in its scalar step are at most two, three, six, and seven; the
loss degree is at most fourteen. Expanding its squared residual verifies
every displayed coefficient \(c_j\). For
\(E=r^\top Kr\) and \(R=\sum_{j=2}^{14}|c_j|\),
\(0<s\le\min(1,E/(3R))\) gives the stated decrease when \(R>0\).
This is a state-dependent trial-step result, as the reports explicitly say.

**Homogeneous balances.** The output degrees in \(A,W,w\) are four,
two, and one. The inner products with their residual-weighted directions
therefore have factors four, two, and one with the stated normalizations.
Direct squared-norm expansion reproduces all three discrete balances.
The bounds \(12\tau L_0\), \(6\tau L_0\), and
\(\sqrt{3t\tau L_0}\) follow on an already certified descent segment.
The middle norm difference is not a nonnegative coercive quantity.
The normalized monomial fourth-moment example also checks: its successive
ratio is \((4d+3)(4d+1)/(2d+1)^2\ge3\).

**Quantitative Hermite bounds.** The Hermite expansion and the
Cauchy–Schwarz inequality correctly bound the quadratic coefficient
matrix by \(B_{D,d}\mathbb E P^2\). At step \(t\ge1\), the source
dimension bounds \(3t\), lower feature-degree bound
\(2\cdot3^{t-1}\), and upper bound \(2b_t\), where
\(b_t=(2^{t+1}+(-1)^t)/3\), follow from the supplied recurrence.
Padding a smaller Gaussian support with unused independent coordinates
does not affect the argument. The quadratic coefficient norms are
\(u^\top C^{\circ2}u/3\) and
\(u^\top(S_t\circ S_t)u/3\), respectively. The Schur-product
comparison gives exactly the denominator
\(27B_{3t,2\cdot3^{t-1}}^2B_{3t,2b_t}\).

The normalized one-coordinate Hermite polynomial of degree \(2N\)
contributes \(N^2\binom{2N}{N}/4^N\) to \(B_{D,2N}\).
The resulting bound \(\kappa_t\le
\lambda_{\min}(C^{\circ4})18^{-(t-1)}\) is correct. It bounds the
strength of this particular guarantee from above, not the actual
smallest eigenvalue. The reports maintain that distinction.

**Innovations and concentration example.** Conditional second Gaussian
chaos gives \(Q_t\succeq(2/3)(V_t\circ V_t)\), including singular
conditional covariance. The repeated initial query indeed has \(V_1=0\).
For the stated Chebyshev polynomials, \(p_m(0)=1\); the denominator
bound is obtained with \(u=2a_m/(b_m-a_m)\), and is at least
\(\tfrac12\exp(m^{1/4}/\sqrt{32})\). On \(r\ge64m\), the
displayed logarithmic estimate gives
\(|p_m(r)|^4\le e^{3r/16}\). Multiplication by the Gaussian radial
density leaves the integrable tail \(e^{-5r/16}\). All three regions
therefore tend to zero, proving the asserted Gram collapse while retaining
the linear source term and fixed input degree. This construction is
correctly identified as an unrestricted polynomial example, without an
Euler-reachability claim.

**Exact small-step Gram calculation.** Re-expansion of the selected
dependency's second-step formulas gives the lower-source variance
correction \(16y_1(17\sum_cy_c+28y_1)/27\). Squaring that variance
and adding the learned upper response gives the reported quadratic
coefficient. A separate standard-library Python calculation using exact
fractions and the Gaussian pairing recursion returned, in the monomial
order \(y_1^2,y_1y_2,y_1y_3,y_2^2,y_2y_3,y_3^2\),

\[
760/9,\quad2480/81,\quad2480/81,\quad
232/243,\quad272/243,\quad232/243.
\]

At \(y=(1,-3,-3)\), their sum with these monomials is exactly
\(-72\). Hence the loss-decreasing small-step trajectory violates
\(Q_2\succeq Q_0\). This does not contradict positivity of \(Q_2\),
nor establish a decrease in a label- or residual-aligned quadratic form.

**Common-step algebra.** For \(K\ge1\) and \(y\ne0\),
\(\partial_\tau L_K(0)=-(2K/3)y^\top Qy<0\).
At least one residual polynomial is nonconstant, so its squared norm is
coercive in \(\tau\) and has a positive attained minimizer below
\(L_0\). The qualifications \(K\ge1\), \(y\ne0\) matter; the zero
label case is already solved at initialization. Exact rational checks
reproduced both linear-example minima, \(81/740\) at \(65/74\) and
\(6561/27440\) at \(5/14\), with zero derivatives. Their strict
convexity certifies the minima, and their difference is
\(26325/203056>0\). The neural one-step example likewise gives
\(\tau_*=729/971\) and loss \(726/971>1/2\).
Label parity, the homogeneous label expansion, and all parameter/step
scaling exponents agree with the finite-network update. None changes
the prescribed initialization or permits a different final step.

## Claim-level conclusion

The reports consistently distinguish exact fixed-program algebra, strict
finite-stage positivity, local trial-step descent, and the unresolved
existence of one common positive step and a finite hitting time. Their
counterexamples refute proposed shortcuts, not the hitting statement.
No uniform moment estimate, persistent-curvature estimate, or global
population-flow premise has been smuggled into the conclusion. The missing
implication is stated accurately: enough accumulated progress and compatible
Euler remainder control must hold along the same permitted trajectory.

Only this audit file was written by the reviewer. Exact arithmetic was run
in memory; no stochastic experiment or new research direction was added.
