# An exact two update fitting certificate for unequal labels

For the canonical two-hidden-layer quadratic population Euler model, the
admissible dataset

\[
x_1=e_1,\quad x_2=e_2,\quad x_3=e_3,\qquad y=(4,1,1)
\]

has a width-independent common-step fitting witness:

\[
h=\frac{171}{2000},\qquad K=2,
\qquad \mathcal L_2<\frac{1737}{10000}<\frac12.
\]

This resolves the particular unequal-label example previously left open in
TAIL_SELECTED_FITTING.md and its frozen audit. It does not resolve the
universal three-input, arbitrary-label question. Continuity also gives an
open neighborhood of input geometries and label vectors for which this
same step and count succeed, including nonorthogonal input triples.

## Model and finite arithmetic rule

The forward equations are

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\quad z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\quad f_a=w^\top h_a^{(2)}/n.
\]

Initially \(A\) and \(W\) have independent Gaussian entries of
variances \(1\) and \(1/n\), respectively, and \(w=0\).
The loss is \(\mathcal L=\sum_a(f_a-y_a)^2/3\); the simultaneous
Euler mobilities in the order \((A,W,w)\) are \((n,1,n)\).
Set \(\tau=2h/3=57/1000\). The width limit is taken after fixing this
step and the two updates. No training block is artificially frozen.
The hidden blocks' first update vanishes because the initial readout is zero,
as dictated by the canonical optimizer; the next update trains all blocks.

The proof evaluates the exact two-step formulas (3)--(11) of the selected
[Gaussian-program result](../three_input_explicit_tp_geometry_20261016/RESULT.md).
Its arithmetic is implemented in [TWO_STEP_CERTIFICATE.py](TWO_STEP_CERTIFICATE.py),
using rational numbers only. For clarity the finite recursion for every
Gaussian monomial moment is

\[
\mathbb E[g^\alpha]
=\sum_{j=1}^{p}(\alpha_j-\mathbf1_{j=i})\,
\operatorname{Cov}(g_i,g_j)\,
\mathbb E[g^{\alpha-e_i-e_j}],
\qquad \alpha_i>0,
\]

where terms with zero coefficient are omitted. The empty moment is one;
odd total degree gives zero. Gaussian integration by parts proves the rule.
It terminates by lowering total degree by two. Thus the evaluator computes
finite rational identities, not Monte Carlo approximations.

The lower source is rescaled as \(U=T/\sqrt3\) so every polynomial
coefficient is rational. In the source's notation,

\[
\begin{aligned}
P_a&=X_a-2\tau r_{a,1}X_aU_a
 -\frac{2\tau}{3}r_{a,1}X_a\sum_c\alpha_{ac}X_c^2,\\
\mathbb E[U_aU_b]
 &=\frac{4\tau^2}{27}\mathbb E\left[
 G_aG_b\left(\sum_cy_cG_c^2\right)^2\right].
\end{aligned}
\]

Here the source defines \(r_{a,1}\), \(\alpha_{ac}\), and the
covariance of \(G\) explicitly in \(y\) and the input Gram.
The evaluator retains both parts of the Gaussian-reuse coefficient
\(\Gamma\), not just the trained outer-product term. Its final
rational output expression is

\[
f_{a,2}=\frac\tau3\mathbb E\left[
 \left(\sum_c(y_c-r_{c,1})G_c^2\right)
 \left(G_{a,2}+\frac{2\tau}{3}
 \sum_b\Gamma_{ab}G_b\sum_cy_cG_c^2\right)^2\right].
\]

All covariances of \((G,G_2)\) are the exact lower polynomial moments
in source equation (8). This explicitly fixes the normalization and all
arithmetic used for the certificate.

## Exact output certificate

Rational evaluation at \(\tau=57/1000\) gives

\[
f_{1,2}=
\frac{165024297727892388034530188125090627723594718072196039126257}
{41565709125995635986328125000000000000000000000000000000000},
\]

\[
f_{2,2}=f_{3,2}=
\frac{12886416506623792152813321525687197745622092757251314455815773}
{25978568203747272491455078125000000000000000000000000000000000}.
\]

Integer cross multiplication proves the short bounds

\[
\frac{397}{100}<f_{1,2}<4,
\qquad \frac{49}{100}<f_{2,2}=f_{3,2}<\frac12.
\]

Therefore

\[
\mathcal L_2
<\frac13\left[\left(\frac3{100}\right)^2
 +2\left(\frac{51}{100}\right)^2\right]
=\frac{1737}{10000}<\frac12.
\]

For orientation only, the predictions are approximately
\((3.970202871498334,0.4960402900405032,0.4960402900405032)\),
and the actual loss is approximately \(0.169612882464\). These decimal
values are not used to decide the inequality. The initial loss is six.

## Robustness and limitations

Every covariance, response coefficient, and output through step two is a
polynomial in the input Gram entries, labels, and step. The strict
certificate consequently persists on an open neighborhood of
\((C,y)=(I_3,(4,1,1))\), at the same step and count. A neighborhood
of \(I_3\) in the unit-diagonal symmetric matrices consists of positive
definite Grams, realizable by three unit vectors in \(\mathbb R^3\),
with no parallel or antiparallel pair. This neighborhood contains
nonorthogonal triples. The result does not quantify that neighborhood or
allow arbitrary label amplitudes within it.

The finite-program theorem implies that at this fixed step and count the
finite-width loss converges to the displayed population loss. The strict
margin therefore also gives fitting with probability tending to one as
width grows, under that identification. No width-uniform statement over
other horizons or steps is inferred.

The bounded exact-arithmetic search evaluated thirteen distinct rational
steps for this one dataset: \(j/100\), \(1\le j\le10\), then
\(57/1000,29/500,59/1000\). The precommitted cap was forty.
Several points succeeded; the chosen certificate has a substantial strict
margin. This selection establishes existence at the displayed point only,
not an untested continuum or the global optimized loss. No stochastic
training run was performed.

Root derived and read the implementation. The accompanying scoped internal
audit independently checks its arithmetic and source correspondence; its
verdict is recorded in TWO_STEP_CERTIFICATE_AUDIT.md. The earlier frozen
reports remain valid for their proved obstructions, but their statement
that this particular example remains unresolved is superseded by this
certificate. The general common-step fitting question remains open.
