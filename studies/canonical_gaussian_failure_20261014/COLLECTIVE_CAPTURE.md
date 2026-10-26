# Collective capture: a fixed candidate and an exact rogue-neuron obstruction

This is an independent, prompt-scoped theoretical route. Its scientific inputs were only the assignment; the required conjecture and notation skills were read. No experiments, other studies, route reports, or archived book material were consulted.

**Conclusion.** The fixed activations below give an exact positive-loss trap for positive readouts and positive-probability bad basins at every fixed width (n\ge3\). They do not establish a probability bounded below uniformly in width. A single opposite-extremum neuron has an exact canonical trajectory that reverses its readout and removes the entire loss floor, although its initial contribution is only (1/n). The time required for its full correction is of order (n). This is a sharp obstruction to proving collective capture by discarding a vanishing fraction of corrective neurons, rather than an impossibility theorem for the conjecture.

## Setup and fixed candidate

For three examples indexed by (a\in\{1,2,3\}), take

\[
x_a=e_a\in\mathbb R^3,\qquad
\phi_1(s)=\tanh s,\qquad \phi_2(s)=2+\sin s,\qquad
y=(4,-1/2,-1/2)^\top.
\]

The inputs are unit vectors with no opposite pair. Both activations are real, nonlinear, have bounded first derivatives on the real line, and are holomorphic on any common strip of width smaller than (\pi/2). Their derivatives are also bounded on each closed narrower strip.

Write (A\in\mathbb R^{n\times3}), (W\in\mathbb R^{n\times n}), and (w\in\mathbb R^n). Define

\[
h_a^{(1)}=\tanh(Ax_a),\quad z_a^{(2)}=Wh_a^{(1)},\quad
h_a^{(2)}=2\mathbf1+\sin z_a^{(2)},\quad
f_a=\frac1n w^\top h_a^{(2)},\quad r_a=f_a-y_a,
\qquad \mathcal L=\frac13\sum_a r_a^2.
\]

The exact gradient flow with mobilities ((n,1,n)) is

\[
\begin{aligned}
\dot w&=-\frac23\sum_a r_a h_a^{(2)},\\
\dot W&=-\frac{2}{3n}\sum_a r_a
  (w\odot\cos z_a^{(2)})h_a^{(1)\top},\\
\dot A&=-\frac23\sum_a r_a
 \bigl[\operatorname{sech}^2(Ax_a)\odot
 W^\top(w\odot\cos z_a^{(2)})\bigr]x_a^\top.
\end{aligned}
\]

Initialization is exactly the specified Gaussian law and (w(0)=0).

Let (q=\mathbb E[\tanh^2 G]>0), where (G\sim N(0,1)). For the usual population second-layer feature Gram matrix, the orthogonal inputs give independent Gaussian second-layer preactivations (Z_a\sim N(0,q)), hence

\[
Q_2=4\mathbf1\mathbf1^\top+
\frac{1-e^{-2q}}2 I_3\succ0.
\]

The target is realizable at every width (n\ge3). Choose the first three rows of the first-layer sample-feature matrix to be (\tfrac12 I_3), and its remaining rows zero. Arbitrary three-sample preactivations can then be assigned separately to every second-layer row. In particular assign one row the feature vector

\[
v=(3,1,1)^\top
\]

and another the feature vector

\[
u=(1,3,3)^\top.
\]

Both use extrema of (2+\sin). Since

\[
y=\frac{25}{16}v-\frac{11}{16}u,
\]

readouts (25n/16,-11n/16) on those two rows and zero on the rest realize (y).

For every possible second-layer feature vector (h\in[1,3]^3),

\[
y^\top h\ge4-\frac32-\frac32=1.
\]

Consequently every readout starts moving positively, and the initial loss derivative is strictly negative:

\[
\dot{\mathcal L}(0)
=-\frac{4}{9n}\sum_{j=1}^n (y^\top h_j^{(2)}(0))^2<0.
\]

## Exact collective trap and the fixed-width statement

Set (r_*=v-y=(-1,3/2,3/2)^\top). Then

\[
r_*^\top v=0,\qquad r_*^\top h\ge0\quad(h\in[1,3]^3).
\]

Every network with nonnegative readouts therefore satisfies (r_*^\top f\ge0), so

\[
\|f-y\|^2
=\|r_*\|^2+2r_*^\top f+\|f-v\|^2
\ge\|r_*\|^2=\frac{11}{2}.
\]

Thus (f=v) is the exact optimum in the positive-readout region and has loss (11/6>0). If every second-layer row has preactivations

\[
(\pi/2,-\pi/2,-\pi/2),
\]

then all its features equal (v) and every activation derivative is zero. The full canonical flow keeps (A,W) fixed. Starting from (w=0), all readouts equal

\[
w_j(t)=1-e^{-22t/3},
\]

and the output tends to (v).

At a terminal state with first-layer sample-feature matrix of rank three, all (w_j=1), and these second-layer extrema, the minimum is locally attracting in the directions normal to its manifold. Here is the finite-dimensional check. The map from (W) to its (3n) sample preactivations is a submersion because the first-layer sample-feature matrix has rank three. In local coordinates consisting of those preactivations, the mean readout, and the remaining parameters, the loss Hessian has a positive quadratic term in the mean readout and in each preactivation displacement: its latter coefficients are proportional to

\[
w_j r_{*,a}\phi_2''(z_{ja}^{(2)})\in\{1,3/2\}.
\]

Its kernel is exactly tangent to the local minimizing manifold. In a sufficiently small compact neighborhood, the resulting quadratic bounds give
(\|\nabla\mathcal L\|_M^2\ge c(\mathcal L-11/6)), where (M) is the positive diagonal mobility matrix and (c>0) may depend on (n). Integrating the associated gradient-flow length estimate shows that sufficiently close trajectories remain in the neighborhood and converge to that minimizing manifold. The displayed exact trajectory enters this neighborhood in finite time. Continuous dependence therefore gives an open set of hidden initial weights, with (w(0)=0) retained, that converges to positive loss. Every such nonempty open set has positive Gaussian probability at fixed (n).

The nonmoving exact center is only an anchor for this local argument. Generic perturbations in its open basin move both hidden feature layers. At (w(0)=0), their first derivatives vanish, but their second derivatives are nonzero away from proper analytic zero sets. For example,

\[
\ddot W(0)=\frac{2}{3n}\sum_a y_a
  (\dot w(0)\odot\cos z_a^{(2)}(0))h_a^{(1)}(0)^\top.
\]

The corresponding expression for (\ddot A(0)) replaces the row feature factor by
(\operatorname{sech}^2(A(0)x_a)\odot W(0)^\top(\dot w(0)\odot\cos z_a^{(2)}(0))\).
For a rank-three first-layer feature matrix these expressions, and the induced hidden-feature accelerations, are not identically zero as analytic functions of the hidden initial parameters. Hence excluding their zero sets preserves positive Gaussian probability. All these statements are fixed-width statements; the neighborhood radii and probabilities have no established uniform lower bound.

## One corrective row: an exact canonical solution

Keep (n-1) second-layer rows at the extrema giving (v), but put one row at the opposite extrema giving (u). Again all activation derivatives vanish. Consequently (A,W) are exactly frozen by the full canonical equations for all time, independently of the readouts. This is an exact invariant family of the given architecture, not a replacement flow.

Let (w_v(t)) be the common readout of the (n-1) rows and (w_u(t)) the remaining readout. Define their total output coefficients

\[
c(t)=\frac{n-1}{n}w_v(t),\qquad d(t)=\frac1n w_u(t),\qquad
\rho=\frac{n-1}{n}.
\]

Then (f=cv+du), and the exact equations from zero initialization are

\[
\begin{pmatrix}\dot c\\\dot d\end{pmatrix}
=\frac23
\begin{pmatrix}\rho&0\\0&1/n\end{pmatrix}
\left[
\begin{pmatrix}11\\1\end{pmatrix}
-
\begin{pmatrix}11&9\\9&19\end{pmatrix}
\begin{pmatrix}c\\d\end{pmatrix}
\right],
\qquad c(0)=d(0)=0.
\]

The Gram matrix is positive definite, with determinant (128). Its unique stable equilibrium is

\[
c_*=25/16,\qquad d_*=-11/16.
\]

Therefore this one neuron necessarily reverses its readout in finite time: initially (dot d(0)=2/(3n)>0), while its limit is negative. Eventually

\[
w_u(t)\longrightarrow-11n/16,\qquad f(t)\longrightarrow y,
\qquad \mathcal L(t)\longrightarrow0.
\]

There is no fixed bound on individual readout size in the conjecture that would exclude this correction. The small initial fraction (1/n) is not a small all-time expressive contribution.

The slow decay rate is the smaller eigenvalue of the displayed linear system. Since its trace is (\tfrac23(11+8/n)) and determinant (512\rho/(9n)),

\[
\lambda_{\mathrm{slow}}\sim\frac{256}{33n}.
\]

Thus a positive-loss plateau of duration growing with (n) coexists with exact eventual fitting. For every fixed time, (d(t)\to0) and (c(t)\to1-e^{-22t/3}). In this exact family,

\[
\lim_{n\to\infty}\lim_{t\to\infty}\mathcal L(t)=0,
\qquad
\lim_{t\to\infty}\lim_{n\to\infty}\mathcal L(t)=11/6.
\]

This explicitly identifies the invalid interchange that would turn a collective finite-time plateau into a finite-width failure theorem.

The exact extrema have Gaussian probability zero. Nevertheless readout reversal is a finite-time strict event, so at each fixed (n) it persists on an open neighborhood of this invariant family. This robustness statement concerns reversal only; it does not claim that every nearby nonstationary hidden trajectory has been proved to fit asymptotically.

## Why the width-uniform probability remains open

Conditional on a rank-three initial first-layer feature matrix, the second-layer sample-preactivation vectors are independent nondegenerate Gaussian vectors. Every fixed open neighborhood of both extremum patterns has positive probability. Requiring every row to lie in the favorable pattern neighborhood produces an all-rows event whose conditional probability is (p(A)^n), with (p(A)<1). That particular event vanishes with width. This does not upper-bound the entire nonlinear basin probability; it invalidates that event as a uniform-probability proof.

The exact rogue trajectory proves that a statement such as “all but (o(n)) rows reach the bad feature vector” cannot by itself establish a positive limiting finite-width loss. An exceptional row can acquire a readout of order (n) and fit the target. It also shows why bounding the fraction of exceptional rows or proving compact-time convergence to the collective trap does not supply the required all-time result.

A genuinely collective proof for this candidate would have to control the signs and later growth of *every* corrective readout, or prove that the evolving first layer suppresses every such correction. Neither property has been established. The Gaussian support argument alone also does not prove that the failure probability tends to zero: during the full flow the neurons share a moving first layer, so treating future rogue events as independent is unjustified.

The assignment allows width-dependent positive loss floors tending to zero. The present obstruction does not exclude that possibility, and the exact (11/6) trap does not establish it. The central conjecture remains open after this route.
