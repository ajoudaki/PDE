# Large-width positive search: readout concentration is necessary for a finite bad minimum

2026-10-13. Current scope: the user's positive large-width conjecture, not
width-one counterexamples. This is an internally checked research result,
not a promoted theorem. The unconditional arbitrary-label fitting claim
remains open.

## Headline and exact boundary

For two fully trained tanh hidden layers, three admissible sphere inputs,
arbitrary fixed labels, and width \(n\ge3\), every finite positive-loss local
minimum below the zero-readout loss must satisfy
\[
\frac{\|w\|_2^2}{n}>
n\bigl(\mathcal L(0)-\mathcal L\bigr),
\qquad \mathcal L(0)=\frac{\|y\|_2^2}{3}.
\tag{1}
\]
Here \(w\) is the stored readout in \(f=H^\top w/n\).
Both training feature matrices must have rank one. After the exact
neuron-sign symmetries are used to orient their common features consistently,
exactly one readout has the sign of their aggregate; every other readout has
the opposite sign. That one readout has magnitude greater than the absolute
value of their sum.

Thus a finite bad local minimum that achieves a fixed positive loss
improvement requires readout RMS of order at least \(\sqrt n\), rather than
the order-one scale of the canonical flow on fixed time intervals.
This is a necessary condition, not an existence assertion for such minima.

There is also an actual Gaussian-start consequence. For every fixed
nonzero label vector and admissible triple, there is a fixed \(\eta>0\),
independent of width, such that with probability tending to one,
**any finite bad local minimum approached by the canonical trajectory**
would have to satisfy
\[
\frac{\|w(\infty)\|_2^2}{n}>n\eta.
\tag{2}
\]
The qualifier concerning a local minimum is essential. This does not
exclude convergence along a stable set to a saddle, an unbounded trajectory,
or the large readout in (2). None has been ruled out under the required
Gaussian law.

## Setup and dependencies

Use unit inputs \(x_a\), \(a=1,2,3\), with no parallel or antiparallel pair,
and \(X=[x_1,x_2,x_3]\). This absorbs the book's input division by
\(\sqrt d\) without changing the stored weights or physical time. Set
\[
U=\tanh(AX),\quad H=\tanh(WU),\quad
f=H^\top w/n,\quad r=f-y,\quad
\mathcal L=\|r\|_2^2/3.
\]
Here \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\),
and \(w\in\mathbb R^n\). All blocks train with mobilities \((n,1,n)\).
Initially \(A_{ij}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), independently,
and \(w=0\) exactly. Labels and data do not depend on width. No small-label
condition is imposed in this note.

The finite-state geometric conclusion combines the complete reductions in
[TANH_STATIONARY_ROUTE.md](TANH_STATIONARY_ROUTE.md), Sections 2, 3, and 6,
with the new proof in
[RANK_ONE_CURVATURE_CHECK.md](RANK_ONE_CURVATURE_CHECK.md).
The new scalar sign calculation is independently reconstructed in
[CURVATURE_SCALAR_AUDIT.md](CURVATURE_SCALAR_AUDIT.md).
All are same-study research dependencies. No other study is an input.

## Why (1) holds

At stationarity \(Hr=0\), so \(f^\top r=0\). Consequently
\[
\mathcal L(0)-\mathcal L=\|f\|_2^2/3.
\tag{3}
\]
A bad stationary point below initial loss therefore has nonzero prediction
and nonzero readout.

If \(X\) has rank three, every such finite stationary point is a strict
saddle: a middle-matrix direction that annihilates \(U\) is exactly flat,
and a realizable first-layer direction has a nonzero mixed Hessian with it.
It cannot be a local minimum.

For rank-two \(X\), stationarity first excludes rank-three \(U\). Rank-two
\(U\) cannot give a local minimum: repair the second preactivations in the
two-dimensional row space while moving a first neuron in the remaining
scalar direction. The three-input tanh scalar function has no local
extrema, yielding nearby descent. The separate zero-row and symmetric
feature-line cases are also excluded in the cited complete reductions.

The remaining first features are all equal up to sign to one vector \(u\),
whose three coordinates have distinct nonzero magnitudes. The new
curvature proof considers a realizable infinitesimal scaling of a first
feature, repaired by a middle-matrix change so that the first output
variation is zero. Its residual curvature has the opposite sign to a
corresponding top-row curvature. This opposition follows from strict
convexity and strict concavity after the same scalar change of coordinate;
it is not inferred from scalar curvature alone without checking the
network variations.

If \(H\) has rank two, a readout change cancels the top-row first output
variation and exposes negative curvature. Thus a local minimum must also
have rank-one \(H\). Zero top-feature rows permit nearby descent, and zero
readouts permit an equal-loss redistribution followed by descent. If two
or more readouts are aligned with their aggregate, splitting their top
preactivation scales cancels the first output variation and gives negative
curvature.

The only surviving possibility is exactly one aligned readout, all others
nonzero and opposing it. After orienting the common top feature, write
\(H_i=h^\top\) and \(\alpha=n^{-1}\sum_iw_i\). Then \(f=\alpha h\),
\(|h_a|<1\), and
\[
\|w\|_2>\left|\sum_iw_i\right|=n|\alpha|,
\qquad
\mathcal L(0)-\mathcal L=\alpha^2\|h\|_2^2/3\le\alpha^2.
\]
These inequalities imply (1). They do not show that the surviving sign
configuration is actually a local minimum or is reached by training.

## Gaussian initialization makes the loss improvement width-independent

Here are explicit constants for the short-time argument underlying (2).
Let \(Q\) be the deterministic initial population Gram of the top features,
and write \(\gamma=\lambda_{\min}(Q)>0\). Its positivity for these tanh
inputs and convergence \(H(0)^\top H(0)/n\to Q\) are proved in
[RESIDUAL_INTEGRATION_POSITIVE.md](RESIDUAL_INTEGRATION_POSITIVE.md).
Thus, with probability tending to one,
\[
H(0)^\top H(0)/n\succeq(\gamma/2)I_3,\qquad
\|W(0)\|_{\rm op}\le8.
\tag{4}
\]
The Gaussian norm probability is explicitly bounded in
[POSITIVE_SUPPORT_THEOREM.md](POSITIVE_SUPPORT_THEOREM.md).

For this paragraph only, put \(\lambda=\gamma/2\), \(c=2/\sqrt3\),
\(C=1+8^2+8/2=69\), and
\[
d_*=\frac{\sqrt\lambda}{6C},\qquad
S_*=\frac{\sqrt{2d_*}}c,\qquad
t_*=\frac{S_*}{2\|y\|_2},\qquad
\eta=\mathcal L(0)\left(1-e^{-2\lambda t_*/3}\right)>0.
\tag{5}
\]
These constants depend on the fixed data and labels, not on width.

Let \(S(t)=\int_0^t\|r(s)\|_2\,ds\). Loss monotonicity gives
\(S(t)\le\|y\|_2t\). Starting from \(w=0\), the exact block equations imply
\[
\|W(t)-W(0)\|_F\le D:=c^2S(t)^2/2,
\qquad
\frac{\|H_{\cdot a}(t)-H_{\cdot a}(0)\|_2}{\sqrt n}
\le (1+8^2)D+4D^2.
\]
For \(t\le t_*\), \(S(t)\le S_*/2\), so \(D\le d_*\).
The singular-value estimate in the cited continuation proof then gives
\(H(t)^\top H(t)/n\succeq(\lambda/2)I_3\). As the full tangent Gram
dominates its readout block,
\[
\mathcal L(t_*)\le\mathcal L(0)e^{-2\lambda t_*/3}
=\mathcal L(0)-\eta.
\tag{6}
\]
Every later limiting loss is no larger. If the endpoint is a finite
positive-loss local minimum, combine (1) with (6) to obtain (2).
This uses only a fixed short initial time; it makes no all-time Gaussian
independence assumption.

The energy identity also gives
\[
\frac{\|w(t)\|_2^2}{n}\le t\,\mathcal L(0).
\]
Any trajectory converging to such a bad local minimum must eventually
cross readout mean square \(n\eta/2\), and that crossing cannot occur
before \(t=n\eta/[2\mathcal L(0)]\). This is a necessary time for the
required concentration, not a fitting-time theorem.

## What is and is not resolved

The new result excludes finite bad local minima with ordinary
width-independent readout RMS after a fixed nonzero loss improvement.
It gives a concrete large-width meaning to one part of the proposed
escape-direction intuition. It does not prove that correcting directions
retain enough strength throughout an unbounded training horizon.

A separate, internally checked continuation theorem proves exponential
fitting and finite parameter limits after an explicit finite-state entry
condition. Its all-time boundedness is a conclusion, not a premise.
What remains unproved is entry into that region for arbitrary labels.

In particular, this note does not establish
\[
\mathbb P\!\left\{\lim_{t\to\infty}\mathcal L_n(t)=0\right\}\to1.
\]
The outstanding issues are actual-trajectory control of readout
concentration or escape to infinity, and avoidance of any remaining
non-minimizing stationary limits under the singular zero-readout
initialization law. Those are substantive proof obligations, not
technicalities resolved by initial Gaussian rank.

## Internal checks

The root reconstructed the finite-state argument and its Gaussian-start
corollary. A separate scoped check verified the complete curvature proof
and its incoming rank reductions. Another scoped check verified this
assembly's classification chain, short-time constants and time barrier;
its two notation/wording corrections are applied above. These checks do
not constitute promotion or formal verification. The continuation and
angular criteria have their own recorded check in
POSITIVE_CONTINUATION_CHECK.md. No new network trajectory was simulated.
