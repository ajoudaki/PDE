# A fixed positive reservoir with probability tending to one

This report strengthens `CONSTANT_FEATURE_RESERVOIR.md`: on each fixed
finite interval, the norm of the Gaussian shifts realizing constant
forcing paths can be fixed independently of a confidence parameter.
The probability of obtaining those shifts then tends to one with width.
The new step is concentration of a soft survivor count under the actual
coupled canonical flow. It does not assume independent survival.

The inputs are the complete same-study `CONSTANT_FEATURE_RESERVOIR.md`
and `BOUNDED_HEAD_CANONICAL_EXCLUSION.md`. The response transfer and the
consequence for normalized finite moments are in `FINITE_P_SAMPLING_ROUTE.md`.
`RESERVOIR_CONCENTRATION.md` records a separate scoped internal check.
No experiment or finding from another study is used.

## Statement

Let the inputs be three orthogonal unit vectors. Let the scalar
activations \(g=\phi_1\) and \(h=\phi_2\) be bounded and nonconstant on
the real axis, holomorphic on a common strip, with bounded first
derivatives there. The real derivatives needed below are uniformly
bounded by the Cauchy estimates. Rotate the inputs to the coordinate
vectors. The exact forward pass, residual, and loss are

\[
 U=g(A),\qquad Z=WU,\qquad H=h(Z),\qquad
 f=H^\top w/n,\qquad r=f-y,\qquad \mathcal L=\|r\|^2/3.
\tag{1}
\]

The first layer has \(n\) rows. The top layer has \(m\le n\) rows;
the full network has \(m=n\), while a top-row cavity has \(m=n-s\).
All normalizations and learning-rate factors retain the original \(n\).
Initialize \(A_{ja}(0)\sim N(0,1)\), \(W_{ij}(0)\sim N(0,1/n)\)
independently and \(w(0)=0\); train every retained block canonically.
Write \(Y=\|y\|\), \(\kappa=2/3\), and \(F(t)=U(t)/\sqrt n\).

For every fixed \(T<\infty\), path accuracy \(\eta>0\), and target
bound \(R<\infty\), there exists a deterministic \(D<\infty\) such that

\[
 \mathbb P\left\{
 \begin{array}{l}
 \text{for every }z_*\in\mathbb R^3,\ \|z_*\|\le R,
 \text{ there is a tape-measurable }\theta_*\in\mathbb R^n,\\
 \|\theta_*\|\le D,\quad
 \sup_{t\le T}\|F(t)^\top\theta_*-z_*\|\le\eta
 \end{array}\right\}\longrightarrow1.
\tag{2}
\]

The same \(D\) works for every fixed number \(s\) of top-row deletions.
In fact, the concentration estimates below are uniform over \(m\le n\).
All constants can depend on the fixed activations, labels, horizon and
accuracies. They need not be uniform as \(T\to\infty\).

## Regular increment coordinates

For every initial scalar \(a_0\in\mathbb R\), define the global scalar
flow \(a(v;a_0)\) by

\[
 \partial_v a(v;a_0)=g'(a(v;a_0)),\qquad a(0;a_0)=a_0,
 \qquad \Psi_{a_0}(v)=g(a(v;a_0)).
\tag{3}
\]

Bounded \(g'\) gives global existence in both directions. Uniformly in
\(a_0\), these maps satisfy

\[
 |\Psi_{a_0}|\le G_0:=\|g\|_\infty,\qquad
 0\le\Psi_{a_0}'\le G_1^2,\quad G_1:=\|g'\|_\infty.
\tag{4}
\]

This definition includes critical initial values, where the scalar flow
is constant. Introduce increments \(v_{ja}(0)=0\) and set
\(A_{ja}(t)=a(v_{ja}(t);A_{ja}(0))\). The exact training equations become

\[
 \begin{split}
 U_{ja}&=\Psi_{A_{ja}(0)}(v_{ja}),\qquad
 B_a=w\odot h'(Z_a),\\
 \dot v_a&=-\kappa r_a W^\top B_a,\\
 \dot W&=-\frac{\kappa}{n}\sum_{a=1}^3 r_a B_a U_a^\top,\\
 \dot w&=-\kappa H r.
 \end{split}
\tag{5}
\]

The chain rule in (3) recovers the original first-layer gradient flow,
including at critical initial values. On a regular monotonicity branch,
the increments equal \(q_{ja}(t)-q_{ja}(0)\) for the coordinates
\(Q'=1/g'\) used in the earlier reservoir report. In (5), derivatives
of the random maps \(\Psi\) do not multiply the backpropagated vector.
This observation permits uniform comparison when initial first-layer
rows are replaced, even near branch endpoints.

## Two deterministic comparison estimates

Fix \(T\) and an initial operator-norm bound \(\|W(0)\|_{\rm op}\le M_0\).
Loss dissipation and (5) give, for \(t\le T\),

\[
 \|r(t)\|\le Y,\qquad
 \|w(t)\|_\infty\le\kappa\sqrt3\|h\|_\infty YT,
 \qquad \|W(t)\|_{\rm op}\le M_0+C T^2.
\tag{6}
\]

The last inequality follows by integrating the rank-one matrices in
(5): \(\|B_a\|\le\|h'\|_\infty\sqrt n\|w\|_\infty\)
and \(\|U_a\|\le G_0\sqrt n\). All constants are uniform in \(m\le n\)
and in the first-layer initialization.

Use the state \(x=(v,V,w)\), where \(V=\sqrt n W\), with the sum of
Frobenius/Euclidean norms. On the sets in (6), the vector field in
(5) is Lipschitz in \(x\) with a width-independent constant \(C_T\).
Here is the scaling check, for two states with the same maps \(\Psi\):

\[
 \|\Delta U\|_F\le G_1^2\|\Delta v\|_F,\qquad
 \|\Delta Z\|_F\le C_T\|\Delta x\|,\qquad
 \|\Delta r\|\le C_T\|\Delta x\|/\sqrt n,
 \qquad \|\Delta B_a\|\le C_T\|\Delta x\|.
\tag{7}
\]

In the \(v\) equation a residual difference multiplies a vector of
norm \(O_T(\sqrt n)\), and a matrix difference has norm at most
\(\|\Delta V\|_F/\sqrt n\). In the \(V\) equation the prefactor is
\(\kappa/\sqrt n\), cancelling the \(O(\sqrt n)\) feature or
backpropagation norm. The \(w\) equation obeys the same bound directly.
These estimates also apply to the field evaluated with another family
of bounded maps at one of the two states: its residual is bounded by
a constant depending on \(T\), which suffices for the comparison.

First replace any \(k\) rows of \(A(0)\), holding \(W(0)\) fixed.
Only those \(k\) rows of \(\Psi\) change, so at a common state
\(\|\Delta U\|_F\le2\sqrt3 G_0\sqrt k\).
The field differences in all three scaled blocks are therefore at
most \(C_T\sqrt k\), by the same estimates as (7). Both scaled states
start at the identical value \((0,\sqrt nW(0),0)\). Gronwall and then
the \(v\) equation yield

\[
 \sup_{t\le T}\|\Delta x(t)\|\le C_T\sqrt k,
 \qquad \sup_{t\le T}\|\Delta\dot v(t)\|_F\le C_T\sqrt k.
\tag{8}
\]

In particular, since \(\Delta v(0)=0\),

\[
 \left(\sum_{j=1}^n\sup_{t\le T}
                  \|\Delta v_j(t)\|_2^2\right)^{1/2}
 \le\left(T\int_0^T\|\Delta\dot v(t)\|_F^2dt\right)^{1/2}
 \le C_T\sqrt k.
\tag{9}
\]

Second, hold \(A(0)\) fixed and replace \(G=\sqrt nW(0)\) by \(G'\),
where both operator norms are at most \(M_0\sqrt n\). The field is now
the same; only the initial \(V\) changes. The preceding argument gives

\[
 \left(\sum_j\sup_{t\le T}\|v_j(t)-v_j'(t)\|_2^2\right)^{1/2}
 \le C_T\|G-G'\|_F.
\tag{10}
\]

The constants do not depend on the initial scalar values or branches.

## Concentration of a soft survivor count

Fix any Borel set \(E\subset\mathbb R^3\) of selected initial
first-layer rows, and a displacement allowance \(D_0\). Let
\(I_j=\mathbf1_{\{A_j(0)\in E\}}\), and choose the 1-Lipschitz
function \(\psi:[0,\infty)\to[0,1]\) which is one on
\([0,D_0]\), zero on \([D_0+1,\infty)\), and linear between.
Define the row displacement and soft count

\[
 s_j=\max_{a\le3}\sup_{t\le T}|v_{ja}(t)|,
 \qquad C_n(A(0),G)=\frac1n\sum_{j=1}^n I_j\psi(s_j).
\tag{11}
\]

For fixed \(G\) with \(\|G\|_{\rm op}\le M_0\sqrt n\),
replacing \(k\) initial first-layer rows changes the indicators only
on those rows. Cauchy–Schwarz and (9) give

\[
 |C_n(A,G)-C_n(A',G)|
 \le k/n+C_T\sqrt{k/n}
 \le C_T'\sqrt{k/n}.
\tag{12}
\]

There is no factor depending on the sizes of the replaced initial values.
For fixed \(A\), (10) similarly gives

\[
 |C_n(A,G)-C_n(A,G')|
 \le\frac{C_T}{\sqrt n}\|G-G'\|_F.
\tag{13}
\]

We give the product-measure concentration argument for (12). Suppose
\(F_0\in[0,1]\) is a function of \(n\) independent coordinates with
\(|F_0(x)-F_0(x')|\le C\sqrt{d_H(x,x')/n}\), where \(d_H\)
counts the coordinates that differ. Let \(b\) be a median and
\(B=\{F_0\le b\}\). The distance \(D_B(x)=d_H(x,B)\)
changes by at most one under a single coordinate replacement. The
bounded-difference inequality therefore gives

\[
 \mathbb P\{D_B-\mathbb ED_B\le-t\}\le e^{-2t^2/n},
 \qquad
 \mathbb P\{D_B-\mathbb ED_B\ge t\}\le e^{-2t^2/n}.
\tag{14}
\]

These inequalities follow by exposing the independent coordinates,
bounding each Doob-martingale difference range by one, and applying
the exponential moment bound for a bounded centered random variable.
Since \(\mathbb P(D_B=0)\ge1/2\), the first inequality gives
\(\mathbb ED_B\le\sqrt{n\log2/2}\). If \(F_0\ge b+u\),
its Hamming distance from \(B\) is at least \(nu^2/C^2\).
Thus

\[
 \mathbb P\{F_0\ge b+u\}
 \le \exp\left[-\frac2n
 \left(\frac{nu^2}{C^2}-\sqrt{\frac{n\log2}{2}}\right)_+^2\right].
\tag{15}
\]

Using \(\{F_0\ge b\}\) proves the lower-tail counterpart.
Integrating these tails gives
\(\mathbb E(F_0-b)^2\le C' n^{-1/2}\), hence
\(\operatorname{Var}F_0\le C'n^{-1/2}\).
The distance to a Borel set is universally measurable here: each
sublevel set is a finite union of inverse images of coordinate
projections of that set. The inequalities apply on the completed
product probability space.

Conditional on \(G\) in the operator ball, apply this argument to
the \(n\) independent Gaussian rows of \(A(0)\) and (12). It follows
uniformly on that ball that

\[
 \operatorname{Var}_A(C_n\mid G)\le C_T n^{-1/2}.
\tag{16}
\]

It remains to concentrate the conditional mean
\(\mu_n(G)=\mathbb E_A C_n(A,G)\).
Equation (13) makes this mean \(C_T/\sqrt n\)-Lipschitz on the
operator ball. Extend it to the full Euclidean space of Gaussian
entries with the same Lipschitz constant, using
\(\inf_{G'\text{ in ball}}[\mu_n(G')+(C_T/\sqrt n)\|G-G'\|_F]\),
and clip the extension to \([0,1]\). Denote the result by
\(\widetilde\mu_n\). Gaussian Poincare gives

\[
 \operatorname{Var}(\widetilde\mu_n(G))\le C_T^2/n.
\tag{17}
\]

For a sufficiently large fixed \(M_0\), the Gaussian matrix
operator-norm tail bounds the probability of leaving the ball by
\(Ce^{-cn}\), uniformly for \(m\le n\). Both means lie in
\([0,1]\) and agree on the ball, so
\(\operatorname{Var}(\mu_n(G))\le2C_T^2/n+Ce^{-cn}\).
Combining this with (16) and the conditional variance identity proves

\[
 \operatorname{Var}(C_n)\le C_T n^{-1/2}+Ce^{-cn},
 \qquad C_n-\mathbb EC_n\longrightarrow0
 \quad\text{in probability}.
\tag{18}
\]

The two standard Gaussian facts used here have precisely their usual
form: for standard independent Gaussian coordinates, an \(L\)-Lipschitz
function has variance at most \(L^2\); an \(m\times n\) standard
Gaussian matrix with \(m\le n\) has operator norm at most \(M_0\sqrt n\)
outside an event of probability \(Ce^{-cn}\) when \(M_0\) is a fixed
sufficiently large constant. Neither fact assumes independence of
trained neurons. Only the initialization is used.

## From concentration to fixed surviving fractions

Choose one regular monotonicity branch \(J\) of \(g\), its coordinate
\(Q_J'=1/g'\), and its increasing bounded feature map
\(\Psi_J=g\circ Q_J^{-1}\). Its two limits \(u_-<u_+\) are
distinct. Fix a feature accuracy \(0<b<(u_+-u_-)/4\).
Choose finite thresholds \(q_-<q_+\) such that the branch feature
is within \(b\) of \(u_-\) below \(q_-\), and within \(b\) of
\(u_+\) above \(q_+\).

The conditional displacement estimate (4) of
`CONSTANT_FEATURE_RESERVOIR.md` is uniform in the selected initial row.
Choose a single fixed \(D_0\), large enough that, for all sufficiently
large widths,

\[
 \mathbb P\{s_j>D_0\mid A_j(0)\}\le1/4
 \quad\text{for almost every initial row.}
\tag{19}
\]

This choice is independent of any subsequently requested confidence.
For each pattern \(u\in\{u_-,u_+\}^3\), select the initial rows
whose three coordinates belong to \(J\) and satisfy

\[
 Q_J(A_{ja}(0))\le q_--D_0-1\quad(u_a=u_-),\qquad
 Q_J(A_{ja}(0))\ge q_++D_0+1\quad(u_a=u_+).
\tag{20}
\]

This is a product of three nonempty intervals, so its Gaussian
probability \(p_u>0\) is fixed and independent of width.
Use its indicator in (11). Conditional expectation and (19) give

\[
 \mathbb E C_{n,u}\ge(3/4)p_u.
\tag{21}
\]

Every positive summand in \(C_{n,u}\) corresponds to a row whose
feature remains within \(b\) of \(u\) throughout \([0,T]\): positivity
implies displacement less than \(D_0+1\), and (20) supplies that margin.
By (18), simultaneously for all eight patterns, with probability
tending to one there are at least \(p_u n/2\) such rows.
For example, Chebyshev gives failure probability at most
\(C_T n^{-1/2}\sum_u p_u^{-2}+Ce^{-cn}\), which tends to zero
because all \(p_u\) are fixed.

Enlarge each group to every row whose feature path stays within \(b\)
of that pattern. These groups are disjoint and tape-measurable.
The averaging construction (7)--(10) in the earlier reservoir report
therefore gives, with \(p_*:=\min_u p_u>0\),

\[
 \|\theta_*\|\le\frac{\|z_*\|}{(u_+-u_-)\sqrt{p_*}},\qquad
 \sup_{t\le T}\|F(t)^\top\theta_*-z_*\|
 \le\frac{\sqrt{12}\,b\|z_*\|}{u_+-u_-}.
\tag{22}
\]

Choose \(b\) so the second bound is at most \(\eta\) for all
\(\|z_*\|\le R\). The first gives the deterministic \(D\) in
(2). If \(R=0\), take the zero shift. This proves (2).

The earlier conditional Gaussian small-ball argument now has a fixed
strictly positive probability \(\pi\), independent of a confidence
parameter and of the fixed tag count. It uses (22), the uniform tape
bound, and the exact normalized tape-action bound. Its constants may
still be extremely small as functions of \(T\) and the target accuracy.
This is enough to select a finite moment exponent after \(T\) is fixed.
It supplies no quantitative growth criterion for a prescribed exponent
such as two or four, and no infinite-time reservoir bound.
