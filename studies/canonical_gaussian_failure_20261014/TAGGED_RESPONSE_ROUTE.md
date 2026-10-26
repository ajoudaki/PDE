# Response-aware tagged top neurons on a fixed time interval

Scientific inputs are the assigned canonical model, §§8.1–8.7 of
EVEN_MINIMUM_CAPTURE.md, and the complete FINITE_TIME_CAVITY_AUDIT.md.
The nonlinear remainder calculation also received a fresh prompt-only
scoped algebraic check. No experiment or other scientific source is used.

The result below retains both training of each tagged top row and its
first-layer return through the entire linearized cavity bulk. It is a
finite-time theorem for any predetermined fixed number of tags. Constants
in the approximation may depend on that number. There is no
infinite-time conclusion.

## 1. Setup and statement

Take \(X=I_3\), \(\kappa=2/3\), fixed labels \(y\), and
\(Y=\|y\|\). Let \(g=\phi_1,h=\phi_2\) and assume that both
functions and all their derivatives through order three are bounded on
the real axis. On each valid initial first-layer sector define
\[
 q_{ja}=\int^{A_{ja}}\frac{du}{g'(u)},\qquad
 U_{ja}=F_{ja}(q_{ja}).
\]
Integration origins are fixed separately on the sectors. Their functions
satisfy
\[
 F_{ja}'=g'(A_{ja})^2,\qquad
 F_{ja}''=2g'(A_{ja})^2g''(A_{ja}),
\]
\[
 F_{ja}'''=4g'(A_{ja})^2g''(A_{ja})^2+
                         2g'(A_{ja})^3g'''(A_{ja}).
\tag{1.1}
\]
Hence these functions and their first three derivatives have uniform
bounds, irrespective of the sector or initial coordinate. For nonconstant
analytic \(g\), critical points are discrete and Gaussian initialization
avoids them almost surely. Their coordinate hyperplanes are invariant
when \(X=I_3\), so the change of coordinates remains valid at finite
times. More generally, validity of these sectors is an explicit
assumption of the statement.

Fix an integer \(s\ge1\), independently of \(n\), and delete
predetermined top neurons \(1,\ldots,s\). The cavity retains all \(n\)
first neurons and \(n-s\) top neurons, with the same denominator \(n\).
Use bars for its solution and write
\[
 \bar U=F(\bar q),\quad \bar Z=\bar W\bar U,\quad
 \bar H=h(\bar Z),\quad \bar r=\bar H^\top\bar w/n-y.
\]
Condition on its complete initial data, with
\(\|\bar W(0)\|_{\rm op}\le M_0\) and \(\bar w(0)=0\).
The missing initial rows, written as columns, are independent
\[
 v_{i0}=W_i(0)^\top\sim N(0,I_n/n),\qquad 1\le i\le s,
\tag{1.2}
\]
and all inserted heads start at zero. Conditional independence in (1.2)
is exact: the cavity uses none of these rows.

In scaled Euclidean coordinates for the retained bulk, let
\[
 x=(q,V,w_{\rm b}),\qquad V=\sqrt n\,W_{\rm b}.
\]
Let \(\mathcal V_n(x)\) be its deleted-neuron vector field,
\(J(t)=D\mathcal V_n(\bar x(t))\), and
\[
 \partial_t\mathcal P(t,u)=J(t)\mathcal P(t,u),\qquad
 \mathcal P(u,u)=I.
\tag{1.3}
\]
The block \(\mathcal P_{qq}^{ab}(t,u)\) maps an initial
perturbation of column \(b\) of \(q\) to column \(a\).
Define
\[
 D_a(t)=\operatorname{diag}
       \bigl(F_{1a}'(\bar q_{1a}(t)),\ldots,
                         F_{na}'(\bar q_{na}(t))\bigr),
\]
\[
 Q_{ab}(t,u)=\frac{\bar U_a(t)^\top\bar U_b(u)}n,\qquad
 \chi_{ab}(t,u)=\frac1n\operatorname{tr}
                  [D_a(t)\mathcal P_{qq}^{ab}(t,u)].
\tag{1.4}
\]
These kernels depend only on the cavity. The forcing processes
\[
 b_{ia}(t)=v_{i0}^\top\bar U_a(t)
\tag{1.5}
\]
are conditionally independent, identically distributed centered Gaussian
processes, with covariance \(Q_{ab}(t,u)\).

For each \(i\), define the response-aware probe by
\[
 \widehat z_{ia}(t)=b_{ia}(t)
 -\kappa\sum_{b=1}^3\int_0^t
    [Q_{ab}(t,u)+\chi_{ab}(t,u)]\,
    \widehat w_i(u)h'(\widehat z_{ib}(u))\bar r_b(u)\,du,
\]
\[
 \widehat w_i(t)=-\kappa\int_0^t
                         h(\widehat z_i(u))\cdot\bar r(u)\,du.
\tag{1.6}
\]

**Finite-time theorem.** Fix \(T<\infty\), \(s<\infty\), and
\(p>0\). There are constants \(C_{T,s,p},c>0,n_0\), depending
only on these fixed quantities, \(M_0,Y\), and the bounds on the
activations and their derivatives, such that, conditional on every
cavity initialization just specified, for \(n\ge n_0\),
\[
 \mathbb P\left\{
 \max_{i\le s}\sup_{t\le T}
   \bigl(\|z_i(t)-\widehat z_i(t)\|
                  +|w_i(t)-\widehat w_i(t)|\bigr)
 \le C_{T,s,p}\sqrt{\frac{\log(n+2)}n}\right\}
 \ge1-C_{T,s,p}n^{-p}-2s e^{-cn}.
\tag{1.7}
\]
Here \(z_i,w_i\) belong to the actual full canonical flow with the
same complete initialization. Conditional on the cavity, the probes
in (1.6) are iid; the actual tagged neurons are approximated jointly.
The \(Q,\chi\) bounds needed to solve (1.6) depend on \(T,M_0,Y\)
and the activations, and can be chosen independently of the fixed
number \(s\), since the cavity always has at most \(n\) heads.

The approximation constants do not depend on initial \(q\)-norms,
maximum initial preactivations, or width. Boundedness of the
activations is used substantially; this theorem is not stated for
general unbounded activations.

## 2. Exact forcing decomposition and coarse comparison

The full and cavity losses dissipate, so their residuals have norm at
most \(Y\). Since \(h\) is bounded, every head satisfies
\(|w_\ell(t)|\le C_T\). The rank-three formula for \(\dot W\)
then gives a finite-time operator norm bound. On
\[
 \max_{i\le s}\|v_{i0}\|\le2,
\tag{2.1}
\]
the initial full operator norm is at most \(M_0+2\sqrt s\), so
both trajectories have operator norms at most \(C_{T,s}\).
The probability of violating (2.1) is at most \(s e^{-cn}\).

For a tagged row put \(v_i(t)=W_i(t)^\top\) and
\[
 \alpha_{ia}(t)=w_i(t)h'(z_{ia}(t))r_a(t).
\]
Its exact row equation is
\[
 \dot v_i=-\frac\kappa n U\alpha_i.
\tag{2.2}
\]
Consequently \(\|\alpha_i\|\le C_T\),
\(\sup_{t\le T}\|v_i(t)-v_{i0}\|\le C_T/\sqrt n\), and
the maximum entrywise row displacement is at most \(C_T/n\).

Let \(E_a\) insert a vector of \(\mathbb R^n\) into column \(a\)
of the \(q\)-block of \(x\), leaving other coordinates zero.
The actual retained bulk obeys the exact equation
\[
 \dot x=\mathcal V_n(x)
 -\kappa\sum_{i=1}^s\sum_{a=1}^3
                       E_av_{i0}\alpha_{ia}(t)+\eta_n(t),
 \qquad
 \sup_{t\le T}\|\eta_n(t)\|\le C_{T,s}/\sqrt n.
\tag{2.3}
\]
Replacing \(v_i(t)\) by \(v_{i0}\) costs \(C_{T,s}/\sqrt n\)
in the first-layer equation. The omitted tagged outputs change the
residual by \(O_T(s/n)\); multiplying this by the bulk factors of
order at most \(\sqrt n\) gives the other
\(O_{T,s}(n^{-1/2})\) forcing terms in scaled coordinates.

On the bounded sets above, the bulk vector field is Lipschitz in
\((q,\sqrt n W_{\rm b},w_{\rm b})\) with a width-independent
constant. This follows from the assigned cavity estimate or the product
estimates in §4 below. Intermediate states on the connecting segment
also have bounded heads, matrix operator norm, and residual. Therefore
\[
 \|J(t)\|_{\rm op}\le C_T,\qquad
 \sup_{t\le T}\|\Delta x(t)\|\le C_{T,s},\qquad
 \sup_{t\le T}\|r(t)-\bar r(t)\|\le C_{T,s}/\sqrt n,
\tag{2.4}
\]
where \(\Delta x=x-\bar x\). The \(J\) bound uses only the
cavity and can be chosen independently of \(s\).
The bound on \(\Delta x\) follows by Gronwall from (2.3).
The residual estimate uses the output normalization \(1/n\).
Order-one bulk displacement is not yet a small Taylor parameter.

## 3. Linear response is coordinatewise small, uniformly over its adaptive control

Use the *same actual controls* \(\alpha_i\) as in (2.3) to define
\[
 x_{\rm lin}(t)=
 -\kappa\sum_{i=1}^s\sum_{a=1}^3
   \int_0^t\mathcal P(t,u)E_av_{i0}\alpha_{ia}(u)\,du.
\tag{3.1}
\]
These controls may depend on all tagged Gaussian rows. We never
condition on them or declare \(x_{\rm lin}\) Gaussian.

For a scaled bulk perturbation
\(\zeta=(\zeta_q,\zeta_V,\zeta_w)\), its linearized
preactivation perturbation is
\[
 \mathcal Z_t\zeta
 =\bar W(t)[F'(\bar q(t))\odot\zeta_q]
                +\frac{\zeta_V}{\sqrt n}\bar U(t).
\tag{3.2}
\]
Let \(\mathcal L(t)\zeta\) concatenate
\(\zeta_q,\zeta_w,\mathcal Z_t\zeta\), giving at most \(7n\)
scalar observations. The needed estimates are
\[
 \|\mathcal L(t)\|_{\rm op}\le C_T,\qquad
 \|\dot{\mathcal L}(t)\|_{\rm op}\le C_T\sqrt n,
\]
\[
 \|\mathcal P(t,u)\|_{\rm op}\le C_T,\qquad
 \|\partial_t\mathcal P(t,u)\|_{\rm op}
   +\|\partial_u\mathcal P(t,u)\|_{\rm op}\le C_T.
\tag{3.3}
\]
The modulus in the second bound is polynomial in width, not uniform.
This is sufficient for the discretization below.

Indeed the cavity equations give
\[
 \|\dot{\bar q}\|_F\le C_T\sqrt n,\quad
 \|\dot{\bar U}\|_F\le C_T\sqrt n,\quad
 \|\dot{\bar W}\|_{\rm op}\le C_T.
\]
Bounded \(F''\) implies
\(\|\partial_tF'(\bar q)\|_\infty\le C_T\sqrt n\).
Differentiating (3.2) now proves (3.3); no maximum preactivation
appears. Propagator derivatives use only the bound on \(J\), with
\(\partial_u\mathcal P=-\mathcal P J(u)\). The propagator can
be extended to the entire time square by the fundamental-matrix formula.

Conditional on the cavity, each scalar kernel
\[
 \mathcal L_\ell(t)\mathcal P(t,u)E_av_{i0}
\tag{3.4}
\]
is centered Gaussian of variance at most \(C_T^2/n\). Its
coefficient vector has norm at most \(C_T\) and time-pair Lipschitz
constant at most \(C_T\sqrt n\).
Take a time mesh of spacing at most \(n^{-2}\). There are
\(O_T(n^2)\) grid points and \(O_{T,s}(n^5)\) combinations
of a time pair, an observation, a sample, and a tag.
Gaussian tails and a union bound show that all grid values have
magnitude at most
\[
 C_{T,s,p}\rho_n,\qquad
 \rho_n=\sqrt{\frac{\log(n+2)}n},
\tag{3.5}
\]
with conditional failure probability at most \(C_{T,s,p}n^{-p}\).
For example, choose the squared threshold constant larger than
\(2C_T^2(p+6)\), increasing fixed prefactors as necessary.
On (2.1), interpolation costs at most
\(C_T\sqrt n\,n^{-2}=C_Tn^{-3/2}\). Hence the same bound
holds over the entire time square.

On this single Gaussian event, integration of absolute kernel values
in (3.1) proves
\[
 \sup_{t\le T}\|\mathcal L(t)x_{\rm lin}(t)\|_\infty
          \le C_{T,s,p}\rho_n
\tag{3.6}
\]
for every collection of bounded measurable controls
\(\sup_t\|\alpha_i(t)\|\le C_T\).
Also \(\sup_t\|x_{\rm lin}(t)\|\le C_{T,s}\).
The event is established before any adaptive controls are inserted.

## 4. The nonlinear remainder closes at the same scale

For this section write
\[
 D=\|\Delta x\|\le C_{T,s},\quad
 p_q=\|\Delta q\|_\infty,\quad
 p_Z=\|\Delta Z_{\rm b}\|_\infty,\quad
 p_w=\|\Delta w_{\rm b}\|_\infty.
\]
Infinity norms are maximum entry norms. Unmarked matrix norms in the
intermediate estimates are Frobenius. Put
\[
 L_U=F'(\bar q)\odot\Delta q,\qquad
 L_Z=\mathcal Z_t\Delta x.
\]
Since \(\Delta W=\Delta V/\sqrt n\),
\[
 \|\Delta U\|\le CD,\quad
 \|\Delta U-L_U\|\le CDp_q,\quad
 \|\Delta Z_{\rm b}\|\le CD,
\]
\[
 \|\Delta Z_{\rm b}-L_Z\|
 \le CD(p_q+D/\sqrt n).
\tag{4.1}
\]
The last identity follows by expanding
\(\bar W(\Delta U-L_U)+\Delta W\Delta U\).
Constants in this section may depend on \(T,s\).

For \(R_H=\Delta H-h'(\bar Z)\odot L_Z\), bounded
second derivatives give
\[
 \|R_H\|\le CD(p_q+p_Z+D/\sqrt n).
\]
The retained-bulk residual and its linearization remainder satisfy
\[
 \|\Delta r_{\rm b}\|\le CD/\sqrt n,\qquad
 \|R_r\|\le\frac{CD}{\sqrt n}(p_q+p_Z+D/\sqrt n).
\tag{4.2}
\]
Indeed
\(R_r=n^{-1}R_H^\top\bar w+
 n^{-1}\Delta H^\top\Delta w_{\rm b}\), with
\(\|\bar w\|\le C\sqrt n\).

Set
\(\mathcal B=\operatorname{diag}(w_{\rm b})h'(Z_{\rm b})
                   \operatorname{diag}(r_{\rm b})\).
Product expansion, using bounded \(h'''\), gives
\[
 \|\bar{\mathcal B}\|\le C\sqrt n,\quad
 \|\Delta\mathcal B\|\le CD,\quad
 \|R_{\mathcal B}\|
 \le CD(p_q+p_Z+p_w+D/\sqrt n).
\tag{4.3}
\]
The apparently large factor multiplying \(R_r\) is only
\(\sqrt n\), canceled by (4.2).
The three field remainders are exactly
\[
 R_q=-\kappa(\bar W^\top R_{\mathcal B}
                         +\Delta W^\top\Delta\mathcal B),
\]
\[
 R_V=-\frac\kappa{\sqrt n}
 [R_{\mathcal B}\bar U^\top
  +\bar{\mathcal B}(\Delta U-L_U)^\top
  +\Delta\mathcal B\Delta U^\top],
\]
\[
 R_w=-\kappa(R_H\bar r+\bar H R_r+
                                  \Delta H\Delta r_{\rm b}).
\]
Consequently
\[
 \|\mathcal V_n(\bar x+\Delta x)-\mathcal V_n(\bar x)
                                    -J\Delta x\|
 \le CD(p_q+p_Z+p_w+D/\sqrt n).
\tag{4.4}
\]
The first-variation versions of the same estimates give the uniform
Jacobian bound used above.

Let \(e=\Delta x-x_{\rm lin}\). By (3.6),
\[
 p_q+p_w\le C\rho_n+2\|e\|.
\]
Using the nonlinear \(Z\)-remainder in (4.1), not just its linear
part, gives
\[
 p_Z\le\|\mathcal Z_tx_{\rm lin}\|_\infty
       +\|\mathcal Z_te\|_\infty
       +\|\Delta Z_{\rm b}-L_Z\|
 \le C(\rho_n+\|e\|).
\tag{4.5}
\]
This uses only boundedness of \(D\), not its smallness.
Subtracting the linear response from (2.3), with the same actual
controls, now yields
\[
 \|e(t)\|\le C\int_0^t(\|e(u)\|+\rho_n)\,du.
\]
Gronwall proves
\[
 \sup_{t\le T}\|\Delta x-x_{\rm lin}\|
             \le C_{T,s,p}\rho_n.
\tag{4.6}
\]
The actual perturbations in \(q,w_{\rm b},Z_{\rm b}\) also
have maximum entry norm \(O_{T,s,p}(\rho_n)\).

## 5. Self-response and cross-response kernels

First-layer Taylor expansion and (4.6) imply
\[
 \Delta U_a(t)=D_a(t)(x_{\rm lin})_{q,a}(t)+e_{Ua}(t),
 \qquad \sup_t\|e_{Ua}(t)\|\le C_{T,s,p}\rho_n.
\]
Projecting against a tagged row gives
\[
 v_{i0}^\top\Delta U_a(t)
 =-\kappa\sum_{j=1}^s\sum_{b=1}^3
       \int_0^t M_{ij,ab}(t,u)\alpha_{jb}(u)\,du
                  +O_{T,s,p}(\rho_n),
\]
\[
 M_{ij,ab}(t,u)=
 v_{i0}^\top D_a(t)\mathcal P_{qq}^{ab}(t,u)v_{j0}.
\tag{5.1}
\]
Uniformly over times and indices,
\[
 |M_{ij,ab}(t,u)-\mathbf1_{\{i=j\}}\chi_{ab}(t,u)|
                  \le C_{T,s,p}\rho_n
\tag{5.2}
\]
except on a conditional event of probability
\(C_{T,s,p}n^{-p}+s e^{-cn}\).

To verify this concentration without an external theorem, let
\(A=D_a(t)\mathcal P_{qq}^{ab}(t,u)\). Its operator norm is
at most \(C_T\), its Frobenius norm at most \(C_T\sqrt n\),
and its time-pair Lipschitz constant at most \(C_T\sqrt n\).
The last claim uses
\(\|\dot D_a\|_{\rm op}\le C_T\sqrt n\) and (3.3).
For \(i=j\), replace \(A\) by its symmetric part. If its
eigenvalues are \(\lambda_k\), then
\[
 v_{i0}^\top Av_{i0}-\operatorname{tr}(A)/n
 =n^{-1}\sum_k\lambda_k(\gamma_k^2-1).
\]
The Gaussian square moment generating function and
\(-\log(1-u)-u\le Cu^2\) for \(|u|\le1/2\) give
\[
 \mathbb P\left(
 |v_{i0}^\top Av_{i0}-\operatorname{tr}(A)/n|>a\right)
 \le2\exp[-c_Tn\min(a^2,a)].
\tag{5.3}
\]
For \(i\ne j\), apply the same calculation to the symmetric block
matrix
\(\frac12\begin{pmatrix}0&A\\A^\top&0\end{pmatrix}\)
and the independent Gaussian pair
\((\sqrt n\,v_{i0},\sqrt n\,v_{j0})\). Its trace is zero,
and its operator/Frobenius bounds have the same orders. This proves
the same tail estimate for \(v_{i0}^\top Av_{j0}\).

Apply these estimates at the \(O_T(n^4)\) time pairs of the
\(n^{-2}\) mesh, with the fixed \(9s^2\) index choices.
On (2.1), interpolation costs \(C_Tn^{-3/2}\) for the forms
and for the normalized trace. This proves (5.2).
All coefficient matrices are cavity-measurable and independent of the
tagged Gaussian rows. The controls enter only after this uniform event
is established. Thus their adaptivity does not affect this step.

For fixed \(s\), the cross-response terms vanish, whereas every
self-response has the same deterministic cavity trace kernel \(\chi\).
No estimate uniform in a growing number of tags is claimed.

## 6. Closing the tagged Volterra equations

The exact integration of (2.2) gives
\[
 z_i(t)=U(t)^\top v_{i0}
       -\kappa\int_0^t\frac{U(t)^\top U(u)}n\alpha_i(u)\,du.
\tag{6.1}
\]
The normalized two-time feature kernel differs from the cavity kernel
by at most \(C_{T,s}/\sqrt n\), uniformly in both times. This
uses \(\|\Delta U\|_F=O_{T,s}(1)\) and
\(\|\bar U\|_F=O(\sqrt n)\).
Using (5.1)--(5.2) in (6.1), the fixed number of cross terms
is absorbed into an \(O_{T,s,p}(\rho_n)\) error:
\[
 z_{ia}(t)=b_{ia}(t)
 -\kappa\sum_b\int_0^t
       [Q_{ab}(t,u)+\chi_{ab}(t,u)]\alpha_{ib}(u)\,du
       +e_{zi,a}(t),
\]
\[
 \max_i\sup_t\|e_{zi}(t)\|\le C_{T,s,p}\rho_n.
\tag{6.2}
\]
The kernels have uniform \(O_T(1)\) operator bounds. By (2.4),
replacing \(r\) by \(\bar r\) inside each \(\alpha_i\)
costs \(O_{T,s}(n^{-1/2})\). Likewise the exact head equation is
\[
 w_i(t)=-\kappa\int_0^t h(z_i(u))\cdot\bar r(u)\,du
                          +e_{wi}(t),\qquad
 \max_i\sup_t|e_{wi}(t)|\le C_{T,s}/\sqrt n.
\tag{6.3}
\]

The probe system (1.6) has a unique continuous solution. Bounded \(h\)
bounds \(\widehat w_i\); bounded kernels and \(h'\) then bound
\(\widehat z_i-b_i\). Picard iteration and the resulting bounds
extend the local Volterra solution over the fixed interval. Subtracting
(1.6) from (6.2)--(6.3), bounded \(h',h''\) give
\[
 \|z_i(t)-\widehat z_i(t)\|+|w_i(t)-\widehat w_i(t)|
 \le C_{T,s,p}\rho_n+
 C_T\int_0^t
   (\|z_i-\widehat z_i\|+|w_i-\widehat w_i|)\,du.
\]
Gronwall proves (1.7). The union of the two kernel events and the
Gaussian row-norm exception has the stated failure probability after
increasing constants.

## 7. Interpretation and claim boundary

At equal times,
\[
 \chi_{ab}(t,t)=\mathbf1_{\{a=b\}}\,
           \frac1n\sum_jg'(\bar A_{ja}(t))^2.
\tag{7.1}
\]
This is the direct first-layer return. For unequal times the propagator
also includes the reactions of the retained top rows, their heads,
the first layer, and the bulk residual. The kernel need not be
diagonal, positive, or symmetric at unequal times; no such property
was assumed.

The \(Q\) term comes from training the tagged neuron's own \(W\)-row.
The \(\chi\) term comes from the feature change induced by that neuron.
Dropping the latter can lose an order-one effect despite small
normalized bulk displacement.

For a sufficiently large fixed \(M_0\), canonical Gaussian
initialization makes the cavity initial operator norm bounded with
exponentially high probability. The conditional result therefore
also supplies an unconditional fixed-\(s\), fixed-\(T\)
approximation. The proof does not condition the actual endogenous
full-network tape as if it were independent: it conditions only on
the exactly independent deleted-row cavity.

Finite-time Gaussian support now concerns the forcing of (1.6).
Its covariance remains \(Q\), and \(\chi\) has a uniform
operator bound, so a deterministic forcing perturbation has
dimension-free Volterra stability. Corrective probes must nevertheless
be constructed for this response-aware equation; probes omitting
\(\chi\) are not justified by this theorem.

For every fixed \(s\), the limiting comparison uses \(s\)
conditionally iid probes with common cavity coefficients. Consequently
one may first fix any desired finite number of probes and then let
\(n\to\infty\). Increasing \(s\) afterward requires no
uniform growing-\(s\) approximation estimate. Whether that order
produces a useful correction event still depends on a nonvanishing
probe success probability for the response-aware equation.

No uniform-in-time response bound, corrective-probe construction,
or interpolation theorem for the full network is established here.
