# Gaussian column self-response under the proved readout moment bound

Status: complete deterministic-on-an-event estimates; not a compression
closure for dependent inputs. The estimates below hold for the actual
canonical flow on the existing dense event, intersected with an elementary
initial Gaussian column-moment event. They do not assume independence
between trained queries and initialized matrix columns.

Scientific inputs are the canonical model and bounds in
`CORRELATED_DYNAMICS.md` and `CORRELATED_TAYLOR_ROUTE.md`. This note adds
no experiment and does not change the candidate currently under review.

Use the same trained matrices \(B,W\), readout \(w\), features
\(U_a=\phi_1(Bv_a)\), \(Z_a=WU_a\), residuals \(r_a\), and backward
vectors

\[
\delta_a=w\odot\phi_2'(Z_a),\qquad k_a=W^\top\delta_a.
\]

Write \(R=\|r\|_2\), \(\gamma=2/m\), and \(W_0=W(0)\). The proved
dense event gives width-independent bounds

\[
\|W\|_{\rm op}\le C,\quad
\|w\|_2/\sqrt n\le C,\quad
\left(n^{-1}\sum_i|w_i|^4\right)^{1/4}\le C,
\quad \|w\|_\infty\le Cn^{1/4},\quad
\int_0^\infty R\,dt\le C.
\tag{1}
\]

All constants below may depend on the fixed data and labels. The estimates
are valid for arbitrary fixed input correlations.

## A uniform initial column event

For every fixed \(q>0\), with probability at least \(1-C_qn^{-q}\),

\[
\max_{j\le n}\frac1n\sum_{i=1}^n
           |\sqrt n(W_0)_{ij}|^{8/3}\le C_0,
\tag{2}
\]

where \(C_0=1+\mathbb E|G|^{8/3}\) for \(G\sim N(0,1)\).

Here is a direct proof. For independent copies
\(X_i=|G_i|^{8/3}-\mathbb E|G|^{8/3}\), every fixed even moment is
finite. In the expansion of \(\mathbb E(\sum_iX_i)^{2s}\), a term with
any index occurring only once vanishes by centering and independence.
The remaining terms involve at most \(s\) distinct indices. Their number
is at most \(C_sn^s\), and each absolute expectation is bounded by a
constant depending only on \(s\), using Hölder's inequality. Hence

\[
\mathbb E\left|\frac1n\sum_iX_i\right|^{2s}\le C_sn^{-s}.
\]

Markov's inequality at threshold one and a union bound over \(n\)
columns give failure probability at most \(C_sn^{1-s}\). Choose an
integer \(s\ge q+2\). This proves (2). No trained state enters this
event.

## Uniform weighted column norms

On (2), Hölder's inequality with exponents \(4\) and \(4/3\) gives,
simultaneously for every column and every time satisfying (1),

\[
\begin{aligned}
\sum_i |w_i(t)|(W_0)_{ij}^2
&\le\left(\sum_i|w_i(t)|^4\right)^{1/4}
       \left(\sum_i|(W_0)_{ij}|^{8/3}\right)^{3/4}\\
&\le Cn^{1/4}(C_0n^{-1/3})^{3/4}\le C.
\end{aligned}
\tag{3}
\]

This estimate is uniform over all readouts satisfying their fourth-moment
bound, including readouts depending arbitrarily on \(W_0\).

The exact middle update and \(|U_{aj}|\le1\) also give

\[
\|\dot W_{:j}\|_2
\le\frac\gamma n\sum_a|r_a|\,\|\delta_a\|_2
\le CR/\sqrt n,
\qquad
\sup_t\|(W-W_0)_{:j}\|_2\le C/\sqrt n.
\tag{4}
\]

Using \((x+y)^2\le2x^2+2y^2\), (1), and (3)--(4),

\[
\begin{aligned}
\sum_i|w_i|W_{ij}^2
&\le2\sum_i|w_i|(W_0)_{ij}^2
 +2\|w\|_\infty\|(W-W_0)_{:j}\|_2^2\\
&\le C+Cn^{-3/4}\le C.
\end{aligned}
\tag{5}
\]

Thus the actual trained matrix satisfies the all-time self-response bound

\[
\sup_{t\ge0}\max_{j\le n}\sum_i|w_i(t)|W_{ij}(t)^2\le C.
\tag{6}
\]

The same inequality holds with any additional uniformly bounded
nonnegative coordinate multiplier, after multiplying the constant by its
supremum.

## Improved coordinate variation of the backward carriers

The existing bounds imply

\[
\|\dot w\|_2/\sqrt n\le CR,
\qquad
\|\dot Z_a\|_2/\sqrt n\le CR,
\qquad
\|\dot r\|_2\le CR.
\tag{7}
\]

For the second inequality, differentiate \(Z_a=WU_a\), use the middle
update, and use \(\|\dot B\|_F/\sqrt n\le CR\) and bounded first
gates. For the last inequality, all three terms of the exact training
kernel have bounded operator norm, since all their defining normalized
feature and response norms are bounded.

Differentiate one carrier coordinate:

\[
\dot k_{ja}
=\dot W_{:j}^\top\delta_a
 +W_{:j}^\top\{\phi_2'(Z_a)\odot\dot w\}
 +\sum_iW_{ij}w_i\phi_2''(Z_{ia})\dot Z_{ia}.
\tag{8}
\]

The first term is at most \(CR\) by (4). The second is at most
\(C\sqrt nR\), since \(\|W_{:j}\|_2\le\|W\|_{\rm op}\le C\).
For the final term, weighted Cauchy--Schwarz and (6) give

\[
\begin{aligned}
\left|\sum_iW_{ij}w_i\phi_2''(Z_{ia})\dot Z_{ia}\right|
&\le\left(\sum_i|w_i|W_{ij}^2\right)^{1/2}
      \left(\sum_i|w_i|\phi_2''(Z_{ia})^2\dot Z_{ia}^2\right)^{1/2}\\
&\le C\|w\|_\infty^{1/2}\|\dot Z_a\|_2
\le Cn^{5/8}R.
\end{aligned}
\tag{9}
\]

Therefore

\[
\max_{j,a}|\dot k_{ja}(t)|\le Cn^{5/8}R(t).
\tag{10}
\]

For the actual first-row controls \(q_{ja}=r_ak_{ja}\), use
\(\max_{j,a}|k_{ja}|\le C\sqrt n\), (7), and (10). Since \(R\)
is bounded and integrable,

\[
\int_0^\infty\max_{j,a}|\dot q_{ja}(t)|\,dt
\le C\int_0^\infty\{\sqrt nR+n^{5/8}R^2\}\,dt
\le Cn^{5/8}.
\tag{11}
\]

This improves the earlier \(O(n^{3/4})\) control-variation estimate. It
is not a bound on the carrier maximum or on a normalized carrier moment
above order two.

## What self-response does and does not control

Hold \(W,w\), and all first rows other than row \(j\), fixed. For a
variation \(db_j\in\mathbb R^d\) of row \(j\), direct differentiation
of the forward and backward formulas gives

\[
 d k_{ja}
 =\left[\sum_iW_{ij}^2w_i\phi_2''(Z_{ia})\right]
     g(A_{ja})v_a^\top db_j.
\tag{12}
\]

Thus (6) implies a width-independent bound for this partial derivative.
This is the precise self-response conclusion: moving one first row while
holding the other parameter blocks fixed changes its own backward carrier
with a bounded instantaneous derivative.

The first-row linearization nevertheless also contains

\[
-\gamma\sum_a r_a k_{ja}g'(A_{ja})v_av_a^\top,
\tag{13}
\]

which does not contain the derivative in (12). The bound (6) does not
bound (13). In particular a nearly constant large carrier is compatible
with (12); frozen large controls are exactly what can generate the
stationary hyperbolic row example for dependent directions. No conclusion
that canonical Gaussian training realizes that example is asserted.

The self-response estimate and improved variation estimate are therefore
concrete additional bounds for the actual canonical flow. They do not
supply the missing dependent-input cancellation estimate or an autonomous
subquadratic compression construction for that case. No Petrov--Galerkin
or exceptional-row construction with a closed precision bound has been
proved here.
