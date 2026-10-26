# Gaussian-source route: finite-step coercivity and its limitation

This is a scoped derivation from
`studies/three_input_explicit_tp_geometry_20261016/RESULT.md` alone. It
does **not** prove the requested fixed-step hitting theorem. It proves a
quantitative feature-Gram bound on every actual finite Euler trajectory,
and identifies why neither this bound nor fixed input-polynomial degree
currently supplies that theorem. The polynomial examples below are not
asserted to be reachable Euler states.

## Setup

Let \(x_1,x_2,x_3\in\mathbb R^3\) be unit vectors with no parallel or
antiparallel pair, and let \(C_{ab}=x_a^\top x_b\). Labels
\(y\in\mathbb R^3\) are arbitrary and fixed. The two-hidden-layer network
uses \(\phi(z)=z^2/\sqrt3\), canonical Gaussian initialization, zero
readout, and the simultaneous Euler updates in the supplied result. The
Euler parameter is \(\tau=2h/3\). At step \(t\), write

\[
S_{ab,t}=\mathbb E_1[H_a^{(1),t}H_b^{(1),t}],\qquad
Q_{ab,t}=\mathbb E_2[H_a^{(2),t}H_b^{(2),t}],
\qquad
\mathcal L_t=\frac13\|f_t-y\|^2.
\]

Expectations are exact Gaussian polynomial pairings furnished by the
source recursion, and not numerical estimates. The input Gram \(C\)
may be singular. A superscript \(\circ k\) means entrywise power.

The argument first records preserved ordinary polynomial terms, then
converts them into explicit Gaussian norm bounds. The resulting constants
reveal the gap between finite-step independence and accumulated descent.

## 1. Three rank-one input matrices are independent

The matrices \(x_ax_a^\top\), \(a=1,2,3\), are linearly independent.
Indeed, in a nontrivial relation, taking traces shows that the nonzero
coefficients cannot all have the same sign. If there are two nonzero
coefficients, the two rank-one matrices must be proportional, contrary
to the hypothesis. If all three coefficients are nonzero, move the term
of one sign to one side. A positive combination of the other two
rank-one matrices has rank two because their generating vectors are
nonparallel, whereas the remaining side has rank one. This is impossible.

Consequently

\[
M:=C^{\circ2}\succ0,
\qquad
u^\top M u
=\left\|\sum_a u_a x_ax_a^\top\right\|_F^2.
\tag{1}
\]

The matrix \(C^{\circ4}=M\circ M\) is also positive definite: if
\(M\succeq\lambda I\), its Schur product with \(M\succeq0\) gives
\(M\circ M\succeq\lambda\operatorname{diag}(M)=\lambda I\).
The Schur product is positive semidefinite because Gram vectors
\(v_a,w_a\) for two factors yield tensor-product Gram vectors
\(v_a\otimes w_a\) for their entrywise product.

## 2. Preserved polynomial terms on Gaussian support

Use ordinary total polynomial degree in the named centered Gaussian
sources, not Hermite degree. Every deterministic response coefficient,
residual, and covariance entry is held fixed in this degree count.

For the lower population, the source recursion gives

\[
B_{a,t}=T_{a,t}+\sum_{s,b}c_{a,b,s,t}H_b^{(1),s},
\quad
\Delta_a^{(1),t}=\frac2{\sqrt3}Z_a^{(1),t}B_{a,t},
\quad
Z_a^{(1),t+1}=Z_a^{(1),t}
-\tau\sum_b C_{ab}r_{b,t}\Delta_b^{(1),t},
\tag{2}
\]

with scalar coefficients \(c_{a,b,s,t}\). Initially
\(Z_a^{(1),0}=X_a\), and the first hidden update is zero. Inductively,
every \(Z_a^{(1),t}\) has no constant term and has linear homogeneous
part exactly \(X_a\); every lower feature therefore has quadratic
homogeneous part \(X_a^2/\sqrt3\). In fact, \(B\) has no constant term,
so each increment in \(Z^{(1)}\) has degree at least two. Its terms not
containing any \(T\) source have degree at least three.

The lower roots \(X\) are independent of all \(T\) sources. Represent
\(X_a=v_a^\top\xi\), where \(\xi\) is standard Gaussian on
\(\mathbb R^{\operatorname{rank}C}\), and
\(v_a^\top v_b=C_{ab}\). Represent all \(T\) sources as a linear image
of another independent standard Gaussian vector. Restriction to this
Gaussian support is linear and does not change the stated lower
quadratic homogeneous part.

For the upper population,

\[
Z_a^{(2),t}=G_{a,t}+\sum_{s<t,b}d_{a,b,s,t}\Delta_b^{(2),s},
\quad
w_t=-\tau\sum_{s<t,b}r_{b,s}H_b^{(2),s},
\quad
\Delta_a^{(2),t}=\frac2{\sqrt3}w_t Z_a^{(2),t}.
\tag{3}
\]

The readout has no terms of degree below two, so every upper backward
field has degree at least three. Thus \(Z_a^{(2),t}\) has linear
homogeneous part \(G_{a,t}\), and \(H_a^{(2),t}\) has quadratic
homogeneous part \(G_{a,t}^2/\sqrt3\). This remains true after a linear
representation of the possibly singular joint upper-source covariance.
The covariance of the current source triple is exactly \(S_t\).

These observations prove \(S_t\succ0\) and then \(Q_t\succ0\) at every
finite step: a vanishing polynomial combination would have vanishing
quadratic homogeneous part, contradicting (1) for the lower features,
and the full rank of the current source triple for the upper features.
The next section makes this quantitative.

## 3. An explicit bound for every actual finite-step Gram

Let \(\operatorname{He}_k\) be the probabilists' Hermite polynomial,
defined by

\[
\operatorname{He}_k(z)
=k!\sum_{j=0}^{\lfloor k/2\rfloor}
\frac{(-1)^j z^{k-2j}}{2^j j!(k-2j)!}.
\]

For a multi-index \(\alpha\in\mathbb N^D\), set
\(h_\alpha(z)=\prod_i\operatorname{He}_{\alpha_i}(z_i)/\sqrt{\alpha_i!}\).
Define the explicit finite constant

\[
B_{D,d}:=\sum_{|\alpha|\le d}
\left\|\frac12\nabla^2h_\alpha(0)\right\|_F^2.
\tag{4}
\]

For \(D\ge1,d\ge2\), this constant is positive. The displayed
polynomial formula makes (4) a finite expression in factorials.
For every polynomial \(P\) of degree at most \(d\), evaluated at a
standard \(D\)-dimensional Gaussian \(g\),

\[
\mathbb E[P(g)^2]
\ge
\frac{\|\tfrac12\nabla^2P(0)\|_F^2}{B_{D,d}}.
\tag{5}
\]

To verify (5), expand \(P=\sum_{|\alpha|\le d}p_\alpha h_\alpha\).
Gaussian integration by parts gives orthonormality, so
\(\mathbb E P^2=\sum_\alpha p_\alpha^2\). Cauchy--Schwarz, with
the Frobenius norm on matrices, gives

\[
\left\|\sum_\alpha p_\alpha
 \tfrac12\nabla^2h_\alpha(0)\right\|_F^2
\le \left(\sum_\alpha p_\alpha^2\right)B_{D,d},
\]

which is (5).

For \(t\ge1\), lower features depend on at most \(3t\) independent
Gaussian coordinates, and

\[
\deg Z_a^{(1),t}\le3^{t-1},\qquad
\deg H_a^{(1),t}\le2\cdot3^{t-1}.
\tag{6}
\]

Indeed, (2) makes the next degree at most three times the current
degree bound, starting with degree one at \(t=1\). The lower feature at
time \(t\) uses only \(X,T_1,\ldots,T_{t-1}\).

For the upper features, define integers

\[
b_0=b_1=1,\qquad b_{t+1}=b_t+2b_{t-1},
\quad\text{so that}\quad
b_t=\frac{2^{t+1}+(-1)^t}{3}.
\tag{7}
\]

Then \(\deg Z_a^{(2),t}\le b_t\) and
\(\deg H_a^{(2),t}\le2b_t\). This follows from (3):
\(\deg w_t\le2b_{t-1}\), so the newly available backward term has
degree at most \(b_t+2b_{t-1}\). Since \(G_1=G_0\) on Gaussian
support, the upper source space at \(t\ge1\) has dimension at most
\(3t\). Additional independent unused standard Gaussians can be added
when the actual rank is smaller.

Applying (5) to \(P=\sum_a u_aH_a^{(1),t}\), its preserved quadratic
coefficient matrix has squared Frobenius norm \(u^\top M u/3\).
Applying (5) again to \(P=\sum_a u_aH_a^{(2),t}\), that squared norm
is \(u^\top(S_t\circ S_t)u/3\). Therefore, for every finite \(t\ge1\),
every fixed \(\tau\), and every fixed label vector,

\[
S_t\succeq
\frac{C^{\circ2}}{3B_{3t,\,2\cdot3^{t-1}}},
\qquad
Q_t\succeq
\frac{S_t\circ S_t}{3B_{3t,\,2b_t}}
\succeq
\frac{C^{\circ4}}
 {27B_{3t,\,2\cdot3^{t-1}}^2 B_{3t,\,2b_t}}.
\tag{8}
\]

For the last inequality, if \(S_t\succeq\alpha M\succeq0\), then

\[
S_t\circ S_t-\alpha^2M\circ M
=(S_t-\alpha M)\circ S_t
 +\alpha M\circ(S_t-\alpha M)\succeq0.
\]

Thus (8) is a coefficient-independent finite-step coercivity estimate,
not merely an assertion of a positive determinant.

It does not accumulate sufficiently. Let

\[
\kappa_t=
\frac{\lambda_{\min}(C^{\circ4})}
 {27B_{3t,\,2\cdot3^{t-1}}^2 B_{3t,\,2b_t}}.
\tag{9}
\]

For \(D\ge1,N\ge1\), the one-coordinate Hermite polynomial of degree
\(2N\) contributes

\[
B_{D,2N}\ge
N^2\frac{\binom{2N}{N}}{4^N}
\ge\frac{N^2}{2N+1}\ge\frac N3.
\tag{10}
\]

The middle inequality follows because the largest of the \(2N+1\)
binomial coefficients is at least their average. Since
\(b_t\ge2^{t-1}\), equations (9)--(10) give

\[
0<\kappa_t\le
\lambda_{\min}(C^{\circ4})\,18^{-(t-1)},
\qquad
\sum_{t\ge1}\kappa_t<\infty.
\tag{11}
\]

This is an upper bound on the strength of the particular guarantee
(9), not an upper bound on the actual smallest eigenvalue. Even a
separately proved descent estimate using only these \(\kappa_t\)
would leave a finite total guaranteed contraction. It would not force
arbitrary initial loss below \(1/2\).

## 4. What a fresh Gaussian source does guarantee

Condition on all old upper sources and write the current triple as

\[
G_t=\mathbb E[G_t\mid G_{<t}]+\zeta_t,
\qquad
V_t=\operatorname{Cov}(\zeta_t),
\]

where \(\zeta_t\) is centered Gaussian independent of the old sources.
This representation exists also for singular covariance, by orthogonal
projection of a linear Gaussian representation. The response sum in
(3) is measurable with respect to the old sources, so
\(Z_a^{(2),t}=U_{a,t}+\zeta_{a,t}\) with \(U_t\) measurable there.
For any \(u\in\mathbb R^3\), the second conditional Gaussian-chaos
part of \(\sum_a u_aH_a^{(2),t}\) is

\[
\frac1{\sqrt3}\sum_a u_a(\zeta_{a,t}^2-V_{aa,t}).
\]

It is orthogonal to the constant and linear conditional parts. Wick's
fourth-moment identity therefore gives the exact lower bound

\[
Q_t\succeq\frac23(V_t\circ V_t).
\tag{12}
\]

This does not provide persistent innovations. For example, the actual
initial repeated query has \(G_1=G_0\), so \(V_1=0\), while
\(Q_1=Q_0\succ0\). More generally \(V_t\) is the Gram of the residuals
of the current lower features after orthogonal projection on the span
of all previous lower features. It can be small when consecutive
features are close, even if their current Gram is well conditioned.
No lower bound on these history-projection residuals has been proved.

## 5. Fixed degree in the input is insufficient by itself

At every finite width and every step,

\[
z_i^{(1),t}(x)=a_{i,t}^\top x,\qquad
z_j^{(2),t}(x)=x^\top V_{j,t}x,
\qquad
V_{j,t}=\frac1{\sqrt3}\sum_i W_{ji,t}a_{i,t}a_{i,t}^\top.
\tag{13}
\]

Thus the upper activation is quartic in \(x\), and
\(V_{j,t}\in\operatorname{Sym}(3)\), a six-dimensional coefficient
space. Nevertheless, the six lower coefficient vectors at different
times can span an increasingly large space of neuron coordinates.
Fixed input degree does not bound the query-history dimension of the
initialized matrix. Nor does it bound the distribution or conditioning
of the coefficient matrices in (13).

Here is a direct obstruction to obtaining uniform conditioning solely
from fixed input degree and the preserved Gaussian polynomial terms.
Let \(\xi\sim N(0,I_q)\), where \(q=\operatorname{rank}C\in\{2,3\}\),
and use the vectors \(v_a\) from Section 2. There are explicitly defined
polynomials \(p_m\), with \(p_m(0)=1\), such that

\[
\widetilde Z_{a,m}(x_a)=p_m(\|\xi\|^2)v_a^\top\xi,
\qquad
\widetilde H_{a,m}=\frac{\widetilde Z_{a,m}^2}{\sqrt3},
\qquad
\left\|\mathbb E[\widetilde H_m\widetilde H_m^\top]\right\|_{\rm op}
\longrightarrow0.
\tag{14}
\]

Each preactivation is linear in the input and retains exactly the
original linear Gaussian term. Each feature is a square. Nevertheless,
the entire feature Gram tends to zero.

For completeness, let \(a_m=m^{-1/2}\), \(b_m=64m\), and let
\(T_m\) be the Chebyshev polynomial satisfying
\(T_m(\cos\theta)=\cos(m\theta)\). Set

\[
p_m(r)=
\frac{T_m\bigl((2r-b_m-a_m)/(b_m-a_m)\bigr)}
 {T_m\bigl(-(b_m+a_m)/(b_m-a_m)\bigr)}.
\tag{15}
\]

On \(0\le r\le a_m\), \(|p_m(r)|\le1\), by monotonicity of
\(\cosh(mu)\) in the representation \(T_m(\cosh u)=\cosh(mu)\).
On \(a_m\le r\le b_m\), the numerator has absolute value at most
one. Moreover, for \(0\le u\le1\),
\(\operatorname{arcosh}(1+u)\ge\sqrt u\); this follows from
\(\cosh s\le1+s^2\) for \(0\le s\le1\). Hence the denominator in
(15) has absolute value at least

\[
\frac12\exp\!\left(m^{1/4}/\sqrt{32}\right).
\tag{16}
\]

For \(r\ge b_m\), using \(T_m(z)\le(2z)^m\) for \(z\ge1\) gives

\[
|p_m(r)|^4
\le \left(\frac{4r}{b_m-a_m}\right)^{4m}
\le \left(\frac r{8m}\right)^{4m}
\le e^{3r/16}.
\tag{17}
\]

For the last inequality, write \(r/(8m)=8r/(64m)\), apply
\(\log s\le s-1\), and use
\(4\log8-4<8\le r/(8m)\).

Now \(R=\|\xi\|^2\) has a density proportional to
\(r^{q/2-1}e^{-r/2}\). Split
\(\mathbb E[R^2p_m(R)^4]\) over the three intervals just considered.
The first part is at most \(a_m^2\to0\); the second part is at most
\(16e^{-4m^{1/4}/\sqrt{32}}\mathbb E R^2\to0\); and (17) bounds the
last part by a constant times

\[
\int_{64m}^{\infty}r^{q/2+1}e^{-5r/16}\,dr\longrightarrow0.
\]

Finally, for \(u\in\mathbb R^3\),

\[
\mathbb E\left[\left(\sum_a u_a\widetilde H_{a,m}\right)^2\right]
\le \frac{\|u\|_1^2}{3}\mathbb E[R^2p_m(R)^4]
\le \|u\|^2\mathbb E[R^2p_m(R)^4],
\]

which proves (14). Again, these are admissible polynomial constructions,
not demonstrated Euler trajectories. They isolate the information
missing from the proposed generic source-polynomial argument.

## 6. Remaining proof obligation for fixed-step hitting

At a fixed state, differentiation of the finite-network forward map
gives the positive semidefinite sample tangent matrix

\[
\begin{aligned}
K_{ab,t}={}&Q_{ab,t}
+\mathbb E_2[\Delta_a^{(2),t}\Delta_b^{(2),t}]\,S_{ab,t}\\
&+C_{ab}\mathbb E_1[\Delta_a^{(1),t}\Delta_b^{(1),t}],
\qquad K_t\succeq Q_t.
\end{aligned}
\tag{18}
\]

Each additional term is a Schur product of Gram matrices. A
simultaneous Euler update gives an exact finite polynomial expansion

\[
\mathcal L_{t+1}
=\mathcal L_t-\frac{2\tau}{3}r_t^\top K_t r_t
 +\tau^2\mathcal R_t(\tau).
\tag{19}
\]

Here the state is fixed when forming the polynomial remainder. Its
coefficients are finite population moments for every fixed finite
unrolling. The forward output has total parameter degree seven, so
the loss after one update has degree at most fourteen in this local
step parameter. No time-uniform bound on \(\mathcal R_t\) follows
from (8).

The requested conclusion still requires control on the actual reachable
states strong enough to supply both accumulated useful curvature and
one constant step size whose remainder is controlled until hitting.
For instance, a non-summable usable lower bound replacing (9), together
with a compatible uniform bound in (19), would suffice. Alternatively,
one could prove another mechanism that forces hitting without such a
Gram bound. Finite-step positive definiteness, the summable explicit
bound (9), the fresh-source inequality (12), and the fixed input degree
(13) do not supply either missing estimate.
