# Necessary residual decay along an indefinitely underfitting Euler trajectory

This is a bounded theoretical continuation of `POSITIVE_ROUTE.md`, whose frozen
SHA-256 is
`005517267f344088a83c756bcdc1c094907ed457206a1e30d9cf19f5ca68104b`.
That file was not changed. No experiments, external scientific sources, other
routes, or other studies were used for this continuation. After the weighted-log
argument was obtained, the supervisor suggested the secant-gradient squeeze
proved below. The argument has been algebraically self-checked but has not
received independent checking.

The conclusion below is a necessary condition for an indefinitely underfitting
trajectory of the actual equal-label population Euler algorithm. It forces
the residual ratio to tend to zero and the full tangent gain to approach the
critical value specified below. It does **not** rule out a
geometric upper bound on the residual, a finite exact hit, or the requested
finite-horizon uniform-step theorem.

## Scope and statement

Use the exact architecture and simultaneous updates of `POSITIVE_ROUTE.md`:
two hidden layers with \(\phi(s)=s^2/\sqrt3\), width normalization
\(f_a=n^{-1}w^\top\phi(W\phi(Ax_a))\), block mobilities \((n,1,n)\),
independent Gaussian initial matrices with entry variances \(1,1/n\), and
zero initial readout. Both labels equal \(y>0\). Fix an admitted correlation
\(c\), and a constant raw Euler step \(h>0\). Width tends to infinity first
at each fixed finite step number.

Write the common population output as \(F_j=f_{1,j}=f_{2,j}\), and the
residual as \(e_j=y-F_j\). The proposition assumes

\[
F_j<y\quad\text{for every finite }j\ge0.
\tag{1}
\]

Thus there is neither an overshoot nor a finite exact hit. As in the frozen
route, application to canonical population Euler uses its deterministic
fixed-finite-step realization: population residuals may be substituted into
the finite-width polynomial updates before taking the width limit of their
moments. This addendum does not discharge the separate identification
obligation stated in `POSITIVE_ROUTE.md`.

Define

\[
\kappa=\frac{1+2c^2}{3},\qquad \mu=1+\kappa,\qquad
\beta_j=\sqrt{\frac{2\mu}{3}}\,h e_j,\qquad D_T=2^{T+1}.
\]

Then for every \(T\ge1\),

\[
\sum_{j=1}^{T-1}2^{-j}\log\frac1{\beta_j}
\ge
\frac23\log\frac{\mu D_T}{2\mathrm e}
+\frac13\log\beta_0
-\frac{4}{3D_T}\log\bigl(2\sqrt{6\mu}\,y\bigr).
\tag{2}
\]

Here \(\mathrm e\) denotes Euler's number; it is distinct from the residual
\(e_j\). In particular,

\[
\liminf_{T\to\infty}\frac1T
\sum_{j=1}^{T-1}2^{-j}\log\frac{y}{e_j}
\ge\frac23\log2>0.
\tag{3}
\]

Consequently no constants \(C>0\), \(\rho\in(0,1)\), and integer \(J\)
can satisfy \(e_j\ge C\rho^j\) for all \(j\ge J\). Moreover,

\[
e_j\longrightarrow0,\qquad
\frac{e_{j+1}}{e_j}\longrightarrow0.
\tag{4}
\]

The full tangent gain must increase to \(1/(2h)\), as defined and proved
below. The weighted-log bound also gives the subsequence requirement

\[
\limsup_{j\to\infty}2^{-j}\log\frac{y}{e_j}
\ge\frac23\log2.
\tag{5}
\]

In particular, for every \(0<\eta<\tfrac23\log2\), infinitely many indices
satisfy
\(e_j\le y\exp[-(\tfrac23\log2-\eta)2^j]\).
This does not assert the same doubly exponential bound at every sufficiently
large index.

## Proof

For equal labels with \(e_j>0\), the full Euler updates add polynomials with
nonnegative coefficients in the independent initial Gaussian coordinates.
Expectation preserves coefficient order because a Gaussian monomial has
nonnegative expectation. The input-sign and orthogonal-reflection symmetry
reduces negative \(c\) to nonnegative \(c\). These are the exact
coefficientwise comparisons proved in the frozen route. They imply
\(0=F_0<F_1<F_2<\cdots<y\); in particular \(0<e_j\le y\).

Deleting first-layer updates gives a lower comparison. Diagonalizing its fixed
first-layer Gram matrix and then deleting its nonnegative antisymmetric mode
gives the one-mode recurrence

\[
p_{j+1}=p_j+\beta_j z_j^2,\qquad
z_{j+1}=z_j(1+\beta_jp_j),\qquad
p_0=0,\quad z_0\sim N(0,\mu),
\tag{6}
\]

and the full-network output bound

\[
F_T\ge\frac1{2\sqrt{6\mu}}\mathbb E[p_Tz_T^2].
\tag{7}
\]

The comparison uses the actual sequence
\(\beta_j=\sqrt{2\mu/3}\,h(y-F_j)\); it does not replace it by the
residuals of a frozen-feature optimizer.

Every \(\beta_j\) is strictly positive. Let \(a_T,b_T\) denote the positive
leading coefficients of the polynomials \(p_T,z_T\) in \(z_0\). Their leading
degrees, for \(T\ge1\), are

\[
d_{p,T}=\frac{2^{T+1}+2(-1)^{T-1}}3,\qquad
d_{z,T}=\frac{2^{T+1}-(-1)^{T-1}}3.
\]

Thus the leading degree of \(p_Tz_T^2\) equals
\(d_{p,T}+2d_{z,T}=D_T\). Write its positive coefficient as
\(q_T=a_Tb_T^2\). At the first two steps,

\[
q_1=\beta_0,\qquad
q_2=(\beta_0+\beta_1)\beta_0^2\beta_1^2
\ge\beta_1^3q_1^2.
\]

For \(T\ge2\), the strictly highest-degree terms in (6) give

\[
a_{T+1}=\beta_Tb_T^2,\qquad
b_{T+1}=\beta_Ta_Tb_T,
\]

and hence \(q_{T+1}=\beta_T^3q_T^2\). The inequality
\(q_{T+1}\ge\beta_T^3q_T^2\) therefore holds for every \(T\ge1\).
Iterating it yields

\[
q_T\ge
\beta_0^{2^{T-1}}
\prod_{j=1}^{T-1}\beta_j^{3\,2^{T-1-j}},
\]

or, after dividing its logarithm by \(D_T=2^{T+1}\),

\[
\frac{\log q_T}{D_T}
\ge\frac14\log\beta_0
+\frac34\sum_{j=1}^{T-1}2^{-j}\log\beta_j.
\tag{8}
\]

All remaining polynomial coefficients in \(p_Tz_T^2\) are nonnegative, so
(7) and the Gaussian even-moment formula imply

\[
y>F_T\ge\frac{q_T}{2\sqrt{6\mu}}
\mu^{D_T/2}(D_T-1)!!.
\tag{9}
\]

For \(m=D_T/2\),
\((D_T-1)!!=\prod_{r=1}^{m}(2r-1)\ge m!\).
Integrating \(\log x\) on \([1,m]\) gives
\(\log(m!)\ge m\log m-m\), so

\[
(D_T-1)!!\ge\left(\frac{D_T}{2\mathrm e}\right)^{D_T/2}.
\]

Take logarithms in (9), insert this factorial bound and (8), and rearrange.
The result is exactly (2), with a weak inequality allowed in place of the
strict one obtained from \(F_T<y\).

Since \(F_0=0\), one has \(e_0=y\) and
\(\beta_j=\beta_0e_j/y\). Therefore

\[
\sum_{j=1}^{T-1}2^{-j}\log\frac1{\beta_j}
=\sum_{j=1}^{T-1}2^{-j}\log\frac{y}{e_j}
+(1-2^{1-T})\log\frac1{\beta_0}.
\]

The second term stays bounded as \(T\to\infty\). Also
\(\log D_T=(T+1)\log2\). Divide (2) by \(T\) to obtain (3).

If \(e_j\ge C\rho^j\) eventually, then
\(\log(y/e_j)\le\log(y/C)+j\log(1/\rho)\) eventually.
Both series \(\sum_j2^{-j}\) and \(\sum_jj2^{-j}\) converge, contradicting
(3). Since \(e_j\) is decreasing, a positive limit would supply such a
lower bound; consequently \(e_j\to0\). If its ratio had positive liminf,
there would be \(r>0\) and \(J\) with
\(e_{j+1}\ge r e_j\) for all \(j\ge J\), again supplying a geometric
lower bound. Thus \(e_j\to0\), and the residual ratio has liminf zero. Its
full convergence to zero will follow from the secant argument below.

Finally, if the limsup of the nonnegative sequence
\(2^{-j}\log(y/e_j)\) were strictly less than \(\tfrac23\log2\), its
averages would eventually be bounded by a strictly smaller constant, contrary
to (3). This proves (5).

## Secant squeeze and the critical tangent gain

At finite width set \(F_n=(f_1+f_2)/2\), let \(\theta=(A,W,w)\), and
define the mobility operator by \(M(U,V,v)=(nU,V,nv)\). The full population
tangent gain is

\[
G_j=\lim_{n\to\infty}\mathbb E\bigl[
 n\|\nabla_A F_n(\theta_j)\|_F^2
+\|\nabla_W F_n(\theta_j)\|_F^2
+n\|\nabla_w F_n(\theta_j)\|^2\bigr].
\]

One equal-label population Euler step is represented at finite width by

\[
\theta_{j+1}=\theta_j+\eta_jM\nabla F_n(\theta_j),\qquad
\eta_j=2he_j>0.
\]

The factor two is necessary because the raw loss gradient in the symmetric
population state is \(-2e_j\nabla F_n\). Define the population secant gain

\[
\mathcal D_j=\frac{F_{j+1}-F_j}{\eta_j}.
\]

Along the line segment
\(\theta_j+s\eta_jM\nabla F_n(\theta_j)\), \(0\le s\le1\), the
gradient of \(F_n\), expanded in the independent initial Gaussian variables,
is coefficientwise between its gradients at the two endpoints. Indeed the
polynomial \(F_n\) and all its parameter derivatives have nonnegative
coefficients when the input coordinates are nonnegative, and each coordinate
of the segment increases coefficientwise with \(s\). Multiplication by
\(M\nabla F_n(\theta_j)\) and expectation preserve the inequalities.
Integrating the derivative of \(F_n\) along the segment, then taking the
fixed-step width limit, yields

\[
G_j\le\mathcal D_j\le
\lim_{n\to\infty}\mathbb E\left[
 \left\langle\nabla F_n(\theta_{j+1}),
 M\nabla F_n(\theta_j)\right\rangle\right]
\le\sqrt{G_jG_{j+1}}.
\tag{10}
\]

The last inequality is Cauchy--Schwarz in the combined parameter and
initialization space, with the positive mobility metric. The same
coefficient order applied to each squared gradient gives
\(G_{j+1}\ge G_j\). Negative correlations are again handled by the
input-sign and orthogonal-reflection symmetry, which preserves this metric.

Strict underfitting gives \(F_{j+1}-F_j<e_j\), so

\[
0<G_j\le\mathcal D_j<\frac1{2h}.
\]

The increasing sequence \(G_j\) therefore has a finite limit
\(G_\infty\le1/(2h)\). Squeezing between the two ends of (10) gives
\(\mathcal D_j\to G_\infty\). The exact residual identity is

\[
\frac{e_{j+1}}{e_j}=1-2h\mathcal D_j
\longrightarrow1-2hG_\infty.
\tag{11}
\]

A positive limit in (11) would supply an eventual geometric lower bound,
already excluded by (2). Hence

\[
G_j\nearrow\frac1{2h},\qquad \frac{e_{j+1}}{e_j}\longrightarrow0.
\tag{12}
\]

This completes (4) and proves the necessary critical-gain limit.

For comparison with the frozen report's normalization, if
\(K_{w,j}=\lim_n\mathbb E\|\psi_{1,j}+\psi_{2,j}\|^2/n\), its
contribution to \(G_j\) is \(K_{w,j}/4\). Thus (10) also gives
\(K_{w,j}<2/h\); the factors agree with the direct readout output-gain
bound.

A strictly subcritical eventual margin, such as
\(2h\mathcal D_j\le1-a\) for some fixed \(a>0\), is therefore impossible under
(1). The same is true if \(2hG_j\le1-a\) eventually, by (12). This
conclusion is specific to an indefinitely underfitting trajectory; it does
not exclude trajectories with overshoots.

## What the result does not establish

An upper convergence estimate \(e_j\le C\rho^j\) remains fully compatible
with (2)--(5), because faster convergence also satisfies an upper geometric
bound. The proof does not show that an indefinitely underfitting trajectory
exists, or that the raw residual feedback can produce the required very fast
decay. It does not force a finite exact hit, control an overshoot, or compare
the fitting step sizes required by different correlations. It therefore
does not settle the original uniform \((h,T)\) existence question.
