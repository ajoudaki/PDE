# Scoped probability obstruction, round 3

This is a prompt-only independent route. No study or book research artifacts were read. The required proof, conjecture-audit, and canonical-notation skills were applied. No training experiments or Git operations were performed.

The width-uniform failure-probability question remains open on this route. The new result is a finite-width obstruction to a specific rank-loss mechanism: for linearly independent inputs and a broad class of first activations, every active second-layer neuron at a positive-loss local minimum must sit at a critical point of the second activation on every sample with nonzero residual. First-layer rank collapse cannot replace that requirement. A separate exact invariant gives a conditional protection against first-layer critical-point trapping.

## Contract and notation

There are three unit inputs \(x_a\in\mathbb R^3\), \(a=1,2,3\), with no pair equal up to sign. The network and loss are

\[
h_a^{(1)}=\phi_1(Ax_a),\qquad
z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=\phi_2(z_a^{(2)}),\qquad
f_a=\frac1n w^\top h_a^{(2)},\qquad
r_a=f_a-y_a,\qquad
L=\frac13\sum_a r_a^2.
\]

Here \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Gradient flow has mobilities \(n,1,n\) for \(A,W,w\), respectively. The initialization has independent centered Gaussian entries with variances \(1,1/n\) for \(A,W\), and \(w(0)=0\) exactly. The activations are nonlinear, analytic on a strip containing the real axis, and have bounded first derivatives. The prescribed limiting second-feature Gram matrix \(Q_2\) is positive definite.

The original question asks whether some fixed admissible choices give a probability bounded below by a positive constant, for all sufficiently large \(n\), of strict initial loss descent, positive limiting loss, and nonconstant trajectories in both hidden layers. Time tends to infinity at each finite width before width tends to infinity.

The propositions below add explicit hypotheses; they are not answers for all admissible choices. In particular, pairwise noncollinearity does not imply that the three inputs are linearly independent.

## A necessary condition at every positive-loss local minimum

**Proposition 1.** Suppose \(X=[x_1\ x_2\ x_3]\) is invertible, \(n\ge3\), and every real critical point \(t\) of \(\phi_1\) satisfies

\[
\phi_1(t)\phi_1''(t)<0.
\tag{1}
\]

The condition is vacuous if \(\phi_1'\) never vanishes. It holds for \(\phi_1(t)=\sin t\). At any local minimum of \(L\), for every sample with \(r_a\ne0\),

\[
w\odot\phi_2'(z_a^{(2)})=0.
\tag{2}
\]

Consequently, each neuron with nonzero readout weight must have \(\phi_2'(z_{ja}^{(2)})=0\) on every sample with nonzero residual. This conclusion does not assume that the first-feature matrix has full rank.

**Proof.** Introduce \(U=AX\in\mathbb R^{n\times3}\). Since \(X\) is invertible, \(U\) is a valid local coordinate for the first-layer parameters. Let \(H_1,H_2\in\mathbb R^{n\times3}\) have columns \(h_a^{(1)}=\phi_1(U_{:a})\) and \(h_a^{(2)}\), respectively, and define

\[
b_a=W^\top\bigl(w\odot\phi_2'(z_a^{(2)})\bigr)\in\mathbb R^n.
\]

First-layer stationarity gives

\[
0=\frac{\partial L}{\partial U_{ia}}
 =\frac{2}{3n}r_a b_{ia}\phi_1'(U_{ia}).
\tag{3}
\]

If \(\phi_1'(U_{ia})\ne0\), then \(r_a b_{ia}=0\). If \(\phi_1'(U_{ia})=0\), the second derivative in that coordinate is

\[
\frac{\partial^2L}{\partial U_{ia}^2}
=\frac{2}{3n}r_a b_{ia}\phi_1''(U_{ia}).
\]

The terms involving first derivatives of the network vanish because \(\phi_1'(U_{ia})=0\). Nonnegativity of this second derivative and (1) imply

\[
r_a b_{ia}h_{ia}^{(1)}\le0.
\tag{4}
\]

The same inequality holds with equality when \(\phi_1'(U_{ia})\ne0\). On the other hand, stationarity in \(W\), paired with \(W\) in the Frobenius inner product, gives

\[
0=\langle\nabla_WL,W\rangle_F
=\frac{2}{3n}\sum_{i,a}r_a b_{ia}h_{ia}^{(1)}.
\tag{5}
\]

Every summand is nonpositive by (4), so every summand vanishes. At a critical point of \(\phi_1\), condition (1) also gives \(h_{ia}^{(1)}\ne0\). Combining with (3) proves

\[
r_a b_a=0\quad\text{for every }a.
\tag{6}
\]

There are now two rank cases. If \(H_1\) has column rank three, stationarity of row \(j\) of \(W\) gives

\[
0=w_j H_1\bigl(r\odot\phi_2'(Z_{j:})\bigr),
\qquad Z=WH_1.
\]

The injectivity of \(H_1:\mathbb R^3\to\mathbb R^n\) implies \(w_jr_a\phi_2'(Z_{ja})=0\) for all \(j,a\), which is (2).

Otherwise \(\operatorname{rank}H_1<3\le n\), so choose nonzero \(v\in\ker H_1^\top\). For arbitrary \(u\in\mathbb R^n\), the perturbation

\[
W_\varepsilon=W+\varepsilon u v^\top
\]

preserves \(WH_1\), hence preserves the outputs, residuals, and loss exactly. Every sufficiently nearby point on this flat path is also a local minimum: a small neighborhood of that point lies within the original local-minimum neighborhood, and its loss equals the original minimum value. Applying (6) at these nearby points, for \(r_a\ne0\), gives

\[
0=b_a(W_\varepsilon)
=b_a(W)+\varepsilon v\,u^\top
  \bigl(w\odot\phi_2'(z_a^{(2)})\bigr).
\]

The first term is zero by (6). Set \(u=w\odot\phi_2'(z_a^{(2)})\). Since \(v\ne0\), the resulting identity forces \(\|u\|^2=0\), proving (2). \(\square\)

**Corollary 1.** Under Proposition 1, if \(\phi_2'\) never vanishes and \(y\ne0\) is realizable, every local minimum has zero loss.

**Proof.** If a local minimum had a nonzero residual, (2) would force \(w=0\). A point with \(w=0\) has loss \(\|y\|^2/3\), independent of its hidden parameters. If such a point were a local minimum, every sufficiently nearby choice of hidden parameters with \(w=0\) would also be a local minimum. Readout stationarity would therefore give

\[
H_2(A,W)y=0
\]

on an open set of hidden parameters. Each component is real analytic on the connected Euclidean hidden-parameter space, so it vanishes identically. One can verify the identity extension by restricting to a line from a point in the open set to an arbitrary hidden-parameter point: the resulting real-analytic function of one variable vanishes on an interval and therefore on the whole line. Thus every realizable output \(f=H_2^\top w/n\) would satisfy \(y^\top f=0\). Realizability of \(f=y\) would imply \(\|y\|^2=0\), a contradiction. \(\square\)

The argument is deterministic and independent of the gradient-flow mobility. It excludes positive-loss local minima for, for example, a sine first activation and a tanh second activation with linearly independent inputs. It also covers first and second activations whose derivatives never vanish. It does not exclude positive-loss local minima for the original activation class, which permits critical points of the second activation and first-activation extrema violating (1).

## An exact invariant against bounded first-layer critical-point trapping

**Proposition 2.** Suppose the three inputs are orthonormal and \(\phi_1(t)=\sin t\). Write \(U=AX\). If \(\cos U_{ia}(0)\ne0\), then it remains nonzero at every finite time. For each first-layer neuron \(i\),

\[
I_i=n\|W_{:i}(t)\|^2
   +2\sum_{a=1}^3\log|\cos U_{ia}(t)|
\tag{7}
\]

is constant. If \(\sup_{t\ge0}\|W_{:i}(t)\|\le M_i<\infty\), then

\[
|\cos U_{ia}(t)|
\ge\exp\!\left(\frac{I_i-nM_i^2}{2}\right)>0
\quad\text{for every }a,t.
\tag{8}
\]

Thus a bounded \(W\) trajectory cannot approach a critical point of this first activation.

**Proof.** Orthonormality gives \(X^\top X=I_3\), so the mobility in the \(U\) coordinates remains \(n\). With \(b_a\) as above, the exact equations are

\[
\dot U_{ia}=-\frac23r_a b_{ia}\cos U_{ia},
\qquad
\dot W_{:i}=-\frac{2}{3n}\sum_a
r_a\sin U_{ia}\bigl(w\odot\phi_2'(z_a^{(2)})\bigr).
\tag{9}
\]

Each hypersurface \(\cos U_{ia}=0\) is invariant. Local uniqueness, including backward uniqueness on a finite interval, prevents a trajectory starting outside it from reaching it at a finite time. The finite-dimensional flow has no finite-time escape: the loss identity bounds the time integral of the squared velocity in the fixed positive mobility metric, and Cauchy--Schwarz consequently bounds the parameter displacement on every finite interval. Thus this argument applies on every finite horizon.

Differentiating both terms in (7) using (9) gives

\[
\begin{aligned}
\frac{d}{dt}\bigl(n\|W_{:i}\|^2\bigr)
&=-\frac43\sum_a r_a b_{ia}\sin U_{ia},\\
\frac{d}{dt}\left(2\sum_a\log|\cos U_{ia}|\right)
&=\frac43\sum_a r_a b_{ia}\sin U_{ia}.
\end{aligned}
\]

This proves conservation. Since \(-2\log|\cos U_{ia}|\ge0\), rearranging (7) shows that every one of these three nonnegative terms is at most \(nM_i^2-I_i\), which is (8). Under the stated Gaussian initialization, none of the finitely many cosines vanishes almost surely. \(\square\)

The bound is genuinely finite-width: its constant can be exponentially small in \(n\). Boundedness of \(W\) was assumed, not proved. The result cannot be used to exchange the time and width limits.

## What this does and does not resolve

1. **Established:** Under the explicit hypotheses of Proposition 1, rank loss of \(H_1\) cannot support a bad local minimum with a nonzero active second-layer derivative on a nonzero-residual sample. Equation (2) is necessary even when \(H_1\) is rank deficient.
2. **Established:** For a sine first activation and orthogonal inputs, bounded weights protect all first-layer preactivations from their critical points through the exact invariant (7).
3. **Not established:** Neither result proves exact fitting with probability tending to one. Absence of bad local minima does not by itself exclude convergence to nonminimal degenerate critical points or unbounded trajectories. Moreover, the initialization lies on the singular submanifold \(w=0\), so a full-parameter almost-everywhere saddle-avoidance assertion would not automatically apply.
4. **Not established:** The original conjecture allows both rank-deficient input triples and activations outside the sign condition (1), and allows critical points of \(\phi_2\). The propositions do not cover those choices.
5. **Still decisive:** A general no-go proof needs a finite-width, exact-fitting bridge. Compact-time convergence to an infinite-width flow whose loss tends to zero controls failure above any fixed positive loss threshold; it does not control the event \(L_n(\infty)>0\). The supplied existence of arbitrarily small positive-loss traps rules out using a universal gap in bad critical losses to repair this step.

The narrow remaining gap for a stronger protected-seed route is an estimate valid at infinite time that either preserves enough fitting directions at each finite width or excludes the basin of every positive-loss limiting state with probability tending to one. The invariant above supplies one conditional protection, but neither boundedness nor a readout-rank lower bound follows from it. For the unrestricted activation class, the probability of capture by second-layer critical-point traps remains unresolved.
