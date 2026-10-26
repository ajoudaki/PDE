# Independent internal audit of the two partial Euler routes

This audit read the complete frozen `POSITIVE_ROUTE.md` and
`GEOMETRY_ROUTE.md`, and only lines 252–936 of the maintained
`docs/02-gaussian-reuse.qmd` as scientific inputs. Required proof and canonical
notation instructions, including the neural-network reference, were applied.
No study history, other route, experiment, external scientific source, or
underlying reference linked from the maintained theorem was inspected. The
maintained theorem is used as established material; this is an audit of its
application and of the supplied arguments, not a new independent proof of
all its referenced foundations. The supervisor subsequently requested the
interpolation corollary proved below. No frozen input was changed.

Input SHA-256 hashes recorded on 2026-10-15:

- `POSITIVE_ROUTE.md`:
  `005517267f344088a83c756bcdc1c094907ed457206a1e30d9cf19f5ca68104b`.
- `GEOMETRY_ROUTE.md`:
  `5f52ab15eb257e49ee90ccafd91ace70c8f9db31d555538bc43d94f7184ca04b`.
- The exact maintained-book excerpt emitted by
  `sed -n '252,936p' docs/02-gaussian-reuse.qmd`:
  `83053b03857a20754de54edfa4ea756643101103df159e7c36af0e7b26ddc4ec`.

The assigned partial results pass, with the population identification supplied
explicitly below. No mathematical defect invalidating the coefficient cone,
lower gain, first-crossing construction, factorial bound, or divergent tangent
gain was found. None of these results proves or disproves the requested common
step-size fitting theorem. This is an internal audit, not a promotion review.

## 1. Normalization and the population bridge

The two routes use the same forward model

\[
z_a^{(1)}=Ax_a,\qquad h_a^{(1)}=\phi(z_a^{(1)}),\qquad
z_a^{(2)}=Wh_a^{(1)},\qquad
f_a=\frac1n w^\top\phi(z_a^{(2)}),\qquad
\phi(s)=\frac{s^2}{\sqrt3},
\]

where \(A\in\mathbb R^{n\times2}\), \(W\in\mathbb R^{n\times n}\),
\(w\in\mathbb R^n\), and \(x_1,x_2\) are unit inputs with inner product
\(c\in[-1+\delta,1-\delta]\), \(0<\delta\le1\). Components of the
input orthogonal to their span can be omitted because they never change or
enter the outputs. The labels are \((y,\sigma y)\), \(y>0\),
\(\sigma\in\{-1,1\}\), the loss is
\(\mathcal L=\tfrac12\sum_a(f_a-y_a)^2\), and the mobility is
\(M=\operatorname{diag}(nI_A,I_W,nI_w)\). Initialization is independent
standard Gaussian entries of \(A\), independent \(N(0,1/n)\) entries of
\(W\), and \(w=0\).

The finite Gaussian program theorem
`thm-mfp-finite-derivative-program` and derivative closure
`prp-mfp-derivative-closure` apply as follows.

1. The two columns of \(A\) are the independent Gaussian vector roots on
   the first neuron type. The identically zero \(w\) is a Gaussian root
   with singular covariance on the second type; such roots are explicitly
   allowed. The named initialized \(W\) maps between these distinct types,
   with the required independent \(N(0,1/n)\) entries.
2. The activation and all operations are polynomial, and hence satisfy all
   smoothness and derivative-growth hypotheses. The input coordinates,
   labels, physical step size \(h\), and number of steps \(T\) are fixed
   before the width limit. The absence of \(1/\sqrt d\) in \(Ax_a\)
   causes no mismatch: this is an allowed fixed linear coordinate map in
   the primitive language. Equivalently, the theorem's neural example can
   use data \(\sqrt d\,x_a\).
3. Each first-layer column and readout update has vector mobility \(n\).
   Each middle-matrix update is a finite sum of normalized rank-one
   terms. Thus a fixed number of simultaneous raw updates compiles exactly.
   Each gradient is the current ambient gradient, before substituting the
   representation of earlier updates; it is not a derivative through the
   training history.
4. Predictions, residuals, readout second moments, feature Gram entries,
   and mobility-weighted gradient contractions are admitted scalar outputs.
   In particular, the theorem gives deterministic limits and convergence
   of expectations, indeed convergence in every finite \(L^p\), for all
   scalar quantities used in both routes. Normalized Frobenius contractions
   of middle-matrix gradients reduce to products of normalized vector
   pairings by the theorem's gradient-contraction identity.
5. Residual feedback is causal scalar feedback in the admitted program.
   The proof explicitly treats such feedback, first for clipped maps and
   then with uniform moment bounds and removal of clipping. This is the
   needed justification for deterministic residual substitution.

For specificity, reflection in the input plane exchanges \(x_1,x_2\).
Combine it on \(A\) with \(w\mapsto\sigma w\). This is an orthogonal
parameter transformation preserving initialization, mobility, and loss;
it maps predictions to \((\sigma f_2,\sigma f_1)\). Raw Euler is
equivariant under it. Determinism of the limit therefore gives
\((f_1,f_2)=(q,\sigma q)\) at every fixed step.

Define the finite-width signed objective

\[
F_\sigma(\theta)=\frac{f_1(\theta)+\sigma f_2(\theta)}2,
\qquad \theta=(A,W,w).
\]

Let \(q_k\) be the deterministic limiting signed output of actual raw
Euler. For a fixed horizon, prescribe the finite deterministic list
\(\eta_k=2h(y-q_k)\), and run the auxiliary finite-width recursion
\(\bar\theta_{k+1}=\bar\theta_k+\eta_k M\nabla F_\sigma(\bar\theta_k)\).
The source-response evaluator of this auxiliary process agrees with that
of actual raw Euler: by induction their preceding limiting states and
scalars agree, so the next actual residual pair is precisely
\((q_k-y,\sigma(q_k-y))\). The next updates therefore agree in the
evaluator. This proves equality of the limiting output and every admitted
state observable, including the moments and gradient gains in the routes.

This argument uses the deterministic *population* residual list, fixed
before each width limit. It does not assert mode alignment in a finite-width
sample and need not introduce width-dependent coefficients defined from
finite-width expected outputs. Thus the two routes' conditional population
identification is discharged at each fixed \((h,T,c,\sigma)\).

## 2. Coefficient positivity and the shorter lower-gain proof

In the orthonormal input coordinates of `GEOMETRY_ROUTE.md`, put
\(x_1=(a,b)\), \(x_2=(a,-b)\), where
\(a=\sqrt{(1+c)/2}>0\) and \(b=\sqrt{(1-c)/2}>0\). Write the
columns of \(A\) as \(p,s\), and define

\[
U_j=\frac1{\sqrt3}\sum_iW_{ji}(a^2p_i^2+b^2s_i^2),\qquad
V_j=\frac1{\sqrt3}\sum_iW_{ji}(2abp_is_i).
\]

Then \(z_{j,1}^{(2)}=U_j+V_j\), \(z_{j,2}^{(2)}=U_j-V_j\), and

\[
F_+=\frac1{\sqrt3n}\sum_jw_j(U_j^2+V_j^2),\qquad
F_-=\frac2{\sqrt3n}\sum_jw_jU_jV_j.
\]

Both are polynomials with nonnegative coefficients in the raw parameter
coordinates. The rotation preserves independence of the Gaussian first-layer
coordinates and the mobility. Consequently the following argument applies
to both label signs, including negative input correlations.

Write \(P\preceq Q\) when \(Q-P\) has nonnegative coefficients in the
independent initial Gaussian coordinates. While \(\eta_j\ge0\), every
parameter polynomial belongs to this cone and
\(\theta_{j+1}\succeq\theta_j\). Each component of
\(\nabla F_\sigma\) is itself a polynomial with nonnegative
coefficients, so composition is order-preserving and gives

\[
\partial_iF_\sigma(\theta_{j+1})
\succeq\partial_iF_\sigma(\theta_j)
\succeq\partial_iF_\sigma(\theta_0).
\]

Squaring preserves this order: \(Q^2-P^2=(Q-P)(Q+P)\) remains in the
cone. Every monomial in independent centered Gaussian coordinates has
nonnegative expectation. For the positive diagonal entries \(M_{ii}\),
therefore,

\[
G_j:=\mathbb E\langle\nabla F_\sigma(\theta_j),
M\nabla F_\sigma(\theta_j)\rangle
\quad\text{satisfies}\quad G_{j+1}\ge G_j\ge G_0.
\]

This proves the supervisor's proposed simplification, and even monotonicity
of the gain. It is coefficientwise and averaged, not a pointwise ordering of
the realized gradients. The readout-energy argument in the frozen geometry
route is also correct: its Cauchy–Schwarz inequality, exact energy update,
and ratio subtraction have the stated factors. It is unnecessary for this
lower bound, and the direct proof avoids its division by the initially zero
readout energy.

The expansion in the nonnegative step \(\eta_j\) has linear term
\(\eta_jG_j\), with nonnegative expected higher coefficients. Thus
\(q_{j+1}\ge q_j+\eta_jG_j\). The checked bridge passes this inequality
and the direct lower bound to actual population Euler. At initialization,

\[
\kappa(c)=\frac{1+2c^2}{3},\qquad
k(c)=\frac{1+2\kappa(c)^2}{3},\qquad
G_{0,\sigma}(c)=\frac{1+\sigma k(c)}2.
\]

These constants follow from the Gaussian fourth-moment formula at the two
layers. In particular the first population step is
\(q_1=hy(1+\sigma k(c))\), with the factor of two in
\(\eta_j=2h(y-q_j)\) verified. Since
\(\lambda_\delta=1-k(1-\delta)>0\), every nonnegative residual-step
history satisfies

\[
q_{j+1}\ge q_j+h\lambda_\delta(y-q_j).
\]

For \(0<h\lambda_\delta<1\), the geometry route's horizon
\(\lceil\log(y/\sqrt\varepsilon)/(h\lambda_\delta)\rceil\), for
\(0<\varepsilon<y^2\), correctly gives target-or-overshoot uniformly in
\(c,\sigma\). No uniform-in-width convergence is needed to deduce this
population statement from inequalities valid separately for every \(c\).
An upper gain estimate remains absent, so no fitting conclusion follows.

## 3. Frozen comparison, factorial moments, and the first crossing

The equal-label comparison in `POSITIVE_ROUTE.md` is correct. Evenness of
the first activation permits replacing \(c\) by \(|c|\), after which
nonnegative input coordinates give the coefficient cone in its original
coordinates. Deleting first-layer updates lowers every coefficient when
both systems use the same nonnegative deterministic residual increments.
The frozen first-layer Gram limit and the resulting two-mode recurrence
have the stated constants. Its one-mode comparison is

\[
p_{j+1}=p_j+\beta_jz_j^2,\qquad
z_{j+1}=z_j(1+\beta_jp_j),\qquad
p_0=0,\quad z_0\sim N(0,\mu),
\]

where \(\mu=1+\kappa(c)\),
\(\beta_j=\sqrt{2\mu/3}\,h(y-F_j)\), and \(F_j=q_j\) for equal
labels. It gives
\(F_T\ge(2\sqrt{6\mu})^{-1}\mathbb E[p_Tz_T^2]\).

For constant lower step \(\beta>0\), the degrees start at \((2,1)\)
and satisfy \((d_p,d_z)\mapsto(2d_z,d_p+d_z)\). The tie at the second
step adds positive coefficients. The displayed degree formulas in the
route and the leading-coefficient bounds
\(\beta^{d_p-1},\beta^{d_z-1}\) are correct. Thus, for
\(D=2^{T+1}\),

\[
F_T\ge\frac{\beta^{D-3}\mu^{D/2}(D-1)!!}{2\sqrt{6\mu}},
\qquad
(D-1)!!\ge(D/2)!\ge\left(\frac{D}{2e}\right)^{D/2}.
\]

This proves the route's equal-label finite crossing result, but does not
bound the size of that crossing.

There is one useful completion of the route's continuity justification.
For fixed \(T,c\), each finite-width raw output, and hence its expectation,
is a polynomial in \(h\) of degree bounded independently of \(n\).
The maintained theorem gives convergence of these expectations at any
fixed finite set of distinct step sizes. Polynomial interpolation on a
set larger than that degree gives convergence of their coefficients.
Consequently each population \(F_j(h)\), \(j\le T\), is a polynomial
in \(h\), in particular continuous. This avoids presuming uniform-in-\(h\)
convergence from the theorem.

At \(c=0\), define the first positive boundary by

\[
h_T=\min\left\{h\in\left[0,\frac1{2(1+k(0))}\right]:
\max_{0\le j\le T}F_j(h)=\frac y2\right\}.
\]

The set is nonempty by continuity and the initial-step formula, and its
minimum is positive because the finite maximum is zero at \(h=0\).
At this boundary every \(F_j\le y/2\). Thus all previous increments
are positive. The already proved strict lower gain implies strict increase
in the step index, and therefore

\[
F_T(h_T)=y/2,\qquad 0\le F_j(h_T)<y/2\quad(j<T),\qquad
\frac{h_Ty}{2}\le\alpha_j=h_T(y-F_j(h_T))\le h_Ty.
\]

Substituting the lower endpoint into the factorial estimate yields exactly
the route's bound

\[
h_T\le\frac2y\sqrt{\frac3{2\mu}}
\bigl(y\sqrt{6\mu}\bigr)^{1/(D-3)}
\left(\frac{2e}{\mu D}\right)^{D/[2(D-3)]},
\qquad \mu=4/3.
\]

In particular \(h_T=O_y(2^{-T/2})\) and \(Th_T\to0\).
This is an upper bound, not an established asymptotic equivalence or a
matching lower bound.

## 4. Divergent tangent gain at bounded reachable outputs

Let \(\psi_{a,j}=\phi(z_{a,j}^{(2)})\),
\(g_j=\psi_{1,j}+\psi_{2,j}\), and define population moments by

\[
Q_{w,T}=\lim_{n\to\infty}\mathbb E\|w_T\|^2/n,\qquad
K_{w,T}=\lim_{n\to\infty}\mathbb E\|g_T\|^2/n.
\]

In the deterministic-residual auxiliary process,
\(w_T=\sum_{j<T}\alpha_jg_j\), and coefficient order gives
\(g_j\preceq g_T\). Since \(w_T\) also has nonnegative coefficients,
Gaussian expectation preserves the resulting product comparison. After
the fixed-step bridge,

\[
Q_{w,T}\le
\left(\sum_{j<T}\alpha_j\right)
\lim_{n\to\infty}\mathbb E(w_T^\top g_T/n)
=2F_T\sum_{j<T}\alpha_j
\le h_TTy^2.
\]

The equality with deterministic \(\alpha_j\) must be used in that auxiliary
process before transfer; it is not an identity for finite-width ordinary
training with random, generally non-mode-aligned residuals. This is a
presentation clarification resolved by Section 1, not a defect of the
population conclusion.

Cauchy–Schwarz on the product of initialization probability and normalized
neuron counting measure gives
\(4F_T^2\le Q_{w,T}K_{w,T}\). Since \(F_T=y/2\),

\[
K_{w,T}\ge\frac1{h_TT}\longrightarrow\infty.
\]

This is divergence of a tangent Gram contribution, not a claim about the
loss Hessian. More explicitly, if
\(K_{ab}=\langle\nabla f_a,M\nabla f_b\rangle\) denotes the full
population tangent Gram, its readout contribution obeys
\((1,1)K^{(w)}(1,1)^\top=K_{w,T}\); positivity of the other blocks
therefore gives \(\lambda_{\max}(K)\ge K_{w,T}/2\). All constructed
histories have outputs in \([0,y/2]\), and their final loss is \(y^2/4\).
Thus a bound depending only on these attained outputs or losses cannot
uniformly bound the tangent Gram over all reachable Euler states and steps.

The estimate gives only \(h_TK_{w,T}\ge1/T\). It does not show that this
product diverges, that an update is unstable, that a first crossing overshoots,
or that a step chosen for a prescribed finite stopping accuracy cannot work.
The moments are first defined with \(T,h_T\) fixed and \(n\to\infty\),
then the resulting population quantities are examined as \(T\to\infty\).
No growing-step width limit is being taken.

## 5. Corollary: no continuous locally uniform Euler limit at zero

Fix the same \(c=0\), equal labels, and \(y>0\). For each \(h>0\), let
\(I_h\) be any interpolation of the actual population Euler predictions
that agrees with the grid values, so \(I_h(kh)=F_k(h)\). Piecewise linear
and the usual piecewise constant interpolations both meet this condition.
Set \(t_T=Th_T\). The checked construction gives

\[
I_{h_T}(0)=0,\qquad I_{h_T}(t_T)=y/2,\qquad
h_T\to0,\quad t_T\to0.
\]

Hence this family is not equicontinuous at zero: the fixed output difference
\(y/2\) occurs at times tending to zero. If, on any interval \([0,\tau]\)
with \(\tau>0\), these interpolants converged uniformly as \(h\downarrow0\)
to a continuous function \(F\) with \(F(0)=0\), then for large \(T\)

\[
\frac y2
\le\sup_{0\le t\le\tau}|I_{h_T}(t)-F(t)|+|F(t_T)|
\longrightarrow0,
\]

a contradiction. The same argument rules out such uniform convergence
along the selected sequence \(h_T\). It concerns the full actual population
discrete process, since its grid values are identified by Section 1; it is
stronger than an obstruction confined to the frozen comparison flow.

It does not exclude convergence along every other possible step-size
subsequence, convergence only on intervals bounded away from zero, existence
under a different flow solution concept, or fitting at an accuracy-dependent
finite stopping step. In particular, it supplies no counterexample to the
requested uniform fitting statement.

## 6. Other checked statements and remaining limitation

The quartic input representation in the geometry route has the stated five
coefficients and does not close training. Its non-reachable coefficient-cone
example has the correct gradient factor and divergent Gaussian-moment ratio.
The continuous-flow identities \(q'=G\), \(B'=2q\), and \(E'=10q\),
with the route's respective definitions, are correct under their explicitly
stated moment and existence assumptions. The frozen one-mode solution
\(p(\tau)=|z_0|\tan(|z_0|\tau)\) and
\(z(\tau)^2=z_0^2\sec^2(|z_0|\tau)\) has the stated blowup time;
its interpretation is properly limited to that comparison flow.

The concrete refinements needed for a self-contained synthesis are the
fixed-step population bridge, the polynomial-continuity argument, the direct
coefficientwise gradient proof, and the distinction between a deterministic
auxiliary readout identity and a finite-width raw-training identity. With
those made explicit, the partial results are valid. The remaining gap in a
fitting proof is an upper estimate on actual forward output increments or
another argument controlling overshoot and subsequent training. The lower
gain and the divergent-curvature construction do not resolve it.
