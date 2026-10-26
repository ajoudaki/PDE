# Conditional finite travel for the square-root-growth outer activation

This is an internally checked conditional lemma. It assumes persistence of the
first-feature Gram matrix and proves finite total travel and exponential fitting
for the specified finite network. It does not establish that Gram persistence,
a population limit, or the proposed superflat first-activation construction.

## Model and result

Let \(X=[x_1,x_2,x_3]\in\mathbb R^{d\times3}\), with
\(\|x_a\|_2=1\), and let \(y\in\mathbb R^3\). For width \(n\), use
\(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\), with

\[
U=\phi_1(AX),\quad Z=WU,\quad H=\phi_2(Z),\quad
f=H^\top w/n,\quad r=f-y,\quad \mathcal L=\|r\|_2^2/3,
\qquad \phi_2(z)=\frac{z}{(1+z^2)^{1/4}}.
\]

Activations act entrywise. Assume \(|\phi_1|\le1\),
\(|\phi_1'|\le C\), and enough local regularity for classical gradient flow
with locally unique solutions; \(\phi_1'\) locally Lipschitz suffices. The
intended analytic first activation satisfies this regularity condition. The
flow has mobilities \((n,1,n)\):

\[
\dot A=-n\nabla_A\mathcal L,\qquad
\dot W=-\nabla_W\mathcal L,\qquad
\dot w=-n\nabla_w\mathcal L,
\qquad w(0)=0.
\]

Suppose, throughout the maximal solution,

\[
U(t)^\top U(t)/n\succeq\lambda I_3\qquad(\lambda>0).
\tag{1}
\]

The following deterministic result uses the additional initialization datum

\[
B=\|W(0)\|_{\mathrm{op}},\qquad
H(0)^\top H(0)/n\succeq\kappa I_3\qquad(\kappa>0).
\tag{2}
\]

A width-independent Gaussian event supplying \(\kappa\) is proved below. Its
lower bound can use a typical initial first-feature Gram constant, which need
not be as small as the all-time reservoir constant \(\lambda\).

Write \(Y=\|y\|_2\). If \(Y=0\), the initialized network is stationary and
already fits. If \(Y>0\), define

\[
D=\sqrt3(1+BC),\qquad
\ell_0=\frac{\sqrt\kappa}{2D},\qquad
\delta=\min\left\{\frac Y2,\frac\kappa{4D}\right\},\qquad
c=\frac{\sqrt\lambda\,\delta}{\sqrt{12}},
\]

\[
L_*=
\sinh\left(\operatorname{arsinh}(B+\ell_0)
                  +\frac{Y-\delta}{c}\right)-B,
\qquad
k_*=
\min\left\{\frac\kappa4,
       \frac{\lambda\delta^2}{12[1+(B+L_*)^2]}\right\}.
\tag{3}
\]

Then the solution is global and

\[
\int_0^\infty
\sqrt{\frac{\|\dot A\|_F^2}{n}
       +\|\dot W\|_F^2
       +\frac{\|\dot w\|_2^2}{n}}\,dt\le L_*.
\tag{4}
\]

In particular, each of the three block lengths bounded by the integrand is
finite, \(\|W(t)\|_{\mathrm{op}}\le B+L_*\), and the parameter blocks converge.
The residual and loss satisfy

\[
\|r(t)\|_2\le Y\exp(-2k_*t/3),\qquad
\mathcal L(t)\le\frac{Y^2}{3}\exp(-4k_*t/3).
\tag{5}
\]

All constants are independent of width. The proof uses averaged second
moments of the preactivations; no maximum over Gaussian rows occurs.

## Proof

The proof first obtains a definite decrease of residual norm using (2). That
decrease forces the output to remain nonzero. The first-feature Gram bound
then provides a lower tangent-kernel bound that deteriorates only quadratically
with \(\|W\|_{\mathrm{op}}\). Its square root has a divergent integral along
parameter arclength, which bounds the complete path.

### Exact flow, kernel, and arclength identities

Define the \(n\times3\) matrix
\(V_{ia}=w_i\phi_2'(Z_{ia})\). Direct differentiation gives

\[
\begin{aligned}
\dot w&=-\frac23Hr,\\
\dot W&=-\frac{2}{3n}V\operatorname{diag}(r)U^\top,\\
\dot A&=-\frac23
  \left[\phi_1'(AX)\odot
     \bigl(W^\top V\operatorname{diag}(r)\bigr)\right]X^\top.
\end{aligned}
\tag{6}
\]

The symbol \(\odot\) denotes entrywise multiplication. The output tangent
kernel for these mobilities is the positive semidefinite matrix
\(K=K_A+K_W+K_w\), where
\((K_A)_{ab}=n\langle\nabla_A f_a,\nabla_A f_b\rangle_F\), so
\(K_A\succeq0\), and

\[
K_w=H^\top H/n,\qquad
K_W=(U^\top U/n)\odot(V^\top V/n),\qquad
\dot r=-\frac23Kr.
\tag{7}
\]

Let \(a(t)=\|r(t)\|_2\), and let \(\ell(t)\) denote the integral in (4)
with upper limit \(t\). Before the residual reaches zero, set \(e=r/a\).
The gradient-flow dissipation identity and (7) imply

\[
\dot{\mathcal L}=-\dot\ell^2,
\qquad
\dot\ell=\frac23a\sqrt{e^\top Ke},
\qquad
\dot a=-\frac23a\,e^\top Ke,
\qquad
\frac{da}{d\ell}=-\sqrt{e^\top Ke}.
\tag{8}
\]

The last identity is used where \(\dot\ell>0\); its integrated form also
holds across zero-speed times. At zero residual the solution is stationary.
Since \(\mathcal L(t)\le\mathcal L(0)=Y^2/3\), on every finite interval

\[
\ell(T)\le\sqrt{T}\left(\int_0^T\dot\ell^2dt\right)^{1/2}
\le Y\sqrt{T/3}.
\]

Thus no parameter can escape to infinity in finite time, and local
continuation gives a global solution. This argument does not assume a
parameter bound or eventual fitting.

### Initial residual decrease

The activation \(\phi_2\) is 1-Lipschitz, and \(\|X\|_{\mathrm{op}}\le\sqrt3\).
Using \(Z-Z(0)=(W-W(0))U+W(0)(U-U(0))\), the bounds on \(\phi_1\), and
the definition of \(\ell\), one obtains

\[
\begin{aligned}
\frac{\|H-H(0)\|_{\mathrm{op}}}{\sqrt n}
&\le\frac{\|Z-Z(0)\|_F}{\sqrt n}\\
&\le\sqrt3\|W-W(0)\|_{\mathrm{op}}
   +BC\sqrt3\frac{\|A-A(0)\|_F}{\sqrt n}
\le D\ell.
\end{aligned}
\tag{9}
\]

Consequently \(K\succeq K_w\succeq(\kappa/4)I_3\) while
\(\ell\le\ell_0\). Equation (8) then gives
\(Y-a(t)\ge\sqrt\kappa\,\ell(t)/2\) up to that exit.
If \(\ell\) reaches \(\ell_0\), the decrease is at least
\(\kappa/(4D)\ge\delta\). If it never reaches \(\ell_0\), the same kernel
bound makes \(a(t)\) decay exponentially. Therefore there is a first time
\(t_0\) with

\[
a(t_0)=Y-\delta,\qquad \ell(t_0)\le\ell_0.
\tag{10}
\]

For example, \(t_0\le(6/\kappa)\log[Y/(Y-\delta)]\).
Monotonicity of \(a\) and the triangle inequality now imply

\[
\|f(t)\|_2=\|y+r(t)\|_2\ge Y-a(t)\ge\delta
\qquad(t\ge t_0).
\tag{11}
\]

### Averaged lower bound on the hidden-weight kernel

Direct differentiation of the specified activation gives

\[
\phi_2'(z)=\frac{1+z^2/2}{(1+z^2)^{5/4}},\qquad
\frac1{2(1+z^2)^{1/4}}\le\phi_2'(z)\le1,\qquad
\phi_2(z)^2\le|z|.
\tag{12}
\]

For a sample index \(a\), define
\(d_a=n^{-1}\sum_iw_i^2\phi_2'(Z_{ia})^2\).
The Schur product of two positive semidefinite matrices is positive
semidefinite: it is a Gram matrix of the tensor products of their Gram
vectors. Applying this fact to (1) and \(V^\top V/n\) yields

\[
K_W\succeq\lambda\operatorname{diag}(d_1,d_2,d_3).
\tag{13}
\]

Write \(p=\|W\|_{\mathrm{op}}\). For every pair of sample indices \(a,b\),
Cauchy--Schwarz and (12) give

\[
\begin{aligned}
|f_b|^2
&\le d_a\,\frac1n\sum_i
             \frac{\phi_2(Z_{ib})^2}{\phi_2'(Z_{ia})^2}\\
&\le4d_a\,\frac1n\sum_i|Z_{ib}|\sqrt{1+Z_{ia}^2}\\
&\le4d_a
   \left(\frac1n\sum_i Z_{ib}^2\right)^{1/2}
   \left(1+\frac1n\sum_i Z_{ia}^2\right)^{1/2}\\
&\le4d_a\,p\sqrt{1+p^2}\le4d_a(1+p^2).
\end{aligned}
\tag{14}
\]

The penultimate step uses \(\|U_{\cdot a}\|_2\le\sqrt n\), hence
\(\|Z_{\cdot a}\|_2/\sqrt n\le p\). Summing (14) over \(b\) proves

\[
K\succeq K_W\succeq
 \frac{\lambda\|f\|_2^2}{12(1+p^2)}I_3.
\tag{15}
\]

This estimate keeps Gaussian tails inside averaged second moments. It also
allows arbitrary concentration or signs of the trained readout.

### Integrating the path bound

The operator norm obeys \(p(t)\le B+\ell(t)\). Combining (8), (11), and
(15), for \(t\ge t_0\) one has

\[
-\frac{da}{d\ell}\ge
 \frac{c}{\sqrt{1+(B+\ell)^2}}.
\]

Integration from \(t_0\) to \(t\) gives

\[
a(t_0)-a(t)\ge c\left[
\operatorname{arsinh}(B+\ell(t))-
\operatorname{arsinh}(B+\ell(t_0))\right].
\]

Use \(a(t_0)=Y-\delta\), \(a(t)\ge0\), and (10) to obtain exactly
\(\ell(t)\le L_*\). The bound passes to \(t\to\infty\) by monotonicity.
The initial-phase kernel bound and (15) now give \(K(t)\succeq k_*I_3\)
at all times. Integrating (8) proves (5), so the parameter limit fits.

## A Gaussian initialization event without row maxima

Condition on any fixed first-feature matrix \(U(0)\) satisfying
\(|U_{ia}(0)|\le1\) and

\[
Q_0=U(0)^\top U(0)/n\succeq\gamma I_3
\qquad(\gamma>0).
\]

Take independent entries \(W_{ij}(0)\sim\mathcal N(0,1/n)\), independent
of \(U(0)\). Its preactivation rows \(g_i\in\mathbb R^3\) are independent
\(\mathcal N(0,Q_0)\). Let \(h=\phi_2(g)\), and let \(D_0\) be diagonal
with entries \(\mathbb E\phi_2'(g_a)\). Gaussian integration by parts gives
\(\mathbb E[h g^\top]=D_0Q_0\). This follows by writing the Gaussian
density, differentiating it, and integrating; boundary terms vanish because
\(\phi_2\) has sublinear growth and bounded derivative. Therefore

\[
\mathbb E[hh^\top]-D_0Q_0D_0
=\mathbb E[(h-D_0g)(h-D_0g)^\top]\succeq0.
\]

Since \(\mathbb E g_a^2\le1\), (12) and Jensen's inequality for the convex
function \(u\mapsto(1+u)^{-1/4}\) imply

\[
(D_0)_{aa}\ge\frac12\mathbb E(1+g_a^2)^{-1/4}
\ge\frac1{2\,2^{1/4}},\qquad
M:=\mathbb E[hh^\top]\succeq\frac\gamma{4\sqrt2}I_3.
\tag{16}
\]

Also \(\phi_2(z)^4=z^4/(1+z^2)\le z^2\), so
\(\mathbb E[h_a^2h_b^2]\le1\). Independence of rows gives

\[
\mathbb E\left\|H(0)^\top H(0)/n-M\right\|_F^2\le\frac9n.
\]

Markov's inequality, \(\|\cdot\|_{\mathrm{op}}\le\|\cdot\|_F\), and
(16) show that

\[
\mathbb P\left\{H(0)^\top H(0)/n\succeq
                   \frac\gamma{8\sqrt2}I_3
                   \ \middle|\ U(0)\right\}
\ge1-\frac{1152}{n\gamma^2}.
\tag{17}
\]

The elementary probability bound is intentionally loose; it suffices to
provide a positive \(\kappa\) independent of width. If only (1) is
available initially, take \(\gamma=\lambda\). If an ordinary initial
conditioning event gives a larger \(\gamma\), use that instead. Equation
(17) is conditional on the initialization \(U(0)\), not on the future
Gram-persistence event, which may depend on \(W(0)\). The events can be
intersected; conditioning on future persistence would require a separate
probability argument.

An upper bound on \(B\) alone does not give a positive initial kernel.
For example, a nonzero matrix can annihilate all columns of \(U(0)\),
giving \(H(0)=0\) and a stationary zero readout. Gaussian initialization
avoids that exact event, but realizations arbitrarily near it prevent a
uniform positive exponential rate from time zero using only an upper bound
on \(B\). This observation does not rule out a stronger, seed-independent
bound on total path length for almost every Gaussian initialization.

## Further exact estimates and the remaining quantitative gap

Two additional estimates expose structure lost by the coarse operator-norm
bound. They have not been used to obtain a polynomial bound in
\(1/\lambda\).

First, put \(q=\|w\|_2/\sqrt n\) and introduce the residual arclength
\(s(t)=(2/3)\int_0^t a(u)du\). While \(a>0\), (6) gives

\[
\frac{d q^2}{ds}=-2e^\top f
=-2a-2e^\top y\le2(Y-a)\le2Y,
\qquad q^2(s)\le2Ys.
\tag{18}
\]

Second, let \(T=W-W(0)\). The outer activation obeys

\[
z\phi_2'(z)-\tfrac12\phi_2(z)
=\phi_2'(z)\frac{z}{2+z^2},\qquad
\left|\frac{z}{2+z^2}\right|\le\frac1{2\sqrt2}.
\]

For \(P=\|T\|_F^2-q^2/2\), differentiation yields

\[
\dot P=-2\langle W(0),\dot W\rangle_F
-\frac4{3n}\sum_{i,a}r_a w_i
 \left[Z_{ia}\phi_2'(Z_{ia})-\tfrac12\phi_2(Z_{ia})\right].
\]

The update \(\dot W\) has rank at most three, hence
\(|\langle W(0),\dot W\rangle_F|\le\sqrt3B\|\dot W\|_F\).
Writing \(J=V\operatorname{diag}(r)\), condition (1) also gives
\(\|\dot W\|_F\ge(2/3)\sqrt\lambda\,\|J\|_F/\sqrt n\).
Cauchy--Schwarz in the displayed sum therefore proves

\[
|\dot P|\le
\left(2\sqrt3B+\sqrt{\frac3{2\lambda}}\right)\|\dot W\|_F,
\]

\[
\left|\|W-W(0)\|_F^2-\frac{\|w\|_2^2}{2n}\right|
\le\left(2\sqrt3B+\sqrt{\frac3{2\lambda}}\right)
        \int_0^t\|\dot W(u)\|_Fdu.
\tag{19}
\]

These are averaged estimates as well. Unlike exact matrix balance in a
linear outer layer, (19) controls a difference of scalar squared norms and
contains accumulated path length.

If \(\kappa,B,C,Y\) are held fixed, (3) supplies a bound of the form
\(L_*\le C_1\exp(C_2/\sqrt\lambda)\). Substituting a reservoir estimate
\(\lambda(R)\asymp\exp(-c_0R^2)\) makes this upper bound grow as
\(\exp[C_2\exp(c_0R^2/2)]\). A proposed first-layer gate
\(\phi_1'(R)=\exp(-\cosh R)\) does not offset that upper bound as
\(R\to\infty\): the exponent \(\exp(c_0R^2/2)\) eventually dominates
\(\cosh R\). This is a failure of this sufficient estimate to close the
reservoir argument, not a proof that the actual path or the construction
fails. If one instead uses \(\kappa\asymp\lambda\) in the initial
decrease, the bound is worse. A polynomial dependence on \(1/\lambda\),
or a sharper reservoir-motion argument that avoids multiplying by this
global length bound, remains unproved here.
