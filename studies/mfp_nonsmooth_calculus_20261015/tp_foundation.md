# TP III foundation audit for fixed nonsmooth programs

This is a scoped source and proof audit, not an established-book addition.
The primary source is Greg Yang, *Tensor Programs III: Neural Matrix Laws*,
[arXiv:2009.10685v3](https://arxiv.org/abs/2009.10685v3), 8 May 2021,
frozen locally as
`data/generated/mfp_nonsmooth_calculus_20261015/sources/tp3-v3.pdf` and its
text extraction. Source page numbers below are the paper's printed pages.
The only established scientific inputs consulted were the finite-language
sections of `docs/02-gaussian-reuse.qmd` and `docs/notation.qmd`.

**Verdict.** Theorem 2.10, interpreted with Remark 2.12, supplies the
empirical-law foundation for a fixed, parameterless program of Borel
polynomial-growth coordinate maps and named Gaussian matrix/transposed-matrix
calls. This includes bounded discontinuous gates, products with polynomial
expressions, and singular Gaussian roots and query Grams. Appendix L's proof
supports this reading: it does not assume continuity of the gates or silently
discard singular histories. It does not by itself supply a nonsmooth
derivative theorem, causal empirical-scalar feedback, or uniform finite-width
scalar moments. An independently proved moment bound of some order strictly
larger than each requested \(p\), together with the empirical conclusion,
does give scalar convergence in every finite \(L^p\).

At singular covariance, one source sentence needs a precise interpretation:
the regression coefficients of Remark 2.12 need not equal the individual
smooth named-source derivative coefficients. Their resulting response field
is equal. For a discontinuous map, a regression response is generally not
the expected ordinary derivative on its selected smooth branches.

## Exact specialization of Theorem 2.10

Fix finitely many vector types, each a copy of \(\mathbb R^n\), and finitely
many named matrices \(W:\mathbb R^n_\tau\to\mathbb R^n_\sigma\).
For each name, the entries are independent \(N(0,\sigma_W^2/n)\), with
fixed \(\sigma_W>0\); different names are independent. A transpose call uses
the actual same matrix. A zero-variance matrix can instead be replaced by
the deterministic zero action. The roots form fixed finite Gaussian tuples,
iid over coordinate indices, independent of the matrices; their covariance
may be singular. Different types may use the independent root tuples of the
maintained book. Constant vectors are fixed scalar broadcasts.

The finite acyclic vector program uses only:

1. a fixed Borel map \(F:\mathbb R^k\to\mathbb R\), applied coordinatewise,
   satisfying \(|F(x)|\le C(1+\|x\|)^d\);
2. \(Wh\) and \(W^Tu\), with their declared types.

All coefficients, root laws, coordinate maps and the number of instructions
are fixed as \(n\to\infty\). In particular, “parameterless” permits fixed
deterministic numerical constants; it excludes finite-width random scalars
being fed into later coordinate maps. A finite composition of polynomially
bounded maps is polynomially bounded. Thus polynomials, ReLU, a specified
ReLU slope gate

\[
g(t)=\mathbf1_{t>0}+c_0\mathbf1_{t=0},\qquad c_0\in\mathbb R\text{ fixed},
\]

and finite sums and products of these maps satisfy the value-growth
condition. Measurability is implicit in the paper's expectations and is
made explicit here.

For any fixed same-type tuple \(v_n^1,\ldots,v_n^k\), and any fixed Borel
polynomially bounded test function \(\psi\), the theorem states

\[
\frac1n\sum_{i=1}^n\psi(v_{n,i}^1,\ldots,v_{n,i}^k)
\longrightarrow
\mathbb E\psi(V^1,\ldots,V^k)
\quad\text{almost surely}.
\tag{1}
\]

Here the capital letters are the recursively constructed scalar
representatives described below. The source fixes a product probability
space over widths in Appendix L, p. 60; in particular (1) implies the
coupling-independent convergence in probability of these statistics.
The quantifier is for every fixed test, not a single event on which all
measurable tests simultaneously converge. Finite families of tests and
programs can be combined. Countably many bounded continuous tests determining
weak convergence, together with the squared Euclidean norm, also give
almost-sure empirical \(\mathcal W_2\) convergence on that coupling.

This is a direct specialization of Definition 2.1 and Setup 2.2 (pp. 6–7),
Theorem 2.10 (p. 9), and Remark 2.12 (p. 10). Types can be erased into the
paper's common coordinate space while retaining independent root blocks and
all matrix names. Only the type-compatible instructions are used. The
resulting scalar construction restricts to the separate type populations
of the maintained book. No rectangular-width extension is needed.

Terminal normalized averages are covered as tests in (1). A fixed polynomial
in finitely many such averages converges to the same polynomial in their
limiting expectations, by ordinary continuity. These terminal scalar
operations must not be silently fed back into the vector program.

## The finite evaluator for nonsmooth maps

Give type \(\tau\) its scalar population \(\Omega_\tau\), with expectation
\(\mathbb E_\tau\). A vector's capitalized representative lives on its
type. Coordinate instructions apply their literal maps, including their
specified values on discontinuity sets. Root means and covariances remain
the declared ones.

For a named matrix \(W:\tau\to\sigma\), list its forward calls
\(y_r=Wh_r\) and reverse calls \(v_s=W^Tu_s\) chronologically. Write their
inputs as \(H_r\) on \(\Omega_\tau\) and \(U_s\) on \(\Omega_\sigma\).
Associate centered Gaussian sources \(\xi_r\) to the forward calls and
\(\zeta_s\) to the reverse calls, with

\[
\begin{aligned}
\operatorname{Cov}(\xi_r,\xi_t)
  &=\sigma_W^2\mathbb E_\tau[H_rH_t],\\
\operatorname{Cov}(\zeta_s,\zeta_v)
  &=\sigma_W^2\mathbb E_\sigma[U_sU_v].
\end{aligned}
\tag{2}
\]

Different oriented matrix groups, including opposite orientations of one
matrix, are independent Gaussian source groups and independent of the
roots. This independence concerns the sources, not the complete output
fields.

At a current forward call \(y=Wh\), let \(H\) be its already constructed
input and include **all** earlier reverse calls in the following list.
Define the deterministic matrix and vector

\[
C_{st}=\mathbb E_\sigma[U_sU_t],\qquad
b_s=\mathbb E_\tau[\zeta_s H],\qquad a=C^+b,
\tag{3}
\]

where \(C^+\) is the Moore–Penrose pseudoinverse. The returned field is

\[
Y=\xi+\sum_s a_sU_s.
\tag{4}
\]

The reverse rule is the same with the two types and orientations exchanged:
at \(v=W^Tu\), use earlier forward calls, with
\(C_{rt}=\mathbb E_\tau[H_rH_t]\),
\(b_r=\mathbb E_\sigma[\xi_rU]\), and
\(V=\zeta+\sum_r(C^+b)_rH_r\).
An empty opposite-call list gives zero response. The source variance in
(2) is an uncentered input second moment: a constant-one input has variance
\(\sigma_W^2\), not zero.

Equations (3)–(4) are Remark 2.12's rule, with the variance factor already
included in \(b\). In the paper's notation, \(U_s=Z^{y^s}\),
\(\zeta_s=\widehat Z^{W^Ty^s}\), \(H=Z^x\), and
\(a_s=\sigma_W^2\mathbb E[\partial Z^x/\partial\widehat Z^{W^Ty^s}]\)
*by its generalized definition*. Lemmas L.3–L.4 (pp. 62–64) justify using
the complete earlier opposite-query list, even if some calls are not
explicit ancestors of the current input.

This is a finite causal evaluation. Before a new action, the old fields,
their source expressions, their Grams and the vector \(b\) are already
defined. The new source covariance extends an input Gram, hence is positive
semidefinite, including at rank loss. Every fixed field is bounded by a
polynomial in the finite root/source list, since the coordinate maps have
polynomial growth and the response coefficients are fixed finite numbers.
All required moments therefore exist. The prescription comprises a finite
list of finite-dimensional Gaussian integrals, deterministic matrix
pseudoinverses and scalar algebra. It is not a claim that these integrals
have elementary closed forms or that rank decisions are numerically
well-conditioned. In particular, this nonsmooth evaluator should not be
described as the maintained smooth evaluator's inverse-free formal
differentiation rule without an additional argument.

### Singular coefficient invariance

The system \(Ca=b\) is always consistent. If \(c\in\ker C\), then

\[
\mathbb E_\sigma\left(\sum_s c_sU_s\right)^2=c^TCc=0,
\qquad
\mathbb E_\tau\left(\sum_s c_s\zeta_s\right)^2
=\sigma_W^2c^TCc=0.
\]

Consequently \(c^Tb=0\), so \(b\in\operatorname{ran}C\). Two solutions of
\(Ca=b\) differ by an element of \(\ker C\), and hence yield the same
response \(\sum_s a_sU_s\) almost surely. The pseudoinverse chooses the
minimum Euclidean norm coefficient vector; the field is the invariant
object. A linearly independent subset of the query inputs gives the same
field by solving its nonsingular Gram system. Lemma L.4 supplies the
corresponding invariance when the list is enlarged with available queries.

Suppose now that the current input has a globally specified smooth
expression in the named sources, with polynomial growth of the expression
and its first partials, and put

\[
d_s=\mathbb E_\tau[\partial_{\zeta_s}H].
\]

Gaussian integration by parts, valid also at singular covariance by
writing the Gaussian vector as a linear image of independent standard
Gaussians, gives

\[
b=\sigma_W^2Cd,\qquad
a=\sigma_W^2C^+Cd.
\tag{5}
\]

Thus \(a=\sigma_W^2d\) need not hold componentwise. What does hold is

\[
\sum_s a_sU_s=\sigma_W^2\sum_s d_sU_s
\quad\text{almost surely}.
\tag{6}
\]

For example, with \(\sigma_W=1\), make two distinct named calls with the
same constant-one input, so their sources satisfy
\(\zeta_1=\zeta_2\) and \(U_1=U_2=1\). For the smooth named expression
\(H=\zeta_1\), the derivative vector is \((1,0)\), while

\[
C=\begin{pmatrix}1&1\\1&1\end{pmatrix},\quad
b=\begin{pmatrix}1\\1\end{pmatrix},\quad
C^+b=\begin{pmatrix}1/2\\1/2\end{pmatrix}.
\]

Both corrections equal one. Remark 2.12's sentence that the definitions
agree must therefore be read as equality of the correction when the
covariance is singular, or as componentwise equality after choosing an
independent source basis. This qualification does not invalidate the
theorem or its proof: Appendix L defines and uses the total regression
correction.

### Why a branch derivative is insufficient

Let \(W_{ij}\sim N(0,1/n)\), \(h=W\mathbf1\),
\(u_i=\mathbf1_{h_i>0}\), and \(v=W^Tu\). The representative of \(h\)
is \(G\sim N(0,1)\). The reverse response in (3) is

\[
C=1,\qquad b=\mathbb E[G\mathbf1_{G>0}]
=\frac1{\sqrt{2\pi}}.
\]

Thus

\[
V=\zeta+\frac1{\sqrt{2\pi}},\qquad
\zeta\sim N(0,1/2).
\tag{7}
\]

The usual branch derivative of the gate is zero away from zero, so its
expectation would miss the nonzero term. The finite identity

\[
\frac{\mathbf1^Tv}{n}
=\frac{h^Tu}{n}
=\frac1n\sum_i h_i\mathbf1_{h_i>0}
\longrightarrow\frac1{\sqrt{2\pi}}
\]

also verifies that the correction cannot be omitted. The response detects
the jump through Gaussian covariance regression. The fact that \(G=0\)
has probability zero does not eliminate that response. If a query is
instead degenerate at zero, its literal gate value matters; the theorem
retains that value rather than choosing a smoothing convention.

## Verification of the load-bearing proof

The complete Appendix L (pp. 60–84) was read together with its Gaussian
conditioning, Gaussian integration, Hermite and correlation-moment
dependencies in Appendix K (pp. 45–59), and Proposition I.7 (p. 41).
The proof's nonlinear class is the polynomially bounded measurable class
throughout. The relevant mechanism is as follows.

**Conditional law after reuse.** Lemmas K.8–K.9 derive the Gaussian law
conditioned on both \(AY=X\) and \(A^TV=U\), using the minimum Frobenius norm
solution and the residual \(\Pi_V^\perp\widetilde A\Pi_Y^\perp\).
Equations (51)–(54) then write a new call conditionally as

\[
g=\omega+\sigma\Pi_V^\perp z,
\qquad z\sim N(0,I_n),
\]

with \(\omega\) determined by prior forward outputs and reverse inputs.
For adaptive queries the input columns are transcript-measurable. The
application of the fixed-constraint conditioning lemma is justified by
inducting on the full transcript: initially independent residual matrices
stay conditionally independent, and each new answer imposes one linear
constraint only on the queried residual factor. Deterministic coordinate
instructions reveal no additional information. Discontinuity of such an
instruction does not affect this measurability argument.

**Identification of the correction.** Lemma L.3 proves the adjunction
\(\mathbb E[\widehat Z^{W^Tx}Z^h]
=\mathbb E[Z^x\dot Z^{Wh}]\) from the regression definition.
Lemma K.5's nondegenerate Gaussian regression identity can be checked
without differentiating the nonlinear map: for a centered Gaussian vector
\(X\) of nonsingular covariance \(\Sigma\), the coefficient vector is
\(\Sigma^{-1}\mathbb E[Xf(X)]\). Equivalently the \(j\)th coefficient
is the covariance with the residual of \(X_j\) after projecting on its
other coordinates, divided by that residual variance. This proves the
identity for every integrable polynomial-growth \(f\) directly.
For singular sources one first chooses a Gaussian basis. The projection
identity of Fact L.2 proves Lemma L.4 and the invariance of the total
correction. Lemmas L.8–L.10 then identify the limiting conditional mean
with the source-response rule. No derivative of a gate is used here.

**Rank stability is proved, not assumed.** The induction simultaneously
establishes empirical convergence, denoted `Moments`, and a `CoreSet` of
Gaussian-generated vector variables. The core has three properties:
eventually every other Gaussian-generated vector is an exact linear
combination with coefficients independent of width; the limiting core law
is equivalent to Lebesgue measure; and the finite core coordinates
eventually avoid any prescribed triangular array of Lebesgue-null sets.
The first two properties identify the same fixed linear reduction at
finite width and in the limit. If a nonnegative polynomial-growth function
has limiting mean zero, its expression on the core vanishes off a
Lebesgue-null set. Null avoidance then makes it vanish on every finite
coordinate for all sufficiently large widths. This is Lemma L.12's
zero-stability argument.

Applying that argument to squared linear combinations of query functions
gives Lemma L.11: the empirical query Gram and its limit eventually have
the same kernel, image and rank. The reverse rank inequality uses ordinary
Gram convergence and lower semicontinuity of rank. Pseudoinverses therefore
converge on the stabilized rank stratum (Proposition L.5). This is the
point that permits arbitrary singular histories; mere convergence of
covariances without rank stability would not suffice.

**The two innovation cases.** If the limiting conditional variance is
zero, zero stability makes the next input an exact eventual linear
combination of old inputs; the next output is the same linear combination
of old outputs (Lemma L.14). No approximation across a gate is required.
If the limiting conditional variance is positive, the new limiting core
coordinate has an everywhere positive conditional Gaussian density, which
preserves equivalence to Lebesgue measure (Lemma L.15). Finite conditional
coordinate variances are eventually positive: Lemma L.18 obtains
\(n^{-a}\max_i|F(g_i)|\to0\) for every fixed \(a>0\) from higher empirical
moments; Lemma L.16 uses this to keep every leave-one-coordinate-out query
Gram nonsingular on its independent span. Fubini's theorem on sections of
null sets then proves finite null avoidance for the enlarged core.
For the linear independence needed in the core's basis property, the
conditional Gaussian residual has dimension \(n-O(1)\), whereas the
span of the finitely many old vectors has fixed dimension. Once the
conditional variance is nonzero and \(n\) is large, its conditional law
cannot lie in that old span. This supplies the elementary dimension
justification behind the abbreviated basis step on p. 71.

**Empirical fluctuations and discontinuous tests.** Appendix L.7 splits
the new empirical average into three errors. The conditional fluctuation
uses Theorem K.23, a high-moment estimate for functions of correlated
Gaussians with a uniformly bounded sum of squared off-diagonal
correlations. Its input covariance is a projection of rank \(n-O(1)\).
Remark K.20 gives a sufficient bound directly by separating projection
diagonals below and above \(1/2\); no delicate sharp constant from Lemma
K.19 is needed. The Hermite expansion and coefficient estimate of
K.13–K.16 prove K.23 by separating index collisions and the \(O(\sqrt n)\)
largest-correlation pairs. For a sufficiently high even moment and an
additional exponent \(q>4\), the conditional moment is
\(O(n^{-3/2+1/q})\), with an almost-sure finite constant on each admissible
prior history. This exponent is summable. Markov and Borel–Cantelli give
the almost-sure conditional fluctuation bound. The required empirical
high-moment factors are controlled by the previous `Moments` induction;
they are not asserted to be uniformly integrable random bounds.

For the conditional-mean perturbation, a positive innovation variance
smooths the current scalar argument. If \(f\) is Borel and polynomially
bounded, \(Z\sim N(0,1)\), and \(t>0\), differentiating the Gaussian density gives

\[
\begin{aligned}
\partial_w\mathbb E f(w+\sqrt t Z)
 &=t^{-1/2}\mathbb E[Zf(w+\sqrt t Z)],\\
\partial_t\mathbb E f(w+\sqrt t Z)
 &=\frac1{2t}\mathbb E[(Z^2-1)f(w+\sqrt t Z)].
\end{aligned}
\]

Polynomial growth justifies differentiation under this nondegenerate
Gaussian integral. These are the identities used in Lemma L.21; they
do not require pointwise differentiability of \(f\). The finitely many
coordinates with projection diagonal below \(1/2\) are removed by high
empirical moments. The remaining variance is bounded below, and the
conditional-mean and variance errors vanish by Cauchy–Schwarz and the
previous induction (L.22–L.23). The third error is a fixed
polynomial-growth test of the old coordinates, handled by induction;
Lemma L.19 checks its conditional Gaussian law against the proposed
limiting field. This completes the argument for discontinuous tests.

The source has some compressed or imprecisely written intermediate
formulas. They do not leave a load-bearing gap for this specialization:
Gaussian smoothing above is proved by differentiating the density, rather
than by applying a differentiability-only version of Stein's lemma to a
discontinuous integrand. In K.23's one-collision case (p. 59), the displayed
power \(n^{1.75(p-1)}\) misses a factor \(n\): summing the written expression
gives \(n^{2p-1-(p-1)/4}\). After division by \(n^{2p}\) this is
\(n^{-p/4-3/4}\), still at most \(n^{-3/2}\) for the stipulated \(p\ge6\).
Thus the stated high-moment bound and the summability used in L.7 survive
that correction. No spectral-law or free-independence application is
needed for the present conclusion.

## What E.11 and E.15 do and do not add

Appendix E introduces `NETSOR+` scalars computed by averages and used as
parameters in subsequent coordinate maps. Its results are materially
different from the parameterless theorem.

| Source result | Coordinate/test regularity | Rank hypothesis | Consequence here |
| --- | --- | --- | --- |
| Theorem 2.10, p. 9 | Fixed polynomial-growth Borel maps and tests | Proved automatically in Appendix L | Applies to the fixed gate program above. |
| Theorem E.11, pp. 31–32 | Every **unfolded** coordinate/scalar expression is parameter-controlled at the limiting scalar parameters; tests have the corresponding control | Assumption E.7 is required | Can cover some discontinuities, after both conditions are proved for that actual scalar-feedback program. |
| Theorem E.15, p. 33 | Pseudo-Lipschitz nonlinearities and tests, with the stated scalar-only continuity exception | No rank hypothesis | Does not admit an ordinary step gate as a coordinate map. |

Parameter control means that for the expression \(F(x;\theta)\) and the
limiting parameter \(\theta_*\),

\[
|F(x;\theta)-F(x;\theta_*)|
\le\varepsilon(\theta)P(x),\qquad
\varepsilon(\theta)\longrightarrow0\text{ as }\theta\to\theta_*,
\]

for a polynomially bounded envelope \(P\). The source requires checking
expressions unfolded all the way to Gaussian-generated variables,
not merely each immediate instruction. A moving threshold such as
\(\mathbf1_{x>\theta}\) fails this uniform condition at any finite
threshold. The constant-one difference on an arbitrarily short threshold
interval cannot be dominated by a vanishing scalar times an envelope
bounded there. Conversely some discontinuities are parameter-controlled,
as the source's \(\operatorname{step}(\theta x)\) example away from
\(\theta_*=0\) illustrates.

Remark E.13's disappearing-direction example shows why scalar feedback
and discontinuous tests cannot simply inherit automatic rank stability.
Theorem E.15 removes that issue by imposing pseudo-Lipschitz regularity;
it cannot be cited to erase the discontinuity at the gate itself. E.11
and E.15 are distinguished here, not invoked as unverified substitutes
for the proof audited above.

## The exact all-\(L^p\) upgrade and its boundary

Let \(O_n\) be a scalar formed as a fixed polynomial in finitely many
terminal empirical statistics of the parameterless program, and let
\(O_*\in\mathbb R\) be its deterministic limiting value from (1).
Suppose an independent argument establishes

\[
\sup_n\mathbb E|O_n|^q<\infty
\quad\text{for every finite }q\ge1.
\tag{8}
\]

Then **yes**, \(O_n\to O_*\) in every finite \(L^p\). For any \(q>p\)
and \(\epsilon>0\), Hölder's inequality gives

\[
\mathbb E|O_n-O_*|^p
\le\epsilon^p+
\left(\sup_n\mathbb E|O_n-O_*|^q\right)^{p/q}
\Pr(|O_n-O_*|>\epsilon)^{1-p/q}.
\]

The probability tends to zero, and then \(\epsilon\downarrow0\).
Convergence in probability already suffices. For a particular \(p\),
only one uniformly bounded moment \(q>p\), or directly uniform
integrability of \(|O_n-O_*|^p\), is required. If moments are supplied
for the finitely many constituent statistics instead, Hölder gives (8)
for their fixed polynomial combination.

Almost-sure convergence plus a bounded \(p\)th moment alone is insufficient:
if \(\Pr(A_n)=n^{-2}\) and
\(X_n=n^{2/p}\mathbf1_{A_n}\), Borel–Cantelli gives \(X_n\to0\)
almost surely, while \(\mathbb E|X_n|^p=1\).

Theorem 2.10 yields almost-sure empirical moment limits, including high
powers as fixed test functions. It does not turn their almost-sure
boundedness into the expectation bound (8). The maintained book's
raw-entry moment lemma assumes smooth maps with polynomial-growth
derivatives and uses the fundamental theorem of calculus in Gaussian
matrix entries. That lemma cannot simply be reused for a discontinuous
gate by assigning its branch derivative zero. Thus the all-\(L^p\)
conclusion is established **conditional on the separately supplied
uniform moments**, not by this source audit alone.

Likewise, encoding a selected branch slope as a coordinate instruction
does not prove that it is the actual derivative of the original network
at every realization, nor justify differentiating a width limit. Those
identifications, empirical-scalar feedback, growing program lengths and
continuity under changing root laws or parameters require their own
arguments. None is needed for the fixed parameterless value theorem
audited here.
