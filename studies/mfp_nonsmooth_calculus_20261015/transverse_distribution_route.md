# Distributional activation calculus on the actual Gaussian support

This is an internally derived candidate population calculus for the study
`mfp_nonsmooth_calculus_20261015`. It is not a promotion to the maintained book,
an independent review, or a finite-width MFP theorem. The assigned inputs were
the task description, `docs/notation.qmd`, and the finite-program material in
`docs/02-gaussian-reuse.qmd` (lines 252–900). No other study or route was read.

The main positive result is exact: finite products of distributional activation
derivatives at jointly nondegenerate affine Gaussian arguments have canonical
Gaussian pairings and retain all finite parameter derivatives. Polynomial-growth
piecewise smooth activations, with jumps in their values or derivatives, are
included. The admissibility condition is on the actual Gaussian support. It is
not satisfied merely because the expressions have different names.

The main boundary is equally exact: these pairings are not random-variable
values, and an unrestricted multiplication or composition of distributional
intermediate nodes is not defined. Thus this result supplies an evaluation
component for a possible enlarged MFP theorem; it does not establish the
book's finite-width derivative compilation, scalar moment bounds, or reuse
identification for that enlarged language.

## 1. Activation derivatives and operations before differentiation

Let \(B=\{b_1<\cdots<b_K\}\subset\mathbb R\) be finite. Let the activation
\(\phi:\mathbb R\to\mathbb R\) be locally integrable and have at most polynomial
growth. Its values at individual breakpoints are immaterial as a distribution.
For the explicit jump formula through order \(p\), assume \(p\ge1\), that each
open-interval restriction of \(\phi\) is \(C^p\), that its derivatives through
order \(p\) have finite one-sided limits at finite endpoints, and that those
derivatives have polynomial growth. These assumptions exclude hidden endpoint
singularities in the phrase “piecewise \(C^p\).”

Write \(\phi_{\mathrm{pw}}^{(r)}\) for the ordinary derivative on the open
pieces, and
\[
[\phi^{(q)}]_b=\phi^{(q)}(b+)-\phi^{(q)}(b-).
\]
The distributional derivative \(D^r\phi\) is defined by
\[
\langle D^r\phi,\psi\rangle
=(-1)^r\int_{\mathbb R}\phi(u)\psi^{(r)}(u)\,du
\qquad(\psi\in C_c^\infty(\mathbb R)).
\]
For \(1\le r\le p\),
\[
D^r\phi
=\phi_{\mathrm{pw}}^{(r)}
 +\sum_{b\in B}\sum_{q=0}^{r-1}
 [\phi^{(q)}]_b\,\delta_b^{(r-1-q)}.                 \tag{1}
\]
Indeed, integration by parts on each open piece gives
\(D\phi=\phi_{\mathrm{pw}}'+\sum_b[\phi]_b\delta_b\): the two endpoint
terms at \(b\) are \((\phi(b+)-\phi(b-))\psi(b)\). Repeating this identity
on the regular part and differentiating the existing delta terms proves (1)
by induction. The assumed finite endpoint derivatives justify every boundary
term. Polynomial growth makes every term tempered, so the same identity holds
on Schwartz test functions by cutoffs.

If the piecewise smoothness and growth conditions hold at every order, (1)
holds for every fixed \(r\). If only finite \(p\) is assumed, \(D^r\phi\)
still exists for every \(r\), but (1) is not asserted beyond the available
branch regularity. The Gaussian theorem below evaluates those higher
distributional derivatives directly, without inventing higher classical
branch derivatives.

Ordinary products of finitely many such functions are again piecewise smooth
on the union of their breakpoint sets, with the available regularity and
polynomial growth. Form the ordinary product first and then use (1). This is
not equivalent to asserting that each separate distributional Leibniz term is
defined. For example, with \(H(u)=\mathbf1_{u>0}\),
\[
D(H^2)=DH=\delta_0,
\]
whereas \(2H\delta_0\) has no value specified by classical distribution
theory. A chosen value of \(H(0)\) does not repair that missing product.

Ordinary composition can also be performed before differentiation whenever
the resulting function is locally integrable and meets the required growth
conditions. To retain the finite-breakpoint branch description, one sufficient
condition is that the inner function is piecewise \(C^p\), its preimages of
the outer breakpoints on its smooth pieces are finite, and the ordinary
composite has the stated finite endpoint derivatives and polynomial bounds.
For example, at an inner jump from \(u_-\) to \(u_+\), a smooth outer function
\(g\) produces the jump \(g(u_+)-g(u_-)\). It is generally wrong to replace
this by an unspecified product of \(g'(\phi)\) with the delta part of
\(D\phi\). Infinite threshold preimages or a plateau on an outer breakpoint
require a separate description; finite-breakpoint closure does not follow
from the word “composition” alone.

## 2. Fixed-support affine Gaussian theorem

Let \(d_G\) be the dimension of the actual Gaussian support. Fix a standard
Gaussian vector \(X\sim N(0,I_{d_G})\). This is a coordinate
representation of the actual Gaussian randomness, not an added source of
noise. Let \(U\subset\mathbb R^s\) be an open parameter domain. Let
\(A:U\to\mathbb R^{k\times d_G}\) and \(b:U\to\mathbb R^k\) be smooth, and set
\[
Y(\theta)=A(\theta)X+b(\theta),\qquad
\Gamma(\theta)=A(\theta)A(\theta)^\top.
\]
Assume \(\operatorname{rank}A(\theta)=k\) for every \(\theta\in U\).
In particular, \(k\le d_G\) and \(\Gamma(\theta)\) is positive definite.

Let \(a:U\times\mathbb R^{d_G}\to\mathbb R\) be smooth. Assume that every
mixed parameter/spatial derivative of \(a\) is bounded by a polynomial in
\(|x|\), uniformly on each compact subset of \(U\). The polynomial and its
constant may depend on the derivative and the compact subset. Let
\(\phi_1,\ldots,\phi_k\) be locally integrable functions satisfying
\(|\phi_j(u)|\le C_j(1+|u|)^{M_j}\) almost everywhere. The preceding
piecewise-smooth activation class satisfies this condition.

For a multi-index \(r=(r_1,\ldots,r_k)\) of nonnegative integers, the notation
\[
\mathbb E\!\left[a(\theta,X)
             \prod_{j=1}^k(D^{r_j}\phi_j)(Y_j(\theta))\right]            \tag{2}
\]
will mean a distributional Gaussian pairing, defined below. It does not mean
evaluation of each distribution at a sampled real number.

**Theorem 1.** Under these assumptions, (2) has a canonical finite value,
agrees with the ordinary expectation when all \(r_j=0\), and is a smooth
function of \(\theta\). It has the following exact evaluation and derivative
rules.

Define the weighted pushforward density
\[
q_\theta(y)=p_{Y(\theta)}(y)
              \mathbb E[a(\theta,X)\mid Y(\theta)=y],                  \tag{3}
\]
using the explicit smooth version given in the proof. Then \(q_\theta\) is a
Schwartz function, depends smoothly on \(\theta\) in all Schwartz seminorms,
and (2) is
\[
\begin{aligned}
F_r(\theta)
&=\left\langle\bigotimes_{j=1}^kD^{r_j}\phi_j,q_\theta\right\rangle\\
&=(-1)^{|r|}\int_{\mathbb R^k}
       \left(\prod_{j=1}^k\phi_j(y_j)\right)
       \partial_y^r q_\theta(y)\,dy.                                \tag{4}
\end{aligned}
\]
All fixed-order parameter derivatives may be computed either by
\[
\partial_\theta^\alpha F_r
=\left\langle\bigotimes_jD^{r_j}\phi_j,
                       \partial_\theta^\alpha q_\theta\right\rangle, \tag{5}
\]
or by the ordinary finite product and chain rules with distributional
activation derivatives. More precisely, for a parameter coordinate
\(\theta_\ell\),
\[
\begin{aligned}
\partial_{\theta_\ell}F_r
={}&\mathbb E\!\left[(\partial_{\theta_\ell}a)
                     \prod_j(D^{r_j}\phi_j)(Y_j)\right]\\
 &+\sum_{j=1}^k\mathbb E\!\left[
       a\,\partial_{\theta_\ell}Y_j
       (D^{r_j+1}\phi_j)(Y_j)
       \prod_{i\ne j}(D^{r_i}\phi_i)(Y_i)\right].                    \tag{6}
\end{aligned}
\]
Every expectation on the right has the meaning (4), with the displayed
smooth coefficient. Repeating (6) produces finitely many terms of the same
kind at any fixed order. No positive lower bound uniform over all of \(U\)
is needed; positive definiteness supplies one on each compact parameter set.

**Proof.** Put \(R_\theta=A(\theta)^\top\Gamma(\theta)^{-1}\). Locally in
\(\theta\), choose a smooth \(d_G\)-by-\((d_G-k)\) matrix \(N_\theta\) whose
columns form an orthonormal basis of \(\ker A(\theta)\). Such a choice is
obtained by projecting a fixed suitable set of vectors using
\(I-R_\theta A(\theta)\) and applying Gram–Schmidt in a sufficiently small
neighborhood. The change of variables
\[
x=R_\theta(y-b(\theta))+N_\theta w
\]
has absolute Jacobian \((\det\Gamma(\theta))^{-1/2}\), since the two
displayed components are orthogonal and
\(R_\theta^\top R_\theta=\Gamma(\theta)^{-1}\). Consequently
\[
\begin{aligned}
q_\theta(y)
={}&\frac{e^{-\frac12(y-b)^\top\Gamma^{-1}(y-b)}}
           {(2\pi)^{d_G/2}\sqrt{\det\Gamma}}\\
 &\quad\times\int_{\mathbb R^{d_G-k}}
 a\!\left(\theta,R_\theta(y-b)+N_\theta w\right)
 e^{-|w|^2/2}\,dw.                                                   \tag{7}
\end{aligned}
\]
For \(d_G=k\), the integral is the value at its unique zero-dimensional
argument. Formula (7) establishes (3) by change of variables for bounded test
functions and then for the polynomially growing integrands in question. It
also shows that the version chosen in (3) is independent of the local kernel
basis: an orthogonal change in \(w\) leaves the integral unchanged.

On a compact parameter neighborhood, \(A,b,R,N\) and any finite set of their
derivatives are bounded, and the eigenvalues of \(\Gamma\) are bounded above
and away from zero. Differentiating the integrand in (7), in \(y\) and in
parameters, produces polynomially bounded factors times a Gaussian in
\(y-b\) and \(w\). Every such factor is dominated by an integrable function
after multiplying by any prescribed power of \(|y|\). Dominated
differentiation proves the asserted Schwartz bounds, and applying the same
bound to one further derivative proves continuity in every Schwartz
seminorm. This establishes smooth dependence locally and therefore on
\(U\).

The product \(\prod_j\phi_j(y_j)\) is locally integrable by Fubini and has
polynomial growth. Thus the second line of (4) is absolutely integrable. It
defines the first line by the definition of distributional derivatives in
separate coordinates; no multiplication of distributions in the same
coordinate is used. When \(r=0\), (7) identifies it with the ordinary
Gaussian expectation. The Schwartz bounds justify differentiating (4) under
the integral arbitrarily many times and prove (5).

For (6), mollify each \(\phi_j\) in its own scalar coordinate with a compactly
supported smooth approximate identity. The resulting functions are smooth
and retain common polynomial value bounds for mollifier scales at most one.
Their derivatives need not have scale-uniform pointwise bounds, which is why
we do not apply a moment theorem to those derivatives. Instead, integrate
their derivatives by parts onto \(q_\theta\), or the weighted densities
corresponding to each coefficient in (6). The mollified base functions
converge locally in \(L^1\), their separate-coordinate products converge
locally in \(L^1\), and their common polynomial bounds control the tails
against every derivative of these Schwartz densities. Hence (4), (5), and
each term of the smooth chain rule converge to their asserted limits.
This proves (6). The new coefficients are smooth with polynomial bounds,
because \(\partial_{\theta_\ell}Y_j\) is affine in \(X\). Repetition gives
all fixed derivative orders. The proof also establishes independence of
the separate mollifier choices and of their relative rates. \(\square\)

The theorem gives a **partially defined product calculus**. Two already
admissible terms can be multiplied if the union of their nonsmooth argument
factors satisfies the rank condition, after combining ordinary functions
of the same argument when appropriate. It does not assert closure under
every multiplication of two admissible singular terms. Parameter
differentiation, in contrast, preserves the original argument list and is
closed at every finite order while the rank condition holds.

There is a finite population-graph corollary. Consider an acyclic graph of
scalar nodes, each an evaluation (4) whose coefficient and affine-map
parameters depend smoothly on external parameters and earlier scalar nodes,
or a smooth scalar function of earlier nodes. Assume the hypotheses of
Theorem 1 hold on an open neighborhood of every attained argument tuple,
including the actual-support rank test and the locally uniform polynomial
bounds. Induction over the finite graph proves that every node is smooth:
Theorem 1 gives smoothness of its evaluation as a function of its arguments,
and the ordinary chain rule composes it with the already smooth earlier
nodes. At any fixed order the same induction gives a finite derivative
graph using (6). This corollary permits causal dependence of Gaussian
parameters on earlier evaluated scalars when these conditions are checked;
it does not prove that an arbitrary nonsmooth MFP source graph satisfies
them.

### Singular ambient Gaussians and formal source arguments

Suppose the actual named Gaussian source vector has law
\(Z=\mu+BX\), where \(B\) has full column rank and \(X\sim N(0,I_{d_G})\).
For arguments \(Y=CZ+c\), the exact criterion in Theorem 1 is
\[
\operatorname{rank}(CB)=k,
\qquad\text{equivalently } CBB^\top C^\top>0.                          \tag{8}
\]
The ambient covariance \(BB^\top\) may be singular. Merely checking the
rank of \(C\) in the ambient named-source space is insufficient.

Formal source partials must retain their original off-support expressions,
as in the book. They can be represented here by translations of the relevant
formal source coordinate before restriction to \(Z=\mu+BX\). Theorem 1
then applies if the actual argument map remains full rank. Two formal
expressions agreeing on a singular support need not have the same transverse
source partials; the restricted values alone do not reconstruct those
partials. In particular, assigning a fresh independent noise to repair (8)
changes the evaluation problem and is not an admissibility argument.

### Explicit delta and conditional-density evaluation

For piecewise \(C^p\) activations and \(r_j\le p\), substitute (1) into (4).
There are finitely many terms. One such term has a subset \(S\) of delta
factors, derivative orders \(\nu_j\ge0\) and breakpoints \(c_j\), with
regular branch derivatives \(h_j=(\phi_j)_{\mathrm{pw}}^{(r_j)}\) for
\(j\notin S\). Apart from its product of jump coefficients, its value is
\[
(-1)^{\sum_{j\in S}\nu_j}
\left.
\partial_{y_S}^{\nu}
\left[
p_{Y_S}(y_S)\,
\mathbb E\!\left[a(\theta,X)\prod_{j\notin S}h_j(Y_j)
                         \mid Y_S=y_S\right]
\right]\right|_{y_S=c_S}.                                           \tag{9}
\]
For \(S=\varnothing\), this means the ordinary expectation. To justify the
derivatives even if the \(h_j\) are discontinuous, write the bracket as
\(\int\prod_{j\notin S}h_j(y_j)q_\theta(y)\,dy_{S^c}\). Derivatives act
on the Schwartz density, so polynomial bounds justify every derivative
under that integral. The conditional covariance of the remaining arguments
is positive definite under Theorem 1, but no differentiation of a
discontinuous conditional integrand is needed in this proof.

In particular, if \(Y\sim N(b,\Gamma)\) is nondegenerate,
\[
\mathbb E\prod_{j=1}^k\delta_{c_j}^{(\nu_j)}(Y_j)
=(-1)^{|\nu|}(\partial^\nu p_Y)(c).                                  \tag{10}
\]
Equations (7) and (9) are finite-dimensional Gaussian integrations and
density differentiations. They do not imply an elementary closed form for
arbitrary branch functions.

For a concrete nonlinear branch example, take
\(\phi(u)=\sin u\) for \(u<0\) and \(\phi(u)=u^2+c\) for \(u>0\). Then
\[
\begin{aligned}
D\phi&=\cos(u)\mathbf1_{u<0}+2u\mathbf1_{u>0}+c\delta_0,\\
D^2\phi&=-\sin(u)\mathbf1_{u<0}+2\mathbf1_{u>0}
                       -\delta_0+c\delta_0',\\
D^3\phi&=-\cos(u)\mathbf1_{u<0}
                       +2\delta_0-\delta_0'+c\delta_0''.
\end{aligned}                                                       \tag{11}
\]
This is not a piecewise-affine calculation. All orders are covered, and
products of these derivatives at arguments satisfying (8) are evaluated by
(9).

## 3. A sharper affine support criterion

Global full row rank of all nonsmooth arguments is convenient but stronger
than necessary. Here is a finite arrangement version for fixed affine maps.

Let \(Y_j(x)=a_j^\top x+b_j\), \(1\le j\le k\), on the actual support
coordinates \(x\in\mathbb R^{d_G}\). For this subsection assume every
\(\phi_j\) is piecewise \(C^\infty\) with finite breakpoint set \(B_j\)
and polynomial bounds at every derivative order. For each \(x\), set
\[
I(x)=\{j:Y_j(x)\in B_j\}.
\]
Assume the rows \(a_j^\top\), \(j\in I(x)\), are linearly independent
for every \(x\). The empty set is independent. Smooth factors can be
removed from this test entirely.

**Proposition 2.** Under this condition, for every fixed derivative list
\(r\), the product \(\prod_j(D^{r_j}\phi_j)(Y_j(x))\) is a well-defined
distribution, can be multiplied by a smooth coefficient with polynomially
bounded derivatives, and can be paired against the Gaussian density.
Its value reduces to finitely many applications of Theorem 1.

**Proof.** For any subset of indices and choices of their breakpoints, the
corresponding affine equations either have a solution or have a strictly
positive minimum residual in maximum norm. Indeed their attainable residual
vectors form a closed affine subspace of a finite-dimensional Euclidean
space. There are only finitely many such systems. Choose \(\varepsilon>0\)
smaller than a fixed fraction of all their positive minimum residuals, and
smaller than a fixed fraction of the separations between distinct
breakpoints of each factor.

For each \(j\), choose a smooth cutoff \(\chi_j\) equal to one within
\(\varepsilon/2\) of \(B_j\), supported within \(\varepsilon\) of \(B_j\).
Decompose
\[
D^{r_j}\phi_j
=\chi_jD^{r_j}\phi_j+(1-\chi_j)D^{r_j}\phi_j.
\]
The second term is an ordinary smooth function with polynomially bounded
derivatives: its multiplier vanishes near every singularity. Expand the
product into \(2^k\) terms. In a term with near factors indexed by \(I\),
the product of their cutoff supports can be nonempty only if one choice of
their breakpoint equations is consistent, by the choice of
\(\varepsilon\). The stated independence assumption at a solution then
implies that the rows indexed by \(I\) have full row rank. That term is
therefore a tensor pullback of its near distributions under a surjective
affine map, multiplied by the smooth far factors. Incorporate the near
cutoffs into the smooth coefficient and use (4). Terms with empty combined
cutoff support are zero. This construction is local tensor pullback near
each point, so refinements or alternative cutoff choices give the same
distribution; this can also be checked by using a common refinement and
the smooth-factor rule in (4). Every coefficient and derivative has
polynomial growth, so (7) proves the Gaussian pairing is finite. \(\square\)

This test permits arbitrarily many parallel singular hypersurfaces when
they are disjoint. For example, \(\delta(X)\delta(X-1)=0\) is admissible
by disjoint support, whereas \(\delta(X)^2\) is not. Distinct argument
names alone distinguish neither case.

For parameter differentiation of this sharper construction, it suffices
to impose a local uniform version: choose the above separation radius
uniformly in a parameter neighborhood, and require each active row system
used by the finite partition to have its smallest singular value bounded
away from zero there. Smooth parameter dependence and polynomial derivative
bounds then permit the proof of Theorem 1 term by term. This subsection
does not assert arbitrary parameter differentiability through a change of
the affine arrangement or a loss of these uniform conditions.

## 4. Smooth nonlinear arguments: an explicit sufficient extension

The affine condition is not essential, but mere atomlessness of each
argument is insufficient. A useful self-contained sufficient class is as
follows. Let
\[
\Psi_\theta:\mathbb R^{d_G}\longrightarrow\mathbb R^{d_G},
\qquad \Psi_\theta(x)=(F_\theta(x),V_\theta(x)),
\]
be a smooth diffeomorphism, smoothly depending on parameters, where
\(F_\theta\) has \(k\) coordinates. Let its inverse be
\(Q_\theta(y,w)\). Assume that all derivatives, including parameter
derivatives, of both \(\Psi_\theta\) and \(Q_\theta\) have polynomial
growth, locally uniformly in parameters. Retain the smooth coefficient
conditions on \(a\).

Change of variables gives the weighted density
\[
q_\theta(y)=\int_{\mathbb R^{d_G-k}}
a(\theta,Q_\theta(y,w))\,(2\pi)^{-d_G/2}
e^{-|Q_\theta(y,w)|^2/2}
\left|\det DQ_\theta(y,w)\right|\,dw.                                \tag{12}
\]
It is Schwartz and depends smoothly on parameters in Schwartz seminorms.
For completeness, polynomial growth of \(\Psi_\theta\) implies
\(1+|(y,w)|\le C(1+|Q_\theta(y,w)|)^M\). The Gaussian factor in (12)
therefore decays faster than any power of \(|(y,w)|\). All derivatives of
the other factors, and of the Gaussian after composition, have polynomial
growth by the hypotheses. These facts give integrable bounds for every
weighted derivative and justify differentiation and integration in \(w\).
This proves the Schwartz assertion directly.

Equations (4)–(6) now hold with \(Y_j=F_{\theta,j}(X)\); the coefficient
\(\partial_{\theta_\ell}F_{\theta,j}(X)\) is smooth with polynomial
growth, so all fixed parameter derivatives remain admissible. For instance,
\((x_1,x_2)\mapsto(x_1+\tanh x_2,x_2)\) meets these conditions. These are
nonlinear argument maps, in addition to the arbitrary nonlinear activation
branches already permitted by Theorem 1.

More general smooth submersions admit local distributional pullbacks, but a
Gaussian expectation additionally needs control of the resulting
pushforward density and its tails. That extra control cannot be omitted.
For orientation, the submersion pullback theorem in Semyon Dyatlov's
[18.155 lecture notes, Theorem 10.2 and Remark 10.9](https://math.mit.edu/~dyatlov/18.155/155-notes.pdf)
constructs the local pullback from projection and diffeomorphism charts.
The affine and global-chart statements above have been proved directly;
no general wavefront theorem is used as an unverified hypothesis.

The nonlinear extension covers smooth inner arguments with verified
transversality. A hidden preactivation containing discontinuous activation
outputs is not automatically a smooth submersion. Applying a nonlinear
function to a distributional intermediate value is still not an allowed
operation. One must either form an ordinary composite before
differentiation, or prove the required smooth-chart and density conditions
for the actual argument map.

## 5. Falsifiers and the distinction from full MFP

The following failures concern different logical claims.

1. **Repeated singular arguments.** For a smooth nonnegative mollifier
   \(\rho\) with integral one, put
   \(\rho_\varepsilon(u)=\varepsilon^{-1}\rho(u/\varepsilon)\).
   If \(X\sim N(0,1)\), then
   \[
   \mathbb E\rho_\varepsilon(X)^2
   =\varepsilon^{-1}\int\rho(v)^2p_X(\varepsilon v)\,dv
   \sim\frac{p_X(0)}{\varepsilon}\int\rho(v)^2\,dv.                  \tag{13}
   \]
   Thus the intended product \(\delta(X)^2\) has no finite
   mollifier-independent Gaussian pairing obtained this way. This directly
   falsifies unconditional product closure, even with perfectly Gaussian
   marginals and finite breakpoint sets.

2. **Correlations approaching a repeated query.** For jointly standard
   Gaussian \((Y_1,Y_2)\) with correlation \(\varrho\in(-1,1)\),
   \[
   \mathbb E[\delta(Y_1)\delta(Y_2)]
   =\frac1{2\pi\sqrt{1-\varrho^2}}.                                \tag{14}
   \]
   The value diverges as \(\varrho\to1\). Rank-loss stability, which the
   smooth MFP theorem permits, therefore cannot hold for this enlarged
   observable class without an additional condition or a specified
   different limiting object. Artificially adding independent noise merely
   traverses this divergence.

3. **A single atomless argument need not be transverse.** Let
   \(F(X)=X^2\) with \(X\sim N(0,1)\). Its law has no atoms, but the
   density is singular at zero and \(F'(0)=0\). For a nonnegative
   mollifier positive near zero,
   \[
   \mathbb E\rho_\varepsilon(X^2)
   =\varepsilon^{-1/2}\int\rho(u^2)p_X(\sqrt\varepsilon u)\,du
   \asymp\varepsilon^{-1/2}.                                       \tag{15}
   \]
   Therefore the formal quantity \(\mathbb E\delta(X^2)\) is not a
   finite transverse pairing. Avoidance of breakpoint atoms is inadequate
   for higher distributional response coefficients.

4. **Classical finite-width derivatives and population derivatives
   differ.** For iid \(X_i\sim N(0,1)\), let
   \(F_n(t)=n^{-1}\sum_iH(X_i+t)\). At each fixed \(t\),
   \(F_n'(t)=0\) almost surely as an ordinary derivative. But
   \(\mathbb EF_n(t)=\Phi(t)\), whose derivative is the strictly positive
   Gaussian density \(p_X(t)\). In the distributional parameter sense,
   \(DF_n=n^{-1}\sum_i\delta_{-X_i}\), which does have the correct weak
   limit. Thus the desired derivative object and its convergence topology
   must be specified; the ordinary finite-width derivative cannot simply
   be renamed distributional after evaluation at sampled coordinates.

There is a small positive finite-width statement behind the last example.
For any polynomially growing locally integrable \(\phi\), define
\(F_n(t)=n^{-1}\sum_i\phi(X_i+t)\). For every fixed derivative order
\(r\), test function \(\psi\in C_c^\infty(\mathbb R)\), and
\(1\le p<\infty\),
\[
\langle D^rF_n,\psi\rangle
\longrightarrow
\left\langle D^r\mathbb E[\phi(X+t)],\psi\right\rangle
\quad\text{in }L^p.                                                 \tag{16}
\]
Indeed the left side is an iid sample average of
\((-1)^r\int\phi(X_i+t)\psi^{(r)}(t)\,dt\). This random variable has
all finite moments by the polynomial bound and compact support of \(\psi\).
The centered sample average has variance \(O(n^{-1})\); Jensen bounds any
larger fixed moment uniformly, and interpolation gives convergence in
every finite \(L^p\). Fubini identifies its mean with the right side.
This is testwise distributional convergence in a deterministic parameter,
not convergence of random pointwise delta evaluations or of products of
the empirical derivative measures. It is an iid example, not a theorem
for matrix reuse.

The maintained MFP theorem has stronger and different claims. Its primitive
nodes are ordinary coordinate random variables with all finite moments;
derivatives expand exactly to that language at each finite width; the
resulting scalar outputs converge in every finite \(L^p\); and singular
query Grams are allowed. A Dirac derivative inserted as a vector value has
none of those properties merely by virtue of Theorem 1. Even a legitimate
scalar pairing such as \(\mathbb E\delta(X)=p_X(0)\) supplies no random
variable with this meaning whose square can be used in the next covariance
Gram. Equation (13) shows why a mollified moment argument is not automatic.

Likewise, a response term in the MFP rule may require only an expectation of
a distributional source derivative and therefore be meaningful under the
present calculus, while another primitive produced by parameter
differentiation or by an ambient gradient contraction may require a product
at the same argument and fail. The entire compiled graph must be checked;
validity of one response coefficient is not validity of the program.

## 6. What this route establishes and what remains

The established internal result is a finite, exact population evaluation
calculus: formula (1), tensor pullback under the actual support rank
condition (8), Gaussian evaluation by (7) and (9), all fixed parameter
derivatives by (5) and (6), a sharper affine arrangement test, and a controlled
smooth nonlinear argument extension. It covers nonlinear piecewise smooth
activations with value and derivative jumps. A finite-order \(C^p\)
activation still has all distributional orders in (4), although a finite
branch-plus-delta display above order \(p\) is not guaranteed.

For neural networks, the affine theorem directly applies to jointly
nondegenerate first-layer Gaussian preactivations on a fixed set of inputs,
and to admissible affine Gaussian source blocks in an MFP evaluator.
At initialization, a subset of input preactivations has covariance
\(G_{ab}=x_a^\top x_b/d\); its positive definiteness is exactly the joint
condition for that subset. The branch functions can be arbitrary within
the stated regularity and growth class. Repeated samples, linearly dependent
inputs, transpose reuse, nonlinear response terms, and gradient contractions
must be inspected separately. Different sample labels or distinct matrix
call labels do not establish support transversality.

A full enlarged MFP theorem remains open in this route. Its necessary
unresolved steps are concrete:

- Specify whether finite-width derivatives are ordinary branchwise
  derivatives, distributions in deterministic parameters, or limits of a
  named smoothing scheme. These yield different objects in the example
  preceding (16).
- Give a typed primitive language that never treats a singular distribution
  as an ordinary coordinate vector, or prove a replacement theory for its
  matrix actions, covariances, products, and contractions.
- Verify the admissibility of every singular product and pullback created
  by derivative compilation and matrix reuse, on the actual joint support.
  The smooth theorem's allowance of every singular query Gram cannot be
  carried over unchanged because of (14).
- Prove width identification in the chosen topology, including the
  response terms and causal scalar feedback. For a smoothing approach,
  state and justify the order of the width and smoothing limits; the
  smooth theorem's derivative bounds are not uniform in a delta
  approximation.

No empirical experiment is needed for these conclusions. Equations
(13)–(16) are exact analytic discriminators. Their force is to delimit an
otherwise useful positive calculus, not to exclude every carefully typed
distributional MFP extension.
