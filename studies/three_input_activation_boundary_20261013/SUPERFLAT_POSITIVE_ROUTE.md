# Strictly increasing superflat activations: a positive Gaussian theorem

This is an internally checked proof for a class of two-hidden-layer activations.
It includes an explicit nonlinear pair whose derivatives are positive
everywhere, so no neuron is exactly frozen by a plateau. The result gives
infinite-time fitting from the actual Gaussian initialization, for arbitrary
fixed labels and every fixed finite nonparallel dataset. It is not a result
for tanh or for the original bounded-strip analytic class. The complete
same-study check is in SUPERFLAT_POSITIVE_AUDIT.md; this is not promotion.

## Statement

Fix \(m\ge2\) unit vectors \(x_1,\ldots,x_m\in\mathbb R^d\), no two parallel
(including antiparallel), and arbitrary fixed \(y\in\mathbb R^m\).
Their span need not have dimension \(m\).

Assume the first activation \(\sigma\) is odd and \(C^\infty\), has
\(\sigma'>0\), limits \(\sigma(\pm\infty)=\pm1\), and bounded derivative.
Write \(M_1=\sup\sigma'\) and
\[
\delta_R=\sup_{|z|\ge R}\sigma'(z).
\]
Require
\[
\frac{\log\log(1/\delta_R)}{R^2}\longrightarrow\infty.
\tag{1}
\]
The logarithms are used only for large \(R\), when \(\delta_R<e^{-1}\).

Assume the second activation \(\psi\) is odd and \(C^\infty\), with
\(\psi'>0\), its derivative even and nonincreasing on \([0,\infty)\), and
\[
\frac{\psi(R)}{\psi'(R)}\le C_\psi(1+R)\quad(R\ge0)
\tag{2}
\]
for some finite \(C_\psi>0\). Thus \(M_2:=\psi'(0)\) is a global Lipschitz
constant.

For \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\), define
\[
\begin{aligned}
z_a^{(1)}&=Ax_a,& U_a&=\sigma(z_a^{(1)}),\\
z_a^{(2)}&=WU_a,& H_a&=\psi(z_a^{(2)}),\\
f_a&=w^\top H_a/n,& r&=f-y,\qquad
\mathcal L=\|r\|_2^2/m.
\end{aligned}
\tag{3}
\]
Set \(U=[U_1,\ldots,U_m]\), \(H=[H_1,\ldots,H_m]\).
Unit inputs act directly through \(A\), without an additional \(1/\sqrt d\).
With block mobilities \((n,1,n)\), the flow is
\[
\begin{aligned}
\dot w&=-\frac2mHr,\\
\dot W&=-\frac{2}{mn}\sum_a r_a(w\odot\psi'(z_a^{(2)}))U_a^\top,\\
\dot A&=-\frac2m\sum_a r_a
 [\sigma'(z_a^{(1)})\odot W^\top(w\odot\psi'(z_a^{(2)}))]x_a^\top.
\end{aligned}
\tag{4}
\]
Initially, \(A_{jk}\) are independent \(N(0,1)\), \(W_{ij}\) are independent
\(N(0,1/n)\), the matrices are independent, and \(w=0\).

**Theorem.** There are \(C,c,S>0\), depending on the fixed data,
labels, and activations, but not on width, such that with probability at least
\(1-Ce^{-cn}\),
\[
\mathcal L_n(t)\le C\mathcal L_0e^{-ct}\quad\text{for every }t\ge0,
\qquad \mathcal L_0=\|y\|_2^2/m,
\tag{5}
\]
and
\[
\int_0^\infty
\left(\|\dot A\|_F^2/n+\|\dot W\|_F^2+\|\dot w\|_2^2/n\right)^{1/2}dt
\le S.
\tag{6}
\]
At each width on this event, the parameters converge to finite limits and
the limiting loss is zero. In particular
\[
\lim_{n\to\infty}\mathbb P\{\mathcal L_n(\infty)=0\}=1.
\tag{7}
\]
The constants may be extremely poor; the assertion is qualitative with a
width-independent positive rate for each fixed problem.

An explicit nonlinear pair, for any fixed \(0<\alpha<1\), is
\[
\sigma(z)=c_\sigma\int_0^z e^{-e^{u^4}}du,\qquad
c_\sigma=\left(\int_0^\infty e^{-e^{u^4}}du\right)^{-1},
\qquad
\psi(z)=\frac{z}{(1+z^2)^{\alpha/2}}.
\tag{8}
\]
The proof below first treats the stated class, then verifies (8).

The mechanism is a closed bootstrap. Rare Gaussian first-layer rows are
selected inside finitely many sign cells. Their retained mass supplies a
feature Gram lower bound. This gives a finite total parameter path length.
The superflat first derivative makes the selected rows' resulting motion
smaller than the displacement needed to invalidate their Gram lower bound.
The protection radius is fixed before width tends to infinity.

## Energy and the Gaussian initialization

If \(y=0\), the initialized flow is stationary with zero loss and the theorem
is immediate. Assume henceforth \(\mathcal L_0>0\).
The exact energy identity and mobility arclength are
\[
-\dot{\mathcal L}
=\|\dot A\|_F^2/n+\|\dot W\|_F^2+\|\dot w\|_2^2/n,\qquad
s(t)=\int_0^t\sqrt{-\dot{\mathcal L}(u)}du.
\tag{9}
\]
Integrating each block's speed gives
\[
\begin{aligned}
s(t)&\le\sqrt{t\mathcal L_0},&
\|w(t)\|_2/\sqrt n&\le s(t),\\
\|W(t)\|_{\mathrm{op}}&\le\|W(0)\|_{\mathrm{op}}+s(t),&
\|A(t)-A(0)\|_F/\sqrt n&\le s(t).
\end{aligned}
\tag{10}
\]
These finite-interval bounds also prove global finite-width existence: the
smooth finite-dimensional vector field cannot cease to exist while the
parameters stay in a bounded set on every finite interval.

We will repeatedly use the following elementary concentration fact.
Independent centered variables with
\(\mathbb E e^{h|X_i|}\le M\), uniformly in \(i\), satisfy, for each fixed
\(\varepsilon>0\),
\[
\mathbb P\{|n^{-1}\textstyle\sum_iX_i|>\varepsilon\}
\le2e^{-c_\varepsilon n}.
\tag{11}
\]
To check this, for \(|t|\le h/2\), the Taylor remainder bound gives
\[
\mathbb E e^{tX_i}
\le1+\tfrac12t^2\mathbb E[X_i^2e^{h|X_i|/2}]
\le e^{C_hMt^2}.
\]
The last expectation is bounded by a constant times \(M/h^2\), since
the function \(u^2e^{-hu/2}\) is bounded. Multiply these bounds, apply Markov's
inequality, and choose a positive \(t\le\min(h/2,\varepsilon/(2C_hM))\).
The negative tail uses \(-t\).
Uncentered variables with a uniform exponential absolute moment also satisfy
this hypothesis after centering, with changed constants. All uses below are
for a fixed tolerance independent of \(n\).

The sign vectors
\[
(\operatorname{sgn}(v^\top x_a))_{a=1}^m,\qquad
v^\top x_a\ne0\ \text{for every }a,
\tag{12}
\]
span \(\mathbb R^m\). Indeed, in \(x_a^\perp\) choose a point outside all
the other hyperplanes. The excluded intersections are finitely many proper
linear subspaces because no two inputs are parallel. Perturbing to either
side changes just sign \(a\), so the difference of two sign vectors is
\(2e_a\). This holds for each \(a\).

For a standard Gaussian row \(g\), put
\[
u(g)=(\sigma(g^\top x_a))_{a=1}^m,\qquad Q_0=\mathbb E[u(g)u(g)^\top].
\]
Then \(Q_0\) is positive definite: every nonzero vector has nonzero pairing
with some sign vector, and \(u(g)\) tends to that sign vector along a ray in
its cell. The pairing is nonzero at a finite point and on an open
neighborhood; that neighborhood has positive Gaussian probability.
Write \(\lambda_U=\lambda_{\min}(Q_0)>0\).
Boundedness of \(\sigma\), (11), and a union bound over the fixed matrix
entries show, except with probability \(C_0e^{-c_0n}\),
\[
\left\|U(0)^\top U(0)/n-Q_0\right\|_{\mathrm{op}}\le\lambda_U/2.
\tag{13}
\]

Conditionally on \(A(0)\), the rows of \(W(0)U(0)\) are independent centered
Gaussian vectors of covariance \(Q=U(0)^\top U(0)/n\). On (13),
\(\lambda_{\min}(Q)\ge\lambda_U/2\) and
\(\lambda_{\max}(Q)\le\operatorname{tr}Q\le m\).
Their density on \([-1,1]^m\) is at least
\[
c_{\mathrm{cube}}=(2\pi m)^{-m/2}e^{-m/\lambda_U}>0.
\]
Oddness makes the cross integrals over this cube vanish, hence
\[
\mathbb E[\psi(Z)\psi(Z)^\top\mid A(0)]
\succeq c_{\mathrm{cube}}\,2^{m-1}
\left(\int_{-1}^1\psi(u)^2du\right)I_m=:2\kappa_H I_m,
\tag{14}
\]
where \(\kappa_H>0\). All entries have uniform exponential absolute moments:
\[
|\psi(Z_a)\psi(Z_b)|\le \frac{M_2^2}{2}(Z_a^2+Z_b^2),\qquad
\mathbb E e^{h|\psi(Z_a)\psi(Z_b)|}\le(1-2hM_2^2)^{-1/2}
\]
for \(0<h<(2M_2^2)^{-1}\), by Cauchy--Schwarz and the Gaussian
one-dimensional square moment formula; \(Q_{aa}\le1\).
Thus conditional application of (11) gives
\[
H(0)^\top H(0)/n\succeq\kappa_H I_m
\tag{15}
\]
except with probability \(Ce^{-cn}\), with constants uniform over (13).

We may also impose \(\|W(0)\|_{\mathrm{op}}\le B_0=8\) at exponential
probability cost. A \(1/4\)-net of the unit sphere has at most \(9^n\) points,
by disjoint-ball volume comparison. For each fixed unit pair \(u,v\),
\(u^\top W(0)v\sim N(0,1/n)\), so
\(\mathbb P\{|u^\top W(0)v|>4\}\le2e^{-8n}\).
The union bound over two nets and
\(\|W(0)\|_{\mathrm{op}}\le2\max_{\mathrm{nets}}|u^\top W(0)v|\)
give failure probability at most \(2e^{-(8-2\log9)n}\).
We henceforth work on this event and (15). Their constants were chosen
independently of the later radius \(R\).

## A fixed early loss drop

For \(u=\sqrt{t\mathcal L_0}\), Lipschitz bounds and (10) give
\[
\begin{aligned}
\|U(t)-U(0)\|_F/\sqrt n&\le M_1\sqrt m\,u,\\
\|H(t)-H(0)\|_F/\sqrt n
&\le M_2\sqrt m\,[(B_0+u)M_1+1]u,\\
\|H(t)\|_F/\sqrt n&\le M_2\sqrt m\,(B_0+u).
\end{aligned}
\tag{16}
\]
The middle estimate uses
\(WU-W(0)U(0)=W(U-U(0))+(W-W(0))U(0)\).
It follows that
\[
\left\|\frac{H(t)^\top H(t)-H(0)^\top H(0)}n\right\|_{\mathrm{op}}
\le M_2^2m(2B_0+u)[(B_0+u)M_1+1]u.
\tag{17}
\]
Choose \(T>0\) so this is at most \(\kappa_H/2\) for \(0\le t\le T\).
This choice depends only on the fixed data, labels, and activations.
The head contribution to the tangent Gram is therefore at least
\(\kappa_H I_m/2\) on this interval, and all other contributions are positive
semidefinite. Consequently
\[
\mathcal L(T)\le\mathcal L_0 e^{-2\kappa_H T/m}.
\tag{18}
\]
Monotonicity then gives, for every \(t\ge T\),
\[
\|f(t)\|_2\ge\|y\|_2-\|r(t)\|_2
\ge \beta:=\sqrt{m\mathcal L_0}(1-e^{-\kappa_H T/m})>0.
\tag{19}
\]
Both \(T,\beta\) are independent of \(R,n\). Put \(s_T=\sqrt{T\mathcal L_0}\).

## Estimates while the first-feature Gram has a gap

Temporarily work on any interval starting at zero where
\[
Q_U(t):=U(t)^\top U(t)/n\succeq\gamma I_m
\tag{20}
\]
for a fixed \(\gamma>0\). This will be proved by bootstrap, not assumed in the
theorem. Let \(B=\|W\|_{\mathrm{op}}\), \(q=\|w\|_2/\sqrt n\).
The tangent Gram \(K\), the Jacobian of \(f\) times the mobility matrix times
its transpose, satisfies
\[
\dot r=-2Kr/m,\qquad -\dot{\mathcal L}=4r^\top Kr/m^2.
\tag{21}
\]
For its second-matrix contribution,
\[
v^\top K_Wv
=\frac1n\sum_iw_i^2
(v\odot\psi'(z_i^{(2)}))^\top Q_U(v\odot\psi'(z_i^{(2)})),
\]
where \(z_i^{(2)}=(z_{ia}^{(2)})_{a=1}^m\). Thus
\[
K\succeq K_W\succeq
\gamma\,\operatorname{diag}_a\left(\frac1n\sum_iw_i^2
\psi'(z_{ia}^{(2)})^2\right).
\tag{22}
\]

For samples \(a,b\), put \(R_i=\max(|z_{ia}^{(2)}|,|z_{ib}^{(2)}|)\).
The top activation assumptions imply
\[
\frac{|\psi(z_{ib}^{(2)})|}{\psi'(z_{ia}^{(2)})}
\le\frac{\psi(R_i)}{\psi'(R_i)}
\le C_\psi(1+R_i).
\]
Since \(\|z_a^{(2)}\|_2^2/n\le B^2\), this gives
\[
\frac1n\sum_i\left(
\frac{\psi(z_{ib}^{(2)})}{\psi'(z_{ia}^{(2)})}\right)^2
\le4C_\psi^2(1+B^2).
\tag{23}
\]
Cauchy--Schwarz in
\[
f_b=\frac1n\sum_i[w_i\psi'(z_{ia}^{(2)})]\,
\frac{\psi(z_{ib}^{(2)})}{\psi'(z_{ia}^{(2)})}
\]
and a choice of \(b\) with \(|f_b|\ge\|f\|_2/\sqrt m\) show that, for \(t\ge T\),
\[
K(t)\succeq\frac{\gamma\beta^2}{4mC_\psi^2(1+B(t)^2)}I_m.
\tag{24}
\]
All denominators are positive.

For \(\ell=\sqrt{\mathcal L}>0\), equations (9), (21), and (24) yield
\[
-\frac{d\ell}{ds}
=\frac{\dot s}{2\ell}
\ge\frac{\beta\sqrt\gamma}{2mC_\psi\sqrt{1+B(t)^2}}
\ge\frac{\beta\sqrt\gamma}{2mC_\psi(1+B_0+s)}.
\tag{25}
\]
Here \(\dot s>0\) follows from the same estimates, so the change of clock is
valid. Integrating from \(T\) and using \(\ell\ge0\) gives
\[
s(t)\le S_\gamma:=(1+B_0+s_T)
\exp\left(\frac{2mC_\psi\sqrt{\mathcal L_0}}{\beta\sqrt\gamma}\right).
\tag{26}
\]
For \(t\le T\) the bound follows from (10). If zero loss is reached, the flow
is stationary afterwards and the estimates continue to hold.
Define
\[
B_\gamma=B_0+S_\gamma,\qquad
\kappa_\gamma=\frac{\gamma\beta^2}
{4mC_\psi^2(1+B_\gamma^2)}.
\tag{27}
\]
Then, on the same interval after \(T\),
\[
\mathcal L(t)\le\mathcal L(T)e^{-(4\kappa_\gamma/m)(t-T)}.
\tag{28}
\]
Every prefix of this interval satisfies
\[
\begin{aligned}
\int_0^t\|r(u)\|_2du
&\le I_\gamma:=
\sqrt{m\mathcal L_0}\left(T+\frac{m}{2\kappa_\gamma}\right),\\
J(t):=\int_0^t B(u)q(u)\|r(u)\|_2du
&\le J_\gamma:=B_\gamma S_\gamma I_\gamma.
\end{aligned}
\tag{29}
\]
If the interval ends before \(T\), its prefix bounds alone give these same
inequalities. For \(0<\gamma\le1\) there are constants independent of
\(\gamma,n\) such that
\[
S_\gamma\le C_1e^{C_2/\sqrt\gamma},
\qquad J_\gamma\le C_3(1+S_\gamma)^4/\gamma.
\tag{30}
\]

## Selected Gaussian rows and the stopping barrier

Choose linearly independent sign vectors \(s^1,\ldots,s^m\) from (12), and put
\[
\lambda_{\mathrm{sign}}
=\lambda_{\min}\left(\sum_{k=1}^m s^ks^{k\top}\right)>0.
\tag{31}
\]
Choose \(v_k\) in cell \(s^k\) with \(\min_a|v_k^\top x_a|\ge3\).
For \(R\ge1\), the Gaussian balls
\[
\mathcal B_k(R)=\{g:\|g-Rv_k\|_2<1\}
\tag{32}
\]
are disjoint, belong to their designated sign cells, and have
\(\min_a|g^\top x_a|\ge2R\).
Their probabilities are bounded below by
\[
p_R=c_p e^{-C_pR^2}>0
\tag{33}
\]
for constants depending only on the fixed data and choices. Indeed, on all
these balls, \(\|g\|_2\le R(\max_k\|v_k\|_2+1)\), and their volume is fixed;
integrate the resulting Gaussian density lower bound.
Decrease \(c_p\) if needed to make \(p_R\le1\).
For any fixed \(R\), (11) applied to the Bernoulli membership indicators shows
that every ball contains at least \(np_R/2\) initial rows, except with
probability \(C_Re^{-c_Rn}\). For example, an actual cell probability
\(p_k\ge p_R\) gives a deviation of at least \(p_R/2\) if its empirical
proportion is below \(p_R/2\). The constants here may depend on \(R\).

Call these rows selected. For each selected \(j\), define
\[
\tau_j=\inf\{t:\min_a|A_{j,:}(t)x_a|\le R\},
\quad
d_j(t)=A_{j,:}(t\wedge\tau_j)-A_{j,:}(0),
\quad
D(t)=\left(\frac1n\sum_{j\ \mathrm{selected}}\|d_j(t)\|_2^2\right)^{1/2}.
\tag{34}
\]
The infimum of the empty set is infinite. The function \(D\) is continuous.
Each stopped row has \(\|d_j\|_2\ge R\), since a unit-input projection has
moved from absolute value at least \(2R\) to \(R\).
Hence the stopped fraction is at most \(D(t)^2/R^2\).
Put
\[
D_*=\frac{R\sqrt{p_R}}2,\qquad \varepsilon_R=1-\sigma(R).
\tag{35}
\]
Whenever \(D(t)\le D_*\), each sign cell retains at least \(np_R/4\)
unstopped selected rows, and each such feature row is within Euclidean
distance \(\sqrt m\,\varepsilon_R\) of its sign vector.

There is no need to compare \(\varepsilon_R\) to the small mass \(p_R\).
Let \(\rho=p_R/4\), and \(N_k(t)\ge n\rho\) count retained rows in cell \(k\).
Weight each such row's Gram contribution by \(n\rho/N_k(t)\le1\).
This only decreases the full Gram in positive-semidefinite order.
The inequality \((a+b)^2\ge a^2/2-b^2\) gives, for \(v\in\mathbb R^m\),
\[
\begin{aligned}
v^\top Q_U(t)v
&\ge \rho\sum_k\frac1{N_k(t)}
  \sum_{j\ \mathrm{retained\ in}\ k}(v^\top U_{j,:}^\top)^2\\
&\ge\rho\left[\frac12\sum_k(v^\top s^k)^2
                -m^2\varepsilon_R^2\|v\|_2^2\right].
\end{aligned}
\tag{36}
\]
Thus, if
\[
\varepsilon_R^2\le\lambda_{\mathrm{sign}}/(4m^2),
\tag{37}
\]
then throughout \(D\le D_*\),
\[
Q_U(t)\succeq\gamma_RI_m,\qquad
\gamma_R=\lambda_{\mathrm{sign}}p_R/16.
\tag{38}
\]
Condition (37) holds for large \(R\) by the sigmoid limit.
Also \(\gamma_R\le1\): the trace in (31) is \(m^2\), so
\(\lambda_{\mathrm{sign}}\le m\), and disjointness gives \(mp_R\le1\).

Before a row stops, its first gates are at most \(\delta_R\).
Minkowski's inequality, equation (4), \(\psi'\le M_2\), and unit input norms
therefore yield
\[
\begin{aligned}
D(t)
&\le\int_0^t\left(\frac1n\sum_{j\ \mathrm{selected}}
 {\bf1}_{u<\tau_j}\|\dot A_{j,:}(u)\|_2^2\right)^{1/2}du\\
&\le\frac{2M_2\delta_R}{\sqrt m}
       \int_0^tB(u)q(u)\|r(u)\|_2du
=\frac{2M_2\delta_R}{\sqrt m}J(t).
\end{aligned}
\tag{39}
\]
In detail, the norm of each masked backpropagated vector is at most
\(\delta_R\|W^\top(w\odot\psi'(z_a^{(2)}))\|_2
\le\delta_R B M_2\|w\|_2\); sum \(|r_a|\le\sqrt m\|r\|_2\).
Thus distinct row stopping times do not affect the estimate.

## Closing the bootstrap

All constants except the protection radius have now been fixed independently
of \(n,R\). From (26), (29)--(30), and (33), there are fixed constants such that
\[
\log J_{\gamma_R}\le C_4e^{C_5R^2}\qquad(R\ \text{large}).
\tag{40}
\]
Assumption (1) implies that \(\log(1/\delta_R)\) dominates both this bound and
\(R^2\). Consequently
\[
\frac{\delta_RJ_{\gamma_R}}{R\sqrt{p_R}}\longrightarrow0.
\tag{41}
\]
Choose one finite \(R\) for which (37) holds and
\[
\frac{2M_2\delta_R}{\sqrt m}J_{\gamma_R}<D_*/2.
\tag{42}
\]
This radius can depend on the fixed labels and data, but it is kept fixed
while \(n\) increases.

Intersect the initialization event (15), the operator-norm event, and the
cell-count event. For this fixed \(R\), their intersection \(E_n\) has
probability at least \(1-Ce^{-cn}\).
On \(E_n\), suppose the continuous function \(D\), initially zero, first hit
\(D_*\) at a finite time \(\tau\). Throughout \([0,\tau]\), (36)--(38) give
the Gram gap (20) with \(\gamma=\gamma_R\). Therefore the prefix estimates
(26)--(29) apply, also when \(\tau<T\). At the first hitting time, (39) and
(42) give
\[
D(\tau)\le(2M_2\delta_R/\sqrt m)J_{\gamma_R}<D_*/2,
\]
contradicting \(D(\tau)=D_*\).
Thus no such time exists. The Gram gap and all subsequent bounds hold for
every time; in fact (39) gives \(D(t)<D_*/2\) for all \(t\).

Take \(S=S_{\gamma_R}\) and \(\lambda=4\kappa_{\gamma_R}/m>0\).
Then (26) gives (6), and (28) gives
\(\mathcal L(t)\le\mathcal L(T)e^{-\lambda(t-T)}\) after \(T\).
Before \(T\), loss is at most \(\mathcal L_0\). Hence at every time
\[
\mathcal L(t)\le e^{\lambda T}\mathcal L_0e^{-\lambda t}.
\]
Increasing \(C\) and decreasing \(c\) to accommodate the probability constants
proves (5). Finite total arclength makes every parameter block Cauchy at each
fixed width, since its displacement over any tail is bounded by the remaining
arclength, times \(\sqrt n\) for \(A,w\), and without this factor for \(W\).
The limits are finite, and (5) makes their loss zero. This proves (7), with
infinite training time taken first.

No bounded-trajectory hypothesis, reversed limit order, or exact plateau was
used. Individual selected rows may leave; the proof retains enough of them.

## Explicit activation checks and scope

For (8), the normalizing integral is finite and positive. The first derivative
and tail bound are
\[
\sigma'(z)=c_\sigma e^{-e^{z^4}}>0,\qquad
\delta_R=c_\sigma e^{-e^{R^4}}.
\tag{43}
\]
The primitive is odd, bounded, and has limits \(\pm1\).
All fixed-order real derivatives are bounded: their polynomial and exponential
factors are dominated by \(e^{-e^{z^4}}\) at infinity. Also
\(\log\log(1/\delta_R)/R^2\sim R^2\to\infty\).
For the second activation,
\[
\begin{aligned}
\psi'(z)&=\frac{1+(1-\alpha)z^2}{(1+z^2)^{1+\alpha/2}}>0,\\
\psi''(z)&=-\frac{\alpha z[3+(1-\alpha)z^2]}
 {(1+z^2)^{2+\alpha/2}},\\
\frac{\psi(R)}{\psi'(R)}
&=\frac{R(1+R^2)}{1+(1-\alpha)R^2}\le\frac R{1-\alpha}.
\end{aligned}
\tag{44}
\]
Thus its derivative is even, nonincreasing for positive arguments, bounded by
one, and (2) holds with \(C_\psi=(1-\alpha)^{-1}\).
This activation is nonaffine, unbounded, and sublinear.

The first activation is entire but is not uniformly bounded in any horizontal
complex strip. Take the fourth root with positive real part
\[
\zeta_R=(\log R+i\pi)^{1/4}.
\]
Its imaginary part tends to zero, whereas
\(e^{\zeta_R^4}=-R\) and \(|\sigma'(\zeta_R)|=c_\sigma e^R\to\infty\).
A uniformly bounded holomorphic function on a strip has uniformly bounded
derivative on a smaller strip, by Cauchy's integral formula on fixed-radius
circles. This contradicts the displayed sequence. Thus real analyticity of
this example does not place it in a bounded-strip class.

Tanh fails the superflat first-tail requirement, and a tanh second activation
fails (2). Nothing here proves the tanh theorem or passes a limit to it.

## Provenance and check status

The supervisor supplied the superflat stopped-row route and its proposed
arclength scale. This file reconstructs the proof directly, including the
Gaussian events, cross-sample coercivity, continuous barrier, and quantifiers.
Scientific inputs were the assignment and maintained docs/index.qmd and
docs/notation.qmd; no other study or route artifact was read. Required skills
were applied. No experiments or maintained-file edits were performed.

The route author checked the equations by direct differentiation, matrix norm
bounds, and explicit Gaussian estimates. SUPERFLAT_POSITIVE_AUDIT.md records
a complete same-study mathematical check of the frozen source with SHA-256
7f6bcf1026dc06031f2e6bff6b347aaa40d37b83973b372513214c5c18567972.
The root also read and reconstructed the complete proof, including the
conditional Gaussian moments, cross-sample coercivity, normalization of
retained-row weights, and the continuous stopping barrier. Following these
checks, only the candidate/pending status wording was updated in this file.
This is internal checking, not an isolated promotion review or a maintained
book theorem.
