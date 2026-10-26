# All-time head nonconcentration: dynamics attempt

This attempt does not prove the requested Gaussian large-width fitting theorem.
It derives the exact balance and readout-comparator identities, and proves that
the most direct nonlinear replacement for the first-layer trace-balance
invariant cannot exist for correlated, nonparallel inputs. No all-time
probability estimate is obtained. In particular, neither finite bad endpoints
nor escape to infinity are excluded for the canonical Gaussian flow.

## Scope and target

The scientific inputs were the supervisor's self-contained assignment and
`docs/index.qmd` and `docs/notation.qmd`. No other study, previous route file,
experiment, or external theorem was used. The research, proof, and canonical
notation skills and their applicable references were read. This is a scoped
author attempt, not an independent review or a promotion result.

There are three fixed unit inputs \(x_a\in\mathbb R^d\), no two parallel,
and fixed arbitrary labels \(y=(y_1,y_2,y_3)^\top\in\mathbb R^3\).
The input matrix is \(X=[x_1,x_2,x_3]\). The trainable matrices and readout are

\[
A\in\mathbb R^{n\times d},\qquad
W\in\mathbb R^{n\times n},\qquad w\in\mathbb R^n.
\]

The assignment's normalization is retained: \(A\) acts on unit inputs directly,
with no \(1/\sqrt d\) factor. In the book's layer notation these are the first
matrix, second matrix, and readout for \(L=2\), respectively. Set

\[
z_a^{(1)}=Ax_a,\quad U_a=\tanh z_a^{(1)},\quad
z_a^{(2)}=WU_a,\quad H_a=\tanh z_a^{(2)},\quad
f_a=\frac{w^\top H_a}{n},\quad
r=f-y,\quad \mathcal L=\frac{\|r\|_2^2}{3}.
\]

Here \(U=[U_1,U_2,U_3]\) and \(H=[H_1,H_2,H_3]\) are finite feature matrices,
as in the assignment. The three block mobilities are \((n,1,n)\). Thus

\[
\begin{aligned}
\dot w&=-\frac23Hr,\\
\dot W&=-\frac{2}{3n}\sum_{a=1}^3
 r_a\bigl(w\odot\operatorname{sech}^2z_a^{(2)}\bigr)U_a^\top,\\
\dot A&=-\frac23\sum_{a=1}^3r_a
 \left[\operatorname{sech}^2z_a^{(1)}\odot
 W^\top\bigl(w\odot\operatorname{sech}^2z_a^{(2)}\bigr)\right]x_a^\top.
\end{aligned}
\]

Initially the entries of \(A\) are independent \(N(0,1)\), the entries of \(W\)
are independent \(N(0,1/n)\), and \(w=0\). The two random matrices are
independent. Consequently \(\mathcal L_0=\|y\|_2^2/3\).
The target is

\[
\lim_{n\to\infty}\mathbb P\{\mathcal L_n(\infty)=0\}=1,
\qquad
\mathcal L_n(\infty):=\lim_{t\to\infty}\mathcal L_n(t),
\]

with this order of limits, including rank-two input configurations, and
without a bounded-trajectory or small-label assumption. If \(y=0\), the stated
zero-head initialization is already stationary with zero loss; the unresolved
case has \(\mathcal L_0>0\).

The following are supplied premises, not results rederived here: every finite
bad local minimum below initial loss has the specified rank-one and head-sign
structure, and satisfies

\[
\frac{\|w_*\|_2^2}{n}
 >n(\mathcal L_0-\mathcal L_*).
\]

The canonical flow also achieves, with probability tending to one, an early
loss drop of some fixed \(\eta>0\). A bad local minimum reached after this drop
must therefore have \(\|w_*\|_2^2>n^2\eta\).

## Exact energy and head growth

The mobility-weighted gradient-flow identity is

\[
-\dot{\mathcal L}
=\frac{\|\dot A\|_F^2}{n}
 +\|\dot W\|_F^2
 +\frac{\|\dot w\|_2^2}{n}.
\tag{1}
\]

In particular, each finite-width solution exists for all positive times.
Indeed, integration of (1) and Cauchy--Schwarz bound every parameter's
displacement on each finite interval; the smooth finite-dimensional vector
field can then be continued across the end of that interval.

The readout has an additional exact identity:

\[
\frac{d}{dt}\frac{\|w\|_2^2}{n}
=-\frac43 f^\top r.
\tag{2}
\]

Since

\[
f^\top r
=\left\|f-\frac y2\right\|_2^2-\frac{\|y\|_2^2}{4},
\]

(2), together with \(w(0)=0\), gives

\[
\frac{\|w(t)\|_2^2}{n}\le\mathcal L_0t.
\tag{3}
\]

The same bound follows from the head part of (1). It is deterministic and
contains no Gaussian nonconcentration information. A first time at which
\(\|w(t)\|_2^2\ge n^2\eta\) must satisfy

\[
t\ge\frac{n\eta}{\mathcal L_0}.
\tag{4}
\]

This delays the required concentration to a growing horizon but does not
exclude it. Nor does square-integrable velocity imply bounded displacement:
the elementary scalar curve \(q(t)=\log(1+t)\) has
\(\int_0^\infty|\dot q|^2dt<\infty\) and unbounded \(q\). This curve is only a
logical test of that implication, not a neural trajectory.

For completeness, (1) gives the slightly stronger fixed-width statement
\(\|w(t)\|_2/\sqrt t\to0\). To verify it, fix \(T\) and write

\[
\frac{\|w(t)\|_2}{\sqrt t}
\le \frac{\|w(T)\|_2}{\sqrt t}
 +\left(\int_T^\infty\|\dot w(s)\|_2^2ds\right)^{1/2}
\qquad(t>T).
\]

First take \(t\to\infty\), then \(T\to\infty\). This remains compatible with
unbounded heads at every fixed width and gives no width-uniform threshold
bound.

## Why the linear balance invariant does not extend directly

For compactness in this calculation only, define the backpropagated vector

\[
B_a=W^\top\bigl(w\odot\operatorname{sech}^2z_a^{(2)}\bigr)
\in\mathbb R^n.
\]

Direct substitution in the two matrix derivatives gives

\[
\begin{aligned}
\frac d{dt}(AA^\top-nW^\top W)
=-\frac23\sum_a r_a\bigl[&
(\operatorname{sech}^2z_a^{(1)}\odot B_a)z_a^{(1)\top}
+z_a^{(1)}(\operatorname{sech}^2z_a^{(1)}\odot B_a)^\top\\
&-U_aB_a^\top-B_aU_a^\top\bigr].
\end{aligned}
\tag{5}
\]

For a linear first activation the bracket is zero. For tanh, already the
trace defect is

\[
\frac d{dt}(\|A\|_F^2-n\|W\|_F^2)
=\frac43\sum_a r_aB_a^\top
\left(U_a-z_a^{(1)}\odot\operatorname{sech}^2z_a^{(1)}\right).
\tag{6}
\]

The scalar function \(\tanh z-z\operatorname{sech}^2z\) has the sign of \(z\),
but the coefficient \(r_a B_{a,j}\) need not have that sign. Thus (6) is not a
monotonicity identity.

There is a precise obstruction to replacing the first term of (6) by a
nonlinear potential. Suppose a \(C^2\) scalar function \(\Psi(A)\), independent
of \(W,w\), were to make

\[
\Psi(A)-n\|W\|_F^2
\tag{7}
\]

invariant under all the sample-gradient driving fields. This is the natural
label-independent analogue of linear balance; it is a stronger requirement
than invariance on one particular realized trajectory.

Let \(\alpha_j=A_{j,:}^\top\in\mathbb R^d\) be row \(j\) as a column. Matching
the coefficients of each \(r_aB_{a,j}\) in the derivative of (7) requires

\[
\operatorname{sech}^2(\alpha_j^\top x_a)
\,x_a^\top\nabla_{\alpha_j}\Psi
=2\tanh(\alpha_j^\top x_a).
\]

Equivalently, with \(D_{x_a}\) denoting differentiation of row \(\alpha_j\)
in the direction \(x_a\),

\[
D_{x_a}\Psi=\sinh(2\alpha_j^\top x_a).
\tag{8}
\]

These coefficient requirements also follow from demanding conservation for
all states and labels of the neural network itself: at a selected state one
can choose a residual supported on a single sample, take \(W=\varepsilon I\)
with \(\varepsilon\ne0\), and vary \(w\). The positive diagonal gate then lets

\[
B_a=\varepsilon\operatorname{diag}
(\operatorname{sech}^2(\varepsilon U_a))w
\]

range over all of \(\mathbb R^n\).

Commuting the two constant directional derivatives in (8) now forces

\[
(x_a^\top x_b)
\left[\cosh(2\alpha_j^\top x_a)
-\cosh(2\alpha_j^\top x_b)\right]=0
\qquad\text{for every }\alpha_j.
\tag{9}
\]

For a nonorthogonal, nonparallel pair, take \(\alpha_j=x_a\). Since the inputs
are unit and nonparallel, \(|x_a^\top x_b|<1\), so the bracket in (9) is
strictly positive; the other factor is nonzero. This is a contradiction.
Every rank-two configuration of three pairwise nonparallel unit vectors
contains a nonorthogonal pair, because three nonzero pairwise orthogonal
vectors cannot lie in a two-dimensional subspace.

Therefore no \(C^2\), first-layer-only potential \(\Psi(A)\) can provide (7)
as a universal nonlinear balance law for those datasets. In particular, a
matrix-valued \(A\)-only replacement for \(AA^\top\) with a corresponding
universal balance law would have an impossible trace potential. This argument
does not exclude potentials involving all blocks, label-dependent estimates,
or probabilistic bounds valid only on the actual Gaussian trajectories.

The top-layer analogue has the same elementary difficulty. If \(W_{i,:}\)
denotes row \(i\), then

\[
\frac d{dt}\left(w_i^2-n\|W_{i,:}\|_2^2\right)
=-\frac43w_i\sum_a r_a
\left[H_{ia}-z_{ia}^{(2)}\operatorname{sech}^2z_{ia}^{(2)}\right].
\tag{10}
\]

Again, the residual factors prevent a sign conclusion. The zero initial
readout does not cancel the accumulated defect at later times.

## Readout comparison does not close the estimate

For an arbitrary fixed comparator \(v\in\mathbb R^n\), set

\[
g(t)=\frac{H(t)^\top v}{n}.
\]

The exact comparison identity is

\[
\frac d{dt}\frac{\|w-v\|_2^2}{2n}
=-2\mathcal L+\frac23(g-y)^\top r.
\tag{11}
\]

The final term is not controlled by convexity in \(w\), because the feature
matrix is moving. In particular, interpolation by a comparator at time zero
does not make that term vanish at later times.

For a differentiable moving comparator \(v(t)\), the identity becomes

\[
\frac d{dt}\frac{\|w-v\|_2^2}{2n}
=-2\mathcal L+\frac23(g-y)^\top r
-\frac{(w-v)^\top\dot v}{n}.
\tag{12}
\]

When \(H^\top H\) is invertible, the current minimum-norm interpolator is

\[
v=nH(H^\top H)^{-1}y,
\qquad
\frac{\|v\|_2^2}{n}
=y^\top\left(\frac{H^\top H}{n}\right)^{-1}y.
\]

This makes \(g=y\), but its norm and variation require control of the same
moving feature geometry whose degeneration is at issue. Equations (11)--(12)
do not establish that control. Using initial Gram conditioning for it would
silently replace an all-time requirement by an initialization estimate.

## Exact remaining gap

The supplied endpoint barrier would be relevant to an estimate such as

\[
\mathbb P\left\{\sup_{t\ge0}\frac{\|w_n(t)\|_2^2}{n^2}
>\eta\right\}\longrightarrow0,
\tag{13}
\]

or a sharper estimate restricted to trajectories approaching the specified
bad minima. Neither has been established here. Equations (1)--(4) do not
give (13), and (5)--(10) explain why direct linear-balance transfer does
not supply it for tanh.

Permutation symmetry is insufficient by itself: an exchangeable random vector
can have one uniformly selected coordinate of size \(n\) with probability one.
Nor is a martingale estimate supplied merely by Gaussian initialization; the
time evolution is deterministic conditional on the initial matrices. A usable
martingale would need a specified filtration and a proved variation bound.
No such construction was obtained.

Finally, (13) would concern readout concentration. By itself it neither bounds
the hidden matrices nor excludes positive limiting loss along an unbounded
hidden trajectory. The finite-local-minimum theorem supplied in the assignment
has no conclusion for such escape. Establishing the desired fitting
probability therefore still needs an actual dynamical argument that covers
the infinite-time trajectories; this attempt does not replace that argument
by an assumed bounded trajectory or a reversed limit order.

The identities and mixed-derivative contradiction above were checked by direct
substitution and differentiation by the route author. They have not received
an independent review. No experiments were run and no maintained files were
changed. The positive Gaussian all-time bridge remains open.
