# Nearly constant first-feature combinations on a fixed time interval

This report extends the column-cavity reservoir argument to every bounded,
nonconstant real analytic first activation, for orthogonal inputs. It
constructs bounded-norm Gaussian shifts whose preactivation paths remain
close to any prescribed constant vector on a fixed finite interval. The
norm bound may depend on the interval, the accuracy, and the prescribed
confidence. It does not depend on width. No infinite-time persistence is
asserted.

The scientific inputs are the same-study `TOP_ROW_CAVITY_BRIDGE.md`,
`FINITE_TIME_CAVITY_AUDIT.md`, and the column-cavity construction in
`EVEN_MINIMUM_CAPTURE.md` Sections 8.6–8.7. The extension below supplies
the activation geometry that those earlier special-activation statements
did not cover. No experiment or other study is used.

## Statement and coordinates

Use the canonical initialization and dynamics, with three orthogonal
unit inputs. Orthogonal invariance of the Gaussian first-layer rows
allows us to take the inputs to be the coordinate vectors. Write

\[
U= g(A),\quad Z=WU,\quad H=\phi_2(Z),\quad
f=H^\top w/n,\quad r=f-y,\quad \kappa=2/3.
\]

Assume that (g=\phi_1) is nonconstant, bounded, and real analytic, with
bounded first derivative. Assume that \(\phi_2,\phi_2',\phi_2''\) are
bounded. These assumptions hold for the bounded-activation subclass of
the conjecture. The same assertions hold for a cavity obtained by
deleting any predetermined set of top neurons, retaining the factor
\(1/n\); in particular, they hold for any fixed number of deletions.

Fix \(T<\infty\), a confidence error \(\varepsilon>0\), a path error
\(\eta>0\), and a target bound \(R<\infty\). There is a deterministic
\(D<\infty\), independent of width, such that with probability at
least \(1-\varepsilon-o_n(1)\), the entire feature tape
\(F(t)=U(t)/\sqrt n\) has the following property:

\[
\text{for every }z_*\in\mathbb R^3,\ \|z_*\|\le R,
\quad \text{there is }\theta_*\in\mathbb R^n\text{ with }
\|\theta_*\|\le D,
\quad
\sup_{t\le T}\|F(t)^\top\theta_*-z_*\|\le\eta.
\tag{1}
\]

The vector \(\theta_*\) is a measurable function of the tape and the
target. The construction uses finitely many survivor sets, so no
measurable-selection theorem is needed.

For completeness, on each connected component \(J\) of
\(\{a:g'(a)\ne0\}\), choose a primitive \(Q_J'=1/g'\).
It is a monotone bijection from \(J\) onto \(\mathbb R\).
At finite endpoints, analyticity makes zeros of \(g'\) have a finite
positive integer order, so the reciprocal integral diverges. At
infinite endpoints, \(|g'|\le C\) also forces divergence of that
integral. Set \(\Psi_J=g\circ Q_J^{-1}\). Then

\[
\Psi_J'(q)=g'(Q_J^{-1}(q))^2,\qquad
|\Psi_J|\le\|g\|_\infty,\qquad
0<\Psi_J'\le\|g'\|_\infty^2.
\tag{2}
\]

Almost surely each initial scalar coordinate belongs to such a branch.
For orthogonal inputs it stays on that branch at finite time, and its
transformed equation is

\[
\dot q_a=-\kappa r_a W^\top
                    \bigl(w\odot\phi_2'(Z_a)\bigr),
\qquad U_{ja}=\Psi_{J_{ja}}(q_{ja}).
\tag{3}
\]

All branches have the same bounds in (2). The comparison estimates
therefore apply even when different coordinates occupy different
branches or have arbitrarily large transformed initial values.

## A displacement estimate uniform in a selected initial row

For every fixed \(T>0\), there are finite \(K_T,\sigma_T>0\) such
that for each first-layer index \(j\) and every \(x\ge0\),

\[
\mathbb P\left\{
\max_{a\le3}\sup_{t\le T}|q_{ja}(t)-q_{ja}(0)|>K_T+x
\ \middle|\ A_j(0)\right\}
\le 3\sqrt2\exp\left(-\frac{x^2}{4T^2\sigma_T^2}\right)
       +C e^{-cn}
\tag{4}
\]

for almost every initial triple. Constants are uniform in the triple
and in the retained top indices. At \(T=0\) displacement is zero.

Here are the steps of the column-cavity proof in the present setting.
Mask feature coordinate \(j\) in the forward pass, freeze its middle
column at \(c=W_{\cdot j}(0)\), and retain (3) for its auxiliary
transformed coordinate. All other coordinates, columns, and heads form
a bulk independent of both \(c\) and \(A_j(0)\). Its loss decreases,
so \(\|r\|\le\|y\|\), and bounded \(\phi_2\) gives
\(\|w\|_\infty\le C T\). The rank-one middle-layer equations give
\(\|W(t)\|_{\rm op}\le\|W(0)\|_{\rm op}+C T^2\).

In the distance
\(\|\Delta q\|_F+\sqrt n\|\Delta W\|_F+\|\Delta w\|\),
the full vector field is Lipschitz with a width-independent constant
on these bounded sets. To check the scaling, bounded \(\Psi\) and
its derivative give \(\|U\|_F=O(\sqrt n)\),
\(\|\Delta U\|_F\le C\|\Delta q\|_F\),
\(\|\Delta Z\|_F\le C\mathcal D\), and
\(\|\Delta r\|\le C\mathcal D/\sqrt n\), where
\(\mathcal D\) is that distance. Each residual difference in (3)
multiplies a backpropagated vector of norm \(O(\sqrt n)\), and
each matrix difference has norm at most \(\mathcal D/\sqrt n\).
The middle-layer factor \(1/n\) gives the same cancellation after
multiplication by \(\sqrt n\); the head equation has the same
Lipschitz bound directly.

Restoring the masked coordinate changes \(Z\) by
\(c\,U_j^\top\), with Frobenius norm bounded by
\(\sqrt3\|g\|_\infty\|c\|\). The induced vector-field forcing
has size \(O_T(1)\) in that distance when \(\|c\|\le2\).
This includes the restored column velocity, whose norm is
\(O_T(n^{-1/2})\). Gronwall therefore bounds the full displacement
from the cavity by \(K_T\), uniformly in \(A_j(0)\), on a fixed
initial operator-norm event.

Conditional on the retained bulk, the auxiliary displacement is

\[
X_{ja}(t)=-\kappa c^\top\int_0^t
\widehat r_a(s)\bigl(\widehat w(s)\odot
               \phi_2'(\widehat Z_a(s))\bigr)\,ds.
\]

It is a centered Gaussian process, independent of \(A_j(0)\),
with conditional derivative variance at most \(\sigma_T^2\).
Cauchy–Schwarz, Jensen, and the scalar Gaussian square moment give

\[
\mathbb E\exp\left(
\frac{\sup_{t\le T}|X_{ja}(t)|^2}{4T^2\sigma_T^2}
\right)\le\sqrt2.
\]

Apply Markov and the three-coordinate union bound. The excluded
Gaussian column-norm and a sufficiently large fixed initial
operator-norm events have probability \(Ce^{-cn}\), independent of
\(A_j(0)\). Adding them, rather than conditioning the Gaussian
calculation on them, proves (4).

## Eight surviving feature patterns

Choose one branch \(J\). Because \(g\) is bounded and nonconstant
on that branch, \(\Psi_J\) is strictly increasing with two distinct
finite limits

\[
m=\lim_{q\to-\infty}\Psi_J(q),\qquad
M=\lim_{q\to+\infty}\Psi_J(q),\qquad m<M.
\]

Let \(\mathcal V=\{m,M\}^3\), a set of eight vectors. Fix a
feature accuracy \(b>0\) less than \((M-m)/4\). Choose finite
\(q_-<q_+\) so that \(\Psi_J(q)\) lies within \(b\) of
\(m\) for \(q\le q_-\), and within \(b\) of \(M\) for
\(q\ge q_+\).

Choose the displacement allowance \(D_0=K_T+x\) in (4) so that
the conditional failure probability is at most a prescribed
\(d>0\) for all sufficiently large widths. For each
\(v\in\mathcal V\), select initial rows whose three coordinates
belong to the chosen branch and satisfy

\[
q_{ja}(0)\le q_--D_0\quad\text{if }v_a=m,
\qquad
q_{ja}(0)\ge q_++D_0\quad\text{if }v_a=M.
\tag{5}
\]

Each event has a fixed strictly positive Gaussian probability
\(p_v\). Every finite tail interval in the transformed branch
corresponds to a nonempty interval of ordinary scalar initial values;
its Gaussian probability is positive. Independence of the three
initial coordinates gives \(p_v>0\), and independence across rows
gives concentration of each initial count.

Let \(J_v\) be the initially selected rows whose transformed
displacement stays at most \(D_0\) in every coordinate throughout
\([0,T]\). Equation (4), conditioned before selection, bounds the
expected number of failed selected rows by \(d p_v n\).
Markov bounds the probability that more than \(p_v n/4\) fail by
\(4d\); the initial count is at least \(3p_v n/4\) with
probability \(1-o_n(1)\). Thus, simultaneously for all eight
patterns, with probability at least \(1-32d-o_n(1)\),

\[
|J_v|\ge p_v n/2,\qquad
\sup_{t\le T}|U_{ja}(t)-v_a|\le b
\quad(j\in J_v).
\tag{6}
\]

This does not assert independent survival. Only the independent
initial counts and a conditional expectation of failures were used.

Before constructing the shift, enlarge each \(J_v\) to contain every
row whose entire feature path satisfies the second bound in (6).
The enlarged sets retain both bounds in (6), remain disjoint because
\(2b<M-m\), and are measurable from the feature tape alone. This
removes any need to recover an initial branch label from that tape.

## Constructing all constant paths at once

Let \(V\in\mathbb R^{8\times3}\) have the eight patterns as rows.
A direct sum over the cube gives

\[
V^\top V=2(M-m)^2 I_3+2(M+m)^2\mathbf1\mathbf1^\top,
\qquad \sigma_{\min}(V)=\sqrt2(M-m).
\tag{7}
\]

For a target \(z_*\), set
\(c=V(V^\top V)^{-1}z_*\in\mathbb R^8\), and define

\[
(\theta_*)_j=
\begin{cases}
\sqrt n\,c_v/|J_v|,&j\in J_v,\\
0,&j\notin\bigcup_vJ_v.
\end{cases}
\tag{8}
\]

The survivor sets are disjoint. If \(p_* =\min_v p_v>0\), then

\[
\|\theta_*\|^2
=\sum_v\frac{n c_v^2}{|J_v|}
\le\frac{2\|c\|^2}{p_*}
\le\frac{\|z_*\|^2}{p_*(M-m)^2}.
\tag{9}
\]

Also \(V^\top c=z_*\). Averaging (6) over each survivor set,
and using \(\|c\|_1\le\sqrt8\|c\|\), gives

\[
\sup_{t\le T}\|F(t)^\top\theta_*-z_*\|
\le\sqrt3 b\|c\|_1
\le\frac{\sqrt{12}\,b\|z_*\|}{M-m}.
\tag{10}
\]

Choose \(b\) small enough that the last expression is at most
\(\eta\) for \(\|z_*\|\le R\), and choose \(d\) with
\(32d\le\varepsilon\). Equations (9)–(10) prove (1), with
\(D=R/[(M-m)\sqrt{p_*}]\). For \(R=0\), the zero vector
already proves the statement. All choices precede the width limit.

One consequence is a first-feature Gram bound throughout the fixed
interval, with arbitrarily prescribed fixed confidence. For sufficiently
small \(b\), the averages of the eight survivor classes form a
matrix \(B(t)\) with \(\sigma_{\min}(B(t))\ge
\sigma_{\min}(V)/2\). Jensen within each class gives

\[
\frac1nU(t)^\top U(t)
\succeq\frac{p_*}{2}B(t)^\top B(t)
\succeq\frac{p_*(M-m)^2}{4}I_3.
\tag{11}
\]

Its lower bound may deteriorate arbitrarily rapidly with the horizon
and the confidence; (11) supplies no all-time lower bound.

## Use and boundary

For an independent Gaussian row \(G/\sqrt n\), the forcing path is
\(F(t)^\top G\). The tape has bounded normalized action by the
canonical energy identity. The finite-grid Gaussian small-ball and
translation argument in `TAPE_GAUSSIAN_SUPPORT.md` therefore gives a
width-independent positive conditional probability of approximating
each path constructed in (1). This probability may be extremely small.

The tape must be independent of that Gaussian row. A top-row cavity
provides this independence. Transfer to several actual tagged neurons
still requires their feedback, including the first-layer return, to be
accounted for. The reservoir theorem itself concerns only the cavity
tape and the initial Gaussian forcing. It does not prove fitting or
boundedness of the actual training trajectory.
