# Polynomial conditional path bound for an order-one nonlinear outer layer

This internally checked lemma concerns the fixed activation
\(\phi_2(z)=z+\tanh z\). It proves finite travel and exponential fitting,
with polynomial dependence on a persistent first-feature Gram lower bound.
The first-feature Gram persistence itself remains an assumption. This report
does not prove the full superflat-reservoir construction or a population
limit, and it does not replace the separate square-root-activation report.

## Statement and explicit constants

Let \(X=[x_1,x_2,x_3]\in\mathbb R^{d\times3}\), with
\(\|x_a\|_2=1\), and let \(y\in\mathbb R^3\). At width \(n\), use
\(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\), with the forward pass and loss

\[
U=\phi_1(AX),\quad Z=WU,\quad H=\phi_2(Z),\quad
f=H^\top w/n,\quad r=f-y,\quad \mathcal L=\|r\|_2^2/3,
\qquad \phi_2(z)=z+\tanh z.
\tag{1}
\]

Activations act entrywise. Assume \(|\phi_1|\le1\),
\(|\phi_1'|\le C\), and that \(\phi_1'\) is locally Lipschitz, so the
gradient-flow vector field is locally Lipschitz. The training equations use
mobilities \((n,1,n)\):

\[
\dot A=-n\nabla_A\mathcal L,\qquad
\dot W=-\nabla_W\mathcal L,\qquad
\dot w=-n\nabla_w\mathcal L,\qquad w(0)=0.
\tag{2}
\]

Assume that on the maximal solution

\[
U(t)^\top U(t)/n\succeq\lambda I_3\qquad(\lambda>0),
\tag{3}
\]

and that the initial second-feature matrix satisfies

\[
H(0)^\top H(0)/n\succeq\kappa I_3\qquad(\kappa>0).
\tag{4}
\]

Set \(B=\|W(0)\|_{\mathrm{op}}\) and \(Y=\|y\|_2\). For \(Y=0\),
the initialized solution is stationary and fits exactly. For \(Y>0\), define

\[
D=2\sqrt3(1+BC),\qquad
\ell_0=\frac{\sqrt\kappa}{2D},\qquad
\delta=\min\left\{\frac Y2,\frac\kappa{4D}\right\},
\qquad
\overline S_0=\frac{4\delta\ell_0}{\kappa}.
\tag{5}
\]

The remaining constants are

\[
\beta=2\sqrt3(1+2B),\qquad
h=\frac{\delta}{2\sqrt3},\qquad E=B+\sqrt h,\qquad
J=\frac{Y-\delta}{\lambda h},
\]

\[
R=J\sqrt\beta+\sqrt{\overline S_0+JE},\qquad
q_{\min}=\frac{h}{E+\sqrt\beta R},
\tag{6}
\]

\[
L_*=\ell_0+\frac{Y-\delta}{\sqrt\lambda\,q_{\min}},\qquad
k_*=\min\left\{\frac\kappa4,\lambda q_{\min}^2\right\}.
\tag{7}
\]

Then the solution is global, its parameters converge, and its total length
in the gradient-flow metric obeys

\[
\int_0^\infty
\sqrt{\frac{\|\dot A\|_F^2}{n}
       +\|\dot W\|_F^2
       +\frac{\|\dot w\|_2^2}{n}}\,dt\le L_*.
\tag{8}
\]

In particular, \(\|W(t)\|_{\mathrm{op}}\le B+L_*\) and
\(\|w(t)\|_2/\sqrt n\le L_*\). The residual satisfies

\[
\|r(t)\|_2\le Y e^{-2k_*t/3},\qquad
\mathcal L(t)\le\frac{Y^2}{3}e^{-4k_*t/3}.
\tag{9}
\]

The weighted residual integral also has an explicit bound:

\[
\frac23\int_0^\infty
       \frac{\|w(t)\|_2}{\sqrt n}\,\|r(t)\|_2\,dt\le R^2.
\tag{10}
\]

For fixed positive \(\kappa\) and fixed \(B,C,Y\), these constants obey

\[
R=O(\lambda^{-1}),\qquad
q_{\min}^{-1}=O(\lambda^{-1}),\qquad
L_*=O(\lambda^{-3/2}),\qquad
k_*^{-1}=O(\lambda^{-3})
\quad\text{as }\lambda\downarrow0.
\tag{11}
\]

All bounds are independent of width. Equation (17) below gives an elementary
Gaussian initialization event furnishing (4), using an initial Gram constant
that can be independent of the eventual reservoir constant \(\lambda\).

## Proof

The outer derivative is bounded below by one. Thus a positive lower bound on
the RMS readout gives a positive tangent-kernel lower bound. A scalar balance
identity bounds the trained hidden matrix in terms of the readout and a
weighted residual integral. Once the output has become nonzero, this balance
forces a lower readout bound in terms of that integral. Residual dissipation
then bounds the integral polynomially and closes the argument.

### Flow, dissipation, and the initial decrease

Define \(V_{ia}=w_i\phi_2'(Z_{ia})\), an \(n\times3\) matrix. The exact
flow is

\[
\begin{aligned}
\dot w&=-\frac23Hr,\\
\dot W&=-\frac{2}{3n}V\operatorname{diag}(r)U^\top,\\
\dot A&=-\frac23
 \left[\phi_1'(AX)\odot
  \bigl(W^\top V\operatorname{diag}(r)\bigr)\right]X^\top.
\end{aligned}
\tag{12}
\]

Here \(\odot\) is entrywise multiplication. The output tangent kernel is
\(K=K_A+K_W+K_w\), where
\((K_A)_{ab}=n\langle\nabla_Af_a,\nabla_Af_b\rangle_F\), so
\(K_A\succeq0\), and

\[
K_w=H^\top H/n,\qquad
K_W=(U^\top U/n)\odot(V^\top V/n),\qquad
\dot r=-\frac23Kr.
\]

Write \(a(t)=\|r(t)\|_2\), \(q(t)=\|w(t)\|_2/\sqrt n\), and let
\(\ell(t)\) be the length in (8) with upper limit \(t\). Where \(a>0\),
put \(e=r/a\). Directly from gradient-flow dissipation,

\[
\dot{\mathcal L}=-\dot\ell^2,\qquad
\dot\ell=\frac23a\sqrt{e^\top Ke},\qquad
\dot a=-\frac23a\,e^\top Ke,\qquad
\frac{da}{d\ell}=-\sqrt{e^\top Ke}.
\]

The last equality is used where the speed is positive. At zero residual the
solution is stationary. On any finite interval,
\(\ell(T)\le Y\sqrt{T/3}\), by Cauchy--Schwarz and dissipation. Hence
the finite-dimensional parameters cannot escape to infinity in finite time,
and the solution continues globally.

The outer activation is 2-Lipschitz. Since
\(\|U\|_F/\sqrt n\le\sqrt3\) and \(\|X\|_{\mathrm{op}}\le\sqrt3\),

\[
\begin{aligned}
\frac{\|H-H(0)\|_{\mathrm{op}}}{\sqrt n}
&\le 2\frac{\|(W-W(0))U+W(0)(U-U(0))\|_F}{\sqrt n}\\
&\le2\sqrt3\left[\|W-W(0)\|_{\mathrm{op}}
             +BC\frac{\|A-A(0)\|_F}{\sqrt n}\right]
\le D\ell.
\end{aligned}
\]

It follows that \(K\succeq K_w\succeq(\kappa/4)I_3\) as long as
\(\ell\le\ell_0\). Thus \(Y-a\ge\sqrt\kappa\,\ell/2\) up to this
exit. If the length reaches \(\ell_0\), the residual norm has fallen by
at least \(\kappa/(4D)\). If it never reaches \(\ell_0\), the residual
decays exponentially by the same kernel bound. There is consequently a first
time \(t_0\) satisfying

\[
a(t_0)=Y-\delta,\qquad \ell(t_0)\le\ell_0,
\qquad t_0\le\frac6\kappa\log\frac Y{Y-\delta}.
\tag{13}
\]

For all \(t\ge t_0\), monotonicity of \(a\) gives
\(\|f(t)\|_2\ge Y-a(t)\ge\delta\).

Introduce the nondecreasing quantity

\[
S(t)=\frac23\int_0^t a(u)q(u)\,du.
\]

Its definition is regular at \(q=0\), including initialization. Up to
\(t_0\), one has \(q\le\ell\le\ell_0\) and
\(-\dot a\ge(\kappa/4)(2/3)a\). Hence

\[
S(t_0)\le\ell_0\frac23\int_0^{t_0}a(t)dt
\le\frac{4\ell_0\delta}{\kappa}=\overline S_0.
\tag{14}
\]

### Scalar balance and a readout lower bound

The fixed outer activation satisfies

\[
1\le\phi_2'(z)=1+\operatorname{sech}^2z\le2,
\qquad |\phi_2(z)|\le2|z|,
\qquad |z\phi_2'(z)-\phi_2(z)|\le1.
\tag{15}
\]

For the last inequality, on \(z\ge0\) the function
\(\tanh z-z\operatorname{sech}^2z\) increases from zero to one, since its
derivative is \(2z\operatorname{sech}^2z\tanh z\ge0\); oddness covers
negative \(z\).

Let \(T=W-W(0)\) and \(P=\|T\|_F^2-q^2\). Using (12) gives

\[
\begin{aligned}
\dot P
={}&-\frac4{3n}\sum_{i,a}w_i r_a
              [Z_{ia}\phi_2'(Z_{ia})-\phi_2(Z_{ia})]\\
&+\frac4{3n}\sum_{i,a}w_i r_a\phi_2'(Z_{ia})
                                      (W(0)U)_{ia}.
\end{aligned}
\]

The first sum in absolute value is at most
\((4/3)\sqrt3\,a q\), by (15),
\(n^{-1}\sum_i|w_i|\le q\), and \(\|r\|_1\le\sqrt3a\).
For the second sum, Cauchy--Schwarz and
\(\|(W(0)U)_{\cdot a}\|_2/\sqrt n\le B\) give the upper bound
\((4/3)\sqrt3\,a q\,2B\). Since \(P(0)=0\), integration proves

\[
|\|W-W(0)\|_F^2-q^2|\le\beta S,
\qquad
p:=\|W\|_{\mathrm{op}}\le B+q+\sqrt{\beta S}.
\tag{16}
\]

No moving first-feature derivative enters this identity: \(W(0)U(t)\)
is evaluated at the current bounded features, and it is never differentiated.

For \(t\ge t_0\), the output lower bound, (15), and (16) give

\[
\delta\le\|f\|_2
\le q\frac{\|H\|_F}{\sqrt n}
\le2\sqrt3\,q p
\le2\sqrt3\,q(B+q+\sqrt{\beta S}).
\]

Thus \(q^2+(B+\sqrt{\beta S})q\ge h\). Solving this quadratic
inequality, and using \(\sqrt{b^2+4h}\le b+2\sqrt h\) for \(b\ge0\),
gives

\[
q\ge\frac{2h}{B+\sqrt{\beta S}+
                  \sqrt{(B+\sqrt{\beta S})^2+4h}}
\ge\frac{h}{E+\sqrt{\beta S}}.
\]

In particular \(q>0\) after \(t_0\). No division by the initial zero
readout was used.

### Bounding the weighted residual integral and the full path

The Schur product of positive semidefinite matrices is positive semidefinite,
as seen by taking tensor products of their Gram vectors. By (3), (15), and
the formula for \(K_W\),

\[
K\succeq K_W\succeq
\lambda\operatorname{diag}\left(
\frac1n\sum_iw_i^2\phi_2'(Z_{i1})^2,\ldots,
\frac1n\sum_iw_i^2\phi_2'(Z_{i3})^2\right)
\succeq\lambda q^2 I_3.
\]

Consequently, for \(t\ge t_0\),

\[
-\dot a\ge\frac23\lambda a q^2
=\lambda q\dot S
\ge\frac{\lambda h\dot S}{E+\sqrt{\beta S}}.
\]

This inequality remains meaningful if \(a=0\). Integrating it in time
and using that \(S\) is nondecreasing yields

\[
Y-\delta\ge a(t_0)-a(t)
\ge\lambda h\int_{S(t_0)}^{S(t)}\frac{du}{E+\sqrt{\beta u}}
\ge\lambda h\frac{S(t)-S(t_0)}{E+\sqrt{\beta S(t)}}.
\]

It follows that

\[
S(t)\le\overline S_0+J(E+\sqrt{\beta S(t)}).
\]

With \(x=\sqrt{S(t)}\), this is
\(x^2-J\sqrt\beta x-(\overline S_0+JE)\le0\). The positive quadratic
root is at most \(J\sqrt\beta+\sqrt{\overline S_0+JE}=R\), so
\(S(t)\le R^2\) for every \(t\ge t_0\). Monotonicity gives the same
bound before \(t_0\). Hence \(q(t)\ge q_{\min}\) after \(t_0\).

The initial-phase kernel bound and the late bound
\(K\succeq\lambda q_{\min}^2I_3\) imply \(K(t)\succeq k_*I_3\) at
all times. This proves (9). After \(t_0\), the arclength identity gives

\[
-\frac{da}{d\ell}\ge\sqrt\lambda\,q_{\min},\qquad
\ell(t)-\ell(t_0)\le
\frac{a(t_0)-a(t)}{\sqrt\lambda\,q_{\min}}
\le\frac{Y-\delta}{\sqrt\lambda\,q_{\min}}.
\]

Together with (13), this proves (8). Finite length gives convergence of
each parameter block, and (9) shows that the limiting parameters fit. No
separate upper bound on \(q\) is needed to close the argument; it follows
from the full length bound. Finally \(0<\lambda\le1\) follows from
(3) and \(|U_{ia}|\le1\), and substituting \(J=O(\lambda^{-1})\) into
(6)--(7) proves the polynomial statements (11).

## Gaussian initialization and the reservoir scaling

Fix any initial feature matrix with bounded entries and
\(Q_0=U(0)^\top U(0)/n\succeq\gamma I_3\), \(\gamma>0\). For independent
\(W_{ij}(0)\sim\mathcal N(0,1/n)\), the rows of \(Z(0)\) are independent
\(g\sim\mathcal N(0,Q_0)\). Let \(h_0=\phi_2(g)\), and let \(D_0\)
be diagonal with entries \(\mathbb E\phi_2'(g_a)\ge1\). Gaussian
integration by parts gives
\(\mathbb E[h_0g^\top]=D_0Q_0\); its boundary terms vanish because the
activation grows at most linearly. Expanding a nonnegative outer product,

\[
\mathbb E[h_0h_0^\top]\succeq D_0Q_0D_0\succeq\gamma I_3.
\]

Since \(|\phi_2(z)|\le2|z|\) and \(\mathbb E g_a^2\le1\),
\(\mathbb E(h_{0,a}^2h_{0,b}^2)\le48\). Independence of rows therefore
gives
\(\mathbb E\|H(0)^\top H(0)/n-\mathbb E[h_0h_0^\top]\|_F^2\le432/n\).
Markov's inequality yields the explicit event

\[
\mathbb P\left\{H(0)^\top H(0)/n\succeq\frac\gamma2I_3
                      \ \middle|\ U(0)\right\}
\ge1-\frac{1728}{n\gamma^2}.
\tag{17}
\]

Thus one may take \(\kappa=\gamma/2\) on this event. This probability
calculation conditions only on the initial first features, not on the
future Gram-persistence event; those events must subsequently be intersected.
It uses no maximum over Gaussian coordinates and makes no assertion about
the probability of the assumed all-time event (3).

When \(\gamma,B,C,Y\) are fixed independently of a reservoir threshold
\(R_0\), and \(\lambda(R_0)\asymp e^{-cR_0^2}\), all path and time
constants above grow at most as \(e^{C_1R_0^2}\) for suitable fixed
\(C_1\). For every fixed \(p>0\),

\[
e^{-\cosh R_0}\lambda(R_0)^{-p}\longrightarrow0.
\]

Therefore this conditional lemma supplies the polynomial dependence needed
for such a superflat-reservoir comparison. It does not itself prove the
rowwise reservoir-motion estimate or first-feature Gram persistence.
