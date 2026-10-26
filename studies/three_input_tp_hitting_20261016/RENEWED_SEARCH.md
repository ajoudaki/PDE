# What the renewed search establishes and what remains open

The requested universal fitting statement remains open, including after
the common-step continuation on 2026-10-17. That continuation proves an
arbitrary-fixed-update extension of one failed shooting branch, quantifies
its coefficient dependence on the update count, and proves output
monotonicity up to the first label overshoot in the positive-coefficient
regime. It does not prove a successful common step for every dataset,
or exclude every common step and finite horizon for one fixed dataset.

An exact
two-update certificate resolves the unequal-label instance \(y=(4,1,1)\)
and an open neighborhood of it. The search also establishes a positive
full-loss decrease under arbitrarily small step caps, an actual
Gaussian-tail singularity, an exact failure of a different two-step
shooting-and-correction strategy, and an endpoint expression for
moving-feature transport. None is a negative example excluding every
common step and finite horizon, and none changes a small-label
qualification of the compression theorems.

## The unchanged question

There are three unit inputs in \(\mathbb R^3\), with no parallel or
antiparallel pair, and arbitrary fixed labels \(y\in\mathbb R^3\).
The canonical model is

\[
z_a^{(1)}=Ax_a,\qquad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\qquad z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\qquad f_a=w^\top h_a^{(2)}/n.
\]

The entries of \(A_0\) and \(W_0\) are independent Gaussians with
variances \(1\) and \(1/n\), respectively, and \(w_0=0\).
All blocks train simultaneously with mobilities \((n,1,n)\), physical
Euler step \(h>0\), and loss
\(\mathcal L_t=\|f_t-y\|^2/3\). Write \(\tau=2h/3\).
Each \(h\) and finite update count is fixed before taking \(n\to\infty\).
The question is whether, for every admissible dataset, some one common
step and finite count satisfy \(\mathcal L_K\le1/2\).

The population identification used throughout is the selected
[explicit Gaussian-program result](../three_input_explicit_tp_geometry_20261016/RESULT.md).
No adaptive steps, changed initialization, frozen blocks, clipping, or
continuous-time limit is substituted for that question.

## A certified fitting case and its open neighborhood

For \(x_a=e_a\) and \(y=(4,1,1)\), exact rational Wick contraction
gives the following genuine fitting witness:

\[
h=\frac{171}{2000},\qquad K=2,
\qquad \mathcal L_2<\frac{1737}{10000}<\frac12.
\]

The exact predictions obey
\(397/100<f_{1,2}<4\) and
\(49/100<f_{2,2}=f_{3,2}<1/2\). Squaring these residual enclosures
proves the loss bound. The computed loss is approximately \(0.169613\),
down from an initial loss of six; the decimal approximation is not used
in the certificate. All blocks obey the original simultaneous optimizer.

The strict inequality persists on an open neighborhood of the input Gram
and labels because the two-step expressions are polynomials in those
quantities. This includes nonorthogonal triples at the same step and count.
The finite-program width limit and strict margin also give a finite-width
success probability tending to one for each dataset in that neighborhood.
Neither assertion permits arbitrary labels throughout the entire
admissible class.

[TWO_STEP_CERTIFICATE.md](TWO_STEP_CERTIFICATE.md) gives the exact
fractions, proof, and reproducible rational evaluator. This supersedes
the earlier frozen reports' statement that this particular unequal-label
instance is unresolved; their other proved statements are unchanged.

## Positive loss reduction below any step cap

For positive labels and input Grams made entrywise nonnegative by independent
input sign changes, every cap \(\bar h>0\) and \(0<\theta<1\)
admit one common \(h\le\bar h\) and finite \(j\) such that

\[
\mathcal L_j\le\mathcal L_0-
 \frac{\theta(2-\theta)}3\min_a y_a^2.
\]

This covers nonorthogonal inputs and arbitrary positive label magnitudes,
but only guarantees the displayed single decrease. Its proof selects a
finite trajectory staying in \(0\le f_a\le\theta y_a\), with at
least one coordinate on that box's outer boundary. The exact identity
\(3(\mathcal L_0-\mathcal L_j)=\sum_a f_{a,j}(2y_a-f_{a,j})\)
then proves the full-loss inequality. The selection uses continuity of
finite-program polynomials, not a flow limit.

Reselecting the common step changes all preceding states. Thus the decrease
cannot be iterated from the selected state while retaining the same step.
[TAIL_FOLLOWUP.md](TAIL_FOLLOWUP.md) gives the proof, explicit finite
horizon, symmetry refinement, and this non-restart limitation.

## A genuine singularity under step refinement

For orthogonal inputs and any strictly positive label vector, fix
\(0<\delta<\min_a y_a\). Let \(K_\delta\) be the first update
with \(\max_a f_{a,K_\delta}\ge\delta\). The exact finite-program
recursion proves, for every sufficiently small positive step,

\[
K_\delta\le 2\log_3(1/\tau)+O_{y,\delta}(1),
\qquad hK_\delta\longrightarrow0,
\]

and

\[
\max_{a,\,t\le K_\delta}
\mathbb E\bigl[(H_a^{(2),t})^2\bigr]
\ge
\frac{\delta}{\tau K_\delta\sum_a y_a}
\longrightarrow\infty.
\]

Here \(H_a^{(2),t}\) is a population coordinate of the last hidden
activation; the expectation is its exact Gaussian-polynomial second moment.
The constants are explicit in [TAIL_SELECTED_FITTING.md](TAIL_SELECTED_FITTING.md).

The mechanism is precise. While every output is below \(\delta\), all
residuals are negative. The named-source polynomials and all source
covariance entries then have nonnegative coefficients or entries. The
same-time Gaussian-conditioning response retains a positive cubic term
in each lower preactivation. After \(k\) such updates its degree is
\(3^k\). The retained Gaussian moment grows factorially and forces a
level crossing within the stated count. Cauchy--Schwarz in the exact
readout-history identity then forces the displayed moment divergence.
No random simulation or cancellation assumption is used.

Thus the refined-step prediction interpolants cannot converge uniformly
on an initial positive time interval to a continuous path starting at zero.
The result compares fixed finite population programs as their common step
varies; it does not exchange the width and step limits. It also does not
exclude successful finite-step fitting: singular, tail-driven programs
could still fit. What fails is a justification based on a uniformly
bounded-feature, continuous small-step limit.

## An actual failed shooting and correction mechanism

Choose orthogonal inputs and labels \(y=(R,0,0)\), with \(R>0\)
fixed before the width limit. The zero labels are compatible: the initial
feature Gram is positive definite. Comparing different large values of
\(R\) is a comparison across admissible fixed datasets.

There is an explicit absolute \(\tau_0>0\) such that

\[
\inf_{0<\tau\le\tau_0}\mathcal L_2(R,\tau)
\longrightarrow\infty\qquad(R\to\infty).
\]

The proof gives \(f_{2,2}=f_{3,2}\ge c(\tau R)^5\), with explicit
\(c>0\). Bounded loss would therefore bound \(\tau R\); the exact
two-step polynomial then bounds the first output, contradicting its
required proximity to \(R\). This excludes only this interval of steps
at update two, not arbitrary update counts.

A more specific common-step choice fits the first output exactly at update
two. Locally write \(s=\tau R\). Such choices exist with

\[
s\sim\left(\frac{729R}{114688000}\right)^{1/13},\qquad
f_{1,2}=R,\qquad
f_{2,2}=f_{3,2}\sim\frac{280}{81}s^5.
\]

The next simultaneous update produces

\[
f_{1,3}-R\sim-\frac{12320}{729}s^9,
\qquad
\mathcal L_2\sim\frac23\left(\frac{280}{81}\right)^2s^{10},
\qquad
\frac{\mathcal L_3}{\mathcal L_2}\longrightarrow\infty.
\]

These are actual canonical prediction asymptotics, not arbitrary parameter
states. The readout correction for samples two and three damages the fitted
sample through its large overlap with their current features. The middle
matrix's contribution is lower order and cannot cancel the displayed
coefficient. [STEP_SHOOTING.md](STEP_SHOOTING.md) derives all constants
and remainders. A different step or later recovery remains possible.

## Full history gives an exact balance but not coercivity

At finite width let \(P_t\) project onto the three current first-layer
feature columns. The scalar moving-span transport satisfies

\[
\sum_{t<K}\operatorname{tr}\!\left[
 W_{t+1}^{\top}W_{t+1}(P_{t+1}-P_t)\right]
=\|W_0(I-P_0)\|_F^2-\|W_K(I-P_K)\|_F^2.
\]

Although both complementary energies separately grow with width, their
difference has a finite fixed-program limit. The identity follows because
each trained rank-one update acts only on the current feature span.
It removes the need to bound the sum of absolute subspace travel, but
does not bound the endpoint on the useful side.

The endpoint has an explicit historical-feature Schur complement: a
nonnegative learned complementary energy, a signed cross term with the
initialized matrix, and a bounded-rank initialization projection term.
The scalar homogeneous balances do not control their sum above.
[TRANSPORT_HYPOCOERCIVITY.md](TRANSPORT_HYPOCOERCIVITY.md) gives the full
finite-width identities and their population limits.

The transport is not always favorable on actual pre-hitting trajectories.
Along the exact target-matching family \(y=(R,0,0)\) above, with
\(s=\tau R\),

\[
\lim_{n\to\infty}\operatorname{tr}\!\left[
 W_2^{\top}W_2(P_2-P_1)\right]
=-\frac{4850}{1357}s^4(1+o(1)),
\qquad \frac12<\mathcal L_2<\mathcal L_1<\mathcal L_0.
\]

Thus negative transport occurs even along a descending segment, not only
after loss overshoot. The calculation projects the learned rank-one
increment onto the complement of the current feature span; its normalized
energy tends to \(4850/1357\). An elementary Gaussian matrix norm bound
makes the initialization and cross terms lower order, even for the adaptive
feature projector. [ADVERSE_TRANSPORT.md](ADVERSE_TRANSPORT.md) gives the
complete proof and population-first order of limits. This refutes a
universal nonnegative-transport claim, not an integrated compensation
allowing negative terms, and not fitting itself.

## What would constitute the missing advance

Finite-stage nondegeneracy, output-level crossing, or a successful scalar
shot does not imply simultaneous fitting. The decisive requirement remains
control of the actual residual vector after some components change sign,
using one common step. At that point coefficientwise positivity no longer
applies, while signed readout terms can cancel or amplify large historical
features.

A positive resolution must prove, for every admissible dataset, that some
permitted common-step path enters \(\|f-y\|^2\le3/2\).
A negative resolution must give one
admissible dataset for which every permitted common step and finite count
misses it. The present calculations do neither. They exclude specific
proof strategies and give new exact information about reachable states;
they must not be reported as resolving the universal question.

## Further common-step analysis on 2026-10-17

The three new reports are [QUARTIC_GLOBAL.md](QUARTIC_GLOBAL.md),
[COMMON_STEP_TOPOLOGY.md](COMMON_STEP_TOPOLOGY.md), and
[ALL_STEPS_OBSTRUCTION.md](ALL_STEPS_OBSTRUCTION.md). Their conclusions
are route-level results, not a resolution of the universal target.

For positive labels and input Grams orientable to nonnegative entries,
any common-step trajectory staying between zero and its labels through
update \(t\) satisfies

\[
f_{a,t+1}-f_{a,t}
\ge\frac{\tau}{3}\sum_b(y_b-f_{b,t})\ge0.
\]

The proof compares the lower-response polynomials, the successive
forward-source covariances, and the readout writes using nonnegative
Wick pairings. If one prediction equals its label while another remains
below target, this inequality forces the fitted prediction strictly above
its label at the next update. Thus completed coordinates cannot simply
be retained during subsequent positive-error updates. For any fixed
\(0<\theta<1\), all common steps keeping the prefix through \(K\)
in \(0\le f_a\le\theta y_a\) are at most
\(O_{y,\theta}(3^{-K/2})\), with an explicit factorial bound in the
report. Their nested intersection is only zero. Requiring a fixed
earlier positive loss decrease makes that intersection empty at a late
enough horizon. These facts exclude that particular nested-box argument,
not finite fitting or constructions permitting residual sign changes.

For orthogonal inputs and labels \(y=(R,0,0)\), fix any \(K\ge2\).
There is an actual branch of common-step choices fitting the first
label exactly at update \(K\), with

\[
f_{1,K}=R,\qquad
f_{2,K}=f_{3,K}=c_K R^{p_K}(1+o(1)),\qquad c_K>0,
\]

as \(R\to\infty\), where \(p_2=5/13\), \(p_3=37/85\), and
\(p_K\to3/7\). Every earlier update on this branch is predominantly
driven by the first label. Its terminal loss diverges for every fixed
\(K\). The learned middle matrix is rank one at the leading scale,
and the normalized target and transverse upper features have inner
product tending to one. Thus lower-tail concentration does not yield
upper-feature separation on this branch. Each \(R\) is fixed before
the width limit; this is not a fixed-data all-step counterexample.

The update-count dependence matters. An exact analysis of the positive
coefficient recursion gives

\[
\log c_K=
-\left(\frac23\log3-\frac{16}{63}\log2\right)2^K+O(K^2).
\]

Factorial suppression is therefore real. But formally choosing \(K\)
large enough for it to offset \(R^{p_K}\) forces \(s=\tau R\) to
a finite value below one, outside the proved large-\(s\), fixed-\(K\)
trajectory regime. This is a coefficient-recursion result and a boundary
on its use, not a growing-count trajectory theorem.

The remaining positive mechanism tested was whether a rare lower
Gaussian tail could create a large final response while earlier learned
matrix writes remain small, leaving the initialized matrix dominant.
This balance differs from the rank-one branch above. Its proposed use
requires upper bounds on all preceding response moments, source-response
corrections and signed memory terms. For \(y=(R,0,0)\), the zero-label
samples already have positive residuals after the first update, so
coefficient positivity does not justify discarding their later effects.
For nonorthogonal inputs, moving a lower row along one input also changes
its other sample preactivations. No actual-network simultaneous-fitting
theorem was obtained from this mechanism.

There is a proved scalar mechanism test, explicitly not a network result.
For \(p_1(x)=x\), \(p_{t+1}=p_t+\tau^2p_t^3\), and a standard
Gaussian \(X\), every fixed \(R>0\) and sufficiently large \(K\)
admit one common \(\tau_K>0\) such that

\[
K\tau_K\,\mathbb E[p_K(X)^4]=R,\qquad
K\tau_K\to0,\qquad
\sup_{j<K}\mathbb E[p_j(X)^4]\le3\cdot15^{5/2}.
\]

The proof uses a pointwise polynomial envelope for all earlier iterates,
a factorial lower bound for the last leading monomial, and continuity
in the common step. Nevertheless the penultimate twelfth moment diverges.
Thus this scalar construction verifies that a last-update moment jump is
possible, while also showing why bounded earlier fourth moments cannot
replace bounds on the actual higher response moments. Section 8 of the
topology report supplies the complete proof, read and checked by root.
Its coupled-network application remains unproved.

The same selected scalar family has uniformly vanishing normalized
overlaps between its final squared feature and each individual earlier
squared feature. Section 9 proves a quantitative bound by an integrable
Gaussian envelope and Hölder interpolation. This still does not control
projection onto their entire span: small pairwise overlaps need not offset
an ill-conditioned historical Gram inverse. Root checked the complete
derivation. Neither scalar statement supplies the full historical
innovation estimate or the actual-network fitting bridge.

The quartic lift gives a separate exact diagnostic: its 15 input-polynomial
coefficients can represent every compatible dataset, but their actual
Euler evolution requires additional even factor moments. Canonical sign
symmetries do not remove them. The report's stationary classification and
homogeneity calculations independently recover earlier limitations; they
are not new canonical convergence results.

Root read and reconstructed the full derivations. The fixed-count shooting
baseline was checked by another author in
[ALL_STEPS_OBSTRUCTION_AUDIT.md](ALL_STEPS_OBSTRUCTION_AUDIT.md), with
its frozen hash and non-history-blind internal-review status stated there.
Its subsequent coefficient extension is root-checked but outside that
frozen packet. The topology report is internally checked, not independently
reviewed. No compression qualification was altered.

## Checks and source scope

The new shooting and tail statements were independently checked in
[RENEWED_AUDIT.md](RENEWED_AUDIT.md), conditional on the supplied finite
Gaussian-program identification. That audit did not independently certify
the underlying tensor-program master theorem. Root reconstructed the
proofs and separately recomputed the nontrivial rational constants. The
transport baseline was read and checked by root; further extensions and
their check status are recorded in the study README.

Root also reconstructed the complete adverse-transport extension, including
the exact projection coefficient, elementary net argument, adaptive-projector
cross bound, and descending-loss qualification. That extension has not
received a separate isolated audit; its status is an internally checked
derivation, not promoted material.

[TWO_STEP_CERTIFICATE_AUDIT.md](TWO_STEP_CERTIFICATE_AUDIT.md) independently
reproduces every fitting-certificate prediction fraction using a different
contraction arrangement: analytic conditioning over the lower reverse
sources, followed by pairings of labeled upper Gaussian positions. It
also checks the strict-margin neighborhood and fixed-program width-limit
consequences. Root read that audit completely. The box-selection extension
was checked by root; it is outside these frozen independent audit packets.

In the earlier renewed-search round, the three fresh scoped routes shared
only the stipulated source and their
assigned predecessor artifact before their candidates were frozen.
Subsequent cross-pollination is disclosed in the relevant reports. The
tail route disclosed an accidental sibling-summary exposure and is not
labeled a blind independent attempt. No stochastic experiment, maintained
book or compression-document change, Git-index mutation, or commit was made.

A primary-source applicability screen of
[Chen, Yang, Zhao and Gu](https://arxiv.org/html/2503.09565v2)
did not supply a theorem for this model: their displayed assumptions
require bounded activation derivatives, their readout initialization is
nonzero, and their finite-stage conclusion does not establish the present
common-step hitting statement. The paper is not a proof dependency here.
