# Width-uniform failure attempt: a stationary-loss obstruction

This prompt-only theoretical attempt does **not** establish the requested
width-uniform counterexample. Its new result is a width-independent gap between
zero and positive stationary losses when the outer activation has finitely many
critical values and the first feature matrix has full column rank. This rules
out one proposed way of obtaining positive terminal losses that vanish with
width, under explicitly stated terminal-state conditions. No numerical
experiments or external scientific sources were used.

## Target and exact dynamics

There are three fixed, linearly independent unit inputs, collected in
\(X\in\mathbb R^{d\times3}\). At width \(n\), the parameters are
\(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\). Define
\[
 U=\phi_1(AX),\qquad Z=WU,\qquad H=\phi_2(Z),\qquad
 f=\frac1nH^\top w,\qquad e=f-y,\qquad
 \mathcal L=\frac13\|e\|^2.
\]
The activations act entrywise. The initialization is the one specified in the
assignment: independent standard Gaussian entries of \(A_0\), independent
\(N(0,1/n)\) entries of \(W_0\), and \(w_0=0\). With block mobilities
\((n,1,n)\), put
\[
 B=(we^\top)\odot\phi_2'(Z).
\]
Then the exact gradient flow is
\[
 \dot w=-\frac23He,\qquad
 \dot W=-\frac{2}{3n}BU^\top,\qquad
 \dot A=-\frac23\bigl[W^\top B\odot\phi_1'(AX)\bigr]X^\top.
\]
The requested conclusion would require fixed activations and labels, fixed
\(p>0\) and \(n_0\), and failure probability at least \(p\) for every
\(n\ge n_0\), with strict initial loss decrease and motion in both hidden
features. Time tends to infinity at each finite width before width increases.
None of the results below supplies that probability bound.

## A finite set of critical values gives a stationary-loss gap

Let
\[
 C=\{\phi_2(t):t\in\mathbb R,\ \phi_2'(t)=0\}
\]
be the set of real critical values of the outer activation. Assume that
\(C\) is finite. Fix the label vector \(y\).

**Proposition.** Across all widths, the losses of finite stationary states with
\(\operatorname{rank}U=3\) belong to one finite set depending only on
\(C\) and \(y\). Consequently their positive losses, if any exist, are
bounded below by one positive number independent of width.

**Proof.** Consider a stationary state with nonzero residual, and write
\(S=\{a:e_a\ne0\}\). Stationarity in \(W\) gives
\(BU^\top=0\). Since \(U\) has full column rank, multiplication on the
right by \(U(U^\top U)^{-1}\) gives \(B=0\). Therefore, for every
neuron with \(w_i\ne0\) and every \(a\in S\),
\[
 \phi_2'(Z_{ia})=0,
 \qquad (H_{ia})_{a\in S}\in C^{|S|}.
\]
Let \(V\subseteq\mathbb R^{|S|}\) be the span of these restricted feature
vectors for neurons with nonzero readout, allowing \(V=\{0\}\) if there
are none. The prediction satisfies \(f_S\in V\). Stationarity in \(w\)
gives \(He=0\), hence \(e_S\perp V\). Since
\(e_S=f_S-y_S\), these two facts imply
\[
 f_S=P_Vy_S,
 \qquad e_S=-(I-P_V)y_S,
 \qquad
 \mathcal L=\frac13\|(I-P_V)y_S\|^2,
\]
where \(P_V\) denotes orthogonal projection onto \(V\).

There are only finitely many nonempty subsets \(S\subseteq\{1,2,3\}\).
For each such \(S\), the space \(V\) is the span of a subset of the finite
set \(C^{|S|}\). Thus all the displayed losses belong to the finite set
\[
 \left\{
 \frac13\|(I-P_V)y_S\|^2:
 \varnothing\ne S\subseteq\{1,2,3\},\quad
 V=\operatorname{span}T,\quad T\subseteq C^{|S|}
 \right\}.
\]
Adding zero includes fitting stationary states. Taking the minimum of the
positive elements proves the assertion. This proof does not require a strict
local minimum, nonzero readouts at every neuron, or a Hessian assumption. \(\square\)

In particular, if \(\phi_2'\) has no real zero, a nonfitting stationary
state with full-rank \(U\) must have \(w=0\): any nonzero residual
coordinate forces every readout to vanish. Its prediction is therefore zero
and its loss equals the initial loss. A trajectory that has strictly decreased
its loss cannot converge to such a state.

The proposition applies to finite stationary states. It does not establish
boundedness of trajectories, convergence of parameters, preservation of
\(\operatorname{rank}U\), or absence of escape to infinity.

## Consequence for the proposed vanishing-loss mechanism

Suppose an additional argument established both
\(\mathcal L_n(\infty)\to0\) in probability and that the trajectory has a
finite stationary limit with full-rank \(U\), with probability tending to
one. For a finite critical-value set, let \(\delta>0\) be the gap above.
Then
\[
 \mathbb P\{\mathcal L_n(\infty)>0\}
 \le
 \mathbb P\{\mathcal L_n(\infty)\ge\delta\}
 +\mathbb P\{\text{the stated terminal-state conditions fail}\}
 \longrightarrow0.
\]
Thus a positive-probability failure with terminal losses tending to zero cannot
be obtained merely by selecting different finite stationary traps for an outer
activation with finitely many critical values. An attempted construction must
instead exploit infinitely many critical values, terminal rank loss, escape,
or failure of one of the additional probabilistic hypotheses.

The admissible activation class does allow infinitely many critical values.
For example, \(\phi_2(t)=2+\sin(t)/t\), with its removable value at zero,
is entire and has a bounded first derivative on every fixed horizontal strip.
Its nonzero critical points satisfy \(\tan t=t\), and their critical values
are \(2+\cos t\), giving infinitely many values accumulating at \(2\).
This example only shows that the finite-critical-value assumption is a real
restriction; it is not a failure construction or a basin-probability result.

## The remaining dynamical and probabilistic gap

The positive-readout saturation candidate would require a common nonfitting
trap to capture typical Gaussian initializations even though an open set of
oppositely oriented top features can initially respond differently. Treating
those top features as independently trapped, or independently able to rescue
fitting, is not justified in the assigned architecture. Exactly,
\[
 \dot Z_i=\dot W_iU+W_i\dot U.
\]
Even if \(\phi_2'(Z_{ia})=0\) for all three coordinates of one row, so
that \(\dot W_i=0\), the transport term \(W_i\dot U\) need not vanish.
Consequently scalar outer-activation wells are not invariant preactivation
cells of the full flow.

For a multiscale variant, the necessary unresolved bridge is stronger: one
must show that the canonical coupled dynamics selects a nonfitting terminal
state, possibly with an increasingly small positive loss, on events whose
Gaussian probabilities have a fixed positive lower bound for all sufficiently
large widths. A collection of local minima, realizability, initial positive
definiteness, or a positive basin probability at each fixed width does not
supply this bridge. No such selection argument was obtained here.
