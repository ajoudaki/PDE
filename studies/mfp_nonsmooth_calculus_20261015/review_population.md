# Independent review of the frozen population route

**Final revised-version verdict: PASS within the assigned population scope;
the qualifications below are resolved.** Final reviewed hashes and verification
are recorded in Sections 7–8; Section 8 supplies the current synthesis hash.

**Initial frozen-version verdict: PASS for the stated core population results, with one minor
qualification to the optional factorwise mollification sentence.** The proof
establishes a smooth population Gaussian-expectation graph, a terminating
mixed-derivative reduction, and fixed-depth finite-network **forward-value**
convergence. It does not establish nonsmooth full-network training-jet or
tangent-kernel identification, and the frozen text explicitly preserves those
limitations. This is an internal research review, not promotion certification.

For the core review, the scientific inputs were exactly the four frozen files listed below. I read
them completely and read the required rigorous-math and canonical-notation
skills, including the neural-network reference. I did not consult the book,
author history, another route, another study, or another review. Consequently,
references to the book's theorem and the canonical tangent-kernel normalization
are not independently certified here; the self-contained claims are.

| Frozen input | SHA256 |
|---|---|
| `population_route.md` | `3ab837cbfe7707e0c6ac11e64d3c9df35f37dc78557ddbbd51223c76039f4806` |
| `obstructions_and_reuse.md` | `36ded07a6b64ce4a5bf9c449f3b8090b00db6c642225942865c340c3ad20eed5` |
| `gaussian_density_jets.py` | `ed849cbc68eb89ab50078732c9bfca6905a9cd60f042482801003411d41db85b` |
| `check_density_jets.py` | `a2a92d0de1e7dd4affb6307a35572fcb77747ba0b582073a6573951926fba9a9` |

## 1. Gaussian graph and mixed jets

For a fixed Borel atom \(f\) of polynomial growth, the map

\[
(\mu,C)\longmapsto \int f(z)\rho(z;\mu,C)\,dz
\]

is smooth when \(C\) is positive definite. On a compact parameter neighborhood,
the mean is bounded and the eigenvalues of \(C\) have positive lower and finite
upper bounds. Differentiating the density produces a polynomial in \(z\) times
that density. Bounded derivatives of the supplied coefficient maps therefore
give a common bound \(A(1+|z|)^b e^{-c|z|^2}\) at each finite derivative order.
This bound remains integrable after multiplication by \(f\). Difference
quotients represented by integrals along parameter segments justify repeated
differentiation under the integral. Induction over the finite graph preserves
an open neighborhood with positive definite covariances. There is no circular
assumption about the smoothness of later nodes.

The factorial normalization and matrix order in the density recurrence are
correct. Set \(h=\theta-\theta_0\); for a smooth quantity \(u\), let
\(u_\alpha=\partial^\alpha u(\theta_0)/\alpha!\) denote its coefficient of
\(h^\alpha\), where \(\alpha\) is a nonnegative multi-index. With
\(Q=C^{-1}\), comparing coefficients in \(CQ=I\) gives

\[
Q_\alpha=-C_0^{-1}\sum_{0<\beta\le\alpha}C_\beta Q_{\alpha-\beta}.
\]

Let \(\lambda_\alpha\) denote the coefficients of \(\log\det C\). Their
recurrence follows from

\[
\partial_i\log\det C=\operatorname{tr}(Q\partial_i C).
\]

Writing \(b_0=z-\mu_0\) and \(b_\alpha=-\mu_\alpha\) for nonzero
multi-indices, the coefficient of \(h^\alpha\) in the log-density ratio is

\[
g_\alpha=-\frac12\lambda_\alpha
 -\frac12\sum_{\beta+\gamma+\delta=\alpha}
 b_\beta^\top Q_\gamma b_\delta.
\]

If \(S(h,z)=\exp(\sum_{\alpha\ne0}g_\alpha(z)h^\alpha)\), the identity

\[
\alpha_i S_\alpha
 =\sum_{0<\beta\le\alpha}\beta_i g_\beta S_{\alpha-\beta}
\]

proves the stated mixed recurrence. Terms with \(\beta_i=0\) vanish; no
multinomial factor is missing. All terms on the right have lower total degree
in \(S\), and \(\deg S_\alpha\le2|\alpha|\). Different choices of \(i\)
agree because the recurrences are coefficients of the same actual smooth
functions. Integration against the common derivative bounds justifies the
weighted Taylor expansion without claiming a uniform pointwise density-ratio
remainder on all of \(\mathbb R^d\).

Thus each node is computable from earlier jets, supplied coefficient-map
derivatives, and finitely many Gaussian integrals. This is an exact finite
reduction, not a claim that arbitrary measurable-atom integrals have closed
forms or efficient numerical evaluation. Smooth coefficients depending on
earlier nodes are handled by the ordinary chain rule; no activation derivative
is inserted into this argument.

## 2. Mollification and fixed support

Whole-atom mollification is valid. Compactly supported convolution preserves a
common polynomial envelope, and local \(L^1\) approximation plus uniformly
small Gaussian tails gives the weighted convergence in (10). Combining that
convergence with the common density-derivative bounds gives uniform convergence
of each finite derivative order on compact nondegenerate parameter sets.
Finite graph induction then gives \(C^R\) convergence on a sufficiently small
common neighborhood: earlier approximating moments keep later covariance
matrices uniformly positive definite, and smooth coefficient derivatives are
uniformly continuous on the relevant compact sets.

**Minor qualification, population route lines 228–230.** The optional sentence
allowing products of separately approximated activation and gate atoms should
explicitly retain a common polynomial envelope for the factors, or require
weighted convergence of the resulting whole product. Separate weighted
\(L^1\) convergence alone is insufficient. For example, let

\[
a_\varepsilon(x)=\varepsilon^{-1/2}\mathbf1_{(0,\varepsilon)}(x).
\]

Then \(a_\varepsilon\to0\) in every weighted space used in (10), and each
individual \(a_\varepsilon\) is bounded, but

\[
\int a_\varepsilon(x)^2\rho(x)\,dx\longrightarrow\rho(0)>0.
\]

For mollifications of fixed polynomial-growth factors, the required common
envelopes already hold. Indeed, expanding the product difference into a sum
with one factor difference in each term, the other factors contribute a fixed
polynomial weight, so (10) proves convergence term by term. A sufficient repair
is: “provided the factors have common polynomial envelopes and separately
converge as in (10), or the whole products satisfy (10).” This clarification
does not change the main whole-atom theorem.

The singular-law extension is valid precisely with the fixed affine map
\(Z=a+BX\) and a positive definite intrinsic covariance. Its pullback
\(x\mapsto f(a+Bx)\) is a fixed measurable polynomial-growth atom. Values on the
support matter; ambient almost-everywhere equivalence is insufficient. The
example \(Z=(G,0)\), \(f(z)=\mathbf1_{z_2>0}\) correctly distinguishes the exact
zero expectation from the one-half limit of symmetric ambient mollification.
The rotating support \(Z(t)=(G,tG)\), the rank change \(Z(t)=tG\), and the
unit-variance gate correlation \(1-t^2\) each correctly disprove extension from
constant rank or smooth covariance alone. The coefficient of \(|t|\) in (12)
is \(1/(\sqrt2\pi)\), as stated.

## 3. Deep forward kernels and their \(L^p\) identification

Only one-dimensional diagonal and two-dimensional off-diagonal laws enter the
feature kernel. Positive initial variances and strict pair determinants are
therefore sufficient even if the full sample covariance is singular. To check
propagation, suppose

\[
u\phi(Z_a)+v\phi(Z_b)=0\quad\text{almost surely}
\]

under a positive-density bivariate Gaussian. The equality holds for
Lebesgue-almost every pair. If \(u\ne0\), fixing a permissible second coordinate
forces \(\phi\) to be constant almost everywhere; if \(u=0\) and \(v\ne0\),
it forces \(\phi=0\) almost everywhere. Both contradict the stated activation
assumption. Thus the uncentered two-feature Gram matrix is positive definite.
The scalar second moment is also strictly positive. This proves the required
nondegeneracy at every fixed layer without full-matrix invertibility.

The finite-width argument works for measurable polynomial-growth activations,
including discontinuous ones. Conditional on the previous layer, independent
new weight rows produce iid Gaussian preactivation rows with covariance
exactly the previous empirical feature Gram matrix. Although this random
matrix may be singular at some finite widths, its scalar and pair blocks
converge to positive definite limits. The conditional moment map is continuous
at those limits by the density argument; global continuity on the singular
boundary is unnecessary.

More explicitly, choose an integer \(q\ge1\) with
\(|\phi(z)|\le A(1+|z|)^q\). Jensen and conditional Gaussian moments give, for
every \(r\ge1\), a bound of the form

\[
\mathbb E|K_{n,aa}^{(\ell)}|^r
 \le C_{r,\ell}\left(1+
 \mathbb E|K_{n,aa}^{(\ell-1)}|^{qr}\right).
\]

The first layer has moments of all orders, so fixed-depth induction gives
uniform bounds at all needed orders. Off-diagonal moments are bounded by
diagonal moments using \(|h_a h_b|^r\le(|h_a|^{2r}+|h_b|^{2r})/2\).
The expected conditional sampling variance is \(O(n^{-1})\), by the same
bounds with fourth activation moments. Conditional Chebyshev and continuity
of the limiting scalar or pair integral then establish convergence in
probability layer by layer. A uniform moment bound of order greater than
\(p\) makes \(|K_{n,ab}^{(\ell)}-C_{ab}^{(\ell)}|^p\) uniformly integrable,
which proves the claimed \(L^p\) convergence for every finite positive \(p\).

This is a pointwise-in-parameter, fixed-depth value theorem. It supplies no
uniform-in-parameter derivative convergence. The note does not claim such a
strengthening. Repeated-input reduction is valid when equality holds throughout
the parameter family. Fixed polynomial-growth gate atoms admit the analogous
value argument, but backward dependence and gradient contractions remain
separate obligations. Formula (23) is explicitly presented as a population
moment expression with tangent-kernel identification unproved.

## 4. Examples, dynamics, and obstructions

The polar-coordinate derivation of the scaled ReLU correlation map is correct.
The overlap interval has length \(\pi-\arccos c\), its radial second moment is
two, and the resulting map and gate moment are precisely (25). Differentiation
gives \(\kappa''(c)=1/(\pi\sqrt{1-c^2})\), hence the second-order depth
recursion (26). For positive hidden depth, \(\kappa(c)>0\) and
\(\kappa'(c)>0\) on \((-1,1)\), while \(\kappa(c)<1\), so the claimed example
with \(\dot k(0)=-(k'(\rho_0))^2k(\rho_0)\ne0\) is valid.

The model \(f=K(\theta)\alpha\), loss \(m^{-1}\|f-y\|^2\), and symmetric
\(K\) yield exactly (28) with the displayed factors \(2/m\). Its smooth local
vector field has a unique local solution by contraction on a sufficiently
small time interval and state neighborhood. Substitution of its time Taylor
series into \(\dot u=V(u)\) yields (29), including motion of residuals,
hyperparameters, and covariance nodes. This constructs physical-time jets of
the specified population kernel model. It does not model the training of
individual hidden weights, and the text says so explicitly.

The obstruction proofs are valid:

- Finite shifted-ReLU samples are affine near zero almost surely, so their
  second classical derivative vanishes, whereas the population derivative is
  \(1/\sqrt{2\pi}\). The Heaviside mismatch already occurs at first order.
  The distributional empirical second derivative is instead an empirical
  measure and has the stated test-function limit.
- Squared mollified delta terms diverge at rate \(\varepsilon^{-1}\) with the
  stated positive constant. Ordinary Gaussian integration does not define
  arbitrary distribution products.
- The alternating shrinking intervals have an absolutely convergent grouped
  derivative pairing but infinite local jump variation. Countability alone
  does not produce an absolutely convergent atomic measure.
- The BV hypothesis explicitly excludes a singular continuous derivative;
  the Cantor-function warning is relevant. Under (14) and (16), differentiating
  the locally absolutely summable jump distributions gives (15), and the
  weighted bounds justify the Gaussian pairings.
- The two summable countable activation families have the stated derivative
  measures, including when the knot sequence is dense.
- For the matrix-reuse example, a row has
  \(\mathbb E[W_{ij}H(G_i)]=\rho(0)/n\) and
  \(\mathbb E[W_{ij}^2H(G_i)]=1/(2n)\). Independent rows therefore give exactly
  \(\mathbb E J_n=1/2+(1-1/n)/(2\pi)\). This verifies the displayed expected
  quadratic observable; it is not by itself a general reverse-program limit
  theorem. Replacing this regression response by the classical gate derivative
  zero would indeed lose the extra term.

There is no hidden full-network derivative identification in the frozen route.
In particular, the closing exclusion of parameter-dependent nonlinear moving
activation arguments is necessary: such an integrand is not automatically a
fixed atom, and asserting its coefficient smoothness would assume away the
boundary effect being studied. Width, smoothing, and physical differentiation
cannot be interchanged on the basis of this value theorem.

## 5. Prototype audit and independent checks

The prototype implements **univariate parameter** density-ratio jets with
rational mean/covariance coefficients; the Gaussian variable dimension can be
larger than one. Its precision order, trace coefficients, quadratic
convolutions, and exponential recurrence agree with the proved scalar-parameter
specialization. The exact LDL test correctly rejects singular or indefinite
symmetric base covariances, and positive definiteness ensures the subsequent
Gauss–Jordan pivots are nonzero. The Gaussian monomial recursion is the
integration-by-parts moment identity with each remaining exponent counted
correctly.

The supplied deterministic checks passed. I additionally ran two exact checks
in the assigned scratch directory:

1. At zero spatial argument and zero mean, for
   \(C(t)=\bigl(\begin{smallmatrix}1+t&t\\t&2+3t+t^2\end{smallmatrix}\bigr)\),
   density coefficients through order eight match the independent binomial
   expansion of
   \((\det C(t)/\det C(0))^{-1/2}\).
2. For \(\mu(s,t)=(s+t,t)\) and
   \(C(s,t)=\bigl(\begin{smallmatrix}1+s&t\\t&1-s\end{smallmatrix}\bigr)\),
   polarization of three univariate runs matches the mixed density coefficient
   from direct log-density differentiation, whose mixed log coefficient is
   \(-z_1-1\).

Both checks passed in exact rational arithmetic. The script and result files
are in `data/generated/mfp_nonsmooth_calculus_20261015/review_population/`.
They are supporting algebra checks, not proofs of probability limits. The
prototype does not implement a general multivariate graph compiler, activation
integration, moving-support reduction, or physical-time training compiler.
Those limitations are consistent with its documented scope and do not
contradict the theoretical finite mixed-jet construction.

## 6. Separately requested synthesis check

After completing the core frozen-input review, I was assigned
master_extension.md, SHA256
a8ad37ca06406f63ca1a501aa1e9759a6d7bcc51857defd487cdeb5f91bf0253, to check
Section 3 and population-related claims elsewhere against the frozen population
route. I read that synthesis completely, but did not read the other route or
probability-foundation proofs. This assessment does not extend the core verdict
to Theorem A or its external dependencies.

**Synthesis finding requiring a small correction:** Section 4 says that a
locally integrable activation's distributional derivatives can be paired with
a Gaussian density by integration by parts. Local integrability alone does not
justify this noncompact test function. For example, \(\phi(x)=e^{x^4}\) is
locally integrable, while \(\int\phi(x)\rho(x)\,dx=\infty\) for a standard
Gaussian density. Its distributional derivative is defined on compactly
supported test functions; no finite Gaussian pairing follows merely from that
fact. The frozen population route correctly assumes polynomial growth in
Section 4. Restore that condition in the synthesis, or specify the weighted
integrability assumptions that justify the intended Gaussian pairings.

Section 3 faithfully states the fixed-atom, nondegenerate Gaussian graph,
mixed-density-jet construction, pairwise feature-kernel nondegeneracy, and
fixed-depth \(L^p\) value identification. Its exclusion of derivative-limit
interchange is accurate. The singular-support and mollification sentences
would be more precise if they explicitly said that the singular variant uses
intrinsic-atom mollification, or separately verified convergence on the fixed
support. Ambient mollification is not covered, as the frozen route's example
already shows.

The population/classical distinction in Section 1, the mismatch and squared
delta examples in Section 4, and the prototype scope and test limitations in
Section 5 are faithful to the allowed frozen inputs. The direct matrix-reuse
expectation displayed in Section 2 also matches the independently checked
finite-width computation. No synthesis claim identifying population jets with
full-network training jets was found.

## 7. Revision verification and final reviewed versions

I reread the revised population route, synthesis, and obstruction note
completely. The implementation and supplied test script are unchanged, as
verified by their hashes. The exact algebra checks described in Section 5
therefore apply to the final code versions as well.

The revised factorwise approximation statement now requires a polynomial
envelope uniform in the approximation parameter for each factor, together with
convergence in every weighted integral in (10). Its finite telescoping argument
is valid and resolves the Section 2 qualification.

The synthesis now assumes polynomial growth for distributional Gaussian
pairings, which makes the activation a tempered distribution and the Gaussian
density an admissible Schwartz test function. It also explicitly restricts
singular-law mollification to the intrinsic atom, unless ambient convergence is
separately verified. These changes resolve the Section 6 findings. The
obstruction note's mathematical content is unchanged by its typography repair.

**Final verdict: PASS.** No unresolved mathematical defect was found in the
assigned population theorem, mixed-jet recurrence, mollification and
fixed-support results, deep forward-value identification, stated population
training model, obstruction examples, or their scoped synthesis. This verdict
does not certify Theorem A, a nonsmooth finite-network tangent-kernel
identification, full-network training/population derivative interchange, or
promotion to the maintained book.

| Final reviewed input | SHA256 |
|---|---|
| population_route.md | f8d4d1e12a77156eb67927f1c9edf33e05ee035b10932df2da69d272b85abbcd |
| master_extension.md | 08fcff2805cc1193ec2431629d6b0971bbd76e5fafb56ae4a0d2b95219be38bc |
| obstructions_and_reuse.md | 753bc062036f84d0ef1f96d8cd672d2c026e973aeacb78aeedeaa5d7bc3d5a38 |
| gaussian_density_jets.py | ed849cbc68eb89ab50078732c9bfca6905a9cd60f042482801003411d41db85b |
| check_density_jets.py | a2a92d0de1e7dd4affb6307a35572fcb77747ba0b582073a6573951926fba9a9 |

The report's lost inline delimiters and one control character were repaired
without changing its mathematical findings. A final check found balanced
inline and display delimiters and no non-whitespace control characters.

## 8. Final narrow synthesis recheck

The current master_extension.md SHA256 is
07b277d43b22231921b89b954edfbce794e6b91ce4d82b432f157cad5c7cfe98.
I reread it and verified the exact two edits in Theorem A: the text now
distinguishes exact finite-width derivative compilation from the separate
Gaussian graph evaluating the width limit, and restricts the empirical-law
tuple statement to a fixed same-layer tuple. Reversing exactly these two text
replacements in memory reproduces the previously reviewed synthesis SHA256
08fcff2805cc1193ec2431629d6b0971bbd76e5fafb56ae4a0d2b95219be38bc.
Thus the population sections and all other synthesis text are unchanged.

**Current scoped verdict: PASS.** This check records the updated synthesis
version without certifying Theorem A or enlarging the population review's
scope. The other reviewed hashes in Section 7 remain current. No code changed,
so no algebra checks were repeated.
