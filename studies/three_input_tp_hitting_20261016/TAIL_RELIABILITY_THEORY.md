# Computable Gaussian tail checks for the actual circle response circuits

This scoped theoretical continuation gives two concrete tools. First, a scalar
coefficient calculation per chosen initial Gaussian direction produces rigorous
lower bounds on the actual lower-feature geometry. It can reject a numerical
Gram even when independent central quadratures agree. Second, a fully specified
radial importance distribution gives unconditional finite-sample guarantees for
a frozen response circuit. Its cost bound is computable, but can be enormous.
Neither result establishes efficient, accurate 50–100-step integration.

Scientific inputs read completely were `GEOMETRY_FAST_RESULT.md`,
`GEOMETRY_FAST_ADAPTIVE.md`, `CIRCLE_STEIN_CORE.py`,
`STEIN_IMPLEMENTATION_RESULT.md`, and `EULER_TAIL_OBSTRUCTION.md`. The last
uses orthogonal inputs; its formulas are not imported unchanged into the circle
case. All circle formulas below are derived here. No trajectory experiment,
finite network, other study, or sibling analysis was read or run. This is an
internally derived study artifact, not an independent promotion review.

## 1. Model, coefficients, and the distinction the check must preserve

There are three unit-circle inputs $x_a\in\mathbb R^2$, with

\[
C_{ab}=x_a^\top x_b,\qquad
S_{ab}=\frac{1+2C_{ab}^2}{3},\qquad
\tau=\frac{2h}{3},\qquad \phi(z)=\frac{z^2}{\sqrt3}.
\]

Write $Z_a^{(1),t}$, $H_a^{(1),t}=(Z_a^{(1),t})^2/\sqrt3$,
$Z_a^{(2),t}$, $H_a^{(2),t}=(Z_a^{(2),t})^2/\sqrt3$, and $w_t$
for the population fields. The upper backward response is
$\Delta_a^{(2),t}=2w_tZ_a^{(2),t}/\sqrt3$. The lower one is
$\Delta_a^{(1),t}=2Z_a^{(1),t}B_a^t/\sqrt3$. Predictions and residuals are

\[
f_{a,t}=\mathbb E_2[w_tH_a^{(2),t}],\qquad r_{a,t}=f_{a,t}-y_a.
\]

The simultaneous lower Euler update is

\[
Z_a^{(1),t+1}=Z_a^{(1),t}
-\frac{2\tau}{\sqrt3}\sum_b C_{ab}r_{b,t}Z_b^{(1),t}B_b^t.       \tag{1}
\]

Lower initial coordinates are $X_a=x_a^\top\xi$, where
$\xi\sim N(0,I_2)$. Every lower transpose source $T_{a,t}$ is a
linear function of independent standard Gaussian innovation coordinates,
independent of $\xi$. At each fixed finite horizon all fields are
polynomials in finitely many such Gaussian coordinates. Deterministic scalar
coefficients are held fixed when discussing these polynomials.

There are two different possible targets for a check:

1. The exact population fields, whose scalar expectations are exact.
2. A frozen numerical circuit, whose scalar coefficients, source factors,
   and QR transformations were supplied by a numerical trajectory and are
   now held fixed while its functions are integrated against the true
   Gaussian measure.

A certificate for the second target can expose failure to integrate even the
solver's own frozen functions. It does not certify their agreement with the
first target. In particular, inserting estimated residuals and readout means
into an identity valid only for exact Gaussian expectations does not in
general compute the leading coefficient of the frozen numerical circuit.

## 2. A three-number recursion for the exact population law

Fix a unit vector $v\in\mathbb R^2$, and rotate the initial coordinates so
that $\eta=v^\top\xi\sim N(0,1)$ is independent of the other initial
coordinate and all lower innovations. Put $u_a=x_a^\top v$. For $t\ge1$
define the degree bound and coefficient

\[
d_t=3^{t-1},\qquad
c_{a,t}(v)=[\eta^{d_t}]Z_a^{(1),t}.
\]

The bracket means the coefficient of the indicated power. The degree bound
is on total degree in **all** lower Gaussian coordinates; consequently the
coefficient at power $d_t$ is a deterministic scalar. A zero coefficient is
retained as zero, without asserting that the actual degree is $d_t$.

For $t\ge2$, the exact coefficient recursion is

\[
c_{a,t+1}(v)
=-\frac{4\tau}{3\sqrt3}\mathbb E_2[w_t]
       \sum_b C_{ab}r_{b,t}c_{b,t}(v)^3.                    \tag{2}
\]

This costs $O(3^2)$ scalar operations per step and direction. The degree
has $O(t)$ bits; it is not a polynomial array of length $d_t$.

To prove (2), the exact formal-source representation, equivalently the exact
Stein representation, gives

\[
B_a^t=T_{a,t}+\frac{2}{\sqrt3}\mathbb E_2[w_t]H_a^{(1),t}
                  +\sum_{s<t,b}k_{a,b,s,t}H_b^{(1),s},     \tag{3}
\]

where $k_{a,b,s,t}$ are deterministic coefficients. Indeed, the upper
forward field is its current named source $G_{a,t}$ plus a combination of
earlier upper backward fields, while $w_t$ depends only on earlier named
sources. Thus

\[
\partial_{G_{b,t}}\Delta_a^{(2),t}
  =\frac{2}{\sqrt3}w_t\,\mathbf1_{a=b}.
\]

This derivative is taken before imposing Gaussian source dependencies. Its
contraction with the current lower features gives the second term of (3);
all other source derivatives and learned-matrix terms multiply old features.
The identity does not assume nonsingular source covariance.

At time one, $Z_a^{(1),1}=X_a$. Equation (3) and (1) imply by induction
that its total degree at time $t$ is at most $d_t$. For $t\ge2$, every
old feature in (3) has degree at most $2d_{t-1}<2d_t$, and $T_{a,t}$
has degree at most one. Only the current feature in (3) can contribute at
degree $3d_t$ in (1). Its coefficient is

\[
-\frac{2\tau}{\sqrt3}\sum_b C_{ab}r_{b,t}c_{b,t}
     \frac{2\mathbb E_2[w_t]}{3}c_{b,t}^2,
\]

which is (2). This argument permits arbitrary signs and exact cancellations.

The initialization at time two requires a separate formula, because the
time-zero and time-one features coincide. Define $Y=\sum_a y_a$ and

\[
(Q_0)_{ab}=\frac{1+2S_{ab}^2}{3},\qquad r_1=\tau Q_0y-y.
\]

The initial upper sources have covariance $S$, so
$w_1=\tau\sum_b y_bG_{b,0}^2/\sqrt3$. Differentiating
$\Delta_a^{(2),1}=2w_1G_{a,1}/\sqrt3$ in the distinct formal time-zero
and time-one sources, then restricting to $G_1=G_0$, yields

\[
B_a^1=T_{a,1}
 +\frac{2\tau}{3\sqrt3}
       \left(YX_a^2+2\sum_b y_bS_{ab}X_b^2\right).
\]

Substitution in (1) gives the exact initializer

\[
c_{a,2}(v)= -\frac{4\tau^2}{9}\sum_b C_{ab}r_{b,1}u_b
           \left(Yu_b^2+2\sum_j y_jS_{bj}u_j^2\right).     \tag{4}
\]

The factor $Q_0$ follows from
$\mathbb E[G_{a,0}^2G_{b,0}^2]=1+2S_{ab}^2$, obtained by pairing the
four centered Gaussian factors. Formula (4) reduces to the orthogonal-input
initializer when $C=I$, $u_a=1$, and the other $u_b=0$; that is an
algebraic consistency check, not a substitution of a different input model.

## 3. Hermite lower bounds that survive cancellation

Let $\operatorname{He}_n$ denote the monic probabilists' Hermite polynomial
and $h_n=\operatorname{He}_n/\sqrt{n!}$. For a polynomial $P(\eta,z)$
of total degree at most $n$, with $z$ independent standard Gaussians,
let $a=[\eta^n]P$. Then

\[
\mathbb E[P h_n(\eta)]=a\sqrt{n!},\qquad
\mathbb E[P^2]\ge n!a^2.                                \tag{5}
\]

For completeness, Rodrigues' definition
$\operatorname{He}_n\gamma_1=(-1)^n\gamma_1^{(n)}$, followed by $n$
integrations by parts, gives
$\mathbb E[P\operatorname{He}_n]=\mathbb E[\partial_\eta^nP]=n!a$.
All boundary terms vanish because a Gaussian density and its derivatives
dominate every polynomial. Applying this to $P=\operatorname{He}_n$
gives $\mathbb E[\operatorname{He}_n^2]=n!$. The squared norm of the
orthogonal projection onto the unit vector $h_n$ proves (5).

In particular, for the actual circle law,

\[
\mathbb E_1[(Z_a^{(1),t})^2]\ge d_t!c_{a,t}^2,\qquad
\mathbb E_1[(H_a^{(1),t})^2]
                 \ge L_{a,t}:=\frac{(2d_t)!}{3}c_{a,t}^4. \tag{6}
\]

These bounds do not assume that a leading monomial dominates pointwise.
Lower-order terms may cancel it at ordinary Gaussian nodes without cancelling
its orthogonal Hermite projection. If $s=(c_{1,t}^2,c_{2,t}^2,c_{3,t}^2)^\top$,
the entire current lower-feature Gram satisfies the stronger matrix bound

\[
\mathbb E_1[H^{(1),t}H^{(1),t\top}]
                       \succeq \frac{(2d_t)!}{3}ss^\top.   \tag{7}
\]

To verify (7), subtract the common $h_{2d_t}(\eta)$ projection from
each component. The remaining vector is orthogonal to that Hermite function,
so its Gram is positive semidefinite and cross terms vanish.

Use logarithms to evaluate (6):

\[
\log L_{a,t}=\log\Gamma(2d_t+1)-\log3+4\log|c_{a,t}|.
\]

The factorial being huge does not guarantee that $L_{a,t}$ is huge:
the coefficient can be tiny or zero. In the circle case the sum in (2)
can cancel, even when individual terms do not. Fixed directions are useful
one-sided probes, not a proof that all top homogeneous components are found.
Two orthogonal initial directions give orthogonal positive-degree Hermite
projections, so their individual lower bounds may be added. Bounds from
arbitrary directions may not be added without their projection Gram.

## 4. Compute the bound for the frozen numerical circuit itself

Consider a completed step of `CIRCLE_STEIN_CORE.py` with three new
forward producer directions at time $t\ge2$ (the full new-block case). Denote their
upper-triangular QR block by $R_t\in\mathbb R^{3\times3}$. With row-vector
function notation, its exact frozen algebra is

\[
H^{(1),t\top}=e_{\rm old}^{H\top}R_{\rm old,t}
                               +e_{\rm new}^{H\top}R_t.
\]

Every coefficient here is frozen. Define the stored new-row reverse Stein
block $J_t\in\mathbb R^{3\times3}$ by

\[
(J_t)_{ja}=\widehat{\mathbb E}_2[
                          \xi_{{\rm new},j}^H\Delta_a^{(2),t}].
\]

The hat records its numerical provenance. Let $c_t\in\mathbb R^3$ now
mean the coefficient of $\eta^{d_t}$ in this **frozen** lower circuit,
and set the row vector $p_t=(c_{1,t}^2,c_{2,t}^2,c_{3,t}^2)/\sqrt3$.
Because old basis functions have degree below $2d_t$, the coefficient
row $b_t$ of $\eta^{2d_t}$ in $B^{t\top}$ is exactly

\[
q_tR_t=p_t,\qquad b_t=q_tJ_t.                             \tag{8}
\]

This is a triangular solve, not a covariance inverse. Propagate

\[
c_{a,t+1}=-\frac{2\tau}{\sqrt3}
              \sum_b C_{ab}\widehat r_{b,t}c_{b,t}b_{b,t}.
                                                                    \tag{9}
\]

An implementation interface, with one row-vector triangular solve, is:

```text
coefficient_step(c, R, J, residual, C, tau):
    p = c*c / sqrt(3)             # elementwise; row vector
    solve R.T @ q.T = p.T         # q @ R = p
    b = q @ J
    return -(2*tau/sqrt(3)) * C @ (residual*c*b)

c = inputs @ v                   # coefficient at physical time one
d = 1
for t = 1,...,K-1:
    R = initial_forward_QR_block if t == 1 else new_forward_QR_block[t]
    J = reverse_Stein_rows_for_that_block[t]
    c = coefficient_step(c, R, J, residual[t], C, tau)
    d = 3*d
    feature_norm_lower[a,t+1] = factorial(2*d)*c[a]**4/3
```

The loop must use the entire same-time new QR block, including the
projections onto earlier new columns within that block. Using only its
diagonal discards real coefficients. Unlike the exact mean-readout formula,
this interface permits arbitrary frozen $J$, including quadrature errors.
An exact rational check at degree bounds (3) and (9), with a rational
unit-circle input triple, non-diagonal triangular $R$, arbitrary mixed-sign
$J$, and lower-degree additions, verified twelve coefficient identities:
six direct polynomial extractions for (8)–(9) and six reductions when
$J$ is a scalar multiple of $R$. No population trajectory was evaluated.
The initial symbolic-check attempt lacked an optional algebra package; the
completed check used only exact rational arithmetic from the standard library.

Equations (8)–(9) compute the coefficient of the actual frozen circuit;
they are not another quadrature rule. At initialization, solve the analogous
time-zero QR relation $q_0R_0=(u_1^2,u_2^2,u_3^2)/\sqrt3$, use
$b_1=q_0J_1$ with all initial reverse Stein rows, and apply (9) with
$c_1=u$. This avoids inserting the exact initializer (4) into an
inexact numerical law.

If a future implementation has verified exact rank dependencies, the same
calculation follows its individual QR operations and skips only verified
aliases or zero directions. The displayed three-by-three interface requires
a nonsingular three-column new block. If that condition fails, use the generic
coefficient replay or report this interface as inconclusive. An unresolved
innovation or a zero diagonal is not permission to divide by zero.

For exact Gaussian integration, the newest source block is independent of
$w_t$ and all old sources, so

\[
J_t=\frac{2}{\sqrt3}\mathbb E_2[w_t]R_t.                  \tag{10}
\]

Then (8)–(9) reduce to (2). A general finite quadrature does not obey (10).
This is why applying (2) to arbitrary saved numerical residuals and means can
give the wrong coefficient certificate. The existing `conditional_newest`
option deliberately enforces (10), with its numerical readout mean, on the
new rows; in that particular frozen law the simplified recurrence is valid.
The time-one initializer still requires the correct frozen coefficients.

The additional calculation is $O(K)$ small-matrix arithmetic per direction
after the required scalar blocks have been retained. Their existing storage
is polynomial in $K$; no Gaussian integration points, huge-degree arrays,
or new response-polynomial expansion are needed. Logging these blocks is
necessary for a later replay if they were not saved. Bounds (5)–(7) then
apply to the frozen functions under the true Gaussian law.

The degree bound remains valid when numerical Stein identities fail: lower
$B^t$ is still a frozen scalar linear combination of current and historical
lower features, plus a linear Gaussian transpose source. Scalar QR operations
do not create higher degrees. This argument bounds total degree in all lower
coordinates, not just degree on the line obtained by setting other roots to
zero. Therefore a high power of another Gaussian coordinate cannot invalidate
the Hermite projection calculation.

To avoid immediate coefficient underflow or overflow, store $c=e^\lambda u$
with $\max_a|u_a|=1$. Apply `coefficient_step` to $u$, obtaining $v_+$.
By homogeneity, the unnormalized new coefficient is $e^{3\lambda}v_+$.
If $a_+=\max_a|(v_+)_a|>0$, replace
$u\leftarrow v_+/a_+$ and
$\lambda\leftarrow3\lambda+\log a_+$. Evaluate the lower bound using
$\log|c_a|=\lambda+\log|u_a|$. Exact zero and an interval containing zero
remain distinct cases. This scaling controls range, not cancellation or
precision error in $R,J$ or the signed sums.

For a rigorous floating-point certificate, use outward-rounded intervals for
the scalar coefficients, triangular solves, and logarithmic bounds. A
coefficient interval containing zero supplies only the lower bound zero.
Also bound rounding error when comparing the real-arithmetic frozen circuit
to stored sampled response values: finite-precision QR values are not
automatically identical to a real-arithmetic polynomial replay. Merely
printing many digits, or exponentiating an unchecked log coefficient, is
not such a verification. These are implementable numerical verification
requirements; no verified arithmetic implementation is claimed here.

## 5. A decisive rejection threshold and an actual tail lower bound

Let $F$ be one exact or frozen response, $g=\mathbb E[F^2]$, and let
$L\le g$ be any certified bound from (5). Let $Q\ge0$ be the reported
quadrature value for that same response law. If $L>Q$, then

\[
\frac{|Q-g|}{1+g}\ge\frac{L-Q}{1+L}.                    \tag{11}
\]

Indeed, $g\ge L>Q$, and $(g-Q)/(1+g)$ is increasing in $g$.
Thus the study's diagonal geometry tolerance $\varepsilon<1$ is
definitively violated whenever

\[
L>\frac{Q+\varepsilon}{1-\varepsilon}.                  \tag{12}
\]

With verified error bars use the lower endpoint for $L$ and the upper
endpoint for $Q$. This rejection requires no sampled tail, no asymptotic
monomial dominance, and no unknown tail bound. It rejects integration of
the specified frozen law if that is how $L$ was constructed; it does not
prove exact-population divergence or prediction failure.

A tail-specific statement is also computable. Collect all lower Gaussian
coordinates into $z\in\mathbb R^d$. For a chosen radius $R$, propagate
a rigorous bound $M_R\ge\sup_{\|z\|\le R}|F(z)|$ through the frozen
arithmetic circuit: a linear source row $a^\top z$ is bounded by
$R\|a\|_2$, sums by sums of absolute bounds, and products by products.
Frozen scalar divisions are included using their nonzero denominator bounds.
Then

\[
\mathbb E[F^2\mathbf1_{\|z\|>R}]
\ge\max\{0,L-M_R^2\Pr(\chi_d\le R)\}.                  \tag{13}
\]

Here $\chi_d$ is the Euclidean norm of $d$ independent standard
Gaussians; its probability is the explicit lower incomplete-gamma ratio
$\gamma(d/2,R^2/2)/\Gamma(d/2)$. Formula (13) subtracts an upper
bound on the inside-ball integral from a lower bound on the full integral.
It can be conservative, but every term is supplied by finite circuit
arithmetic and a one-dimensional special function. Taking $R$ to enclose
all quadrature nodes identifies energy outside their support if the right
side is positive. No positivity claim is made when it is zero.

## 6. An unconditional importance rule, with its cost exposed

For fixed circuit functions $F_1,\ldots,F_p$ in $d\ge1$ Gaussian
coordinates, propagate nonnegative constants $A_i$ and integer degrees
$D_i\ge0$ such that

\[
|F_i(z)|\le A_i\max(1,\|z\|)^{D_i}.                    \tag{14}
\]

A scalar constant has degree zero; a linear source row has degree one and
amplitude its Euclidean norm. For a sum use the maximum degree and sum the
absolute amplitude bounds; for a product add degrees and multiply amplitudes.
These rules prove (14) by induction over the circuit, without expanding it.

Choose deterministic scales $s_i>0$, and define the explicit envelope

\[
B(z)=\sum_i\frac{A_i^2}{s_i^2}(1+\|z\|^{2D_i}),\qquad
Z_B=\sum_i\frac{A_i^2}{s_i^2}(1+m_{D_i}),
\quad m_D=2^D\frac{\Gamma(D+d/2)}{\Gamma(d/2)}.           \tag{15}
\]

Since $\max(1,r)^{2D}\le1+r^{2D}$,
$B\ge\sum_i(F_i/s_i)^2$. Radial Gaussian integration proves
$m_D=\mathbb E\|z\|^{2D}$, so the fully normalized density

\[
q(z)=B(z)\gamma_d(z)/Z_B                                \tag{16}
\]

is available without an unknown Gram. If all functions are certified zero,
their Gram is zero and no sampling is needed; otherwise $Z_B>0$.

There is an explicit sampler for (16). Each $i$ contributes a Gaussian
component of unnormalized mass $A_i^2/s_i^2$ and a radial-power component
of mass $A_i^2m_{D_i}/s_i^2$. In the latter, sample an independent uniform
direction on the sphere and radius $\chi_{d+2D_i}$. Its density relative
to the Gaussian is $\|z\|^{2D_i}/m_{D_i}$, as is verified from the
radial density proportional to $r^{d+2D_i-1}e^{-r^2/2}$. Sample the
mixture with the stated normalized probabilities and use its full density
in the weights. No response-energy mode search or unnormalized density
oracle appears here.

Put $U=(F_1/s_1,\ldots,F_p/s_p)^\top$ and $G_U=\mathbb E[UU^\top]$.
For independent draws from (16), the ordinary importance Gram estimator
has a positive semidefinite summand

\[
X=\frac{\gamma_d(z)}{q(z)}UU^\top,\qquad
\mathbb E_q X=G_U,\qquad
\operatorname{tr}X=Z_B\|U\|^2/B\le Z_B.
\]

Because $X$ has rank at most one,
$\operatorname{tr}(X^2)\le Z_B\operatorname{tr}X$. Independence and
expansion of the squared Frobenius norm therefore give

\[
\mathbb E\|\widehat G_U-G_U\|_F^2
\le\frac{Z_B\operatorname{tr}G_U-\|G_U\|_F^2}{N}
\le\frac{Z_B^2}{N}.                                    \tag{17}
\]

Markov's inequality shows that
$N\ge Z_B^2/(\delta\varepsilon^2)$ suffices for entrywise error
$\le\varepsilon$ in the scaled Gram with probability at least
$1-\delta$. If certified diagonal lower bounds are available, take
$s_i=\sqrt{1+L_i}$. The true study normalization has denominator at
least $s_is_j$, so this sufficient sample count controls every requested
normalized entry. The fallback $L_i=0$ is valid, though often expensive.
Coordinates and the constant function can be included among the $F_i$,
as required for the Stein cross geometry.

For one norm $g=\mathbb E[F^2]\ge L>0$, take $s=1$. The same
calculation gives the sharper relative-error guarantee

\[
\frac{\operatorname{Var}(\widehat g)}{g^2}
\le\frac{Z_B/g-1}{N}\le\frac{Z_B/L-1}{N},\qquad
N\ge\frac{Z_B/L-1}{\delta\varepsilon^2}.                \tag{18}
\]

Thus the ratio $Z_B/L$, when finite and useful, is a computable efficiency
certificate for that particular frozen norm integral. When it is enormous,
this method has an explicit unfavorable guarantee; there is no claim of
efficient integration based merely on full support. Neither a broad Gaussian
component nor agreement of repeated samples substitutes for (17) or (18).

At large degree the radial envelope can waste almost all mass on directions
where the response is small, and absolute-value propagation can overestimate
severe cancellations. Consequently this global rule is a rigorous fallback
and a quantified feasibility check, not a demonstrated 100-step solution.
Sampling enormous-degree chi variables, evaluating mixture densities, and
evaluating the circuit require controlled precision; the formulas count
real arithmetic and do not establish favorable bit complexity.

## 7. Actionable conclusion and remaining boundary

The first implementation target is the small QR coefficient calculation
(8)–(9), with the exact-circle initializer and recursion (2)–(4) retained
as algebraic references. Apply the resulting Hermite bound to lower-feature
diagonals using the rejection threshold (12), before accepting agreement of
larger central quadratures. This is inexpensive and can decisively reject an
unreliable frozen trajectory. Passing it means only that this particular
lower bound did not find a contradiction.

For a positive accuracy certificate on frozen functions, the global proposal
(15)–(18) supplies every needed constant and a specified sampler. Whether its
actual cost is acceptable is decided by its computed envelope-to-lower-bound
ratio, not assumed. More efficient response-aware proposals remain possible;
the present bounds do not rule them out.

Finally, independent integration of a frozen law does not control the error
of its accumulated Euler coefficients or source factors. A verified causal
coefficient enclosure or a justified propagation estimate is still required
to certify the exact population trajectory. No bound here supplies that
missing bridge, no unobserved tail is declared absent, and no claim about
loss fitting or all admissible circle geometries is inferred from a large
hidden-feature norm.
