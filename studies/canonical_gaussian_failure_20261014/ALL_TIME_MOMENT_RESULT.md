# All-time moment bounds: a counterexample and the precise fitting criterion

The requested large-width fitting conclusion is not established by the
finite-exponent exclusion. Two separate issues matter. First, boundedness
of every fixed moment has a quantifier gap with that exclusion. Second,
an almost-sure or expected all-time readout-moment bound is false at
every fixed width, even for an exactly realizable orthogonal triple
and bounded strip-analytic activations. Neither point disproves moment
tightness in the large-width limit.

This report summarizes complete same-study derivations. It is an
internally checked research result, not a promoted theorem.

## The proposed implication requires control of moment growth

For the unchanged canonical network and \(1\le p<\infty\), write
\[
 X_{n,p}=\sup_{t\ge0}\left(\frac1n\sum_i|w_i(t)|^p\right)^{1/p}.
\]
The finite-exponent theorem has the quantifiers
\[
 \forall M,\delta>0\quad\exists p(M,\delta)<\infty:
 \qquad
 \mathbb P\{X_{n,p(M,\delta)}\le M,\,
                    \mathcal L_n(\infty)\ge\delta\}\longrightarrow0.
\tag{1}
\]
By contrast, an all-time tightness theorem for every fixed exponent would
say
\[
 \forall p<\infty\ \forall\varepsilon>0\quad
 \exists C_{p,\varepsilon}<\infty:
 \qquad
 \limsup_n\mathbb P\{X_{n,p}>C_{p,\varepsilon}\}\le\varepsilon.
\tag{2}
\]
These assertions do not compose automatically. After choosing \(M\),
the exponent in (1) can require a bound \(C_{p(M,\delta),\varepsilon}>M\).
Increasing \(M\) can change the required exponent again.

There is an additional canonical result in
[MOMENT_PROFILE_CLOSURE.md](MOMENT_PROFILE_CLOSURE.md). Every fixed-time
empirical readout moment concentrates:
\[
 \operatorname{Var}\left(\frac1n\sum_i|w_i(T)|^p\right)
 \le C_{T,p}n^{-1/2}+C_{T,p}e^{-cn},
\tag{3}
\]
for fixed \(T,p\), with no all-time hypothesis. Thus a single all-time
quantile bound
\[
 \limsup_n\mathbb P\{X_{n,p}>C_p\}<1
\tag{4}
\]
already implies a fixed-time cap
\(\|w(T)\|_{p,n}\le C_p+o_{\mathbb P}(1)\) at every fixed \(T\).

The positive-fraction theorem supplies a deterministic \(q_\delta(T)>0\)
such that, outside an event of probability tending to zero, loss at
least \(\delta\) at time \(T\) forces at least a fraction \(q_\delta(T)\)
of heads above \(c_\delta T\), where
\[
 c_\delta=\frac{\delta(\sup\phi_2-\inf\phi_2)}{16\|y\|}.
\]
Consequently (4) excludes that terminal loss floor if
\[
 C_p<
 R_\delta(p):=\sup_{0<T<\infty}
           c_\delta Tq_\delta(T)^{1/p}
 \quad\hbox{for some finite }p.
\tag{5}
\]
The function \(R_\delta(p)\) tends to infinity as \(p\to\infty\).
It need not outgrow an arbitrary finite moment profile \(C_p\).
The profile report proves (3)--(5) and constructs an abstract process
with Gaussian-sized moment bounds, finite energy, and the finite-exponent
exclusion, but a positive auxiliary loss floor. That process is explicitly
not a canonical-network counterexample.

Thus proving all of (2) would be useful, but the proposed fitting
argument would still need a strict comparison such as (5), a stronger
reservoir estimate, or a different use of the canonical dynamics.

## A realizable canonical example with unbounded readouts

Take \(x_a=e_a\in\mathbb R^3\), \(y=(1,0,0)\), and the fixed activations
\[
 \phi_1(z)=2+\cos z,\qquad
 \phi_2(z)=(z-1)\operatorname{sech}z.
\tag{6}
\]
They are bounded and nonlinear on the real axis, holomorphic with
bounded first derivatives on any fixed strip of width less than
\(\pi/2\), and their Gaussian population feature Grams are positive
definite. The labels are exactly realizable at every width.

At every fixed width \(n\ge1\), there is a nonempty open set of hidden
initializations with the exact zero readout, having strictly positive
probability under the unconditioned canonical Gaussian law, on which
\[
 \min_i w_i(t)\longrightarrow+\infty,\qquad
 f(t)\longrightarrow(1,0,0).
\tag{7}
\]
All blocks follow the original gradient flow, and both hidden
representations move for almost every initialization in this set.
For every \(p>0\), (7) gives
\[
 \mathbb E\!\left[\sup_{t\ge0}\|w(t)\|_{p,n}^p\right]=\infty,
 \qquad
 \lim_{t\to\infty}\mathbb E\|w(t)\|_{p,n}^p=\infty.
\tag{8}
\]
Finite-time moments are nevertheless finite.

The scalar mechanism is explicit in
[ALL_TIME_MOMENT_OBSTRUCTION.md](ALL_TIME_MOMENT_OBSTRUCTION.md).
The first feature on the fitted sample moves toward \(1\), and those
on the zero-label samples toward \(3\). The positive middle weight
therefore makes the latter outer features decay faster. The readout
diverges to compensate for the shrinking feature on the fitted sample.
A monotone combination \(W+w^2\) traps the trajectory in this region;
the exact equations then force the width-one version of (7).

The full-width extension is
[ALL_WIDTH_FITTING_ESCAPE_ATTEMPT.md](ALL_WIDTH_FITTING_ESCAPE_ATTEMPT.md).
It proves stability of a shrinking tube around a replicated scalar
escape, including perturbations of every trained block. First-layer
offsets contract; middle-row sum differences contract; readout and
within-row differences have integrable drift. An exact tangent-kernel
tracking variable retains the finite-readout correction needed for
positive middle-layer motion. The scalar zero-readout trajectory
enters the tube at a finite time. Continuous dependence then supplies
an open set on the zero-readout initialization slice at each width.
Full support of the canonical Gaussian law gives its positive
probability. This is a nonlinear basin proof, beyond replication on
a Gaussian-null invariant sector.

This is a fitting escape, not a nonfitting example. In particular, it
shows why bounded parameters are a stronger target than vanishing loss.

## What the example does and does not exclude

The Gaussian escape-basin probability is positive at each fixed width,
but its lower bound may deteriorate arbitrarily with width. Equation
(8) disproves expected-moment bounds even after discarding any finite
set of widths:
\[
 \forall n_0\ge1:\qquad
 \sup_{n\ge n_0}\sup_{t\ge0}
          \mathbb E\|w(t)\|_{p,n}^{p}=\infty.
\tag{9}
\]
It does not disprove the weaker, relevant asymptotic statement
\[
 \lim_{M\to\infty}\limsup_{n\to\infty}
       \mathbb P\{X_{n,p}>M\}=0.
\tag{10}
\]
Positive Gaussian probability at each width cannot replace a lower
bound surviving the limit in (10).

The root read and checked the complete moment-profile derivation,
scalar fitting-escape proof, and full nonlinear all-width extension.
A separately assigned scoped mathematical audit of the scalar escape
is recorded in
[ALL_TIME_MOMENT_OBSTRUCTION_AUDIT.md](ALL_TIME_MOMENT_OBSTRUCTION_AUDIT.md).
The full-width proof received a separate complete check in
[ALL_WIDTH_FITTING_ESCAPE_AUDIT.md](ALL_WIDTH_FITTING_ESCAPE_AUDIT.md),
with no mathematical correction required. Its frozen audited hash is
`7db36b675bb8626d6557fae3831f5cfb7ec242fc78f4731b145700e7fb12c103`.
The candidate-status wording at the start of that frozen source
predates the completed audit; this summary records the current status.
Both checks are internal same-study audits, not promotion reviews.
The independent attempt in
[ALL_TIME_MOMENT_ATTEMPT.md](ALL_TIME_MOMENT_ATTEMPT.md) gives another
width-one escape, but its mixed-sign labels are not realizable at
that width; the realizable construction (6) is therefore the relevant
counterexample here. No experiment or other study was used.

The unresolved target remains the all-time large-width statement (10)
with a moment profile strong enough for (5), or a direct proof that
\(\mathbb P\{\mathcal L_n(\infty)\ge\delta\}\to0\) for each fixed
\(\delta>0\). Neither is claimed by the results above.
