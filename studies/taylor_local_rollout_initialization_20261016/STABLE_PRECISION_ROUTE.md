# Stable-precision alternatives: bounded route assessment

Supersession note: this records the earlier route assessment. The subsequent
explicit-clock construction, complete rounding/assembly proofs, and two
independent reviews are assembled in **STABLE_RESULT.md**. The open status
below is historical for this assessment, not the current study outcome.

Status: **no completed repair of the local initializer**, 2026-10-16.
This is a bounded theoretical investigation, not an impossibility theorem
for neural initialization. No experiments, dense runs, or paper edits were
performed. The current finite-difference/transport initializer does not meet
the new precision requirement. Computing normalized physical-time jets
directly removes finite-difference cancellation, but leaves the existing
continuation instability. Direct jets in a global analytic clock are a
different, potentially useful route; the clock and numerical proof are not
supplied by the current results.

## Scope and unchanged target

Inputs were `paper/main.tex`, `compact_selected.tex`,
`compact_initialization.tex`, `compact_width.tex`, and
`compact_foundations.tex`, restricted to the setup, source geometry,
initialization, and source-to-runtime interfaces; and this study's
`RESULT.md`, `LOCAL_JETS.md`, `LOCAL_CONTINUATION.md`, and
`ALTERNATIVE_COMPILER.md`. No other studies or review reports were read.
Required rigorous-math, canonical-notation, and conjecture-investigation
instructions were applied. This scoped assignment replaces author startup.

The model is the paper's Gaussian initialized network with zero readout,
normalized input (v=x/\sqrt d), forward equations

\[
z^{(1)}=W^{(1)}v,\qquad
z^{(j)}=W^{(j)}h^{(j-1)},\qquad
h^{(j)}=\phi_j(z^{(j)}),\qquad
f_n=w^\top h^{(L)}/n.
\]

Residuals are (r_a=f_n(x_a)-y_a), and the loss is
(m^{-1}\sum_a r_a^2). Backward responses and block mobilities are
exactly `cp:backward` and `cp:flow`. In mobility coordinates

\[
\theta=(W^{(1)}/\sqrt n,W^{(2)},\ldots,W^{(L)},w/\sqrt n),
\qquad F(\theta)=-\frac2m\sum_a r_a\nabla_\theta f_n(x_a),
\]

the dense equation is (\dot\theta=F(\theta)). Activation regularity,
the small-label condition, the positive population Gram gap (\gamma),
and the declared passive panel are unchanged. Write

\[
\lambda=\gamma/m,\qquad \ell=\log(en),\qquad T=32\ell/\lambda.
\]

A base source (g(t)=G(\theta(t))\in\mathbb R^n) is a declared forward
feature or a training backward response. Its initialized image must be
formed by the same initialized linear map applied to its approximant.
The goal remains the paper's all-time prediction error (Y/n), including
the fitted endpoint, with its original retained-state bound. The source
tolerance (\eta) is `cp:selected-tolerance`; at fixed parameters,
(\log(1/\eta)=O(\ell)). The source construction has
(J=O_{\rm fixed}(\sqrt\ell+\log\ell)) panels and degree
(K=O(\ell)). Source-space rank is (O(JK)), whose square produces
the retained-state bound.

The stronger qualification concerns numerical precision, not just these
real-coordinate counts. A sufficient bit allowance (n^{o(1)}) is not
being called practical or logarithmic here.

## 1. Normalized physical-time jets do not fix transport

The direct normalized recurrence at time zero, using a time scale (R_0),
is

\[
a_0=\theta(0),\qquad
a_{k+1}=\frac{R_0}{k+1}[s^k]
 F\!\left(\sum_{i=0}^k a_i s^i\right).
\tag{1}
\]

It computes (a_k=R_0^k\theta^{(k)}(0)/k!) in exact arithmetic.
Composing the forward/backward recursions with this series computes
normalized source jets. Unlike coalescing finite differences, (1) has
no explicit (h^{-k}) amplification. Suitable activation polynomials
are already constructed in `cp:init:sec:activation`. This observation
alone is not a rounding theorem for (1).

More decisively, the current transport still maps a degree-(N_b) jet to
the next degree-(N_{b+1}) jet by

\[
\widehat c_{b+1,k}
=q_b^k\sum_{j=k}^{N_b}\binom jk d_b^{j-k}\widehat c_{b,j},
\quad q_b=R_{b+1}/R_b,\quad
d_b=(t_{b+1}-t_b)/R_b.
\tag{2}
\]

On every complete half-radius panel (d_b=1/2) and (q_b\ge1).
For the current degree schedule (N_b=16N_{b+1}), put
(k=N_{b+1}\ge1). The absolute row sum of this linear map is at least

\[
q_b^k\binom{2k}{k}2^{-k}
\ge\frac{2^k}{2k+1}.
\tag{3}
\]

Indeed the central binomial coefficient is the largest of the (2k+1)
nonnegative coefficients whose sum is (4^k). The (j=2k) term is
present because (2k\le N_b). Thus even one complete recentering has
an exponentially large absolute condition number on these intermediate
coefficients. Formula (3) is a property of the specified linear algorithm,
not a counterexample realized by a neural network. It rules out replacing
the finite-difference supplier by an independently rounded jet supplier
and claiming uniform stability of the unchanged transport.

Consistently, the existing sufficient input tolerance is

\[
\delta=\frac{\eta/128}{64\,4^J5^{N/15}},
\qquad N=16^J O(\ell+J).
\tag{4}
\]

Its logarithm is (O(N+\ell)), still much larger than the desired
logarithmic scale in the supplied bound. The bound on (N) is sufficient,
not a lower bound on all neural-specific algorithms. Correlated rounding
errors arising from a perturbed vector field could behave better than
arbitrary coefficient perturbations, but that requires a separate
backward-error argument; (2)--(4) do not provide one.

## 2. Direct jets in a global time variable: the viable unresolved bridge

Let (\psi) be a holomorphic, injective clock mapping the unit disk into
the certified complex time domain, with (\psi(0)=0) and
\(\psi(\xi_T)=T\) for a real (0<\xi_T<1). Define

\[
\Theta(\xi)=\theta(\psi(\xi)),\qquad
H(\xi)=G(\Theta(\xi)).
\]

The important alternative is to compute their coefficients directly from

\[
\Theta'(\xi)=\psi'(\xi)F(\Theta(\xi)),\qquad
\Theta_{k+1}=\frac1{k+1}[\xi^k]
 \left\{\psi'(\xi)F\!\left(\sum_{i=0}^k\Theta_i\xi^i\right)\right\}.
\tag{5}
\]

It would not first compute approximate physical-time jets and transform
them. This distinction avoids importing the condition number of (2).
If 

\[
\sup_{|\xi|<1}\|H(\xi)\|_2\le B,
\]

then its Taylor coefficients satisfy (\|H_j\|_2\le B), and truncation
at degree (P) has error at most

\[
\frac{B\xi_T^{P+1}}{1-\xi_T}\quad(0\le\xi\le\xi_T).
\tag{6}
\]

Independent errors of size (\varepsilon_c) in these *composed*
coefficients contribute at most
(\varepsilon_c/(1-\xi_T)). Consequently a clock with

\[
\log\frac1{1-\xi_T}=O(J)
\tag{7}
\]

would allow (P=\exp(O(J))O(\ell+J)=n^{o(1)}) and coefficient
accuracy requiring only (O(\ell+J)) bits. This is a proved conditioning
statement **conditional on the clock and the coefficients**. It is not
a proof that the nonlinear recurrence (5) produces those coefficients
with that precision.

There is useful existing stability information for a possible proof.
`cp:init:eq:restart-radius` supplies a tube of radius
(b_n^{-1}=O(\sqrt{n\ell})) about the true complex trajectory and a
pairwise field Lipschitz constant (L_n=O(\sqrt\ell)). Canonical
real-then-vertical paths in the flaring domain have physical length
(O(T)=O(\ell)). For an analytic approximate path (u(t)) remaining
in that tube, with defect (d(t)=u'(t)-F(u(t))), direct integration
along any such path \(\Gamma\) gives

\[
\|u(z)-\theta(z)\|
\le \exp\!\big(L_n\operatorname{length}(\Gamma)\big)
\left(\|u(0)-\theta(0)\|+\int_\Gamma\|d(t)\|\,|dt|\right).
\tag{8}
\]

This follows by parametrizing the path by arclength and applying the
scalar integral inequality to the norm of the difference. An error
budget small enough that the right side is below (b_n/2) closes the
tube induction. The resulting crude amplification has logarithm
(O(\ell^{3/2})), a fixed polylogarithmic precision scale. Thus the
available complex Lipschitz estimates do not themselves force
(n^{o(1)}) bits for this alternative.

Three missing steps prevent a compiler theorem:

1. **Clock construction.** Produce an explicit clock satisfying (7),
   its required inverse values at the deterministic source nodes, and
   sufficiently accurate coefficients through (P), with proved
   (n^{o(1)}) scalar work and modest polylogarithmic precision.
   An existence statement about uniformization does not supply this
   algorithm. The explicit rectangle clock in `cp:jets` uses
   (\chi=\pi T/(8r_0)). With the guaranteed rectangle width
   (r_0\asymp\ell^{-1/2}), it yields
   (\log(1/(1-\xi_T))=\Theta(\ell^{3/2})), so the degree justified
   by (6) is exponential in (\ell^{3/2}), not (n^{o(1)}).

2. **Rounded recurrence.** Show that truncation, activation approximation,
   and every rounded operation in (5) produce an analytic perturbation
   with a controlled integrated defect in (8). Bounding the true
   coefficients does not bound the intermediate expressions of an
   arbitrary coefficient circuit. A recursion error in the clock variable
   becomes a forcing divided by (\psi') in physical time, so its
   integrated size, and the preimage lengths of the chosen contours,
   must be accounted for. Substituting a global bound on (\psi')
   into an unrelated Gronwall estimate can lose the desired precision.

3. **Final source and assembly transfer.** Evaluate the composed source
   polynomials at the original (O(JK)) source nodes, then form paired
   initialized images and discard the temporary (P)-jet. This would
   preserve the source generator count. It still needs the separate
   finite-precision selected-geometry argument described below.

These are concrete obligations, not a claim that only routine details
remain. No full new conformal-map or coefficient-rounding theory was
attempted in this bounded check.

## 3. Computing only the source span

The source-to-runtime theorem needs an approximating space; it does not
need every physical-time derivative. A sufficient stable alternative
would supply locally computable vectors (u_1,\ldots,u_s\in\mathbb R^n),
with (s=O(JK)), and certify, for every required source,

\[
\sup_{t\in[0,T]}
 \left\|g(t)-\sum_{i=1}^s a_i(t)u_i\right\|_2\le\eta/32,
\qquad
\sup_{t\in[0,T]}\sum_i|a_i(t)|\le\Lambda_n,
\qquad \Lambda_n\le n^{C_0},
\tag{9}
\]

where (C_0) is independent of (n). The functions (a_i) would be
proof witnesses, not retained forcing tables. If each computed generator
has Euclidean error at most (\eta/(32\Lambda_n)), the corresponding
approximation error is at most (\eta/16), by the triangle inequality.
Applying an initialized map of norm at most eight still leaves room in
the source tolerance after a constant tightening. Thus (9), with
polynomially bounded generator magnitudes, would support logarithmic
input precision and the original generator count.

No estimate of the form (9) follows from the present existence of a small
global Taylor space. That space uses coefficient vectors from all source
panels. The local generator matrix need not have a quantitatively
well-conditioned sampling map onto it, and the existing recentering
weights are exponentially large. Thresholded SVD can control the error
on its supplied columns; it cannot establish (9) on later sources without
a bound on their coefficient weights or a dynamical residual estimate.
Keeping all (N) origin jets instead would abandon the stated retained
size. This is an unresolved neural-specific source-generation bridge,
not a generic analytic-function impossibility claim about the network.

## 4. What allowing a longer prefix changes

The existing transport proof does offer a formal precision/locality
tradeoff. If a dense prefix ends at a later anchor with (q) source
panels still missing, then its continuation degree and logarithmic jet
tolerance become

\[
N_{\rm tail}=16^q O(\ell+q),\qquad
\log(1/\delta_{\rm tail})=O(N_{\rm tail}+\ell).
\tag{10}
\]

Taking (q\le\log_{16}\ell) makes both (O(\ell^2)). This only
bounds the remaining continuation stage; it does not certify how the
prefix and its terminal jet are computed in finite precision.

The physical interpretation matters. With the paper's
(h(t)=\log(1+2\mathcal K r_{\rm cap}e^{\nu t})/(2\mathcal K)),
(\nu=\lambda/4), after (t\ge C_{\rm fixed}\log\ell) the source
radius obeys (R(t)\ge a_*t) for some fixed (a_*>0). Indeed
(r_{\rm cap}\asymp\ell^{-1/2}), and once
(\nu t\ge2\log(1/(2\mathcal K r_{\rm cap}))),
(\log(1+2\mathcal K r_{\rm cap}e^{\nu t})\ge\nu t/2).
A complete half-radius panel then multiplies time by at least
(1+a_*/2). Hence a prefix of length
(\tau_n=T/\ell^c), with a sufficiently small fixed
(0<c<\min\{1,\log(1+a_*/2)/(2\log16)\}), leaves at most
(\log_{16}\ell) panels eventually, allowing the continuation
budget (10).

Here (\tau_n/T\to0), but (\tau_n\asymp\ell^{1-c}\to\infty).
It is **not a vanishing-physical-time rollout**. Moreover (c) can be
very small under the supplied activation/depth constants, so this is
not evidence of a useful practical shortening. Keeping a genuinely
vanishing prefix and replacing (n^{o(1)}) precision by a modest
polylogarithm is not achieved by this observation.

## 5. End-to-end numerical qualification and conclusion

Even a stable source supplier would not automatically establish the
user's full numerical qualification. The present selected construction
uses exact source bases, exact initialized additions, exact rank decisions,
and exact sparse metrics. `compact_initialization.tex` explicitly leaves
finite-precision ranks, barrier comparisons, and infinite-time evolution
to new perturbation arguments. These are additional requirements; they
are not proved impossible. The training Gram has a certified margin,
but this is not a lower singular-value bound for every source generator
matrix. A robust approximate-basis/selection argument could avoid
unnecessary inversion of tiny singular values, but must propagate its
losses through the actual source and selected-dynamics theorem.

The bounded conclusion is therefore:

- Direct normalized physical-time jets do not repair the current
  transport at logarithmic precision.
- Direct composed jets in a suitable global clock avoid that particular
  condition number. Equations (6)--(8) identify why modest precision
  remains plausible, but the clock, rounding, and assembly bridges are open.
- Source-space-only construction has the explicit missing certificate (9).
- An (o(T)) prefix can reduce the existing continuation allowance to
  a fixed power of (\log n), at the cost of a prefix whose physical
  duration diverges; it does not solve the original local requirement.

No successful stable local compiler, no practical float64 guarantee, and
no impossibility result for all neural-specific compilers is claimed.

## Source snapshot and check

This note was self-checked algebraically against the cited interfaces;
it has not received an independent complete review. Git HEAD was
`99f81da53ffd64ad8d27ce89a45e3232b4eceb90`; the index was empty. Only this
assigned note was edited. Source SHA-256 hashes were:

| Input | SHA-256 |
| --- | --- |
| `paper/main.tex` | `a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6` |
| `paper/compact_selected.tex` | `cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd` |
| `paper/compact_initialization.tex` | `f50b3d6f45d7aebdb37cfe6486b0f55637be5c7fc27386e52094112ca76f091a` |
| `paper/compact_width.tex` | `e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe` |
| `paper/compact_foundations.tex` | `44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a` |
| `RESULT.md` | `0c25939f0352f1e8c45d2024b05008654f59c9ed404311adb9061a91c70d010e` |
| `LOCAL_JETS.md` | `4df6e89a4881914ad59299c1c114ad7038a340453dfa22681191d60f4fe98a9d` |
| `LOCAL_CONTINUATION.md` | `a88137832c7190de7b601b13a53f0157d2727e0d6093953e5a0624b9617654c5` |
| `ALTERNATIVE_COMPILER.md` | `d70598fc2aec1fee2457d264522c72c19d9c9738a1ad07b3f0c19c8864d53738` |
