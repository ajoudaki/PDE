# Direct response geometry by leverage sampling and Gaussian tail transport

Status: scoped theoretical proposal, internally checked algebra only. The sole
scientific input read was the complete user attachment `Pasted text.txt` supplied
with this assignment. No trajectories, finite networks, other studies, or sibling
reports were read or run. The canonical-notation, rigorous-mathematics, and
conjecture-investigation instructions were applied. This is not a claim of a
working 50–100-step solver.

The useful new direction is to evaluate the response arithmetic circuits
directly and move the Gaussian integration rule to the tails that carry their
norms. Leverage sampling gives a conditional, degree-independent complexity
bound for all inner products simultaneously. A two-saddle transport provably
removes the rare-tail problem for a monomial, even when its degree is enormous.
The open issue is whether a comparably effective proposal can be constructed
and certified for the actual coupled response circuits. The preferred final interface below also
replaces the formal derivative contractions by direct Gaussian-coordinate
inner products. Neither ordinary
Gaussian nodes nor an unproved low-chaos assumption resolves that issue.

## Target and exact causal state

There are $m=3$ fixed inputs with $C_{ab}=x_a^\top x_b$, fixed labels

\[
y=(y_1,y_2,y_3),\qquad \phi(z)=z^2/\sqrt3,\qquad \tau=2h/3.
\]

Predictions are $f_a=\mathbb E_2[wH_a^{(2)}]$, residuals are
$r_a=f_a-y_a$, and the loss is $\mathcal L=\sum_a r_a^2/3$.

For circle inputs, the initial Gaussian $X\sim N(0,C)$ has rank at most two.
The construction below also works for the more general input Gram allowed by
the attachment. The target is the attachment's population Euler recursion,
with zero initial readout and the same mobilities and residual convention.
The coefficients are numerical values once $C,y,\tau$ are fixed. No
expansion of those coefficients as polynomials in the input data is needed.

On the two population spaces, retain the actual response functions

\[
\begin{aligned}
\mathcal F_1&=(1,\{Z_a^{(1),s},H_a^{(1),s},B_{a,s},
                         \Delta_a^{(1),s}\}_{a,s}),\\
\mathcal F_2&=(1,\{w_s\}_s,
       \{Z_a^{(2),s},H_a^{(2),s},\Delta_a^{(2),s}\}_{a,s}).
\end{aligned}
\]

Each response is represented by an arithmetic circuit: additions,
multiplications, source-coordinate reads, and numerical scalar coefficients.
Repeated subexpressions are stored once. This is an exact representation
before numerical integration; it does not enumerate polynomial monomials,
Hermite coefficients, or a hierarchy of scalar moments.

Initialization is exactly that of the attachment:

\[
\begin{gathered}
S_{ab}=(1+2C_{ab}^2)/3,\quad X\sim N(0,C),\quad G_0\sim N(0,S),\\
Z_a^{(1),0}=X_a,\quad Z_a^{(2),0}=G_{a,0},\quad
H_a^{(\ell),0}=(Z_a^{(\ell),0})^2/\sqrt3,\quad w_0=0.
\end{gathered}
\]

All initial backward fields vanish, and $f_0=0$, $r_0=-y$.

For completeness, the exact causal operations at step $t+1$ are:

\[
\begin{aligned}
w_{t+1}&=w_t-\tau\sum_b r_{b,t}H_b^{(2),t},\\
Z_a^{(1),t+1}&=Z_a^{(1),t}
  -\tau\sum_b C_{ab}r_{b,t}\Delta_b^{(1),t},\\
H_a^{(1),t+1}&=(Z_a^{(1),t+1})^2/\sqrt3.
\end{aligned}
\]

Extend the upper Gaussian source using the lower feature Gram,

\[
\mathbb E[G_{a,t+1}G_{b,s}]
=\mathbb E_1[H_a^{(1),t+1}H_b^{(1),s}],
\]

and evaluate

\[
\begin{aligned}
Z_a^{(2),t+1}=G_{a,t+1}
 +\sum_{s=1}^{t}\sum_b\Delta_b^{(2),s}
 \left(\mathbb E_1[\partial_{T_{b,s}}H_a^{(1),t+1}]
 -\tau r_{b,s}\mathbb E_1[H_b^{(1),s}H_a^{(1),t+1}]\right),\\
H_a^{(2),t+1}=(Z_a^{(2),t+1})^2/\sqrt3,\qquad
\Delta_a^{(2),t+1}=2w_{t+1}Z_a^{(2),t+1}/\sqrt3,\\
f_{a,t+1}=\mathbb E_2[w_{t+1}H_a^{(2),t+1}],\qquad
r_{a,t+1}=f_{a,t+1}-y_a.
\end{aligned}
\]

Extend the lower reverse-source covariance by

\[
\mathbb E[T_{a,t+1}T_{b,s}]
=\mathbb E_2[\Delta_a^{(2),t+1}\Delta_b^{(2),s}],
\]

independently of $X$, and compute

\[
\begin{aligned}
B_{a,t+1}=T_{a,t+1}
 &+\sum_{s=0}^{t+1}\sum_b H_b^{(1),s}
      \mathbb E_2[\partial_{G_{b,s}}\Delta_a^{(2),t+1}]\\
 &-\tau\sum_{s=1}^{t}\sum_b r_{b,s}H_b^{(1),s}
       \mathbb E_2[\Delta_b^{(2),s}\Delta_a^{(2),t+1}],\\
\Delta_a^{(1),t+1}&=2Z_a^{(1),t+1}B_{a,t+1}/\sqrt3.
\end{aligned}
\]

The expectations in these identities specify what must be integrated; they
are not a proposed unevaluated closure. The integration algorithm follows
below. All formal derivatives hold previously computed scalar coefficients
fixed, and are taken before identifying coincident Gaussian sources. Automatic
differentiation of the circuits computes these derivatives without expanding
the polynomials or inverting a source covariance.

Within-layer historical geometry is

\[
\mathcal G_\ell=\mathbb E_\ell[
       \mathcal F_\ell\mathcal F_\ell^\top].
\]

Means are entries paired with (1). The attachment's matrix-mediated geometry
uses products of the corresponding lower and upper entries, including the
residual and learning-rate factors where an actual update is requested.
For the fixed neuron-index identification specified in the attachment, a
direct cross-layer pairing is the product of the two means; this differs
from the matrix-mediated pairings.

## The preferred interface replaces derivatives by inner products

There is an exact improvement to the derivative-based implementation above.
Let $U_j$ be the producer functions for one Gaussian-source group: lower
activations for the upper sources, or upper backward responses for the lower
reverse sources. Choose an orthonormal basis $e_1,\ldots,e_r$ of their span,
and write

\[
U_j=\sum_{k=1}^r R_{jk}e_k,\qquad
g_j=\sum_{k=1}^r R_{jk}\xi_k,\qquad \xi\sim N(0,I_r).
\]

The producer Gram equals $RR^\top$, so this is the required Gaussian law,
including singular covariance. For every response polynomial $P$,

\[
\begin{aligned}
\sum_j U_j\,\mathbb E[\partial_{g_j}P(g)]
&=\sum_k e_k\,\mathbb E[
          \sum_jR_{jk}\partial_{g_j}P(R\xi)]\\
&=\sum_k e_k\,\mathbb E[\partial_{\xi_k}P(R\xi)]\\
&=\sum_k e_k\,\mathbb E[\xi_kP(R\xi)].
\end{aligned}
\tag{0}
\]

The middle equality is the chain rule on the Gaussian support; the last is
one-dimensional Gaussian integration by parts, with vanishing boundary term
because $P$ is polynomial. No derivative of a covariance factor occurs.
Equation (0) replaces each complete derivative contraction in the causal
skeleton. Formal derivatives are needed for the displayed source derivation,
but need not be stored, propagated, or integrated by the preferred solver.

For one causal integration block, let $F(z)\in\mathbb R^p$ collect the needed
historical responses, the constant $1$, and all independent Gaussian source
coordinates required by (0). Then all conditioning corrections are entries
of the same direct Gram computation. Here

\[
z\sim N(0,I_d),\qquad G=\mathbb E[F(z)F(z)^\top].
\]

The actual Gaussian sources are linear maps of $z$, using a square-root
factor of their covariance. The letter $G$ in this subsection denotes the
observable Gram matrix, not an upper-layer Gaussian source. Including the
source coordinates is necessary for this implementation: the physical-field
Gram alone does not supply the coordinate-response entries in (0).

There are $O(mt)$ historical responses and independent source coordinates in
a step-$t$ block, so $p=O(mt)$. This is a finite, width-independent count; it is
not an assertion of small rank beyond that count.

An importance rule with proposal density $q(z)>0$ estimates the Gram directly:

\[
\widehat G=\frac1M\sum_{j=1}^M
 \frac{\gamma_d(z_j)}{q(z_j)}F(z_j)F(z_j)^\top,
 \qquad z_j\overset{\mathrm{iid}}\sim q,
\]

where $\gamma_d$ is the standard Gaussian density. Each summand is positive
semidefinite. These are integration nodes for two population response laws;
there is no finite-width neural network and no initialized or trained dense
neuron-to-neuron matrix.

## A conditional degree-independent Gram guarantee

Let $r=\operatorname{rank}G>0$, and let $G^\dagger$ be its Moore–Penrose
inverse. Define the leverage function and its normalized density by

\[
\ell(z)=F(z)^\top G^\dagger F(z),\qquad
p_*(z)=\frac{\gamma_d(z)\ell(z)}r.
\]

Indeed, $\int\gamma_d\ell=\operatorname{tr}(G^\dagger G)=r$.
Suppose a usable proposal satisfies

\[
q(z)\ge\alpha p_*(z)\quad\text{almost everywhere},
\qquad 0<\alpha\le1.
\tag{1}
\]

This is a substantive assumption, not a claim that the unknown density is
already available. A self-contained variance bound is

\[
\mathbb E\left\|G^{\dagger/2}(\widehat G-G)
              G^{\dagger/2}\right\|_F^2
\le\frac{r^2/\alpha-r}{M}.
\tag{2}
\]

To prove it, write $u=G^{\dagger/2}F$, and let $P$ be the orthogonal
projector onto the range of $G$. A single normalized summand is

\[
A(z)=\frac{\gamma_d(z)}{q(z)}u(z)u(z)^\top,
\qquad\mathbb E_q A=P.
\]

Its nonzero eigenvalue is $\gamma_d\ell/q\le r/\alpha$, so

\[
\mathbb E_q\operatorname{tr}(A^2)
 \le(r/\alpha)\mathbb E_q\operatorname{tr}A=r^2/\alpha.
\]

Independence removes the cross terms in the centered sample mean, yielding
(2). Since the operator norm is bounded by the Frobenius norm, Markov's
inequality gives relative Gram error at most $\varepsilon$ with probability
at least $1-\delta$ whenever

\[
M\ge\frac{r^2/\alpha-r}{\delta\varepsilon^2}.
\tag{3}
\]

The conclusion is

\[
(1-\varepsilon)G\preceq\widehat G\preceq(1+\varepsilon)G,
\qquad
|\widehat G_{ij}-G_{ij}|
 \le\varepsilon\sqrt{G_{ii}G_{jj}}.
\]

Null directions cause no omitted term: a vector in the nullspace of $G$
annihilates $F$ almost everywhere. The bound has no polynomial-degree
dependence. It is a conditional integration theorem, not a theorem that the
proposal or the coupled dynamics can be computed cheaply. Sharper finite-matrix
concentration can improve the $r^2/\delta$ factor; that improvement does not
remove the proposal-construction problem.

This guarantee is for fixed response functions, or conditionally fixed
functions evaluated on fresh samples independent of their construction.
If a numerical trajectory is constructed from the same nodes used to report
its Grams, the resulting functions depend on those nodes. Applying (2) to
that adaptive process without an additional argument would be invalid.
Fresh validation of frozen response circuits, sample splitting, or a uniform
error theorem is necessary. An accepted residual certificate still needs a
propagation bound before it certifies the exact population trajectory.

The pseudoinverse here identifies the optimal sampling geometry; it should
not be implemented by numerically inverting an ill-conditioned pilot Gram.
One practical relaxation replaces it by $(G+\lambda I)^{-1}$, with a chosen
positive accuracy floor $\lambda$. The corresponding comparison is measured
relative to $G+\lambda I$, so directions below the floor receive absolute,
rather than relative, accuracy. This is an explicit weakening of the error
criterion. It cannot justify silently dropping a small source innovation.

## Constructing a proposal from the response circuit

The candidate is a Gaussian mixture centered at modes of the response energy
or estimated leverage density. Given a pilot positive matrix $A$, use

\[
\Psi(z)=\log\bigl(1+F(z)^\top A F(z)\bigr)-\|z\|^2/2.
\]

Circuit differentiation provides $\nabla\Psi$ and Hessian-vector products.
The added constant guarantees a nonzero central component. Stationary points
with negative Hessian give candidate centers; curvature supplies local
covariance scales. A broad Gaussian component supplies full support. Signed
logarithmic arithmetic is needed when the circuits produce enormous responses.

This is useful only if the mixture covers all regions with substantial
leverage mass. A local optimizer finding one mode is not a certificate. For
each candidate proposal, the scientific validity gate is a global bound such
as (1), or a direct certified upper bound on the normalized second moment in
(2). An estimated effective sample size on the same points cannot detect a
missed remote saddle.

A practical adaptive construction would alternate a pilot circuit pass,
proposal construction, and a fresh integration pass. Coefficients come from
the specified initial law and the algorithm's own prior approximations; no
exact future trajectory is supplied. If an approximation to $G$ is used to
construct $A$, its spectral adequacy must itself be certified. The apparent
circularity—sampling needs a useful Gram while the Gram needs sampling—is a
real bootstrap obligation.

### Quantitative reason to pursue saddle transport

Consider a single observable $F(x)=x^D$, $D\ge1$, under a standard Gaussian.
Its squared norm is

\[
M_{2D}=\mathbb E[X^{2D}]=(2D-1)!!,
\]

and its ideal leverage density is

\[
p_D(x)=x^{2D}\gamma_1(x)/M_{2D}.
\]

The modes are at $x=\pm a$, $a=\sqrt{2D}$, with log-density curvature

\[
\frac{d^2}{dx^2}\bigl(2D\log|x|-x^2/2\bigr)\bigg|_{x=\pm a}=-2.
\]

Choose the explicit proposal

\[
q_D=\tfrac12N(a,1/2)+\tfrac12N(-a,1/2).
\]

For $x\ge0$,

\[
q_D(x)\ge\frac1{2\sqrt\pi}e^{-(x-a)^2}.
\]

By symmetry and elementary gamma integration,

\[
\begin{aligned}
\int\frac{p_D(x)^2}{q_D(x)}\,dx
&\le \frac{2e^{a^2}}{\sqrt\pi M_{2D}^2}
       \int_0^\infty x^{4D}e^{-2ax}\,dx\\
&=B_D:=\frac{2e^{2D}\Gamma(4D+1)}
 {\sqrt\pi M_{2D}^2(2\sqrt{2D})^{4D+1}}.
\end{aligned}
\tag{4}
\]

Thus the relative variance of one importance-weighted norm estimate is at
most $B_D-1$. Stirling expansion of the displayed gamma functions gives

\[
B_D-1=\frac5{48D}+O(D^{-2}).
\tag{5}
\]

The bound is approximately $0.10543$ at $D=1$, $0.01047$ at $D=10$,
and $0.001042$ at $D=100$. Those values were checked by a subsecond
deterministic gamma-function calculation. No population trajectory was run.

This is a concrete counterexample to the inference that exponentially growing
degree necessarily forces exponentially many integration samples. It does
not prove that the actual response energy has only two modes, or that its
saddles can be found cheaply. It also does not certify a desired relative
accuracy for a nearly cancelling signed inner product; the Gram-normalized
error criterion remains the appropriate one.

## Rare-tail and high-chaos validity gates

For the same monomial, a rule confined to $|x|\le R$ captures only

\[
\frac{\mathbb E[X^{2D}\mathbf1_{|X|\le R}]}{M_{2D}}
=\frac{\gamma(D+1/2,R^2/2)}{\Gamma(D+1/2)},
\]

where the numerator is the lower incomplete gamma function. The energy lives
at radii of order $\sqrt{2D}$, not at a fixed number of ordinary Gaussian
standard deviations. A crude but explicit bound is

\[
\frac{\mathbb E[X^{2D}\mathbf1_{|X|\le R}]}{M_{2D}}
\le\frac{R^{2D}}{M_{2D}}.
\]

At $R=a\sqrt D$ with $a<\sqrt{2/e}$, its right side decays exponentially
in $D$. More refined asymptotics place the transition near $R=\sqrt{2D}$.
For degrees growing like a power of the step count's exponential, the relevant
raw Gaussian events can be extraordinarily rare. Central-rule convergence
tests can agree while missing almost the whole norm.

A second obstruction is high-to-low feedback. Let $H_k$ be the probabilists'
Hermite polynomial and $h_k=H_k/\sqrt{k!}$. Since $h_k^2$ has leading
Hermite component $H_{2k}/k!$, orthogonality gives

\[
\mathbb E[h_k^4]\ge\frac{(2k)!}{(k!)^2}={2k\choose k}.
\]

Consequently

\[
\|\epsilon h_k\|_2=\epsilon,\qquad
\|(\epsilon h_k)^2\|_2
 \ge\epsilon^2\sqrt{{2k\choose k}}
 \sim\frac{\epsilon^2 2^k}{(\pi k)^{1/4}}.
\tag{6}
\]

Choosing $\epsilon=2^{-k/2}k^{1/8}$ makes the discarded response vanish in

$L^2$, while the $L^2$ norm of its square stays bounded away from zero.
Quadratic activation makes this directly relevant. A small discarded
$L^2$ tail alone is not a valid compression certificate. A suitable bound
must control stronger integrability or the actual product integrands.

There is a conservative analytic tail certificate that can be computed
without expanding a circuit. Propagate two nonnegative scalars $A,D$ so that

\[
|F(z)|\le A\max(1,\|z\|)^D.
\]

For sums, take the maximum degree and sum the bounds; for products, add
degrees and multiply the bounds. Linear source maps supply their row norms.
For $R\ge1$, radial Gaussian integration gives

\[
\mathbb E[|F(z)|^2\mathbf1_{\|z\|>R}]
\le A^2 2^D
 \frac{\Gamma(D+d/2,R^2/2)}{\Gamma(d/2)}.
\tag{7}
\]

The upper incomplete gamma function on the right can be evaluated in the log
domain. Products and Gaussian-coordinate integrands are covered by applying this
construction to their circuits or by Cauchy–Schwarz. This is a rigorous
baseline certificate, but it can be catastrophically loose. A small bound
from a *reachable* circuit would be useful; the existence of the formula
does not establish that it will be small at step 50.

## Source factors without inverse innovation covariances

A coherent positive integration rule can also avoid the usual unstable
conditioning solve. Fix one positive weighted rule per population during a
complete causal replay. Represent each forward query by its weighted vector

\[
v_{a,t}=(\sqrt{\omega_j}\,H_a^{(1),t}(z_j))_{j=1}^M,
\]

and each reverse query by the analogous vector of
$\Delta_a^{(2),t}$. Incremental orthogonalization in this finite integration
space supplies a square-root factor of their numerical Gram matrices.
Projection coefficients are inner products with orthonormal vectors; no
inverse of an old covariance or of a small innovation variance is used.
An exactly repeated query produces no new Gaussian direction. A small but
nonzero residual is retained unless an explicit error budget authorizes
discarding it. Equation (0) supplies the Gaussian-reuse terms from source-coordinate
pairings. Normalizing a nonzero orthogonal residual still requires numerical
care; the assertion is avoidance of a covariance inverse, not immunity to
finite-precision loss of a tiny direction.

The rule approximates even the known initial Gaussian feature Gram unless
low-degree exactness is imposed. Its error should be checked against the
known initial $S$, not silently treated as an exact initialization. Positive
rules can be normalized using their constant-function estimate; this adds
the separately controlled mass-normalization error to (2).

Changing nodes or weights midway would alter old numerical Gram blocks.
Therefore adaptive proposal changes require either a complete replay with
the new frozen rules, or a separately justified consistency repair. The clean
proposal here uses replay. A mixture of proposals designed for individual
causal blocks can be frozen for the next pass; giving each of $K$ blocks
weight $1/K$ loses at most that factor in the domination constant. This is
real overhead, not hidden online memory. Every replay starts from the same
specified initialization and uses no exact trajectory oracle.

At a fixed finite horizon, arbitrarily accurate Gaussian integration of the
finite circuits recovers the attachment's recurrence. Polynomial expectations
depend continuously on their finitely many coefficients and covariance
entries. That finite-horizon statement supplies no favorable rate in the
horizon or precision, and no stability bound for repeated approximate
coefficient updates. Those remain separate obligations.

## Why the current Gram alone is insufficient—and what this does not prove

An exact scalar example inside the Gaussian-polynomial class avoids relying
on an arbitrary non-Gaussian population. Let $U=Z\sim N(0,1)$, and define

\[
V=\frac{Z+tZ^3}{\sqrt{1+6t+15t^2}},
\]

where $t$ is the unique real root in $(-1/6,-1/9)$ of

\[
405t^3+135t^2+18t+1=0.
\]

The cubic is strictly increasing: its derivative is
$1215t^2+270t+18>0$, whose discriminant is negative. Its endpoint signs
give the stated root. Direct Gaussian integration gives

\[
\mathbb E U=\mathbb E V=0,\quad
\mathbb E U^2=\mathbb E V^2=1,\quad
\mathbb E U^4=\mathbb E V^4=3.
\]

Thus the full Gram of $(1,U,U^2)$ equals that of $(1,V,V^2)$.
Their sixth moments differ. Writing $p(t)=1+6t+15t^2$, polynomial division
by the defining cubic yields

\[
p(t)^3\bigl(\mathbb E V^6-15\bigr)
=16/9-232t-672t^2>0
\]

at the root. Positivity holds throughout $[-1/6,-1/9]$, because the
quadratic is concave and positive at both endpoints. The squared norms after
the cubic update $u\mapsto u-\eta u^3$, $\eta\ne0$, therefore differ:

\[
\mathbb E(U-\eta U^3)^2=1-6\eta+15\eta^2,
\qquad
\mathbb E(V-\eta V^3)^2=1-6\eta+\eta^2\mathbb E V^6.
\]

The symbolic coefficient division and root interval were checked by a
subsecond exact-rational calculation; $\mathbb E V^6$ is approximately
$251.45$. This establishes ambient Gram nonclosure even when current
quadratic activations are included. It does **not** establish that these two
states occur on the prescribed three-sample training trajectory, or that no
special identity closes the reachable set. It also does not exclude a larger
finite state such as the circuits and coefficient history used above.

## Complexity and the unresolved practical bridge

At horizon $N$, each Gaussian source space has $O(mN)$ coordinates. The
lower space has at most $\operatorname{rank}C+mN$ independent coordinates;
the upper space at most $m(N+1)$. Source covariance/factor storage is
$O(m^2N^2)$. Arithmetic-circuit storage is polynomial in $m,N$, even though
the expanded polynomial degree can grow exponentially.

Using (0), response construction and incremental orthogonalization need
$O(Mm^2N^2)$ arithmetic per complete replay and $O(MmN)$ node-value storage,
in addition to the source-factor and scalar-history storage. Dense formation
of a $p$-observable Gram adds $O(Mp^2)$, and applying a rank-$r$ pilot inverse
factor adds $O(Mpr)$. Proposal optimization can use circuit differentiation
without retaining all formal-source tangents in the dynamical state.
Proposal searches, mixture sampling, precision requirements, and replay count
must be counted separately. These bounds contain no width $n$, but they are
not automatically small for $N=100$.

Conditional on an accessible proposal with domination constant $\alpha$,
(3) gives one explicit accuracy/sample tradeoff. Joint success over all
causal blocks needs allocated failure probabilities and integration error
budgets. A bound on local integration error is not yet a bound on the final
training trajectory: coefficient perturbations can be amplified by later
products and by source-law changes, especially near rank deficiency.

The concrete unresolved conjecture is that, for the specified numerical
inputs, labels, and Euler step, the relevant leverage densities through
50–100 steps admit a modest mixture of discoverable, curvature-scaled tail
modes, with bounded domination or second-moment constants and manageable
numerical precision. A proof would also need a reachable-state propagation
bound for the accumulated coefficient errors. Exponentially many relevant
modes, inaccessible bootstrap geometry, diverging domination constants, or
large coefficient-error amplification would falsify this computational
witness without proving that every possible representation fails.

The highest-leverage next check is therefore an analytic saddle/energy audit
of the actual circuits, including the Gaussian-coordinate pairings in (0). Counting
expanded polynomial terms or reporting agreement of central Gaussian rules
would not answer the decisive question. No 50–100-step feasibility claim is
supported by the present derivation.
