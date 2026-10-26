# Independent audit of the quantitative historical geometry

Verdict: **PASS for the results actually claimed**, relative to the maintained
finite Gaussian-program theorem. No mathematical correction is required.
The arbitrary-label finite-step half-loss theorem remains **OPEN**; none of
the passing results proves it.

## Scope and frozen inputs

This isolated reviewer received only the neutral audit assignment and read all
546 lines of `QUANTITATIVE_GEOMETRY.md`, SHA256
`8e057c319bb6475f6310fa426ad19d4ef7df774be873df7fec10cf1971c45713`.
The hash was checked before the audit and before writing this report.
No study README, other route, prior verdict, other study, archived book, or
author discussion was read. Only this report is written.

The mathematical dependency consulted was `docs/02-gaussian-reuse.qmd`, SHA256
`a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708`:
lines 1–240 and 252–800, including the complete finite Gaussian-program
theorem statement, its source-response evaluator, moment and clipping
arguments, and the beginning of its differentiation rules. The remaining
chapter was not read. The theorem is used as an established dependency; this
report does not independently re-review its external bounded-program
foundation. Required repository instructions, the rigorous-math skill, and
the canonical-notation skill with its neural reference were read.

The finite-program theorem applies: two distinct neuron types, one initialized
Gaussian matrix between them, Gaussian first-layer roots, polynomial coordinate
maps, normalized empirical contractions, and a fixed number of simultaneous
Euler updates. Expanding the trained matrix into its initialized matrix and
finitely many rank-one increments gives permitted primitive operations.
Pseudoinverses occur only in deterministic proof witnesses after taking the
width limit, not in the training program.

## Component verdicts

| Result in the frozen source | Verdict |
| --- | --- |
| Model gradients and mobility factors | PASS |
| Bottom Taylor invariant (2.1) | PASS |
| Hermite extraction bound and closed constant (2.2)–(2.4) | PASS |
| Strict input outer-product Gram positivity | PASS |
| Source dimensions and polynomial degree bounds | PASS |
| Complete bottom-history Gram inequality (2.5) | PASS |
| Common duals and top comparator (3.1)–(3.8) | PASS |
| Singular Schur increment (3.9) | PASS |
| Exact regret and conditional consequence (4.1)–(4.2) | PASS |
| Positive small-step comparator jump (5.1)–(5.4) | PASS |
| Fixed-comparator identity and mixed-sign obstruction (6.1)–(6.2) | PASS |
| Reachable first-layer Gram contraction (7.1)–(7.3) | PASS |
| Unconditional arbitrary-label fitting | OPEN, correctly not claimed |

## Polynomial geometry

The loss gradient contributes \(2/3\), and the readout normalization contributes
\(1/n\). The stated mobilities \((n,1,n)\) therefore give exactly the three
updates with \(\tau=2h/3\).

The reverse source-response rule gives a centered Gaussian source plus
deterministic linear combinations of earlier bottom features. Trained
rank-one increments add further combinations of the same features. The
reverse sources are independent of the initial row \(\eta\). At zero reverse
sources, induction from \(A_0=\eta\) makes every bottom feature start at
degree two and every row increment start at degree three. Thus (2.1)
preserves precisely the original quadratic coefficient. This is an ordinary
Taylor coefficient, not a second-Wiener-chaos projection.

For the Hermite constant, write
\[
a_m=\frac{\operatorname{He}_{2m}(0)^2}{(2m)!}
 =\frac{\binom{2m}{m}}{4^m},\qquad
\sum_{m\ge0}a_mt^m=(1-t)^{-1/2}.
\]
For a diagonal second derivative its differentiated coordinate contributes
\[
\sum_{m\ge1}(2m)(2m-1)a_{m-1}t^m
 =t(2+t)(1-t)^{-5/2}.
\]
For an ordered off-diagonal derivative each differentiated coordinate
contributes \((1-t)^{-3/2}\), and the two odd degrees contribute one factor
\(t\). Including undifferentiated coordinates gives the two generating
functions in the source. Summing entries and then degrees through
\(N=\lfloor D/2\rfloor\) gives
\[
\frac{\ell}{4}[t^N]\left\{
t(\ell+1+t)(1-t)^{-d/2-3}\right\},
\]
which is exactly (2.4). For \(D<2\) the sum is zero, and the closed formula
is correctly restricted to \(N\ge1\). Entrywise Cauchy–Schwarz in the
orthonormal Hermite expansion proves (2.3). Optimality of this constant is
not needed or claimed.

The matrices \(x_ax_a^\top\) are independent even if the input vectors lie
in a plane. A nontrivial relation has coefficients of both signs because
their traces sum to zero. With three matrices one side has one nonzero
rank-one summand, while the other has either two independent directions
and rank two, or one parallel direction. Both possibilities contradict the
assumptions. Hence \(\delta_X>0\).

At most \(3K\) reverse calls construct rows through \(K\); each row update
increases the previous maximal polynomial degree by at most a factor three.
Padding singular source representations by unused standard coordinates is
valid. Thus \(d_-=3+3K\) and \(D_-=2\cdot3^K\) are valid simultaneous bounds.
For \(P=\sum_{a,s}c_{a,s}u_{a,s}\),
\[
\mathcal B_3(P)=\frac1{\sqrt3}\sum_a(Mc)_a x_ax_a^\top.
\]
Its squared Frobenius norm is at least
\(\delta_X\|Mc\|_2^2/3\), so (2.3) proves (2.5), with the correct factor
\(1/3\), for arbitrary complete-history coefficients.

## Common comparators and singular increments

The Gram inequality implies \(\ker U_{\le K}\subseteq\ker M\), hence
\(U_{\le K}U_{\le K}^{\dagger}M^\top=M^\top\), proving (3.1).
For \(a\in\mathbb R^3\), put \(c=U_{\le K}^{\dagger}M^\top a\). Then
\[
a^\top D_{\rm dual}a=c^\top U_{\le K}c
 =a^\top Mc
 \le\|a\|_2\sqrt{c^\top U_{\le K}c/\beta_K}.
\]
Canceling the nonzero square root, with the zero case treated directly,
proves (3.2). The isometry to the forward-source coefficient span preserves
the pairings and covariance, giving (3.3) even for singular history Grams.

There are at most \(3(K+1)\) forward sources. Forward response terms and
trained-matrix increments are linear combinations of earlier \(p_{a,t}\).
The readout starts at degree two and each preactivation has zero constant
term, so these corrections start at degree three. This proves (3.4).
If the previous maximal preactivation degree is \(d\), the readout degree
is at most \(2d\), and the correction degree is at most \(3d\).
Induction gives \(D_+\le2\cdot3^K\).

Let \(Q_{\rm vec}\) have columns \(q_b\). Then
\[
\left\|\sum_b y_bq_bq_b^\top\right\|_F
=\|Q_{\rm vec}\operatorname{diag}(y)Q_{\rm vec}^\top\|_F
\le\|Q_{\rm vec}\|_{\rm op}^2\|y\|_2
\le\beta_K^{-1}\|y\|_2.
\]
The dual constraints make the three \(q_b\) independent. Rotating their span
into the first three standard Gaussian coordinates preserves polynomial degree
and Gaussian norm. Applying (2.3) to (3.5) proves the factor three in (3.7).
Evaluation on the quadratic Taylor terms proves the exact common constraints.

For the asserted complete-history top Gram bound, pair
\(P=\sum_{a,s}c_{a,s}H_{a,s}\) with the comparator for
\(y=Mc/\|Mc\|_2\) when \(Mc\ne0\). Cauchy–Schwarz gives
\[
\mathbb E[P^2]\ge
\frac{\beta_K^2}{3C_3(D_+,d_+)^2}\|Mc\|_2^2.
\]
The zero case is immediate; restricting to one time proves (3.8).

For (3.9), write old features as a column \(F\) and appended features as
\(J\). The innovation \(e=J-C^\top U^\dagger F\) is orthogonal to the old
span and has covariance \(S\). The old minimum-norm dual is \(MU^\dagger F\).
Its minimum-norm correction is
\[
(I-B)^\top S^\dagger e.
\]
The appended pairings equal the required mismatch exactly when
\(\operatorname{ran}(I-B)\subseteq\operatorname{ran}S\), which follows
from consistency. The correction is orthogonal to the old duals and has
covariance \((I-B)^\top S^\dagger(I-B)\). This proves the formula without
invertibility assumptions.

## Regret and the comparator jump

Expanding the readout square gives cross term
\(-2\tau\sum_a r_{a,s}\mathbb E[(w_s-g_K)H_{a,s}]
=-2\tau\|r_s\|_2^2\), proving (4.1).
If \(\tau\lambda_{\max}(Q_s)\le1\), its quadratic correction is at most
\(\tau\|r_s\|_2^2\). Telescoping from \(w_0=0\) proves (4.2).
The missing growing-horizon feature and comparator-norm controls are
correctly identified.

Since \(w_0=0\), the first hidden updates vanish and \(H_1=H_0\) exactly.
The first hidden movement is of order \(h^2\). At fixed step count the
finite-width features are polynomials in \(h\). Their coefficient vectors
are finite primitive programs; taking their joint moment limits constructs
a common population coefficient law. This justifies (5.2) in \(L^2\)
without assuming differentiability of covariance square roots at rank changes.

For \(Q_0y=\lambda y\), the stated identities
\(\bar w=(2\lambda/3)g_0\) and
\(\mathbb E[\bar wD_a]=(2/3)(K_{\rm hidden}y)_a\) yield
\[
m=\sum_a y_a\mathbb E[g_0D_a]
=\lambda^{-1}y^\top K_{\rm hidden}(\bar w)y.
\]
Here \(U\succ0\), every \(\bar p_a\) is a nonzero polynomial of a
nondegenerate initial Gaussian vector, and
\[
U\odot\mathbb E[\bar p\bar p^\top]
\succeq\lambda_{\min}(U)
       \operatorname{diag}(\mathbb E[\bar p_a^2])\succ0.
\]
The first-layer term is another Gram matrix. Thus \(m>0\).

If \(d=g_{\rm new}-g_0\), the old constraints give \(d\perp H_0\).
Writing \(\Delta H=\sum_a y_a(H_{a,2}-H_{a,0})\), the new constraints give
\(\langle d,\Delta H\rangle=-\langle g_0,\Delta H\rangle\).
Cauchy–Schwarz gives exactly the source's lower bound.
Dividing its numerator and denominator by \(h^4\) and using (5.2) proves
(5.4). The limiting denominator is positive because its limiting random
variable pairs with \(g_0\) to give \(m>0\).
Thus a bound \(Ch\|r_s\|_2^2\), with \(C\) independent of small \(h\),
cannot control this increment. This is not a fitting counterexample.

## Fixed-comparator sign and reachable Gram contraction

The readout square with \(g_0\) gives the positive sign of the extra term
\(2\tau r_s^\top(m_s-y)\) in (6.1). For eigenlabels its first-motion
pairing is \(-h^2m+O(h^3)\), hence favorable. Formula (6.2) follows from
\(\phi'(G_a)\phi'(G_b)=4G_aG_b/3\). The printed inverse-vector entries are
correct. Since \(U\succ0\), every nonempty open Gaussian region has positive
measure, including the stated region where \(g_0\bar w<0\).
The source correctly does not infer a negative expectation.

For the first backward call,
\[
p_{a,1}=\frac{2\tau}{3}G_a\sum_b y_bG_b^2,\qquad
\mathbb E[\partial_{G_c}p_{a,1}]
=\frac{2\tau}{3}(\delta_{ac}S_y+2y_cU_{ac}).
\]
The reuse rule gives (7.1), with reverse source independent of \(Z\) and
of size \(O(\tau)\). Orthogonal inputs select only the same-sample root
update. Substituting \(u_{b,0}=Z_b^2/\sqrt3\),
\(\phi'(Z_a)=2Z_a/\sqrt3\), and \(r_{a,1}=-y_a+O(\tau)\) proves (7.2).
The linear fourth-moment contribution is
\[
\frac{16\tau^2}{27}y_a
 \left[15S_y+30y_a+2\sum_{b\ne a}y_b\right]
=\frac{16\tau^2}{27}y_a(17S_y+28y_a).
\]
The reverse source has zero linear pairing with every root polynomial;
its quadratic contribution is \(O(\tau^4)\).
The residual correction is \(O(\tau^3)\), proving (7.3).
For \(y=(1,-3,0)\), the first diagonal increment is
\(-32\tau^2/9+O(\tau^3)=-128h^2/81+O(h^3)\).
It is negative for all sufficiently small positive \(h\), disproving current
Gram Loewner monotonicity along the actual population trajectory.
It does not disprove a weaker uniform lower bound, comparator sign, or fitting.

## Verification evidence and disposition

In addition to the proofs above, an in-memory Python exact-rational calculation
enumerated Hermite multiindices and compared (2.2) with (2.4) for
\(1\le d\le6\), \(1\le\ell\le\min(3,d)\), and \(0\le D\le10\).
All **165 exact comparisons passed**. The same calculation verified
\(Q_0c=(1,0,0)^\top\) for the vector in Section 6, the orthogonal-input
eigenvalue \(49/27\), and the contraction constants \(-32/9\) and
\(-128/81\). The command exited with status zero.
No data files, numerical experiments, or training runs were produced.

The metadata check before writing found HEAD
`108d315b740d8ac2d5d25947cadc4af7b42ed57f`, an empty staged-path listing,
and the frozen source untracked. No Git mutation was performed.

There are no required source repairs. For any later promotion, an explicit
reference to the maintained source-response theorem and the short forward-degree
recurrence given here would improve traceability. This passing verdict concerns
only the exact finite-horizon invariants, conditional regret estimate, and stated
obstructions. The unresolved growing-horizon estimates remain a substantive
barrier to the requested unconditional fitting theorem.
