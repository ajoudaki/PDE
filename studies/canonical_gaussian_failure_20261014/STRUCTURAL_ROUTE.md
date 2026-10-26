# Independent structural route

Current status: Section 6 proves an admissible activation/data choice with a
positive Gaussian failure probability at every fixed width \(n\ge3\),
including an open attracting basin. The required probability bound uniform
over all sufficiently large widths remains open. Sections 1–4 are the initial
independent prompt-only round, frozen before receiving other routes' findings;
Sections 5–13 audit later candidates and questions supplied by the supervisor.
Section 9 identifies exact nonlinear balance invariants, but proves that they
and the invariant first-layer cells do not exclude interpolation. No experiments
or other studies were used.

## Contract and exact flow

There are three unit inputs (x_a\in\mathbb R^3), indexed by
(a=1,2,3), with (x_a\ne\pm x_b) for (a\ne b), and a fixed nonzero
label vector (y\in\mathbb R^3). Both scalar activations are nonlinear,
real valued on the real axis, holomorphic on a common strip, and have bounded
first derivatives on the real axis. At width (n), write

\[
 h_a=\phi_1(Ax_a),\qquad z_a=Wh_a,\qquad
 H=[\phi_2(z_1),\phi_2(z_2),\phi_2(z_3)],
 \qquad f=\frac1nH^\top w,
 \qquad r=f-y,\qquad \mathcal L=\frac13\|r\|^2.
\]

Here (A\in\mathbb R^{n\times3}), (W\in\mathbb R^{n\times n}), and
(w\in\mathbb R^n). Initialization is independent
(A_{ij}\sim N(0,1)), (W_{ij}\sim N(0,1/n)), and (w=0). Mobilities
for (A,W,w) are (n,1,n). Thus the exact physical-time flow is

\[
\begin{aligned}
 \dot w&=-\frac23Hr,\\
 \dot W&=-\frac{2}{3n}\sum_a r_a
       \bigl[w\odot\phi_2'(z_a)\bigr]h_a^\top,\\
 \dot A&=-\frac23\sum_a r_a
       \left[\phi_1'(Ax_a)\odot
       W^\top\bigl(w\odot\phi_2'(z_a)\bigr)\right]x_a^\top.
\end{aligned}
\]

The target is a single activation/data choice and constants (n_0,p>0)
such that, for every (n\ge n_0), positive terminal loss occurs with
probability at least (p), with time tending to infinity first. The terminal
gap may depend on width and tend to zero. A result for frozen first features,
a width-first limit, or a specially chosen non-Gaussian initialization would
not prove this target.

## 1. Side conditions are automatic under the contract

### Independence of three ridge powers

For every integer (k\ge2), the three homogeneous polynomials

\[
 v\longmapsto(v^\top x_a)^k
\]

are linearly independent. If the inputs span three dimensions, substitute
the three independent coordinates (v^\top x_a). Otherwise (x_1,x_2)
are independent and (x_3=\alpha x_1+\beta x_2), with
(\alpha\beta\ne0). A putative relation is

\[
 c_1s^k+c_2t^k+c_3(\alpha s+\beta t)^k=0.
\]

The coefficient of (s^{k-1}t) forces (c_3=0), and then
(c_1=c_2=0). This uses the absence of parallel input pairs.

Consequently, for every real-analytic nonaffine scalar function \(\psi\),
the functions \(v\mapsto\psi(v^\top x_a)\) are linearly independent.
Indeed, some Taylor coefficient of \(\psi\) at zero has degree
\(k\ge2\); the degree-
\(k\) homogeneous part of a linear relation gives the relation just ruled
out.

### Initial feature ranks and representability

Let \(H_1=[h_1,h_2,h_3]\). Independence of the three ridge functions implies
that three deterministic row choices of \(A\) give a nonsingular
\(3\times3\) minor of \(H_1\). Its determinant is a nonzero real-analytic
function of those rows. Such a function has a Lebesgue-null zero set: in one
dimension its zeros are isolated unless it is identically zero; in higher
dimensions, expand in one coordinate, exclude the common zero set of a
nonzero coefficient using induction, and apply Fubini on the remaining
one-dimensional sections. Gaussian absolute continuity therefore gives

\[
 \operatorname{rank}H_1=3\quad\text{almost surely},\qquad n\ge3.
\]

Conditional on such an \(A\), the rows of \(WH_1\) are independent
Gaussians with positive definite covariance \(H_1^\top H_1/n\). A
nonconstant analytic \(\phi_2\) maps some open interval diffeomorphically
onto an open interval. Applying it coordinatewise to \(\mathbb R^3\)
therefore produces a set containing an open box. Three output rows can be
chosen to be linearly independent. The same analytic-zero-set argument gives

\[
 \operatorname{rank}H=3\quad\text{almost surely},\qquad n\ge3.
\]

In particular every label vector is representable at each such realization:
leave \(A,W\) fixed and set

\[
 w=nH(H^\top H)^{-1}y.
\]

The corresponding population Gaussian first-feature second-moment matrix is
positive definite because a null quadratic form would give an almost-sure,
then analytic-identical, ridge-function relation. It is finite because bounded
first derivative implies at most linear growth. Its positive definiteness
makes the next Gaussian preactivation law have full support, so the analogous
second-feature matrix \(Q_2\) is positive definite by the open-box argument.
These claims interpret \(Q_2\) as the usual uncentered feature second-moment
matrix; a differently defined covariance would require its definition.

### Strict initial descent and movement of both feature maps

At initialization \(r=-y\), \(\dot A=\dot W=0\), and
\(\dot w=2Hy/3\). Therefore

\[
 \dot{\mathcal L}(0)=-\frac{4}{9n}\|Hy\|^2<0
 \quad\text{almost surely}.
\]

Hidden velocities vanish at time zero because the readout is zero. Thus
“moving hidden feature maps” must mean nonconstant on a subsequent time
interval, rather than a nonzero velocity exactly at zero.

Define the analytic function of hidden parameters

\[
 S(A,W)=\|H(A,W)y\|^2.
\]

Direct differentiation of the flow at zero gives

\[
 \ddot A(0)=\frac29\nabla_A S,
 \qquad
 \ddot W(0)=\frac{2}{9n}\nabla_W S.
\]

The analytic vector function \(\nabla_A S\) is not identically zero. To
prove this without a genericity assumption, choose \(W\) with one nonzero
entry \(c\), so that only one output row depends on one first-layer row
\(v\). Its contribution to \(S\) is

\[
 \left[\sum_a y_a\phi_2\bigl(c\phi_1(v^\top x_a)\bigr)\right]^2.
\]

For some \(c\), the scalar function
\(\psi_c(s)=\phi_2(c\phi_1(s))\) is nonaffine. Otherwise, differentiating
the identity \(\psi_c''=0\) with respect to \(c\) at zero at the first
positive order \(q\) with \(\phi_2^{(q)}(0)\ne0\) would make
\(\phi_1(s)^q\) affine. This is impossible: when \(q=1\) it contradicts
nonaffinity of \(\phi_1\); when \(q>1\), a nonconstant affine right-hand
side has a simple real zero, whereas a \(q\)-th power of a real-analytic
function has every zero of order divisible by \(q\).

For that \(c\), the ridge-power argument shows that
\(\sum_a y_a\psi_c(v^\top x_a)\) is nonconstant whenever \(y\ne0\).
Its square is also nonconstant, since a continuous function with constant
square is constant on a connected domain. Hence \(\nabla_A S\) is not
identically zero and is nonzero at Gaussian initialization almost surely.

Every entry of \(\phi_1'(Ax_a)\) is nonzero almost surely, because the
zeros of the nonzero analytic derivative are discrete. Each row of
\(\ddot A(0)\) lies in \(\operatorname{span}\{x_a\}\). A nonzero such
row cannot be orthogonal to every \(x_a\). Thus

\[
 \ddot H_1(0)\ne0\quad\text{almost surely}.
\]

For the second feature map, \(\dot H(0)=0\) and the chain rule gives the
positive pairing

\[
 \left\langle Hy,\ddot H(0)y\right\rangle
 =\frac19\|\nabla_A S\|_F^2
  +\frac{1}{9n}\|\nabla_W S\|_F^2>0.
\]

Therefore \(\ddot H(0)\ne0\) almost surely as well. Both feature maps
move at order \(t^2\).

### Global existence and the terminal loss limit

For each fixed width, energy dissipation is

\[
 -\dot{\mathcal L}
 =\frac1n\|\dot A\|_F^2+\|\dot W\|_F^2
  +\frac1n\|\dot w\|^2.
\]

On any finite interval, Cauchy–Schwarz bounds displacement in this weighted
Euclidean metric by \(\sqrt{T\mathcal L(0)}\). The analytic vector field
therefore cannot escape to infinity in finite time; local existence extends
to every finite time. Since loss decreases and is nonnegative, its infinite
time limit exists. This proves neither that parameters converge nor that the
limit loss vanishes.

## 2. Unit inputs obstruct an ordinary constant-collapse local minimum

Let \(r\ne0\) satisfy \(\sum_a r_a=0\). For any integer \(k\ge1\), set

\[
 P_k(v)=\sum_a r_a(v^\top x_a)^k.
\]

For \(k\ge2\), this polynomial is nonzero by the ridge-power result. For
\(k=1\), it is also nonzero: otherwise the three distinct unit points would
have a nontrivial affine relation. Three distinct points on a Euclidean sphere
cannot be collinear, because a line intersects the sphere in at most two
points, so they are affinely independent.

For a uniformly distributed unit vector \(V\), rotational invariance and
\(\|x_a\|=1\) give

\[
 \mathbb E P_k(V)
 =\mathbb E(V^\top x_1)^k\sum_a r_a=0.
\]

A nonzero continuous homogeneous polynomial with zero spherical average takes
both signs on the sphere. Consequently, if \(\psi\) is any nonconstant
analytic scalar function near zero, with

\[
 \psi(s)=c+b s^k+O(s^{k+1}),\qquad b\ne0,
\]

then the perturbation \(f_a(\varepsilon)=\psi(\varepsilon v^\top x_a)\)
from a constant predictor with mean-zero residual has

\[
 \mathcal L(\varepsilon)-\mathcal L(0)
 =\frac{2b}{3}\varepsilon^kP_k(v)+O(\varepsilon^{k+1})
   +O(\varepsilon^{2k}).
\]

Choose \(v\) so that \(bP_k(v)<0\); sufficiently small positive
\(\varepsilon\) decreases loss.

This yields the following concrete network statement.

**Proposition.** Suppose \(n\ge2\), both activations are nonconstant and
real analytic, and a parameter point has common first-layer preactivations
across the three samples:

\[
 Ax_1=Ax_2=Ax_3=s\in\mathbb R^n.
\]

If its constant prediction equals the mean label and the labels are not
constant, then this parameter point is not a local minimum of the loss.

**Proof.** Put \(h_0=\phi_1(s)\), and define the analytic readout as a
function of a hypothetical first feature vector,

\[
 F(h)=\frac1n\sum_i w_i\phi_2(W_i h),
\]

where \(W_i\) is row \(i\) of \(W\). First suppose \(F\) is nonconstant
near \(h_0\). For each coordinate \(j\), let \(q_j\ge1\) be the first
nonzero Taylor order of \(\phi_1(s_j+u)-\phi_1(s_j)\). Such an order exists
by nonconstancy and analyticity. In the Taylor expansion of \(F\) at
\(h_0\), take its least positive weighted degree, with coordinate \(j\)
assigned weight \(q_j\). Substituting

\[
 h_j(z)=\phi_1(s_j+a_jz)
\]

into that term gives a nonzero polynomial in \(a\) multiplying a positive
power of \(z\). Different original monomials have different monomials in
the \(a_j\), so cancellation cannot make this polynomial identically zero.
Choose \(a\) where it is nonzero. Then

\[
 \psi(z)=F\bigl(\phi_1(s_1+a_1z),\ldots,
                   \phi_1(s_n+a_nz)\bigr)
\]

is nonconstant near zero. The actual perturbation
\(A\mapsto A+\varepsilon av^\top\) produces exactly
\(f_a(\varepsilon)=\psi(\varepsilon v^\top x_a)\). The preceding sign
argument gives descent.

If \(F\) is constant near \(h_0\), first make an arbitrarily small
perturbation of \(W,w\) that keeps \(F(h_0)\) fixed and makes \(F\)
nonconstant. When some \(w_i\ne0\), choose nonzero \(d\perp h_0\) and
perturb row \(W_i\) by \(\delta d^\top\). This keeps its value at
\(h_0\) fixed. It cannot leave \(F\) constant for every small \(\delta\):
at a nearby \(h\) with \(d^\top h\ne0\), that would make
\(\phi_2(W_i h+\delta d^\top h)\) constant on an interval, contradicting
nonconstancy. Such a nonzero \(d\) exists for \(n\ge2\). If all
\(w_i=0\), the constant prediction and mean label are both zero. First
choose an arbitrarily small nonzero \(w\) perpendicular to
\((\phi_2(W_i h_0))_{i=1}^n\), preserving the prediction; then use the row
perturbation. Thus a nearby state with identical loss admits the descent just
constructed. The original state is not a local minimum. \(\square\)

The proposition does not cover merely equal first-layer **feature values**
arising from different preactivation branches. It also does not cover second
feature collapse with sample-dependent first preactivations.

It does not establish saddle avoidance. High-order saddles can have attracting
regions, and the initialization is supported on the special slice \(w=0\),
not on a full-dimensional parameter density. A negative direction in loss
alone cannot be used as a no-failure theorem.

At a constant prediction with at least one nonzero second feature, readout
stationarity forces prediction equal to the mean label. If every second
feature vanishes, the prediction is zero and its loss equals the initial
loss; it cannot be the terminal loss of a strictly descending trajectory
from this initialization. These observations explain the relevance of the
proposition without upgrading it to a dynamical theorem.

## 3. Why the positive-activation candidate did not close

The concrete candidate family was a positive bounded second activation, for
example \(\phi_2(z)=1+\varepsilon\tanh z\), combined with a nonlinear
analytic first activation and labels outside the cone generated by positive
readout combinations. If all readouts remained nonnegative, bounded feature
ratios could obstruct fitting while retaining representability with signed
readouts.

The missing sign invariance is substantive. At \(w_i=0\),

\[
 \dot w_i=\frac23\sum_a (y_a-f_a)\phi_2(z_{ia}),
\]

whose sign is not controlled by positivity of \(\phi_2\). Initially all
readouts may move positively, but later some can cross zero. A bad positive
cone optimum has a residual that separates its active feature directions
from other feature directions; the latter can give a negative boundary
velocity and seed a negative readout.

For frozen independent sample preactivations, initial points sufficiently
close to an unfavorable critical point, or sufficiently far in a saturating
tail, remain near that feature direction long enough for this crossing. This
is a diagnostic of the proposed sign argument, not a theorem for the complete
moving-first-layer system. Shared first-layer motion can move such a row even
when its own second-layer derivative is small. A valid construction must
analyze this term rather than importing a frozen-feature sign invariant.

Gaussian full support creates a general probability obstacle. If the proposed
trap requires every one of \(n\) independent rows to avoid a fixed escape
set of probability \(q>0\), its probability is at most \((1-q)^n\), so it
cannot prove a width-uniform lower bound. For conditional second-layer rows,
the same conclusion requires a conditional escape probability bounded below
uniformly on the relevant first-layer event; it must not be silently assumed.
No such uniform escape theorem for the evolving network was proved here.

## 4. Remaining logical possibilities and exact gaps

At the end of the initial frozen round, the route left the existential
conjecture open. Its most useful reduction
is that strict initial descent, two moving hidden maps, Gaussian feature
nondegeneracy, representability, global existence, and existence of a terminal
loss limit do not need to be engineered separately. For \(n\ge3\), the
ordinary analytic contract already supplies them almost surely.

The unresolved statement is precisely a fixed admissible witness with

\[
 \inf_{n\ge n_0}\mathbb P\!\left(
       \lim_{t\to\infty}\mathcal L_n(t)>0\right)>0.
\]

The following routes survive the present analysis, without positive evidence:

1. Attraction to a degenerate saddle, including from the special zero-readout
   initialization slice. The no-local-minimum proposition does not resolve it.
2. Collapse involving different analytic branches across samples, or a shared
   first-layer evolution that removes escape directions before individual
   second-layer rows can exploit them.
3. Positive limiting loss with diverging parameters; finite-time existence
   does not provide an all-time parameter bound or a finite critical point.
4. Width-dependent terminal errors tending to zero. Neither finite-time
   infinite-width fitting nor failure of one fixed-gap construction excludes
   this possibility.

No one successful fitting activation would refute the existential claim.
Conversely, a positive-loss critical point, a local minimum with exponentially
small Gaussian basin, or a finite-time loss plateau would not establish it.

The highest-leverage remaining theoretical bottleneck for this route is a
genuine invariant or basin estimate for the fully coupled two-hidden-layer
flow, with probability bounded below uniformly in width. Neither was obtained.

## 5. Post-freeze audit of the supervisor's ridge-cone candidate

After this route was frozen, the supervisor supplied a separate candidate.
Take rank-two unit inputs with \(x_1+x_2=sx_3\), \(0<s<2\), choose
\(s^2/2<c<s\), and let

\[
 \phi_1(u)=\sqrt{1+u^2}-b,\qquad 0<b<1,
 \qquad r=(1,1,-c),
\]

with \(b\) chosen so that
\(\sum_a r_a\phi_1(v^\top x_a)\ge0\) and equality occurs at nonzero
minimizers. This section audits what would be needed to transfer that supplied
first-layer certificate through the canonical second layer; it does not
independently claim the supervisor's minimizer calculation.

At every first-feature matrix of rank three, an unrestricted row of \(W\)
can produce an arbitrary triple \(z\in\mathbb R^3\). Consequently the
pointwise second-layer certificate

\[
 \phi_2(z_1)+\phi_2(z_2)-c\phi_2(z_3)\ge0
 \quad\text{for every admissible row of }W
\]

holds if and only if the scalar range alone gives

\[
 2\inf_{u\in\mathbb R}\phi_2(u)
       -c\sup_{u\in\mathbb R}\phi_2(u)\ge0,
\]

where the infimum formula is interpreted in the extended sense when an
endpoint is infinite. In particular, for an activation unbounded above, set
\(z_1=z_2=0\) and let \(\phi_2(z_3)\) grow. This produces a strict
violation on an open set. The first-layer ridge certificate alone therefore
cannot be inherited through signed unrestricted \(W\).

This violation occurs in the actual Gaussian initialization with asymptotic
probability one when the violating open set is fixed. Conditional on \(A\),
each row has Gaussian covariance \(Q_{1,n}=H_1^\top H_1/n\). The elementary
law of large numbers gives \(Q_{1,n}\to Q_1\succ0\) in probability. Choose
a bounded open ball contained in the violating set. Its Gaussian probability
is a continuous positive function of the positive definite covariance, so it
is at least some \(q>0\) when \(Q_{1,n}\) is sufficiently close to
\(Q_1\). Conditional row independence then bounds the probability of no
violating row by \((1-q)^n\) on this event. Hence this probability tends to
zero. This does not prove that any violating row prevents subsequent capture.

There is a related dynamical warning. A direct positive-readout cone argument
would need sign invariance: at an exposed residual, a zero coefficient attached
to a noncontact first feature has a velocity proportional to
\(-r^\top\phi_1(v^\top X)<0\). Positive coefficients can therefore cross
zero unless a separate invariant prevents it. Here the even first activation
has \(\phi_1'(0)=0\), so a zero first-layer row is exactly invariant and
gives the constant feature \((1-b)\mathbf1\). Nearby rows can remain near
it for arbitrarily long fixed intervals by continuous dependence. The exposed
residual has nonzero sum \(2-c\), so this constant feature has strict
positive residual pairing.

For a linear second activation, an exactly constant first-feature row makes
second-layer stationarity require
\(w_i(1-b)\sum_a r_a=0\) for every output row \(i\), forcing \(w=0\)
at the proposed nonzero-sum residual. Nonlinear second activations replace
this condition by

\[
 w_i(1-b)\sum_a r_a\phi_2'(z_{ia})=0.
\]

Thus they must supply an actual mechanism for canceling these pairings or
removing the near-constant directions. An approximation by a linear second
layer, or an argument that tiny Gaussian neighborhoods can be ignored for
all widths, is insufficient. None of these observations establishes a
universal escape theorem for the fully coupled dynamics.

## 6. Audit of the nonnegative-feature, partially collapsed trap

The supervisor subsequently proposed a different mechanism with orthogonal
inputs, periodic nonnegative first features, and a nonnegative second
activation. For this section take the concrete admissible choices

\[
 x_a=e_a,\qquad
 \phi_1(s)=\sin^2(\kappa s),\qquad
 \phi_2(s)=\frac{s^2}{1+s^2},\qquad
 y=(-a,-b,Y),\quad a,b,Y>0,
\]

where \(\kappa>0\) is fixed independently of width. Both activations have
bounded real first derivatives and are holomorphic on a common strip of width
less than one. Write \(u_a=\phi_1(A_{:a})\in[0,1]^n\). Unlike the
constant-collapse construction, only the two negative-target samples will
collapse.

### A valid local minimum and an open attracting neighborhood

Consider any parameter state with

\[
 u_1=u_2=0,\qquad f_3=Y,\qquad
 Q=W^\top\operatorname{diag}(w)W,
 \qquad u^\top Qu\ge\lambda\|u\|^2
       \quad\text{for all }u\ge0
\]

for some \(\lambda>0\). The last condition is strict copositivity with a
quantitative margin. At a fixed finite width it is stable under sufficiently
small changes of \(W,w\). The exact expansion

\[
 \frac1n\sum_iw_i\frac{(W_i u)^2}{1+(W_i u)^2}
 =\frac1n u^\top Qu
  -\frac1n\sum_iw_i\frac{(W_i u)^4}{1+(W_i u)^2}
\]

gives, for sufficiently small nonnegative \(u\), uniformly in a small
parameter neighborhood,

\[
 f(u)\ge\frac{\lambda}{4n}\|u\|^2\ge0.
\]

For example, the magnitude of the last sum before division by \(n\) is at
most \(\|w\|_\infty\|W\|_{\rm op}^4\|u\|^4\), which proves the
claim after shrinking the neighborhood. Thus

\[
 \mathcal L-\frac{a^2+b^2}{3}
 =\frac13\left(2af_1+f_1^2+2bf_2+f_2^2+(f_3-Y)^2\right)\ge0.
\]

This is a genuine local minimum, including when a few readouts are negative.
It is a manifold of minima, not a strictly isolated minimum.

It also has an open attracting neighborhood at every fixed width. Here is a
direct argument, avoiding an assumption that every local minimum attracts.
Let \(d_a\) be the displacement of \(A_{:a}\), for \(a=1,2\), from its
chosen vector of zero minima. Near those minima,

\[
 u_{aj}=\kappa^2d_{aj}^2+O(d_{aj}^4),\qquad
 d_{aj}\phi_1'(d_{aj})=2u_{aj}+O(u_{aj}^2).
\]

For \(B(u)=W^\top[w\odot\phi_2'(Wu)]\), the corresponding expansion is
\(B(u)=2Qu+O(\|u\|^3)\). Consequently, while the slow parameters
\(W,w,A_{:3}\) remain in a sufficiently small neighborhood preserving the
copositive margin,

\[
 \frac12\frac d{dt}\|d_a\|^2
 =-\frac23 r_a\sum_jd_{aj}\phi_1'(d_{aj})B_j(u_a)
 \le-c\|u_a\|^2,
\]

where \(c>0\) may depend on the fixed width and the chosen neighborhood;
\(r_1\ge a/2\), \(r_2\ge b/2\) there. This controls
\(\int_0^\infty\|u_a\|^2dt\) by a constant times
\(\|d_a(0)\|^2\). Moreover,
\(\|u_a\|^2\ge c_n\|d_a\|^4\), so \(d_a\to0\).

To close the neighborhood bootstrap, set \(e=f_3-Y\). The exact residual
equation has the form

\[
 \dot e=-k(t)e+g(t),\qquad
 k(t)\ge k_0>0,\qquad
 |g(t)|\le C(\|u_1\|^2+\|u_2\|^2).
\]

Indeed, the readout contribution alone bounds the third diagonal tangent
coefficient below, since \(f_3=Y>0\) ensures that the third feature vector is
nonzero. Cross coefficients from a negative sample to sample three are
\(O(\|u_a\|^2)\): the readout derivative for that sample is
\(O(\|u_a\|^2)\), its \(W\)-derivative is
\(O(\|u_a\|^2)\), and its \(A\)-derivative is orthogonal in input
coordinates to the third sample's derivative. Variation of constants yields

\[
 \int_0^\infty|e(t)|dt
 \le C\left(|e(0)|+
              \|d_1(0)\|^2+\|d_2(0)\|^2\right).
\]

The velocities of \(W,w,A_{:3}\) are bounded by
\(C(|e|+\|u_1\|^2+\|u_2\|^2)\). Their total displacement is therefore
small when the initial point is sufficiently close. This closes the bootstrap.
The negative columns tend to their zero minima, the other parameters converge,
and \(e\to0\). Thus every point in a sufficiently small open neighborhood
has

\[
 \lim_{t\to\infty}\mathcal L(t)=\frac{a^2+b^2}{3}>0.
\]

All constants in this argument are local, at fixed width. The proof supplies
no uniform Gaussian probability of entering this neighborhood.

### A positive Gaussian failure probability at every fixed width

The same activations give an explicit deterministic initial point on the
required zero-readout slice that enters such a basin. Set

\[
 W(0)=I_n,\qquad A_{:1}(0)=A_{:2}(0)=0,\qquad
 A_{:3}(0)=\frac{\pi}{4\kappa}\mathbf1,\qquad w(0)=0.
\]

Symmetry and uniqueness preserve the forms

\[
 W=I_n+\frac\beta n\mathbf1\mathbf1^\top,\qquad
 w=v\mathbf1,\qquad A_{:3}=\alpha\mathbf1,\qquad
 q=\sin^2(\kappa\alpha),\qquad z=(1+\beta)q.
\]

The two negative-sample columns stay zero, and the scalar equations are

\[
\begin{aligned}
 f_3&=v\phi_2(z),\qquad e_+=Y-f_3,\\
 \dot v&=\frac23e_+\phi_2(z),\\
 \dot\beta&=\frac23e_+v\phi_2'(z)q,\\
 \dot\alpha&=\frac23e_+v\phi_2'(z)(1+\beta)\phi_1'(\alpha).
\end{aligned}
\]

Starting from \(v=\beta=0\), \(q=1/2\), one has
\(v,\beta\ge0\), \(q\ge1/2\), and \(e_+\ge0\). The residual cannot
cross zero because its exact scalar equation is \(\dot e_+=-k(t)e_+\).
All contributions to \(\dot f_3\) are nonnegative, and the readout term
alone gives

\[
 \dot f_3\ge\frac23\phi_2(1/2)^2 e_+.
\]

Hence \(e_+\) decays exponentially. Also
\(0\le v\le Y/\phi_2(1/2)=5Y\);
\(\int e_+dt<\infty\) bounds the total increase in \(\beta\), and
\(\alpha\) stays in its initial monotone branch. The parameters converge
to a state with \(f_3=Y\), \(v_\infty>0\), and

\[
 Q_\infty=v_\infty W_\infty^\top W_\infty\succ0.
\]

This limiting point has the open attracting neighborhood proved above. At
some finite time the deterministic trajectory enters it. Continuous dependence
on initial \(A,W\), while keeping \(w(0)=0\), therefore produces an open
set of initial hidden parameters with the same positive terminal loss.
The canonical Gaussian law has a strictly positive density on every such open
set. Combining with Section 1 gives the following weaker, fully proved result:

> For the single fixed activation/data choice above, at every fixed width
> \(n\ge3\) there is a strictly positive Gaussian probability of strict
> initial descent, two moving hidden feature maps, and terminal loss
> \((a^2+b^2)/3>0\).

The probability supplied by this construction can depend on \(n\). It does
not prove the required positive lower bound uniform in all sufficiently large
widths. It does rule out a universal almost-sure fitting theorem at each
finite width for this activation class.

### An exact entropy identity for a possible uniform capture proof

For a single first-feature column \(u=\sin^2(\kappa A_{:a})\), away from
the measure-zero points with \(u_j=1\), define

\[
 V(u)=-\frac1n\sum_j\log(1-u_j),\qquad
 R(u)=\frac1n\sum_iw_i z_i\phi_2'(z_i),\quad z=Wu.
\]

Since \((\phi_1')^2=4\kappa^2u(1-u)\), direct differentiation gives

\[
 \dot u_j=-\frac{8\kappa^2}{3}r_a u_j(1-u_j)B_j(u),
 \qquad
 \dot V=-\frac{8\kappa^2}{3}r_aR(u).
\]

A uniform radial lower bound
\(R(u)\ge cY\|u\|^2/n\) on the nonnegative cube would therefore bound
the integrated mean squared negative-sample feature size. The initial entropy
has finite expectation under the Gaussian first-layer initialization; its
logarithmic singularities at periodic maxima are integrable. This identity
handles slow first coordinates near maxima at the level of an average. It
does not by itself bound each second-layer readout or preserve copositivity.

### The unresolved Gaussian-tail obstruction

The claim that rare negative heads are bounded in magnitude by \(a+b\)
does not follow from boundedness of \(\phi_2\). The latter bounds only
the instantaneous velocity:

\[
 \dot w_i=-\frac23\left[
       (a+f_1)\phi_2(z_{i1})+(b+f_2)\phi_2(z_{i2})
       +(f_3-Y)\phi_2(z_{i3})\right].
\]

It gives no uniform bound on its time integral. Since \(\phi_2(z)\to1\)
as \(|z|\to\infty\), a row with a very large projection on a negative
sample's initial features can remain saturated much longer than typical rows
as those features shrink. Its readout then continues decreasing at a rate of
order \(a\) or \(b\). For example, in the diagnostic prescribed path
\(z(t)=R/(1+ct)\), \(R,c>0\), substitution gives the exact identity

\[
 \int_0^\infty\phi_2(z(t))dt
 =\frac Rc\int_0^R\frac{\phi_2(s)}{s^2}ds
 =\frac Rc\arctan R.
\]

This grows linearly in \(R\). The same obstruction remains for a
nonnegative bump activation: if it is positive on any fixed interval in
\((0,\infty)\), the first integral is bounded below by a positive constant
times \(R\) for all sufficiently large \(R\). Large rows enter that
interval later but dwell there longer. The algebraic path is motivated by the
quadratic zero of each activation: near the trap, first-parameter gradient
flow is cubic, so the first feature itself typically decays as \(1/t\).
This example diagnoses the missing estimate; it is not asserted to be the
actual coupled trajectory.

One unusually negative readout can already destroy copositivity. For a
Gaussian row \(W_i\), testing with \(u=(W_i)_+\) gives
\(W_i u=\|(W_i)_+\|^2\), typically about \(1/2\), whereas the aggregate
quadratic contribution of ordinary positive readouts of size \(Y\) is of
order \(Y\). A negative readout of magnitude much larger than \(Y\)
therefore cannot simply be ignored because its fraction of all rows is small.
Dependencies between the trained weights and this test vector must be handled
in any quantitative version of that heuristic.

For fixed \(\kappa\), very large but fixed Gaussian projections have very
small positive probability; arbitrarily large widths eventually contain them.
The mechanism needs either a uniform bound on their cumulative negative
readout drift, or a proof that their backreaction removes the saturation before
they invalidate the required cone. Neither was proved here. This is a major
gap in the uniform capture argument, not a refutation of the positive-loss
existence conjecture or of the local trap established above.

## 7. Exact fast scaling and a stronger finite-frequency head-growth bound

This section analyzes the supervisor's fast-flow observation. Continue with
\(X=I_3\), \(\phi_1(A)=g(\kappa A)\), \(0\le g\le1\), and
\(0\le\phi_2\le1\). Let \(H=\phi_2(Wg(\theta))\), with columns
indexed by the samples. Set

\[
 s=\kappa t,\qquad v=\kappa w,\qquad \theta=\kappa A,
 \qquad e=y-f,\qquad f=\frac1{\kappa n}H^\top v.
\]

Primes in the next display denote derivatives with respect to \(s\). For
\(q_e(\theta,W)=2He/3\), with \(e\) held fixed when differentiating,
the **exact** transformed equations are

\[
 v'=q_e,\qquad
 \theta'=D_\theta q_e^\top v,\qquad
 W'=\frac1{\kappa^2n}D_Wq_e^\top v.
\]

On a fixed fast interval, the formal leading system fixes \(W\), replaces
\(e\) by \(y\), and writes \(q=2Hy/3\). Then

\[
 v'=q(\theta),\qquad \theta'=Dq(\theta)^\top v,
 \qquad v''=Dq(\theta)Dq(\theta)^\top v.
\]

For \(R_v=\|v\|>0\),

\[
 R_v''=
 \frac{\|v'\|^2-(R_v')^2+\|Dq^\top v\|^2}{R_v}\ge0.
\]

Since \(v(0)=0\), its right derivative is
\(R_v'(0+)=\|q(\theta(0))\|\), so

\[
 \|v(s)\|\ge s\|q(\theta(0))\|.
\]

For \(y=(-a,-b,Y)\), the same leading system has the componentwise bounds

\[
 -\frac23(a+b)s\le v_i(s)\le\frac23Ys.
\]

These statements are exact for the leading system. The initialization
\(\theta(0)=\kappa A(0)\) itself depends on \(\kappa\); a literal
pathwise \(\kappa\to\infty\) limit cannot silently assume that these
phases converge. The full-flow bound below avoids that issue and the need for
a phase-trajectory approximation.

### Full-flow identity

Let \(\eta\) collect all hidden parameters in physical time, and let
\(M\) be their constant positive mobility matrix. Thus \(M\) assigns
mobility \(n\) to \(A\) and mobility one to \(W\). Define

\[
 B_e=D_\eta(2He/3),
\]

again differentiating with \(e\) held fixed. The exact flow satisfies

\[
 \dot w=\frac23He,\qquad
 \dot\eta=\frac1nMB_e^\top w,\qquad
 \ddot w=\frac1nB_eMB_e^\top w-\frac23H\dot f.
\]

Consequently, writing \(R=\|w\|\) and \(F=\|f\|^2\),

\[
 R''\ge-\frac n{3R}F'.
\]

Only nonnegative terms were dropped: the transverse readout acceleration and
the squared hidden gradient. Since every entry of \(H\) lies in \([0,1]\),

\[
 F\le\frac{3R^2}{n}.
\]

On any initial interval where \(R'\ge0\), integrate the differential
inequality by parts from zero. The boundary term \(F/R\) vanishes at zero
because it is \(O(R)\). This gives

\[
 R'(t)\ge R'(0+)-\frac n3\frac{F(t)}{R(t)}
       -\frac n3\int_0^t\frac{F(s)R'(s)}{R(s)^2}ds
 \ge R'(0+)-2R(t).
\]

Define

\[
 D=\frac23\|H(0)y\|>0,\qquad
 K=\frac2{\sqrt3}\|y\|,\qquad
 T_0=\frac{D}{2K\sqrt n}.
\]

Loss monotonicity gives \(\|e(t)\|\le\|y\|\), so
\(\|\dot w\|\le K\sqrt n\) and \(R(t)\le K\sqrt n\,t\).
At a first time with \(R'=0\), the preceding lower bound requires
\(R\ge D/2\), and hence that time is at least \(T_0\). Therefore, for
every \(0<t<T_0\),

\[
 R'(t)>0,\qquad
 \frac{\|w(t)\|}{\sqrt n}
 \ge\frac{D}{2\sqrt n}(1-e^{-2t}).
\]

This result is exact for every finite \(\kappa\), and holds regardless of
how quickly the phases move. It does not require a bound on hidden derivatives
or on \(\|W\|\).

### Headwise bounds and the resulting fraction estimate

For each sample, \(|f_a(t)|\le R(t)/\sqrt n\le Kt\). Integrating the
componentwise readout equation therefore gives

\[
 -\left[\frac23(a+b)t+Kt^2\right]
 \le w_i(t)\le\frac23Yt+Kt^2.
\]

Put

\[
 A_t=\frac23(a+b)+Kt,\quad B_t=\frac23Y+Kt,\quad
 d_t=\frac{D}{2\sqrt n\,t}(1-e^{-2t}).
\]

For any threshold \(0\le\beta<B_t\), let \(p_t\) be the fraction of
heads with \(w_i(t)\ge\beta t\), and put
\(m_t^2=\max\{A_t^2,\beta^2\}\). Provided \(m_t<B_t\), the norm
bound and headwise caps imply

\[
 p_t\ge
 \max\left\{0,\frac{d_t^2-m_t^2}{B_t^2-m_t^2}\right\}.
\]

Indeed, the remaining heads have squared magnitude at most \(m_t^2t^2\),
whereas every head has squared magnitude at most \(B_t^2t^2\). If
\(D/\sqrt n\) is close to \(2Y/3\), \((a+b)/Y\) is small, and
\(t\) is small, this lower bound is close to one for a fixed threshold
\(\beta\) below \(2Y/3\).

The same energy bound controls second-layer movement. If
\(L_2=\|\phi_2'\|_\infty\), then

\[
 \|\dot W(t)\|_F
 \le\frac{2\sqrt3}{3}L_2\|y\|\frac{R(t)}{\sqrt n},
 \qquad
 \|W(t)-W(0)\|_F
 \le\frac23L_2\|y\|^2t^2.
\]

These bounds can support an early copositivity argument if a suitable uniform
Gaussian row-deletion estimate is separately established. They do not control
the long-time negative-head tails discussed in Section 6.

### Limitation for the unscaled rational activation

The norm argument forces a large positive fraction only if the **second**
features initially have squared average near one. First features near one do
not suffice for \(\phi_2(z)=z^2/(1+z^2)\). In fact,

\[
 \phi_2(z)^2\le\frac{z^2}{4}.
\]

The conditional initial preactivation variance is
\(\sigma^2=\|u_3(0)\|^2/n\le1\), so
\(\mathbb E\phi_2(\sigma G)^2\le1/4\), with \(G\sim N(0,1)\).
Thus, in the dominant-label regime, the initial-tangent norm lower bound alone
cannot force a positive-head fraction exceeding one half for this activation.
It only carries information of order at most one quarter through the squared
norm estimate. The true positive fraction may be much larger; the estimate
does not certify it.

Rescaling the second activation is an admissible possible repair of this
specific early estimate:

\[
 \phi_{2,\varepsilon}(z)=\frac{z^2}{\varepsilon^2+z^2},\qquad
 \mathbb E\phi_{2,\varepsilon}(\sigma G)^2
 \ge1-\sqrt{2\pi}\,\frac\varepsilon\sigma.
\]

To verify the bound, use
\(1-\phi_{2,\varepsilon}^2\le2\varepsilon^2/(\varepsilon^2+z^2)\),
bound the Gaussian density by \(1/(\sigma\sqrt{2\pi})\), and integrate
\(\varepsilon^2/(\varepsilon^2+z^2)\) over the real line. Here
\(\varepsilon>0\) must remain fixed independently of width; its smaller
holomorphic strip and larger derivative bound must also be retained. This
repair addresses only the early positive-fraction certificate.

## 8. Angular attraction without copositivity

The supervisor asked whether a collapsed state can attract an open sector even
when rare negative heads make its quadratic form noncopositive. The exact
reduced system to analyze is

\[
 \dot u_i=-u_i(Su)_i,\qquad u_i>0,
\]

for a fixed real symmetric matrix \(S\). A common positive scalar factor in
the vector field only changes time. This is the leading negative-sample
feature flow near a nondegenerate zero of \(\sin^2\), when the remaining
network parameters are treated as fixed. It is not a closed exact equation
for the full neural network.

### Exact radial and angular equations

Write

\[
 \rho=\sum_i u_i,\qquad p=u/\rho\in\Delta,
 \qquad \Delta=\{p\ge0:\mathbf1^\top p=1\},
 \qquad F(p)=p^\top Sp.
\]

With angular time \(d\tau/dt=\rho\), direct differentiation gives

\[
 \frac{d\rho}{d\tau}=-\rho F(p),\qquad
 \frac{dp_i}{d\tau}=-p_i\bigl((Sp)_i-F(p)\bigr),
\]

and

\[
 \frac d{d\tau}\frac{F(p)}2
 =-\sum_i p_i\bigl((Sp)_i-F(p)\bigr)^2\le0.
\]

If the angular trajectory tends to an equilibrium \(p_*\) with
\(F(p_*)>0\), then \(\rho\to0\), physical time tends to infinity, and

\[
 \rho(t)\sim\frac1{F(p_*)t},\qquad u(t)\to0.
\]

For the last asymptotic, integrate
\(d(1/\rho)/dt=F(p(t))\). A strict local minimum on its support face,
with strictly positive transverse KKT margins, has an open angular basin: its
face Hessian gives strictly negative linearized angular eigenvalues, while an
inactive coordinate has eigenvalue \(F(p_*)-(Sp_*)_i<0\). Equivalently,
a sufficiently small potential sublevel neighborhood contains no other
equilibrium and traps the decreasing angular potential. Thus copositivity of
\(S\) is sufficient but not necessary for an open basin of \(u=0\).

### Explicit rank-one counterexample

Take

\[
 g=(1/2,-2)^\top,\qquad
 S=I-gg^\top=
 \begin{pmatrix}3/4&1\\1&-3\end{pmatrix}.
\]

The nonnegative direction \(e_2\) has negative quadratic value \(-3\).
Nevertheless, \(p=e_1\) is a strict local minimum on the simplex with
value \(3/4\); its inactive derivative margin is
\(S_{21}-S_{11}=1/4>0\).

The open attracting cone can be verified without a stability theorem. For
\(z=u_2/u_1\),

\[
 \dot u_1=-u_1^2(3/4+z),\qquad
 \dot z=u_1z(4z-1/4).
\]

If \(0<z(0)<1/16\), then \(z\) decreases and stays in that interval.
Comparison bounds give \(u_1\asymp1/t\), so
\(\int_0^\infty u_1dt=\infty\). Since
\(d\log z/dt\le-(1/4-4z(0))u_1\), one has \(z\to0\). Therefore
both coordinates tend to zero. This is an open basin even though the origin
is not a local minimum of the underlying quartic first-parameter loss.

### A balanced large Gaussian spike does not have this rescue in the
isotropic model

**Proposition.** Let
\(S=\alpha I-Lgg^\top\), with \(\alpha,L>0\). If

\[
 L\|g_+\|^2>\alpha,\qquad L\|g_-\|^2>\alpha,
\]

then \(F(p)=p^\top Sp\) has no positive-valued local minimum on the
simplex. Here \(g_+\) and \(g_-\) are the componentwise positive and
negative parts, with \(g_-\ge0\).

**Proof.** Suppose a local minimum has support \(J\), size \(k\), value
\(F>0\), and let \(m=g^\top p\). KKT conditions give

\[
 \alpha p_j-Lmg_j=F\quad(j\in J),\qquad
 -Lmg_i\ge F\quad(i\notin J).
\]

If \(m\ne0\), the inactive condition forces every coordinate having the
same sign as \(m\) to belong to \(J\). Hence, with
\(H=\sum_{j\in J}g_j^2\), one has \(LH>\alpha\). Put
\(G=\sum_{j\in J}g_j\). Summing the active equations and their products
with \(g_j\) gives

\[
 m(\alpha-LH)=FG,\qquad
 F=\frac{\alpha(\alpha-LH)}
          {k(\alpha-LH)+LG^2}.
\]

Because the numerator is negative and \(F>0\), the denominator is
negative. But the eigenvalue of the face Hessian along the projection of
\(g_J\) onto \(\mathbf1_J^\perp\) is

\[
 \alpha-L\left(H-\frac{G^2}{k}\right)
 =\frac{k(\alpha-LH)+LG^2}{k}<0,
\]

contradicting local minimality. If \(m=0\), the inactive KKT condition is
impossible, so the support is full. The active equations then give uniform
\(p\) and \(\sum_i g_i=0\); thus \(g\) is a feasible tangent direction
with negative curvature, again a contradiction. \(\square\)

For independent \(g_i\sim N(0,1/n)\), each sign-part squared norm tends
in probability to \(1/2\), by the law of large numbers. Therefore every
fixed \(L>2\alpha\) satisfies the proposition's hypotheses with
probability tending to one. This rules out the positive-angular-minimum
mechanism in that model; it is not by itself a classification of every
degenerate angular trajectory.

### An independent Wishart model also loses positive angular minima for
sufficiently large spikes

Here is a corresponding statement retaining a random positive Gram matrix.
Let

\[
 S=G^\top G-Lgg^\top,
 \qquad G\in\mathbb R^{(n-1)\times n},\quad g\in\mathbb R^n,
\]

with all entries independent \(N(0,1/n)\). For any fixed
\(L>2.5\times10^6\), the probability that \(p^\top Sp\) has a
positive-valued local minimum on the simplex tends to zero exponentially in
\(n\). The numerical constant is intentionally crude.

The proof has two elementary parts. First,
\(\|G^\top G\|_{\rm op}\le100\) with probability tending to one
exponentially. A direct proof uses \(1/4\)-nets of the two unit spheres,
each of cardinality at most \(9\) to the corresponding dimension. The
operator norm is at most twice the maximum bilinear form on these nets. Each
fixed bilinear form is \(N(0,1/n)\); a Gaussian tail bound at five and a
union bound prove the stated norm bound.

Also, with exponentially high probability, every coordinate subset
\(J\) of size at least \(n/5\) satisfies

\[
 \sum_{j\in J}(g_j-\bar g_J)^2\ge\frac1{25000},
 \qquad \bar g_J=\frac1{|J|}\sum_{j\in J}g_j.
\]

To verify this uniformly, put \(Z_j=\sqrt n g_j\). The probability that
any interval of length \(1/25\) contains at least \(n/10\) sample
points is exponentially small. Anchor the interval at its leftmost sample;
conditional on that sample, each other point lies in it with probability at
most \((1/25)/\sqrt{2\pi}<0.016\). Union over the anchor and the
\(n/10-1\) other points gives an exponentially small bound. Consequently,
for any \(J\) of size at least \(n/5\), at least \(n/10\) of its
points lie outside the interval of radius \(1/50\) centered at its own
sample mean. Dividing the resulting squared deviations by \(n\) gives
\((1/10)(1/50)^2=1/25000\).

On these two high-probability events, a local minimum cannot have support
\(J\) of size at least \(n/5\). Indeed, set
\(d=g_J-\bar g_J\mathbf1_J\), a tangent direction on that face. Then

\[
 d^\top S_{JJ}d
 \le100\|d\|^2-L\|d\|^4<0.
\]

Second, consider a fixed smaller support \(J\). Its stationary candidate is
almost surely unique:

\[
 p_J=\frac{S_{JJ}^{-1}\mathbf1_J}
            {\mathbf1_J^\top S_{JJ}^{-1}\mathbf1_J},
 \qquad F=\frac1{\mathbf1_J^\top S_{JJ}^{-1}\mathbf1_J}.
\]

The exceptional singular matrices and zero denominators form nontrivial
algebraic zero sets and have Gaussian probability zero. Condition on the
active columns \(G_J,g_J\), which determine this candidate. For each
inactive coordinate \(i\),

\[
 (Sp)_i=G_i^\top(G_Jp_J)-Lg_i(g_J^\top p_J)
\]

is a centered Gaussian, independently across the inactive indices. If
\(F>0\), the probability that every inactive KKT inequality
\((Sp)_i\ge F\) holds is at most \(2^{-(n-|J|)}\). Thus the union
bound over all \(|J|\le n/5\) is at most

\[
 (n+1)\exp\left\{n\left[
 h(1/5)-\frac45\log2\right]\right\},
 \qquad
 h(q)=-q\log q-(1-q)\log(1-q).
\]

The exponent in brackets is approximately \(-0.0541\). This proves the
claim. The same argument accommodates finitely many independent Gaussian
negative spikes if one coefficient exceeds the stated threshold and enough
positive rows remain for the small active submatrices to have full rank.

This theorem is for independent Gaussian columns with fixed readout
coefficients. Learned readouts and weights depend on the same Gaussian data;
the conditional independence in the inactive KKT step is then unavailable.
It cannot be imported as a theorem about the canonical trained network.

### Why the positive Gram part still matters

For an arbitrary positive definite \(P\), both signs of a rank-one spike
can admit negative directions while a positive angular local minimum remains.
For example, take

\[
 P=\begin{pmatrix}
 1/10&1/5&1/5\\
 1/5&10&0\\
 1/5&0&10
 \end{pmatrix},\qquad
 g=(0,1,-1)^\top,\qquad L=11.
\]

The Schur complement \(1/10-2(1/5)^2/10=0.092\) proves \(P\succ0\).
For \(S=P-Lgg^\top\), both \(e_2,e_3\) have value \(-1\), but
\(e_1\) is a strict local simplex minimum of value \(1/10\), with both
inactive gradients \(1/5>1/10\).

There is also an exact common-mode identity. Replacing \(S\) by

\[
 S+\frac\beta n\mathbf1\mathbf1^\top
\]

does not change the angular replicator vector field at all, since it adds
\(\beta/n\) to both \((Sp)_i\) and \(F(p)\). It shifts every angular
equilibrium's radial value by \(\beta/n\). Thus the sign controlling
collapse cannot be inferred solely from the angular phase portrait. A
width-dependent sign near a tuned limiting value remains a logical
possibility, but no such tuning or capture mechanism was established for the
canonical network.

The concrete conclusion is two-sided: angular attraction can indeed rescue a
noncopositive trap, as the explicit two-coordinate example proves, but a large
balanced Gaussian spike obstructs this rescue in the isotropic model and in
the independent Wishart model above. The trained dependence and the actual
angular basin selected by the Gaussian first features remain the missing
bridges to the proposed neural-network construction.

## 9. Exact parameter cells and nonlinear balance invariants

This section answers the later question whether an exact parameter invariant
could obstruct interpolation from the zero-readout initialization. The results
are label independent, concern the full coupled canonical flow, and do not
assume frozen features.

### Orthogonal inputs: exact first-column balances

Take \(x_a=e_a\), and write \(u_a=\phi_1(A_{:a})\) and
\(B_a=W^\top[w\odot\phi_2'(Wu_a)]\). Then

\[
 \dot A_{ja}=-\frac23r_a\phi_1'(A_{ja})B_{ja}.
\]

Every hyperplane \(A_{ja}=c\) with \(\phi_1'(c)=0\) is invariant.
The full parameter vector field is locally Lipschitz, so uniqueness prevents
an initially interior coordinate from reaching or crossing such a hyperplane
at finite time. Consequently each coordinate remains in its initial connected
component of \(\{z:\phi_1'(z)\ne0\}\). Boundary convergence as
\(t\to\infty\) is possible and is essential to Section 6.

On any such component define a primitive \(\Psi\) by

\[
 \Psi'(z)=\frac{2\phi_1(z)}{\phi_1'(z)}.
\]

Different components may use different additive constants. For each first
neuron \(j\), the exact conserved quantity is

\[
 C_j=\sum_{a=1}^3\Psi(A_{ja})-n\|W_{:j}\|^2.
 \tag{9.1}
\]

Indeed, both summands have the same derivative:

\[
 \frac{d}{dt}\sum_a\Psi(A_{ja})
 =-\frac43\sum_a r_a\phi_1(A_{ja})B_{ja}
 =n\frac{d}{dt}\|W_{:j}\|^2.
\]

This identity holds for every second activation and every label vector. For
the periodic activation used in Section 6,

\[
 \phi_1(z)=\sin^2(\kappa z),\qquad
 \Psi(z)=-\frac1{\kappa^2}\log|\cos(\kappa z)|.
\]

This primitive is nonnegative, extends continuously to the zero minima of
\(\phi_1\), and diverges at its maxima. Hence

\[
 \|W_{:j}(t)\|^2\ge
 \|W_{:j}(0)\|^2-\frac1n\sum_a\Psi(A_{ja}(0)).
 \tag{9.2}
\]

Thus a first column cannot lose an arbitrary amount of its initial squared
norm. This is a genuine constraint on coupled hidden training. It does not
give the sign of a learned quadratic form such as
\(W^\top\operatorname{diag}(w)W\).

Neither these balances nor the coordinate cells can exclude interpolation.
Almost surely the initial second-feature matrix \(H_0\) has rank three by
Section 1. Keep \(A=A_0,W=W_0\) and set

\[
 w_*=nH_0(H_0^\top H_0)^{-1}y.
\]

This fits the labels and preserves all the values in (9.1), as well as every
initial first-coordinate cell. The continuous path
\((A_0,W_0,sw_*)\), \(0\le s\le1\), stays in their common level set.
This is a reachability statement inside the invariant set, not a claim that
gradient flow follows that path.

The same coordinate-cell argument does not apply to second preactivations.
For orthogonal data their exact derivative is

\[
 \dot z_{ia}=-\frac{2w_i}{3n}\sum_b r_b\phi_2'(z_{ib})
                       u_b^\top u_a
 -\frac23r_a\sum_jW_{ij}\phi_1'(A_{ja})^2 B_{ja}.
\]

At \(\phi_2'(z_{ia})=0\), the terms with \(b\ne a\) need not
vanish. For instance, set \(r_a=0\) and choose one other nonzero residual
with \(w_i\phi_2'(z_{ib})u_b^\top u_a\ne0\). Hence a critical
level of \(\phi_2\) is not an invariant preactivation surface in the
full architecture. Any proposed second-layer cell trapping requires an
additional coupled argument.

### Classification of the standard quadratic balance ansatz

There is a useful precise obstruction to extending (9.1) to an ordinary
matrix balance involving the readout. Let \(C,E\) be fixed symmetric
\(n\times n\) matrices and consider

\[
 I(A,W,w)=F(A)-n\operatorname{tr}(W^\top WC)+w^\top Ew,
 \tag{9.3}
\]

where \(F\) is twice continuously differentiable on a product of regular
first-coordinate cells. Suppose (9.3) is a first integral of the canonical
flow for every label vector and every parameter point in that product, with
\(W,w\) unrestricted. If both activations are nonaffine and satisfy the
analyticity and bounded-derivative contract, then

\[
 E=0,\qquad C\text{ is diagonal},\qquad
 F(A)=\sum_j C_{jj}\sum_a\Psi(A_{ja})+\text{constant}.
 \tag{9.4}
\]

Thus within this ansatz the quantities (9.1) are the complete family.

To prove the claim, fix a sample \(a\), put

\[
 t_a=\phi_1'(A_{:a})\odot\nabla_{A_{:a}}F-2Cu_a,
 \qquad z=Wu_a,
\]

and equate the coefficient of \(r_aw_i\) in \(\dot I\). Since the
labels are arbitrary, conservation is equivalent to

\[
 \phi_2'(z_i)W_{i:}t_a+2(E\phi_2(z))_i=0
 \quad\text{for every }i,a,A,W.
 \tag{9.5}
\]

Choose \(A\) with \(u_a\ne0\). Varying another row \(W_{k:}\),
\(k\ne i\), changes only its term in the second summand of (9.5).
Nonconstancy of \(\phi_2\) gives \(E_{ik}=0\). Now vary \(W_{i:}\)
while fixing \(W_{i:}u_a\). On the open set where
\(\phi_2'\ne0\), (9.5) implies \(t_a=\lambda_a u_a\). Therefore

\[
 \lambda_a z\phi_2'(z)+2E_{ii}\phi_2(z)=0
 \quad\text{for every real }z.
\]

If \(E_{ii}\ne0\), then \(\lambda_a\ne0\), and analyticity at
zero forces \(\phi_2\) to be a single monomial: compare coefficients
in \(z\phi_2'=p\phi_2\). A nonconstant such monomial with a bounded
real derivative is linear, contradicting the activation assumption. Hence
\(E=0\), after which (9.5) gives \(t_a=0\). In coordinates,

\[
 \partial_{A_{ja}}F
 =\frac{2\sum_k C_{jk}\phi_1(A_{ka})}{\phi_1'(A_{ja})}.
\]

Equality of mixed partial derivatives for \(j\ne k\) requires

\[
 C_{jk}\left[\phi_1'(A_{ka})^2-
                    \phi_1'(A_{ja})^2\right]=0.
\]

Independent variation of the two coordinates forces \(C_{jk}=0\):
otherwise \(\phi_1'^2\) is constant on an interval, and analyticity
makes \(\phi_1\) affine globally. Integration gives (9.4).

This classification does not exclude nonquadratic invariants, mixed terms
involving several parameter blocks, or first integrals specific to the one
fixed label vector. It rules out a natural direct extension of familiar
linear-network matrix balances under the stated nonlinear activation contract.

### Rank-two inputs obstruct the underlying neuron-scaling symmetry

Suppose the three inputs span a two-dimensional plane. Their unique linear
relation, up to scale, is \(\sum_a\lambda_ax_a=0\). Every
\(\lambda_a\ne0\), because no pair is parallel. Moreover
\(\sum_a\lambda_a\ne0\): three distinct points on a unit circle
are affinely independent, since a line meets that circle in at most two
points.

A first neuron has preactivation triple
\(z=(a^\top x_1,a^\top x_2,a^\top x_3)\), satisfying
\(\lambda^\top z=0\). A local infinitesimal parameter change that
scales all three first features at the same nonzero rate would require,
after normalizing that rate,

\[
 \delta z_a=\frac{\phi_1(z_a)}{\phi_1'(z_a)},\qquad
 \sum_a\lambda_a\frac{\phi_1(z_a)}{\phi_1'(z_a)}=0.
 \tag{9.6}
\]

Assume such a scaling field exists on a nonempty open subset of the
preactivation plane where all three derivatives are nonzero. Write
\(q=\phi_1/\phi_1'\), substitute
\(z_3=-(\lambda_1z_1+\lambda_2z_2)/\lambda_3\), and differentiate
(9.6) once in each free coordinate. This gives
\((\lambda_1\lambda_2/\lambda_3)q''(z_3)=0\). Thus
\(q(z)=az+b\) on an interval, and analytic continuation of
\(\phi_1=(az+b)\phi_1'\) makes that identity global. Substitution
back into (9.6) yields \(b\sum_a\lambda_a=0\), so \(b=0\).
Analyticity at zero and the bounded real derivative then force
\(\phi_1\) to be linear, as above. A nonlinear admissible first
activation therefore has no such local feature-scaling symmetry.

The concrete outcome of this route is an exact nonlinear conservation law
for orthogonal data, together with two limitations on using it for failure.
Its invariant level sets already contain interpolating readouts, and the
standard matrix-balance extension cannot add a readout constraint. Rank-two
geometry removes even the associated first-neuron scaling symmetry. No new
width-uniform failure mechanism is proved here; nonquadratic or
label-dependent invariants remain outside this audit.

## 10. Quartic maximum, angular attraction, and a coupled escape obstruction

The supervisor proposed a further candidate with

\[
 x_1=(c,s,0),\quad x_2=(c,-s,0),\quad x_3=(1,0,0),\qquad
 c=\cos\theta,\ s=\sin\theta,\quad 0<\theta<\pi/3,
\]

\[
 \phi_1(z)=\frac1{1+z^4},\qquad
 y=(Y+a,Y+a,Y-2a),\quad a,Y>0.
\]

This first activation is holomorphic on every strip narrower than
\(1/\sqrt2\), is real on the real axis, and has a bounded derivative.
Write the two relevant coordinates of first row \(j\) as \((u_j,v_j)\);
its third coordinate never moves. At \(u_j=v_j=0\) for all rows, define

\[
 f_0(W,w)=\frac1n w^\top\phi_2(W\mathbf1),\qquad
 B=W^\top[w\odot\phi_2'(W\mathbf1)].
\]

If \(f_0=Y\), the residual is
\(r_*=(-a,-a,2a)\), and the loss is \(\mathcal L_*=2a^2\).
All parameter velocities vanish there. The leading loss variation from row
\(j\) is

\[
 \frac{4aB_j}{3n}
 \left[-(1-c^4)u_j^4+6c^2s^2u_j^2v_j^2+s^4v_j^4\right].
 \tag{10.1}
\]

Thus the collapsed point is a saddle, but its angular geometry can support
an open attracting sector.

### A local attraction theorem when every coefficient is positive

Fix finite parameters \((W_*,w_*)\) with
\(f_0(W_*,w_*)=Y\), \(B_j(W_*,w_*)>0\) for every \(j\), and
\(\phi_2(W_*\mathbf1)\ne0\). Then the full coupled canonical flow
has an open set of nearby points with nonzero first features that converges
to a constant predictor of value \(Y\), with loss \(2a^2\). More
precisely, for every sufficiently small fixed

\[
 0<\delta<\sqrt{\frac{4c^2-1}{1+4c^2}},
\]

there is such a set inside the product of cones
\(0<|u_j|<\delta|v_j|\), with all \(|v_j|\) small. Allowing
\(u_j=0\) gives the corresponding closed trapping cones. The set of
allowed \((W,w)\) is open around \((W_*,w_*)\), subject only to
small initial common prediction error.

Here is a direct coupled proof. At the reference residual and fixed
coefficients, put
\(d=1-c^4\), \(b=3c^2s^2\), \(h=s^4\), and
\(k_j=16aB_j/3>0\). The leading first-row equations are

\[
 \dot u_j=k_j u_j(du_j^2-bv_j^2),\qquad
 \dot v_j=-k_j v_j(bu_j^2+hv_j^2).
 \tag{10.2}
\]

For \(q_j=u_j/v_j\),

\[
 \dot q_j=k_jq_jv_j^2
 \left[(d+b)q_j^2-(b-h)\right].
 \tag{10.3}
\]

The critical ratio in the theorem is exactly
\(\sqrt{(b-h)/(d+b)}\). Thus both cone boundaries point strictly
inward, and the radial derivative is strictly negative there.

These statements survive the coupled remainders. Let
\(e=f_0(W,w)-Y\), \(R_j^2=u_j^2+v_j^2\), and
\(S_4=\sum_jR_j^4\). On a fixed small neighborhood of
\((W_*,w_*)\), analyticity and
\(\phi_1(p)=1-p^4+O(p^8)\) give

\[
 r_a=r_{*a}+e+O(S_4),\qquad
 B_{ja}=B_j+O(S_4),
\]

where
\(B_{ja}=[W^\top(w\odot\phi_2'(W\phi_1(Ax_a)))]_j\).
Consequently the error in each equation (10.2) is bounded by
\(C(|e|+S_4)R_j^3\). The constants may depend on the fixed width,
the reference point, and \(\theta\). For sufficiently small
\(|e|+S_4\), the cone remains invariant and

\[
 -C R_j^4\le\frac d{dt}R_j^2\le-c_0R_j^4,
 \qquad
 \int_0^\infty S_4(t)\,dt\le C\sum_jR_j(0)^2.
 \tag{10.4}
\]

At exact collapse the \((W,w)\) equations are the gradient flow of
\(e^2\). Their perturbations have size \(O(S_4)\). Thus

\[
 \dot e=-\lambda(W,w)e+O(S_4),\qquad
 \lambda(W,w)=\frac2n\left[
 \|\phi_2(W\mathbf1)\|^2+
 \|w\odot\phi_2'(W\mathbf1)\|^2\right]>0,
\]

and
\(\|\dot W\|_F+\|\dot w\|\le C(|e|+S_4)\). Hence

\[
 \int_0^\infty |e(t)|\,dt+
 \int_0^\infty(\|\dot W\|_F+\|\dot w\|)\,dt
 \le C\left[|e(0)|+\sum_jR_j(0)^2\right].
\]

Choosing the initial quantities small closes the neighborhood bootstrap,
preserves every \(B_j>0\), and proves convergence of \(W,w\),
\(R_j\to0\), and \(e\to0\). This proves the local theorem.
Reference points satisfying its assumptions exist for a nonlinear second
activation: for instance, take
\(\phi_2(z)=z+\varepsilon\tanh z\), \(\varepsilon>0\),
\(W_*=I\), and \(w_*=[Y/\phi_2(1)]\mathbf1\).

This theorem supplies a coupled attracting saddle sector, but it does not
prove capture from the required slice \(w(0)=0\), nor a probability
bound uniform in width.

### Negative coefficients: the frozen infinity branch and why it fails to lift

For \(B_j<0\), (10.2) has

\[
 \dot v_j=|k_j|v_j(bu_j^2+hv_j^2).
\]

Thus in the frozen leading system any \(v_j\ne0\) grows in absolute
value. The horizontal axis can approach zero, but it is angularly unstable;
there is no open collapse sector for such a row.

There is an apparent alternative at infinity. For a large row
\((u,v)\), the leading correction to the constant loss is

\[
 \frac{2aB_j}{3n}
 \left[-(cu+sv)^{-4}-(cu-sv)^{-4}+2u^{-4}\right].
 \tag{10.5}
\]

For \(B_j<0\), (10.5) is positive on the horizontal axis. It has a
strict angular minimum there: writing \(q=v/u\), the coefficient after
normalizing by \((u^2+v^2)^{-2}\) is a positive multiple of

\[
 (1+q^2)^2\left[(c+sq)^{-4}+(c-sq)^{-4}-2\right],
\]

whose value at zero is positive and whose quadratic coefficient is
\(4(c^{-4}-1)+20s^2c^{-6}>0\). The frozen gradient system therefore
has an open angular basin with radius growing like \(t^{1/6}\).

That frozen calculation is not a coupled trapping theorem. The corresponding
first features decay only as \(t^{-2/3}\), so their contribution to
\(W,w\) drift need not be integrable. More decisively, the full network
has the following exact identity, valid for arbitrary inputs, labels, and
second activation:

\[
 E_j=\|A_{j:}\|^2+4n\|W_{:j}\|^2,\qquad
 \dot E_j=-\frac{16}{3}\sum_a r_a B_{ja}h_{ja}^2,
 \quad h_{ja}=\phi_1(A_{j:}x_a).
 \tag{10.6}
\]

Indeed, \(p\phi_1'(p)=-4\phi_1(p)[1-\phi_1(p)]\).
Differentiating the first term of \(E_j\) gives
\((16/3)\sum_a r_aB_{ja}(h_{ja}-h_{ja}^2)\), while the
second gives \(-(16/3)\sum_a r_aB_{ja}h_{ja}\).

For a linear second activation, \(B_{ja}=B_j\). At the target
constant residual, a horizontal row has
\(h_{j1}=h_{j2}=\phi_1(cu)>\phi_1(u)=h_{j3}\). If
\(B_j<0\), then

\[
 \sum_a r_{*a}B_jh_{ja}^2
 =2aB_j[h_{j3}^2-h_{j1}^2]>0,
\]

so \(E_j\) decreases. Because \(E_j\ge\|A_{j:}\|^2\), the
first row cannot escape to infinity while these conditions hold.

The obstruction is robust. Choose a horizontal cone
\(|v|\le\delta|u|\) with \(c+s\delta<1\), and require
\(|u|\ge R>0\). Then for some \(\gamma>0\), depending only
on this cone and \(R\),

\[
 h_{j1}^2+h_{j2}^2-2h_{j3}^2
 \ge\gamma\sum_a h_{ja}^2.
\]

If \(|r_a-r_{*a}|\le\eta a\) and
\(B_{ja}=B_j(1+d_{ja})\) with \(B_j<0\),
\(|d_{ja}|\le\eta\), and
\(\eta\le\min\{1,\gamma/8\}\), then

\[
 \dot E_j\le-\frac{8a\gamma}{3}|B_j|
                     \sum_a h_{ja}^2\le0.
\]

Thus the frozen negative-coefficient infinity basin cannot persist in the
canonical coupled flow under even these approximate constant-residual and
common-coefficient conditions. The row must leave the cone, change its
coefficient sign, or invalidate the proposed limiting description. This
does not prove that the overall network fits: another attractor remains
possible. It does remove the simple mixed construction with positive rows
collapsing to zero and negative rows escaping horizontally with their signs
preserved.

For the width-uniform question, the remaining obligation is therefore
specific: show that common-label training either makes all eventual
coefficients positive and places every relevant row in its vertical cone,
or identify a different coupled destination for exceptional rows. The local
theorem does not control this Gaussian capture event. A fixed finite amount
of common-label training and a frozen-sign angular picture do not establish
it, particularly for rare initial rows far outside the proposed cones.

## 11. Signed-impulse counterexamples for near-radial feature curves

Consider the abstract feature curve

\[
 u_j(t)=\frac{v_js(t)}{1+cv_js(t)}
       =\frac{v_j}{t+1+cv_j},\qquad
 s(t)=\frac1{1+t},\qquad c>0,
\]

with \(v_j\) in a fixed nondegenerate compact positive interval. For a
real coefficient row \(g\), set
\(z(t)=\sum_jg_ju_j(t)\). The proposed conclusion was a constant
upper bound on \(\int_0^T\phi(z(t))\,dt\), independent of the
dimension, coefficients, feature values, and horizon. The conclusion is
false for every continuous \(\phi\) that is positive somewhere.
Moreover, the specific proposed signed analytic activation has a
two-coordinate counterexample with only polynomial coefficient growth.

The relevant primitive and activation are

\[
 P(z)=z e^{-z^4},\qquad
 \phi(z)=z^2P'(z)=z^2e^{-z^4}(1-4z^4).
 \tag{11.1}
\]

Here \(P\) is odd and nonnegative on the positive half-line, while
\(\phi\) is even, entire, bounded on the real axis, and has a bounded
real derivative. The phrase “nonnegative primitive” in this example means
nonnegative for \(z\ge0\); \(P\) is not nonnegative on the entire
real axis. The general counterexample below does not use this convention.

### General rational plateau and exact leading-coefficient cancellation

Choose distinct feature values \(v_j\) in the allowed interval and put

\[
 R_J(t)=\prod_{j\in J}\frac{t+1}{t+1+cv_j}.
\]

For any \(z_*\) with \(\phi(z_*)>0\), the function
\(z(t)=z_*[1-R_J(t)]\) is a proper rational function with distinct
simple poles at \(-1-cv_j\). Its partial-fraction decomposition
therefore has exactly the required feature form. If \(|J|=m\), its
coefficients are explicitly

\[
 g_j=(-1)^{m+1}z_*c\,
       \frac{v_j^{m-1}}{\prod_{k\in J,\,k\ne j}(v_k-v_j)}.
 \tag{11.2}
\]

For \(0\le t\le T\),

\[
 0<R_J(t)\le
 \left(\frac{T+1}{T+1+cv_{\min}}\right)^m.
\]

Choose a fixed small \(\eta>0\) so that \(\phi\) has a positive
lower bound on the interval joining \(z_*\) to \((1-\eta)z_*\).
Taking \(T=\alpha m\) with a sufficiently small fixed \(\alpha>0\)
makes the displayed product at most \(\eta\) for all sufficiently
large \(m\). Consequently the impulse is bounded below by a positive
constant times \(T\), and diverges with \(m\).

Exact cancellation of the leading radial coefficient does not restore the
bound. Take two disjoint sets \(J,K\), each of size \(m\), with all
their feature values distinct, and use

\[
 z(t)=z_*[1-R_J(t)][1-R_K(t)].
 \tag{11.3}
\]

This is again a proper rational function with only the allowed simple
poles. It stays arbitrarily close to \(z_*\) for a time proportional
to \(m\), but it is \(O(t^{-2})\) at infinity. Its feature-row
representation therefore satisfies \(\sum_jg_jv_j=0\) exactly.

The coefficient cost of this construction matters. For (11.2), take
\(m\) equally spaced values across an interval of length
\(\Delta=v_{\max}-v_{\min}>0\). Then

\[
 |g_j|=|z_*|c\,v_j^{m-1}
 \frac{[(m-1)/\Delta]^{m-1}}
 {(j-1)!(m-j)!}.
\]

In particular,

\[
 |z_*|c\left(\frac{v_{\max}}\Delta\right)^{m-1}
 \le \|g\|_2
 \le \sqrt m\,|z_*|c
       \left(\frac{2e v_{\max}}\Delta\right)^{m-1}.
 \tag{11.4}
\]

The lower bound uses the endpoint coefficient and
\((m-1)!\le(m-1)^{m-1}\); the upper bound follows from the binomial
bound and \(k!\ge(k/e)^k\). Thus this particular growing-dimension
construction has exponentially large coefficient norm. It disproves the
literal unrestricted statement but alone says little about Gaussian rows
with norm of order one.

### A positive two-mode limiting integral

The sharper counterexample uses (11.1). Define

\[
 M=\frac1{\sqrt2},\qquad
 \lambda=\frac1{4M}=\frac1{2\sqrt2},\qquad
 I_\lambda=\int_0^\infty
      \frac{\phi(\tau-\lambda\tau^2)}{\tau^2}\,d\tau.
 \tag{11.5}
\]

This integral is absolutely convergent. It is strictly positive, with the
explicit bound

\[
 I_\lambda\ge
 \frac1{\sqrt2}\left(e^{-1/4}-\frac{\sqrt\pi}{16}\right)>0.
 \tag{11.6}
\]

To prove it, split \(q(\tau)=\tau-\lambda\tau^2\) into its two
positive branches, with \(0\le q\le M\), and its single negative
branch. Since \(\phi\) is even, the changes of variable
\(x=q(\tau)\) and \(x=-q(\tau)\), respectively, give

\[
 I_\lambda=
 \int_0^M A_+(x)P'(x)\,dx+
 \int_0^\infty A_-(x)P'(x)\,dx,
\]

\[
 A_+(x)=\frac{1-2\lambda x}{\sqrt{1-4\lambda x}},\qquad
 A_-(x)=\frac14\left[
 \sqrt{1+4\lambda x}+\frac1{\sqrt{1+4\lambda x}}-2\right].
\]

The square-root singularity at \(M\) is integrable. On \([0,M]\),
\(P'\ge0\) and \(A_+\ge1\); the latter follows by writing
\(A_+=(D+D^{-1})/2\), \(D=\sqrt{1-4\lambda x}\). Thus the
first integral is at least \(P(M)=M e^{-1/4}\). For the second,
the boundary terms vanish, and

\[
 \int_0^\infty A_-P'
 =-\int_0^\infty A_-'P,\qquad
 0\le A_-'(x)
 =\frac\lambda2\left[
 (1+4\lambda x)^{-1/2}-(1+4\lambda x)^{-3/2}\right]
 \le\frac\lambda2.
\]

Since \(\int_0^\infty xe^{-x^4}\,dx=\sqrt\pi/4\), this proves
(11.6). No numerical quadrature is used.

### Exact two-feature realization and polynomial norm

Fix any two distinct positive values \(v_1<v_2\), and put
\(a_i=cv_i\). For a large scalar \(R>0\), choose

\[
 g_1=-\frac{R(\lambda R+a_1)}{v_1(a_2-a_1)},\qquad
 g_2=\frac{R(\lambda R+a_2)}{v_2(a_2-a_1)}.
 \tag{11.7}
\]

Then the feature combination is exactly

\[
 z_R(t)=
 \frac{R s(t)-\lambda R^2s(t)^2}
 {(1+a_1s(t))(1+a_2s(t))}.
 \tag{11.8}
\]

The leading coefficient is \(g_1v_1+g_2v_2=R\), obtained by
cancellation between two terms of order \(R^2\). Thus this is a
near-cancellation example with just two fixed feature values. For
\(c=1,v_1=1,v_2=2\),

\[
 g_1=-\lambda R^2-R,\qquad
 g_2=\frac\lambda2R^2+R,\qquad
 \|g\|_2\sim\frac{\lambda\sqrt5}{2}R^2.
\]

Under \(\tau=R/(1+t)\), the complete impulse satisfies

\[
 \frac1R\int_0^\infty\phi(z_R(t))\,dt
 =\int_0^R\frac1{\tau^2}
 \phi\!\left(
 \frac{\tau-\lambda\tau^2}
 {(1+a_1\tau/R)(1+a_2\tau/R)}\right)d\tau
 \longrightarrow I_\lambda>0.
 \tag{11.9}
\]

For completeness, dominated convergence is immediate on \(\tau\ge1\)
from boundedness of \(\phi\) and the integrable majorant
\(\|\phi\|_\infty/\tau^2\). On \(0<\tau<1\), the argument
has magnitude at most \((1+\lambda)\tau\), while
\(\phi(z)=O(z^2)\), giving a constant majorant. This also verifies
absolute convergence of (11.5).

The same divergence occurs at finite horizons of order \(R\). Choose
a sufficiently small fixed \(\varepsilon>0\) so that
\(\int_\varepsilon^\infty\phi(\tau-\lambda\tau^2)
\tau^{-2}d\tau>0\), and take \(T_R=R/\varepsilon-1\). The
same argument gives a strictly positive limit for
\(R^{-1}\int_0^{T_R}\phi(z_R(t))dt\). Thus the desired uniform
upper bound fails already for two coordinates, with norm growing only
quadratically in the impulse scale.

Even an additional deterministic condition \(\|g\|_2\le1\) cannot
restore a bound uniform in dimension. Replicate each feature value \(m\)
times and assign each replica coefficient \(g_a/m\). This preserves the
preactivation curve exactly, while the squared full row norm is
\((g_1^2+g_2^2)/m\). Taking \(m\ge g_1^2+g_2^2=O(R^4)\)
makes this norm at most one and leaves the impulse of order \(R\)
unchanged.

### Gaussian interpretation and its precise scope

There is a useful reduced Gaussian model in which the large coefficients in
(11.7) coexist with a full row norm of order one. Split \(n\) feature
coordinates into two groups of sizes \(m_1,m_2\), with
\(m_a/n\to p_a>0\), and assign every coordinate in group \(a\)
the same value \(v_a\). For independent entries
\(W_{ij}\sim N(0,1/n)\), the aggregate coefficients

\[
 G_a=\sum_{j\text{ in group }a}W_{ij}
\]

are independent \(N(0,m_a/n)\). For each fixed sufficiently large
\(R\), an open neighborhood of the target pair (11.7) has positive
probability bounded away from zero as \(n\to\infty\). At large
\(R\), its Gaussian exponential cost is of order
\(\exp(-C R^4)\), rather than a cost exponential in \(n\).
Continuity of the finite-horizon integral preserves its positive impulse
on a sufficiently small such neighborhood.
In fact a fixed-radius coefficient neighborhood suffices for all large
\(R\): its impulse change is at most
\(C\|\Delta g\|\log(1+T_R)=O(\log R)\), since
\(\phi'\) is bounded and \(\int_0^{T_R}u_a(t)dt=O(\log R)\).
This is smaller than the positive impulse of order \(R\), and justifies
the stated \(\exp(-C R^4)\) scale without a hidden shrinking-ball cost.

Conditioned on these aggregates, the row decomposes orthogonally into its
two group means and a Gaussian component of dimension \(n-2\). Its
squared norm has the conditional distribution

\[
 \|W_{i:}\|^2
 =\frac{G_1^2}{m_1}+\frac{G_2^2}{m_2}
   +\frac1n\chi^2_{n-2}.
\]

For each fixed \(R\), this converges in probability to one. Independent
rows therefore contain such a finite-threshold impulse event with
probability tending to one as the number of rows grows.

This is a result for prescribed two-group feature curves. Canonical Gaussian
first-layer initialization does not produce exactly two feature values, and
the trained feature curve and row weights are coupled. The calculation
does not establish a bad-head event for the full network. It does show that
scalar radial cancellation, favorable pure-mode Mellin moments, and a
typical Gaussian row norm cannot by themselves justify the proposed
uniform signed-impulse bound.

### The negative impulse persists with a trainable readout and row

The supervisor subsequently asked whether row adaptation could remove the
two-mode effect. It does not in the following coupled reduced model. Keep
the two first-feature curves prescribed, fix positive numbers \(p_1,p_2\)
and a small positive residual coefficient \(\eta\), and train

\[
 \dot w=-\eta\phi(z),\qquad
 \dot g_a=-\eta p_a w\phi'(z)u_a(t),\qquad
 z=\sum_{a=1}^2g_au_a(t),\quad
 u_a(t)=\frac{v_a}{t+b_a},\quad b_a=1+cv_a.
 \tag{11.10}
\]

For two feature groups, \(p_a\) is exactly the group fraction appearing
in the aggregate row mobility. The residual is externally fixed here;
neither first-layer training nor prediction feedback is included.

Choose fixed vectors \(\xi,\zeta\in\mathbb R^2\) satisfying

\[
 \xi\cdot v=0,\qquad
 \sum_a\xi_av_ab_a=\lambda,\qquad
 \zeta\cdot v=1,
\]

and initialize \(g(0)=R^2\xi+R\zeta\), \(w(0)=0\). The
coefficients in (11.7) are one such choice. There is an \(\eta_0>0\),
independent of sufficiently large \(R\), such that for every
\(0<\eta<\eta_0\) the solution exists globally, its readout has a
finite limit, and

\[
 \lim_{R\to\infty}\frac{w_R(\infty)}R
 =\omega_\infty(\eta)
 =-\eta I_\lambda+O(\eta^3)<0.
 \tag{11.11}
\]

The row change is only \(O(\eta^2R)\). Thus the negative readout of
order \(\eta R\) survives the genuine coupled row update.

To prove the claim, first pass to the scaled time \(\rho=t/R\) and
scaled variables

\[
 \omega_R(\rho)=\frac{w(R\rho)}R,\qquad
 h_R(\rho)=\frac{g(R\rho)-R^2\xi}{R}.
\]

For a bounded vector \(h\), the scaled preactivation is

\[
 z_R(\rho,h)=
 \sum_a\frac{v_a(R\xi_a+h_a)}{\rho+b_a/R}
 \longrightarrow \frac{v\cdot h}{\rho}-\frac\lambda{\rho^2}.
\]

The limiting row motion is parallel to \((p_av_a)_{a=1}^2\). Hence,
with \(A=v\cdot h\) and \(Q=\sum_ap_av_a^2>0\), the limiting
system is exactly

\[
 \omega'=-\eta\phi\!\left(\frac A\rho-
                                      \frac\lambda{\rho^2}\right),
 \qquad
 A'=-\frac{\eta Q\omega}{\rho}
       \phi'\!\left(\frac A\rho-
                                      \frac\lambda{\rho^2}\right),
 \qquad (\omega,A)(0)=(0,1).
 \tag{11.12}
\]

The singular initial condition is interpreted through the corresponding
Volterra integral equations. Define

\[
 \begin{aligned}
 K_0&=\int_0^\infty\sup_{1/2\le A\le3/2}
       |\phi(A/\rho-\lambda/\rho^2)|\,d\rho,\\
 K_1&=\int_0^\infty\sup_{1/2\le A\le3/2}
       |\phi'(A/\rho-\lambda/\rho^2)|\,\frac{d\rho}\rho,\\
 K_2&=\int_0^\infty\sup_{1/2\le A\le3/2}
       |\phi''(A/\rho-\lambda/\rho^2)|\,\frac{d\rho}{\rho^2}.
 \end{aligned}
\]

All three constants are finite. Near zero the argument is negative with
magnitude comparable to \(\rho^{-2}\), so the factor
\(e^{-z^4}\) dominates every power. Near infinity,
\(\phi(z)=O(z^2)\), \(\phi'(z)=O(z)\), and
\(\phi''(z)=O(1)\), making every displayed integrand \(O(\rho^{-2})\).

The integral map sends the set
\(\|\omega\|_\infty\le\eta K_0\),
\(\|A-1\|_\infty\le1/2\) into itself when \(\eta\) is small,
and gives

\[
 \|A-1\|_\infty\le\eta^2QK_0K_1.
\]

Its differences satisfy

\[
 \|\Delta T_\omega\|_\infty\le
       \eta K_1\|\Delta A\|_\infty,
\]

\[
 \|\Delta T_A\|_\infty\le
 \eta QK_1\|\Delta\omega\|_\infty+
 \eta^2QK_0K_2\|\Delta A\|_\infty.
\]

For sufficiently small \(\eta\), this is a contraction. Both functions
have limits at infinity because their derivatives are absolutely integrable.
Finally,

\[
 |\omega_\infty+\eta I_\lambda|
 \le\eta K_1\|A-1\|_\infty
 \le\eta^3QK_0K_1^2,
\]

which proves the sign in (11.11) for the limiting system.

The finite-\(R\) passage uses the same contraction, uniformly in large
\(R\). Here are the needed bounds rather than an interchange of limits
without control. Restrict \(h\) to a fixed small ball around \(\zeta\)
so that \(1/2\le v\cdot h\le3/2\). With
\(C(h)=h_1v_1b_2+h_2v_2b_1\), the exact two-coordinate identity is

\[
 z_R(\rho,h)=
 \frac{-\lambda+\rho(v\cdot h)+C(h)/R}
      {(\rho+b_1/R)(\rho+b_2/R)}.
 \tag{11.13}
\]

For all sufficiently large \(R\) and all sufficiently small fixed
\(\rho\), its numerator is at most \(-\lambda/2\). Writing
\(x=\rho+\max(b_1,b_2)/R\), its magnitude is therefore comparable
to \(x^{-2}\), uniformly over this ball. Derivatives of
\(\phi(z_R)\) with respect to \(h\), through order two, contain
at most two additional powers of \(x^{-1}\); the exponential decay
of \(\phi\) and its derivatives makes these expressions uniformly
bounded on this initial interval. On \(\rho\ge1\), cancellation
of \(\xi\cdot v\) gives \(z_R=O(\rho^{-1})\) uniformly, and
the corresponding zeroth, first, and second derivative kernels are
\(O(\rho^{-2})\). The intervening compact interval is harmless.

These bounds are integrable uniformly in \(R\). The kernels converge
pointwise, uniformly for \(h\) in the fixed ball, so dominated convergence
gives convergence of the integral maps in the uniform operator norm.
Their contraction constants can be chosen strictly below one uniformly.
Consequently the finite-\(R\) solutions converge uniformly on the whole
half-line to the limiting solution, including their limits at infinity.
The same bounds give
\(\sup_\rho\|h_R(\rho)-\zeta\|=O(\eta^2)\), establishing
the asserted row-change estimate and (11.11).

This extension is a coupled reduced obstruction, not a full-network
counterexample: the fixed residual and prescribed first-feature curves are
essential assumptions of (11.10). It shows precisely that, on these curves,
the order-\(\eta^2\) row response cannot reverse the order-\(\eta\)
negative-head impulse supplied by the two-mode construction.

## 12. Softplus feature transversality and finite strict saddles

This section audits a new structural lemma supplied by the supervisor. It
uses only the stated three-input geometry and the softplus activation

\[
 p(z)=\log(1+e^z),\qquad \sigma(z)=p'(z)=\frac1{1+e^{-z}}.
\]

### The feature value and its tangent never share a nonzero annihilator

For three unit vectors \(x_1,x_2,x_3\in\mathbb R^3\) with no equal
or antipodal pair, there are no \(A\in\mathbb R^3\) and
\(v\in\mathbb R^3\setminus\{0\}\) satisfying both

\[
 \sum_a v_ap(A\cdot x_a)=0,\qquad
 \sum_a v_a\sigma(A\cdot x_a)x_a=0.
 \tag{12.1}
\]

If the inputs have rank three, the second equality forces
\(v_a\sigma(A\cdot x_a)=0\) individually, and \(\sigma>0\)
gives the contradiction. Rank one is excluded by the input assumptions.
In rank two, let \(\lambda\ne0\) span the unique linear relation
\(\sum_a\lambda_ax_a=0\). Every \(\lambda_a\ne0\), since
otherwise two inputs would be parallel. The second equality in (12.1)
implies

\[
 v_a\sigma(A\cdot x_a)=k\lambda_a
\]

for some nonzero \(k\). If all \(\lambda_a\) have the same sign,
then all \(v_a\) have the same sign, contradicting the first equality
because \(p>0\).

Otherwise relabel the inputs so that
\(x_3=\alpha x_1+\beta x_2\) with \(\alpha,\beta>0\).
Strict triangle inequality gives \(K=\alpha+\beta>1\). Put
\(u_1=A\cdot x_1\), \(u_2=A\cdot x_2\), so
\(A\cdot x_3=\alpha u_1+\beta u_2\). The two equalities in (12.1)
would require

\[
 F(\alpha u_1+\beta u_2)=\alpha F(u_1)+\beta F(u_2),\qquad
 F(z)=\frac{p(z)}{\sigma(z)}.
 \tag{12.2}
\]

The following strict inequality rules this out. Direct differentiation gives

\[
 F'(z)=1-e^{-z}p(z)\in(0,1),\qquad
 F''(z)=e^{-z}[p(z)-\sigma(z)]>0.
\]

For the second sign, write \(t=e^z>0\) and use
\(\log(1+t)>t/(1+t)\). Also \(F(z)-zF'(z)>0\): this is
immediate from \(F>0,F'>0\) when \(z\le0\), while for \(z>0\)
one has \(F(z)>p(z)>z\) and \(F'<1\). Therefore

\[
 \frac d{dK}\frac{F(Kz)}K
 =\frac{KzF'(Kz)-F(Kz)}{K^2}<0,
 \qquad F(Kz)<KF(z)\quad(K>1).
\]

Convexity now gives the correctly directed chain

\[
 F(\alpha u_1+\beta u_2)
 <K F\!\left(\frac{\alpha u_1+\beta u_2}K\right)
 \le\alpha F(u_1)+\beta F(u_2).
\]

This contradicts (12.2) and proves the lemma. No uniform quantitative gap
over unbounded \(A\) is claimed.

### A stronger critical-point identity, without a feature-rank assumption

Use the canonical network and loss from the beginning of this report, with
\(\phi_1=p\). At a finite critical point define the first-feature
matrix \(U\in\mathbb R^{n\times3}\), second preactivation matrix
\(Z\), and residual-weighted derivative matrix \(D\) by

\[
 U_{ja}=p(A_{j:}x_a),\qquad Z=WU,\qquad
 D_{ia}=w_i r_a\phi_2'(Z_{ia}),\qquad r=f-y.
\]

The \(W\)-gradient condition is
\(DU^\top=0\). Put \(\beta_j=(W^\top D)_{j:}\), viewed as a
three-dimensional vector. The \(A\)-gradient condition says

\[
 \sum_a\beta_{ja}\sigma(A_{j:}x_a)x_a=0.
\]

Moreover,

\[
 \sum_a\beta_{ja}U_{ja}
 =(W^\top DU^\top)_{jj}=0.
\]

Applying (12.1) to each first row yields the exact identity

\[
 W^\top D=0.
 \tag{12.3}
\]

Consequently, if \(W\) is invertible, \(w\ne0\), and
\(\phi_2'(z)\ne0\) for every real \(z\), then every finite
critical point interpolates: (12.3) gives \(D=0\), and any active
head \(w_i\ne0\) forces every \(r_a=0\). There is no need to
assume \(\operatorname{rank}U=2\).

### Every nonzero-readout bad critical point is a strict saddle

Suppose \(n\ge3\), \(\phi_2\) is twice continuously
differentiable, and a finite critical point satisfies \(D\ne0\).
Then the Euclidean Hessian of the loss has a strictly negative eigenvalue.
In particular, if \(\phi_2'\) is nowhere zero, this applies to every
finite critical point with \(w\ne0\) and \(r\ne0\).

Choose \(q\in\mathbb R^n\) with
\(v=D^\top q\ne0\). Since \(DU^\top=0\), one has
\(Uv=0\) and \(\operatorname{rank}U\le2\). As \(n\ge3\),
choose a nonzero \(b\in\ker U^\top\), and a row \(j\) with
\(b_j\ne0\). Consider the parameter direction

\[
 \delta W=qb^\top,\qquad \delta A=0,\qquad\delta w=0.
\]

It satisfies \(\delta W\,U=0\). Thus the predictions are exactly
constant along this entire \(W\)-line, and the loss Hessian evaluated
twice on this direction is zero.

Because \(v\cdot U_{j:}=0\), the softplus lemma implies

\[
 d=\sum_a v_a\sigma(A_{j:}x_a)x_a\ne0.
\]

For a second parameter direction, change only first row \(j\) by
\(\delta A_{j:}=d^\top\). Its first-feature differential satisfies

\[
 v\cdot\delta U_{j:}=\|d\|^2>0.
\]

The mixed Hessian entry between these two directions is exactly

\[
 \nabla^2\mathcal L[\delta W,\delta A]
 =\frac{2b_j}{3n}\,v\cdot\delta U_{j:}
 =\frac{2b_j}{3n}\|d\|^2\ne0.
 \tag{12.4}
\]

Indeed, the product of first prediction variations vanishes because
\(\delta_W f=0\), and every \(\phi_2''\) term contains
\(\delta W U=0\). The only surviving mixed prediction differential
is \(n^{-1}\sum_iw_i\phi_2'(Z_{ia})
(\delta W\delta U)_{ia}\), which gives (12.4). Therefore the
Hessian restricted to these two directions has the form

\[
 \begin{pmatrix}0&C\\C&H\end{pmatrix},\qquad C\ne0,
\]

whose determinant is \(-C^2<0\). This proves the strict-saddle claim.
Positive canonical mobilities preserve the negative-curvature direction
under the corresponding change of metric.

The argument also gives a quantitative index bound. If
\(r_U=\operatorname{rank}U\) and \(r_D=\operatorname{rank}D\),
then there are at least \((n-r_U)r_D\ge n-2\) negative Hessian
eigenvalues. To see this, choose a basis matrix \(B\) for
\(\ker U^\top\) and consider all \(\delta W=LB^\top\).
They have zero \(W\)-\(W\) Hessian pairing. The image
\(\delta W^\top D=BL^\top D\) has dimension
\((n-r_U)r_D\), and each of its rows lies in
\(\operatorname{range}D^\top\subseteq\ker U\). The rowwise
softplus tangent map is injective on that subspace by (12.1). Therefore
the mixed pairing with \(A\) has the same rank. Restricting to this
many independent \(W\)-directions and dual \(A\)-directions gives
a block matrix \(\left(\begin{smallmatrix}0&I\\I&H\end{smallmatrix}\right)\),
with equally many positive and negative eigenvalues. This index estimate
alone does not establish transversality to the initialization slice.

### Why strict monotonicity alone does not give the derivative hypothesis

The distinction is substantive. The activation
\(\phi_2(z)=z-\tanh z\) is strictly increasing and satisfies the
analytic strip and bounded-derivative contract, but
\(\phi_2'(0)=0\). It admits a finite positive-loss critical point
with \(w\ne0\), invertible \(W\), and \(\operatorname{rank}U=2\).

For an explicit example at \(n=3\), use
\(x_1=(c,s,0),x_2=(c,-s,0),x_3=(1,0,0)\), with
\(0<\theta<\pi/2\), \(c=\cos\theta,s=\sin\theta\), and set

\[
 A_{1:}=A_{3:}=0,\quad A_{2:}=(0,1,0),\qquad
 W=\begin{pmatrix}1&0&0\\0&1&0\\-1&0&1\end{pmatrix},
 \qquad w=(0,0,1)^\top.
\]

The first-feature rows are \(h_0,h_1,h_0\), where
\(h_0=\log2\,\mathbf1^\top\) and
\(h_1=(p(s),p(-s),p(0))\). Thus \(U\) has rank two and
\(Z\) has rows \(h_0,h_1,0\). Put
\(k=(\phi_2(p(s)),\phi_2(p(-s)),\phi_2(p(0)))\) and choose

\[
 y=(k_2-k_3,\ k_3-k_1,\ k_1-k_2)^\top\ne0.
\]

The second-feature matrix annihilates \(y\), because its rows are a
constant vector, \(k\), and zero. The predictions are zero, so the
readout gradient vanishes. Also \(D=0\): the only active head has
zero preactivation and \(\phi_2'(0)=0\). Hence all hidden gradients
vanish as well, despite \(\det W=1\) and positive loss. This example
shows why “strictly monotone” cannot simply replace “derivative nowhere
zero” in the critical-point corollaries. The strict-saddle result itself
only needs \(D\ne0\).

### Consequence and remaining limits for canonical trajectories

Assume \(\phi_2'\) is nowhere zero and a canonical trajectory starts
at \(w(0)=0\) with strict initial descent. If the full parameter
trajectory remains bounded, every accumulation point is a critical point.
This follows directly from energy dissipation: the squared gradient norm
in the fixed positive mobility metric is integrable, and on a compact
parameter set it is uniformly continuous, so it tends to zero.

No accumulation point can have \(w=0\). Such a point would predict zero
and have the initial loss \(\|y\|^2/3\), whereas strict initial
descent and loss monotonicity put the limiting loss strictly below that
value. Consequently every accumulation point of a bounded trajectory is
either an interpolating point or, when its loss is positive, a strict
saddle as proved above. In the latter case its \(W\) is singular by
(12.3).

This does not prove boundedness, convergence to a single parameter point,
or avoidance of strict saddles from the special initialization slice
\(w=0\). An avoidance statement for initialization with a full-dimensional
density cannot be imported unchanged to that lower-dimensional slice.
The results establish finite critical-point structure for this softplus
choice; they neither resolve the original existential failure conjecture
nor exclude failure through unbounded parameter trajectories.

## 13. Rank-one derivative structure for softplus in both layers

The supervisor next proposed excluding rank-one \(D\) at nonzero-loss
critical points with nonzero predictions. This exclusion is false, even
when every residual component is nonzero. There is nevertheless a sharp
common-zero calculation, and the remaining constant-output branch has a
stronger Hessian index bound when the three inputs are linearly independent.

Throughout this section both activations are \(p(z)=\log(1+e^z)\),
with derivative \(\sigma\), and \(U,Z,D,r\) have the definitions
in Section 12.

### Common-zero calculation when all residual components are nonzero

Suppose \(\operatorname{rank}D=1\), \(r_a\ne0\) for all three
samples, and at least one head is active. For every active head \(i\),
there are positive numbers \(c_i,d_1,d_2,d_3\) such that

\[
 \sigma(Z_{ia})=c_i d_a,\qquad
 Z_{ia}=\operatorname{logit}(c_i d_a),\qquad
 0<c_i<1/\max_a d_a.
\]

The critical conditions imply \(U(r\odot d)=0\). Hence the readout
condition and \(Z=WU\), respectively, require every active \(c_i\)
to be a common zero of

\[
 F(c)=\sum_a r_a[-\log(1-cd_a)],\qquad
 G(c)=\sum_a r_ad_a\operatorname{logit}(cd_a).
 \tag{13.1}
\]

Unless \(F\) is identically zero, these functions have at most one
common zero in \((0,1/\max d_a)\). The elementary proof is useful:

\[
 G'(c)=\frac{F'(c)}c,\qquad
 F'(c)=\sum_a\frac{r_ad_a}{1-cd_a}.
\]

After putting the terms over their common denominator, the numerator of
\(F'\) has degree at most two. If \(c_1<c_2\) were common zeros,
then

\[
 \int_{c_1}^{c_2}F'(c)\,dc=0,
 \qquad
 \int_{c_1}^{c_2}\frac{F'(c)}c\,dc=0.
\]

These two equalities force at least two sign changes of \(F'\) inside
\((c_1,c_2)\). With only one sign change at \(b\), the product
\(F'(c)(1/c-1/b)\) would have one strict sign on that interval,
contradicting its zero integral. With no sign change the first integral
already cannot vanish. In addition, \(F(0)=F(c_1)=0\) gives a zero
of \(F'\) in \((0,c_1)\). Three distinct zeros are impossible
for its nonzero quadratic numerator.

If \(F\not\equiv0\), all active \(c_i\) therefore coincide,
and their preactivation triples equal one vector \(z\). Identity
(12.3) becomes \(W^\top(w\odot c)=0\), so multiplying by \(U\)
gives \((\sum_iw_i)z=0\). The case \(z=0\) would force all
\(d_a\) equal and \(\sum_ar_a=0\), which makes \(F\equiv0\),
a contradiction. Thus \(\sum_iw_i=0\), and all predictions vanish.

If \(F\equiv0\), collecting equal \(d_a\) in the partial
fractions of \(F'\) shows that the residual sum within each equal-value
group must vanish. With three nonzero residuals, this is possible only when
\(d_1=d_2=d_3\) and \(\sum_ar_a=0\). Consequently, every
rank-one-\(D\) critical point with all residuals nonzero and nonzero
predictions has

\[
 Z_{i:}=t_i\mathbf1^\top\quad\text{for every active head},
 \qquad f=Y\mathbf1,\quad Y=\frac13\sum_a y_a.
 \tag{13.2}
\]

The active constants \(t_i\) need not coincide. Writing
\(q_i=w_i\sigma(t_i)\) for active heads and \(q_i=0\) otherwise,
the remaining relations include
\(W^\top q=0\), \(Ur=0\), and \(\sum_ar_a=0\).

### The constant-output exception is real

For any admissible three inputs, any \(n\ge3\), and labels of nonzero
mean \(Y\) that are not all equal, take

\[
 A=0,\qquad W=0,\qquad
 w=\frac{nY}{\log2}e_1.
 \tag{13.3}
\]

Every second feature is \(\log2\), so \(f=Y\mathbf1\) and the
nonzero residual has zero sum. Every readout and \(W\) gradient
vanishes by this zero sum, while the \(A\) gradient vanishes because
\(W=0\). Moreover \(\operatorname{rank}U=1\) and
\(\operatorname{rank}D=1\). Labels
\((Y+a,Y+a,Y-2a)\), \(a\ne0\), make all three residuals nonzero.
Thus the rank-one exclusion cannot be used as proposed.

This example has exactly \(n\) negative Hessian eigenvalues. Put
\(m=\sum_ar_ax_a\ne0\), where nonvanishing follows from affine
independence of three distinct unit points and \(\sum_ar_a=0\).
Changing the active \(W\) row by \(b^\top\), and choosing first-row
directions with \(\delta A_{j:}m=h_j\), gives the mixed Hessian
\((w_1/(6n))b^\top h\). The \(A\)-\(A\) block is zero, so this
full-rank pairing supplies \(n\) negative eigenvalues. All remaining
residual Hessian terms vanish; the only other Hessian term is the positive
Gauss--Newton square for the common prediction. Adding that positive square
cannot increase the negative index, proving equality.

Zero residual components need separate treatment. In particular, rank-one
\(D\) can then coexist with nonconstant predictions. For an explicit
example, let \(x_a=e_a\), set first row \(A_{1:}=0\), second row
\(A_{2:}=(0,0,1)\), and all remaining first rows zero. Put
\(b=e_2-e_1\), let the first two rows of \(W\) be \(b^\top\)
and \(-b^\top\), let all other rows be zero, and take
\(w_1=w_2=t>0\), all other readouts zero. The first two predictions
are \(F=2t\log2/n\); the third is
\(G=t[p(d)+p(-d)]/n>F\), where \(d=p(1)-p(0)>0\). For labels
\((F+a,F-a,G)\), the residual is \((-a,a,0)\). Equal first-two
feature columns make every readout and \(W\) gradient zero, and the
opposite active rows make \(W^\top D=0\). Hence this is another
positive-loss critical point, now with rank-one \(D\) and nonconstant
predictions. The all-nonzero-residual hypothesis in (13.2) is essential.

### Index at least \(n\) on the constant-active branch for rank-three inputs

Suppose now that the inputs have rank three, a critical point satisfies
(13.2), \(r\ne0\), and its constant prediction \(Y\ne0\).
There is no restriction on the signs of the active readout weights. Then
the loss Hessian has at least \(n\) negative eigenvalues.

Choose a sample \(a_0\) with \(r_{a_0}\ne0\), and let
\(\ell\in\mathbb R^3\) have all entries one except
\(\ell_{a_0}=-1\). Since \(\sum_ar_a=0\),

\[
 r\cdot\ell^2=0,\qquad r\cdot\ell=-2r_{a_0}\ne0.
\]

Here \(\ell^2\) means the componentwise square. Every first-row
Jacobian is invertible when the inputs have rank three. Therefore an
\(n\)-dimensional subspace of \(A\)-directions realizes
\(\delta U=h\ell^\top\) with arbitrary \(h\in\mathbb R^n\).
On this subspace, \(\delta f_A=0\), because
\(W^\top q=0\). The first-activation second-derivative terms in the
residual Hessian also vanish by \(W^\top D=0\). Its remaining
\(A\)-\(A\) term is

\[
 \frac2{3n}\sum_iw_i\sigma'(t_i)(Wh)_i^2
                          \sum_ar_a\ell_a^2=0.
\]

Pair this zero-curvature subspace with \(W\)-directions
\(\delta W=\zeta b^\top\), where \(\zeta\in\mathbb R^n\) is fixed and
\(b\in\mathbb R^n\) varies. Ignoring the common nonzero factor
\(2/(3n)\), the mixed matrix, with row variable \(b\) and column
variable \(h\), is as follows. Set \(k_i=w_i\sigma'(t_i)\) for
active heads, and \(k_i=0\) for inactive heads. Then

\[
 C=(r\cdot\ell)(q\cdot\zeta)I+
 U(r\odot\ell)
 \left[W^\top(k\odot\zeta)\right]^\top.
 \tag{13.4}
\]

Only active heads contribute to the second term, so the expression does not
assign a value \(t_i\) to inactive nonconstant preactivation rows.
Since \((WU)_{i:}=t_i\mathbf1^\top\) for active \(i\), the
rank-one determinant identity gives

\[
 \det C=(r\cdot\ell)^n(q\cdot\zeta)^{n-1}
       \sum_{i:w_i\ne0} w_i[\sigma(t_i)+t_i\sigma'(t_i)]\zeta_i.
\]

Both coefficient vectors in the last two linear factors are nonzero.
The first is \(q\ne0\). If the second vanished, every active
\(t_i\) would solve
\(1+t_i[1-\sigma(t_i)]=0\). This equation has a unique solution,
which is negative: on \(t<0\), the function
\(1+t/(1+e^t)\) is strictly increasing from \(-\infty\) to one,
and on \(t\ge0\) it is positive. All active preactivations would
therefore equal one nonzero constant \(t_*\). Multiplying
\(W^\top q=0\) by \(U\) would force \(\sum_iw_i=0\), hence
\(Y=0\), a contradiction.

Choose \(\zeta\) outside the two resulting proper hyperplanes. Then
\(C\) is invertible. The Hessian on these \(2n\) directions has
the form \(\left(\begin{smallmatrix}0&C^\top\\C&H\end{smallmatrix}\right)\),
so it has \(n\) negative eigenvalues. This proves the claim for
rank-three inputs, including mixed readout signs.

For rank-two inputs, each first-row feature Jacobian has only a
two-dimensional image. It need not contain the common vector \(\ell\)
used above, so this proof does not transfer. A general index-\(n\) result
on that branch remains open here. Likewise, this section does not provide
a global stable-manifold or initialization-slice avoidance theorem.

### A rank-two index bound under an explicit tangent-plane condition

There is a different proof of index at least \(n\) for a substantial
part of the rank-two-input, constant-active branch. The extra condition
below is essential to the proof, and has not been shown automatic.

Continue to assume \(r\ne0\), \(r\cdot\mathbf1=0\),
\(Ur=0\), \(W^\top q=0\), and that every active second-layer row
has preactivation \(t_i\mathbf1^\top\), where
\(q_i=w_i\sigma(t_i)\) on active heads and zero otherwise.
Suppose \(\operatorname{rank}U=2\). Since its row space is
\(r^\perp\), write

\[
 U=\alpha\mathbf1^\top+\beta k^\top,
 \qquad r\cdot k=0,
 \qquad k\notin\operatorname{span}\{\mathbf1\}.
 \tag{13.5}
\]

The vectors \(\alpha,\beta\in\mathbb R^n\) are independent.
For active heads, \(W_{i:}\alpha=t_i\) and
\(W_{i:}\beta=0\). Let \(\lambda\ne0\) be the unique input
dependence, \(\sum_a\lambda_ax_a=0\). The image of the first-row
feature differential is the plane with normal

\[
 m_{ja}=\frac{\lambda_a}{\sigma(A_{j:}x_a)}.
\]

Assume the following condition at every first row:

\[
 m_j\cdot\mathbf1\ne0.
 \tag{13.6}
\]

Then the loss Hessian has at least \(n\) negative eigenvalues, with
no restriction on readout signs.

Here is a direct proof. For a first-layer direction define
\(\gamma_j=r\cdot\delta U_{j:}\). The softplus transversality
lemma shows that the map from first-layer directions to
\(\gamma\in\mathbb R^n\) is surjective. Put
\(\kappa_i=w_i\sigma'(t_i)\) for active heads, zero otherwise,
and \(S=W^\top\operatorname{diag}(\kappa)W\). In particular,
\(S\beta=0\). All first-layer directions have zero first output
variation, since \(W^\top q=0\); their Hessian pairing is

\[
 H(A',A'')=\frac2{3n}\sum_a r_a
       (\delta U'_{:a})^\top S\delta U''_{:a}.
 \tag{13.7}
\]

The first-activation second-derivative term vanishes because
\(W^\top D=0\).

Choose \(\nu\in\mathbb R^3\) with \(r\cdot\nu=1\), and
define

\[
 a_j=-\beta_j\frac{m_j\cdot\nu}{m_j\cdot\mathbf1}.
\]

Condition (13.6) makes
\(\delta U^R=a\mathbf1^\top+\beta\nu^\top\) a realizable
first-layer direction, denoted \(R\). It satisfies
\(\gamma_R=\beta\) and

\[
 H(R,R)=0,\qquad
 H(R,A')=\frac2{3n}(Sa)\cdot\gamma',\qquad
 H(R,\delta W)=\frac2{3n}q^\top\delta W\beta.
 \tag{13.8}
\]

In the last expression the readout direction is zero. Active rows of
\(W\delta U^R\) are constant across samples, which proves all
three identities using \(r\cdot\mathbf1=0\) and \(Ur=0\).

Next construct an \((n-1)\)-dimensional space \(E\) of directions
in \((W,w)\) that have zero Hessian pairing with every direction in
\((W,w)\). Their mixed pairings with first-layer directions will
span \(\beta^\perp\). First fix \(\zeta\) with
\(q\cdot\zeta=1\) and use

\[
 \delta W=\zeta b^\top,\quad \delta w=0,
 \qquad b\in\ker U^\top.
\]

These provide \(n-2\) directions with mixed covectors \(b\):
\(H(E_b,A')=2b\cdot\gamma'/(3n)\). They have
\(\delta WU=0\), so their Hessian pairing with every head
direction vanishes.

For one more direction choose an active head \(i\), and a vector
\(a_0\) with \(a_0^\top U=\mathbf1^\top\). Set

\[
 \delta W_{i:}=a_0^\top,\qquad
 \delta w_i=-\frac{w_i\sigma(t_i)}{p(t_i)},
\]

with all other head variations zero. This direction preserves the first
output variation and again has zero Hessian pairing with every head
direction: all residual terms reduce to \(r\cdot\mathbf1\) or
\(Ur\). Its mixed first-layer covector is

\[
 e=q_i a_0+
 w_i\left[\sigma'(t_i)-\frac{\sigma(t_i)^2}{p(t_i)}\right]
 W_{i:}^\top.
\]

It satisfies \(e\cdot\beta=0\), whereas

\[
 e\cdot\alpha=
 \frac{w_i\sigma(t_i)^2}{p(t_i)}
       [F(t_i)-t_iF'(t_i)]\ne0,
 \qquad F=p/\sigma.
\]

The positivity proved in Section 12 makes the final inequality strict.
Thus the mixed covectors from \(E\) span exactly
\(\beta^\perp\).

Since \(Sa\in\beta^\perp\), choose \(E_c\in E\) with mixed
covector \(-Sa\). The corrected direction
\(\widetilde R=R+E_c\) has zero Hessian pairing with every
first-layer direction and with \(E\), and has zero self-pairing.
Choose \(n-1\) first-layer directions dual to the mixed covectors
of \(E\). Together with \(E\) they give a nondegenerate Hessian
block with \(n-1\) positive and \(n-1\) negative eigenvalues.
The direction \(\widetilde R\) is orthogonal to that block for
the Hessian bilinear form. Finally, the head direction
\(B:\delta W=q\beta^\top\), \(\delta w=0\), satisfies

\[
 H(\widetilde R,B)=\frac2{3n}\|q\|^2\|\beta\|^2>0.
\]

Orthogonally subtract its component in the preceding nondegenerate block.
The span of the resulting direction and \(\widetilde R\) has
matrix \(\left(\begin{smallmatrix}0&c\\c&d\end{smallmatrix}\right)\)
with \(c\ne0\), adding one negative eigenvalue. This proves the
index bound.

There is also a simpler rank-one case: if
\(U=\alpha\mathbf1^\top\), the \(n-1\) directions from
\(\ker U^\top\), together with the same single-head direction,
give an \(n\)-dimensional head space of zero curvature with full-rank
mixed first-layer pairing. Hence the index is at least \(n\) there
without condition (13.6). This statement concerns a constant row space;
it does not classify every rank-one feature matrix.

The remaining rank-two gap consists of rows satisfying
\(m_j\cdot\mathbf1=0\). Transversality does imply
\(m_j\cdot U_{j:}\ne0\), so (13.5) then forces
\(\beta_j\ne0\) and \(m_j\cdot k\ne0\). Thus the zero
denominator in the construction cannot simply be removed by setting the
corresponding numerator coefficient to zero. No assertion here establishes
global avoidance from the canonical initialization slice.

### A definite tangent quadratic: an obstruction to a proposed shortcut

The following potential shortcut is false: at a first row with
\(r\cdot\mathbf1=r\cdot p(Ax)=0\), the rank-two-input quadratic

\[
 Q=\sum_{a=1}^3 r_a\sigma(Ax_a)^2 x_ax_a^\top
 \tag{13.9}
\]

need not be indefinite. We give a direct analytic counterexample, with no
numerical calculation. Work in a two-dimensional input plane and set

\[
 x(\theta)=(\cos\theta,\sin\theta),\qquad
 A=(-4,\sqrt2),\qquad
 h(\theta)=p(A\cdot x(\theta)).
\]

For sufficiently small \(\varepsilon>0\), use the three distinct
unit inputs at angles \(-\varepsilon,0,\varepsilon\), and set

\[
 r=\big(h(0)-h(\varepsilon),\,
        h(\varepsilon)-h(-\varepsilon),\,
        h(-\varepsilon)-h(0)\big).
\]

All residual components are nonzero because \(h'(0)>0\). By
construction \(r\cdot\mathbf1=0\) and
\(r\cdot(h(-\varepsilon),h(0),h(\varepsilon))=0\).
Let
\(M(\theta)=\sigma(A\cdot x(\theta))^2x(\theta)x(\theta)^\top\).
Taylor expansion gives the matrix limit

\[
 \varepsilon^{-3}Q\longrightarrow
 T=h''(0)M'(0)-h'(0)M''(0).
 \tag{13.10}
\]

For transparency, write \(a=A\cdot x(0)\),
\(b=A\cdot x'(0)\), \(s=\sigma(a)\),
\(d=s(1-s)\), and \(e=s(1-s)(1-2s)\). In the orthonormal
basis \((x(0),x'(0))\), direct differentiation gives

\[
 T=s^2
 \begin{pmatrix}
  2b(s-eb^2)&-(3db^2+sa)\\
  -(3db^2+sa)&-2sb
 \end{pmatrix}.
\]

Consequently, with \(t=1-s\),

\[
 \frac{\det T}{s^6}
 =-a^2+[-4-6ta]b^2-t(4+t)b^4.
\]

Here \(a=-4\), \(b=\sqrt2\), so

\[
 \frac{\det T}{s^6}=4(-6+8t-t^2)>0,
 \qquad \operatorname{tr}T=-2s^2 e b^3<0.
\]

Indeed \(t=e^4/(1+e^4)>9/10\), and
\(-6+8t-t^2\) is positive for \(9/10\le t<1\).
Thus \(T\) is negative definite, and so is \(Q\) for all
sufficiently small positive \(\varepsilon\). Replacing \(r\)
by \(-r\) makes \(Q\) positive definite. This disproves the
suggested rowwise isotropic-direction lemma under exactly its stated
unit-input and residual-orthogonality assumptions. It does not contradict
the index bound above, which uses a different coupled construction.

## 14. A quadratic first minimum, collective quartic attraction, and an exact tail obstruction

This appendix concerns a new local mechanism and a separate exact invariant
obstruction. Neither proves the original width-uniform failure statement.
The collective calculation below is exact for its stated reduced potential;
it is not a replacement of the canonical Gaussian weight matrix by its mean.

### The coupled quartic potential

Let the first activation have a nondegenerate minimum at zero, and let the
second activation have a nondegenerate extremum there:

\[
 \phi_1(z)=a z^2+O(z^4),\qquad
 \phi_2(z)=c_0+b z^2+O(z^4),\qquad a,c_0>0,
 \quad b\ne0.
\]

Use the rank-two unit inputs
\(x_1=(\sqrt C,\sqrt D)\),
\(x_2=(\sqrt C,-\sqrt D)\), \(x_3=(1,0)\), where
\(C+D=1\) and \(C,D>0\). Write first-row coordinates as
\(A_{j:}=(u_j,v_j)\), and define vectors
\(p_j=u_j^2\), \(q_j=v_j^2\), \(h_j=u_jv_j\).
At a constant-collapse critical point with residual
\((-\eta,-\eta,2\eta)\), suppose \(b<0\), and put
\(S=W^\top\operatorname{diag}(w)W\). Up to the positive
factor \(-4\eta a^2b/(3n)\), the leading residual loss is

\[
 \mathcal F(u,v)=
 (Cp+Dq)^\top S(Cp+Dq)
       +4CDh^\top Sh-p^\top Sp.
 \tag{14.1}
\]

This retains every cross-row interaction of the leading first-layer
potential. In particular, positive readouts make \(S\) positive
semidefinite even though individual entries of \(W\) have either sign.
Readout and weight motion are not included in (14.1); it is the leading
potential at a fixed finite critical point.

A useful sufficient condition also permits indefinite \(S\). Suppose
\(q_*\) is a constrained local minimum of \(q^\top Sq\) on
the nonnegative simplex, with value \(\mu>0\) and support \(I\).
Assume the nondegeneracy conditions

\[
 (Sq_*)_j=\mu\quad(j\in I),\qquad
 (Sq_*)_j>\mu\quad(j\notin I),
\]

and strict positivity of \(z^\top Sz\) on nonzero vectors
supported on \(I\) with \(\mathbf1\cdot z=0\).
If \(C>D\), then
\(u=0\), \(v_j=\sqrt{q_{*j}}\) is a strictly positive,
nondegenerate local minimum of \(\mathcal F\) on the unit sphere
\(\sum_j(u_j^2+v_j^2)=1\). Signs of the nonzero \(v_j\)
can be chosen independently.

To see the extra transverse stability, perturb in a horizontal vector
\(\delta u\) and enforce the sphere constraint. The quadratic
coefficient in the expansion is

\[
 2D\left[
 C\sum_j(Sq_*)_j(\delta u_j)^2
 +2C(\operatorname{diag}(v)\delta u)^\top
       S(\operatorname{diag}(v)\delta u)
 -D\mu\|\delta u\|^2\right].
 \tag{14.2}
\]

The middle term is nonnegative. Indeed \(S\) is positive definite
on the support \(I\): decompose any supported vector as a multiple
of \(q_*\) plus a vector of zero sum, and use
\(Sq_*=\mu\mathbf1\) on \(I\). Thus (14.2) is at least
\(2D\mu(C-D)\|\delta u\|^2>0\). The stated simplex
conditions give positive curvature in the remaining spherical directions.
For the homogeneous gradient flow of (14.1), a small angular neighborhood
therefore converges to this angular minimum and shrinks radially to zero:
if \(R\) is the Euclidean radius and \(\vartheta\) its direction,
then

\[
 \dot R=-4R^3\mathcal F(\vartheta),\qquad
 \dot\vartheta=-R^2\nabla_{\mathbb S}\mathcal F(\vartheta).
\]

On that neighborhood \(R^2\) is comparable to \((1+t)^{-1}\),
so the angular time \(\int_0^tR(s)^2ds\) diverges. This proves
an open collapse basin for the reduced potential, including some mixed-sign
readout configurations. It gives no probability bound for canonical
initialization and no unconditional protection against negative readouts.

### An exactly solvable common-mode coupling

Take \(S=\mathbf1\mathbf1^\top/n\), and define the empirical
covariance entries

\[
 P=\frac1n\sum_j u_j^2,\qquad
 Q=\frac1n\sum_j v_j^2,\qquad
 H=\frac1n\sum_j u_jv_j.
\]

Then \(\mathcal F/n=(CP+DQ)^2+4CDH^2-P^2\).
Under \((\dot u,\dot v)=-\nabla\mathcal F\), these three
quantities obey the closed exact equations

\[
\begin{aligned}
 \dot P&=-8\{[(C^2-1)P+CDQ]P+2CDH^2\},\\
 \dot Q&=-8\{[CDP+D^2Q]Q+2CDH^2\},\\
 \dot H&=-4D[(2C-1)P+(2C+1)Q]H.
\end{aligned}
 \tag{14.3}
\]

When \(Q>0\), the ratio \(R=P/Q\) satisfies

\[
 \dot R=8DQ R[(2C+1)R-(2C-1)]
             +\frac{16CDH^2}{Q}(R-1).
 \tag{14.4}
\]

Consequently, if \(C>1/2\), the entire covariance cone

\[
 0\le R<R_*:=\frac{2C-1}{2C+1}
 \tag{14.5}
\]

is forward invariant and converges to the origin. This holds for every
allowed cross covariance \(H\), not only for \(H=0\). Indeed
the second term in (14.4) is nonpositive, the first is strictly negative
when \(R>0\), and \(H^2\le PQ\). Equation (14.3) then bounds
\(-\dot Q/Q^2\) above and below by positive constants. Hence
\(Q\asymp(1+t)^{-1}\), and (14.4) implies \(R\to0\).
Both \(P\) and \(Q\) tend to zero. Individual rows can have
arbitrarily large horizontal-to-vertical ratios inside this basin; only
the aggregate covariance is constrained. Thus an unfavorable initial angle
of one row does not, by itself, imply escape in a coupled model.

On the invariant subspace \(H=0\), condition (14.5) is the exact
open-basin threshold: \(R=R_*\) is an angular separatrix, whereas
\(R>R_*\) increases and eventually crosses \(R=1\). At that
crossing the potential becomes negative, since

\[
 \frac{\mathcal F}{nQ^2}
 =(1-R)[D^2+(1-C^2)R]\qquad(H=0).
\]

Monotonic decrease of the potential then excludes collapse to zero.

Raw independent isotropic Gaussian rows satisfy
\((P,Q,H)\to(1,1,0)\) in probability. The limiting covariance
starts at zero potential but has a nonzero gradient, so it immediately
enters negative potential. Continuous dependence of (14.3) on its initial
condition shows that the probability of collapse from those Gaussian rows
tends to zero. Reversing the residual sign reverses the potential and its
gradient, but the same zero-energy, nonzero-gradient argument applies.
Changing \(C\) does not fix this obstruction. For comparison, if
\(S=I\), rows decouple and the probability that all of them lie in
the one-row collapse basin is its single-row probability raised to the
power \(n\). Neither comparison settles the Gaussian Wishart case.

### A common-label phase can create aggregate anisotropy in the reduction

The same quadratic features give the common-label potential

\[
 \mathcal J/n=2(CP+DQ)^2+P^2+8CDH^2.
\]

Its gradient flow, while \(R\le1\), satisfies

\[
 \dot R=-8QR[(4C^2-2C+1)R+2D(2C-1)]
             +\frac{32CDH^2}{Q}(R-1).
 \tag{14.6}
\]

For \(C>1/2\), starting at \(R=1\) makes the ratio strictly
decrease to zero and cross (14.5) after finite gradient-flow time. In fact
\(\dot Q=-16D(CP+DQ)Q-32CDH^2\), so \(Q\) is comparable
to \((1+t)^{-1}\) while \(R\le1\), and the first term of
(14.6) forces \(R\to0\). This proves that a finite common-label
phase and a subsequent residual-collapse phase are dynamically compatible
in this common-mode reduction. Since \(R_*<1/3\), a genuine
anisotropy phase is needed; the isotropic covariance is not arbitrarily
close to the basin threshold.

What remains unproved is precisely the canonical coupling: initial
\(W^\top\operatorname{diag}(w)W\) need not be a common-mode
matrix, its Wishart bulk is not negligible by any argument given here,
and \(W\) and \(w\) evolve during the proposed first phase.
The covariance calculation is therefore a mechanism check, not a capture
theorem for the original network.

For a general positive semidefinite \(S\), positive-cone coercivity
does give one deterministic anisotropy statement. Suppose
\(z^\top Sz\ge m\|z\|^2\) for \(z\ge0\), and
\(\|S\|\le M\). On the sphere
\(\sum_j(u_j^2+v_j^2)=1\), the full common-label potential is
\(\mathcal J=2(Cp+Dq)^\top S(Cp+Dq)+p^\top Sp+8CDh^\top Sh\).
Every global angular minimizer satisfies

\[
 \sum_j u_j^2\le D\sqrt{\frac{2M}{m}}.
\]

Indeed \(\mathcal J\ge m\|p\|^2\ge
m(\sum_jp_j)^2/n\), while the vertical test
\(p=0\), \(q=\mathbf1/n\) gives
\(\mathcal J\le2D^2M/n\). Thus global angular minimizers are
uniformly vertical when \(D\) is sufficiently small. This argument
does not classify nonglobal angular minima or prove that gradient flow
reaches a global minimum.

### An exact invariant forbids complete collapse for sufficiently fast saturation

For orthogonal inputs \(x_a=e_a\), there is a full-flow obstruction
that is unaffected by shared motion of \(Z=WU\). Let
\(g=\phi_1\) be even, satisfy \(g(0)=0\), \(g(z)>0\) for
\(z\ne0\), and \(g'(z)>0\) for \(z>0\). Define the even
function \(\Psi\) by \(\Psi(0)=0\) and

\[
 \Psi'(z)=\frac{2g(z)}{g'(z)}.
\]

The quotient is interpreted continuously at zero when the minimum is
nondegenerate. For every first row \(j\), the full canonical gradient
flow preserves

\[
 I_j=\sum_{a=1}^3\Psi(A_{ja})-n\|W_{:j}\|^2.
 \tag{14.7}
\]

Indeed both terms have derivative
\(-\frac43\sum_{i,a}g(A_{ja})W_{ij}w_i r_a\phi_2'(Z_{ia})\).
This uses the actual changing residual, readout, weight matrix, and first
features, and places no special condition on \(\phi_2\).
If \(I_j>0\), that first row cannot converge to zero because
\(\sum_a\Psi(A_{ja}(t))\ge I_j\) at every time.

Here is an admissible first activation for which positive-invariant rows
occur with probability tending to one:

\[
 g(z)=\int_0^z s\exp(-\cosh s)\,ds.
 \tag{14.8}
\]

It is entire, even, bounded on the real axis, and has a unique global
minimum at zero. Its derivative
\(g'(z)=z\exp(-\cosh z)\) is uniformly bounded on every strip
\(|\operatorname{Im}z|<\rho<\pi/2\), since its modulus is
bounded by \((|\operatorname{Re}z|+\rho)
\exp[-\cosh(\operatorname{Re}z)\cos\rho]\).
For real \(z\ge2\), monotonicity of \(g\) gives

\[
 \Psi(z)\ge \int_{z-1}^z
        \frac{2g(1)}{z}\exp(\cosh s)\,ds
 \ge\frac{2g(1)}{z}\exp(\cosh(z-1)).
\]

Choose \(z_n=1+\operatorname{arcosh}(3\log n)\).
Then \(\Psi(z_n)\ge2g(1)n^3/z_n>2n\) for all sufficiently
large \(n\). At canonical initialization,
\(\max_j\|W_{:j}\|^2\le2\) with probability tending to one
by the elementary chi-square exponential tail and a union bound.
Meanwhile \(z_n=O(\log\log n)\), so
\(n\Pr\{N(0,1)\ge z_n\}\to\infty\). Independence across
the first rows implies that, with probability tending to one, some
\(A_{j1}\ge z_n\). Such a row has \(I_j>0\).

Thus complete first-feature collapse is impossible with probability
tending to one for (14.8), whatever the second activation and whatever
the coupled shared-preactivation motion. The protected fraction can tend
to zero, so this result neither proves successful fitting nor gives a
positive terminal loss. It also uses orthogonal inputs: no corresponding
rank-two invariant is asserted. For ordinary \(\tanh^2\) saturation,
\(\Psi\) grows only exponentially, and this Gaussian-tail argument
does not apply.

### Partial collapse: an exact collective Lyapunov identity and its limitation

For orthogonal samples, a nonnegative first activation \(g\), and
\(\Psi'=2g/g'\), define the samplewise quantity
\(E_a=\sum_j\Psi(A_{ja})\). Directly from the full canonical
flow, without freezing \(W\) or \(w\),

\[
 \dot E_a=-\frac43r_a\sum_iw_i Z_{ia}\phi_2'(Z_{ia}).
 \tag{14.9}
\]

For the locally relevant square activation \(\phi_2(z)=z^2\),
this is the exact collective identity

\[
 \dot E_a=-\frac83r_a U_{:a}^\top S U_{:a},
 \qquad S=W^\top\operatorname{diag}(w)W.
 \tag{14.10}
\]

Thus positive residuals on the intended collapsed samples and a uniform
copositive margin \(u^\top Su\ge\gamma\|u\|^2\) for
\(u\ge0\) suffice for their collective decay. Individual readout
signs are irrelevant to this implication. For a nondegenerate first
minimum, \(E_a\) is comparable to \(\|A_{:a}\|^2\), and
\(\|U_{:a}\|^2\ge cE_a^2/n\) in a fixed small neighborhood.
If \(r_a\ge r_*>0\), (14.10) gives
\(\dot E_a\le-c\gamma r_*E_a^2/n\). This establishes decay
provided the stated neighborhood and copositive margin persist.

The square can be replaced locally by the globally admissible
\(\phi_2(z)=z^2/(1+z^2)\). Then (14.10) holds with

\[
 S_a=W^\top\operatorname{diag}
       \left(\frac{w_i}{(1+Z_{ia}^2)^2}\right)W
\]

in place of \(S\). If \(\max_i|Z_{ia}|\le\delta\), then

\[
 |u^\top(S_a-S)u|
 \le2\delta^2 u^\top W^\top\operatorname{diag}(|w|)Wu.
\]

Hence a copositive margin for \(S\) survives this replacement when
\(2\delta^2\|W^\top\operatorname{diag}(|w|)W\|<\gamma\).
The estimate includes mixed readout signs.

There is, however, no general invariant preserving copositivity. For the
square activation, put
\(M=\sum_a r_aU_{:a}U_{:a}^\top\) and
\(T=W^\top\operatorname{diag}(w^2)W\). The exact matrix evolution is

\[
 \dot S=-\frac23W^\top\operatorname{diag}
       \left(\sum_a r_aZ_{ia}^2\right)W
       -\frac4{3n}(MT+TM).
 \tag{14.11}
\]

Suppose a nonnegative vector \(v\ne0\) lies on a copositivity
boundary, \(v^\top Sv=0\), and the only nonzero residual
contribution has feature vector \(U_{:a}=v\) and residual
\(r_a>0\). Then

\[
 v^\top\dot S v
 =-\frac{2r_a}{3}\sum_i(W_{i:}v)^4
  -\frac{8r_a}{3n}\|v\|^2v^\top Tv<0
\]

unless \(Wv=0\). Both readout motion and the actual weight motion
point outward at this boundary. The formula is compatible with ordinary
finite configurations, for example a zero readout on a row that sees a
positive-residual sample. Thus the coupled dynamics supplies no automatic
copositivity invariant of this form. A capture proof must preserve a
strict margin quantitatively before reaching the boundary.

A deterministic sufficient margin estimate is also explicit. If a set
\(P\) of rows has \(w_i\ge m>0\), every remaining negative
weight has \(w_i\ge-M\), and

\[
 \|W_Pu\|\ge a\|u\|\quad(u\ge0),\qquad
 \|W_{P^c}\|\le B,
\]

then \(u^\top Su\ge(ma^2-MB^2)\|u\|^2\) on the positive
cone. This permits a small negative-head population with bounded
amplitudes. It does not bound those amplitudes for infinite training time.
In particular, finite-time bounds from bounded activations do not by
themselves give the uniform-in-time estimate required here. No Gaussian
probability claim for preservation of this margin is established in this
appendix.

### A small normalized first-layer energy does not preserve the cone margin

The high-order minimum \(g(z)=\tanh^{2k}z\) gives the exact
primitive
\(\Psi(z)=\sinh^2z/(2k)\). Thus its initial Gaussian mean
\(\mathbb E\Psi(N(0,1))\) is of order \(1/k\).
This is a useful small parameter for normalized energy and total weight
travel. The following exact example shows why that parameter alone cannot
control the weighted copositive margin, even if readouts stay bounded by a
constant times the positive label.

Fix \(Y\ge1\), take \(n>8Y^2\), use the orthogonal inputs,
labels \((-1,-1,Y)\), and outer activation
\(\phi_2(z)=\tanh^2z\). At the starting configuration set
\(W=I\), \(w_1=Y\), and choose \(a_0>0\) so that
\(\Psi(a_0)=4Y^2\). The first row of \(A\) is
\((a_0,0,0)\). For every other row set \(A_{j:}=(0,0,b)\),
where \(g(b)=1/2\), and choose

\[
 w_j=\frac{nY}{(n-1)\phi_2(1/2)}\qquad(j\ge2).
\]

The third sample is fitted exactly. The second has zero features. The
first sample sees only the first neuron. Every parameter outside that
single active first-sample path stays fixed under the full gradient flow:
the two activation derivatives vanish at zero, and the fitted sample has
zero residual. Thus, writing \(a=A_{11}\), \(\beta=W_{11}\),
and \(w=w_1\), the exact surviving subsystem has positive residual
\(r=1+w\phi_2(\beta g(a))/n\) while \(w\ge0\), and satisfies

\[
\begin{aligned}
 \dot w&=-\frac23r\phi_2(\beta g(a)),\\
 \dot\beta&=-\frac2{3n}r w\phi_2'(\beta g(a))g(a),\\
 \dot a&=-\frac23r w\phi_2'(\beta g(a))\beta g'(a).
\end{aligned}
\]

The exact invariant and readout-versus-feature identity are

\[
 n\beta^2-\Psi(a)=n-\Psi(a_0),\qquad
 \frac{d(w^2)}{da}
 =\frac{2\phi_2(\beta g(a))}
        {\beta g'(a)\phi_2'(\beta g(a))}
 \ge\frac{\Psi'(a)}2.
 \tag{14.12}
\]

The inequality follows from
\(2\phi_2(z)/\phi_2'(z)=\sinh z\cosh z\ge z\) for
\(z\ge0\). If \(a\) reached zero before \(w\), (14.12)
would give \(w^2\le Y^2-\Psi(a_0)/2=-Y^2\), a contradiction.
In fact \(w\) reaches zero at a strictly positive \(a_*\),
with \(\Psi(a_*)\ge2Y^2\), and crosses into negative values.
This occurs in finite time: \(\beta\ge1/\sqrt2\) and
\(g(a_*)\ge e^{-1/(4Y^2)}\), so \(-\dot w\) stays bounded
below by an absolute positive constant until the crossing.

Initially \(S=W^\top\operatorname{diag}(w)W\) has copositive
margin at least \(Y\). At the crossing its first diagonal entry
\(w\beta^2\) becomes negative. Yet

\[
 \frac{E_1(0)}n=\frac{4Y^2}{n},\qquad
 \|W(t)-W(0)\|_F=1-\beta(t)\le\frac{4Y^2}{n}
\]

up to that time, and the crossing time is at most a constant times \(Y\).
Consequently
\(\int_0^{t_*}\|U_{:1}(t)\|^2dt/n\le C Y/n\).
All readout magnitudes remain bounded by an absolute constant times \(Y\)
on this interval. By taking \(n\) large, these normalized budgets can
be made much smaller than \(1/k\) and \(1/(kY)\), respectively,
while the cone margin is nevertheless lost.

This is a counterexample to a deterministic inference from the averaged
energy and weight-travel budgets alone. It is not a statement about the
probability of this configuration under the canonical initialization, and
the displayed initial readout is not zero. A probabilistic capture proof
may still use the \(1/k\) parameter, but must additionally control how
the remaining first-feature energy is concentrated on individual second
rows, or control their accumulated negative readout impulses.

## 15. Periodic phases: full coupled identities and an open fitting region on the zero-head slice

This appendix addresses a possible full-measure bad basin for periodic
activations with orthogonal samples \(x_a=e_a\), \(a=1,2,3\).
It gives an obstruction at each fixed width. It does not exclude a bad
basin whose probability is merely bounded below uniformly in width.

### Feature coordinates retain the shared dynamics

For \(\phi_1(z)=c+\cos z\), write
\(U_{ja}=c+\cos A_{ja}\), \(Z=WU\), and
\(D_{ia}=w_i r_a\phi_2'(Z_{ia})\). The exact equations are

\[
 \dot U_{ja}=-\frac23[1-(U_{ja}-c)^2](W^\top D)_{ja},
 \qquad
 \dot W=-\frac2{3n}DU^\top.
 \tag{15.1}
\]

The open intervals \((k\pi,(k+1)\pi)\) for each first-layer
coordinate are invariant: their boundary hyperplanes have
\(\phi_1'=0\), so uniqueness prohibits finite-time crossing.
Every such interval has the same open feature range \((c-1,c+1)\).
Thus the phase-cell label carries no additional restriction on the values
of the individual first features.

In contrast, an individual zero of \(\phi_2'(Z_{ia})\) does not
freeze that preactivation. If
\(V_{ja}=1-(U_{ja}-c)^2\), then

\[
 \dot Z=-\frac2{3n}DU^\top U
           -\frac23W\big[V\odot(W^\top D)\big].
 \tag{15.2}
\]

Both terms mix coordinates. Only the stronger condition
\(\phi_2'(Z)=0\) entrywise forces both hidden layers to remain
fixed for arbitrary subsequent readout training. The results below use
the full equations (15.1)--(15.2).

For a strictly positive first activation, \(c>1\), define on the
open feature interval

\[
 \chi(u)=-(c+1)\log(1-u+c)+(c-1)\log(1+u-c).
\]

It obeys \(\chi'(u)=2u/[1-(u-c)^2]\). Equations (15.1)
therefore preserve, for every first row,

\[
 \sum_{a=1}^3\chi(U_{ja})-n\|W_{:j}\|^2.
 \tag{15.3}
\]

Since \(\chi(u)\to-\infty\) as \(u\downarrow c-1\),
the three features of any one row cannot all converge to the minimum
\(c-1\). Indeed their sum in (15.3) would tend to
\(-\infty\), while subtracting a nonnegative squared norm cannot
restore its finite initial value. This remains an obstruction when the
weights are unbounded. It does not forbid collapse to an interior value,
or cancellation between coordinates approaching opposite endpoints.

### Every width admits an open successful set on the exact zero-head slice

Here is a more general structural statement. Assume \(n\ge3\),
the inputs are \(e_1,e_2,e_3\), the first activation is nonconstant,
and the second activation has two distinct critical values: there are
finite real \(z_-\), \(z_+\) with

\[
 \phi_2'(z_-)=\phi_2'(z_+)=0,
 \qquad \phi_2(z_-)\ne\phi_2(z_+).
 \tag{15.4}
\]

Assume the activations are analytic with bounded real derivatives, as in
the original contract. For every label vector \(y\in\mathbb R^3\),
there is a nonempty open set of hidden parameters \((A,W)\) such
that the full canonical flow initialized with exactly \(w=0\)
converges to zero training loss. A nonconstant real periodic outer
activation satisfies (15.4), by its distinct maximum and minimum values.

First construct one exactly fitting trajectory. Any two distinct real
numbers \(u,v\) can supply a full-rank three-by-three matrix using
only those two entries: the matrix
\((v-u)I+u\mathbf1\mathbf1^\top\) has determinant
\((v-u)^2(v+2u)\). If it is singular, interchange \(u,v\);
both determinants cannot vanish unless \(u=v=0\), contrary to
distinctness.

Choose two attained values of \(\phi_1\), use this construction
for the first three rows of an \(n\)-by-three feature matrix
\(U_*\), and assign any attained values to its other rows. Since
the inputs are orthogonal, entries of \(A_*\) can realize these
features independently. Likewise construct a full-column-rank matrix
\(H_*\) from the two values in (15.4), and choose each entry of
\(Z_*\) to be the corresponding \(z_-\) or \(z_+\).
Set

\[
 W_*=Z_*(U_*^\top U_*)^{-1}U_*^\top.
\]

Then \(W_*U_*=Z_*\) and \(\phi_2'(Z_*)=0\) entrywise.
Both hidden layers remain exactly fixed for every readout value. The
zero-readout trajectory has residual

\[
 r(t)=-\exp\left[-\frac{2t}{3n}H_*^\top H_*\right]y,
\]

and its readout converges to
\(w_*=nH_*(H_*^\top H_*)^{-1}y\). This is an actual coupled
network trajectory with a positive definite initial readout feature Gram.

To prove that success persists on an open set, first rescale parameter
coordinates by the square roots of their mobilities. In those coordinates,
denoted \(\xi\), the canonical dynamics is ordinary gradient flow
for \(L=\|r\|^2/3\). If \(J(\xi)\) is the prediction
Jacobian, then

\[
 \dot r=-\frac23J J^\top r,
 \qquad \dot\xi=-\frac23J^\top r.
\]

At the finite limiting fitting point above, the readout block alone gives
\(J J^\top\succeq H_*^\top H_*/n\succ0\). Choose a small
closed parameter ball there on which
\(J J^\top\succeq\lambda I\) and \(\|J\|\le B\),
with \(\lambda,B>0\). As long as a trajectory stays in this ball,

\[
 \|r(t)\|\le e^{-2\lambda(t-t_0)/3}\|r(t_0)\|,
 \qquad
 \int_{t_0}^{\infty}\|\dot\xi(t)\|dt
       \le\frac{B}{\lambda}\|r(t_0)\|.
\]

Starting in a smaller concentric ball with sufficiently small residual
therefore prevents exit from the first ball and yields zero loss and a
finite parameter limit. The explicitly constructed trajectory enters this
region at a finite time. Continuous dependence of the full finite-time
flow on its initial parameters now supplies an open neighborhood of
\((A_*,W_*,w=0)\) within the exact zero-readout slice whose
trajectories also enter it. This proves the statement; it does not use a
fixed-feature approximation for neighboring trajectories.

For \(\phi_1=c+\cos\), the two feature values used above can be
chosen strictly inside \((c-1,c+1)\). They can then be realized
inside any prescribed product of first-coordinate phase cells. Thus every
such product cell, with \(W\) allowed to vary, contains an open
successful set. Independent Gaussian hidden initialization gives positive
probability to each nonempty open set. In particular, at every fixed
\(n\ge3\), a bad attracting phase cannot have full Gaussian or
Lebesgue measure in all initial hidden coordinates, either globally or
conditional on any prescribed first-layer product cell.

The positive probability just proved may decrease arbitrarily rapidly
with width. It therefore does not contradict the original conjecture,
which asks only for a bad probability bounded below, rather than a
full-measure bad basin. Nor does this proof establish success for almost
every \(A\) conditional on each individual fixed matrix \(W\).

## 16. What a conserved-resource or determinant route would have to overcome

This appendix investigates finite-width conserved quantities as a possible
source of a positive terminal floor. It provides structural restrictions,
not a new failure witness.

### Hidden-only constraints cannot exclude interpolation in the initial component

Fix any hidden initialization whose second-layer feature matrix
\(H\in\mathbb R^{n\times3}\) has full column rank. Then

\[
 w_{\rm fit}=nH(H^\top H)^{-1}y
\]

interpolates the labels while keeping both hidden layers fixed. More
strongly, the continuous path
\((A,W,w)=(A_0,W_0,s w_{\rm fit})\), \(0\le s\le1\),
has loss \((1-s)^2L(0)\). It preserves every constraint involving
only \((A,W)\), including all first-layer phase cells and all
hidden-only conserved quantities. It remains in the initial sublevel set
and in the connected component of every such common level set.

Thus a random finite-width resource that depends only on hidden
parameters cannot make interpolation topologically inaccessible from the
initial state. This observation does not say that gradient flow follows
the displayed path. A dynamical rank-collapse argument could still work,
but inaccessible representability cannot follow solely from these
hidden-only constraints.

### No nonconstant smooth universal balance law can depend only on \((W,w)\)

Assume \(X=I_3\), \(\phi_1\) is nonconstant, and
\(\phi_2=\phi\) is nonaffine, real analytic on the whole real
axis, with globally bounded derivative. Let \(C(W,w)\) be a
globally \(C^1\) function that is conserved by the canonical flow
for every label vector and every parameter initialization, including
arbitrary readout values. Then
\(C\) is constant.

At any fixed \((W,w)\), arbitrary labels permit a residual supported
on just one sample. The corresponding first feature column \(u\)
ranges over an open box because the first activation is nonconstant.
Conservation therefore requires

\[
 C_w\cdot\phi(Wu)+\frac1n
       \sum_i w_i\phi'((Wu)_i)(C_Wu)_i=0.
 \tag{16.1}
\]

Suppose first that \(W\) is invertible and every \(w_i\ne0\).
Set \(z=Wu\), \(a=C_w\), and
\(B_{ij}=(w_i/n)(C_WW^{-1})_{ij}\). Analytic continuation of
(16.1) from its nonempty open set gives

\[
 \sum_i a_i\phi(z_i)+\sum_{i,j}B_{ij}z_j\phi'(z_i)=0
 \qquad(z\in\mathbb R^n).
 \tag{16.2}
\]

For distinct indices, differentiating in \(z_i,z_j\) yields
\(B_{ij}\phi''(z_i)+B_{ji}\phi''(z_j)=0\).
The function \(\phi''\) is nonconstant: a constant second
derivative and bounded first derivative would make \(\phi\)
affine. Hence every off-diagonal entry of \(B\) vanishes. The
remaining one-variable identities imply

\[
 (a_i+B_{ii})\phi'(z)+B_{ii}z\phi''(z)=0.
\]

Expanding \(\phi'\) at zero shows that a nonzero \(B_{ii}\)
would force \(\phi'\) to be one monomial. Analytic continuation
and boundedness on the real axis would then make that monomial constant,
again contradicting nonaffinity. Thus \(B_{ii}=a_i=0\), so
\(C_W=C_w=0\) on the dense open set under consideration.
Continuity of the gradient makes it zero everywhere, proving the claim.

This theorem is stronger than a quadratic-balance audit but has explicit
limits. It does not classify quantities involving \(A\), quantities
special to one fixed label vector or only its zero-head reachable set,
or discontinuous component labels.
The known first-layer balances involve \(A\) and are consistent with
it.

### Determinant sign is often a gauge choice

If \(\phi_2\) is even, flipping one row of \(W\) leaves
the network function unchanged. If \(\phi_2\) is odd, flipping
that row and the corresponding coordinate of \(w\) leaves it
unchanged. These transformations are Euclidean sign isometries commuting
with all canonical mobilities. They preserve the exact zero-readout slice
and the Gaussian initialization law, and map complete training trajectories
to trajectories with identical predictions at every time. They reverse
\(\det W\).

Likewise, if \(\phi_1\) is odd, flipping a first-layer row and
the corresponding column of \(W\) preserves the function and the
canonical flow for any outer activation. It again reverses \(\det W\).
Consequently initial determinant sign alone cannot distinguish success
from failure in any of these parity classes. A putative half-probability
branch selector must be invariant under these function-preserving
transformations.

### For periodic outer activations, determinant sign need not even be conserved from \(w=0\)

For clarity, take \(\phi_2(z)=d+\cos z\), and define
\(F(z)=\phi_2(z)\phi_2'(z)\). There are arbitrarily small
nonzero \(t\) for which \(2F(t)-F(2t)\ne0\). Otherwise the
analytic identity \(F(2t)=2F(t)\) would make \(F\) linear;
periodicity would force it to vanish, contradicting the nonconstant
activation.

Choose a nonzero feature value \(m\) in an open attained interval
of the first activation. For sufficiently small such \(t\), prescribe
the first three entries of one feature column to be
\((m+t,m,m-t)\). On the first three hidden coordinates use

\[
 \overline W=
 \begin{pmatrix}1&-1&0\\0&1&-1\\1&0&-1\end{pmatrix},
\]

and, if \(n>3\), append an identity block. This matrix has rank
\(n-1\). Its right null vector is supported on the first three
coordinates and equals \(k=(1,1,1)\) there; its left null vector
equals \(v=(1,1,-1)\). The chosen feature column produces
preactivations \((t,t,2t)\) in those three rows.

Use labels \(y=(1,0,0)\) and initialize \(w=0\). Then
\(\dot W(0)=0\), but the exact acceleration is

\[
 \ddot W(0)=\frac4{9n}F(Z_{:1}(0))U_{:1}(0)^\top.
\]

Its contraction with the left and right null vectors is proportional to

\[
 [2F(t)-F(2t)]\,[U_{:1}(0)\cdot k]
 =3m[2F(t)-F(2t)]\ne0.
\]

The determinant therefore has a nonzero second derivative at this
singular zero-head initialization. At a sufficiently small fixed positive
time, its sign is nonzero. Continuous dependence supplies an open set of
nearby initial invertible matrices with the opposite determinant sign
whose trajectories change sign before that time. Gaussian initialization
assigns this open set positive probability at every fixed width.

This construction can also retain a full-rank initial feature Gram. The
other feature columns may be chosen freely in small open boxes. On the
rank-two image of the displayed three-by-three block, the outer feature
vectors \((\phi_2(s),\phi_2(t),\phi_2(s+t))\) locally span
\(\mathbb R^3\): a linear dependence valid on an open set would,
after a mixed derivative, force the coefficient of
\(\phi_2(s+t)\) to vanish, and then force the other two
coefficients to vanish. Choose two more columns to complete the span;
small perturbations preserve the resulting positive definite Gram.

This rules out an exact determinant-sign conservation law even on the
zero-readout slice for this periodic family. It provides no uniform
probability estimate and no failure event. A genuinely new conservation
route would need a quantity involving the first layer and readout together,
or a label-specific invariant, and would need to explain why its level set
excludes the fitting path rather than merely constraining hidden resources.

## 17. Stationary-inflection lattices: variable jets permit local pinning, but the symmetric tilt has an open running set

This section concerns an exact two-dimensional gradient flow proposed as a
possible common-label capture mechanism. It is not a reduction proved valid
for the coupled network. Set

\[
 x_1=(1/2,\sqrt3/2),\qquad x_2=(1/2,-\sqrt3/2),\qquad
 x_3=x_1+x_2=(1,0),
\]

and, for a fixed \(0<\epsilon<1\), define

\[
 \phi(z)=z-\frac{\sin(2\pi z)}{2\pi}
       -\frac{2\epsilon}{3\pi}\sin^3(\pi z),\qquad
 F(z)=\phi'(z)=2\sin^2(\pi z)(1-\epsilon\cos\pi z).
\]

The function is entire and its derivative is bounded on every horizontal
strip of finite width. It is strictly increasing, \(\phi(k)=k\) for
integers \(k\), and \(F\) is even and two-periodic. At an integer,

\[
 \phi(k+h)=k+\beta_k h^3+O(h^5),\qquad
 \beta_k=\frac{2\pi^2}{3}[1-\epsilon(-1)^k].
\]

Write \(H=(2\pi^2/3)(1+\epsilon)\) and
\(L=(2\pi^2/3)(1-\epsilon)\) for the odd-site and even-site
coefficients. If the first two preactivations \(p=A\cdot x_1\) and
\(q=A\cdot x_2\) are odd integers, their sum is even. In orthonormal
local input coordinates \(h=(u,v)\), the contrast potential
\(\phi(p)+\phi(q)-\phi(p+q)\) has cubic term

\[
 (H/4-L)u^3+(9H/4)uv^2.
\]

Its restriction to the unit circle has a strictly positive local minimum
at \((1,0)\) when \(L/H<1/4\), equivalently
\(\epsilon>3/5\). Thus unequal stationary jets remove the harmonic
cubic obstruction for this local configuration.

There is also a direct local capture estimate. Under gradient descent of
this contrast potential, let \(\delta p,\delta q>0\) denote small
displacements from that odd-odd vertex and let
\(S=\delta p+\delta q\). Each coordinate boundary points inward,
and

\[
 \dot S=-\frac12\{F(p)+F(q)-2F(p+q)\}.
\]

Since \(\delta p^2+\delta q^2\ge S^2/2\), the condition
\(H>4L\) gives, in a sufficiently small triangle,
\(-C S^2\le\dot S\le-cS^2\) for positive constants \(c,C\).
Every point in that open triangle converges to the lattice vertex, with
\(S\) of order \(1/t\).

### The common-label tilt is not an all-phase pinning mechanism

Consider instead the exact Euclidean gradient flow of

\[
 V(A)=\tfrac12\phi(p)+\tfrac12\phi(q)+\phi(p+q).
\]

Define \(u=p+q\) and \(d=p-q\). Its equations are

\[
 \dot u=-\tfrac14\{F((u+d)/2)+F((u-d)/2)\}-F(u),
 \qquad
 \dot d=-\tfrac34\{F((u+d)/2)-F((u-d)/2)\}.
\]

The variable \(u\) decreases strictly except at lattice vertices.
The lines \(d=0\) and \(d=2\) are invariant, so the strip
\(0<d<2\) is invariant. Away from vertices, parameterizing an orbit
by \(u\) gives

\[
 \frac{d d}{d u}=b(u,d):=
 \frac{3[F((u+d)/2)-F((u-d)/2)]}
 {F((u+d)/2)+F((u-d)/2)+4F(u)}.
\]

Evenness and periodicity imply
\(b(-u,d)=-b(u,d)\) and \(b(u+4,d)=b(u,d)\). A trajectory
that crosses one complete horizontal period consequently has identity
return map in \(d\): the second half-period reverses the first.
The following argument establishes that a regular crossing orbit exists.

Start at \((u,d)=(0,1)\). Here \(\dot u=-1\). For
\(-1<u<0\), the vector field on \(d=1\) satisfies
\(\dot d>0\); indeed, with \(a=-\pi u/2\in(0,\pi/2)\),

\[
 F((u+1)/2)-F((u-1)/2)=-4\epsilon\cos^2(a)\sin(a)<0.
\]

The trajectory enters \(d>1\). The only possible limiting vertex
before crossing \(u=-1\) is \((-1,1)\). It cannot converge
there from this quadrant. To see this, set
\(s=u+1>0\), \(e=d-1\ge0\), and \(l=L/H\). For
\(r=e/s\), the leading angular equation has positive numerator

\[
 P_l(r)=(1+l)r^3+(1-l)r^2+(11-5l)r+3(1-l)>0
 \qquad(r\ge0).
\]

For each bounded range of \(r\),
\(\dot r=(3H/16)s P_l(r)+O(s^3)\). More usefully, the polar angle of \((s,e)\) has leading velocity
\(R a(\theta)\), with \(a\) continuous and strictly positive on
the entire closed first quadrant. This follows directly from
\(P_l(r)/(1+r^2)^{3/2}>0\), including its positive endpoint
limits. Higher terms are \(O(R^3)\). Any orbit converging to the
vertex would satisfy \(|\dot R|\le C R^2\), hence
\(\int^\infty R(t)\,dt=\infty\). Its angle would therefore
leave the quadrant, a contradiction. The orbit crosses \(u=-1\)
with \(1<d<2\).

For \(-2<u<-1\) and \(1<d<2\), put
\(s=u+2\in(0,1)\) and \(e=2-d\in(0,1)\). By evenness and
periodicity the two derivative values are
\(F(|s-e|/2)\) and \(F((s+e)/2)\). The latter is strictly
larger: their sine-square factors differ by
\(\sin(\pi s)\sin(\pi e)>0\), while
\(1-\epsilon\cos(\pi z)\) increases on \([0,1]\).
Consequently \(\dot d>0\) throughout this rectangle.

The only possible obstruction to crossing \(u=-2\) is convergence
to \((-2,2)\). Write \(s=u+2>0\) and
\(v=(d-2)/\sqrt3<0\). Both are orthonormal input coordinates up
to fixed translations. At this even-even vertex,

\[
 V-V_* = a s(s^2+v^2)+O((s^2+v^2)^{5/2}),\qquad a=9L/8>0.
\]

Moreover, the local potential is exactly odd in \(s\) and even in
\(v\). It can therefore be written
\(s H_0(s^2,v^2)\), where
\(H_0=a(s^2+v^2)+O((s^2+v^2)^2)\). For the polar angle
\(\theta\in(-\pi/2,0)\), differentiation gives

\[
 \dot\theta=R\sin\theta\,[a+O(R^2)].
\]

Thus the angle decreases, stays bounded away from zero after entering a
small neighborhood, and must reach the vertical boundary in finite
rescaled time \(\int R\,dt\). The same divergent-integral
argument excludes convergence to the vertex from \(v<0\).
The orbit crosses \(u=-2\) at a value strictly between \(1\)
and \(2\).

The slope reflection about \(u=-2\) now reflects this regular
half-orbit into the next half-period. It returns to \(d=1\) at
\(u=-4\), and repeats for all subsequent periods. This gives a
running orbit, with nonzero speed on a compact period. Continuous
dependence supplies an open interval of nearby initial phases that also
cross one period. Their return map is the identity, so they too run
forever. In particular, the running set has positive planar measure and
positive probability under any nondegenerate Gaussian law for \(A\).

This is an obstruction to the proposed *fixed symmetric tilted potential*
pinning almost every first-layer phase. It does not prove that these
running trajectories survive the full coupled network flow, and does not
rule out a width-uniform failure mechanism using a different tilt.

A further limitation of a fixed contrast-only phase is immediate: its
potential is odd and periodic, vanishes at every lattice vertex, and is
not identically zero. Exactly half of an isotropic Gaussian row lies in
its negative-potential region, by symmetry and analyticity. Such a row
cannot converge to a lattice vertex while following its descending
contrast gradient. This half-space-in-probability statement cannot be
transferred to the network without controlling its time-dependent,
row-dependent forcing coefficients.

### An asymmetric perturbation removes the exact reversibility; its global drift remains open

The proposed repair

\[
 \phi_\delta(z)=\phi(z)+\frac{\delta}{\pi}\sin^4(\pi z),
 \qquad
 F_\delta(z)=2\sin^2(\pi z)
       [1-\epsilon\cos\pi z+\delta\sin(2\pi z)]
\]

retains strict monotonicity when \(\epsilon+|\delta|<1\).
It preserves all integer values and all cubic stationary jets, while
breaking oddness. Thus the local pinning cones above persist, whereas the
identity-return proof no longer applies.

There is an exact first-variation formula on every compact family of
regular unperturbed running orbits. Let \(d_0(u;\xi)\) be the
unperturbed graph starting at \(d_0(0;\xi)=\xi\), and put
\(J(u;\xi)=\partial_\xi d_0(u;\xi)>0\). Define

\[
 F_1(z)=2\sin^2(\pi z)\sin(2\pi z),\qquad
 p=(u+d_0)/2,\quad q=(u-d_0)/2,
\]

\[
 D_k=F_k(p)-F_k(q),\qquad
 S_k=F_k(p)+F_k(q)+4F_k(u),\qquad k=0,1,
\]

where \(F_0=F\). If \(P_\delta\) is the full return from
\(u=0\) to \(u=-4\), then

\[
 P_\delta(\xi)=\xi+\delta M(\xi)+O(\delta^2),\qquad
 M(\xi)=\int_0^{-4}
 \frac{3(D_1S_0-D_0S_1)}{S_0^2 J(u;\xi)}\,du.
\]

The remainder is uniform on compact regular families. This follows by
variation of constants for the scalar graph equation; the unperturbed
full-return derivative is one. No sign for \(M\) has been established.
In particular, its unweighted integrand is not pointwise of one sign.
At the even horizontal sections,

\[
 b_\delta(0,d)=\frac{3\delta\sin\pi d}
                         {1-\epsilon\cos(\pi d/2)},\qquad
 b_\delta(2,d)=\frac{3\delta\sin\pi d}
                         {1+\epsilon\cos(\pi d/2)},
\]

whereas at odd integer sections
\(\partial_\delta b_\delta|_{\delta=0}=-3\sin\pi d\).
Consequently the favorable instantaneous outward displacement at the
even sections does not by itself determine the accumulated drift.

Two-periodicity still gives the glide symmetry
\(b_\delta(u-2,2-d)=-b_\delta(u,d)\). Write
\(T_\delta\) for the half-return from zero to minus two, and
\(R(d)=2-d\). On its domain the full return factors as

\[
 P_\delta=K_\delta^2,\qquad K_\delta=R\circ T_\delta.
\]

The map \(K_\delta\) reverses order. This does **not** force a
regular fixed point, because the running domain can be disconnected.
Indeed, at \(\delta=0\) a hypothetical regular fixed point would,
by the additional reflection symmetry, have an orbit satisfying
\(d(u)=2-d(-2-u)\) on its half-period. At \(u=-1\) this
forces \(d=1\), the stationary mixed-parity vertex. Hence no regular
half-return fixed orbit exists. Each connected running component is
exchanged with a different component.

Differentiating the identity \(P_\delta K_\delta=K_\delta
P_\delta\) at zero gives the useful consistency condition

\[
 M(K_0(\xi))=K_0'(\xi)M(\xi).
\]

Thus a drift of constant sign on one running component has the opposite
sign on its glide partner; symmetry imposes no zero within either
component. In principle a small perturbation could send every running
phase to an absorbing pinning boundary. The symmetric family of
running orbits alone cannot exclude this repair.

If a regular periodic running orbit does survive, its full-return
multiplier for reversed gradient time is the reciprocal of its forward
multiplier. Such an orbit cannot be repelling for both signs of a fixed
row force. This conditional observation supplies no obstruction when the
perturbation removes all regular running orbits. Proving a definite sign
of the displayed drift on each running component, including control near
its singular pinning endpoints, is the remaining precise two-dimensional
problem. Even its resolution would still require a separate derivation
of the corresponding phase forcing from the shared, time-dependent
canonical network flow.

## 18. Equilateral quadratic lattices give an exact almost-everywhere pinning potential

This is a positive phase-flow result, independently checked by a scoped
prompt-only calculation. It does not establish capture by the canonical
network. Let \(x_1,x_2,x_3\in\mathbb R^2\) be unit vectors with
\(x_1+x_2+x_3=0\). Thus their pairwise inner products are \(-1/2\).
For \(B>0\), define the entire, strip-bounded-derivative activation

\[
 \phi_B(z)=z-\frac{\sin(2\pi z)}{2\pi}
          +\frac B{2\pi}(1-\cos(2\pi z)).
\]

It satisfies \(\phi_B(k)=k\), \(\phi_B'(k)=0\), and
\(\phi_B''(k)=2\pi B\) at every integer. Define

\[
 V(A)=\sum_{a=1}^3\phi_B(A\cdot x_a),\qquad
 \Lambda=\{A:A\cdot x_a\in\mathbb Z\text{ for all }a\}.
\]

The set \(\Lambda\) is a rank-two lattice, and \(V\) is
\(\Lambda\)-periodic because the linear terms cancel. The exact
thresholds are

\[
 V\ge0\ \Longleftrightarrow\ B\ge1/\sqrt3,
 \qquad
 \{V=0\}=\Lambda\text{ with }V\ge0
 \ \Longleftrightarrow\ B>1/\sqrt3.
\]

All local minima are lattice points if and only if \(B\ge\sqrt3\).
For \(B>\sqrt3\), Euclidean gradient descent on \(V\) converges
to \(\Lambda\) for Lebesgue-almost every initial phase.

### Exhaustive critical-point calculation

Put \(\theta_a=2\pi A\cdot x_a\), so
\(\sum_a\theta_a=0\), and write

\[
 2\pi V=\sum_{a=1}^3 f(\theta_a),\qquad
 f(\theta)=B(1-\cos\theta)-\sin\theta.
\]

Let \(R=\sqrt{B^2+1}\) and
\(\delta=\arctan(1/B)\). Then
\(f'(\theta)=R\sin(\theta-\delta)\) and
\(f''(\theta)=R\cos(\theta-\delta)\).
Since the only relation among the inputs has equal coefficients,
criticality is equivalent to equality of the three values
\(f'(\theta_a)\). Equal sine values have at most two distinct
arguments modulo \(2\pi\). The critical triples therefore are

\[
 (0,0,0),\quad (2\pi/3,2\pi/3,2\pi/3),\quad
 (4\pi/3,4\pi/3,4\pi/3),
\]

and the three permutations of

\[
 (\pi-2\delta,\pi-2\delta,4\delta).
\]

For the mixed case, if two arguments equal \(t\), the third must be
\(\pi+2\delta-t\); imposing their sum modulo \(2\pi\)
gives the displayed values. This proves exhaustiveness.

The identity \(\sum_a x_ax_a^\top=(3/2)I\) gives
\(\nabla^2V=2\pi\sum_a f''(\theta_a)x_ax_a^\top\).
The critical values and Hessian eigenvalues are as follows. Set
\(h=B(B^2-3)/(B^2+1)\).

| Critical phases modulo \(2\pi\) | \(2\pi V\) | Eigenvalues of \(\nabla^2V\) |
|---|---:|---|
| \((0,0,0)\) | \(0\) | \(3\pi B,3\pi B\) |
| \((2\pi/3,2\pi/3,2\pi/3)\) | \(\frac32(3B-\sqrt3)\) | \(\frac{3\pi}{2}(\sqrt3-B)\), repeated |
| \((4\pi/3,4\pi/3,4\pi/3)\) | \(\frac32(3B+\sqrt3)\) | \(-\frac{3\pi}{2}(\sqrt3+B)\), repeated |
| A mixed triple | \(4B^3/(B^2+1)\) | \(\pi h,-3\pi h\) |

For a mixed triple the repeated arguments have \(f''=-h\), while
the singleton has \(f''=h\). Its Hessian is consequently
\(2\pi h(2x_ax_a^\top-(3/2)I)\), which verifies the final
row. The mixed critical points are saddles whenever \(B\ne\sqrt3\).
For \(B>\sqrt3\), the two nonzero diagonal points are maxima
and the lattice is the unique minimum on the quotient torus.
For \(0<B<\sqrt3\), the \(2\pi/3\) diagonal is a second
strict minimum.

At \(B=\sqrt3\), the three mixed points merge with that diagonal.
For phase displacements \(u_1+u_2+u_3=0\), the first nonzero
term of \(2\pi(V-V_*)\) is \(-u_1u_2u_3\), which changes
sign; the merged point is not a minimum. Compactness now gives, for all
\(B>0\),

\[
 \min_A 2\pi V(A)=\min\{0,\tfrac32(3B-\sqrt3)\}.
\]

This proves both nonnegativity thresholds and the stated classification
of local minima.

### Almost-everywhere capture for the actual two-dimensional phase flow

For \(B>\sqrt3\), consider \(\dot A=-\nabla V(A)\).
The periodic vector field is globally Lipschitz. On the compact quotient,
\(\dot V=-\|\nabla V\|^2\), so the squared gradient is
integrable. Its time derivative is bounded; uniform continuity then
implies \(\nabla V(A(t))\to0\). The omega-limit set is connected
and lies in the finite critical set, and hence consists of one point.
Once the trajectory stays in a small quotient neighborhood of that point,
its continuous lift stays in one fixed lattice translate. Thus every
trajectory also converges in \(\mathbb R^2\).

The two maxima have no nontrivial local forward basin: sufficiently near
a strict maximum, squared distance increases under gradient descent.
At each saddle the linearized flow has one contracting and one expanding
direction. In a sufficiently small neighborhood its local set of
forward-trapped initial conditions lies in a one-dimensional Lipschitz
graph. One elementary justification uses the difference of two trapped
solutions: in the cone where the expanding coordinate dominates, the
difference remains in that cone and expands. Two trapped solutions
therefore cannot have the same contracting coordinate, and the same cone
estimate bounds the graph slope. Such a graph has planar measure zero.
Every trajectory converging to a saddle eventually remains in this local
set. Integer-time flow maps are smooth diffeomorphisms, so the full saddle
basin is a countable union of inverse images of null sets. All exceptional
basins are null, proving almost-everywhere lattice capture.

A positive scalar time change \(\dot A=-c(t)\nabla V(A)\)
retains this conclusion if \(\int_0^\infty c(t)\,dt=\infty\).
Positivity of the multiplier alone does not provide the needed infinite
phase clock.

### The signed-readout obstruction remains concrete

The preceding potential is useful precisely because it has a true global
pinning landscape, unlike the symmetric stationary-inflection tilt in
Section 17. Its sign, however, makes it incompatible with a negative
head under a fixed positive normal residual. In the reduced readout/phase
system with residual \(\eta(1,1,1)\), \(\eta>0\), after absorbing
a common positive constant into time,

\[
 \dot w=-\eta V(A),\qquad
 \dot A=-\eta w\nabla V(A).
\]

When \(B>\sqrt3\), a negative head remains negative because
\(\dot w\le0\); its phase ascends \(V\). A phase starting
with \(V>0\) cannot approach a zero-valued lattice point while
following that ascent. Starting this reduced system at \(w=0\)
actually gives a negative head immediately at every nongrid phase.
Thus the global pinning theorem is not, by itself, a zero-readout capture
mechanism. These equations are an exact reduced model, not an asserted
replacement for the coupled two-layer dynamics.

There is also a direct obstruction at a full two-layer lattice critical
point when the outer activation is \(\phi_B\). Let
\(U_{ja}=\phi_1(A_j\cdot x_a)\), assume \(U\mathbf1=0\),
and suppose every entry of \(Z=WU\) is an integer. Let the residual
be \(r=\eta\mathbf1\), with \(\eta>0\). Vary just one row of
\(W\), so its induced phase variation is \(v\in\operatorname{row}(U)\).
The first output variation vanishes because \(\phi_B'(Z)=0\).
For loss \(\|r\|^2/3\), the second variation along this direction is

\[
 \delta^2L=\frac{4\pi B\eta}{3n}\,w_i\,\|v\|^2.
\]

If \(U\ne0\), any negative head therefore supplies a strictly
negative Hessian direction. A lattice local minimum with this residual
must have no negative head. This is a statement about this particular
quadratic-grid branch, not a universal saddle classification.

Both signs are present initially with high probability for the proposed
activation. Indeed \(\phi_B(z)=z+e(z)\) with bounded periodic
\(e\). Conditional on a full-rank first-feature matrix, a Gaussian
row of \(W\) produces a nondegenerate Gaussian vector
\(Z_i\in\mathbb R^3\). For every nonzero label vector \(y\),

\[
 \dot w_i(0)=\frac23\,y\cdot\phi_B(Z_i)
\]

takes both signs with strictly positive conditional probability, because
its linear part \(y\cdot Z_i\) is unbounded in both directions and
the remaining term is bounded. If the initial normalized first-feature
Gram converges to a positive definite matrix, these sign probabilities
are bounded away from zero with high probability. Conditional row
independence then makes the all-positive initial-velocity event
exponentially small in width. A full capture argument must explain later
sign changes or a different critical branch.

The positive-definite first-feature condition is compatible with this
activation and these rank-two inputs. If
\(\sum_a v_a\phi_B(A\cdot x_a)=0\) identically, boundedness of
the periodic corrections forces \(\sum_a v_ax_a=0\). Thus
\(v\) is proportional to \(\mathbf1\), but its remaining
feature combination is a multiple of the nonzero function \(V\).
Hence \(v=0\), and the Gaussian population feature Gram is positive
definite. Conditional nondegenerate Gaussian outer phases likewise give
a positive definite outer population Gram.

Making the activation odd can correlate a head-sign flip with phase
reflection, but it does not supply a global pinning argument for free.
For any nonconstant odd periodic contrast potential \(V\), both
\(\{V<0\}\) and \(\{V>0\}\) are open. Descent from the
former cannot approach a zero-valued lattice, and ascent from the latter
cannot do so. A proposed odd repair must prove the required correlation
between phase, head sign, and the earlier label-fitting dynamics; parity
alone does not remove these open obstructing sets. No such correlation or
full canonical capture theorem is established here.

## 19. Activation-independent identities for a possible universal nonfailure theorem

The investigation was redirected toward disproving the existential failure
conjecture. This section records statements valid for every admissible
activation pair and every fixed width. They restrict both finite and
noncompact failures; they do not yet exclude failures from Gaussian
initialization.

Let \(X\in\mathbb R^{3\times3}\) contain the three unit inputs,
and define

\[
 S=AX,\quad U=\phi_1(S),\quad Z=WU,\quad H=\phi_2(Z),\quad
 f=H^\top w/n,\quad r=f-y,\quad L=\|r\|^2/3.
\]

The activations act entrywise. Put \(P_1=\phi_1'(S)\),
\(P_2=\phi_2'(Z)\), and
\(B=W^\top\operatorname{diag}(w)P_2\). The prescribed mobilities
are \((n,1,n)\), and \(w(0)=0\). All limits below take time to
infinity at each fixed width.

### Exact dissipation and sub-square-root parameter displacement

The canonical gradient flow satisfies

\[
 -\dot L=
 \frac{\|\dot A\|_F^2}{n}+\|\dot W\|_F^2
 +\frac{\|\dot w\|^2}{n}.
\tag{19.1}
\]

Consequently it exists for all finite positive times. Indeed, the squared
speed in the displayed positive-definite metric is integrable on every
finite interval. Cauchy--Schwarz bounds displacement, preventing departure
from every compact set at a finite time; the smooth vector field then
continues the solution.

Writing the displacement norm in that same metric gives the
width-independent estimate

\[
 \left(\frac{\|A(t)-A(0)\|_F^2}{n}
 +\|W(t)-W(0)\|_F^2+\frac{\|w(t)\|^2}{n}\right)^{1/2}
 \le\sqrt{t\,[L(0)-L(t)]}.
\tag{19.2}
\]

More strongly, the left side is \(o(\sqrt t)\) at every fixed
width. To prove this, split the velocity integral at a fixed \(T\).
The initial portion divided by \(\sqrt t\) vanishes, while the
remaining portion divided by \(\sqrt t\) is bounded by the square
root of the energy dissipated after \(T\). Let \(t\to\infty\)
and then \(T\to\infty\). This little-oh statement need not be
uniform in width. It is consistent with the stipulated time-first order
of limits.

These estimates use no sign, monotonicity, or homogeneity property of the
activations. In particular, a proposed escape with parameter displacement
comparable to or faster than \(\sqrt t\) would contradict finite
loss dissipation.

### Zero readout imposes an exact asymptotic orthogonality condition

The head equation is \(\dot w=-(2/3)Hr\), so

\[
 \frac d{dt}\frac{\|w\|^2}{n}
 =-\frac43 f\cdot r
 =\frac43(f\cdot y-\|f\|^2).
\tag{19.3}
\]

Let \(L_\infty=\lim_{t\to\infty}L(t)\), which always exists.
Equation (19.2) and its little-oh refinement imply
\(\|w(t)\|^2/(nt)\to0\). Integrating (19.3) from the exact
zero-readout initialization therefore yields, without assuming prediction
convergence,

\[
 \frac1T\int_0^T y\cdot r(t)\,dt\longrightarrow-3L_\infty,
\tag{19.4}
\]

\[
 \frac1T\int_0^T y\cdot f(t)\,dt
 \longrightarrow\|y\|^2-3L_\infty,
 \qquad
 \frac1T\int_0^T\|f(t)\|^2\,dt
 \longrightarrow\|y\|^2-3L_\infty.
\tag{19.5}
\]

For example, (19.4) follows by substituting
\(f\cdot r=y\cdot r+\|r\|^2\) and using
\(\|r(t)\|^2\to3L_\infty\).

If the predictions converge to \(f_*\), these identities force

\[
 f_*\cdot(f_*-y)=0,\qquad
 \|f_*\|^2=y\cdot f_*=\|y\|^2-3L_\infty.
\tag{19.6}
\]

Thus any positive-loss limiting predictor must satisfy the orthogonality
condition of a partial least-squares projection. If initial descent is
strict, \(L_\infty<L(0)=\|y\|^2/3\), so that limiting predictor
cannot be zero. This is a necessary condition, not a contradiction:
nonzero vectors satisfying (19.6) exist for every intermediate loss.

### The exact remaining Gram condition

Define \(Q_1=U^\top U/n\), \(Q_2=H^\top H/n\), and use
\(\odot\) for entrywise multiplication. The exact tangent matrix
for the stipulated mobilities is

\[
 K=Q_2+
 Q_1\odot\frac{P_2^\top\operatorname{diag}(w^2)P_2}{n}
 +(X^\top X)\odot
 \frac{(P_1\odot B)^\top(P_1\odot B)}{n}.
\tag{19.7}
\]

Each summand is positive semidefinite, since each is a parameter-Jacobian
Gram matrix. Direct differentiation gives

\[
 \dot r=-\frac23Kr,\qquad
 \dot L=-\frac49r^\top Kr.
\tag{19.8}
\]

For \(y\ne0\), a smooth flow from the zero predictor cannot hit
zero loss at a finite time: a zero-loss point is an equilibrium, and
local uniqueness applied backward would make the earlier trajectory
constant. Therefore

\[
 \mu(t)=\frac{r(t)^\top K(t)r(t)}{\|r(t)\|^2}
\]

is well-defined at every finite time, and

\[
 L(t)=L(0)\exp\!\left[-\frac43\int_0^t\mu(s)\,ds\right].
\tag{19.9}
\]

The exact necessary-and-sufficient dynamical condition for zero terminal
loss is \(\int_0^\infty\mu(t)\,dt=\infty\). A stronger,
label-independent sufficient condition is

\[
 \int_0^\infty\lambda_{\min}(Q_2(t))\,dt=\infty.
\tag{19.10}
\]

Conversely, positive terminal loss necessarily entails

\[
 \int_0^\infty\lambda_{\min}(K(t))\,dt
 \le\frac34\log\frac{L(0)}{L_\infty}<\infty,
\tag{19.11}
\]

and the same bound holds with \(Q_2\) in place of \(K\).
Also the head contribution to (19.1) gives

\[
 \int_0^\infty\frac{\|H(t)r(t)\|^2}{n}\,dt
 \le\frac94\,[L(0)-L_\infty].
\tag{19.12}
\]

Thus failure requires the feature correlation with the residual to lose
sufficient strength over infinite time. Initial positive definiteness
alone supplies no estimate on that integral.

There is a modest analytic strengthening. If a three-by-three minor of
\(H(0)\) is nonzero, its value along the trajectory is a real-analytic
function of time. The vector field and each finite-time trajectory are
real analytic because the scalar activations are. That minor is not
identically zero, so its zeros are isolated on every finite time interval.
Consequently \(Q_2(t)\) is positive definite except possibly at a
discrete set of finite times. This still does not imply (19.10): a strictly
positive analytic function may be integrable on the positive half-line.
An asymptotic estimate, rather than finite-time rank preservation, is
needed.

### General norm balances contain uncontrolled homogeneity defects

For a scalar activation define
\(\chi_i(z)=z\phi_i'(z)-\phi_i(z)\). The exact identities are

\[
 \frac d{dt}\left(\|W\|_F^2-\frac{\|w\|^2}{n}\right)
 =-\frac4{3n}\sum_{i,a}r_a w_i\chi_2(Z_{ia}),
\tag{19.13}
\]

\[
 \frac d{dt}\left(\frac{\|A\|_F^2}{n}-\|W\|_F^2\right)
 =-\frac4{3n}\sum_{j,a}r_a B_{ja}\chi_1(S_{ja}).
\tag{19.14}
\]

They follow by taking the inner product of each parameter with its own
flow equation and using \(Z=WU\). These are conservation laws for
linear homogeneous activations, but the conjecture's assumptions impose
no sign or uniform relative bound on the defect terms. For instance the
admissible nonaffine activation \(\phi(z)=z+\sin z\) has bounded
strip derivative while \(\chi(z)=z\cos z-\sin z\) is unbounded
with both signs. Therefore deep-linear norm conservation cannot be
imported into this activation class.

Bounded first derivatives do supply width-independent upper growth bounds,
conditional only on normalized initial norms. If
\(M_i=\sup_{x\in\mathbb R}|\phi_i'(x)|\), then

\[
 \frac{\|U(t)\|_F}{\sqrt n}
 \le\sqrt3|\phi_1(0)|
 +M_1\|X\|_{\rm op}
 \left[\frac{\|A(0)\|_F}{\sqrt n}+\sqrt{tL(0)}\right],
\]

\[
 \|W(t)\|_{\rm op}\le\|W(0)\|_{\rm op}+\sqrt{tL(0)},
\]

\[
 \frac{\|H(t)\|_F}{\sqrt n}
 \le\sqrt3|\phi_2(0)|+
 M_2\|W(t)\|_{\rm op}\frac{\|U(t)\|_F}{\sqrt n}.
\tag{19.15}
\]

Together with \(\|w(t)\|/\sqrt n\le\sqrt{tL(0)}\), these
bound \(\|K(t)\|_{\rm op}\) by \(C(1+t)^2\), where \(C\)
depends on the displayed initial quantities and fixed problem data, not
explicitly on width. They give upper control; none gives the lower
residual-feature coercivity required by (19.9) or (19.10).

### What a universal refutation still needs

The identities above hold for arbitrary admissible activations and expose
the missing implication precisely. One must prove, from canonical
Gaussian initialization, that \(\int\mu=\infty\) with the
probability needed to rule out the conjecture's fixed positive failure
probability. Alternatively, one needs a complete classification and
avoidance argument covering both finite positive-loss limit sets and
noncompact positive-loss behavior.

Bounded parameter trajectories alone would not finish that task. They
make the gradient uniformly continuous, so (19.1) implies that every
cluster point is critical; an additional argument must exclude positive-
loss critical limits from the zero-readout Gaussian slice. For unbounded
trajectories, (19.2), (19.6), and (19.11) are necessary restrictions, but
they allow sub-square-root escape, partial-projection predictions, and
integrable residual coercivity. No activation-independent inequality
closing this final gap has been established.

### A universal interpolation theorem when the residual direction is fixed

There is a stronger positive result under one additional dynamical
condition. It applies automatically to a single training sample, and to
any multi-sample trajectory whose residual remains parallel to its
initial value. It uses no activation-specific inequality.

Let \(Y=\|y\|>0\), \(v=y/Y\), and suppose
\(r(t)=-\rho(t)v\) for all time, where \(\rho(0)=Y\).
Assume

\[
 q_0=v^\top Q_2(0)v>0.
\]

Then the canonical trajectory is bounded, converges in parameter space,
and interpolates, with

\[
 \rho(t)\le Y e^{-(2/3)q_0t}.
\tag{19.16}
\]

Its total path length in the mobility metric of (19.1) is at most
\(Y/\sqrt{q_0}\).

To prove this, introduce Euclidean parameter coordinates
\(u=w/\sqrt n\) and \(\eta=(A/\sqrt n,W)\), and define

\[
 h(\eta)=H(\eta)v/\sqrt n,\qquad
 \tau(t)=\frac23\int_0^t\rho(s)\,ds.
\]

The exact equations in this increasing time variable are

\[
 u_\tau=h(\eta),\qquad
 \eta_\tau=D_\eta h(\eta)^\top u,\qquad
 u_{\tau\tau}=D_\eta h\,D_\eta h^\top u.
\tag{19.17}
\]

Here \(D_\eta h\) is the Jacobian of the vector \(h\).
For \(R=\|u\|\), at every positive time,

\[
 R R_{\tau\tau}
 =\|u_\tau\|^2-R_\tau^2
 +\|D_\eta h^\top u\|^2\ge0.
\]

The zero-head initialization gives
\(R_\tau(0+)=\|h(\eta(0))\|=\sqrt{q_0}\).
Thus \(R_\tau\ge\sqrt{q_0}\). Since
\(v\cdot f=u\cdot h=RR_\tau\),

\[
 \frac d{d\tau}(v\cdot f)
 =R_\tau^2+RR_{\tau\tau}\ge q_0.
\]

Using \(v\cdot f=Y-\rho\) and
\(\dot\tau=(2/3)\rho\) proves (19.16). It also gives
\(\tau(\infty)\le Y/q_0\). Finally,

\[
 \|u_\tau\|^2+\|\eta_\tau\|^2
 =\frac d{d\tau}(v\cdot f).
\]

The integral of the right-hand side is \(Y\). Cauchy--Schwarz on
the finite \(\tau\)-interval bounds the total parameter path
length by \(\sqrt{(Y/q_0)Y}\). This proves convergence and the
claimed bound. All coordinates and their metric are exactly those of the
canonical model.

### Residual rotation is the exact obstruction to that convexity argument

For a general trajectory define instead

\[
 \rho=\|r\|,\qquad v=-r/\rho,\qquad
 \tau=\frac23\int_0^t\rho(s)\,ds,
\]

and regard \(h(\eta,v)=H(\eta)v/\sqrt n\) as a function of
both variables. The same coordinate equations hold, but now

\[
 u_{\tau\tau}=D_\eta h\,D_\eta h^\top u
 +\frac{H}{\sqrt n}v_\tau.
\tag{19.18}
\]

There are exact scalar identities

\[
 \rho_\tau=-\left(\|h\|^2+\|D_\eta h^\top u\|^2\right),
 \qquad
 RR_\tau=y\cdot v-\rho,
\tag{19.19}
\]

and

\[
 RR_{\tau\tau}
 =\|u_\tau\|^2-R_\tau^2
 +\|D_\eta h^\top u\|^2+y\cdot v_\tau.
\tag{19.20}
\]

The last term follows from
\(u\cdot Hv_\tau/\sqrt n=f\cdot v_\tau=y\cdot v_\tau\),
using \(f=y-\rho v\) and \(v\cdot v_\tau=0\).
Thus every term in the fixed-direction convexity calculation remains
nonnegative except the explicitly identified change of residual direction.
No growing hidden-feature factor multiplies that scalar term.

The quantity \(y\cdot v\) is bounded, but its derivative has no
proved sign or total-variation control under the current assumptions.
The phase-clock energy identity in (19.19) therefore does not yet yield
convexity or a lower bound on \(\int\mu\). What is proved is that
an admissible bad trajectory with initial positive definite \(Q_2\)
cannot keep its residual direction fixed throughout training. This
necessary residual rotation is compatible with the three-sample failure
conjecture and does not refute it.
