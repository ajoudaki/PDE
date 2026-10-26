# Scoped audit of the fixed-width bad basin and subsequent obstructions

**Verdict: PASS for the fixed-width theorem and the auxiliary claims checked
below. No width-uniform failure probability has been proved.** This is a scoped
mathematical audit, not an independent promotion review. The only scientific
input was `STRIP_UNIVERSAL_NEGATIVE.md`, read in full. The canonical-notation
skill, its neural-network reference, and the rigorous-math skill were also
read. No study history, other research artifacts, external literature, or
numerical experiments were used.

The verified probability statement has the order

\[
\exists\,\phi_1,\phi_2,y,L_*>0\quad
\forall n\geq3\quad\exists p_n>0:
\quad \mathbb P[\lim_{t\to\infty}L_n(t)=L_*]\geq p_n.
\]

The same positive-probability event can require strict initial loss decrease,
full initial feature rank, and nonconstant trajectories of both hidden feature
arrays. Here the activations and labels are fixed independently of width, but
the basin, its attraction constants, its initial neighborhood, and its
probability may depend on width. This does not imply
\(\inf_{n\geq3}p_n>0\), or the existence of any width-independent positive
lower bound on the probability of the entire bad basin.

## Setup and exact flow

For three inputs \(x_\alpha=e_\alpha\), the source uses
\(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\), with

\[
U=\phi_1(A),\quad Z=WU,\quad H=\phi_2(Z),\quad
f=n^{-1}H^\top w,\quad r=f-y,\quad L=\tfrac13\|r\|^2.
\]

Writing \(D=(wr^\top)\odot\phi_2'(Z)\), direct differentiation gives

\[
\nabla_wL=\frac2{3n}Hr,\qquad
\nabla_WL=\frac2{3n}DU^\top,\qquad
\nabla_AL=\frac2{3n}(W^\top D)\odot\phi_1'(A).
\]

Thus the prescribed flow has the constant positive mobility
\(\operatorname{diag}(nI_A,I_W,nI_w)\), and the source's three flow
equations and dissipation identity have the correct factors.

For fixed finite \(n\), dissipation bounds the integral of the squared
Euclidean speed on every finite interval, since all mobility eigenvalues are
positive finite constants. On an interval of length \(T\),
Cauchy--Schwarz bounds displacement by the square root of \(T\) times this
speed bound. At a hypothetical finite maximal time, the same argument on
shrinking tail intervals makes the parameters Cauchy. Their finite limit and
the smooth vector field extend the solution. Global existence and the
existence of a nonnegative limiting loss are therefore justified. They do
not imply bounded parameters as time tends to infinity.

## Gaussian Gram matrices and realizability

Fix \(M>3\), \(\phi_1(s)=\sin s\), \(\phi_2(s)=2+\cos s\), and
\(y=(M,1,1)^\top\). Both activations and every derivative are bounded on
each fixed horizontal strip of finite width, and both activations are entire
and nonlinear.

For a standard Gaussian scalar \(g\), symmetry gives
\(\mathbb E\sin g=0\), and the Gaussian characteristic function gives

\[
v:=\mathbb E\sin^2g=\frac{1-e^{-2}}2>0.
\]

Independent coordinates therefore give \(G_1=vI_3\). For a scalar
\(z\sim N(0,v)\),

\[
\mathbb E\cos z=e^{-v/2},\qquad
\operatorname{Var}(\cos z)
=\frac{1+e^{-2v}}2-e^{-v}
=\frac{(1-e^{-v})^2}{2}>0.
\]

Independence of the three coordinates yields exactly

\[
G_2=\frac{(1-e^{-v})^2}{2}I_3
 +(2+e^{-v/2})^2\mathbf1\mathbf1^\top\succ0.
\]

These are population matrices. At finite width, the conditional covariance
of each row of \(Z(0)\) is instead \(U(0)^\top U(0)/n\), as the source
subsequently uses.

The finite-width rank assertions also hold. The determinant of the first
three rows of \(\sin A\) is a real analytic function of nine independent
Gaussian entries and is not identically zero: the choice \(I_3/2\) for
those feature rows has determinant \(1/8\). A nonzero real analytic
function on a connected Euclidean open set has a Lebesgue-null zero set;
Gaussian absolute continuity therefore gives rank three almost surely.
Conditional on full-rank \(U\), the first three rows of \(Z\) have a
joint nondegenerate Gaussian density. The corresponding analytic determinant
of \(H\) is not identically zero, since one can realize the matrix

\[
C=2I_3+\mathbf1\mathbf1^\top
\]

using preactivation entries in \(\{0,\pi\}\). Its eigenvalues are
\(5,2,2\), so its determinant is \(20\). This proves the asserted
almost-sure rank of \(H(0)\).

For realizability, choose \(U=(I_3/2;0)\). The first three columns of
each row of \(W\) can prescribe any desired row of \(Z\). Assign the
first three rows of \(H\) to \(C\), take their readouts to be
\(nC^{-1}y\), and set all other readouts to zero. Then
\(n^{-1}C^\top(nC^{-1}y)=y\), using symmetry of \(C\). All parameters
are finite. Negative readouts are permitted and, for \(M>3\), occur in
this realizing parameter choice.

## The local minimum and normal attraction

Let

\[
h_*=(3,1,1)^\top,\qquad s_*=(3M+2)/11,\qquad f_*=s_*h_*.
\]

The source's residual and loss are correct:

\[
r_*=\frac1{11}(6-2M,3M-9,3M-9)^\top,
\qquad L_*=\frac{2(M-3)^2}{33}>0.
\]

Since the first residual coordinate is negative and the other two are
positive, every \(h\in[1,3]^3\) satisfies
\(r_*^\top h\geq r_*^\top h_*=0\), with equality only at \(h=h_*\).
If \(f\) is a nonnegative combination of these feature vectors, then

\[
\|f-y\|^2-\|f_*-y\|^2
=2r_*^\top(f-f_*)+\|f-f_*\|^2\geq0.
\]

This proves the cone-projection claim directly. A parameter point with all
readouts equal to \(s_*>0\) has a neighborhood in which all readouts remain
positive, so the bound proves a local minimum of the complete parameterized
loss.

Near a point with full-rank \(U_*\), equality requires every feature row
to equal \(h_*\), because each positive readout multiplies a nonnegative
quantity \(r_*^\top h_i\), whose only zero is at \(h_*\). Locally,
\(\phi_2(Z)=h_*\) means precisely that every row of \(Z\) equals
\((0,\pi,\pi)\). Equality of outputs then imposes
\(\sum_iw_i=ns_*\). The differential of
\((A,W,w)\mapsto(Z,\sum_iw_i)\) is onto: varying \(W\) alone can
produce any \(\delta Z\) when \(U\) has column rank three. Its level
set is consequently a smooth local manifold.

At a point of this manifold, \(\phi_2'(Z_*)=0\). Expanding the loss
through quadratic order gives

\[
\frac{11}{3n^2}\Bigl(\sum_i\delta w_i\Bigr)^2
+\frac1{3n}\sum_{i,\alpha}
w_i r_{*,\alpha}\phi_2''(Z_{*,i\alpha})
(\delta Z_{i\alpha})^2.
\]

There is no missing mixed quadratic term: the first variation of \(H\)
vanishes. Every coefficient in the second term is positive, because
\(\phi_2''(0)=-1\), \(\phi_2''(\pi)=1\), and the residual has the
signs displayed above. The kernel is exactly
\(\delta Z=0\), \(\sum_i\delta w_i=0\), the tangent space of the
minimum manifold.

The local attraction argument can be completed without a global
stable-manifold assertion. Take local coordinates \((\eta,\xi)\) in
which the manifold is \(\xi=0\). On a sufficiently small patch,
positive normal curvature and smoothness give positive constants such that

\[
c\|\xi\|^2\leq L-L_*\leq C\|\xi\|^2,
\qquad c\|\xi\|\leq\|\nabla L\|\leq C\|\xi\|.
\]

The lower gradient bound follows from the invertible positive normal Hessian;
norm equivalence under the local coordinate map transfers it to parameter
coordinates. Positive mobility gives
\(\frac{d}{dt}(L-L_*)\leq-c'(L-L_*)\). The upper gradient bound then
makes the remaining parameter path length bounded by a constant times
\(\sqrt{L(0)-L_*}\). Start close enough to an interior manifold point
that this bound is smaller than the distance to the patch boundary. A
first-exit argument keeps the whole trajectory in the patch, and its finite
remaining length makes it converge to a point of the minimum manifold.
All constants in this proof may depend on \(n\).

## Accessibility from zero readout and genuine feature motion

At the reference hidden parameters with every preactivation row equal to
\((0,\pi,\pi)\), all outer derivatives vanish. Consequently the hidden
parameters remain fixed even with initial readout exactly zero, and every
readout obeys

\[
\dot s=\tfrac23(3M+2-11s),\qquad
s(t)=s_*(1-e^{-22t/3}).
\]

This trajectory enters the attracting neighborhood at a finite time. The
finite-time flow map is continuous in its initial data. Its preimage
therefore contains an open neighborhood in the \((A,W)\) variables with
\(w(0)=0\) held fixed. The Gaussian initialization has positive density
on every point of this finite-dimensional space, so this neighborhood has
strictly positive probability for each fixed \(n\). No absolute continuity
of the initialization in the full \((A,W,w)\) space is needed.

The source also repairs the frozen-feature reference trajectory correctly.
At zero initial readout, define

\[
D_0=((H(0)y)y^\top)\odot\phi_2'(Z(0)).
\]

Then \(\dot D(0)=-\tfrac23D_0\), and differentiating the exact flow
gives

\[
\ddot U(0)=\tfrac49\phi_1'(A(0))^2\odot W(0)^\top D_0,
\]

\[
\ddot Z(0)=\tfrac4{9n}D_0U(0)^\top U(0)+W(0)\ddot U(0),
\qquad
\ddot H(0)=\phi_2'(Z(0))\odot\ddot Z(0).
\]

These formulas have the correct signs and normalization. In the explicit
perturbation \(W_{i1}=\varepsilon\ne0\) of the source's reference
parameters, with \(\varepsilon\) sufficiently small,

\[
D_{0,i1}=-M\bigl(M(2+\cos(\varepsilon/2))+2\bigr)
\sin(\varepsilon/2)\ne0,
\]

and every other entry of \(D_0\) is zero. Thus

\[
\ddot U_{11}(0)=\tfrac13\varepsilon D_{0,i1}\ne0,
\]

\[
\ddot Z_{i1}(0)=\tfrac49D_{0,i1}
\left(\frac1{4n}+\frac34\varepsilon^2+8\pi^2\right)\ne0.
\]

Since \(\phi_2'(Z_{i1})=-\sin(\varepsilon/2)\ne0\), also
\(\ddot H_{i1}(0)\ne0\). The nonzero derivatives persist on an open
neighborhood that can be chosen inside the bad basin. These are feature
derivatives, so parameter redundancies cannot explain away the motion.
Almost-sure initial rank still holds after restricting to this open event.
Finally,

\[
\dot L(0)=-\frac4{9n}\|H(0)y\|^2<0
\]

for every initialization, because every entry of \(H(0)\) and \(y\)
is positive. The fixed-width theorem, including these extra requirements,
passes.

## Probability limitation and auxiliary dynamical checks

The source's rare-event warning is correct. Conditional on \(U(0)\),
the rows of \(Z(0)\) are independent with covariance
\(Q_n=U(0)^\top U(0)/n\), and \(Q_n\to vI_3\) in probability
(also almost surely under the usual nested-row coupling). For any fixed
sufficiently small neighborhood \(B\) of \(h_*\), choose a nonempty
open preactivation set whose feature values lie outside \(B\). Its
Gaussian probability has a positive lower bound \(\epsilon\) when the
covariance stays in a sufficiently small compact positive-definite
neighborhood of \(vI_3\). Conditional independence then yields

\[
\mathbb P[H_{i:}(0)\in B\text{ for all }i]
\leq(1-\epsilon)^n+\mathbb P[Q_n\text{ is outside that neighborhood}]
\longrightarrow0.
\]

This upper bound concerns only that all-rows event. It is not an upper bound
on the full bad basin, and does not establish that total failure probability
tends to zero.

The auxiliary claims in the intervening sections were also checked:

- Nonnegative readouts need not remain nonnegative: at \(w_i=0\),
  \(\dot w_i=\tfrac23h_i^\top(y-f)\) can have either sign. Initial
  positivity alone supplies no invariant cone in readout space.
- A zero of \(\phi_1'\) defines an invariant coordinate hyperplane for
  the smooth full ODE. Uniqueness forbids reaching or crossing it from a
  different first-layer branch at finite time. A zero of an individual
  \(\phi_2'(Z_{i\alpha})\) supplies no corresponding invariant
  hyperplane, because both \(\dot WU\) and \(W\dot U\) contribute
  to \(\dot Z\).
- If outer features are bounded below by \(a>0\) and all readouts
  remain nonnegative, bounded loss implies
  \(n^{-1}\sum_iw_i\leq(\|y\|+\sqrt{3L(0)})/a\). This controls
  neither signed cancellation nor hidden-parameter divergence.
- If the outer range has infimum zero and contains \((0,b)\), the
  closure of its feature cone is the nonnegative orthant. A negative target
  component permits an open feature region with \(h^\top y<0\), so a
  full-support Gaussian preactivation law gives negative initial readout
  velocities with positive probability. A strictly positive target already
  lies in that cone.
- With \(Q,E,\kappa_\alpha\) as defined in the source, direct
  differentiation gives exactly
  \(\dot f=-\tfrac23Kr\), where
  \(K=n^{-1}H^\top H+Q\odot E+\operatorname{diag}(\kappa_\alpha)\).
  All three summands are positive semidefinite. In particular,
  \(\dot L=-\tfrac49r^\top Kr\) gives the claimed bound
  \(\int_0^\infty r_\alpha^2\kappa_\alpha\,dt\leq\tfrac94L(0)\).
  A nonzero limiting residual coordinate forces integrability of the
  corresponding \(\kappa_\alpha\), including the finite initial time
  interval by smoothness.
- If \(Q\succeq qI_3\) and \(E_{\alpha\alpha}\geq e>0\)
  persist along the trajectory, the Schur product theorem gives
  \(K\succeq qeI_3\). Hence
  \(L(t)\leq L(0)e^{-4qet/3}\). The source correctly treats
  persistence of these hypotheses as an additional, unproved condition.

## Balance invariant and its limitations

On derivative-nonzero branches let
\(F_1'(s)=\phi_1(s)/\phi_1'(s)\). For each first-layer row \(j\),
both \(\sum_\alpha F_1(A_{j\alpha})\) and
\(\tfrac n2\|W_{:j}\|^2\) have derivative

\[
-\frac23\sum_\alpha U_{j\alpha}(W^\top D)_{j\alpha}.
\]

Their difference is therefore exactly conserved. Different additive
constants on different branches cancel between the two endpoints of the
identity. For a nonconstant analytic activation, the real zeros of its
derivative are discrete, so Gaussian initialization avoids them almost
surely; branch invariance makes the identity valid at every finite time.

For sine, \(F_1=-\log|\cos|\geq0\). Bounded \(\|W_{:j}\|\)
bounds the sum of three nonnegative \(F_1\) terms, hence bounds each
term and keeps every corresponding \(|\cos A_{j\alpha}|\) uniformly
positive. If a sine derivative tends to zero, the corresponding column norm
must tend to infinity. For tanh,
\(F_1(s)=\tfrac12\sinh^2s\geq0\) has the claimed derivative and
gives the stated bounded-coordinate consequence. Neither case proves that
the column norm actually stays bounded.

For the shifted sine \(\phi_1=2+\sin\), the source's primitive is also
correct. With \(u=2+\sin s\in(1,3)\), it is

\[
F_1(s)=\frac12\log(u-1)-\frac32\log(3-u),
\qquad
\frac{dF_1}{du}=\frac{u}{(u-1)(3-u)}>0.
\]

It maps the feature interval bijectively onto \(\mathbb R\), tending
to minus infinity at \(u=1\) and plus infinity at \(u=3\).
Cancellation across coordinates therefore defeats the sine argument.
The level-set compatibility can even be checked starting at any regular
initial row: keep \(W\) fixed and prescribe

\[
\begin{aligned}
F_1(A_{j1}(t))&=F_1(A_{j1}(0))+2t,\\
F_1(A_{j2}(t))&=F_1(A_{j2}(0))-t,\\
F_1(A_{j3}(t))&=F_1(A_{j3}(0))-t.
\end{aligned}
\]

Invert within each initial derivative branch. The sum stays constant, every
column norm stays fixed, and every feature row tends to \((3,1,1)\).
This verifies compatibility with the entire displayed invariant family and
with arbitrary regular initial branches. These prescribed curves are not
shown to solve the training ODE. They give no stability or probability
statement.

## Strict saddle at a regular finite critical point

At a finite critical point with all \(\phi_1'(A_{j\alpha})\ne0\),
\(U=\phi_1(A)\) is a valid local coordinate change. Let

\[
G=\nabla_ZL=\frac2{3n}(wr^\top)\odot\phi_2'(Z).
\]

Stationarity in \(U\) gives \(W^\top G=0\). If \(G\ne0\),
the square matrix \(W\) is singular. Choose
\(0\ne x\in\ker W\), a vector \(b\in\mathbb R^3\) with
\(Gb\ne0\), and set \(c=Gb\). The two directions

\[
\Delta U=xb^\top,\qquad
\Delta W=cx^\top/\|x\|^2
\]

are nonzero independent parameter directions. The \(U\)-only direction
leaves \(Z\) unchanged exactly, so its pure second derivative is zero.
The mixed second derivative is

\[
\langle G,\Delta W\Delta U\rangle_F
=\langle G,cb^\top\rangle_F=\|Gb\|^2>0.
\]

The outer loss Hessian contributes nothing to this mixed derivative because
the first variation of \(Z\) in the \(U\) direction is zero. The
two-dimensional Hessian restriction consequently has determinant
\(-\|Gb\|^4<0\), regardless of the pure \(W\) curvature. It has a
strictly negative direction. At a critical point the local coordinate
change from \(U\) back to \(A\) transforms the Hessian by an
invertible congruence, preserving existence of a negative direction.

The strict-saddle claim therefore passes without requiring any rank
assumption on \(U\). Its consequence is precisely that a regular finite
local minimum must have \(G=0\). It does not rule out the exhibited
bad minimum, whose outer derivatives vanish, or a finite critical point
with degenerate first-layer derivatives. It also does not justify
probability-zero convergence to saddles from the singular initialization
law \(w(0)=0\).

No mathematical correction to the checked claims was identified. The
unresolved width-uniform basin measure remains an additional theorem to
prove, not a consequence of this PASS verdict.
