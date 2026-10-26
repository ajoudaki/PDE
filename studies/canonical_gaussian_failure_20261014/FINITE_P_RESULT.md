# Finite-moment strengthening of the bounded-readout exclusion

For each fixed readout bound and positive loss threshold, a sufficiently
large finite normalized moment replaces the maximum-readout bound.
The exponent is independent of width but can depend on the two bounds
and the fixed problem. The proof does not yet give exponent two or four.

This is an internally checked same-study result, not a promoted theorem
or a resolution of the full failure conjecture.

## Precise theorem

Use three orthogonal unit inputs and two fixed nonconstant activations
that are bounded on the real axis and holomorphic on a common strip,
with bounded first derivatives there. Labels are arbitrary fixed real
numbers. Keep the exact bias-free two-hidden-layer architecture,
independent canonical Gaussian initialization, zero initial readout,
and all-block gradient flow with mobilities \((n,1,n)\).

For \(p\ge1\), define the normalized readout norm

\[
 \|w\|_{p,n}=\left(\frac1n\sum_{i=1}^n|w_i|^p\right)^{1/p}.
\]

For every fixed \(M<\infty\) and \(\delta>0\), there exist
\(T<\infty\) and a finite even integer \(p\ge2\), both independent
of width, such that

\[
 \boxed{\displaystyle
 \lim_{n\to\infty}\mathbb P\left\{
      \|w(T)\|_{p,n}\le M,\quad\mathcal L_n(T)\ge\delta
                        \right\}=0.}
\tag{1}
\]

Consequently the same exponent gives

\[
 \lim_{n\to\infty}\mathbb P\left\{
      \sup_{t\ge0}\|w(t)\|_{p,n}\le M,\quad
      \lim_{t\to\infty}\mathcal L_n(t)\ge\delta
                        \right\}=0.
\tag{2}
\]

The terminal loss exists by monotonicity; no finite parameter limit is
assumed. Probability is over unconditioned canonical initialization.
The norm restriction appears inside the excluded event, so it is not
an assumed modification of the dynamics. Every larger fixed exponent
also works. The cases of zero labels, negative norm bounds, or a loss
threshold above initial loss are immediate.

## Why a finite exponent now works

Choose \(B=2M+1\), for \(M\ge0\). The endpoint-pattern argument
fixes a finite horizon \(T\), depending on \(B,\delta\) and the
problem. The new concentration and sampling results supply a fixed
\(q>0\), independent of width, such that

\[
 \mathbb P\left\{\mathcal L_n(T)\ge\delta,\quad
   \frac1n\#\{i:|w_i(T)|\ge B\}<q\right\}\longrightarrow0.
\tag{3}
\]

The neurons in (3) are actual trained neurons. The proof retains the
first-layer feedback in the response comparison; it does not replace
the network by a frozen dictionary or condition on favorable initial
weights.

On the complement of the event in (3), when loss exceeds the threshold,

\[
 \|w(T)\|_{p,n}\ge Bq^{1/p}.
\tag{4}
\]

For \(M>0\), choose any finite even integer satisfying

\[
 p>\frac{\log(1/q)}{\log(B/M)}.
\tag{5}
\]

Then (4) exceeds \(M\), proving (1); monotonicity of loss gives
(2). If \(M=0\), any finite exponent suffices.

The principal new work is (3). First, a soft count of surviving
first-layer feature patterns concentrates under the full coupled
flow. Changing \(k\) initial first-layer rows changes that count
by at most \(C_T\sqrt{k/n}\), while its dependence on the standard
Gaussian middle matrix has Lipschitz constant \(C_T/\sqrt n\).
Product-measure and Gaussian concentration turn a fixed positive
expected count into a fixed positive fraction with probability tending
to one. Constant-path Gaussian forcing then has a fixed positive
conditional probability. Finally, fixed-size sampling, the joint
tagged-neuron response theorem, and exchangeability transfer that
probability to the empirical fraction of actual readouts in (3).

## Scope of the improvement

For finite \(p\), a normalized bound permits an individual readout
as large as \(Mn^{1/p}\). Thus (1)--(2) exclude more trajectories
than the corresponding maximum-readout bounds.

The quantifiers are

\[
 \forall M,\delta>0\quad\exists p<\infty,\ T<\infty.
\]

One fixed exponent working for all \(M,\delta\) is not proved.
In particular, neither \(p=2\) nor \(p=4\) is established in that
sense. For a prescribed exponent the current argument would need
\(q(T)B(T)^p>M^p\); positivity of \(q(T)\) alone does not give
that inequality. The proof may yield an extremely large exponent.
A separate normalized \(L^2\) bound therefore cannot yet be
substituted into this theorem to conclude fitting.

The subsequent analysis in `MOMENT_PROFILE_CLOSURE.md` makes an additional
quantifier distinction explicit: even bounds for every separately fixed
finite exponent do not automatically close the argument if their caps
grow with the exponent. It proves fixed-time moment concentration and
the precise sufficient comparison between those caps and the corrective
fraction. `ALL_TIME_MOMENT_RESULT.md` also records a canonical realizable
fitting escape with positive Gaussian probability at every fixed width.
It rules out almost-sure and expected all-time moment bounds, while
leaving large-width asymptotic tightness open.

The theorem retains the earlier bounded-activation and orthogonal-input
scope. It does not prove readout-moment boundedness, exclude positive
terminal losses shrinking with width, or resolve the original
existential conjecture for all admitted activations and triples.

## Complete derivations and checks

- [Reservoir concentration proof](RESERVOIR_CONCENTRATION_PROOF.md)
  supplies the fixed positive survivor fraction with probability
  tending to one.
- [Empirical sampling and finite-exponent proof](FINITE_P_SAMPLING_ROUTE.md)
  proves (3) and the exact exponent selection.
- [Separate concentration and sampling check](RESERVOIR_CONCENTRATION.md)
  verifies the comparisons, concentration, and constants independent
  of the fixed number of tagged neurons.
- [Finite-power transport analysis](FINITE_P_FRESH_ROUTE.md)
  records useful second- and fourth-moment estimates and the remaining
  quantitative obstacle for those prescribed exponents.

The root read and checked all three scoped reports; the sampling author
also read and checked the complete concentration proof. These are
internal checks with declared inputs, not independent promotion reviews.
