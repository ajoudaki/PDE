# Relative error against an independent dense initialization

Status: complete same-study argument, checked by its author; not promoted.
This note proves a positive-time independent-run separation by elementary
one-dimensional density estimates. It uses no central limit theorem and
does not claim the paper's sharper fluctuation scale.

Scientific inputs are the canonical model and the complete same-study notes
[SUPERFLAT_DYNAMICS.md](SUPERFLAT_DYNAMICS.md),
[TRANSFORMED_COORDINATES.md](TRANSFORMED_COORDINATES.md), and
[TAYLOR_EXTENSION.md](TAYLOR_EXTENSION.md). The first supplies dense fitting
and boundedness; the second supplies a uniform complex-time disk; the third
supplies the autonomous initialized approximation and its storage count.
The argument below does not use other studies, experiments, or future-trained
coefficients.

## Statement and normalizations

Fix an integer $m\ge1$, mutually orthogonal normalized training inputs
$v_a=x_a/\sqrt d$, and a label vector $y\in\mathbb R^m$ with $y\ne0$.
Both dense networks have width $n$, the normalized superflat first activation

\[
 \phi_1(z)=c\int_0^z e^{-e^{u^4}}\,du,\qquad
 c=\left(\int_0^\infty e^{-e^{u^4}}\,du\right)^{-1},
\]

and $\phi_2(z)=z(1+z^2)^{-1/4}$. They use loss
$m^{-1}\sum_a(f_a-y_a)^2$, block mobilities $(n,1,n)$, independent Gaussian
first and middle weights with variances $1$ and $1/n$, and exactly zero
initial readout. The two complete initializations are independent.

Write $f_n,\widetilde f_n$ for their predictions and let $\mathcal X$ be a
fixed finite panel containing all training inputs. For predictions on this
panel define

\[
 \|f-g\|_{\mathcal X}
 =\sup_{t\in[0,\infty]}\max_{x\in\mathcal X}|f(t,x)-g(t,x)|.
\]

All constants below can depend on $m,y$, the fixed inputs and activations,
but not on $n$. There are $c_y,C_y>0$ such that, for all sufficiently large
individual widths,

\[
 \mathbb P\left\{
  \|f_n-\widetilde f_n\|_{\mathcal X}
      \ge \frac{n^{-6}}{2\|y\|_1}
             \right\}\ge1-\frac{C_y}{n}.
\tag{1}
\]

The witness time is the deterministic positive time $t_n=n^{-4}$. On the
same event the dense trajectories exist globally and fit. No separation at
the fitted endpoint is asserted.

The Taylor construction, with its fixed accuracy exponent increased, has a
coupled autonomous initialized predictor $F_n$ satisfying

\[
 \|F_n-f_n\|_{\mathcal X}\le n^{-8}
\tag{2}
\]

on its dense good event and, for passive inputs, its additional Gaussian
maximum event. Its total retained coordinate count is

\[
 \begin{cases}
 C m^2n^{3/2}[\log(en)]^2+C md,
       &\mathcal X\text{ consists of the training inputs},\\
 C(m+p)^2n^{3/2}[\log(en)]^5+C(m+p)d,
       &\mathcal X\text{ also contains }p\text{ fixed passive inputs}.
 \end{cases}
\tag{3}
\]

Fixed coefficients, metrics, selected mixers, initial offsets, data, labels,
clocks and working coordinates are included in these counts, as in the
Taylor note. In particular both counts are $o(n^2)$ for a fixed panel.

Combining (1)--(2), for all sufficiently large widths,

\[
 \mathbb P\left\{
 \frac{\|F_n-f_n\|_{\mathcal X}}
      {\|f_n-\widetilde f_n\|_{\mathcal X}}
 \le 2\|y\|_1n^{-2}\right\}\ge1-\frac{C_y}{n}.
\tag{4}
\]

Failures of existence, fitted limits, or a positive denominator are counted
as failures of this event. Thus the relative error tends to zero in
probability. The conclusion remains a fixed-panel result.

## A bounded density for one Gaussian row projection

Put $q_0=\mathbb E\phi_1(G)^2\in(0,1)$, where $G$ is standard normal.
Let $C$ be any $m$ by $m$ covariance matrix obeying

\[
 c_- I_m\preceq C\preceq c_+ I_m,\qquad
 c_-=q_0/2,\quad c_+=3q_0/2.
\tag{5}
\]

For $Z\sim N(0,C)$ define the scalar

\[
 T=\sum_{b=1}^m y_b\phi_2(Z_b).
\]

There is a density $p_{T,C}$ with a uniform bound
$\|p_{T,C}\|_\infty\le L_y$, where $L_y<\infty$ is independent of $C$ in
(5). Here is a direct proof, including control of the conditioning mean.

Choose an index $a$ with $y_a\ne0$. Conditional on $Z_{-a}$, the remaining
coordinate is Gaussian with mean $\mu$ and variance $\sigma^2$. The Schur
complement formula gives

\[
 \sigma^2=\frac1{(C^{-1})_{aa}}\in[c_-,c_+],\qquad
 \mathbb E\mu^2=C_{aa}-\sigma^2\le c_+.
\tag{6}
\]

For $m=1$, interpret the conditioning as empty, $\mu=0$, and
$\sigma^2=C_{11}$. The function $\phi_2$ is strictly increasing, maps
$\mathbb R$ onto $\mathbb R$, and

\[
 \frac1{\phi_2'(z)}
 =\frac{(1+z^2)^{5/4}}{1+z^2/2}
 \le2(1+z^2)^{1/4}
 \le2(1+|z|^{1/2}).
\tag{7}
\]

For fixed $Z_{-a}$, the change of variable
$t=y_a\phi_2(z)+\sum_{b\ne a}y_b\phi_2(Z_b)$ therefore gives a conditional
density, and at its corresponding inverse point $z$ it is at most

\[
 \frac{2}{|y_a|\sqrt{2\pi c_-}}\,
 (1+|z|^{1/2})e^{-(z-\mu)^2/(2c_+)}.
\tag{8}
\]

Use $|z|^{1/2}\le|\mu|^{1/2}+|z-\mu|^{1/2}$. The elementary maximum

\[
 \sup_{u\ge0}u^{1/2}e^{-u^2/(2c_+)}
 =(c_+/2)^{1/4}e^{-1/4}
\]

then bounds (8), uniformly in $t$, by

\[
 \frac{2}{|y_a|\sqrt{2\pi c_-}}
 \left(1+|\mu|^{1/2}+(c_+/2)^{1/4}e^{-1/4}\right).
\]

Averaging conditional densities is justified by Tonelli's theorem.
Furthermore $\mathbb E|\mu|^{1/2}\le(\mathbb E\mu^2)^{1/4}\le c_+^{1/4}$.
Thus one explicit admissible constant is

\[
 L_y=\frac{2}{|y_a|\sqrt{2\pi c_-}}
       \left(1+c_+^{1/4}+(c_+/2)^{1/4}e^{-1/4}\right).
\tag{9}
\]

No bound on the realized conditioning value $Z_{-a}$ was imposed.

For $V=T^2$, the change of variables at the two square roots gives, for
$v>0$,

\[
 p_{V,C}(v)=
 \frac{p_{T,C}(\sqrt v)+p_{T,C}(-\sqrt v)}{2\sqrt v}
 \le\frac{L_y}{\sqrt v}.
\tag{10}
\]

There is no atom at zero because $T$ has a density. For two independent
copies with the same covariance, their convolution consequently satisfies

\[
 p_{V_1+V_2,C}(s)
 \le L_y^2\int_0^s\frac{dv}{\sqrt{v(s-v)}}
 =\pi L_y^2,\qquad s>0.
\tag{11}
\]

The integral follows by $v=s\sin^2 u$. The density is zero on $s<0$;
its value at zero does not affect its essential supremum. Convolution with
any additional probability distribution does not increase the density's
essential supremum. Therefore every sum of $n\ge2$ independent copies has
density bounded by $\pi L_y^2$.

## Initial slope and anti-concentration

Let $A(0)\in\mathbb R^{n\times m}$ be the first-layer coordinates in the
orthogonal training directions and let $U(0)=\phi_1(A(0))$.
Orthogonality and Gaussian initialization imply that the entries of $A(0)$
are independent standard normals. Define

\[
 C_n=U(0)^\top U(0)/n,\qquad
 \mathcal C_n=\{c_-I_m\preceq C_n\preceq c_+I_m\}.
\]

Here a simple second-moment bound suffices; exponential concentration is
not needed. Each covariance entry is an average of $n$ independent variables
of absolute value at most one, with expectation $q_0\mathbf1_{a=b}$.
Chebyshev's inequality with tolerance $q_0/(2m)$ and a union bound give

\[
 \mathbb P(\mathcal C_n^c)
 \le\frac{4m^4}{nq_0^2}.
\tag{12}
\]

Indeed an entrywise error at most $q_0/(2m)$ implies operator error at
most $q_0/2$. The stronger exponential bound in the fitting note is
compatible with (12), but is unnecessary here.

Conditional on $A(0)$, the rows $Z_i(0)=(W(0)U(0))_{i:}$ are independent
Gaussian vectors with covariance $C_n$. The initial readout is zero, so
$\dot A(0)=0$ and $\dot W(0)=0$, while

\[
 \dot w(0)=\frac2m H(0)y,\qquad
 \dot f_n(0)=\frac2{mn}H(0)^\top H(0)y.
\]

Thus the scalar projected initial slope is exactly

\[
 S_n=y^\top\dot f_n(0)
 =\frac2{mn}\sum_{i=1}^n
       \left(\sum_{a=1}^m y_a\phi_2(Z_{ia}(0))\right)^2.
\tag{13}
\]

On $\mathcal C_n$, (11) and scaling of a density show that the conditional
density of $S_n$ is bounded by

\[
 \frac{mn}{2}\pi L_y^2.
\tag{14}
\]

Let $\widetilde S_n=y^\top\dot{\widetilde f}_n(0)$ be the independent
run's slope. Condition on $A(0)$ and the **complete independent-run
initialization**, so that $\widetilde S_n$ is fixed while the first run's
middle-matrix rows remain independent Gaussians. For every $\varepsilon>0$,
(14) gives

\[
 \mathbb P\{|S_n-\widetilde S_n|\le\varepsilon,\ \mathcal C_n\}
 \le m\pi L_y^2n\varepsilon.
\tag{15}
\]

Combining (12) and (15) and choosing $\varepsilon=n^{-2}$ gives

\[
 \mathbb P\{|S_n-\widetilde S_n|\le n^{-2}\}
 \le\frac{4m^4/q_0^2+m\pi L_y^2}{n}.
\tag{16}
\]

Crucially, no conditioning on the fitting good event is used in (15).
That event depends on the middle weights and would destroy the rowwise
conditional independence. Its failure probability is added afterward.

## From slope separation to a positive-time separation

Let $\mathcal E_n,\widetilde{\mathcal E}_n$ be the two dense good events
from SUPERFLAT_DYNAMICS.md. For fixed labels their joint failure probability
is at most $C_y e^{-c_y n}$. These events supply uniform operator/readout-RMS
bounds, finite residual activity, and exponential residual decay.

The transformed-coordinate source construction gives, on each such event,
a holomorphic dense trajectory on a complex-time disk

\[
 |z|<r_n,\qquad r_n=c_*n^{-1/2},
\tag{17}
\]

about time zero, with constants uniform in width. Its scalar training
outputs obey a bound

\[
 \max_a|f_{n,a}(z)|\le F_*,\qquad |z|<r_n,
\tag{18}
\]

where $F_*<\infty$ is independent of width. To check the normalization in
(18), the source construction stays inside a complex parameter ball of
radius $b_*/\sqrt n$ in its scaled norm. The transformed first features
have bounded coordinate values. The complex middle operator and readout RMS
remain bounded; hence $\|Z_a\|_2/\sqrt n$ is bounded. The second activation
has bounded derivative on its fixed complex strip and at most linear
growth there, so $\|H_a\|_2/\sqrt n$ is bounded too. Therefore

\[
 |f_{n,a}(z)|
 =|w(z)^\top H_a(z)|/n
 \le\big(\|w(z)\|_2/\sqrt n\big)
     \big(\|H_a(z)\|_2/\sqrt n\big)\le F_*.
\]

The potentially $C\sqrt n$ coordinate bound for individual source vectors
does **not** become the bound for the normalized output. The same
$c_*,F_*$ can be used for the second run on its good event.

For $0\le t\le r_n/4$, apply Cauchy's derivative formula on a circle of
radius $r_n/2$ about $t$, which lies strictly inside (17). It yields

\[
 |f_{n,a}''(t)|\le\frac{8F_*}{r_n^2}\le C_y n.
\tag{19}
\]

Define $g_n(t)=y^\top(f_n(t)-\widetilde f_n(t))$. Then
$g_n(0)=0$, $g_n'(0)=S_n-\widetilde S_n$, and (19) for the two runs gives

\[
 \sup_{0\le t\le r_n/4}|g_n''(t)|\le C_y n.
\tag{20}
\]

Take the predetermined time $t_n=n^{-4}$. For sufficiently large $n$ it
is within $[0,r_n/4]$. Taylor's formula with its integral remainder gives

\[
 |g_n(t_n)-t_ng_n'(0)|
 \le\frac{C_y}{2}nt_n^2
 =\frac{C_y}{2}n^{-7}.
\tag{21}
\]

On the complement of the small-ball event in (16), the linear term has
absolute value at least $n^{-6}$. Increasing the fixed width threshold
so that the right side of (21) is at most $n^{-6}/2$, we obtain

\[
 |g_n(t_n)|\ge\frac12n^{-6}.
\]

Since
$|y^\top(f_n-\widetilde f_n)|\le
\|y\|_1\max_a|f_{n,a}-\widetilde f_{n,a}|$,
this proves the separation in (1). Its total failure probability is at
most the right side of (16) plus $C_ye^{-c_yn}$, which is $C_y/n$ after
enlarging the constant.

## Increasing Taylor accuracy without changing storage powers

The displayed theorem in TAYLOR_EXTENSION.md uses accuracy $n^{-1}$,
but its construction proves every fixed inverse polynomial target.
This is a direct change of its prescribed precision and switching time,
not an additional dynamical assertion.

For any fixed $\beta>0$, choose its late-time exponent $D>\beta+2$ and
$T=D\log(en)/\lambda$, where $\lambda$ is the dense exponential residual
rate. Increase the constant in the source tolerance choice to arrange

\[
 \eta\exp\{C(T+1+n^{1/4})\}\le n^{-D}.
\]

The finite-time comparison and terminal transition then cost at most
$C n^{-D}$, and the dense tail is at most $C e^{-\lambda T}\le Cn^{-D}$.
For sufficiently large width their sum is at most $n^{-\beta}$.
Changing fixed $D$ changes constants but keeps

\[
 \log(1/\eta)=O(n^{1/4}+\log(en)).
\]

The same panel count and Taylor degree therefore give
$q=O(m n^{3/4}\log(en))$ for training observations and
$q=O((m+p)n^{3/4}[\log(en)]^{5/2})$ for a fixed passive panel.
Squaring these source dimensions gives exactly the storage powers in (3).
Taking $\beta=8$ proves (2). The model is still initialized only from the
first dense run's initialization and the fixed data; the accuracy target
does not supply any future dense observations.

The extra passive Gaussian maximum event in that construction has failure
at most
$2(m+p)n\exp[-3\log(en)]=O(n^{-2})$. Adding this to the two dense failures
and (16) preserves the $O(n^{-1})$ failure bound. On the resulting event,
division of (2) by (1) gives (4).

## Scope, checks, and dependencies

This is an independent-initialization comparison at equal width, on the
same data and with the same fixed nonzero labels. The numerator's
approximation is coupled to the first dense initialization; the denominator
uses a genuinely independent second initialization. All constructed
coefficients come from allowed initial data through the Taylor compiler.
The separation witness uses only the training panel, so it applies to any
larger declared finite panel. It is not an endpoint fluctuation theorem and
does not upgrade finite-panel approximation to whole-sphere approximation.

The exponent $6$ is deliberately weak. It is sufficient because the Taylor
construction admits an arbitrarily chosen fixed inverse polynomial error
without changing the $n^{3/2}$ storage power. No optimal dense-fluctuation
rate, Gaussian limit, or uniformity as labels vary with width is claimed.
For $y=0$ both dense runs are stationary zero predictors, so the ratio is
undefined; the nonzero-label hypothesis is necessary.

Author checks covered the conditional Gaussian variance, conditional-mean
integration, square-transform density, two-term convolution, average scaling,
the factor $2/(mn)$ in the initial slope, conditioning order, normalized
holomorphic output bound, Cauchy radius, Taylor remainder, fitted endpoints,
and all retained-count exponents. No experiment was run. This is a
same-study internal derivation, not a fresh isolated promotion review.

Source hashes at reading:

* SUPERFLAT_DYNAMICS.md:
  759321f00c195dadd883a0d4144ba3c8e9d4865d48b9e843f4d4accd2ba083ad.
* TRANSFORMED_COORDINATES.md:
  1ca7d99c7af8682ad399b267113fdecef9ab1f4baa83a0e5472c66d10ae3c0d6.
* TAYLOR_EXTENSION.md:
  1d430b0eec5587a672f0206bfb25bffde3af4e3785884f3a6a1d840e1728b5e4.
