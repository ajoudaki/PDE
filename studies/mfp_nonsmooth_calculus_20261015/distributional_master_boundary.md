# The boundary of a distributional MFP master theorem

This note addresses the request to replace smooth activation derivatives by
arbitrary finite-jump distributional derivatives while retaining MFP products,
finite differentiation, Gaussian evaluation, and finite expectation limits.
The exact unrestricted extension is false. This is an obstruction inside
ordinary MFP observables, not a limitation of a quadrature implementation.
The positive replacement is a calculus with distinct value and distribution
types and certified products, developed in transverse_distribution_route.md.
The results here are mathematical research, not changes to the maintained
theorem or compiler.

## 1. What finite jumps actually imply

Let B be a finite subset of the real line. Suppose phi is C^p on every
component of R \ B, has finite one-sided derivative limits through order p-1,
and its branch derivatives through order p are locally integrable up to the
endpoints. For Gaussian pairings below, also assume polynomial growth of these
branch derivatives. Write phi_pw^(r) for its ordinary rth branch derivative,
and [phi^(r)]_a for its right trace minus its left trace at a in B. Assigned
values at the breakpoints do not affect the distribution represented by phi.
For 1 <= r <= p its distributional derivative is

\[
 D^r\phi=\phi_{\mathrm{pw}}^{(r)}
 +\sum_{a\in B}\sum_{j=0}^{r-1}
       [\phi^{(r-1-j)}]_a\,\delta_a^{(j)}.                 \tag{1}
\]

Here D is the weak derivative and delta_a^(j) its jth distributional derivative.
For r=1, integration by parts separately on each interval gives the branch
derivative plus the difference of the two traces times delta_a. Differentiate
that identity inductively: the derivative of phi_pw^(r) gives its own jump
term, and D delta_a^(j)=delta_a^(j+1). This proves (1).

A jump in a function is not itself a Dirac mass. For example, the step function
H(x)=1{x>0} cannot be written as a continuous function plus finitely many
Dirac masses: off those finitely many points, that continuous function would
have to equal H, contradicting continuity at zero. Instead, DH=delta_0 and
D^2 H=delta_0'. Likewise, the regular part in (1) is generally piecewise
smooth, rather than one globally Lipschitz continuous function.

Every individual term can be integrated against a nondegenerate Gaussian
density rho:

\[
 \langle\delta_a^{(j)},\rho\rangle=(-1)^j\rho^{(j)}(a).
                                                               \tag{2}
\]

That fact does not define a product of two distributions.

## 2. No unrestricted algebra with the original derivative rules

**Proposition 1.** There is no commutative associative real algebra containing
the ordinary step function with its ordinary multiplication identities,
equipped with a linear derivation D satisfying Leibniz and DH=delta_0 != 0.

**Proof.** Ordinary multiplication gives H^2=H and H^3=H. Leibniz gives

\[
 2H\delta_0=\delta_0,\qquad 3H^2\delta_0=\delta_0.
\]

Associativity and H^2=H turn the second equality into
3H delta_0=delta_0. Subtracting gives H delta_0=0, and the first equality
then gives delta_0=0, a contradiction. QED.

This elementary obstruction is classical; see Section 2 of
[Brouder, Dang and Helein, A smooth introduction to the wavefront set](https://arxiv.org/html/1404.1778v1).
Its relevance here is that the proposed program language asks simultaneously
for exactly these operations. Starting from a continuous ReLU activation
does not avoid it if all weak derivatives and their arbitrary products are
allowed, because D ReLU=H.

The contradiction persists if one tries to keep only final Gaussian
evaluations: a linear evaluation obeying these algebraic equalities would give
<delta_0,rho>=0, whereas (2) gives rho(0)>0. Thus "we integrate everything
eventually" does not repair the rules.

It is possible to change the semantics. For example, a generalized-function
algebra may retain microscopic regularization data rather than identify H^2
and H as elements, or one may choose renormalization rules. Proposition 1
does not rule out such different theories. They do not preserve all of the
ordinary identities and finite-real-expectation semantics requested here.

## 3. The obstruction occurs in a mean-field network kernel

Let eta be a nonnegative C-infinity function supported on [-1,1] with integral
one. Define eta_epsilon(t)=epsilon^(-1) eta(t/epsilon), and let
H_epsilon=H*eta_epsilon. Then 0 <= H_epsilon <= 1 and
H_epsilon'=eta_epsilon.

Consider the scalar-input, one-hidden-layer mean-field network at input one,

\[
 f_{n,\varepsilon}
   =\frac1n\sum_{i=1}^n a_i H_\varepsilon(w_i),
 \qquad (a_i,w_i)\ \text{iid }N(0,I_2).
\]

Both trainable vector blocks have the usual mobility n. Its metric tangent
kernel is the admitted normalized gradient contraction

\[
\begin{aligned}
 K_{n,\varepsilon}
 &=n\|\nabla_w f_{n,\varepsilon}\|_2^2
   +n\|\nabla_a f_{n,\varepsilon}\|_2^2\\
 &=\frac1n\sum_{i=1}^n
       \left(a_i^2\eta_\varepsilon(w_i)^2
                         +H_\varepsilon(w_i)^2\right).
\end{aligned}                                                    \tag{3}
\]

Let rho be the standard normal density. Independence and a change of variable
give, for every width n,

\[
\begin{aligned}
 \mathbb E K_{n,\varepsilon}
 &=\frac1\varepsilon\int_{\mathbb R}\eta(u)^2\rho(\varepsilon u)\,du
        +\mathbb E H_\varepsilon(G)^2\\
 &\sim\frac{\rho(0)}{\varepsilon}\int_{\mathbb R}\eta(u)^2\,du
       \ \longrightarrow+\infty.                              \tag{4}
\end{aligned}
\]

The final bounded term is at most one. Dominated convergence on [-1,1]
proves the asymptotic equivalence, and the coefficient is strictly positive.
For fixed epsilon, the ordinary law of large numbers identifies the width
limit with the displayed expectation. If epsilon=epsilon_n tends to zero
jointly with width, the expectation still diverges by the exact identity (4).
Thus no choice of the relative width and smoothing limits produces the
requested finite expectation for this observable.

For the exact step network, all w_i are nonzero almost surely. Its classical
hidden-weight gradient at initialization is zero, and its classical kernel
is n^(-1) sum_i H(w_i)^2, with expectation 1/2. This is consistent: the
classical derivative and a distributional smoothing limit are different
objects. Assigning the classical value to (4) would change the question.

Even the first gradient-flow loss derivative exposes the issue. For the
loss L=(f-y)^2, y != 0 fixed, the same mobility gives

\[
 \frac{dL}{dt}\bigg|_{t=0}=-4(f_{n,\varepsilon}-y)^2K_{n,\varepsilon}.
                                                               \tag{5}
\]

At fixed epsilon the iid summands have every moment, f tends to zero, and
K tends in every finite L^p to k_epsilon=E K. For completeness, uniform
moments follow by Jensen for each sample average, and convergence in every
finite L^p follows from the law of large numbers and those higher moments.
Consequently the expectation in (5) tends to -4y^2 k_epsilon, which diverges
to negative infinity as epsilon decreases to zero. This is a core training
jet, not an arbitrary externally manufactured distribution.

## 4. Failure at any prescribed finite derivative order

The phenomenon is not specific to a jump in the activation itself.
Fix r >= 1 and a real breakpoint a. Choose chi in C_c^infinity equal to one
on a neighborhood of a, and set

\[
 \phi_r(x)=\chi(x)\frac{(x-a)_+^{r-1}}{(r-1)!},
                                                               \tag{6}
\]

where the case r=1 means chi(x)H(x-a). For r >= 2 this activation is globally
Lipschitz; for r >= 3 it is C^(r-2). It is C-infinity off the single
breakpoint, and every ordinary branch derivative is bounded.
Distributional differentiation gives

\[
 D^r\phi_r=\delta_a+g_r,\qquad g_r\in C_c^\infty(\mathbb R).
                                                               \tag{7}
\]

Indeed, the rth derivative of the truncated power is delta_a.
In the Leibniz expansion all derivatives of chi are supported away from a,
where the truncated power is smooth. Those remaining terms form g_r;
chi delta_a=delta_a because chi=1 near a.

Let phi_(r,epsilon)=phi_r*eta_epsilon. Then

\[
 \mathbb E\!\left[\bigl(\phi_{r,\varepsilon}^{(r)}(G)\bigr)^2\right]
   =\frac{\rho(a)}{\varepsilon}\int\eta(u)^2\,du+O(1)
   \longrightarrow+\infty.                                    \tag{8}
\]

To prove this, use (7) to expand the square of
eta_epsilon(G-a)+(g_r*eta_epsilon)(G). The square of the first term has the
asymptotic in (8), with bounded error because rho is Lipschitz near a.
The second factor is uniformly bounded, so the cross term is bounded by
2||g_r||_infinity ||rho||_infinity, and its own square is bounded as well.

The corresponding MFP observable is simply

\[
 \frac1n\sum_{i=1}^n
       \bigl(\phi_{r,\varepsilon}^{(r)}(w_i)\bigr)^2.
                                                               \tag{9}
\]

It uses one Gaussian vector, one finite derivative, one coordinate product,
and one normalized average. Equivalently, it is the normalized squared norm
of the rth derivative of the feature vector phi_(r,epsilon)(w+t 1) at t=0.
Its expectation equals (8) at every n. Hence restricting the first
discontinuity to any desired higher derivative order does not produce an
unrestricted finite-order derivative algebra.

## 5. A whole-observable weak derivative remains meaningful

There is an important positive distinction. If an entire value observable
F:R^d -> R is locally integrable with polynomial growth, it defines a
tempered distribution. Every multi-index alpha has a well-defined weak
derivative, and for a nondegenerate Gaussian density rho,

\[
 \langle D^\alpha F,\rho\rangle
   =(-1)^{|\alpha|}\int_{\mathbb R^d}F(x)\,
                              \partial^\alpha\rho(x)\,dx.      \tag{10}
\]

This is finite because each derivative of a Gaussian density is that density
times a polynomial. Formula (10) is the definition of weak differentiation
extended to Schwartz tests; the extension is justified by polynomial growth.
Thus one may first form the ordinary product FG, then weakly differentiate
the whole observable. One may not infer that (DF)(DG) is defined, or expand
D(FG) into separately undefined products without a product theorem.

For example, H^2=H implies D(H^2)=delta_0. One mollification identity
2H_epsilon H_epsilon' -> delta_0 is valid. But its factors do not furnish an
associative product satisfying every ordinary identity: differentiation of
H_epsilon^3 yields 3H_epsilon^2 H_epsilon' -> delta_0 instead.
The approximations retain information that their separate distributional
limits discard.

At a fixed finite width, (10) can evaluate suitable weak derivatives with
respect to Gaussian weight coordinates. It does not give a width-uniform
Gaussian DAG or identify parameter-flow derivatives, whose definitions
already contain products of derivatives. Those require additional theorems.

## 6. What a sound compiler extension must distinguish

The mathematically coherent types are:

1. Ordinary values: measurable activation values, ordinary sums/products,
   and compositions when the resulting function is locally integrable.
2. Classical jets: ordinary finite-network derivatives at specified base
   points where those derivatives exist. Breakpoint avoidance and the
   required width-limit stability have to be proved for the declared program.
3. Distributional jets: weak derivatives of ordinary values, supporting
   linear combinations, further weak differentiation, and multiplication by
   sufficiently smooth functions. Tensor products at separate variables and
   pullbacks/products with a proved transversality condition are additional
   safe rules.
4. Gaussian pairings: evaluation of the distribution against a smooth density
   on its actual support, with the growth bounds needed at infinity.

The accompanying distribution route proves an explicit Gaussian evaluation
theorem, including all finite parameter jets, for general polynomial-growth
activation atoms at jointly nondegenerate affine Gaussian arguments. It
also records sufficient affine transversality certificates. The classical
route gives independent counterexamples to dropping all breakpoint and
scalar-feedback stability requirements.

A Dirac distribution is never inserted as an ordinary random coordinate.
Its Gaussian pairing is a scalar. Squaring that scalar is a valid operation;
it is not the pairing of the square of the distribution.

There are therefore two distinct conclusions:

- A broad general-purpose distributional Gaussian calculus is possible,
  with explicit types, boundary terms, and certificates for singular products.
- The full unchanged MFP derivative/product language cannot be extended to
  every finite-jump activation with the same finite expectations and
  deterministic width-limit guarantees. Propositions (1)--(9) disprove that
  claim, rather than leave it as a proof obligation.

The new positive theorem is about population Gaussian pairings. Identification
with a particular finite-network width limit, and uniform integrability for
that limit, must be proved separately for its declared observable class.
The maintained smooth master theorem is unchanged.
