# Exact Euler tail growth in an admissible three-input model

This is a continuation of the same fitting study, with inherited context
from SOURCE_ROUTE.md. It is not an isolated new attempt. Its scientific
inputs are only that report and
studies/three_input_explicit_tp_geometry_20261016/RESULT.md; the
arguments below are new derivations from the latter's exact recursion.
No other route, study, population-flow assumption, frozen-layer model,
or stochastic experiment is used.

The main result is an exact highest-degree coefficient recursion in the
actual two-hidden-layer Euler program. It gives factorial lower bounds
on hidden-feature moments and the first-layer update norm. A second result proves a quantitative
“fit or cross a label” alternative before the first positive residual.
Neither result disproves the requested existence of some constant step
size and finite fitting time.

## 1. Model and scope

Take the admissible orthogonal input triple \(x_a=e_a\in\mathbb R^3\),
\(a=1,2,3\), so \(C=I_3\). The finite network is

\[
z_a^{(1)}=Ax_a,\qquad
h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,\qquad
z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,\qquad
f_a=w^\top h_a^{(2)}/n.
\]

The initial entries of \(A\) and \(W\) are independent Gaussians of
variances \(1\) and \(1/n\), respectively, and \(w_0=0\). The loss is
\(\mathcal L_t=\|f_t-y\|^2/3\), and \(r_t=f_t-y\). With
\(\tau=2h/3>0\), all blocks are updated simultaneously by

\[
\begin{aligned}
w_{t+1}&=w_t-\tau\sum_a r_{a,t}h_a^{(2),t},\\
W_{t+1}&=W_t-\frac{\tau}{n}\sum_a
 r_{a,t}\delta_a^{(2),t}h_a^{(1),t\top},\\
A_{t+1}&=A_t-\tau\sum_a r_{a,t}\delta_a^{(1),t}x_a^\top,
\end{aligned}
\]

where
\(\delta_a^{(2)}=2wz_a^{(2)}/\sqrt3\) and
\(\delta_a^{(1)}=2z_a^{(1)}W^\top\delta_a^{(2)}/\sqrt3\).
Capital letters denote the population coordinates in the exact finite
source program. Define

\[
S_{aa,t}:=\mathbb E_1[(H_a^{(1),t})^2],
\qquad
Y:=\sum_a y_a.
\]

The lower Gaussian roots \(X_1,X_2,X_3\) are independent standard
Gaussians. All lower transpose sources \(T\) are jointly Gaussian
and independent of \(X\). Source expectations below mean exact Wick
evaluation at each fixed finite unrolling.

Use distinct formal forward sources \(G_{a,t}\) even for repeated
calls. At the first repeated call \(G_{a,1}=G_{a,0}\) on Gaussian
support. Formal source derivatives are taken before restriction to
that support, exactly as specified in the source result.

## 2. The same-time source term is an exact cubic term

The upper recursion has the form

\[
Z_a^{(2),t}
=G_{a,t}+\sum_{s<t,b}d_{a,b,s,t}\Delta_b^{(2),s},
\qquad
w_t=-\tau\sum_{s<t,b}r_{b,s}H_b^{(2),s},
\qquad
\Delta_a^{(2),t}=\frac2{\sqrt3}w_tZ_a^{(2),t},
\tag{1}
\]

with deterministic scalar coefficients \(d_{a,b,s,t}\). Therefore
\(w_t\) is independent of the *formal variable* \(G_{b,t}\), and

\[
\partial_{G_{b,t}}\Delta_a^{(2),t}
=\frac2{\sqrt3}w_t\,\mathbf1_{a=b}.
\tag{2}
\]

The lower transpose recursion thus gives

\[
B_{a,t}
=T_{a,t}
 +\frac2{\sqrt3}\mathbb E_2[w_t]H_a^{(1),t}
 +\sum_{s<t,b}c_{a,b,s,t}H_b^{(1),s},
\tag{3}
\]

where the coefficients in the last sum include both older source
responses and the trained-matrix memory terms. The middle term is
present in the actual trained network; it is not a modification of its
updates. Since \(C=I_3\),

\[
\begin{aligned}
Z_a^{(1),t+1}
&=Z_a^{(1),t}
-\frac{2\tau}{\sqrt3}r_{a,t}Z_a^{(1),t}B_{a,t}\\
&=Z_a^{(1),t}
-\frac{4\tau}{3\sqrt3}r_{a,t}\mathbb E_2[w_t]
       (Z_a^{(1),t})^3\\
&\quad-\frac{2\tau}{\sqrt3}r_{a,t}Z_a^{(1),t}
 \left(T_{a,t}+\sum_{s<t,b}c_{a,b,s,t}H_b^{(1),s}\right).
\end{aligned}
\tag{4}
\]

The presence of this cubic term is the source of the moment bounds.

## 3. Exact leading coefficient, including sign changes

For \(t\ge1\), let \(d_t=3^{t-1}\), and let \(c_{a,t}\) be the
coefficient of the pure monomial \(X_a^{d_t}\) in the lower formal
polynomial \(Z_a^{(1),t}\). Every lower preactivation has total source
degree at most \(d_t\): at the next step, (3)--(4) multiply it by
fields of degree at most \(2d_t\). This starts from
\(Z_a^{(1),1}=X_a\).

At time two, the supplied exact formula gives

\[
c_{a,2}
=-\frac{4\tau^2}{9}r_{a,1}(Y+2y_a),
\qquad
r_1=\tau Q_0y-y,
\qquad
(Q_0)_{aa}=1,\quad (Q_0)_{ab}=\frac{11}{27}\ (a\ne b).
\tag{5}
\]

For \(t\ge2\), every old feature in the last sum of (3) has degree
at most \(2d_{t-1}<2d_t\). Its contribution to (4) consequently has
degree strictly below \(3d_t=d_{t+1}\). The transpose source itself
has degree one and also cannot contribute at degree \(3d_t\).
The only possible contribution to the pure monomial
\(X_a^{3d_t}\) is therefore the cubic term in (4). This proves the
exact identity

\[
c_{a,t+1}
=-\frac{4\tau}{3\sqrt3}r_{a,t}\mathbb E_2[w_t]\,c_{a,t}^3,
\qquad t\ge2.
\tag{6}
\]

The identity remains valid if either side vanishes. It imposes no sign
condition on labels, residuals, or readout means.

The pure \(X_a^{2d_t}\) coefficient of
\(H_a^{(1),t}=(Z_a^{(1),t})^2/\sqrt3\) is
\(c_{a,t}^2/\sqrt3\). There are no terms of higher total degree.
Project onto the normalized probabilists' Hermite polynomial
\(\operatorname{He}_{2d_t}(X_a)/\sqrt{(2d_t)!}\). Because \(X_a\)
is independent of all other lower roots and transpose sources,
Hermite orthogonality kills every term of lower degree in \(X_a\).
The projection coefficient is
\(c_{a,t}^2\sqrt{(2d_t)!}/\sqrt3\). Squaring that one coefficient
in the Gaussian \(L^2\) expansion proves

\[
S_{aa,t}\ge\frac{(2d_t)!}{3}|c_{a,t}|^4.
\tag{7}
\]

Thus (6)--(7) are actual-model moment estimates unaffected by signs
or cancellation among lower-order polynomial terms.

For example, suppose \(c_{a,2}\ne0\) and
\[
|r_{a,s}\mathbb E_2[w_s]|\ge\rho>0
\qquad\text{for every }s\ge2
\tag{8}
\]
along a putative infinite trajectory. Set
\(\gamma=4\tau\rho/(3\sqrt3)>0\). Iteration of (6) gives, with
\(D=3^{t-2}\),
\[
|c_{a,t}|
\ge |c_{a,2}|^D\gamma^{(D-1)/2},
\qquad
S_{aa,t}\ge
\frac{(6D)!}{3\gamma^2}
       \bigl(\gamma^2|c_{a,2}|^4\bigr)^D
\longrightarrow\infty.
\tag{9}
\]
For the limit, the last \(3D\) factors in \((6D)!\) are at least
\(3D\), so \((6D)!\ge(3D)^{3D}\), which dominates any fixed
exponential in \(D\).

Assumption (8) is explicit. The argument does not prove it on all
nonfitting trajectories. Also, divergence of \(S_{aa,t}\) alone is
not divergence of prediction loss: after signs change, the readout
can have cancellations that (7) does not bound.

## 4. Positivity before any output crosses its label

Now assume \(y_a>0\) for all \(a\). Consider an interval of steps
on which every residual is nonpositive. The following facts hold
through the states reached by those updates:

1. Every response polynomial has nonnegative coefficients in its
   named sources.
2. Every entry of the within-layer Gaussian source covariance
   matrices is nonnegative.

Here a coefficientwise comparison is a statement about polynomial
coefficients, not a pointwise inequality between random variables.
Both assertions follow together by induction. At initialization the
lower root covariance is \(I_3\), and the upper covariance has diagonal
one and off-diagonal \(1/3\). All initial field coefficients are
nonnegative. Every update coefficient \(-\tau r_{a,t}\) is
nonnegative on the interval under consideration. Products, squares,
and formal derivatives preserve nonnegative coefficients. Wick
expectations of polynomials with nonnegative coefficients are
nonnegative when all covariance entries are nonnegative, since
each Wick pairing is a product of such entries. Consequently all
new covariance blocks, source-response coefficients, and memory
coefficients in both orientations are nonnegative. This proves the
induction, including singular or repeated sources.

In particular, \(w_t\) retains its time-one summand and
\[
\mathbb E_2[w_t]\ge
\mathbb E_2[w_1]=\frac{\tau Y}{\sqrt3}.
\tag{10}
\]
At a step \(t\ge1\) with \(-r_{a,t}\ge\varepsilon>0\), (4) consequently
retains, coefficientwise, the cubic contribution
\[
\beta\,(Z_a^{(1),t})^3,
\qquad
\beta:=\frac{4\tau^2\varepsilon Y}{9}>0.
\tag{11}
\]
Other steps with nonpositive residuals retain every existing
monomial with at least its previous coefficient.

If sample \(a\) has had \(m\) steps with indices at least one satisfying
\(-r_{a,t}\ge\varepsilon\), its subsequent lower preactivation
therefore contains the monomial
\[
\beta^{(3^m-1)/2}X_a^{3^m}.
\tag{12}
\]
All fourth-moment terms are nonnegative, so, with \(d=3^m\),
\[
S_{aa,t}\ge
\frac13\beta^{2(d-1)}\mathbb E[X_a^{4d}]
=\frac13\beta^{2(d-1)}(4d-1)!!.
\tag{13}
\]
Here \((4d-1)!!\) is the product of the positive odd integers up to
\(4d-1\). The Gaussian moment formula follows by repeated one-variable
integration by parts. Unlike (7), estimate (13) uses the
nonnegative-coefficient phase.

There is also a lower bound on the actual output during this phase.
The upper polynomial \(Z_a^{(2),t}\) retains the summand
\(G_{a,t}\), while
\[
w_t\ \succeq_{\rm coeff}\
\frac{\tau}{\sqrt3}\sum_b y_bG_{b,0}^2.
\]
Wick evaluation gives
\[
\begin{aligned}
f_{a,t}
&\ge\frac{\tau}{3}\sum_b y_b
       \mathbb E_2[G_{b,0}^2G_{a,t}^2]\\
&=\frac{\tau}{3}\sum_b y_b
 \left(S_{aa,t}
       +2\operatorname{Cov}(G_{b,0},G_{a,t})^2\right)\\
&\ge\frac{\tau Y}{3}S_{aa,t}.
\end{aligned}
\tag{14}
\]
The identity uses
\(\operatorname{Var}(G_{b,0})=1\) and
\(\operatorname{Var}(G_{a,t})=S_{aa,t}\).

## 5. A quantitative fit-or-crossing alternative

Continue to assume \(y_a>0\), and write \(y_{\max}=\max_a y_a\).
Set
\[
\varepsilon=\frac1{\sqrt2},\qquad
\beta=\frac{4\tau^2Y}{9\sqrt2},\qquad
F_m:=\frac{\tau Y}{9}
 \beta^{2(3^m-1)}(4\cdot3^m-1)!!.
\tag{15}
\]
For every fixed \(\tau>0\), \(F_m\to\infty\). To see this, put
\(d=3^m\) and keep the last \(d\) factors in the double factorial:
\[
F_m\ge
\frac{\tau Y}{9\beta^2}(2\beta^2d)^d\longrightarrow\infty.
\tag{16}
\]
Define the finite integer
\[
m_*:=\min\{m\ge0:F_m>y_{\max}\},
\qquad K_*:=3m_*+1.
\tag{17}
\]

For the exact population Euler trajectory, at least one of the
following events occurs at some step \(1\le t\le K_*\):

- \(\mathcal L_t\le1/2\);
- \(f_{a,t}>y_a\) for at least one sample \(a\).

For a proof, suppose neither event occurs through \(K_*\). Then
every residual is nonpositive. At each step
\(s=1,\ldots,K_*-1\), the inequality
\(\|r_s\|^2>3/2\) implies that some sample has
\(-r_{a,s}>1/\sqrt2\). Among the \(3m_*\) selected sample indices,
one sample is selected at least \(m_*\) times. Apply (12)--(14)
to its first \(m_*\) selected steps; later nonpositive-residual
updates preserve that monomial. At time \(K_*\) this yields
\[
f_{a,K_*}\ge F_{m_*}>y_{\max}\ge y_a,
\]
contradicting the absence of the second event. For \(m_*=0\),
(14) and \(S_{aa,1}=1\) give the same contradiction directly.

This alternative has an unusual small-step scale. For fixed positive
labels, as \(\tau\downarrow0\), one may choose
\[
m=\left\lceil\log_3(\beta^{-2})\right\rceil.
\]
For sufficiently small \(\tau\), this integer is nonnegative,
\(3^m\ge\beta^{-2}\), and (16) gives
\[
F_m\ge\frac{\tau Y}{9\beta^2}2^{3^m}>y_{\max},
\]
because \(\tau/\beta^2\) is a positive constant times \(\tau^{-3}\).
Consequently
\[
K_*\le12\log_3(1/\tau)+O_y(1),
\qquad
hK_*=\frac{3\tau}{2}K_*\longrightarrow0.
\tag{18}
\]

This is not an assumption about a population flow or an interchange
of limits. For each individual \(\tau>0\), the number \(K_*\) is
finite, and every population quantity is the limit of that fixed
finite program. Equation (18) compares those independently defined
finite programs.

The phase starts nontrivially for sufficiently small \(\tau\):
\(f_1=\tau Q_0y\), so every \(r_{a,1}<0\) when
\[
0<\tau<\min_a\frac{y_a}{(Q_0y)_a}.
\]
If \(\|y\|^2/3>1/2\), then also
\(\mathcal L_1>1/2\) for sufficiently small \(\tau\), by its explicit
quadratic formula. Thus the alternative describes departure from a
real initial underfitting phase, not only a formally imposed condition.

## 6. The actual first-layer gradient cannot vanish under the same condition

The coefficient calculation also controls an actual update norm. Define
the first-layer contribution in the \(\tau\)-time normalization by
\[
\begin{aligned}
e_{A,t}
&:=\lim_{n\to\infty}\frac1n
 \left\|\frac{A_{t+1}-A_t}{\tau}\right\|_F^2\\
&=\sum_{a,b}r_{a,t}r_{b,t}C_{ab}
       \mathbb E_1[\Delta_a^{(1),t}\Delta_b^{(1),t}]
 =\sum_a r_{a,t}^2\mathbb E_1[(\Delta_a^{(1),t})^2].
\end{aligned}
\tag{19}
\]
The final equality uses \(C=I_3\). The existence and identification
of this finite-stage limit follow from the same exact polynomial
pairing rule as all preceding moments. In the physical loss
normalization, the first-layer mobility is \(n\), and
\[
\nabla_A\mathcal L_t
=\frac{2}{3n}\sum_a r_{a,t}\delta_a^{(1),t}x_a^\top,
\qquad
\lim_{n\to\infty}n\|\nabla_A\mathcal L_t\|_F^2
=\frac49e_{A,t}.
\]
This verifies the normalization of the gradient contribution.

For \(t\ge2\), the only degree-\(3d_t\) term in
\(\Delta_a^{(1),t}=2Z_a^{(1),t}B_{a,t}/\sqrt3\) comes from the
same-time feature in (3). Its pure \(X_a^{3d_t}\) coefficient is
\[
\frac4{3\sqrt3}\mathbb E_2[w_t]\,c_{a,t}^3.
\]
By (6), the corresponding coefficient of
\(r_{a,t}\Delta_a^{(1),t}\) is \(-c_{a,t+1}/\tau\).
Projection onto
\(\operatorname{He}_{3d_t}(X_a)/\sqrt{(3d_t)!}\), as in the proof
of (7), now gives
\[
e_{A,t}
\ge r_{a,t}^2\mathbb E_1[(\Delta_a^{(1),t})^2]
\ge \frac{(3d_t)!}{\tau^2}|c_{a,t+1}|^2.
\tag{20}
\]
No coefficient positivity or residual sign assumption is used.

Under precisely the assumptions in (8)--(9), iteration of (6)
therefore yields
\[
e_{A,t}\ge
\frac{(3d_t)!}{\tau^2\gamma}
 \bigl(\gamma|c_{a,2}|^2\bigr)^{d_t}
\longrightarrow\infty.
\tag{21}
\]
For example, \((3d_t)!\ge d_t^{2d_t}\), so the factorial dominates
the fixed exponential factor in (21). Thus this case excludes a
vanishing-gradient stall in the actual model, not only bounded
hidden-feature moments.

An eventual version follows from the same recursion. If, for some
\(t_0\ge2\), \(c_{a,t_0}\ne0\) and
\[
|r_{a,t}\mathbb E_2[w_t]|\ge\rho>0
\qquad(t\ge t_0),
\]
then (20) again implies \(e_{A,t}\to\infty\). In particular, this
applies if \(r_{a,t}\) and \(\mathbb E_2[w_t]\) converge to nonzero
limits and a nonzero coefficient \(c_{a,t_0}\) survives at some
sufficiently late time. The surviving-coefficient condition is
necessary for this argument: a zero factor in (6) annihilates this
particular highest-degree coefficient permanently.

Since the total mobility-weighted squared gradient is the sum of
nonnegative block contributions, divergence of its first-layer
contribution rules out convergence of the total gradient to zero.
It does not establish loss decrease for explicit Euler, nor does it
exclude a stall where the readout mean tends to zero, the selected
residual tends to zero, or the retained coefficient was annihilated.

## 7. What is and is not established

Equations (5)--(7) track an actual high-degree Gaussian mode through
arbitrary sign changes. Under the additional lower bound (8), its
hidden-feature moment and actual first-layer gradient contribution
diverge, by (9) and (21). This supplies a precise obstruction both
to uniformly bounded moments and to a vanishing-gradient stall while
the indicated residual and readout mean stay away from zero and the
specified coefficient survives.

For positive labels, equations (15)--(18) prove that either the target
is reached or at least one output crosses its label after only
\(O_y(\log(1/\tau))\) steps as the step shrinks. Thus a long initial
phase with all outputs below their labels and loss above the target
cannot persist at a fixed positive physical time.

Crossing a label is not failure to fit. It may occur with loss already
below the target, or it may be followed by a later successful iterate.
After a residual becomes positive, coefficient positivity is no
longer available, and (13)--(14) are not asserted. Even the
sign-independent hidden-moment estimate (7) does not bound prediction
loss in the presence of signed-readout cancellations.

Accordingly, no choice of labels has been shown here to fail for
every constant \(h>0\) and every finite \(K\). The target's existential
step size could depend on the labels and could exploit a particular
finite iterate. Ruling out a chosen step size, or even ruling out a
well-behaved limit along all refining meshes, would not rule out that
possibility. The present results supply exact actual-model constraints
and leave that quantifier gap open.
