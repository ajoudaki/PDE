# Broad activation classes for canonical fitting on independent inputs

Started 2026-10-15 for the user's request for a broad activation-class
theorem proving zero-loss convergence on fixed linearly independent training
inputs, with arbitrary fixed labels. This is a new direction from the earlier
compression investigation and uses a new study under the shared workflow.

The model is the bias-free two-hidden-layer network
`U=phi1(A X), Z=W U, H=phi2(Z), f=w^T H/n`, with independent Gaussian
initial matrices of variances 1 and 1/n, exactly zero readout, squared loss
`||f-y||²/m`, and block mobilities `(n,1,n)`. Both activations remain fixed
and nonlinear. The initial target is an unconditional Gaussian-start theorem
whose success probability tends to one with width, with all-time loss decay;
any deterministic or stronger almost-sure statement must be separately proved.
Labels have no smallness assumption. Boundedness is not an admissible unproved
trajectory hypothesis. Strip-analytic compatibility, when obtained, is stated
explicitly rather than inferred from real smoothness.

Permitted scientific sources are this study's new artifacts and maintained
docs/ and code/. No other study is a scientific input. The supervisor has
prior conversational exposure to related research, which is not imported as
a proof dependency; independent derivations start in fresh prompt-only contexts.
Current book index and notation and required workflow/skills were read.

## Full bounded-strip extension attempt, 2026-10-16

The latest request is the universal arbitrary-label theorem for **all**
activations satisfying the bounded-strip assumptions, with the canonical
Gaussian initialization, zero readout, and all-block gradient flow unchanged.
This request remains unresolved. The exact target, current conclusions, and
probability gap are consolidated in
[FULL_STRIP_EXTENSION_STATUS.md](FULL_STRIP_EXTENSION_STATUS.md).

Three additional proof routes were pursued. Their conclusions are:

- [STRIP_UNIVERSAL_POSITIVE.md](STRIP_UNIVERSAL_POSITIVE.md) proves initial
  full rank and its finite-time analytic consequence, rederives the
  one-input and small-label results, and identifies the missing all-time
  dissipation estimate. It also computes an order-one contribution from
  first-layer motion to an initially near-critical outer neuron's
  preactivation acceleration. Small outer derivatives alone therefore
  do not preserve useful feature rows.
- [STRIP_UNIVERSAL_NEGATIVE.md](STRIP_UNIVERSAL_NEGATIVE.md) gives an explicit
  three-orthogonal-input bad basin for
  \(\phi_1=\sin\), \(\phi_2=2+\cos\), and \(y=(M,1,1)\), \(M>3\).
  It is accessible from exactly zero readout, has moving hidden features,
  and has positive Gaussian probability at every finite width. Its limiting
  loss is \(2(M-3)^2/33\). No positive probability lower bound uniform in
  width was proved. The root checked the proof; the separately scoped
  internal audit is [FINITE_BASIN_AUDIT.md](FINITE_BASIN_AUDIT.md).
- [STRIP_TAIL_EXTENSION.md](STRIP_TAIL_EXTENSION.md) broadens the sufficient
  structural hypotheses to sublinear outer Euler defects and sufficiently
  flat finite first-activation critical points. These remain restricted
  subclasses and are not the requested universal extension.

Neither exact fitting with probability tending to one nor the weaker
convergence of the limiting loss to zero in probability has been established
for the entire class. Fixed-width bad basins do not settle either question.
The earlier positive subclass theorem below remains valid.

### Width-uniform requirement reaffirmed

The user explicitly rejected fixed-width positive-probability basins as an
answer to the research question. The required target remains exact terminal
fitting with probability tending to one as width increases, under the original
initialization and training. A negative answer must meet the requested
width-independent failure-probability requirement. No new result meeting
either requirement was obtained in the subsequent retry.

[WIDTH_LIMIT_BRIDGE.md](WIDTH_LIMIT_BRIDGE.md) records a scoped obstruction
to one proposed proof shortcut: for one fixed admissible problem, positive
losses of Gaussian-accessible attracting minima accumulate at zero even at
each fixed width. Small loss alone therefore cannot certify exact fitting
through a general positive-loss threshold. This is **not** a width-uniform
counterexample. The root read and checked the complete construction and its
quantifier limitation; it is an internal check only.

Two fresh prompt-only attempts are recorded in
[WIDTH_UNIFORM_POSITIVE.md](WIDTH_UNIFORM_POSITIVE.md) and
[WIDTH_UNIFORM_FAILURE.md](WIDTH_UNIFORM_FAILURE.md).
Neither obtains the required probability estimate. The latter proves a
conditional stationary-loss gap when the outer activation has finitely many
critical values and the terminal first feature matrix has full rank; the
former derives a necessary time-averaged readout identity without assuming
bounded parameters. The root read both complete reports and checked those
limited claims. They do not establish the missing dynamical hypotheses.

## Current target and new strip-admissible result, 2026-10-16

The user clarified that "wide class" means structural regularity hypotheses
comparable to the compression theorem, not a parameterization of selected tails.
**The theorem under smoothness and global Lipschitz continuity alone remains
unresolved.** Neither a universal positive result nor a compatible negative
example with nonvanishing large-width failure probability was established.
Exact tanh/tanh remains unresolved.

There is now a new positive theorem **inside the bounded-strip activation
class**, with explicit additional restrictions. Its complete proof is
[STRUCTURAL_STRIP_FITTING.md](STRUCTURAL_STRIP_FITTING.md). It assumes a bounded
Lipschitz first activation with distinct saturation limits and

\[
\limsup_{R\to\infty}
\frac{\log(1/\sup_{|u|\ge R}|\phi_1'(u)|)}{R^2}=+\infty,
\]

and a nonaffine second activation with \(0<\mu\le\phi_2'\le L\) and bounded
\(\phi_2(u)-u\phi_2'(u)\). These are substantive extra assumptions, not
consequences of smoothness or strip analyticity.

For each fixed linearly independent dataset and arbitrary fixed labels, it
proves exponential fitting for every physical time with probability
\(1-Ce^{-cn}\), finite total parameter travel in the scaled training metric,
and convergence to finite exactly fitting parameters. Constants are independent
of width and time, but need not be uniform over labels or data conditioning.
Boundedness is derived; no small-label restriction is imposed.

One fixed pair working for every such dataset and label vector is

\[
\phi_1(z)=\int_0^z e^{-u^4}\,du,\qquad
\phi_2(z)=z+\tfrac12\tanh z.
\]

Both activations are nonlinear and have strictly positive real derivatives.
They are holomorphic with bounded first derivatives on every common strip
of width less than \(\pi/2\). All labels are realizable at every \(n\ge m\).
For nonzero labels, both hidden feature arrays actually move almost surely.
These checks are in [STRIP_EXAMPLE_CHECK.md](STRIP_EXAMPLE_CHECK.md).

The new proof uses an exact balance for
\(\|W-W_0\|_F^2-\|w\|_2^2/n\), derived and checked in
[DELTA_W_BALANCE.md](DELTA_W_BALANCE.md). Under a first-feature Gram lower bound
\(\kappa I\), it gives a polynomial \(C\kappa^{-3}\) upper bound on the
accumulated residual. Gaussian feature protection lasts longer, closing the
argument. [DELTA_W_AUDIT.md](DELTA_W_AUDIT.md) independently checks the full
closure and quantifiers. The root also checked the complete proof; these are
internal checks, not promotion reviews.

This supplies activation admissibility and an unconditional fitting theorem.
It does not by itself prove a Taylor or Legendre compression theorem, remove
every other hypothesis of an existing compression theorem, or establish
polylogarithmic compression.

Fresh broad retry reports are
[SMOOTH_NEGATIVE_RETRY.md](SMOOTH_NEGATIVE_RETRY.md),
[STRIP_RETRY.md](STRIP_RETRY.md), and
[BROAD_POSITIVE_RETRY.md](BROAD_POSITIVE_RETRY.md).
They record valid intermediate results and the limits of unsuccessful routes.
Rare finite-width basins, invariant flat configurations, positive initial
readout derivatives, and strict-saddle observations are not substitutes for
the required Gaussian-start all-time probability statement.

## Earlier fast-tail result

[TAIL_CLASS_ROUTE.md](TAIL_CLASS_ROUTE.md) proves an unconditional all-time
training theorem for an explicit infinite-dimensional class. The first activation
is bounded, has distinct finite limits, and satisfies a sufficiently rapid
derivative-tail condition. The second has bounded positive derivative and

\[
\frac{|\phi_2(v)|^2}{\phi_2'(u)^2}\le C(1+u^2+v^2)
\qquad(u,v\in\mathbb R).
\]

For every fixed linearly independent unit dataset and every fixed label vector,
there are positive constants independent of width and time such that

\[
\mathbb P\left[\mathcal L_n(t)\le\mathcal L_n(0)e^{-ct}
\text{ for every }t\ge0\right]\ge1-Ce^{-c'n}.
\]

On the same event, the total parameter travel in the metric with squared norm
`||A||_F²/n + ||W||_F² + ||w||_2²/n` is bounded by a deterministic constant
independent of width. All parameters converge to finite, exactly fitting limits.
In particular the normalized readout 2-norm is bounded uniformly in time and
width on this event. The proof derives these bounds; it does not assume them.

The explicit class allows arbitrary smooth positive bounded modulation of

\[
\phi_1'(z)=a(z)e^{-\exp(z^{2k})},\qquad
\phi_2'(z)=h(z)(1+z^2)^{-\alpha/2},
\quad k\ge2,\quad0<\alpha<1.
\]

Each fixed pair works for every fixed dataset and label vector in the stated
class; the constants and width threshold may depend on these fixed objects.
They can be extremely conservative. The result does not promise success for
every initialization at a fixed finite width.

[CORE_EXTENSION_COROLLARY.md](CORE_EXTENSION_COROLLARY.md) proves that the
class can reproduce arbitrary smooth first-activation behavior and arbitrary
smooth strictly increasing second-activation behavior on any prescribed bounded
interval. If both prescribed derivatives are positive, both constructed global
derivatives can remain strictly positive. In particular, the two activations
can agree exactly with tanh on that interval while having different tails.
This does not prove convergence for exact tanh/tanh.

[TAIL_CLASS_AUDIT.md](TAIL_CLASS_AUDIT.md) records a scoped internal check of
the complete fitting proof, including its exponential probability bound. The
root also read the full proof and checked its constants, stopping argument,
probability upgrade, and tail quantifiers. This is not a promotion review.

## The earlier strip obstruction and the unresolved full class

[STRIP_TAIL_OBSTRUCTION.md](STRIP_TAIL_OBSTRUCTION.md) proves that a nonzero
holomorphic derivative uniformly bounded on a strip satisfies
`log(1/delta(R)) <= C exp(c R) + C`, where
`delta(R)=sup_{|x|>=R}|phi1'(x)|`. This rules out the first-layer tail condition
used above, even for one fixed dataset. The entire sufficient fast-tail class
is therefore outside the original bounded-strip hypothesis. Some examples are
entire; analyticity itself is not the obstruction.

This restriction does not disprove fitting for strip-admissible activations.
The new increment balance avoids it by permitting slower first-layer tails
under stronger outer-layer hypotheses. The old statement that this study has
no strip-admissible multi-input fitting example is superseded. The theorem for
the full bounded-strip class, including exact tanh/tanh, remains unresolved.
[INDEPENDENT_ROUTE.md](INDEPENDENT_ROUTE.md) separately
proves a general one-sample exponential-fitting theorem and a multiple-input
landscape proposition. The landscape result is not promoted into an all-time
training claim, and the one-sample result is not substituted for the requested
multiple-input theorem.

## Scope and ownership

The root owns this README, CORE_EXTENSION_COROLLARY.md and
STRUCTURAL_STRIP_FITTING.md.
activation_tail_class derived and wrote TAIL_CLASS_ROUTE.md.
broad_activation_route wrote INDEPENDENT_ROUTE.md, STRIP_TAIL_OBSTRUCTION.md,
and TAIL_CLASS_AUDIT.md. Initial route derivations began in fresh prompt-only
contexts; later proof checking used only the assigned files in this study.
broad_positive_retry wrote BROAD_POSITIVE_RETRY.md and DELTA_W_BALANCE.md;
smooth_negative_retry wrote SMOOTH_NEGATIVE_RETRY.md and DELTA_W_AUDIT.md;
strip_negative_retry wrote STRIP_RETRY.md and STRIP_EXAMPLE_CHECK.md.
The later full-class attempts were written by strip_universal_positive,
strip_universal_negative, and strip_tail_extension in their correspondingly
named reports. The first two began from fresh prompt-only assignments; the
third read only the two assigned proof files in this study.
finite_basin_audit read only the frozen negative report and required skills.
Its later WIDTH_LIMIT_BRIDGE.md is a scoped continuation using that report,
not an independent attempt.
width_uniform_positive and width_uniform_failure wrote their respective
WIDTH_UNIFORM reports from fresh prompt-only assignments.
The root owns FULL_STRIP_EXTENSION_STATUS.md.
No experiment, alternative optimizer, modified initialization, frozen block,
limiting-width replacement, or maintained-book change was used.

Initial HEAD: 99f81da53ffd64ad8d27ce89a45e3232b4eceb90. The shared checkout
contains unrelated tracked and untracked work, which is preserved. No Git
index transaction, book change, or promotion is part of this task.
