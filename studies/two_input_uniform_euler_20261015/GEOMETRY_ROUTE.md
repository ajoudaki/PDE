# Two-input geometry and positive-coefficient route

Status: exact finite-width algebra and an exact Gaussian-averaged auxiliary
process; conditional transfer to the canonical population Euler process. The
requested common-step fitting theorem remains open in this route. No
experiments were run.

## Scope and provenance

This was assigned as a fresh prompt-only route, with no scientific retrieval.
Inputs were the assignment and the coordinator's normalization clarification.
After the initial tensor and homogeneity calculations, the coordinator supplied
the positive-coefficient idea developed below. Accordingly, that portion is
collaborative, not an independent attempt. No other route reports, studies,
established book passages, or scientific external sources were read. Required
notation, proof, conjecture, and repository-process instructions were read.
The finite-program population identification theorem was not an allowed input,
so its hypotheses are exposed below rather than asserted to have been checked.

The target is one physical step size \(h>0\) and one finite number of steps
\(T\), depending on \(\delta,y,\varepsilon\) but not on the input correlation
\(c\), label sign \(\sigma\), or width. The inputs are unit vectors with
\(c\in[-1+\delta,1-\delta]\), and labels are \((y,\sigma y)\), where
\(y>0\) and \(\sigma\in\{+1,-1\}\). We assume \(0<\delta\le1\);
larger \(\delta\) gives an empty correlation interval.

## Exact setup and quartic output tensor

At width \(n\), let \(A\in\mathbb R^{n\times d}\),
\(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). The forward
pass, residuals, and loss are

\[
z^{(1)}(x)=Ax,\qquad h^{(1)}(x)=\phi(z^{(1)}(x)),\qquad
z^{(2)}(x)=Wh^{(1)}(x),\qquad
f(x)=\frac1n w^\top\phi(z^{(2)}(x)),\qquad
\phi(z)=\frac{z^2}{\sqrt3},
\]
\[
r_a=f(x_a)-y_a,\qquad
\mathcal L=\frac12(r_1^2+r_2^2).
\]

All parameter updates are simultaneous raw Euler updates with mobility
\(M=\operatorname{diag}(nI_A,I_W,nI_w)\). Initially the entries of \(A\)
are independent \(N(0,1)\), those of \(W\) are independent \(N(0,1/n)\),
and \(w=0\), independently.

Only the projection of each row of \(A\) to
\(\operatorname{span}\{x_1,x_2\}\) changes during training. Write that
two-dimensional row as \(u_i^\top\), and define the symmetric matrices

\[
Q_j=\frac1{\sqrt3}\sum_{i=1}^nW_{ji}u_i u_i^\top.
\]

Then, for every input in that plane,

\[
z_j^{(2)}(x)=x^\top Q_jx,\qquad
f(x)=\frac1{\sqrt3n}\sum_jw_j(x^\top Q_jx)^2.
\]

Thus the output is exactly a homogeneous quartic polynomial in two input
coordinates, with five coefficients. This is an observable representation,
not a closed five-dimensional training system. For example, all networks with
\(w=0\) have the same zero quartic output, whereas their first readout
update and prediction depend on the feature Gram matrix. Scaling \(W\)
changes that matrix by the fourth power of the scale without changing the
initial zero output.

The positive-semidefinite cone of \(Q_j\) is also unavailable:
\(W_{ji}\) has both signs. For equal labels, the nonnegative readout cone is
preserved while both residuals are negative, but this does not make each
\(Q_j\) positive semidefinite or close its evolution.

## Exchange symmetry and the scalar mode

Choose orthonormal coordinates in the input plane such that

\[
x_1=(a,b),\quad x_2=(a,-b),\qquad
a=\sqrt{\frac{1+c}{2}},\quad b=\sqrt{\frac{1-c}{2}}.
\]

Both \(a,b\) are positive on the stipulated interval. Reflection of the
second input coordinate swaps the two examples. Combining this reflection
on \(A\) with \(w\mapsto\sigma w\) preserves the loss and the initial
law. If the canonical population limit is deterministic and respects this
symmetry, then

\[
(f(x_1),f(x_2))=(q,\sigma q),\qquad
\mathcal L=(q-y)^2.
\]

For a finite parameter configuration define its signed mode objective

\[
F_\sigma(A,W,w)=\frac{f(x_1)+\sigma f(x_2)}2.
\]

On a deterministic population residual mode, the raw update has the form

\[
\theta_{k+1}=\theta_k+\eta_kM\nabla F_\sigma(\theta_k),
\qquad \eta_k=2h(y-q_k),
\]

where \(\theta=(A,W,w)\). The factor \(2\) comes from the stated loss.
At finite width, a single realization does not generally have exactly
mode-aligned residuals; this identity is not claimed for such a realization's
ordinary supervised training.

To keep the next statements exact before passing to width infinity, consider
the auxiliary finite-width process using deterministic scalar steps
\(\eta_k\), and put \(q_k=\mathbb EF_\sigma(\theta_k)\).
All expectations below are over its original Gaussian initialization.

## Positive coefficients give a one-sided Euler estimate

Write the two columns of \(A\) in these rotated coordinates as
\((p_i)_i,(s_i)_i\). Define

\[
U_j=\frac1{\sqrt3}\sum_iW_{ji}(a^2p_i^2+b^2s_i^2),
\qquad
V_j=\frac1{\sqrt3}\sum_iW_{ji}(2abp_is_i).
\]

The second-layer preactivations are \(U_j+V_j\) and \(U_j-V_j\), so

\[
F_+=\frac1{\sqrt3n}\sum_jw_j(U_j^2+V_j^2),\qquad
F_-=\frac2{\sqrt3n}\sum_jw_jU_jV_j.
\]

Both expressions are polynomials with nonnegative coefficients in the raw
variables \(p_i,s_i,W_{ji},w_j\). This means coefficient positivity, not
pointwise nonnegativity for signed Gaussian inputs.

Starting from Gaussian coordinate variables and \(w=0\), every coordinate
of \(\theta_k\) is a polynomial with nonnegative coefficients whenever all
previous \(\eta_j\ge0\). Indeed, differentiation, multiplication by the
positive diagonal mobility, composition, and addition preserve this cone.
For independent centered Gaussian coordinate variables, every monomial has
nonnegative expectation: it vanishes if any coordinate has odd degree and
is positive otherwise. All expectations at each finite step exist because
the expressions are polynomials.

Define the expected gradient gains and readout energy

\[
G_k=\mathbb E\langle\nabla F_\sigma,M\nabla F_\sigma\rangle,
\qquad
G_{w,k}=n\mathbb E\|\nabla_wF_\sigma\|^2,
\qquad
B_k=\frac1n\mathbb E\|w_k\|^2.
\]

Expanding \(F_\sigma(\theta+\eta M\nabla F_\sigma(\theta))\) in
\(\eta\), its linear coefficient is the squared gradient norm. Every
higher coefficient, after substitution of the current parameter polynomials,
has nonnegative Gaussian expectation. Consequently,

\[
q_{k+1}\ge q_k+\eta_kG_k\qquad(\eta_k\ge0).
\tag{1}
\]

Linearity of \(F_\sigma\) in the readout gives two further exact relations:

\[
B_{k+1}=B_k+2\eta_kq_k+\eta_k^2G_{w,k},\qquad
q_k^2\le B_kG_{w,k}\le B_kG_k.
\tag{2}
\]

The inequality follows by applying Cauchy--Schwarz to
\(\mathbb E\langle w_k,\nabla_wF_\sigma\rangle=q_k\), with the indicated
normalization.

For \(B>0,q\ge0,G\ge q^2/B,\eta\ge0\), direct subtraction gives

\[
\frac{(q+\eta G)^2}{B+2\eta q+\eta^2G}-\frac{q^2}{B}
=\frac{\eta(BG-q^2)(2q+\eta G)}{B(B+2\eta q+\eta^2G)}\ge0.
\]

Using (1)--(2), \(q_k^2/B_k\) is therefore nondecreasing after the first
positive step. At initialization only the readout gradient is nonzero, hence
for that first positive step

\[
q_1=\eta_0G_0,\qquad B_1=\eta_0^2G_0.
\]

Provided \(G_0>0\), every subsequent nonnegative-step history satisfies

\[
G_k\ge\frac{q_k^2}{B_k}\ge G_0.
\tag{3}
\]

These are exact statements for the finite-width Gaussian-averaged auxiliary
process. Negative residual-clock steps do not preserve the coefficient cone,
so the result does not cover the trajectory after its first overshoot.

## Population constants and a uniform target-or-overshoot bound

The initial first-layer feature covariance has diagonal one and off-diagonal

\[
s(c)=\mathbb E\phi(Z_1)\phi(Z_2)=\frac{1+2c^2}{3},
\]

where \((Z_1,Z_2)\) is standard Gaussian with correlation \(c\). The
initial second-layer Gaussian limit therefore gives readout-feature
correlation

\[
k(c)=\frac{1+2s(c)^2}{3},\qquad
G_{0,\sigma}(c)=\frac{1+\sigma k(c)}2.
\]

These follow directly from the Gaussian fourth-moment identity
\(\mathbb EZ_1^2Z_2^2=1+2c^2\). Set

\[
\lambda_\delta=1-k(1-\delta)>0.
\]

Then \(2G_{0,\sigma}(c)\ge\lambda_\delta\) for every allowed correlation
and either label sign. The first canonical population update is
\(q_1=hy(1+\sigma k(c))\).

Assume the actual canonical population Euler process is identified, at every
fixed number of steps, with the limit of the averaged deterministic-mode
construction above, including convergence of \(q_k,B_k,G_k\). Then
(1)--(3) pass to that limit. Before the first overshoot,

\[
q_{k+1}\ge q_k+h\lambda_\delta(y-q_k),\qquad
y-q_{k+1}\le(1-h\lambda_\delta)(y-q_k).
\tag{4}
\]

Suppose \(0<\varepsilon<y^2\) and \(0<h\lambda_\delta<1\). By

\[
T=\left\lceil
\frac{\log(y/\sqrt\varepsilon)}{h\lambda_\delta}
\right\rceil,
\]

each allowed trajectory has either attained loss at most \(\varepsilon\)
at some step up to \(T\), or overshot \(q=y\) at some step up to \(T\).
Indeed, if no overshoot occurs, iterating (4) gives
\(y-q_T\le y\exp(-Th\lambda_\delta)\le\sqrt\varepsilon\).
This is a target-or-overshoot statement. An overshoot may have arbitrarily
large loss; the statement does not prove fitting at step \(T\), or at any
earlier step.

The population identification still needs the actual maintained theorem and
its full hypotheses checked by the coordinator. Required points are fixed-step
limit identification, deterministic symmetry, convergence of the indicated
polynomial moments, and compatibility of the deterministic residual feedback.
No growing-step or uniform-in-\(h\) limit has been justified here.

## Why the missing upper estimate is substantive

Define the exact polynomial forward gain, with its continuous value at
\(\eta=0\), by

\[
D(\theta,\eta)=\int_0^1
\mathbb E\left\langle
\nabla F_\sigma(\theta+t\eta M\nabla F_\sigma(\theta)),
M\nabla F_\sigma(\theta)
\right\rangle\,dt.
\]

Then \(q_{k+1}-q_k=\eta_kD(\theta_k,\eta_k)\), and the cone proves
\(D\ge G_k\ge G_0\). To conclude fitting with a fixed physical step, one
would need an upper bound on \(D\) for the actual pre-fitting histories.
For example, a common upper bound \(D\le C\), valid whenever \(q_k\le y\)
and \(\eta_k=2h(y-q_k)\), would make \(h\le1/(2C)\) sufficient to
prevent overshoot. The lower bound would then give uniform geometric
convergence. This upper bound has not been proved.

Bounded \(q\) and coefficient positivity alone cannot imply it. Here is an
explicit obstruction to that shortcut, not a counterexample to actual
training. Take \(n=1,c=0\), with independent standard Gaussians
\(Z_1,Z_2,V\), and consider current parameter polynomials

\[
A=(Z_1,Z_2),\qquad W=V,\qquad w=\gamma_m Z_1^{2m}.
\]

They have nonnegative coefficients. For equal labels,

\[
F_+=CwV^2(Z_1^4+Z_2^4),\qquad C=\frac1{6\sqrt3}.
\]

Writing \(M_j=\mathbb EZ^j\), choose
\(\gamma_m=[C(M_{2m+4}+3M_{2m})]^{-1}\). Then \(\mathbb EF_+=1\),
while the first input-weight gradient alone has squared expectation

\[
\mathbb E|\partial_{A_1}F_+|^2
=\frac{48M_{4m+6}}{(M_{2m+4}+3M_{2m})^2}\longrightarrow\infty.
\]

For completeness, \(M_{2r}=(2r-1)!!\),
\(M_{2m}/M_{2m+4}=1/[(2m+1)(2m+3)]\), and the successive ratio of
\(M_{4m+6}/M_{2m+4}^2\) is
\((4m+7)(4m+9)/(2m+5)^2\to4\). Thus the divergence does not rely on an
unproved asymptotic estimate. These parameter states have not been shown
reachable from the prescribed initialization; the example only proves that
any successful upper estimate must exploit more than the cone and the output.

## Continuous-flow identities and their limits

If a finite-moment gradient-ascent flow in residual clock exists, then
\(\theta'=M\nabla F_\sigma\) yields

\[
q'=G,\qquad B'=2q,\qquad q^2\le BG.
\]

Hence \(q/\sqrt B\) is nondecreasing after time zero, with initial limit
\(\sqrt{G_0}\), and \(G\ge G_0\). In physical training time,
\(\dot q=2(y-q)G\), giving exponential decay at rate at least
\(2G_0\) for the residual, as long as this flow and the moment identities
remain valid.

A separate exact homogeneity identity is also available. Let

\[
E=\frac1n\mathbb E(\|A_{\rm plane}\|_F^2+\|w\|^2).
\]

The objective has joint degree five in \((A,w)\), with \(W\) held as a
coefficient, so in residual clock

\[
E'=10q,\qquad G\ge25q^2/E.
\]

The \(W\)-gradient contributes a nonnegative term to \(G\), so omitting
its norm from \(E\) is legitimate. Initially \(E\to2\). These identities
avoid the diverging Frobenius norm of the initialized middle matrix, but do
not establish finite-moment population-flow existence or raw-Euler
approximation of that flow. Gaussian polynomial moments of growing degree
are precisely where such an approximation needs proof.

## Route conclusion

The quartic observable tensor is exact but does not close training. Gaussian
coefficient positivity proves a uniform lower Euler gain during every
underfitting history, conditional only on identifying the canonical population
process with the exact fixed-step Gaussian construction. It gives a uniform
target-or-overshoot time. The unresolved necessary estimate is an upper
forward gain on actual reachable histories, strong enough to control
overshoot with one physical step size. Compactness of the correlation interval,
finite polynomial degree at each fixed step, or a per-instance step-size root
does not supply that estimate.
