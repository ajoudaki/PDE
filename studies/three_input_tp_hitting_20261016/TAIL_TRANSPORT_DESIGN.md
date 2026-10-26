# Constructive tail transport for the full population response geometry

Status: scoped theoretical design; no new trajectory, implementation change,
or numerical accuracy result. The algebra below has been checked by its author,
but has not received an independent review. This file is not promoted material.

The concrete advance is an explicit Gaussian proposal covering every response
direction of a prescribed circuit degree. Its density, sampling procedure and
coverage constant are known without the true Gram matrix. An anisotropic
version uses a convex optimization of the circuit's weighted degrees, without
polynomial expansion. A fitted mixture can then concentrate samples near the
actual response modes while retaining that defensive component. This removes
the unknown-proposal oracle from the earlier conditional leverage statement.
It does not establish that the worst-case coverage constant is affordable for
50--100 Euler steps. The proposed implementation must report inconclusive
coverage when that constant or a stronger certificate is unaffordable.

## Scope and exact objects

There are three nonparallel, non-antiparallel unit-circle inputs
\(x_a=(\cos\theta_a,\sin\theta_a)\), labels \(y_a\), input Gram
\(C_{ab}=x_a^\top x_b\), and simultaneous Euler coefficient \(\tau=2h/3\).
Both hidden activations are \(\phi(z)=z^2/\sqrt3\), with the canonical
Gaussian initialization, zero readout, and mobilities \((n,1,n)\). Width has
already been sent to infinity at each finite number \(K\) of Euler updates.
The target remains the two population laws in `GEOMETRY_FAST_RESULT.md`.

On the lower and upper population spaces the physical fields are

\[
H_a^{(\ell),t}=(Z_a^{(\ell),t})^2/\sqrt3,\qquad
\Delta_a^{(2),t}=2w_tZ_a^{(2),t}/\sqrt3,\qquad
\Delta_a^{(1),t}=2Z_a^{(1),t}B_a^t/\sqrt3.
\]

Predictions, residuals and loss are
\(f_{a,t}=\mathbb E_2[w_tH_a^{(2),t}]\),
\(r_{a,t}=f_{a,t}-y_a\), and
\(\mathcal L_t=\sum_a r_{a,t}^2/3\). A lower population coordinate
contains two initial standard Gaussians and the independent reverse-source
coordinates; an upper coordinate contains independent forward-source
coordinates. Their dimensions are at most \(2+3K\) and \(3\max(1,K)\).
These are Gaussian integration dimensions, not neural widths.

Initially \(Z_a^{(1),0}=x_a^\top Z_{\rm root}\) for
\(Z_{\rm root}\sim N(0,I_2)\), \(w_0=0\), and all backward responses
vanish. The initial upper source has covariance
\(S_{ab}=(1+2C_{ab}^2)/3\). A numerical builder that obtains its factor
from the lower positive rule approximates this covariance; it must check
against \(S\) and must not silently replace only that factor while retaining
a different producer metric.

For one population, let \(F(z)\in\mathbb R^p\) collect the constant,
every requested physical field through the current horizon, and the independent
source coordinates. The exact geometry of these *fixed functions* is

\[
z\sim N(0,I_d),\qquad G=\mathbb E[F(z)F(z)^\top].
\tag{1}
\]

The construction also puts the numerical producer basis functions into the
proposal-design vector. This exposes a small producer innovation as its own
response, even when its contribution to an unscaled physical norm is tiny.
The reported physical geometry need not include these extra proposal fields.
All these functions are polynomials once the finite scalar coefficient tape
is frozen. Their degrees can be large, but their circuits are not expanded.

## 1. A concrete defensive Gaussian with no unknown Gram

Let the total degree of every component of \(F\) be at most \(D\), and let
\(r=\operatorname{rank}G>0\). Write \(\gamma_d\) for the standard Gaussian
density and define only for analysis

\[
\ell(z)=F(z)^\top G^\dagger F(z).
\]

For \(0<\rho<1\), the completely explicit density

\[
q_\rho=N\!\left(0,\frac{1+\rho}{1-\rho}I_d\right)
\]

satisfies

\[
\frac{\gamma_d(z)\ell(z)}{q_\rho(z)}
\le B(D,d;\rho):=\rho^{-D}(1-\rho)^{-d}
\quad\text{for every }z.
\tag{2}
\]

For \(D>0\), minimizing this displayed bound gives

\[
\rho=\frac{D}{D+d},\qquad
\operatorname{Cov}(q_\rho)=\left(1+\frac{2D}{d}\right)I_d,
\qquad
B=\frac{(D+d)^{D+d}}{D^D d^d}.
\tag{3}
\]

For constant functions \(D=0\), use \(q=\gamma_d\) and \(B=1\).
For fixed \(d\), the bound in (3) grows as \((eD/d)^d\) when
\(D\to\infty\). It is not a dimension-independent or horizon-independent
bound. In the present problem, both degree and dimension can grow with the
horizon, so this guarantee may be computationally prohibitive.

### Self-contained proof and anisotropic extension

For positive numbers \(t_j\), suppose every monomial \(z^\alpha\) present
in the components of \(F\) satisfies
\(\sum_j t_j\alpha_j\le L(t)\). Put \(\rho_j=e^{-t_j}\) and use the
product Gaussian

\[
q_t(z)=\prod_{j=1}^d N\!\left(0,\frac{1+\rho_j}{1-\rho_j}\right)(z_j).
\]

Then

\[
\frac{\gamma_d(z)\ell(z)}{q_t(z)}
\le B(t):=e^{L(t)}\prod_j(1-e^{-t_j})^{-1}.
\tag{4}
\]

Here is a derivation including the polynomial bound used in this statement.
Let \(h_\alpha\) be the orthonormal Gaussian Hermite polynomials. Their
orthogonality follows by comparing coefficients in

\[
\mathbb E\!\left[e^{u^\top Z-\|u\|^2/2}
e^{v^\top Z-\|v\|^2/2}\right]=e^{u^\top v}.
\]

Replacing a monomial by Hermite polynomials only lowers its coordinatewise
degrees, so the same weighted degree bound holds in that expansion. With
\(s_j=\sqrt{\rho_j}\), define Gaussian smoothing by

\[
(T_s p)(z)=\mathbb E_Y\,p(s\odot z+\sqrt{1-s^2}\odot Y).
\]

The same exponential generating function gives
\(T_s h_\alpha=(\prod_j s_j^{\alpha_j})h_\alpha\). Thus, for any
polynomial \(p\) with the prescribed weighted degree, its polynomial inverse
\(v=T_s^{-1}p\) obeys
\(\|v\|_{L^2(\gamma_d)}^2\le e^{L(t)}\|p\|_{L^2(\gamma_d)}^2\).
The smoothing kernel relative to \(\gamma_d(y)\,dy\) is

\[
k_s(z,y)=\prod_j(1-s_j^2)^{-1/2}
\exp\!\left[-\sum_j\frac{(y_j-s_jz_j)^2}{2(1-s_j^2)}
                 +\frac{\|y\|^2}{2}\right].
\]

Completing the square separately in each \(y_j\) gives

\[
\int k_s(z,y)^2\gamma_d(y)\,dy
=\prod_j(1-\rho_j^2)^{-1/2}
 \exp\!\left[\sum_j\frac{\rho_jz_j^2}{1+\rho_j}\right].
\]

Applying Cauchy--Schwarz to \(p(z)=\int k_s(z,y)v(y)\gamma_d(y)\,dy\)
therefore bounds \(|p(z)|^2/\|p\|_2^2\) by \(e^{L(t)}\) times this
last expression. The supremum of that quotient over nonzero
\(p\in\operatorname{span}\{F_i\}\) is exactly \(\ell(z)\): in an
orthonormal basis \(e_1,\ldots,e_r\) of this span the quotient's supremum
is \(\sum_i e_i(z)^2\). Dividing the resulting bound by

\[
\frac{q_t(z)}{\gamma_d(z)}
=\prod_j\sqrt{\frac{1-\rho_j}{1+\rho_j}}
 \exp\!\left[\sum_j\frac{\rho_jz_j^2}{1+\rho_j}\right]
\]

proves (4). Taking \(t_j=-\log\rho\) and \(L=D(-\log\rho)\)
proves (2). Differentiating \(-D\log\rho-d\log(1-\rho)\) proves (3).
Singular \(G\) is harmless because the supremum is on its function span.

### Obtaining and optimizing the bound from the actual circuit

Evaluate a weighted-degree companion to the response circuit: coordinate
\(z_j\) has value \(t_j\); a nonzero constant has value zero; multiplication
adds values; addition takes their maximum. A zero constant can be eliminated.
Take the maximum over every requested response. Division by a frozen nonzero
scalar, including an innovation norm, does not change degree. This yields a
valid \(L(t)\) without enumerating monomials. Cancellation can make it loose,
but cannot invalidate it. Declared exact aliases should share circuit nodes.

This computed \(L(t)\) is a maximum of finitely many linear functions of
\(t\), with nonnegative coefficients. Consequently

\[
\log B(t)=L(t)-\sum_j\log(1-e^{-t_j})
\tag{5}
\]

is convex. Indeed the second derivative of each negative logarithm is
\(e^{t_j}/(e^{t_j}-1)^2>0\). Function evaluation and a chosen subgradient
can be computed by a forward maximum pass and a reverse accumulation through
the circuit, at a cost linear in its size plus \(d\). Tied maxima permit any
convex combination of their subgradients. Numerical optimization need not be
proved optimal: every returned positive vector \(t\) gives the valid bound
(4), which can be checked independently. Coordinates absent from all responses
can use the uninflated Gaussian and be omitted from (5).

This is a useful distinction from a single maximum degree: late innovations
can receive modest inflation while early coordinates receive much more.
Coordinatewise degree bounds give a simpler, usually looser alternative.
Neither version presupposes where the actual response energy is concentrated.

### One-point norm lower certificate and checkpoint rejection

Let \(P:\mathbb R^d\to\mathbb R\) be any frozen response polynomial of total
degree at most \(D\). The smoothing proof above, applied directly to \(P\),
gives for every point \(z\) and every \(0<\rho<1\)

\[
\mathbb E[P(Z)^2]\ge
\frac{|P(z)|^2}{C_{D,d}(\rho,\|z\|^2)},\qquad
C_{D,d}(\rho,R^2)=\rho^{-D}(1-\rho^2)^{-d/2}
\exp\!\left(\frac{\rho R^2}{1+\rho}\right).
\tag{5a}
\]

This is a deterministic certificate from one point evaluation and a degree
bound. It needs no quadrature, pilot Gram, reference trajectory or estimate
of the true norm. Searching adaptively for a large right side is legitimate:
the inequality holds at every point. Failure to find a large lower bound is
inconclusive. For a vector of fields, sum the pointwise lower bounds to bound
the sum of their squared norms; summing bounds from different points for the
same scalar field is not valid, whereas taking their maximum is valid.

For \(D,d>0\), the best \(\rho\) for this particular point is the unique
solution in \((0,1)\) of

\[
\frac{d\rho^2}{1-\rho^2}
+\frac{R^2\rho}{(1+\rho)^2}=D.
\tag{5b}
\]

Indeed differentiating \(\log C_{D,d}\) gives this stationary equation.
Its left side increases strictly from zero to infinity: its derivative is
\(2d\rho/(1-\rho^2)^2+R^2(1-\rho)/(1+\rho)^3>0\).
The logarithm tends to infinity at both endpoints, so this solution is the
unique global minimum. Equivalently it is the root in \((0,1)\) of

\[
(D+d)\rho^3+(D+d-R^2)\rho^2+(R^2-D)\rho-D=0.
\]

Bisection of (5b) is preferable to an unrestricted cubic-root routine.
When \(R=0\), \(\rho=\sqrt{D/(D+d)}\) is exact. For general \(R\),
the optimum is no larger than that value. Any trial \(\rho\in(0,1)\)
still gives a valid certificate, so imperfect optimization only weakens it.

For very large \(D\), avoid subtracting nearly equal numbers or allowing
\(\rho\) to round to one. In the variable \(v=-\log\rho>0\), evaluate

\[
\log C_{D,d}
=Dv-\frac d2\log[-\operatorname{expm1}(-2v)]
 +\frac{R^2e^{-v}}{1+e^{-v}}.
\tag{5c}
\]

Its unique minimizing point solves
\(d/\operatorname{expm1}(2v)+R^2e^{-v}/(1+e^{-v})^2=D\).
The left side is strictly decreasing. Start a lower bracket at
\(v_0=\tfrac12\log(1+d/D)\), evaluated using `log1p`; double the upper
endpoint until that left side is at most \(D\), then bisect. The starting
point already solves the problem when \(R=0\). A finite grid of positive
\(v\) values is also safe. For \(D=0\), the polynomial is constant and
its squared norm is exactly its squared point value. If \(d=0\), the same
constant-function conclusion applies regardless of a loose recorded degree.

An outward-rounded point evaluation \(P(z)\in[a,b]\) gives a certified
numerator \(L_P^2\), where \(L_P=0\) if \(0\in[a,b]\) and
\(L_P=\min(|a|,|b|)\) otherwise. Use an upper enclosure for \(\log C\)
and a lower enclosure for \(2\log L_P-\log C\); exponentiating downward
gives the norm lower bound. An upper enclosure for \(\|z\|^2\) is safe
because \(C\) increases with that argument. Merely evaluating a nominal
floating-point polynomial without controlling its cancellation is not this
certificate. The frozen coefficients must be interpreted either as exact
saved numbers or as enclosing intervals; the claimed norm pertains to the
corresponding frozen polynomial, not automatically to the exact population
trajectory.

For the lower fields, let \(D_t=3^{t-1}\) for \(t\ge1\), and set
\(D_0=1\). Their total-degree bounds are

\[
\deg Z_a^{(1),t}\le D_t,\qquad
\deg H_a^{(1),t},\ \deg B_a^t\le2D_t,\qquad
\deg\Delta_a^{(1),t}\le3D_t.
\tag{5d}
\]

To check this induction, \(Z^{(1),1}=Z^{(1),0}\) is linear because the
initial backward response is zero. Each feature is its preactivation squared;
each forward producer basis function is a fixed linear combination of current
and older features. The formula for \(B^t\) in (7) is a linear Gaussian
source plus fixed linear combinations of these basis functions and older
features, hence has degree at most \(2D_t\). Multiplication by \(Z^{(1),t}\)
gives degree at most \(3D_t\) for \(\Delta^{(1),t}\), and the next Euler
update gives the same bound for \(Z^{(1),t+1}\). Frozen nonzero scalar
normalizations do not change degree. At time zero the backward fields vanish.

Use the dimension of the Gaussian coordinates on which the polynomial
actually depends. If \(r^\Delta_t\) is the reverse-source rank after time
\(t\), the full lower dimension at that checkpoint is
\(2+r^\Delta_t\). The fields \(Z^{(1),t}\) and \(H^{(1),t}\) only use
\(2+r^\Delta_{t-1}\) coordinates for \(t\ge1\). Evaluating a genuinely
active coordinate at zero does not by itself authorize dropping that
coordinate from \(d\).

There is a useful rigorous exception for the *newest* reverse block. Let
\(X\) contain the two roots and the reverse coordinates through \(t-1\),
and let \(Y\) contain the new independent standard Gaussians at time \(t\).
For each sample \(a\), write \(c_{a,t}\) for the new rows of the saved
reverse factor in column \(a\). Equation (7) gives exactly

\[
B_a^t(X,Y)=B_a^t(X,0)+c_{a,t}^\top Y.
\]

Everything else in this equation is independent of \(Y\), including
\(Z_a^{(1),t}\). Gaussian centering and independence therefore give

\[
\begin{aligned}
\|B_a^t\|_2^2
 &=\|B_a^t(\cdot,0)\|_2^2+\|c_{a,t}\|^2,\\
\|\Delta_a^{(1),t}\|_2^2
 &=\|\Delta_a^{(1),t}(\cdot,0)\|_2^2
   +\frac43\|c_{a,t}\|^2\|Z_a^{(1),t}\|_2^2.
\end{aligned}
\tag{5e}
\]

For a frozen binary64 recipe the second line uses the square of its separately
saved multiplier `float(2 / float(sqrt(3)))`, rather than replacing that square
by the exact mathematical constant \(4/3\). Formula (5e) as displayed uses
the exact algebraic activation convention. The implemented point certificate
does not need this optional variance refinement.

Thus zero-new-source point evaluation can use the older dimension
\(d=2+r^\Delta_{t-1}\) in (5a), with the full degree bounds (5d), and
the displayed nonnegative variance terms improve the resulting norm lower
bounds. For the second line, a separate certified lower bound for
\(\|Z_a^{(1),t}\|_2^2\) suffices. The argument works because the newest
block is affine; an arbitrary zero slice of a nonlinear active block does
not satisfy this norm inequality.

The coefficient \(4/3\) in (5e) uses the exact activation convention.
For the saved binary64 circuit, let
\(c_{\rm fp}=\operatorname{float}(2/\operatorname{float}(\sqrt3))\) denote
the coefficient actually stored by the replay. Its defining relation is
\(\Delta_a^{(1),t}=c_{\rm fp}Z_a^{(1),t}B_a^t\), so the variance coefficient
in the second line of (5e) must be \(c_{\rm fp}^2\), interpreted in the same
exact-saved-number or outward-interval convention as the rest of the frozen
circuit. This refinement is separate from the plain point certificate (5a).

Finally, a lower norm certificate can *reject* a falsely small diagonal
without approximating the true norm. Suppose \(G_{ii}=\|P\|_2^2\ge L\),
and the reported nonnegative diagonal has upper bound \(\widehat g_i^+<L\).
Then

\[
\frac{|G_{ii}-\widehat g_i|}{1+G_{ii}}
\ge\frac{L-\widehat g_i^+}{1+L}.
\tag{5f}
\]

The function \((g-\widehat g_i^+)/(1+g)\) is increasing for
\(g\ge\widehat g_i^+\), proving (5f). If its right side exceeds the
allowed normalized diagonal error, the frozen quadrature is disproved even
if independent central rules agree. A small lower certificate supplies no
upper error bound and cannot validate the quadrature or the trajectory.

## 2. An exact replay interface is the first implementation step

The existing `ProducerQR.Q` stores weighted node values of basis functions.
Those arrays alone cannot evaluate the basis at new Gaussian points. A frozen
tape must additionally serialize each new basis direction as

\[
e_j(z)=\frac{U_j(z)-\sum_{i<j}c_{ij}e_i(z)}{\nu_j},
\qquad \nu_j>0,
\tag{6}
\]

where \(U_j\) is the producer that created that direction, \(c_{ij}\) are
its saved projection coefficients, and \(\nu_j\) is its saved innovation
norm. Zero fields and proved aliases create no new basis direction. The
projection coefficients must include both reorthogonalization corrections
already computed by `ProducerQR.append`. Save the producer label explicitly;
do not infer it later from a numerically determined rank threshold.

A minimal tape contains the model parameters, Gaussian-coordinate ordering,
residuals, both source coefficient factors, every formula (6), forward and
reverse Stein coefficient matrices, and learned-matrix history contractions.
In the notation of the source, the frozen pointwise equations are

\[
\begin{aligned}
G_{a,t}(z)&=\sum_j R^H_{a,t;j}\xi_j^H,\qquad
T_{a,t}(z)=\sum_jR^\Delta_{a,t;j}\xi_j^\Delta,\\
Z_a^{(2),t}&=G_{a,t}+\sum_j e_j^\Delta S^H_{j;a,t}
 -\tau\sum_{s=1}^{t-1}\sum_b
 r_{b,s}\Delta_b^{(2),s}K^H_{b,s;a,t},\\
B_a^t&=T_{a,t}+\sum_j e_j^H S^\Delta_{j;a,t}
 -\tau\sum_{s=1}^{t-1}\sum_b
 r_{b,s}H_b^{(1),s}K^\Delta_{b,s;a,t},\\
w_{t+1}&=w_t-\tau\sum_b r_{b,t}H_b^{(2),t},\\
Z_a^{(1),t+1}&=Z_a^{(1),t}
 -\tau\sum_b C_{ab}r_{b,t}\Delta_b^{(1),t}.
\end{aligned}
\tag{7}
\]

Here \(R^H\) and \(R^\Delta\) are the saved producer coefficients in their
respective bases; the saved scalars have the defining Gaussian expectations

\[
\begin{aligned}
S^H_{j;a,t}&=\mathbb E_1[\xi_j^\Delta H_a^{(1),t}],&
K^H_{b,s;a,t}&=\mathbb E_1[H_b^{(1),s}H_a^{(1),t}],\\
S^\Delta_{j;a,t}&=\mathbb E_2[\xi_j^H\Delta_a^{(2),t}],&
K^\Delta_{b,s;a,t}&=\mathbb E_2[\Delta_b^{(2),s}\Delta_a^{(2),t}].
\end{aligned}
\]

In a numerical tape those expectations have the builder's numerical values.
They are held fixed during arbitrary-point evaluation. Formula (6), together
with (7) and the physical-field definitions above, evaluates all historical
responses at new points without any further integration. A lower evaluator
needs only lower Gaussian coordinates; its dependence on the upper population
is entirely through the saved scalars, and conversely for the upper evaluator.

The corresponding interface should be explicit:

```text
build(model, positive_lower_rule, positive_upper_rule, K) -> tape, candidate
evaluate(tape, population, nodes, fields, derivatives=False) -> field_values
degree_profile(tape, population, positive_t) -> L, subgradient
fit_proposal(tape, population, pilot_budget) -> normalized_density
validate_frozen(tape, independent_rules, certificate_budget) -> certificate
rebuild(model, new_positive_rules, K) -> new_tape, new_candidate
```

`evaluate` differentiates only the pointwise polynomial circuit when a proposal
optimizer requests gradients. It does not propagate formal named-source
derivative histories. A tape-roundtrip fixture must reproduce every original
stored physical field, basis field and source factor at the original nodes;
a source coefficient saved only in an output summary is insufficient.

`build` and `rebuild` recompute residuals and all scalar coefficients causally
from the specified initialization. `evaluate` never recomputes them. Mixing
these operations would silently turn validation into a different trajectory.
Proposal learning may use an earlier approximate replay through the intended
horizon, but never an exact future response or reference trajectory.

## 3. Practical mixture learning on a frozen tape

Use one strictly positive rule per population during each complete builder
replay. For proposal learning choose fixed scales \(s_i>0\) from that
replay, for example \(s_i^2=1+\widehat G_{ii}\) for physical fields, and use
scale one for the numerical producer basis directions and source coordinates.
The finite, directly evaluable energy is

\[
E(z)=1+\sum_i\beta_i\bigl(F_i(z)/s_i\bigr)^2,\qquad \beta_i>0.
\tag{8}
\]

Record the positive weights \(\beta_i\); separate equal budgets for physical
fields, source coordinates and producer innovations prevent a long history
group from automatically overwhelming a short group. Formula (8) is a
proposal objective, not a claim that pilot diagonals approximate the true Gram
or its inverse. A diagonal scale avoids making an ill-conditioned pilot inverse
the prerequisite for finding an unseen direction.

Optimize \(\Psi(z)=\log E(z)-\|z\|^2/2\). Its first derivative is

\[
\nabla\Psi(z)=\frac{2}{E(z)}
\sum_i\frac{\beta_iF_i(z)\nabla F_i(z)}{s_i^2}-z.
\]

Gradients and Hessian-vector products come from the replay circuit. Search
starts should include the ordinary Gaussian, the degree-designed Gaussian
(4), existing mode centers, and coordinate or block excursions at scales
suggested by the degree companion. Every search has a fixed evaluation budget.
The search is a practical discovery procedure, not a completeness proof.

For each discovered isolated maximum \(\mu_c\), use the positive part of
\(-\nabla^2\Psi(\mu_c)\) to choose a Gaussian covariance \(\Sigma_c\).
Eigenvalue floors, ceilings and a broadening factor are proposal parameters;
they change no response equation. If full Hessians are costly, use a low-rank
active subspace and retain an ordinary Gaussian on its orthogonal complement.
For nonisolated maxima, a cluster covariance is a proposal choice with the
same status. Any nonsingular Gaussian covariance defines a normalized density
and gives exact importance weights, regardless of quality of the local fit.

The frozen mixture is

\[
q(z)=\eta_0\gamma_d(z)+\eta q_t(z)
       +\sum_c\pi_cN(\mu_c,\Sigma_c)(z),
\quad \eta>0,\quad \eta_0\ge0,\quad
\eta_0+\eta+\sum_c\pi_c=1.
\tag{9}
\]

The ordinary component resolves the central and low-degree mass; the defensive
component gives known global coverage; fitted components resolve discovered
response modes. All mixture weights and densities are explicit. Use log-sum-exp
for the density and scaled or signed-log arithmetic for extreme circuit
values. The minimum precision is determined by cancellation and innovation
resolution, not only overflow. A stable logarithm cannot repair a cancellation
that already lost significant digits.

For independent draws \(z_j\sim q\), use raw positive weights
\(\omega_j=\gamma_d(z_j)/(Nq(z_j))\). Use these same weights for physical
Grams, producer QR, and source-coordinate pairings in a builder pass. Do not
standardize coordinates or calibrate weights inside a pass claimed to satisfy
the iid importance theorem below. Such transformations can be useful pilot
rules, but require their own numerical-error argument.

When the proposal changes, rebuild the entire horizon with its new frozen
positive rules. Do not keep old scalar Gram rows while reweighting new rows.
The old tape remains the proposal-training object, and the rebuilt tape is a
new candidate. This is causal numerical iteration from initialization, not
access to future population truth.

## 4. Certificates that do not confuse repeatability with coverage

### A universal relative-geometry certificate

Condition on a fixed tape and a fixed learned mixture (9), then draw a fresh
independent validation batch. By (4),

\[
\frac{\gamma_d(z)\ell(z)}{q(z)}\le M:=B(t)/\eta.
\]

The positive Gram estimator \(\widehat G=N^{-1}\sum_j
\gamma_d(z_j)F(z_j)F(z_j)^\top/q(z_j)\) obeys

\[
\mathbb E\left\|G^{\dagger/2}(\widehat G-G)G^{\dagger/2}\right\|_F^2
\le\frac{Mr-r}{N}.
\tag{10}
\]

To verify it, a whitened summand \(X\) is positive, has sole nonzero
eigenvalue \(\gamma_d\ell/q\le M\), and has mean the rank-\(r\)
identity projector. Hence \(\mathbb E\operatorname{tr}X^2\le Mr\).
Subtracting the squared mean norm \(r\) and averaging independent centered
summands proves (10). Markov's inequality implies relative spectral error
at most \(\varepsilon\), with failure probability at most \(\delta\), when

\[
N\ge\frac{r(M-1)}{\delta\varepsilon^2}.
\tag{11}
\]

The bound \(r\le p\) avoids needing the true rank to choose the batch size.
All constants in (11) are computable from the circuit and proposal before the
validation samples are observed. This is a usable, although potentially very
expensive, theorem. A smaller batch cannot claim this certificate merely
because its sample variance or observed effective sample size is small.

For a fixed normalized polynomial direction \(u\) in the response span,
suppose a region \(A\) carries \(\int_A u^2\gamma_d\ge\varepsilon\).
Since \(u(z)^2\le\ell(z)\), (2)/(4) gives
\(q(A)\ge\eta\varepsilon/B(t)\). The probability that all \(N\) fresh
samples miss that region is at most
\(\exp[-N\eta\varepsilon/B(t)]\). The region and direction must be fixed
before those samples. This makes precise what a defensive challenge can
guarantee, including when its budget is too small to rule out a hidden tail.

### A tighter circuit-specific certificate, when tractable

The degree guarantee can be replaced by a smaller *proved* bound using the
actual coefficients. For fixed positive scales \(s_i\), set
\(\widetilde F_i=F_i/s_i\). Seek a number \(M_s\) satisfying

\[
\frac{\gamma_d(z)}{q(z)}\sum_i\widetilde F_i(z)^2\le M_s
\quad\text{for every }z.
\tag{12}
\]

This need not be an unknown optimization oracle. A finite, conservative
procedure is to propagate circuit magnitude envelopes
\(|F_i(z)|\le A_i\max(1,\|z\|)^{D_i}\), using sums of bounds and
products of bounds at circuit nodes, with outward-rounded arithmetic. On a
large finite box use interval circuit evaluation and explicit lower bounds
on the mixture density; subdivide any box whose ratio bound is too large.
For a Gaussian component, its minimum density on a box has a computable lower
bound from an upper bound on its Mahalanobis radius. One component already
suffices for a valid positive lower bound on the mixture; summing component
bounds improves it.

The exterior has an analytic bound. Let
\(\Sigma_t=\operatorname{Cov}(q_t)\),
\(\beta_{\min}=\min_j(1-1/(\Sigma_t)_{jj})>0\),
\(D=\max_iD_i\), and \(A^2=\sum_i A_i^2/s_i^2\). Then

\[
\frac{\gamma_d(z)}{q(z)}\sum_i\widetilde F_i(z)^2
\le\frac{A^2\sqrt{\det\Sigma_t}}{\eta}
\max(1,\|z\|)^{2D}e^{-\beta_{\min}\|z\|^2/2}.
\tag{13}
\]

For radii above \(\max(1,\sqrt{2D/\beta_{\min}})\), the radial expression
decreases, so the exterior maximum is its value at the exterior's smallest
radius. If inactive coordinates are present, remove them from this radial
argument or keep a small positive inflation on them. Partitioning a finite
box and bounding its exterior therefore supplies a global (12); it can be
exponentially expensive in dimension and can be very loose because of circuit
cancellation. A budget stop before a useful bound is obtained is inconclusive.
It is not a license to substitute the largest observed importance weight.

If a certified upper bound \(U\) on
\(\operatorname{tr}\mathbb E[\widetilde F\widetilde F^\top]\) is also
available, the same positive-summand argument gives

\[
\mathbb E\|\widehat G_s-G_s\|_F^2\le M_sU/N,
\qquad G_s=\mathbb E[\widetilde F\widetilde F^\top].
\tag{14}
\]

One always has \(U=M_s\) under (12); coefficient envelopes or an independently
certified trace can improve it. Thus (14) gives an absolute scaled-Gram
certificate without knowing the true leverage or true normalization. Diagonal
confidence bounds convert that scaling to the stated
\(\sqrt{(1+G_{ii})(1+G_{jj})}\) criterion. This optional route explains how
mode learning could improve a proved sample bound rather than merely its
observed variance. No evidence here establishes that the global bounding
procedure is affordable for the actual later circuits.

### Independent outer-tail bound and acceptance semantics

For \(R\ge1\), the same circuit envelope gives

\[
\int_{\|z\|>R}\sum_i\widetilde F_i(z)^2\gamma_d(z)\,dz
\le\sum_i\frac{A_i^2}{s_i^2}
\frac{2^{D_i}\Gamma(D_i+d/2,R^2/2)}{\Gamma(d/2)}.
\tag{15}
\]

This follows by integrating the radial chi-square density. The bound controls
the trace, hence operator norm, of the omitted positive Gram contribution.
It is a deterministic bound on the fixed circuit and does not depend on
whether the pilot happened to visit a remote saddle. It may nevertheless be
too large to certify anything. Evaluate it in logarithmic arithmetic and
report the bound even when it fails.

Use three distinct output statuses: `empirical_only`,
`frozen_circuit_certified`, and `trajectory_certified`. The second requires
fresh samples meeting (11), or a verified alternative such as (12)--(14),
plus arithmetic-error control. Repeated scrambles, low-degree moment matches,
separate radial challenges and newly discovered modes are useful diagnostics;
they cannot alone earn the second status. Comparing a frozen tape's saved
coefficients with its independently integrated coefficients tests its local
consistency and can force a rebuild. That test does not earn the third status.

To certify the population trajectory one must additionally propagate local
integration uncertainty through the causal scalar recurrence, including QR
normalizations. A positive lower enclosure for each nonzero innovation norm
is necessary. Interval evaluation in coefficient neighborhoods and Gaussian
integral bounds on coefficient derivatives give one possible propagation
mechanism, but implementing it and showing useful bounds remain open. A tiny
innovation or large coefficient sensitivity can make a locally accurate frozen
tape inadequate. No trajectory error theorem is asserted here.

## 5. Costs, implementation order and decisive remaining question

At fixed depth and \(m=3\), the existing builder and a complete arbitrary-node
replay need \(O(Nm^2K^2)\) arithmetic and
\(O(NmK+m^2K^2)\) memory. The tape's coefficients and circuit have
\(O(m^2K^2)\) storage. For proposal batches, one can evaluate selected fields
or process nodes in chunks; this does not remove the final full-history output
size. Circuit gradient or Hessian-vector evaluation has a constant-factor
automatic-differentiation overhead relative to its chosen scalar objective,
with checkpointing or extra storage counted explicitly.

If a Gaussian mixture has \(C\) components, full-covariance density evaluation
costs \(O(Cd^2)\) per point after factorization. Rank-\(a\) covariance changes
from the identity reduce that to \(O(Cda)\). Mode-search iterations, degree-bound
optimization, replay count, independent validation, global ratio bounding and
precision are extra costs. The degree construction supplies a finite explicit
accuracy bound; its size, not just the cost of sampling its Gaussian, matters.

The implementable order is:

1. Export the immutable scalar/basis tape and implement arbitrary-point
   evaluation. Verify original-node roundtrip, aliases, both reuse terms,
   and finite-difference checks of proposal-objective derivatives. No new
   population horizon is needed for this interface test.
2. Implement the maximum/sum degree companion, its subgradient, and the
   explicit product Gaussian in (4). Test (2) and (4) on prescribed polynomial
   fixtures with analytically known norms and on zero/constant cases.
3. Fit a bounded mixture to a frozen early tape, using physical fields,
   coordinates and producer innovations. Keep calibration as a pilot option.
4. Freeze the proposal, rebuild with raw positive weights, and independently
   reintegrate that rebuilt tape. Report statistical and tail certificates
   separately from comparison to existing early references.
5. Extend the horizon only after the previous stage's full geometry and
   innovation gates pass. A cost estimate that makes coverage unaffordable
   terminates the validated prefix and records the remaining uncertainty.

The decisive scientific question is now concrete: does the actual circuit
admit a small fitted mixture and a tractable certificate substantially sharper
than the universal weighted-degree bound? A positive answer would support an
efficient integration method. A negative answer for this witness would leave
the exact Stein representation intact. Merely matching Gaussian means,
covariances or the first few Hermite moments cannot decide that question.

## Provenance and boundaries

The scientific inputs were read completely and were limited to the following
five files in this study. No sibling design, other study, archived book, new
trajectory, source-data array or external scientific source was consulted.
Required canonical-notation, neural-response-memory, rigorous-mathematics and
conjecture-investigation instructions were applied. The assigned output is
only this file; no shared code, README, Git index or commit was changed.

A deterministic, nontrajectory check evaluated the complete one-dimensional
Hermite evaluation kernel \(\sum_{k=0}^D h_k(x)^2\) at 601 equally spaced
points in \([-15,15]\), for
\((D,\rho)=(0,0.3),(1,0.5),(2,2/3),(10,10/11),(100,100/101)\).
All 3,005 pointwise ratios to the right side of (2) were at most one;
the maximum was `0.9539392014169458`. The calculation used
`scipy.special.eval_hermitenorm(k,x)**2 * exp(-gammaln(k+1))`
and the explicit Gaussian-density ratio in the proof. This is a numerical
sanity check of constants, not a proof of the global bound or a trajectory
experiment. The self-contained argument above provides the global bound.

The point-certificate cubic identity was additionally checked with exact
`fractions.Fraction` arithmetic at \(\rho=1/5,2/5,3/5,4/5\), for
\((D,d,R^2)=(1,0,0),(0,1,0),(0,0,1),(3,7,29)\): all 16 identities
passed. These include coefficient-basis checks of the polynomial identity;
they do not test a trajectory or replace the displayed monotonicity proof.

| Input | SHA-256 |
|---|---|
| `GEOMETRY_FAST_RESULT.md` | `4c971ffc13227b794aeed161cd02a86a0e2ef8ef0af66e980032e82249620e28` |
| `GEOMETRY_FAST_ADAPTIVE.md` | `8fb0cd578c473abbc9b70ca8c993aa3dfaf3b27b605824d6b8426885c0f5aa76` |
| `CIRCLE_STEIN_CORE.py` | `c0e19188cb66589da2e4b0444b067419e5c20b192a66fd049ce67cbf5f3f2594` |
| `CIRCLE_STEIN_RULES.py` | `17fd63fa470bcd615828c10266e055cc6d5295d9da7d9509b6516c3bd7d9e045` |
| `STEIN_IMPLEMENTATION_RESULT.md` | `c35f2f0e90a456f8ce487ef21b9ec9b0857e3e56ae8920b41a1202b1848d6afa` |
