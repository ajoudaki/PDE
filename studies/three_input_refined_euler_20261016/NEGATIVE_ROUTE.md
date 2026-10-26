# Gaussian-moment obstruction for refined raw Euler

Status: exact analytic obstruction to continuity under step refinement; the requested fitting counterexample remains open. This is an independent prompt-only route, not an independent review or a promotion-ready result.

## Scope and conclusion

Scientific inputs were only the supervisor's self-contained assignment. No book, other study, prior route, external source, simulation, or numerical experiment was consulted. Required process and presentation skills were read. This file is the route's assigned output.

The architecture is

\[
f_a=\frac1n w^\top\phi(W\phi(Ax_a)),\qquad
\phi(z)=\frac{z^2}{\sqrt3},
\]

with \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), \(w\in\mathbb R^n\), independent Gaussian initial entries \(A_{j\ell}(0)\sim N(0,1)\), \(W_{ij}(0)\sim N(0,1/n)\), and \(w(0)=0\). The loss is \(\mathcal L=\frac13\sum_{a=1}^3(f_a-y_a)^2\), with simultaneous explicit Euler updates and parameter mobilities \((n,1,n)\) in the order \((A,W,w)\). Width tends to infinity first at each fixed step size and fixed step index. Only the stipulated fixed finite-program population moment construction is used below.

For the admissible dataset

\[
x_1=e_1,\quad x_2=e_2,\quad x_3=e_3,
\qquad y_1=y_2=y_3=y>0,
\]

the following is proved: for every fixed \(b\in(0,y)\), the first population prediction \(F_k\ge b\) occurs at an index \(\tau_b(h)\) satisfying

\[
\tau_b(h)\longrightarrow\infty,
\qquad
h\tau_b(h)=O\!\left(h\log\frac1h\right)\longrightarrow0.
\]

Thus the refined Euler predictions cannot be equicontinuous at physical time zero and cannot converge locally uniformly to a continuous trajectory with the prescribed zero initial prediction. This is a real obstruction for the stated network, initialization, and limit order. It is **not** a counterexample to hitting half the initial loss: the first threshold crossing can itself be a successful fitting step, and an overshoot can potentially return later.

## Exact population forcing reduction

Permutation symmetry of the three input coordinates and equal labels makes the deterministic finite-program population predictions equal:

\[
f_{1,k}=f_{2,k}=f_{3,k}=F_k.
\]

This uses the stipulated population moment limit and its equivariance under permutation of input coordinates; it does not assert exact sample symmetry at finite width.

At a finite-width state define

\[
h_{ja}^{(1)}=\frac{A_{ja}^2}{\sqrt3},\qquad
z_{ia}=\sum_jW_{ij}h_{ja}^{(1)},\qquad
H_i=\frac1{3\sqrt3}\sum_{a=1}^3 z_{ia}^2,
\qquad
F=\frac1n\sum_iw_iH_i.
\]

Here \(F=\frac13\sum_a f_a\), before taking any limit. If the common residual is \(F_k-y\), one population Euler step is represented by a finite-width forced step

\[
(A,W,w)^+=(A,W,w)+s_k(n\nabla_AF,\nabla_WF,n\nabla_wF),
\qquad s_k=2h(y-F_k),
\tag{1}
\]

followed by the fixed finite-program population limit. The scalar \(s_k\) is deterministic; (1) does not replace the actual finite-width random residuals by an exact finite-width identity. It is the common-residual representation of the stipulated population recursion.

Direct differentiation gives

\[
\begin{aligned}
w_i^+&=w_i+s_kH_i,\\
W_{ij}^+&=W_{ij}+\frac{2s_k}{3\sqrt3\,n}
w_i\sum_a z_{ia}h_{ja}^{(1)},\\
A_{ja}^+&=A_{ja}+\frac{4s_k}{9}
A_{ja}\sum_iw_iW_{ij}z_{ia}.
\end{aligned}
\tag{2}
\]

The factors in (2) come from differentiating the average prediction, not from omitting the loss normalization. For example,
\(\partial F/\partial A_{ja}=\frac4{9n}A_{ja}\sum_iw_iW_{ij}z_{ia}\), and its mobility is \(n\).

## A valid positive-coefficient comparison

Treat the initial Gaussian entries of \(A\) and \(W\) as formal variables. If all forced coefficients \(s_0,\ldots,s_{k-1}\) are nonnegative, every coordinate in (2), and the output \(F_k\), is a polynomial in those formal variables with nonnegative real coefficients. This holds because the initial coordinates are individual variables, \(w(0)=0\), and all additions and multiplications in (2) have nonnegative coefficients.

These polynomials need not be pointwise nonnegative for signed Gaussian entries. The comparison used here is instead coefficientwise followed by Gaussian expectation. Independent centered Gaussian monomials have nonnegative expectation: an odd exponent gives zero, and even moments are positive. Consequently, if one such polynomial dominates another coefficientwise, its expectation is at least the other's expectation.

In particular, remove every update of \(A\), retaining its initial value while updating \(W\) and \(w\) by (2) with the same deterministic \(s_j\). All coordinate update maps are polynomials with nonnegative coefficients. Induction in the coefficientwise order therefore shows that the full forced system's output dominates this frozen-\(A\) system's output in expectation at every finite width. The inequality passes to the stipulated fixed finite-program population moments. This comparison is only a lower bound for the actual trained network; the proof does not identify its dynamics with the frozen system.

For completeness, the passage of the comparison to the population quantity can be understood either as convergence of the stipulated fixed-program moments, or by taking the limit of the Gaussian polynomial moment expansions. All comparison terms have nonnegative expected coefficients. No uniform-in-step or uniform-in-step-size statement is used.

## Frozen-\(A\) population rows and a scalar lower bound

Let

\[
Q_{ab}=\mathbb E[h_{ja}^{(1)}h_{jb}^{(1)}]
=\begin{cases}1,&a=b,\\1/3,&a\ne b.\end{cases}
\]

Indeed, \(\mathbb E A_{ja}^4=3\) and distinct coordinates are independent with second moment one. The initial row vector \(z=(z_1,z_2,z_3)\) has the centered Gaussian population law \(N(0,Q)\). With frozen \(A\), (2) gives the row recursion

\[
w^+=w+\frac{s_j}{3\sqrt3}\sum_a z_a^2,
\qquad
z_b^+=z_b+\frac{2s_j}{3\sqrt3}w\sum_aQ_{ab}z_a.
\tag{3}
\]

Its prediction is

\[
F_k^{\mathrm{frozen}}=\frac1{3\sqrt3}
\mathbb E\!\left[w_k\sum_a z_{a,k}^2\right].
\]

One can obtain (3) directly by first conditioning on \(A\). The finite-width covariance \(Q^{(n)}_{ab}=n^{-1}\sum_jh_{ja}^{(1)}h_{jb}^{(1)}\) has nonnegative entries and tends to \(Q\); the initial rows are conditionally independent Gaussians with this covariance. The row recursion is polynomial, so the fixed-program moment limit yields (3).

Put \(a_0=1/(3\sqrt3)\). In (3), retain only input coordinate one and only its own contribution in each sum. The resulting scalar system is

\[
w_{j+1}=w_j+a_0s_jq_j^2,\qquad
q_{j+1}=q_j+2a_0s_jw_jq_j,\qquad
w_0=0,\quad q_0=G\sim N(0,1).
\tag{4}
\]

Its output \(a_0\mathbb E[w_kq_k^2]\) is a lower bound for the output of (3), hence for the full network. To justify this second deletion, expand (3) as a polynomial in the initial \(z\). All its coefficients are nonnegative, all entries of \(Q\) are nonnegative, and every centered Gaussian moment is a sum of products of covariance entries (or zero in odd total degree). Thus every omitted term has nonnegative expectation. This avoids an invalid pointwise comparison between signed correlated Gaussian coordinates.

If each \(s_j\ge s>0\), monotonicity of the same polynomial coefficients also bounds (4) below by its constant-forcing version with \(s_j=s\). Define

\[
u_j=\sqrt2\,w_j,\qquad t=\sqrt2\,a_0s.
\]

The constant-forcing scalar recursion becomes

\[
u_{j+1}=u_j+tq_j^2,\qquad
q_{j+1}=q_j+tu_jq_j,\qquad u_0=0,\quad q_0=G.
\tag{5}
\]

The symbol \(t\) in (5) is a scalar step coefficient, not physical training time.

## Explicit Gaussian-moment growth

For \(k\ge1\), let \(d_{u,k}\) and \(d_{q,k}\) be the polynomial degrees in \(G\) in (5). Directly, \(d_{u,1}=2\), \(d_{q,1}=1\). The recursion and positivity give

\[
d_{u,k}=\frac{2^{k+1}-2(-1)^k}{3},\qquad
d_{q,k}=\frac{2^{k+1}+(-1)^k}{3}.
\tag{6}
\]

To verify the induction, the next degrees are
\(\max(d_{u,k},2d_{q,k})\) and
\(\max(d_{q,k},d_{u,k}+d_{q,k})\).
For \(k\ge1\), the second equals the sum and the first equals \(2d_{q,k}\), including the tie at \(k=1\). These expressions give (6) at \(k+1\).

The coefficient of the leading monomial of either coordinate is at least \(t^{d-1}\), where \(d\) is that coordinate's degree. This is true at step one. A newly leading quadratic product multiplies two lower bounds and one factor \(t\), producing exactly \(t^{d-1}\); a tie only increases its coefficient. Therefore, with

\[
D_k=d_{u,k}+2d_{q,k}=2^{k+1},
\]

the polynomial \(u_kq_k^2\) contains a monomial of degree \(D_k\) and coefficient at least \(t^{D_k-3}\). All powers in this output are even: \(u_k\) is even in \(G\), and \(q_k\) is odd. Consequently the full network, whenever its prior forcing coefficients satisfy \(s_j\ge s>0\), obeys the exact lower bound

\[
F_k\ \ge\ \frac{a_0}{\sqrt2}
t^{D_k-3}\mathbb E[G^{D_k}].
\tag{7}
\]

Gaussian integration by parts gives
\(\mathbb E G^{2m}=(2m-1)\mathbb E G^{2m-2}\), so

\[
\mathbb E G^{2m}=(2m-1)!!\ge m!\ge(m/e)^m.
\]

The first inequality holds term by term, \(2j-1\ge j\). The second follows from
\(\sum_{j=1}^m\log j\ge\int_1^m\log x\,dx\ge m\log m-m\).
Thus (7) implies

\[
F_k\ \ge\ \frac{a_0}{\sqrt2}\,t^{-3}
\left(t\sqrt{\frac{D_k}{2e}}\right)^{D_k}.
\tag{8}
\]

Every expression is finite at each fixed \(h,k\). The obstruction is growth as the number of Euler steps changes with the step size, not failure of a fixed polynomial Gaussian moment to exist.

## Threshold crossing in vanishing physical time

Fix \(b\in(0,y)\), and define

\[
\tau_b(h)=\inf\{k\ge1:F_k\ge b\},
\qquad
s=2h(y-b),\qquad
t=\frac{2\sqrt2}{3\sqrt3}(y-b)h.
\]

Before \(\tau_b(h)\), all forcing coefficients in (1) satisfy \(s_j\ge s>0\). In particular the preceding comparison applies. For sufficiently small \(h\), set

\[
K(h)=\left\lceil\log_2\frac{4e}{t^2}\right\rceil.
\]

Then \(D_{K(h)}=2^{K(h)+1}\ge8e/t^2\), and the right-hand side of (8) at \(K(h)\) is at least

\[
\frac{a_0}{\sqrt2}\,t^{-3}2^{D_{K(h)}}>b.
\]

If no threshold crossing occurred through step \(K(h)-1\), the lower bound forces a crossing at step \(K(h)\). Hence

\[
\tau_b(h)\le K(h)=O\!\left(\log\frac1h\right),
\qquad h\tau_b(h)\longrightarrow0.
\tag{9}
\]

For each fixed \(k\), the finite-program population recursion is a finite polynomial construction in \(h\) and Gaussian moments, and \(F_k(0)=0\). Therefore \(F_k(h)\to0\) as \(h\to0\). Applying this to each index in a fixed finite set shows \(\tau_b(h)\to\infty\).

The first-step normalization can also be checked directly. For initial second-layer activations \(h_a^{(2)}=z_a^2/\sqrt3\),

\[
\mathbb E[(h_a^{(2)})^2]=1,
\qquad
\mathbb E[h_a^{(2)}h_b^{(2)}]=\frac{11}{27}\quad(a\ne b).
\]

The off-diagonal identity is
\(\mathbb E[z_a^2z_b^2]/3=(1+2Q_{ab}^2)/3\).
Hence \(\mathbb E H^2=49/81\), and

\[
F_1=2hy\,\mathbb E H^2=\frac{98}{81}hy,
\]

consistent with fixed-index predictions tending to zero.

For any piecewise constant or continuous interpolation that agrees with the Euler values at grid points, (9) gives times tending to zero at which the prediction is at least \(b\), while its initial prediction is zero. Equicontinuity at zero is impossible. Locally uniform convergence to a continuous zero-initialized curve is also impossible, since such convergence would force these values to tend to zero.

## What is and is not falsified

The proposed half-loss target on this dataset is

\[
\mathcal L_k=(F_k-y)^2\le\tfrac12y^2,
\]

equivalently

\[
y(1-1/\sqrt2)\le F_k\le y(1+1/\sqrt2).
\tag{10}
\]

Taking \(b=y(1-1/\sqrt2)\) in (9) proves the following exact dichotomy: by physical time \(O(h\log(1/h))\), either a half-loss step has occurred, or the first crossing of the lower endpoint in (10) overshoots its upper endpoint. The latter event alone does not rule out a later return to (10).

The obstruction therefore falsifies a route that requires a continuous compact-time Euler limit from the zero initial prediction. It does not falsify the existence of a successful discrete iterate for every sufficiently small step. In particular, none of these replacements would answer the assignment:

- exhibiting an overshoot at one step;
- proving lack of equicontinuity or failure of a continuous-time limit;
- finding a bad finite-width realization or basin;
- showing failure only for one fixed, nonvanishing step size;
- showing large polynomial coefficients or moments without controlling subsequent output cancellation.

A genuine contradiction to the requested theorem would require one admissible fixed dataset for which

\[
\forall h_*>0\;\forall T<\infty\;\exists h\in(0,h_*]
\quad
\forall k\in\{1,\ldots,\lfloor T/h\rfloor\}:
\mathcal L_k>\tfrac12\mathcal L_0.
\tag{11}
\]

The missing bridge is a proved escape mechanism after overshoot, together with sufficiently fine step sizes whose first crossing skips (10). Once \(F_k>y\), the coefficient \(s_k\) is negative. The positive-coefficient comparisons above then stop applying. Large high-degree terms are not a substitute for a bound on cancellation among signed terms in the later population output. No such bound is proved here.

## Checks and remaining obligation

The argument was checked algebraically against the loss factor, parameter mobilities, first-step population kernel, the degree recursion at steps one and two, Gaussian parity, and the precise width-first/fixed-program limit. The comparison uses expectation of signed polynomials, not a false samplewise positivity assertion. The statement concerns only orthogonal inputs and equal positive labels; that dataset is sufficient for the stated obstruction and satisfies the problem's nonparallel assumptions.

This route has no simulation evidence and no independent proof check yet. Its defensible result is (9) and the resulting non-equicontinuity. The all-fine-step fitting claim is unresolved by this route. The single decisive remaining obligation is (11), most plausibly through a quantitative signed-moment escape invariant after the first overshoot. Until that invariant and the skipped-band step-size sequence are proved, the proposed theorem must not be called false on the basis of Gaussian tails alone.
