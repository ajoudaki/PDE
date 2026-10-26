# A canonical finite-time exclusion of bounded heads and a positive loss floor

The maximum-readout condition below has been strengthened to a finite
normalized moment in `FINITE_P_RESULT.md`. For each fixed bound and loss
threshold, that newer theorem chooses a finite exponent independent of
width. The proof below remains a valid earlier special case.

For bounded strip-analytic activations and orthogonal inputs, the
canonical network cannot, with asymptotically positive probability,
maintain a fixed positive loss floor while all its readouts remain
bounded by one width-independent constant. This report proves that
claim by combining response-aware Gaussian probes with nearly constant
feature reservoirs. It does not prove a uniform readout bound, exact
fitting, or the negation of the full conjecture.

The proof uses three complete same-study derivations:
`TAGGED_RESPONSE_ROUTE.md`, `CONSTANT_FEATURE_RESERVOIR.md`, and the
endpoint-pattern section of `MEMORY_PROBE_CORRECTOR.md`. Their constants
and order of choices are recorded below. The root read and checked the
response and deterministic endpoint arguments; the reservoir is derived
in this study. These are internal checks, not promotion reviews.

## Exact statement

Let the three unit inputs be orthogonal. Let both activations be
nonconstant, bounded on the real axis, and holomorphic on a common
strip with bounded first derivatives there. Use the exact canonical
Gaussian initialization, zero readout, and mobilities \((n,1,n)\)
from the conjecture. Write

\[
U=\phi_1(AX),\quad Z=WU,\quad H=\phi_2(Z),\quad
f=H^\top w/n,\quad r=f-y,\quad
\mathcal L_n=\|r\|^2/3,\quad \kappa=2/3.
\]

For every fixed \(M<\infty\) and \(\delta>0\), there is a
deterministic finite \(T\), independent of width, such that

\[
\lim_{n\to\infty}\mathbb P\left\{
\|w(T)\|_\infty\le M,\quad \mathcal L_n(T)\ge\delta
\right\}=0.
\tag{1}
\]

Consequently

\[
\lim_{n\to\infty}\mathbb P\left\{
\sup_{t\ge0}\|w(t)\|_\infty\le M,\quad
\mathcal L_n(\infty)\ge\delta
\right\}=0.
\tag{2}
\]

The statement is unconditional: the event in (1) is measured under the
unconditioned canonical Gaussian law. The head bound occurs inside the
event being excluded; it is not a conclusion about typical trajectories.
If \(y=0\), the initialized network already fits and the statement
is immediate. Below let \(Y=\|y\|>0\). It suffices to consider
\(M\ge0\) and \(\delta\le Y^2/3\), since other relevant events
are empty.

Bounded strip derivatives imply the bounded real derivatives through
order three needed in the response theorem. Indeed, apply the Cauchy
integral estimate to \(\phi_\ell'\) on a fixed circle of radius
less than the strip width about any real point. This bounds each of its
first two derivatives uniformly on the real axis. Orthogonal rotation
of the inputs preserves the Gaussian law, so take \(X=I_3\).

## Why a constant feature must accumulate a large head

Put
\(\Delta=\sup\phi_2-\inf\phi_2>0\).
For any prescribed \(\gamma>0\), boundedness of \(\phi_2''\)
provides finite points \(z_-,z_+\) such that

\[
|\phi_2'(z_\pm)|\le\gamma,
\qquad \phi_2(z_+)-\phi_2(z_-)\ge\Delta/2.
\tag{3}
\]

For example, the quadratic Taylor bound gives
\(|\phi_2'(z)|^2\le2\|\phi_2''\|_\infty
(\sup\phi_2-\phi_2(z))\), and the analogous bound near the
infimum. Points approaching those two extrema prove (3).

The eight feature vectors \(h^\varepsilon=\phi_2(z^\varepsilon)\),
with \(z^\varepsilon\in\{z_-,z_+\}^3\), obey

\[
\max_\varepsilon |(h^\varepsilon)^\top V|
\ge(\Delta/4)\|V\|\qquad(V\in\mathbb R^3).
\tag{4}
\]

This follows by averaging their outer products: with
\(d=(\phi_2(z_+)-\phi_2(z_-))/2\ge\Delta/4\) and
\(c=(\phi_2(z_+)+\phi_2(z_-))/2\), the average is
\(d^2I+c^2\mathbf1\mathbf1^\top\).

For the full network or any top-row cavity retaining denominator
\(n\), differentiation of \(B(t)=\sum_i w_i(t)^2/n\) gives

\[
\dot B=-2\kappa[\|r\|^2+y^\top r],\qquad
y^\top\int_0^T r(t)\,dt
=-\int_0^T\|r(t)\|^2\,dt-\frac{B(T)}{2\kappa}.
\tag{5}
\]

The zero initial readout is used in the integrated identity. If the
cavity loss is at least \(\delta/2\) throughout the interval,
(4)–(5) select one pattern satisfying

\[
\left|(h^\varepsilon)^\top\int_0^T\bar r(t)\,dt\right|
\ge aT,\qquad a=\frac{3\delta\Delta}{8Y}>0.
\tag{6}
\]

The selected pattern may depend on the entire cavity, which is
independent of the omitted Gaussian rows.

## Choosing the horizon and the probe accuracy

Choose once and for all

\[
T>\frac{2(M+2)}{\kappa a}.
\tag{7}
\]

Condition temporarily on a cavity initialization with initial
middle-layer operator norm at most a fixed sufficiently large \(M_0\).
The response theorem supplies a cavity-measurable kernel
\(K=Q+\chi\) on \([0,T]\), bounded by a deterministic \(K_0\)
depending on \(T,M_0,Y\) and the activations. Crucially this bound
does not depend on the fixed number of omitted rows. For each missing
Gaussian row \(G_i/\sqrt n\), its response-aware probe satisfies

\[
\widehat z_i(t)=F(t)^\top G_i-
\kappa\int_0^t K(t,u)\widehat w_i(u)
       [\phi_2'(\widehat z_i(u))\odot\bar r(u)]\,du,
\qquad
\dot{\widehat w}_i=-\kappa\phi_2(\widehat z_i)^\top\bar r,
\quad \widehat w_i(0)=0,
\tag{8}
\]

where \(F=\bar U/\sqrt n\). The probes are conditionally iid.

Let \(P_j=\|\phi_2^{(j)}\|_\infty\),
\(H_0=\sqrt3P_0\), and
\(C_T=\kappa^2 K_0Y^2H_0T^2/2\).
If \(\sup_t\|F(t)^\top G_i-z^\varepsilon\|\le\eta\),
the endpoint argument gives

\[
\sup_{t\le T}\|\widehat z_i(t)-z^\varepsilon\|
\le(\eta+C_T\gamma)e^{C_TP_2}.
\tag{9}
\]

To see the point of (9), bounded activations give
\(|\widehat w_i(t)|\le\kappa YH_0t\) for every probe,
and (3) bounds its integrand by a constant times
\(t[\gamma+P_2\|\widehat z_i-z^\varepsilon\|]\).
Gronwall proves (9), including the entire memory history.

Choose positive \(\eta,\gamma\) so that

\[
(\eta+C_T\gamma)e^{C_TP_2}\le\frac{a}{2YP_1}.
\tag{10}
\]

Nonconstancy implies \(P_1>0\). Then choose the endpoints in (3).
Equations (6), (9), and the head equation give, for the selected
pattern,

\[
|\widehat w_i(T)|
\ge\kappa aT-\kappa YP_1T
       \sup_t\|\widehat z_i-z^\varepsilon\|
\ge\kappa aT/2>M+2.
\tag{11}
\]

These choices all precede the confidence and width limits. They do
not require a uniform-in-time response estimate.

## Gaussian sampling and transfer to the actual network

Fix an arbitrary confidence error \(\epsilon>0\). The constant
feature reservoir gives, outside an event of probability at most
\(\epsilon+o_n(1)\), a seed of norm at most a deterministic \(D\)
whose forcing path approximates any one of the eight constant targets
within \(\eta/2\). The same construction works simultaneously for
all eight targets, and \(D\) is uniform over them and over the fixed
number of omitted rows.

The feature tape is bounded in operator norm by
\(\sqrt3\|\phi_1\|_\infty\), and its normalized action obeys

\[
\int_0^T\|\dot F(t)\|_F^2dt
\le\|\phi_1'\|_\infty^2\mathcal L_n(0).
\tag{12}
\]

This follows from the exact cavity energy identity and \(X=I_3\).
The finite-grid Gaussian small-ball estimate, followed by translation
by the seed, therefore gives a deterministic \(p_*>0\) such that
each independent \(G_i\), conditional on this cavity, has

\[
\mathbb P\left\{
\sup_{t\le T}\|F(t)^\top G_i-z^\varepsilon\|\le\eta
\ \middle|\ \text{cavity}\right\}\ge p_*.
\tag{13}
\]

For clarity, the translation factor is at least \(e^{-D^2/2}\).
The centered small-ball probability has a positive lower bound using
only \(T\), \(\eta\), the tape bound, and (12). Its proof projects
the Gaussian onto the finite span of a time grid; the orthogonal
remainder vanishes on that grid and is controlled by its expected
integrated squared derivative. These bounds are independent of width.
The probability \(p_*\) can be extremely small but is independent
of the fixed number of tags. Selection of the pattern in (6) uses
only the cavity, so it does not invalidate (13).

Choose a fixed integer \(s\) so large that
\((1-p_*)^s\le\epsilon\), and delete those predetermined \(s\)
top rows. Conditional independence implies that, on the reservoir
event, a cavity satisfying the loss floor has probability at most
\(\epsilon\) of having none of its \(s\) probes satisfy (11).

Now let \(n\to\infty\), with every preceding constant, including
\(s\), fixed. The response theorem gives jointly for these actual
tagged neurons

\[
\max_{i\le s}\sup_{t\le T}
|w_i(t)-\widehat w_i(t)|\longrightarrow0
\quad\text{in probability}.
\tag{14}
\]

Its bulk comparison also gives
\(\sup_{t\le T}|\mathcal L_n(t)-\bar{\mathcal L}_n(t)|
\to0\) in probability. Thus on the event in (1), outside a
vanishing exception, the cavity loss at \(T\) is at least
\(\delta/2\), and hence so is its loss at every earlier time.
The cavity dissipates its own loss. But (11) and (14) then force an
actual head to exceed \(M\), except on the sampling failure event.

A sufficiently large fixed \(M_0\) excludes only an exponentially
small Gaussian operator-norm event. Combining the errors proves

\[
\limsup_{n\to\infty}
\mathbb P\{\|w(T)\|_\infty\le M,\mathcal L_n(T)\ge\delta\}
\le2\epsilon.
\]

Since \(\epsilon\) was arbitrary and \(T\) in (7) did not depend
on it, (1) follows. Monotonicity of the actual loss and event inclusion
give (2). This order of choices avoids exchanging finite-width
infinite time with a width limit.

## What this does and does not settle

If one separately proved tightness in probability of
\(\sup_{t\ge0}\|w_n(t)\|_\infty\), then (2) would imply
\(\mathcal L_n(\infty)\to0\) in probability. The proof is to
choose a fixed large head bound with small exceptional probability,
then apply (2) at each fixed positive loss threshold.

Neither that tightness nor exact terminal fitting has been proved.
The event \(\mathcal L_n(\infty)>0\) also includes losses shrinking
to zero with width. The finite-critical-loss gap report gives an
additional bridge for appropriate critical accumulation points, but
its trajectory hypotheses remain separate. Nonorthogonal inputs and
unbounded admitted activations are also outside this theorem.

Thus the result closes a canonical Gaussian sampling/feedback step for
a broad bounded subclass. It excludes a specified bounded-head,
fixed-floor failure mechanism, rather than resolving the existential
conjecture.
