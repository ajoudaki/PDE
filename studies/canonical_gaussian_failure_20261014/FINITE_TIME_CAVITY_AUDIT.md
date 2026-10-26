# Independent audit of the finite-time cavity argument

Reviewed input: `EVEN_MINIMUM_CAPTURE.md`, SHA-256
`5899c661bdebbd893c8200ad0c43e38e41634392ca4791da00d7e73efa385502`.

The complete frozen file was read, including Sections 1–7 and all of Sections
8.1–8.7. The scientific input was restricted to that file. I did not read the
study README, another report, another study, project scientific sources, or
prior discussions. I read the shared process instructions and the required
canonical-notation skill, its neural-network reference, and the rigorous-math
skill. No experiments or Git operations were performed. This report is the
only file written.

**Verdict.** I find no substantive mathematical error in the conditional
finite-time comparison, coordinate tail, reservoir, or Gaussian separator
arguments in Sections 8.1–8.7. They establish a useful finite-time result with
constants independent of width. They do not establish that the bulk event
(24) occurs for parameters satisfying the duration requirement (25), and they
do not resolve infinite-time capture or fitting. The report correctly retains
those limitations. A few quantifiers and initialization assumptions should be
made explicit as specified below; none requires changing the mechanism.

For Section 4, the quoted Gaussian escape inequality was checked for correct
application, dimensions, constants, and union bounds. Its external proof and
citation fidelity were not independently verified: the assignment permits
only the frozen file as scientific input. Section 8 does not use the
orthant-restricted singular-value theorem from Section 4.

## 1. Precise scope of the accepted result

The initialization used by the argument is

\[
A_{ja}(0)\overset{\mathrm{iid}}\sim N(0,1),\qquad
W_{ij}(0)\overset{\mathrm{iid}}\sim N(0,1/n),\qquad w(0)=0,
\]

with the two Gaussian arrays independent. There are three samples,
\(y=(-1,-1,Y)^\top\), fixed \(Y>0\), fixed integer \(k\geq1\), and the
continuous-time flow and normalization are exactly (1). All time horizons in
the accepted probability statements are fixed before taking \(n\to\infty\).

For every fixed finite horizon and each prescribed fixed error probability,
the row-cavity feature paths have, with at least that confidence for large
enough width, a separator of the form (26) whose norm bound is independent of
width. The norm bound can depend very badly on the horizon and on the
confidence requested. This supplies a positive conditional probability for
the row probe event (22), again independent of width but possibly extremely
small.

If, in addition, fixed \(b,H,M,T\) satisfy (25), and the row-cavity bulk obeys
(24) with a probability bounded below independently of width, the comparison
constructs an actual full-network state with noncopositive \(S(T)\) with a
probability bounded below independently of width. The additional event and
duration condition are assumptions, rather than conclusions of the cavity
lemmas.

## 2. Transformed coordinates and the comparison norm

For \(s>0\), \(g'(s)>0\). Near zero,
\(g'(s)\sim2k s^{2k-1}\), and at positive infinity \(g'(s)\) decays
exponentially. Thus

\[
Q(s)=\int_1^s\frac{du}{g'(u)}
\]

is an increasing bijection from \((0,\infty)\) onto \(\mathbb R\). On either
sign sector, evenness of \(g\) and oddness of \(g'\) give

\[
\frac{d}{dA}Q(|A|)=\frac1{g'(A)}.
\]

Consequently \(F=g\circ Q^{-1}\) has
\(F'(q)=g'(Q^{-1}(q))^2\), and cancellation in the original \(A\) equation
gives exactly (18), including its sign and its factor \(2/3\). There is no
singular coefficient left in the transformed equation. Almost surely the
initial coordinates are nonzero; uniqueness, or reconstruction from the
finite transformed solution, prevents a finite-time crossing of zero.

The function \(F\) takes values in \((0,1)\) and has a global Lipschitz
constant depending only on \(k\). The comparison estimates consequently do
not depend on the size of \(q(0)\), whether positive or negative. This
uniformity is essential for the later rare initial configurations.

The dimension cancellation in (19)–(20) is valid. To see the decisive terms,
write \(\Delta\) for the difference between the two states and let
\(\mathcal D\) denote (19). Under the displayed operator-norm and head bounds,

\[
\begin{aligned}
\|U_a\|&\leq\sqrt n,&
\|w\odot\phi'(Z_a)\|&\leq C\sqrt n,\\
\|\Delta U\|_F&\leq C\mathcal D,&
\|\Delta Z\|_F&\leq C\mathcal D,\\
\|\Delta f\|&\leq C\mathcal D/\sqrt n,&
\|\Delta(w\odot\phi'(Z_a))\|&\leq C\mathcal D.
\end{aligned}
\]

In the \(q\) velocity, a residual difference of size
\(C\mathcal D/\sqrt n\) multiplies a vector of size \(C\sqrt n\).
A matrix difference of size \(\mathcal D/\sqrt n\) similarly multiplies
\(w\odot\phi'(Z_a)\), whose norm is \(O(\sqrt n)\). The remaining term is
controlled by the operator norm times the last difference above. Each is
\(O(\mathcal D)\).

For the \(W\) velocity, the factor \(1/n\), the additional \(\sqrt n\) in
the comparison norm, and the factors \(\|U_a\|,\|w\odot\phi'(Z_a)\|
=O(\sqrt n)\) give the same cancellation for each of the residual,
backpropagated-vector, and feature differences. The head equation also gives
an \(O(\mathcal D)\) difference. The Lipschitz constant is therefore
independent of width. It can depend on \(k\), the residual bound, and the
head and operator-norm bounds.

Loss dissipation and \(w(0)=0\) give the asserted finite-horizon head bound.
The rank-one expression for \(\dot W\) then gives the quadratic-in-time
operator-norm bound. At each finite width these bounds also bound the
transformed velocity on finite intervals, proving continuation. No bounded
initial \(q\) norm is needed uniformly in width.

## 3. The actual row comparison and the destructive constant

The row cavity removes the missing row from both output and first-layer
backpropagation. Its path is independent of the separately drawn row
\(v\). The inserted head \(h\) is a probe; it does not alter that path.
This is the required information structure for the later conditioning.

At the inserted reference state, restoring the missing row changes the
residual by at most \(|h|/n\) per sample. In the comparison norm this
produces \(O_T(n^{-1/2})\) forcing. The omitted first-layer feedback has norm

\[
O_T\!\left(\|v\|(e^{-2R}+\varepsilon)\right),
\]

and the omitted row velocity, after multiplication by \(\sqrt n\), has norm
\(O_T(e^{-2R}+\varepsilon)\). The estimates use the derivative bounds of
\(\tanh^2\) at the saturated and near-zero probe preactivations, rather
than width alone. Gronwall with the preceding Lipschitz estimate proves
(23). The inserted reference state's heads, residuals, and matrix have
finite-horizon bounds independent of \(R,\varepsilon\), so the asserted
dependence of \(C_T\) is legitimate.

The constants in Section 8.3 are sufficient. Since \(\phi(R)\geq3/4\) for
\(R\geq2\),

\[
\dot h\leq-\frac23
\left(\frac32b-\sqrt{Y^2+2}\,\varepsilon^2\right)
\leq-\frac23b.
\]

The time condition gives \(h(T)\leq-B-2\). For sufficiently large width,
(23) gives \(\mathcal D\leq1\), and therefore
\(w_i(T)\leq-B-1\). In particular, this row does not contribute to the
positive-head maximum. The other heads have positive parts at most
\(H+1\). The inserted matrix has operator norm at most \(M+2\); its
actual perturbation has Frobenius norm at most \(1/\sqrt n\). Thus the
claimed bound \(M+3\) follows. The same estimate gives

\[
\|W_i(T)\|\geq\frac12-\frac1{\sqrt n}\geq\frac13
\]

for sufficiently large width. Substituting into (15), with
\(C=(H+1)(M+3)^2\), yields

\[
u^\top S(T)u\leq C-\frac{B+1}{18}<0,
\qquad B=20C.
\]

No sign or numerical-constant defect appears here. The conclusion concerns
the actual trained matrix and head, not their frozen probe values.

## 4. Masked-column independence and the conditional coordinate tail

The bulk in Section 8.6 must mean all retained coordinates and trained
columns, excluding the artificial probe coordinate \(\widehat q_j\) and
the frozen column \(c\). With that meaning, its independence claim is exact.
For \(\ell\ne j\), the \(\ell\)th component of (29) uses column
\(\widehat W_{\cdot\ell}\); the masked forward pass uses neither \(c\)
nor the triple \(A_j(0)\). The other columns and all heads therefore evolve
without these variables. The probe coordinate can depend on them without
feeding back into the bulk.

The retained dynamics still dissipate the cavity loss. The additional
\(\widehat q_j\) motion has zero contribution to its derivative because
the cavity forward pass is independent of that coordinate. Thus the same
residual and head bounds apply; treating the probe as a non-gradient
auxiliary coordinate does not invalidate those bounds.

Restoring the masked feature changes \(Z\) by
\(cF(\widehat q_j)^\top\), with norm at most \(\sqrt3\|c\|\), uniformly
in every value of the initial triple. The resulting residual, head-velocity,
and \(q\)-velocity forcing orders asserted in Section 8.6 are correct.
For the missing column, the reference expression displayed in the source
has norm \(O_T(n^{-1/2})\); the changes in the residual and preactivations
when restoring the feature give further terms of the same or smaller
order. The remaining column velocities have the stated Frobenius bound.
Multiplication by \(\sqrt n\) leaves a bounded forcing in (19), proving
(30) with a constant uniform in the initial triple.

Condition on the initial data generating the bulk, with \(c\) and the
triple excluded. Equation (31) is then a linear functional of an independent
\(N(0,I/n)\) vector, so it defines a centered Gaussian process. The
derivative variance bound needs no control of the initial triple, or of the
operator norm: residual and head bounds alone suffice.

For \(T>0\), take any deterministic positive variance upper bound
\(\sigma_T^2\). Cauchy–Schwarz gives

\[
\sup_{t\leq T}|X_{ja}(t)|^2
\leq T\int_0^T|\dot X_{ja}(s)|^2\,ds.
\]

Applying Jensen to the probability measure \(ds/T\), followed by the
Gaussian square moment formula at each time, proves the conditional
version of (32). Correlations between different times do not enter this
step. Markov's inequality and the three-sample union bound give the first
term in (33).

The column-norm event must not be imposed while claiming that the column
remains Gaussian. The source does not make that mistake: the Gaussian tail
is established before restricting the norm, and the bad norm event is then
added by a union bound. The initial operator-norm event is likewise added
afterwards. Both matrix events are independent of the triple being
conditioned upon. Consequently (33) is uniform for almost every triple,
including the arbitrarily rare configurations later selected in (34).

The same reasoning works after removing one output row. There are at most
\(n\) heads, the covariance normalization remains \(1/n\), and every
upper bound used above remains valid.

## 5. The dependent reservoir and the Gaussian path event

The initial reservoir probability in (34) is strictly positive: the two
upper thresholds are finite, and the lower threshold corresponds under
\(Q^{-1}\) to a strictly positive number. This probability may be very
small, but its value is fixed before width is increased.

Let \(I_j\) indicate initial reservoir membership, and let \(F_j\) indicate
that coordinate \(j\) exceeds the displacement allowance. Uniform
conditioning in (33) gives

\[
\mathbb E[I_jF_j]\leq\delta\,p_{\rm res}.
\]

Thus the expected failed membership count is at most
\(\delta p_{\rm res}n\). Markov's inequality bounds the probability of
more than \(p_{\rm res}n/4\) such failures by \(4\delta\), while the
independent initial membership indicators give concentration of their own
count. These facts prove (36). Independence of the survival indicators
would be false in general, but it is not used.

For the surviving set \(J\), the normalization of (37) gives exactly

\[
d_n^\top h_a(t)=
\frac{R+1}{(1-\eta)|J|}\sum_{j\in J}U_{ja}(t).
\]

This proves both positive-sample and bad-sample separator bounds with the
sample labels used in the source: columns 1 and 2 have the lower bounds;
column 3 has the small upper bound. The displayed norm bound is also
correct. The set \(J\), and hence this separator, is a measurable function
of the row-cavity bulk and is independent of the omitted Gaussian row.

The Gaussian small-ball proof in Section 8.4 is valid. The bounded,
uniformly Lipschitz paths have a fixed finite grid span. Restricting the
Gaussian projection on that span to a small Euclidean ball has a positive
probability depending only on the grid size and the radius, even when the
actual span dimension is smaller. The independent orthogonal projection
vanishes on that grid. Its dyadic increments have the asserted variance
bounds; a Gaussian union bound over \(O((1+T/\delta)2^j)\) increments at
level \(j\), with a sufficiently large universal constant, gives the
summable increment bound written in the source. Continuity fills in the
time interval. Choosing the initial mesh sufficiently fine establishes a
width-uniform positive small-ball probability.

The translation identity (27) has the correct sign and normalization.
Symmetry of the small-ball event gives

\[
\int_{\mathcal E}e^{-d_n^\top x}\,d\gamma_n(x)
=\int_{\mathcal E}\cosh(d_n^\top x)\,d\gamma_n(x)
\geq\gamma_n(\mathcal E).
\]

Subtracting the unconditional Gaussian norm exception then enforces
\(1/2\leq\|v\|\leq2\) for sufficiently large width. No conditioning on
a shrinking Euclidean ball in \(\mathbb R^n\) is being used.

There is also no circular choice of constants. One first fixes
\(b,H,M,T\), chooses \(R,\varepsilon\) using (23), chooses \(\eta\) and
the fixed confidence parameter \(\delta\), and then obtains the reservoir
mass, separator norm, and Gaussian probability. Width is increased only
after these constants have all been fixed.

## 6. Earlier claims and limitations

The finite-width flow (1), differentiated feature equations (2), initial
head slope (3), energy identity (4), column balance (5), and Gaussian energy
mean (6) are algebraically correct. The limiting initial preactivation
covariance has diagonal \(\mathbb E g(N)^2\) and off-diagonal
\((\mathbb E g(N))^2\); its smallest eigenvalue is
\(\operatorname{Var}(g(N))>0\). This validates the positive-density claim
used for the possibility of negative initial head slopes.

The distinction between weighted radial coercivity in (7) and unweighted
copositivity is correct. The row-deletion argument for (8) retains at least
\((1-\delta)n\) rows and bounds all potentially negative contributions
with the full operator norm. The factors \(\alpha_R\), \(\beta_R\), and
the factor 2 in the negative radial term are correct.

Conditional on the quoted Gaussian escape theorem, Section 4's constants
check out: the scaled lower bound tends to
\(\sqrt{1-10^{-3}}-1/\sqrt2-0.15>1/8\); the row-subset entropy exponent
is less than \(0.008n<0.01125n\); the Gaussian density bound gives the
claimed \(\delta/4\); and \(Y\alpha\geq32768\) gives the final lower
bound \(Y\alpha/384\). Choosing a row set using the same matrix does not
invalidate a conclusion already uniform over all such sets. The small-time
continuity conclusion is realization-dependent, as the source states.

The integrated estimates (12)–(14) have the correct constants and retain
their stated coercivity, sign, and norm hypotheses. The extreme-row
inequality (15) is valid. Formula (16) follows by the indicated change of
variables for a prescribed path with \(R,c>0\), and its integral is finite
because \(\gamma>1/2\). It remains a prescribed-path example.

The local-minimum criterion (17) is valid at each fixed finite width:
strict copositivity persists in a parameter neighborhood, and the positive
quadratic term in \(U_a\) dominates the fourth-order remainder there. The
explicit mixed-sign example has the stated Gram block, fits sample 3, and
is realizable by finite first-layer coordinates. Conversely, a strictly
negative nonnegative direction of \(S\) permits an arbitrarily small
first-layer perturbation that decreases the loss at a fully collapsed
point. These statements do not assert an initialization probability.

Finally, (38) follows by dropping the two nonpositive contributions to
\(\dot w_i\) and integrating. Bounded loss or pointwise decay of the
positive-sample residual does not supply the required integral bound.

## 7. Concrete clarifications and the remaining proof obligation

The following small textual changes would make the mathematical statement
fully explicit without altering its proof:

1. State the complete independent Gaussian initialization near (1), rather
   than distributing its parts over subsequent sections.
2. State (33) for every \(x\geq0\), for \(T>0\), with a deterministic
   positive \(\sigma_T\). The \(T=0\) case is immediate separately.
3. Before removing the operator-norm exception in Section 8.6, choose a
   sufficiently large fixed cutoff, for example \(M_0=8\). An arbitrary
   small \(M_0\) does not have an exponentially small complement. The
   comparison estimate (30) is valid for any supplied cutoff; the
   exponentially small exception in (33) requires this additional choice.
4. Make the conditioning in (31)–(32) explicitly refer to the retained bulk,
   excluding the frozen Gaussian column and its probe coordinates. This is
   already the information structure used by the argument.
5. State \(R,c>0\) in the prescribed-path calculation (16). If a zero row
   occurs in (15), choose any nonnegative unit vector; the inequality is
   then immediate without normalizing a zero positive or negative part.

The substantive open step is unchanged: produce a nonvacuous row-cavity
event (24), with probability bounded below independently of width, for
parameters satisfying (25). Generic finite-horizon bounds do not establish
this. With the crude estimates \(H=O_Y(T)\) and \(M=O_Y(1+T^2)\), the
threshold \(B\) grows too quickly for the available linear-in-time probe
impulse to close that argument.

If that event is supplied, intersecting it with the reservoir event has
probability at least \(\theta/2\) for a fixed
\(\delta<\theta/8\) and all sufficiently large widths. Conditional
Gaussian probing then yields \(p_*=\theta p/2>0\), exactly as stated in
the source. This is a finite-time noncopositivity result. Later
copositivity recovery, convergence to another bad minimum, and eventual
fitting remain logically open. No exchange of the finite-time and
infinite-width limits, or inference about \(t\to\infty\), is justified
by these lemmas.

## 8. Verification record

The input hash was checked with `sha256sum`. Full reading used a complete
initial read followed by nontruncated reads of lines 1–260, 261–510, and
511–800, which cover the complete file. The checks were analytic:
differentiation, scaling and sign checks, forcing decomposition, conditional
independence, Gaussian moment and small-ball arguments, dependent-count
estimates, parameter-order checks, and the finite-time versus infinite-time
distinction. No numerical result or external source was used as evidence.
