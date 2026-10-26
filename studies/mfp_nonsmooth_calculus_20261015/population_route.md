# Population Gaussian jets with nonsmooth activation atoms

This is a scoped, internally derived research note, not established book material.
Its scientific inputs are the assignment, the notation contract in
`docs/notation.qmd`, and the finite-program, source-response, differentiation,
initialization-moment and example sections of `docs/02-gaussian-reuse.qmd`.
It does not extend the book's smooth finite-network derivative theorem merely
by replacing classical derivatives with distributions.

The constructive result below concerns **derivatives of explicit population
Gaussian expectation graphs**. It admits fixed measurable activation and gate
atoms with polynomial growth, including jump and kink atoms. Derivatives act
on Gaussian densities and explicit scalar coefficients. A separate argument
identifies an arbitrary-depth forward-kernel subclass with finite-network
values. An exact population kernel-training model then supplies nontrivial
physical-time jets. The identification of these population jets with
all-order finite-network training jets is generally false.

## 1. A finite expectation graph and its hypotheses

Let \(\theta\) range over an open subset of \(\mathbb R^p\), and fix a base
point \(\theta_0\). A graph has finitely many scalar nodes, evaluated in order:

\[
\begin{aligned}
v_j(\theta)&=(\theta,I_1(\theta),\ldots,I_{j-1}(\theta)),\\
I_j(\theta)&=\sum_{s=1}^{M_j} c_{js}(v_j(\theta))
 \int_{\mathbb R^{d_j}} f_{js}(z)
 \rho(z;\mu_j(v_j(\theta)),C_j(v_j(\theta)))\,dz.
\end{aligned} \tag{1}
\]

Here \(\rho(z;\mu,C)\) is the Gaussian density

\[
\rho(z;\mu,C)=(2\pi)^{-d_j/2}(\det C)^{-1/2}
\exp[-(z-\mu)^T C^{-1}(z-\mu)/2]. \tag{2}
\]

Each \(f_{js}\) is a **fixed Borel measurable** function satisfying
\(|f_{js}(z)|\le A_{js}(1+|z|)^{b_{js}}\). The integer dimensions and sums
are finite. The coefficient, mean and covariance maps are specified smooth
finite-dimensional maps with explicitly available finite derivatives; in the
neural subclass below they are just polynomial formulas in earlier nodes and
given smooth data. They are not unknown trained neural laws.

At the recursively evaluated base point require
\(C_j(v_j(\theta_0))\) to be positive definite for every node. Coefficient
maps need only be defined near their base arguments. An output is any specified
smooth scalar expression in \(\theta,I_1,\ldots,I_N\). Finite products of
activation values, gate values and coordinate polynomials can all be placed
inside one atom \(f_{js}\); no smoothness in \(z\) is required.

The finite decomposition is an intentionally verifiable sufficient class.
The proof also permits an integrand \(F_j(z;v)\) smooth in \(v\), whose every
\(v\)-derivative has a locally uniform polynomial envelope in \(z\).
It does not permit an unexplained nonsmooth dependence of \(F_j\) on \(v\).
For example, \(\phi(z-a(\theta))\) can be included by shifting a suitable
Gaussian mean, provided all other atoms are transformed consistently and
the resulting integration law remains nondegenerate. General nonlinear
moving activation arguments do not automatically meet (1).

**Theorem.** Under these hypotheses the graph is well defined and smooth on
some neighborhood of \(\theta_0\). Every prescribed finite mixed derivative
order has the terminating density-jet algorithm in Section 2. Each coefficient
is a finite linear combination of integrals of the original fixed atoms
multiplied by explicit polynomials against a Gaussian base density.

To prove smoothness, first fix one positive-definite covariance and shrink its
parameter neighborhood so that all covariance eigenvalues lie in a compact
subset of \((0,\infty)\), and the mean stays bounded. Direct differentiation
of (2) shows that every parameter derivative of the density is the density
times a polynomial in \(z\), with bounded coefficients on compact parameter
sets. Consequently, for every fixed derivative order,

\[
|\partial^\alpha\rho(z;\mu(v),C(v))|
 \le A_\alpha(1+|z|)^{b_\alpha}e^{-c|z|^2} \tag{3}
\]

uniformly on a sufficiently small compact neighborhood, with \(c>0\).
Multiplication by a polynomial-growth atom preserves integrability.
The difference quotient equals the integral of a derivative along a line
segment; (3) dominates that integral. Dominated convergence therefore
justifies each derivative under the integral, at every finite order.
This proves the assertion for the first node. Induction proves continuity
and smoothness of all earlier nodes, keeps the next covariance positive
definite on a smaller neighborhood, and repeats the same argument. There
are finitely many nodes, so the resulting neighborhood remains open and
contains \(\theta_0\).

## 2. Explicit all-order density-jet recurrence

Use ordinary factorial-normalized Taylor coefficients. If
\(h=\theta-\theta_0\), write

\[
u_\alpha=\frac{\partial^\alpha u(\theta_0)}{\alpha!},\qquad
u(h)=\sum_{|\alpha|\le R}u_\alpha h^\alpha+o(|h|^R).
\]

All products below take place in the finite polynomial ring truncated at
total degree \(R\). At node \(j\), earlier node jets determine the mean jets
\(\mu_\alpha\), covariance jets \(C_\alpha\) and coefficient jets
\(c_{js,\alpha}\) by the ordinary finite Taylor composition rule. No later
node is used.

First compute the precision jets \(Q_\alpha\) of \(C(h)^{-1}\):

\[
Q_0=C_0^{-1},\qquad
Q_\alpha=-C_0^{-1}\sum_{0<\beta\le\alpha}C_\beta Q_{\alpha-\beta}
\quad (|\alpha|>0). \tag{4}
\]

The matrix multiplication order in (4) is part of the formula. It comes
from comparing coefficients in \(C(h)Q(h)=I\).

Let \(\lambda_\alpha\) be the jets of \(\log\det C(h)\). Set
\(\lambda_0=\log\det C_0\). For \(\alpha\ne0\), choose any coordinate
\(i\) with \(\alpha_i>0\), and set

\[
\lambda_\alpha=\frac1{\alpha_i}
 \sum_{\beta+\gamma=\alpha-e_i}
 (\gamma_i+1)\operatorname{tr}(Q_\beta C_{\gamma+e_i}). \tag{5}
\]

Indeed differentiation of the determinant by its column-multilinear formula
gives \(\partial_i\log\det C=\operatorname{tr}(C^{-1}\partial_i C)\),
and (5) compares its coefficients. Since all recurrences come from actual
smooth functions, the possible choices of \(i\) agree.

For the integration variable \(z\), set
\(b_0(z)=z-\mu_0\) and \(b_\alpha(z)=-\mu_\alpha\) for \(\alpha\ne0\).
For \(\alpha\ne0\), the nonconstant jets of the log density are

\[
g_\alpha(z)=-\frac12\lambda_\alpha
 -\frac12\sum_{\beta+\gamma+\delta=\alpha}
 b_\beta(z)^TQ_\gamma b_\delta(z). \tag{6}
\]

Each \(g_\alpha\) is a polynomial of degree at most two in \(z\). Define
the density ratio coefficients by

\[
\begin{aligned}
S_0(z)&=1,\\
S_\alpha(z)&=\frac1{\alpha_i}
 \sum_{0<\beta\le\alpha}\beta_i g_\beta(z)S_{\alpha-\beta}(z),
 \qquad \alpha_i>0.
\end{aligned} \tag{7}
\]

This is the coefficient identity for
\(\partial_i\exp g=(\partial_i g)\exp g\). It gives

\[
\rho(z;\mu(h),C(h))
 =\rho(z;\mu_0,C_0)\sum_{|\alpha|\le R}S_\alpha(z)h^\alpha
 +o(|h|^R)
\]

in each of the weighted integrals at issue; (3), rather than an assertion
of a pointwise uniform remainder, justifies integration of the coefficients.
Inductively \(\deg S_\alpha\le2|\alpha|\).

The desired node coefficients are therefore

\[
(I_j)_\alpha=\sum_{s=1}^{M_j}\sum_{\beta+\gamma=\alpha}
 c_{js,\beta}\int f_{js}(z)S_\gamma(z)
 \rho(z;\mu_0,C_0)\,dz. \tag{8}
\]

Equations (4)--(8), ordinary Taylor composition for the supplied coefficient
maps, and the node order are a complete finite algorithm. For fixed
\(R,p,N\), there are finitely many multi-indices and finite sums. Polynomial
multiplication preserves polynomial growth, Gaussian integration is finite,
and neither differentiation of \(f_{js}\) nor products of distributions
appear. The algorithm's claim is exact symbolic reduction to finitely many
integrals, not an elementary closed form or an efficient quadrature bound.

As a first-order check, along a scalar parameter \(s\), formula (6) gives
the score

\[
\partial_s\log\rho
 =(\partial_s\mu)^TC^{-1}(z-\mu)
 +\frac12\left[(z-\mu)^TC^{-1}(\partial_s C)C^{-1}(z-\mu)
 -\operatorname{tr}(C^{-1}\partial_s C)\right]. \tag{9}
\]

Thus the moving-mean and moving-covariance terms are both present.

## 3. Mollification and singular support

Let \(\eta\) be a nonnegative smooth compactly supported function with
integral one and let \(f_\varepsilon=f*\eta_\varepsilon\). A
polynomial-growth measurable atom is locally integrable. Local averaging
converges to it at its Lebesgue points, hence almost everywhere; alternatively
the same conclusion follows in local \(L^1\), which is sufficient below.
For \(0<\varepsilon\le1\), the mollifications have a common polynomial
growth bound. For every \(M,c>0\), truncation to a large ball followed by
local \(L^1\) approximation gives

\[
\int|f_\varepsilon(z)-f(z)|(1+|z|)^M e^{-c|z|^2}\,dz\longrightarrow0.
\tag{10}
\]

For completeness, local \(L^1\) approximation by convolution follows first
for continuous functions, uniformly on compact sets, and then for locally
integrable functions by approximating them in \(L^1\) on a slightly larger
ball by continuous functions and using that convolution is an \(L^1\)
contraction. The Gaussian-weighted tail is uniformly small by the polynomial
envelope. Thus no pointwise continuity hypothesis on the atom is needed.

Using (3) and (10), every finite-order derivative of a single-node integral
converges uniformly on compact nondegenerate parameter sets. For a finite
graph, induction and the finite chain rule imply convergence in \(C^R\)
on a sufficiently small common neighborhood of \(\theta_0\), for every
fixed \(R\). Earlier approximating nodes and their derivatives converge;
the coefficient maps are smooth on a compact neighborhood of their values;
the next covariances therefore stay uniformly positive definite. These facts
justify the induction even when the covariances themselves use earlier
mollified moments. One may also mollify an activation first and then form
finite products of its values and bounded/polynomial-growth gate atoms,
provided each approximating factor has a polynomial envelope uniform in the
approximation parameter and converges separately in every weighted integral
in (10). Expanding the product difference into a finite telescoping sum then
bounds each term by one factor's error times a fixed polynomial. Separate
weighted convergence without the common envelopes is not sufficient.
This does not include a claim that all derivatives of a jump activation's
mollifications have uniform envelopes.

There is a useful exact singular variant. Suppose a node law has the form

\[
Z=a+B X,\qquad X\sim N(\mu(v),C(v)),\quad C(v)>0, \tag{11}
\]

where the offset \(a\) and injective matrix \(B\) are fixed. Its affine
support is fixed, though the Gaussian distribution on that support varies.
Replace each atom by \(x\mapsto f(a+Bx)\) and apply Sections 1--2 in the
intrinsic dimension. Polynomial growth is preserved. Values on this support,
including activation values exactly on a knot, are now part of the model.
For mollification convergence one must mollify the intrinsic atom or verify
convergence almost everywhere on the support. Ambient mollification need not
preserve it: if \(Z=(G,0)\) and \(f(z)=\mathbf1_{z_2>0}\), its exact
expectation is zero while symmetric ambient mollification has expectation
one half.

Constant rank alone does not suffice. With \(Z(t)=(G,tG)\), the rank-one
covariance varies smoothly but its support rotates. The same atom gives
expectation zero at \(t=0\) and one half for every \(t\ne0\). Its moving
pullback is not a fixed atom, and (11) does not apply.

Rank changes also cause failure. If \(Z(t)=tG\), then
\(\mathbb E|Z(t)|=\sqrt{2/\pi}|t|\), although its covariance \(t^2\)
is smooth. In a unit-variance pair with correlation \(1-t^2\), the gate
moment is

\[
\mathbb E[\mathbf1_{Z_1>0}\mathbf1_{Z_2>0}]
 =\frac12-\frac{|t|}{\sqrt2\,\pi}+O(|t|^3), \tag{12}
\]

so it is not differentiable at the singular point. This identity follows
by writing a two-dimensional isotropic Gaussian in polar coordinates: the
intersection of two positive half-planes has angle
\(\pi-\arccos(1-t^2)\), and its probability is that angle divided by
\(2\pi\). Hence a smooth covariance map does not justify extension of
the jets through a covariance-rank change.

## 4. What jump and kink calculus does and does not provide

Every locally integrable polynomial-growth scalar activation \(\phi\)
defines a tempered distribution. For a Gaussian density and all integers
\(r\ge0\), distributional differentiation has the unambiguous meaning

\[
\langle D^r\phi,\rho\rangle
 =(-1)^r\int\phi(x)\rho^{(r)}(x)\,dx. \tag{13}
\]

No jump decomposition is necessary for the density-jet theorem. If such a
decomposition is desired, countability of a singular set is insufficient.
Here is a precise sufficient formulation permitting accumulating knots.
Let \(g_0=\phi\), and for \(k=0,\ldots,r-1\) require
\(g_k\in BV_{\rm loc}\) with the distribution identity

\[
Dg_k=g_{k+1}(x)\,dx+\sum_{s\in D}J_k(s)\delta_s, \tag{14}
\]

where \(g_r\in L^1_{\rm loc}\), \(D\) is countable, and the jump weights
are locally absolutely summable. Identity (14) explicitly excludes a
singular continuous derivative. For ordinary piecewise smooth functions
with locally finite knots it is obtained by integration by parts on each
piece. When knots accumulate it is an additional condition, or must be
proved by controlling the resulting boundary sums. Induction gives

\[
D^r\phi=g_r(x)\,dx+
 \sum_{k=0}^{r-1}\sum_{s\in D}J_k(s)\delta_s^{(r-1-k)}. \tag{15}
\]

To integrate this displayed sum termwise against arbitrary nondegenerate
Gaussian derivatives, sufficient global bounds are, for every \(M,c>0\),

\[
\int|g_r(x)|(1+|x|)^M e^{-cx^2}\,dx<\infty,\qquad
\sum_{s\in D}|J_k(s)|(1+|s|)^M e^{-cs^2}<\infty. \tag{16}
\]

The density theorem itself does not need (14)--(16). For instance,
\(\operatorname{sgn}(\sin(1/x))\), with any bounded value at zero, is
bounded and has only countably many discontinuities but infinite variation
near zero. Its Gaussian score integrals exist, while its jump derivative
is not a locally finite measure and its jump sum cannot be used as an
absolutely convergent measure formula. The Cantor function gives a separate
warning: it is continuous with a nonzero singular continuous derivative,
so a formula listing only regular derivatives and jumps misses a term.
Without a growth or integrability condition even a one-point singular set
allows divergent Gaussian integrals, as with \(1/|x|\) near zero.

Products are formed **before** distributional differentiation. For example,
\(H^2=H\) almost everywhere for \(H=\mathbf1_{x>0}\), so
\(D(H^2)=\delta_0\). Writing this as \(2H\delta_0\) would introduce an
undefined product unless an extra multiplication convention were supplied.
More seriously, if \(H_\varepsilon'=\eta_\varepsilon\), then for a
strictly positive smooth Gaussian density

\[
\int(H_\varepsilon'(x))^2\rho(x)\,dx
 =\varepsilon^{-1}\rho(0)\int\eta(u)^2\,du+o(\varepsilon^{-1}). \tag{17}
\]

Thus mollification does not produce a finite universal value for a squared
delta term in a tangent-kernel calculation.

Two concrete countable families satisfying useful bounds are

\[
\phi_{\rm jump}(x)=\sum_{k\ge1}2^{-k}\mathbf1_{x>a_k},\qquad
\phi_{\rm kink}(x)=\sum_{k\ge1}2^{-k}(x-a_k)_+,
\quad a_k\in[0,1]. \tag{18}
\]

The \(a_k\) may be distinct and dense. The first activation is bounded
and its distributional derivative is the finite measure
\(\sum2^{-k}\delta_{a_k}\). The second is globally Lipschitz, has the
bounded almost-everywhere derivative \(\sum2^{-k}H(x-a_k)\), and has
that same finite measure as its second distributional derivative.
Both are nonconstant modulo null sets. Uniform summability proves these
identities directly by integrating against a compactly supported test
function and exchanging the absolutely convergent sum and integral.

## 5. A verified arbitrary-depth neural feature-kernel subclass

Fix \(L,m,d\). Use the canonical forward normalization

\[
z_a^{(1)}=W^{(1)}x_a/\sqrt d,\quad
z_a^{(\ell)}=W^{(\ell)}h_a^{(\ell-1)},\quad
h_a^{(\ell)}=\phi^{(\ell)}(z_a^{(\ell)}),\quad
K_{n,ab}^{(\ell)}=h_a^{(\ell)T}h_b^{(\ell)}/n. \tag{19}
\]

The first weights are independent \(N(0,1)\), hidden weights independent
\(N(0,1/n)\), and different layers independent. Each fixed activation
\(\phi^{(\ell)}\) is measurable, polynomially bounded and nonconstant
modulo Lebesgue-null sets. Inputs \(x_a=x_a(\theta)\) are specified smooth
functions; constants are allowed. Define recursively

\[
\begin{aligned}
C^{(0)}_{ab}(\theta)&=G_{ab}(\theta)=x_a(\theta)^Tx_b(\theta)/d,\\
C^{(\ell)}_{ab}(\theta)&=
 \mathbb E[\phi^{(\ell)}(Z_a^{(\ell)})
             \phi^{(\ell)}(Z_b^{(\ell)})],\\
Z^{(\ell)}&\sim N(0,C^{(\ell-1)}).
\end{aligned} \tag{20}
\]

Different \(\ell\) use their own population probability spaces. The matrix
\(C^{(\ell)}\) is an uncentered feature second moment, hence positive
semidefinite. No whitened or independent-sample replacement is made.

Crucially, each diagonal integral in (20) uses only one Gaussian coordinate;
each off-diagonal integral uses only the two coordinates \((a,b)\). Thus it
is enough that the initial variances are positive and, for each distinct
pair under consideration,

\[
G_{aa}G_{bb}-G_{ab}^2>0. \tag{21}
\]

The full \(m\)-sample Gram need not be invertible. Condition (21) permits
arbitrary correlations strictly between minus one and one, arbitrarily many
samples, and \(m>d\). Nonzero pairwise nonproportional inputs satisfy it.
It is an open condition in \(\theta\).

All later variances and pairwise determinants are strictly positive.
Indeed a nondegenerate bivariate Gaussian has strictly positive density
everywhere. If
\(u\phi(Z_a)+v\phi(Z_b)=0\) almost surely, it holds for Lebesgue-almost
every pair of real arguments. Fubini's theorem, fixing one argument and
varying the other, implies \(u=0\) whenever \(\phi\) is nonconstant
modulo null sets; the same reasoning implies \(v=0\). Consequently the
Gram matrix of these two random variables is positive definite. Similarly
\(\mathbb E\phi(Z)^2>0\). This proves the required nondegeneracy by
induction at every fixed depth. On compact neighborhoods the finitely many
positive variances and determinants stay bounded away from zero.

Equations (20) are now literally graph (1): covariance entries are earlier
nodes; diagonal atoms are \(\phi^{(\ell)}(z)^2\), off-diagonal atoms
are \(\phi^{(\ell)}(z_1)\phi^{(\ell)}(z_2)\). All their hypotheses
are checked. Therefore every feature kernel has constructive finite jets
in data and any explicit smooth covariance hyperparameters. For example,
positive weight variance factors can multiply the covariances and fixed
Gaussian bias variances can add a multiple of \(\mathbf1\mathbf1^T\);
positive factors preserve the strict pairwise condition. Smooth means can
also be included with their stated law.

If a layer is locally Lipschitz with an almost-everywhere classical derivative
\((\phi^{(\ell)})'\) having a polynomial envelope, the gate moments

\[
D^{(\ell)}_{ab}=
\mathbb E[(\phi^{(\ell)})'(Z_a^{(\ell)})
           (\phi^{(\ell)})'(Z_b^{(\ell)})] \tag{22}
\]

are also graph nodes, with a one-dimensional squared gate atom on the
diagonal. The bounded gates of ReLU, leaky ReLU, clipped piecewise-linear
activations and \(\phi_{\rm kink}\) in (18) satisfy the hypothesis.
The moment products

\[
T_{ab}=\kappa_{L+1}C^{(L)}_{ab}
 +\tau^2\sum_{\ell=1}^{L}\kappa_\ell C^{(\ell-1)}_{ab}
          \prod_{k=\ell}^{L}D^{(k)}_{ab} \tag{23}
\]

are consequently smooth population graph outputs as well. Here
\(\tau^2\) denotes a specified order-one stored-readout variance,
\(\kappa_\ell\) the block mobility multipliers, and the factors in (23)
are defined by (20)--(22). Formula (23) is the familiar candidate initialized
metric tangent kernel for the canonical normalization. This note proves
its population integral regularity, **not** its finite-network tangent-kernel
identification for nonsmooth activations. Such an identification additionally
requires the forward/backward dependence argument and a specified classical
derivative model. For jump activations a chosen branch gate is not the
distributional derivative of the activation and cannot be substituted for
it without changing the claimed object.

The forward values in (20), in contrast, do have a direct contained width
identification. For every fixed \(\theta\) satisfying (21), every layer
and every finite \(p\),

\[
K_{n,ab}^{(\ell)}\longrightarrow C_{ab}^{(\ell)}
\quad\text{in }L^p. \tag{24}
\]

At the first layer the summands are iid with all moments, so their sample
means converge in probability. At each later layer, conditional on the
previous layer, the rows of preactivations are iid Gaussian with covariance
exactly \(K_n^{(\ell-1)}\). The conditional expectation of the next
empirical moment is the scalar or bivariate Gaussian integral in (20).
Those integrals are continuous at the positive-definite limiting scalar
or pair covariance by (3) and dominated convergence. Their conditional
variances are bounded by \(n^{-1}\) times a polynomial in the previous
empirical diagonal moments, since the activation has polynomial growth
and Gaussian moments scale polynomially in their variance.

All empirical moments have uniform finite moments at each fixed layer:
for \(r\ge1\), Jensen's inequality bounds the \(r\)-th power of a
normalized average by the average of the \(r\)-th powers; conditional
Gaussian integration then bounds it by a constant plus a fixed power of
the previous empirical variance. Induction supplies all required orders,
although the needed moment order increases with depth. Conditional
Chebyshev and covariance continuity prove convergence in probability
layer by layer. Uniform moments of an order larger than \(p\), combined
with truncation and Hölder's inequality, upgrade it to (24). This proves
value convergence without invoking differentiability of \(\phi\).
The same argument gives empirical convergence for fixed polynomial-growth
gate atoms evaluated at these preactivations, but does not by itself
identify network parameter-gradient contractions.

Repeated data pose no difficulty when equality is preserved throughout the
parameter family. Collapse equal inputs to one coordinate and restore
their duplicated kernel rows afterward; (19) makes the duplications exact
at every finite width. This is fixed support reduction (11). Other fixed
linear dependencies can be reduced at a particular Gaussian integral when
their support map is fixed. Proportional inputs with parameter-dependent
proportionality, newly colliding inputs, and general rank changes require
new analysis. They are not covered merely by saying the full Gram is
positive semidefinite.

## 6. Explicit deep example and genuine population training jets

Take \(m=2,d\ge2\), normalized input correlation \(\rho\in(-1,1)\),
and \(\phi(z)=\sqrt2\,(z)_+\) at every hidden layer. A concrete smooth
input family is

\[
x_1/\sqrt d=e_1,\qquad
x_2/\sqrt d=\rho e_1+\sqrt{1-\rho^2}\,e_2.
\]

All preactivation variances remain one. Writing \(c_0=\rho\), Gaussian
integration gives

\[
\begin{aligned}
\kappa(c)&=\frac{\sqrt{1-c^2}+(\pi-\arccos c)c}{\pi},\\
c_\ell&=\kappa(c_{\ell-1}),\quad \ell=1,\ldots,L,\\
C^{(L)}(\rho)&=\begin{pmatrix}1&c_L\\c_L&1\end{pmatrix},\\
D^{(\ell)}_{12}&=\frac{\pi-\arccos c_{\ell-1}}{\pi}
 =\kappa'(c_{\ell-1}),\qquad D^{(\ell)}_{aa}=1.
\end{aligned} \tag{25}
\]

Here is a direct derivation of the nontrivial integral. Put
\(c=\cos\alpha\) with \(0<\alpha<\pi\), and express
\((Z_1,Z_2)=(R\cos\beta,R\cos(\beta-\alpha))\) using two independent
standard normal coordinates. The angle \(\beta\) is uniform and
\(\mathbb E R^2=2\). The overlap of the positive cosine intervals is
\((\alpha-\pi/2,\pi/2)\), so the moment of the two \(\sqrt2\)-scaled
ReLUs is

\[
\frac2\pi\int_{\alpha-\pi/2}^{\pi/2}
 \cos\beta\cos(\beta-\alpha)\,d\beta
 =\frac{\sin\alpha+(\pi-\alpha)\cos\alpha}{\pi}.
\]

The gate moment is twice the overlap probability, giving (25).
In particular \(\kappa''(c)=1/(\pi\sqrt{1-c^2})\). Define derivatives
with respect to \(\rho\) by primes. A concrete all-depth second-order
check is

\[
\begin{aligned}
c_0'&=1,&c_0''&=0,\\
c_\ell'&=\kappa'(c_{\ell-1})c_{\ell-1}',\qquad&
c_\ell''&=\kappa''(c_{\ell-1})(c_{\ell-1}')^2
 +\kappa'(c_{\ell-1})c_{\ell-1}''.
\end{aligned} \tag{26}
\]

Every \(c_\ell\) stays strictly below one on the interior, so these and
all higher density jets exist. This example includes the kink and gate
integrals explicitly, with nonzero mixed-input correlations at arbitrary
fixed depth. The countable activations (18) give equally valid integral
recursions even without a short closed form.

To obtain actual moving physical-time jets without postulating an unknown
trained Gaussian law, define the following **population kernel model**.
Let \(K(\theta)=C^{(L)}(\theta)\), train kernel coefficients
\(\alpha\in\mathbb R^m\) and explicit hyperparameters \(\theta\), and set

\[
f_a=\sum_bK_{ab}(\theta)\alpha_b,\quad
r_a=f_a-y_a,\quad
\mathcal L=\frac1m\sum_ar_a^2. \tag{27}
\]

Unit-mobility Euclidean gradient flow is exactly

\[
\dot\alpha=-\frac2mK(\theta)r,\qquad
\dot\theta_i=-\frac2m\sum_{a,b}r_a\alpha_b
 \partial_{\theta_i}K_{ab}(\theta). \tag{28}
\]

All quantities in (28), including the derivatives of \(K\), are obtained
by (4)--(8). Smoothness of this vector field has been proved from the
activation and nondegeneracy conditions; it is not an assumption that
conceals unknown neural derivatives. On a small compact neighborhood its
derivative is bounded, so its integral map is a contraction on continuous
paths for sufficiently short time. This constructs a unique local smooth
solution as long as it stays inside the stated nondegenerate domain.

For the combined state \(u=(\alpha,\theta)\), write \(V(u)\) for the
explicit right-hand side of (28). Its factorial-normalized physical-time
jets are computed recursively by

\[
(r+1)u_{[r+1]}=[t^r]V\left(\sum_{q=0}^ru_{[q]}t^q\right). \tag{29}
\]

Computing the right side requires only a finite number of parameter jets
of the Gaussian graph at the initial \(\theta\); for a requested order
one can compute the graph through one higher order and perform the finite
chain rule. Formula (29) includes the evolution of residuals, coefficients,
hyperparameters and covariance nodes. It is therefore a moving-flow jet,
not repeated differentiation in a frozen initial direction.

For (25), let the only hyperparameter be \(\rho\), write
\(k(\rho)=c_L\), and take \(m=2\). Equations (28) give

\[
\dot\alpha=-Kr,\qquad
\dot\rho=-k'(\rho)(r_1\alpha_2+r_2\alpha_1),\qquad
\dot k=-(k'(\rho))^2(r_1\alpha_2+r_2\alpha_1). \tag{30}
\]

For example, with \(\alpha(0)=(1,0)\) and \(y=(0,0)\),
\(\dot k(0)=-(k'(\rho_0))^2k(\rho_0)\ne0\) for every
\(\rho_0\in(-1,1)\). Thus the kernel really moves, while every
coefficient has a fully specified Gaussian integral calculation. This is
training of the stated population kernel model. It is not the canonical
full-network gradient flow with all entries of every \(W^{(\ell)}\)
trained. A Gaussian forward recursion at initialization gives no basis
for equating those models after hidden weights move.

## 7. Boundary of finite-network derivative identification

Even the simplest nonsmooth empirical average separates classical sample
jets from population jets. If \(G_i\) are iid standard Gaussians, set

\[
O_n(\theta)=\frac1n\sum_i(G_i+\theta)_+,
\qquad O_*(\theta)=\mathbb E(G+\theta)_+.
\]

With probability one every finite sample has a neighborhood of zero on
which all activation branches are fixed. Hence \(O_n''(0)=0\) almost
surely for every \(n\). But differentiating its Gaussian mean shift gives
\(O_*''(0)=1/\sqrt{2\pi}\). For a Heaviside activation already
\(O_n'(0)=0\) almost surely, whereas \(O_*'(0)=1/\sqrt{2\pi}\).
The density derivative records boundary crossings of a population; a
classical derivative on one realized finite branch does not.

Consequently (24), Gaussian smoothing, and convergence of mollified
population jets do not justify interchanging the width limit,
activation-smoothing limit and physical differentiation. Any claim about
classical full-network training jets must specify the finite derivative
object, establish its existence, and prove its own width and mollification
interchanges. For jump activations distributional gradient products can
fail even to define finite objects, as (17) shows. For kink activations
classical branchwise derivatives may exist at a given finite realization,
but all-order agreement with score jets still fails in the preceding
ReLU example.

The more general source-response graph in the book does not automatically
have the fixed-atom form (1) after nonsmooth activations are substituted.
An activation of a parameter-dependent nonlinear response field may have a
moving discontinuity surface inside its Gaussian integration variables.
Such a node needs an explicit valid reduction to (1), or a separate theorem;
calling its integrand smooth in the external coefficients would conceal the
very boundary contribution at issue.

The established smooth book theorem differentiates the realized finite
program first and only then takes its Gaussian limit. The theorem proved
here instead differentiates a separately specified population expectation
graph. Those operations agree only when an additional identification
argument proves that they do; neither theorem is a substitute for it.
