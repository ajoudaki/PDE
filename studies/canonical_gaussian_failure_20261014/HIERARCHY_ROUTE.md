# Analytic activation wells with shrinking bad loss floors

## Conclusion and scope

There is an explicit admissible activation pair with a sequence of genuine bad local minima of the full two-hidden-layer network. Their feature vectors tend to zero in amplitude and approach the label direction; their losses tend to zero and their readouts diverge. Thus the proposed geometry is possible under the common-strip and bounded-derivative assumptions.

This does **not** establish the requested Gaussian failure probability. For this construction, any two different levels already span the labels. A successful trajectory therefore has to eliminate every earlier feature direction and synchronize all rows at one level. No proof is supplied that the canonical flow performs this synchronization, reaches any such minimum from the zero-readout slice, or chooses a finite terminal level with probability bounded below uniformly in width.

This is a scoped theoretical calculation from the neutral assignment. No experiments, other studies, maintained book material, or external literature were used. The required mathematical skills were read. A subsequent supervisor message supplied the already-established obstruction to inferring readout-sign preservation from positive initial readout velocities; no argument below assumes that implication.

## Exact network and target

For width (n\), let (A\in\mathbb R^{n\times3}\), (W\in\mathbb R^{n\times n}\), and (w\in\mathbb R^n\). For samples (a=1,2,3\), write

\[
h_a^{(1)}=\phi_1(Ax_a),\qquad
z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=\phi_2(z_a^{(2)}),\qquad
f_a=\frac1n w^\top h_a^{(2)}.
\]

Activations act coordinatewise. The residual is (r=f-y\in\mathbb R^3\), and the loss is (L=\|r\|^2/3\). With block mobilities ((n,1,n)\), the exact gradient flow is

\[
\begin{aligned}
\dot w&=-\frac23\sum_a r_a h_a^{(2)},\\
\dot W&=-\frac{2}{3n}\sum_a r_a
  \bigl(w\odot\phi_2'(z_a^{(2)})\bigr)h_a^{(1)\top},\\
\dot A&=-\frac23\sum_a r_a
  \left[\phi_1'(Ax_a)\odot
  W^\top\bigl(w\odot\phi_2'(z_a^{(2)})\bigr)\right]x_a^\top.
\end{aligned}
\]

The target is a fixed choice of activations, inputs and labels for which the canonical Gaussian initialization

\[
A_{ij}(0)\sim N(0,1),\qquad W_{ij}(0)\sim N(0,1/n),\qquad w(0)=0
\]

has, uniformly for all sufficiently large (n\), a fixed positive probability of positive limiting loss, initial strict descent, and movement of both hidden feature layers. Time tends to infinity separately at each finite width. A width-independent lower bound on the positive limiting loss is not required.

## A fixed admissible hierarchy

Choose

\[
x_a=e_a\quad(a=1,2,3),\qquad
\phi_1(z)=\sin z,\qquad
\phi_2(z)=\frac{2+\sin z}{1+z^2},\qquad
y=(3,1,1)^\top.
\]

The inputs are unit vectors with no equal or antipodal pairs. Both activations are nonlinear and holomorphic on the common strip (\{z:|\operatorname{Im}z|<1/2\}\). Their first derivatives are uniformly bounded there. For the second activation, its only poles are at (\pm i\), while

\[
\phi_2'(z)=
\frac{(1+z^2)\cos z-2z(2+\sin z)}{(1+z^2)^2}.
\]

Writing (z=x+iu\) with (|u|<1/2\), the factors (z\pm i\) give

\[
|1+z^2|=|z-i||z+i|\ge x^2+\tfrac14.
\]

Sine and cosine are uniformly bounded on that strip, so the displayed derivative is bounded for bounded (x\) and decays as (|x|\to\infty\). The derivative of (\phi_1\) is bounded for the same reason.

Let

\[
\alpha_k=\frac{3\pi}{2}+2\pi k,\qquad
\beta_k=\alpha_k+\pi.
\]

For all sufficiently large integers (k\), (\phi_2\) has a strict local minimum at (a_k\) near (\alpha_k\) and the following strict local maximum at (b_k\) near (\beta_k\). Define their values by

\[
m_k=\phi_2(a_k),\qquad M_k=\phi_2(b_k),\qquad R_k=\frac{M_k}{m_k}.
\]

To verify the extrema and their asymptotics, set

\[
F(z)=(1+z^2)\cos z-2z(2+\sin z).
\]

The real critical points are exactly its zeros. For bounded real (s\), Taylor expansion gives, uniformly on bounded (s\)-intervals,

\[
\frac{F(\alpha_k+s/\alpha_k)}{\alpha_k}
=s-2+O(\alpha_k^{-2}),\qquad
\frac{F(\beta_k+s/\beta_k)}{\beta_k}
=-s-6+O(\beta_k^{-2}).
\]

The derivatives with respect to (s\) are respectively (1+O(\alpha_k^{-2})\) and (-1+O(\beta_k^{-2})\). Opposite signs at the endpoints of a small fixed interval around (2\), respectively (-6\), and these derivative bounds give a unique zero there. Consequently,

\[
a_k=\alpha_k+\frac2{\alpha_k}+O(\alpha_k^{-3}),\qquad
b_k=\beta_k-\frac6{\beta_k}+O(\beta_k^{-3}).
\]

At a zero of (F\), the sign of (\phi_2''\) is the sign of

\[
F'(z)=-(1+z^2)\sin z-2(2+\sin z).
\]

It is positive at (a_k\) and negative at (b_k\) for large (k\), proving the claimed types of extrema. Evaluating the activation gives

\[
\begin{aligned}
m_k&=\alpha_k^{-2}\bigl(1+O(\alpha_k^{-2})\bigr),\\
M_k&=3\beta_k^{-2}\bigl(1+O(\beta_k^{-2})\bigr),\\
R_k&=3\left(\frac{\alpha_k}{\alpha_k+\pi}\right)^2
  \bigl(1+O(\alpha_k^{-2})\bigr)
 =3-\frac{6\pi}{\alpha_k}+O(\alpha_k^{-2}).
\end{aligned}
\]

In particular (0<R_k<3\) for all sufficiently large (k\), and (R_k\to3\). The feature vector

\[
h_k=(M_k,m_k,m_k)^\top=m_k(R_k,1,1)^\top
\]

has amplitude tending to zero and satisfies

\[
\frac{h_k}{\|h_k\|}\longrightarrow\frac{y}{\|y\|}.
\]

## Exact bad local minima at every level

Fix (n\ge3\) and a sufficiently large (k\). Choose (A\) so that the matrix

\[
H^{(1)}=[h_1^{(1)}\ h_2^{(1)}\ h_3^{(1)}]\in\mathbb R^{n\times3}
\]

has full column rank. For example, take the first three rows of (A\) to be (\frac\pi6 e_1^\top,\frac\pi6 e_2^\top,\frac\pi6 e_3^\top\), and all remaining rows zero; then the first three rows of (H^{(1)}\) form (\tfrac12 I_3\), and all first-activation derivatives are nonzero. Choose every row of (W\) to produce

\[
(z_{i1}^{(2)},z_{i2}^{(2)},z_{i3}^{(2)})=(b_k,a_k,a_k).
\]

This is possible because (H^{(1)}\) has full column rank. Set every readout to the positive scalar

\[
w_i=s_k,\qquad
s_k=\frac{y^\top h_k}{\|h_k\|^2}
=\frac{3R_k+2}{m_k(R_k^2+2)}.
\]

The output is the orthogonal projection (f^{(k)}=s_kh_k\) of (y\) onto the line spanned by (h_k\). Put (\gamma_k=3-R_k>0\). Direct subtraction gives

\[
r^{(k)}=f^{(k)}-y
=\frac{\gamma_k}{R_k^2+2}(-2,R_k,R_k)^\top.
\]

Thus (r_1^{(k)}<0\), (r_2^{(k)},r_3^{(k)}>0\), and (r^{(k)\top}h_k=0\). Every second-activation derivative vanishes, so all hidden gradients vanish. The last orthogonality identity makes every readout gradient vanish. This is an exact critical point of the canonical network with its actual mobilities.

It is also a local minimum in the **full** parameter space, rather than only in a reduced model. In a sufficiently small neighborhood, all readouts remain positive and the scalar extremum inequalities give, for every row (i\),

\[
h_{i1}^{(2)}\le M_k,\qquad
h_{i2}^{(2)}\ge m_k,\qquad
h_{i3}^{(2)}\ge m_k.
\]

The signs of (r^{(k)}\) therefore imply

\[
r^{(k)\top}(h_i^{(2)}-h_k)\ge0.
\]

For any output (\widetilde f\) generated in this neighborhood,

\[
r^{(k)\top}\widetilde f
=\frac1n\sum_i \widetilde w_i
 r^{(k)\top}\widetilde h_i^{(2)}\ge0,
\qquad
r^{(k)\top}f^{(k)}=0.
\]

Expanding the loss around (f^{(k)}\) now yields

\[
\frac13\|\widetilde f-y\|^2
=\frac13\|r^{(k)}\|^2
 +\frac23r^{(k)\top}(\widetilde f-f^{(k)})
 +\frac13\|\widetilde f-f^{(k)}\|^2
\ge\frac13\|r^{(k)}\|^2.
\]

The positive loss and the readout size are

\[
L_k=\frac{2(3-R_k)^2}{3(R_k^2+2)}
\sim\frac{24\pi^2}{11\alpha_k^2}\longrightarrow0,
\qquad
s_k\sim\alpha_k^2\longrightarrow\infty.
\]

For fixed (n\), the Euclidean readout norm is (\sqrt n\,s_k\). The mean squared readout is (s_k^2\), so the divergence is not merely a width normalization effect.

These local minima are not asserted to have a basin intersecting (w=0\). The proof only establishes their existence and local minimality.

## Realizability and initial Gaussian nondegeneracy

The fixed labels are realizable for every (n\ge3\). Choose two positive values (u\ne v\) in the real range of (\phi_2\). The three feature rows

\[
(u,v,v),\qquad(v,u,v),\qquad(v,v,u)
\]

form an invertible matrix: its eigenvalues are (u-v,u-v,u+2v\). Using the preceding full-rank (H^{(1)}\), choose the first three rows of (W\) to realize their scalar preimages. Set all other readouts to zero and solve the resulting invertible three-dimensional linear system for the first three readouts, including the factor (n\). This realizes (y\) exactly with finite parameters.

The initial recursive Gaussian feature Gram is positive definite. With (x_a=e_a\), the first-layer Gaussian preactivations are independent standard normals. Oddness of sine gives zero cross moments and

\[
Q^{(1)}=qI_3,\qquad q=\mathbb E[\sin^2G]>0,
\quad G\sim N(0,1).
\]

The recursive second-layer Gaussian preactivations are therefore independent (N(0,q)\) variables. If (Z\sim N(0,q)\), (\mu=\mathbb E[\phi_2(Z)]\), and (v=\operatorname{Var}(\phi_2(Z))\), then

\[
Q^{(2)}=vI_3+\mu^2\mathbf1\mathbf1^\top\succ0.
\]

Here (v>0\) because (\phi_2\) is continuous and nonconstant and the Gaussian has full real support.

Initial strict descent is automatic for this candidate at every finite width. Every component of every second-layer feature vector is positive on the real axis, and all labels are positive. If (H^{(2)}\in\mathbb R^{n\times3}\) has these feature vectors as columns, then every component of (H^{(2)}y\) is positive. At (w=0\), only the readout gradient contributes to loss dissipation, giving

\[
\left.\frac{dL}{dt}\right|_{t=0}
=-\frac4{9n}\|H^{(2)}(0)y\|^2<0.
\]

No claim about almost-sure hidden-feature movement is needed for the negative capture assessment: an event satisfying the positive limiting-loss condition has not been established in the first place.

## Why a static finite-particle hierarchy fails

There is a general finite-dimensional obstruction to the proposed informal argument “a finite sample occupies only finitely many levels, so it leaves a positive floor.” Suppose nonzero vectors (g_k\in\mathbb R^3\) satisfy

\[
\frac{g_k}{\|g_k\|}\longrightarrow\frac{y}{\|y\|}.
\]

Their linear span is a closed subspace of (\mathbb R^3\); it contains the limit direction and hence (y\). A basis of that span contains at most three members of the original dictionary. Thus at most three fixed levels already fit (y\) using unrestricted signed readouts. If independently sampled fixed well labels put positive probabilities (p_j\) on those particular levels, the probability of missing any one of them is at most

\[
\sum_j(1-p_j)^n\longrightarrow0.
\]

This statement applies to a fixed dictionary and fixed independent basin assignment. It is not a theorem about the interacting canonical dynamics.

For the explicit hierarchy above the obstruction is stronger: **two distinct ratios suffice**. If (R_j\ne R_k\), then

\[
y=c_jh_j+c_kh_k,
\qquad
c_jm_j=\frac{3-R_k}{R_j-R_k},\qquad
c_km_k=\frac{R_j-3}{R_j-R_k}.
\]

When (R_j<R_k<3\), the older level has a negative coefficient and the newer one a positive coefficient. There are infinitely many distinct ratios because (R_k<3\) and (R_k\to3\).

At any critical point, readout stationarity requires (r^\top h_i^{(2)}=0\) for **every** row, including rows whose readout is zero. If two present rows are (h_j,h_k\) with distinct ratios, then (r^\top y=0\) by the preceding representation. Readout stationarity also gives (r^\top f=0\). Hence

\[
\|r\|^2=r^\top(f-y)=0.
\]

Therefore a bad critical point consisting of hierarchy rows cannot retain two distinct ratios, even by setting one level's readouts to zero.

The canonical readout dynamics expose the same problem before stationarity. At the residual of level (k\), a row at level (j\) satisfies

\[
r^{(k)\top}h_j
=\frac{2m_j\gamma_k}{R_k^2+2}(R_k-R_j).
\]

If (R_j<R_k\), its readout velocity is negative. A better level with a larger ratio has positive readout velocity at the old level's residual. This is exactly the signed combination needed for interpolation. Positive initial readout velocities do not exclude the later sign change.

## The remaining dynamical obligation

The explicit construction reduces the open problem to a strong dynamical statement, rather than closing it. One would need a fixed event (E_n\) of canonical Gaussian initializations, with (\inf_{n\ge n_0}\mathbb P(E_n)>0\), such that on (E_n\):

1. The full coupled ((A,W,w)\) flow enters a sequence of hierarchy stages from (w(0)=0\).
2. Every row carrying an earlier ratio is transported to the next common ratio before signed readout interpolation resolves the residual.
3. Each finite-width trajectory has a finite terminal stage (K_n\), with all rows synchronized there and positive residual limit (L_{K_n}\).
4. Both hidden feature layers move along the trajectory.

The hierarchy could in principle have (K_n\to\infty\), so (L_{K_n}\to0\), without contradicting the desired finite-width positive-loss event. However, finite particle number alone supplies no reason for a finite terminal stage: each particle has continuous, unbounded parameters and may traverse infinitely many wells as time tends to infinity. Nor does the existence of increasingly distant Gaussian tail particles supply synchronization. Retaining a useful tail particle together with an older feature direction may instead enable exact interpolation.

The full first-layer dynamics matter here. Even when a particular readout reaches zero, its second-layer preactivation can continue moving through (W_i\dot H^{(1)}\), driven by other neurons. Consequently, an argument that freezes its feature when its own readout is small would replace the canonical model and would not settle the obligation.

The highest-leverage unresolved step is an all-time synchronization and finite-stage termination argument on an event of uniformly positive Gaussian probability. No such argument, invariant, or barrier has been found. The hierarchy's geometry is exact; the canonical failure mechanism remains open.

## Further dynamic selection analysis

The supervisor requested a further test of whether the collective residual can move old positive-head rows to improved levels before their readouts become negative. The following calculation distinguishes what row Gram coupling can accomplish from what requires the moving first layer.

### Exact trapping and sign crossing with a fixed row Gram

For this diagnostic only, hold (H^{(1)}\) fixed and put

\[
G=\frac1nH^{(1)\top}H^{(1)}\succ0.
\]

The resulting equations for a row's three second-layer preactivations (z_i\in\mathbb R^3\) and readout are exactly

\[
\dot z_i=-\frac23 w_iG\bigl(r\odot\phi_2'(z_i)\bigr),\qquad
\dot w_i=-\frac23r^\top\phi_2(z_i).
\]

This is an analysis of a subsystem, not a substitution for the required canonical dynamics.

Let (z^{(j)}=(b_j,a_j,a_j)^\top\) be an old hierarchy row. In a sufficiently small coordinate neighborhood of (z^{(j)}\), the local maximum/minimum types imply

\[
\begin{aligned}
(z_1-b_j)\phi_2'(z_1)&\le0,\\
(z_2-a_j)\phi_2'(z_2)&\ge0,\\
(z_3-a_j)\phi_2'(z_3)&\ge0.
\end{aligned}
\]

Define the squared distance in the fixed Gram metric by

\[
V_i=\tfrac12(z_i-z^{(j)})^\top G^{-1}(z_i-z^{(j)}).
\]

As long as (w_i\ge0\) and the residual signs are ((-,+,+)\), direct differentiation gives

\[
\dot V_i
=-\frac23w_i\sum_{a=1}^3
(z_{ia}-z_a^{(j)})r_a\phi_2'(z_{ia})\le0.
\]

A small ellipsoidal sublevel of (V_i\), contained in the coordinate neighborhood, is therefore positively invariant until the head becomes negative. This holds for **any** fixed positive-definite (G\), including nondiagonal Gram coupling, and arbitrary time-dependent residual magnitudes with those signs. The collective residual need not be constant or change slowly.

Now suppose (R_k>R_j\) and (r(t)\to r^{(k)}\). Since

\[
r^{(k)\top}h_j
=\frac{2m_j\gamma_k(R_k-R_j)}{R_k^2+2}>0,
\]

one can choose the invariant ellipsoid small enough that

\[
r^{(k)\top}\phi_2(z)\ge c>0
\]

throughout it. For all sufficiently late times, (r(t)^\top\phi_2(z)\ge c/2\) throughout the same ellipsoid. If the row remains in that ellipsoid with a nonnegative readout, then

\[
\dot w_i\le-\frac c3,
\]

so the readout crosses zero in finite time. Thus, under the stated trapping and limiting-residual assumptions, positivity cannot persist. The alternatives are a residual that does not approach the improved stage, departure driven by a mechanism omitted from this subsystem, or a negative readout.

When (G\) is diagonal, there is a stronger scalar barrier. Each coordinate obeys

\[
\dot z_{ia}=-\frac23G_{aa}w_i(t)r_a(t)\phi_2'(z_{ia}).
\]

Every scalar critical point of (\phi_2\) is an invariant value, and uniqueness prevents crossing such a value at a finite time. Therefore a coordinate initially between consecutive scalar critical points stays in that same interval at every finite time, even if the residual or head changes sign. Exact migration across multiple activation wells cannot be generated by this diagonal subsystem at all.

These statements rule out a specific mechanism: unchanged residual signs plus fixed row Gram coupling do not synchronize trapped old positive-head rows at successive levels of the present hierarchy.

### The exact extra forcing in the full canonical flow

For the candidate inputs (x_a=e_a\) and (\phi_1=\sin\), define the evolving matrices

\[
G(t)=\frac1nH^{(1)\top}H^{(1)},\qquad
D_a(t)=\operatorname{diag}\bigl(\cos^2(Ae_a)\bigr),\qquad
C^a(t)=WD_aW^\top.
\]

Differentiating (h_a^{(1)}=\sin(Ae_a)\) in the actual (A\) flow gives

\[
\dot h_a^{(1)}=-\frac23 r_aD_aW^\top
\bigl(w\odot\phi_2'(z_a^{(2)})\bigr).
\]

Consequently the full, exact preactivation equation is

\[
\dot z_a^{(2)}
=-\frac23\sum_b G_{ab}r_b
\bigl(w\odot\phi_2'(z_b^{(2)})\bigr)
-\frac23r_a C^a
\bigl(w\odot\phi_2'(z_a^{(2)})\bigr).
\]

The first term couples samples within each row. The second term, coming from the first layer, couples different rows within each sample. This second term can move an old row whose own three activation derivatives vanish, provided other rows are still moving.

Write that second term in row form as (u_i\in\mathbb R^3\), with

\[
(u_i)_a=-\frac23r_a
\left[C^a\bigl(w\odot\phi_2'(z_a^{(2)})\bigr)\right]_i.
\]

Where (G(t)\) is invertible, the same moving-metric distance has derivative

\[
\begin{aligned}
\dot V_i={}&-\frac23w_i\sum_a
(z_{ia}-z_a^{(j)})r_a\phi_2'(z_{ia})\\
&+(z_i-z^{(j)})^\top G^{-1}u_i\\
&-\frac12(z_i-z^{(j)})^\top G^{-1}\dot G G^{-1}
(z_i-z^{(j)}).
\end{aligned}
\]

The last two terms have no established sign. They identify precisely what a canonical synchronization proof must exploit or bound; discarding them would discard a trainable layer. In particular, the first-layer forcing is generally nonzero when (w_i=0\), so the fixed-Gram trapping theorem does not by itself prove a sign change in the full system.

There is nevertheless no automatic protection at zero readout. Let

\[
q_i(t)=r(t)^\top\phi_2(z_i(t)).
\]

If at some time (t_0\), (q_i(t_0)\ge q_0>0\), (w_i(t_0)=\varepsilon>0\), and (|\dot q_i|\le M\) until the prospective crossing time, then for

\[
\varepsilon\le\frac{q_0^2}{6M}
\]

the readout crosses zero by (t_0+3\varepsilon/q_0\). Indeed, on that interval (q_i\ge q_0/2\), so (\dot w_i\le-q_0/3\). For (M=0\) the same conclusion holds without the displayed upper bound. Thus an evacuation mechanism must remove the positive old-row residual pairing before its readout becomes sufficiently small; smooth canonical coupling does not automatically prevent crossing.

### Finite-width barriers: a candidate idea with an unresolved bypass

A possible finite-width termination mechanism is an activation-well barrier whose size exceeds the remaining loss only at high levels. The scales in this explicit hierarchy make that idea non-vacuous. At level (k\), a comparable positive head has (w_i\asymp\alpha_k^2\), the residual is of order (\alpha_k^{-1}\), and activation values are of order (\alpha_k^{-2}\). Moving one such head through an order-one fraction of a well therefore changes its contribution to a fixed residual supporting functional on the scale

\[
\frac1n\times\alpha_k^2\times\alpha_k^{-1}
\times\alpha_k^{-2}
\asymp\frac1{n\alpha_k},
\]

while the whole loss floor is of order (\alpha_k^{-2}\). This suggests a barrier crossover when the well location becomes comparable to width.

This is **only a scale calculation**, not a barrier theorem. A path can lower or redistribute readouts, combine positive and negative contributions, and use other rows to compensate the output during a crossing. The readout layer has no prescribed norm bound. At an exactly synchronized feature state, redistributing readout mass while preserving its sum costs no loss, although the gradient dynamics need not follow an arbitrary such path. No conserved quantity has been found that excludes these bypasses or makes the putative barrier reachable from Gaussian initialization.

The additional analysis therefore leaves the existential conjecture open but narrows the required mechanism: a successful shrinking-floor hierarchy must use full first-layer coupling to evacuate old rows before their readouts turn negative, and must then establish a genuine finite-width termination barrier that survives readout redistribution. Neither obligation is supplied by the static wells or by collective residual evolution in the fixed-Gram subsystem.

## Alternating residual signs: geometry, release, and an obstruction to entrainment

The supervisor proposed changing the hierarchy so that the residual signs alternate, destabilizing old positive-head wells before the old readouts become negative. This section tests that proposal. It gives an explicit alternative hierarchy and a conditional positive-head release calculation. It also proves that repeated sign changes alone cannot connect distinct synchronized projection stages inside fixed scalar well intervals.

### Fixed analytic critical-value geometry with alternating signs

Keep the same fixed activations and inputs, but for this alternative candidate set (y=(1,1,1)^\top\). This is an alternative within the existential search, not a change to the earlier displayed candidate. Its realizability, strip regularity, recursive Gaussian Gram positivity and initial strict descent follow from the same arguments above.

Let (\alpha_j=3\pi/2+2\pi j\), and let (a_j\) be the corresponding local minimum. Choose a local maximum whose trigonometric center (\widehat\beta_j=\pi/2+2\pi\ell_j\) obeys

\[
\sqrt3\,\alpha_j+1\le\widehat\beta_j
<\sqrt3\,\alpha_j+1+2\pi.
\]

Such an integer (\ell_j\) exists by rounding upward. Write (\widehat b_j\) for this local maximum, and define

\[
\widehat m_j=\phi_2(a_j),\qquad
\widehat M_j=\phi_2(\widehat b_j),\qquad
\widehat R_j=\frac{\widehat M_j}{\widehat m_j}.
\]

The already-derived extremum estimates imply

\[
\widehat m_j=\alpha_j^{-2}(1+O(\alpha_j^{-2})),\qquad
\widehat M_j=3\widehat\beta_j^{-2}(1+O(\alpha_j^{-2})).
\]

If (d_j=\widehat\beta_j-\sqrt3\alpha_j\in[1,1+2\pi)\), then

\[
\widehat R_j
=1-\frac{2d_j}{\sqrt3\alpha_j}+O(\alpha_j^{-2}).
\]

Thus (0<\widehat R_j<1\) for all sufficiently large (j\), (\widehat R_j\to1\), and (1-\widehat R_j\) is bounded above and below by positive constants times (\alpha_j^{-1}\). Passing to a fixed subsequence, if desired, makes the ratios strictly increasing to one. This subsequence is chosen once, independently of width.

For concision only in the following formulas, write (m=\widehat m_j\), (R=\widehat R_j\), and (\delta=1-R\). Two possible feature rows are

\[
h^{A}_j=m(1,R,R)^\top,\qquad
h^{B}_j=m(R,1,R)^\top.
\]

They are realized at preactivations

\[
z^{A}_j=(a_j,\widehat b_j,\widehat b_j),\qquad
z^{B}_j=(\widehat b_j,a_j,\widehat b_j),
\]

respectively. The positive projection readout for either row is

\[
s_j=\frac{1+2R}{m(1+2R^2)}.
\]

Their exact projection residuals are

\[
r^{A}_j=\frac{\delta}{1+2R^2}(2R,-1,-1)^\top,
\qquad
r^{B}_j=\frac{\delta}{1+2R^2}(-1,2R,-1)^\top.
\]

The positive residual coordinate is at a strict local minimum of the activation; the negative coordinates are at strict local maxima. Consequently each synchronized row configuration is a genuine full-network local minimum by the same supporting-functional proof used earlier. Its loss is

\[
\widehat L_j=\frac{2(1-R)^2}{3(1+2R^2)}\longrightarrow0,
\qquad s_j\asymp\alpha_j^2\longrightarrow\infty.
\]

Alternating (A\) and (B\) along the increasing-ratio subsequence gives a fixed analytic hierarchy with strictly decreasing floors, a common limiting label ray, and residual signs alternating between ((+,-,-)\) and ((-,+,-)\). Therefore sign alternation is **not** forbidden by the scalar critical-value geometry or by improving projection loss.

This two-pattern construction also avoids an immediate positive-cone representation of the labels: every (A\)-row has first coordinate strictly greater than its third, and every (B\)-row has second coordinate strictly greater than its third. A nonzero finite combination with nonnegative coefficients cannot have all three coordinates equal. Signed readouts remain unrestricted in the actual network, however, so this observation is not a failure theorem.

### Old wells can be released while their heads stay positive

For any old (A\)-level (j\) and proposed new (B\)-level (k\), direct substitution gives

\[
r_k^{B\top}h_j^A
=\frac{\widehat m_j(1-\widehat R_k)}{1+2\widehat R_k^2}
\left[\widehat R_j(2\widehat R_k-1)-1\right]<0.
\]

The inequality holds for every (0<\widehat R_j,\widehat R_k<1\): if (2\widehat R_k-1\ge0\), its product with (\widehat R_j\) is less than one, and otherwise the bracket is already less than (-1\). Thus at the proposed new residual an old (A\)-head initially **increases**, rather than approaching a sign change. The analogous statement holds with (A\) and (B\) interchanged.

Consider the diagonal fixed-Gram row subsystem, set (G=I_3\) for clarity, and suppose its residual equals (q=r_k^B\) during a diagnostic response interval. Start with (w_i(0)>0\), with the first coordinate just to the right of the old local minimum (a_j\), and with its other two coordinates exactly at (\widehat b_j\). The latter two coordinates remain at critical values. Since (q_1<0\), the first coordinate obeys

\[
\dot z_{i1}=\frac23w_i|q_1|\phi_2'(z_{i1})>0
\]

between (a_j\) and its neighboring local maximum. If (0<z_{i1}-a_j\le\rho\) and (\rho\) is small enough, strict positive curvature supplies (c_j>0\) with

\[
\phi_2'(z_{i1})\ge c_j(z_{i1}-a_j).
\]

Put (P_i=q^\top\phi_2(z_i)\). The exact forced-row equations imply, for any fixed positive-definite Gram (G\),

\[
\dot P_i=-\frac23w_i
\bigl(q\odot\phi_2'(z_i)\bigr)^\top
G\bigl(q\odot\phi_2'(z_i)\bigr)\le0,
\qquad
\dot w_i=-\frac23P_i.
\]

Taking the initial perturbation sufficiently small makes (P_i(0)<0\), by the strict pairing above. Hence (P_i(t)\le P_i(0)<0\) and (w_i(t)\ge w_i(0)>0\) throughout this response. In the diagonal example,

\[
z_{i1}(t)-a_j\ge
(z_{i1}(0)-a_j)
\exp\!\left(\frac23w_i(0)|q_1|c_jt\right)
\]

until it exits the radius-(\rho\) neighborhood. This is an exact local evacuation with a strictly positive head. The same finite-neighborhood exit estimate survives if the residual remains sufficiently close to (q\), since both the unstable coordinate sign and the negative head pairing then have uniform margins.

Holding a nonzero residual fixed while a row moves is a diagnostic forcing, not a self-consistent canonical trajectory. The robust version is conditional on the actual residual staying in the specified neighborhood for the required exit time. No such duration has been proved for the full Gaussian network.

The calculation also exposes a synchronization problem. The target (B_k\) satisfies (q^\top h_k^B=0\), whereas the old row starts with (P_i<0\), and (P_i\) only decreases under the fixed-residual response. It therefore cannot converge to that target feature vector. The sign flip releases the old well, but this elementary release moves its residual pairing away from the target well's value. A changing residual or the full coupling must subsequently reverse that geometry; release alone does not establish entrainment.

### A projection identity excludes direct adjacent-extremum entrainment

The following obstruction applies beyond the explicit activation. Let two proposed synchronized stages have feature vectors (h,g\in\mathbb R^3\), positive projection readouts (s,t>0\), outputs (u=sh\), (v=tg\), and residuals

\[
r=u-y,\qquad q=v-y,\qquad r^\top h=q^\top g=0.
\]

Assume each changing coordinate moves from an old stable scalar extremum to its adjacent extremum, which becomes stable after that residual coordinate flips sign. A positive residual stabilizes a scalar minimum and a negative residual stabilizes a scalar maximum. Thus:

- If (r_a>0>q_a\), the transition is minimum to adjacent maximum, so (g_a\ge h_a\).
- If (r_a<0<q_a\), the transition is maximum to adjacent minimum, so (g_a\le h_a\).
- Coordinates whose nonzero residual sign does not change retain the same stable endpoint, so (g_a=h_a\).

These inequalities imply

\[
r^\top(g-h)\ge0,\qquad q^\top(g-h)\le0,
\]

and therefore (r^\top g\ge0\) and (q^\top h\ge0\). But projection orthogonality gives the exact identity

\[
\begin{aligned}
s\,q^\top h+t\,r^\top g
&=q^\top u+r^\top v\\
&=-\|q\|^2-\|r\|^2+2q^\top r\\
&=-\|u-v\|^2.
\end{aligned}
\]

The left side is nonnegative and the right side nonpositive. Equality is necessary, so (u=v\) and (r=q\). In particular, two **distinct** synchronized projection stages cannot be connected by the stipulated adjacent stability switches.

For the diagonal fixed-Gram subsystem, arbitrarily many intermediate sign switches do not remove this obstruction. Each scalar coordinate remains between the same consecutive critical points for all finite times. If its initial and final stages are strict stable endpoint configurations with nonzero residual coordinates, identical residual signs select the same endpoint and opposite signs select opposite endpoints. The same inequalities and projection identity still apply, regardless of intermediate residual history. Thus a three-stage switching program cannot connect distinct synchronized bad projection states without crossing a scalar critical barrier.

This is a subsystem obstruction, not a no-go theorem for the canonical network. Off-diagonal Gram terms can move one coordinate while its own scalar activation derivative vanishes, and first-layer motion adds the cross-row forcing derived earlier. A successful alternating-sign hierarchy must use those effects to cross at least one scalar critical barrier or otherwise leave the adjacent-endpoint geometry. It must also make the resulting motion synchronize the rows rather than merely release them into a larger feature span.

### Status after the alternating-sign test

The fixed-activation geometry and conditional positive-head evacuation are established. The proposal that sign changes alone entrain all old rows into each new synchronized bad stage is ruled out for the diagonal fixed-Gram mechanism described above. No construction yet shows the necessary barrier crossing, full-network synchronization, finite-width termination, or a probability bound for canonical Gaussian initialization. The original existential conjecture remains open.

## Collective selection, mixed-sign synchronization, and the full energy identity

The next bounded assignment asks whether shared first-layer motion could entrain every occupied level at the highest initially occupied one, possibly using opposite head signs at different extrema with identical feature values. The results below remove a geometric concern about such terminal states and establish actual local synchronization under the full flow. They also identify two limitations: fully critical rows do not exert a hidden-layer force on each other, and the full coupling supplies no maximum principle that preserves the largest initially occupied well. No global maximum-selection mechanism is proved.

### An explicit analytic activation with prescribed critical values and curvatures

There is a direct construction that allows equal-valued minima and maxima, including infinitely many prescribed levels. For each integer (j\), let

\[
S_j(z)=\frac{\sin(z-j\pi)}{z-j\pi},
\]

with its removable singularity filled by (S_j(j\pi)=1\). Given bounded real sequences (c_j\) and (\kappa_j\), define

\[
\phi_2(z)=\sum_{j\in\mathbb Z}
\left[c_jS_j(z)^4
+\frac12\left(\kappa_j+\frac43c_j\right)
(z-j\pi)^2S_j(z)^4\right].
\]

This series defines an entire real activation. To check convergence and strip bounds, fix a horizontal strip. Away from the nearest grid point, its two summands are bounded by constants times (|z-j\pi|^{-4}\) and (|z-j\pi|^{-2}\), respectively, since sine is bounded on the strip. Summing these bounds over the remaining grid points is uniform in the real part of (z\). The term at the nearest grid point is uniformly bounded on its compact translated strip rectangle, with the singularity removed. This proves local uniform convergence and a uniform bound on every fixed strip. Applying the Cauchy integral formula on a fixed-radius circle inside a wider strip gives a uniform first-derivative bound as well.

At (z=j\pi\), every other summand vanishes to order at least four. The expansion

\[
\left(\frac{\sin u}{u}\right)^4=1-\frac23u^2+O(u^4)
\]

therefore gives exactly

\[
\phi_2(j\pi)=c_j,\qquad
\phi_2'(j\pi)=0,\qquad
\phi_2''(j\pi)=\kappa_j.
\]

In particular, bounded critical values and nonzero curvature signs can be prescribed independently at the grid points. If, in addition, (c_j>0\) and (\kappa_j\in\{c_j,-c_j\}\), every coefficient in the defining series is positive. Each summand is nonnegative on the real axis, and the sum is strictly positive there, both at grid points and between them. Thus equal positive values at strict minima and strict maxima do not require a sign-changing activation.

For a concrete fixed hierarchy, take

\[
y=(3,1,1)^\top,\qquad
m_k=(k+1)^{-2},\qquad
R_k=3-(k+1)^{-1},\qquad
h_k=m_k(R_k,1,1)^\top
\quad(k\ge1).
\]

Its projection coefficient, residual and positive loss are the earlier exact formulas

\[
s_k=\frac{3R_k+2}{m_k(R_k^2+2)},\qquad
r_k=\frac{3-R_k}{R_k^2+2}(-2,R_k,R_k)^\top,
\qquad
L_k=\frac{2(3-R_k)^2}{3(R_k^2+2)}.
\]

Assign six different nonnegative grid points to each level, one for every pair ((a,\sigma)\) with sample (a\in\{1,2,3\}\) and head sign (\sigma\in\{+1,-1\}\). At the point assigned to ((k,a,\sigma)\), prescribe

\[
c_j=h_{ka},\qquad
\kappa_j=\sigma\,\operatorname{sign}(r_{ka})h_{ka}.
\]

At unused negative grid points, for example, set (c_j=\kappa_j=1\). All coefficients are fixed, bounded, and chosen before width. For each coordinate, the two head signs now have distinct scalar extrema with exactly the same value (h_{ka}\) and opposite curvature signs. This construction uses (\phi_1=\sin\) and the same orthogonal inputs; its nonconstant positive second activation again gives recursive Gaussian Gram positivity and realizability for every (n\ge3\).

### Mixed-sign terminal states are genuine local minima

Fix a level (k\) and (n\ge3\). Choose nonzero readouts of arbitrary prescribed signs satisfying

\[
\frac1n\sum_i w_i^*=s_k.
\]

Both signs may be present. Give row (i\), in sample coordinate (a\), the preactivation grid point assigned to ((k,a,\operatorname{sign}(w_i^*))\). Denote this preactivation matrix by (Z^*\). Every row then has the same feature vector (h_k\), despite possibly using different extrema. A full-rank (H^{(1)}\) realizes (Z^*\) through finite (W\), just as before. All hidden derivatives vanish, the readout gradients vanish, and the output is (s_kh_k\).

For nearby parameters preserving the head signs, local extremality gives

\[
w_i\,r_{ka}\bigl(\phi_2(Z_{ia})-h_{ka}\bigr)\ge0
\]

for every (i,a\). This is valid for negative heads as well because their curvature assignment is reversed. Since (r_k^\top h_k=0\), summation gives (r_k^\top f\ge0\), and the earlier loss expansion proves (L\ge L_k\). These are genuine full-network local minima with mixed head signs. Thus a synchronized terminal feature vector does not require every head to have the same sign.

### Actual local synchronization under the full canonical flow

These minima have an open local basin in the full parameter space, and in that basin the initially unequal feature rows actually converge to the common vector (h_k\). This claim does not concern the Gaussian initialization or the slice (w=0\).

Here is a direct local argument. Near a chosen (A^*\), select three rows of (H^{(1)}\) forming an invertible (3\times3\) matrix (H_P\), and write the remaining rows as (H_R\). Partition the columns of (W\) accordingly as ([W_P\ W_R]\). Then

\[
W_P=(Z-W_RH_R)H_P^{-1}
\]

makes ((A,W_R,Z,w)\) smooth local coordinates for the full parameter space. The mobility matrix in these coordinates remains positive definite and uniformly bounded above and below in a sufficiently small neighborhood, because this is an invertible coordinate change of the canonical positive block mobilities.

Let (p=n^{-1}\sum_iw_i-s_k\), and let (\Delta Z=Z-Z^*\). The local critical manifold is

\[
Z=Z^*,\qquad p=0,
\]

with the remaining coordinates free near their chosen values. Since every first activation derivative (\phi_2'(Z_{ia}^*)\) vanishes, the loss expansion in directions normal to this manifold is

\[
L-L_k
=\frac{\|h_k\|^2}{3}p^2
+\frac1{3n}\sum_{i,a}
w_i^*r_{ka}\phi_2''(Z_{ia}^*)\,\Delta Z_{ia}^2
+\text{higher-order terms}.
\]

Every displayed quadratic coefficient is positive. For the preactivation terms this follows from the prescribed curvature sign and (w_i^*\ne0\), (r_{ka}\ne0\). Positivity is uniform over a sufficiently small neighborhood of the tangential coordinates.

Consequently the excess loss is bounded above and below by positive constants times (p^2+\|\Delta Z\|_F^2\), and the squared gradient in the local coordinates is bounded below by a positive constant times that excess loss. To see the gradient bound directly, the derivative of the loss in the normal variables is a uniformly positive-definite linear map applied to ((p,\Delta Z)\), plus a smaller remainder. Its inner product with ((p,\Delta Z)\) is therefore bounded below by a positive multiple of (p^2+\|\Delta Z\|_F^2\). The positive local mobility then gives

\[
\frac{d}{dt}(L-L_k)\le-c(L-L_k)
\]

for some (c>0\), as long as the trajectory remains in the neighborhood. The parameter speed is at most (C\sqrt{L-L_k}\). Integrating this bound and choosing the initial neighborhood smaller if necessary keeps the whole trajectory inside the neighborhood and gives a finite total parameter displacement. The trajectory converges to the critical manifold, with (Z\to Z^*\), (p\to0\), and all row features tending to (h_k\).

This local synchronization permits motion of both hidden feature layers. For example, choose the full-rank first-layer construction using (\pi/6\), so its activation derivatives are nonzero, and perturb one entry (Z_{ia}\) off its assigned extremum. Its nonzero backward factor produces both a nonzero (W\) velocity and a nonzero (A\) velocity. The corresponding first-layer feature derivative and second-layer feature derivative are nonzero for a generic such perturbation. This supplies actual nearby moving trajectories converging to the mixed-sign synchronized minimum.

The rate and basin size may depend on (n\), the level, and the selected readouts. This argument starts near a prescribed level with nonzero heads. It supplies no transition between levels, no rule selecting the maximum occupied level, and no lower bound for a zero-readout Gaussian initialization.

### Full collective energy and sign constraints

For (x_a=e_a\) and (\phi_1=\sin\), keep the exact matrices (G\) and (C^a\) defined earlier. Define (v\in\mathbb R^{n\times3}\) by

\[
v_{ia}=w_i r_a\phi_2'(Z_{ia}).
\]

The full preactivation equation can be written as

\[
\dot Z=-\frac23\mathcal K v,
\]

where the linear map (\mathcal K\) acts by

\[
(\mathcal K V)_{ia}
=\sum_bG_{ab}V_{ib}+\sum_jC^a_{ij}V_{ja}.
\]

It is positive semidefinite, because

\[
\langle V,\mathcal K V\rangle_F
=\sum_iV_i^\top GV_i+\sum_aV_a^\top C^aV_a\ge0.
\]

Here (V_i\in\mathbb R^3\) is row (i\) and (V_a\in\mathbb R^n\) is column (a\). It is positive definite wherever (G\) is positive definite. The exact loss dissipation is

\[
\dot L=-\frac4{9n}
\left(\|H^{(2)}r\|^2+
\langle v,\mathcal K v\rangle_F\right).
\]

Where (G\succ0\), this is equivalently

\[
L(t_0)-L(t_1)
=\frac1n\int_{t_0}^{t_1}
\left(\|\dot w\|^2+
\langle\dot Z,\mathcal K^{-1}\dot Z\rangle_F\right)dt.
\]

Thus the first-layer forcing is fully included in a positive collective mobility. It can transfer motion between rows, but it does not create a negative dissipative direction. In particular, if every row is exactly at scalar critical points, then (v=0\), (\dot A=\dot W=0\), and all preactivations remain fixed even while readouts change. An already critical highest occupied row supplies no hidden-layer force merely by occupying that level. A collective transition requires some noncritical rows to remain active.

Near a collection of critical rows, hold the current heads and residual fixed for a linearized sign check. The normal preactivation linearization is

\[
\dot{\Delta Z}
=-\frac23\mathcal K D\,\Delta Z,
\qquad
D_{ia,ia}=w_i r_a\phi_2''(Z_{ia}^*).
\]

If every diagonal entry of (D\) is positive and (G\succ0\), the matrix (\mathcal K D\) is similar to the positive-definite matrix (D^{1/2}\mathcal K D^{1/2}\). Therefore the full coupling cannot turn this frozen stable collection into a linear instability. Time-dependent residuals, head sign changes, or forcing from rows away from their critical points must do the work.

The energy identity alone does not impose a finite travel cap at infinite time. If \(\|\mathcal K\|\le\Lambda\) during an interval of duration \(T\), it gives only

\[
\|Z(t_1)-Z(t_0)\|_F^2
\le n\Lambda T\bigl(L(t_0)-L(t_1)\bigr).
\]

There is no useful bound from this inequality when the permitted traversal time tends to infinity. A finite-width terminal-level proof needs a genuine inaccessible-region or loss-barrier argument, not just finite total dissipation.

### The largest initially occupied well is not automatically preserved

The coupling required to cross scalar critical barriers also destroys a simple maximum principle. A positive-semidefinite Gram matrix (C^a\) can have negative off-diagonal entries. At a row whose own coordinate is at a scalar critical point, (v_{ia}=0\), an active lower row can therefore push that coordinate outward:

\[
\dot Z_{ia}=-\frac23\sum_jC^a_{ij}v_{ja}
\]

may be positive at the current maximum. This is not merely an abstract matrix possibility; it can occur in the canonical parameterization.

For example, use width three, take the first sample column of (A\) to be ((\pi/6,\pi/6,\pi/6)^\top\), and choose the other columns so that (H^{(1)}\) has full column rank. Thus (h_1^{(1)}=\tfrac12\mathbf1\) and (D_1=\tfrac34I\). Let

\[
W_1=(2\pi,0,0),\qquad
W_2=(-\pi,\eta\pi,0),\qquad
W_3=0,
\]

with (1<\eta<3\). Their sample-one preactivations are

\[
Z_{11}=\pi,\qquad
Z_{21}=\tfrac\pi2(\eta-1)<\pi,\qquad
Z_{31}=0.
\]

For the interpolation activation, (Z_{11}=\pi\) is a scalar critical point. Choose (\eta\) so that (\phi_2'(Z_{21})\ne0\), which is possible because a nonconstant analytic activation cannot have derivative zero throughout this interval. At an instantaneous state with residual (r=(1,0,0)^\top\), take (w_2\) with (w_2\phi_2'(Z_{21})>0\), and (w_3=0\). Such a residual is realized by choosing the fixed labels to be the current output minus ((1,0,0)^\top\); this example tests the structural maximum principle, not the hierarchy's particular labels or its initialization.

Then (v_{11}=v_{31}=0\), (v_{21}>0\), and

\[
C^1_{12}=\tfrac34 W_1W_2^\top=-\tfrac32\pi^2,
\qquad
\dot Z_{11}=\pi^2v_{21}>0.
\]

The largest sample-one preactivation crosses outward through a critical boundary under genuine first-layer-induced motion. Consequently, the maximum initially occupied scalar well is not a conserved resource supplied by the canonical equations. A proposed selection mechanism must explain why its particular trajectories can recruit old rows across barriers but cannot create a new higher occupied level after the current highest seed has been exhausted.

### Outcome of the collective-selection test

Equal-valued stable extrema for opposite head signs are exactly realizable by a fixed positive analytic activation. Full canonical trajectories near the resulting bad manifold do synchronize, with both hidden layers able to move. These are local facts about a prescribed level.

The remaining selection problem is genuinely global: an active seed must transport all older rows into such a local basin, select the highest initially occupied level, and then prevent the same full coupling from generating a still higher level. The positive collective energy identity neither proves this selection nor supplies a finite-time-independent travel cap. No realizable invariant subsystem implementing maximum selection, and no Gaussian capture estimate, has been found in this bounded analysis.

## Capture by a global barrier or a summable activity budget

The next continuation specifically seeks a finite-width settling argument with a width-uniform probability from the prescribed Gaussian initialization and (w(0)=0\). This section does not add another local basin. It rules out a loss-sublevel-component separation argument for the interpolation activation, derives the norm bound that a finite-cap mechanism would need, and identifies the failure of a natural exact balance construction. No uniform capture proof results.

### Every finite-time state has a nonincreasing-loss path to a fit

First consider any parameter state for which (H^{(2)}\in\mathbb R^{n\times3}\) has full column rank. Choose a readout (w_{\mathrm{fit}}\) with

\[
\frac1nH^{(2)\top}w_{\mathrm{fit}}=y.
\]

Keeping (A,W\) fixed, the straight path

\[
w(s)=(1-s)w+s w_{\mathrm{fit}},\qquad0\le s\le1,
\]

has residual ((1-s)r\), and therefore loss

\[
L(s)=(1-s)^2L(0).
\]

Thus the connected component of the loss sublevel containing this state also contains a zero-loss state. This is a readout-only path in the original architecture; it does not freeze a layer in the claimed training dynamics.

For the current activation pair, this obstruction applies almost surely at initialization and, with an arbitrarily short continuation of the actual flow when necessary, at **every finite time**.

To justify the initialization statement, (sin(A(0))\) has full column rank almost surely for (n\ge3\): its entries are independent continuous random variables, and a square (3\times3\) minor is nonsingular almost surely. Conditional on this first feature matrix, each row of (Z(0)=W(0)H^{(1)}(0)\) is a nondegenerate three-dimensional Gaussian, independently across rows. A nonconstant real-analytic scalar function has only isolated real critical points. Away from this null set its coordinatewise application is locally invertible, so the transformed row (\phi_2(Z_i(0))\) has an absolutely continuous distribution. The first three transformed rows consequently form a nonsingular (3\times3\) matrix almost surely.

The real canonical flow exists globally for these activations. Both activations and their real first derivatives are bounded. Loss dissipation bounds (|r(t)|\) by its initial value. Hence on every finite interval the readout speed is bounded, the (W\) speed is bounded by a constant times (|w\|\), and the (A\) speed is bounded by a constant times (|W\|\|w\|\). Integrating in this order prevents finite-time parameter blowup. All constants here may depend on fixed width and the finite initial parameter norms; that is enough for global existence at each finite width.

The vector field is real analytic. The finite-dimensional analytic-ODE fact used here is that a solution of an analytic autonomous vector field is analytic in time on every interval on which it exists; local convergent power series give this fact, and the preceding bounds allow continuation across every finite time. Therefore the determinant of the first-three-row feature minor is analytic in time. Since it is nonzero at time zero almost surely, its zeros are isolated on each finite interval.

Fix any finite time (T\) on such a trajectory. If the minor is nonzero there, the straight readout path above applies immediately. Otherwise choose an arbitrarily small (\varepsilon>0\) for which the minor at (T+\varepsilon\) is nonzero. Follow the actual gradient flow from (T\) to (T+\varepsilon\), which cannot increase loss, and then follow the straight fitting-readout path. This concatenated path remains entirely in ({L\le L(T)}\) and ends at zero loss.

Consequently, with probability one, **no connected component of any loss sublevel reached by this canonical trajectory at a finite time separates it from fitting**. In particular, a compact component of the initial loss sublevel cannot establish the requested failure event by excluding all zero-loss points. This statement does not imply that gradient flow follows the fitting path, and it does not rule out asymptotic capture by a bad critical manifold. Near such a manifold the available fitting readout can become arbitrarily large while the hidden feature matrix becomes singular.

### The initial fitting path has bounded normalized readout norm with high probability

The initialization obstruction is quantitative, rather than relying on a fitting readout that is already arbitrarily large. Put

\[
Q_n^{(2)}=\frac1nH^{(2)}(0)^\top H^{(2)}(0).
\]

The minimum-norm fitting readout is

\[
w_{\mathrm{fit}}=H^{(2)}(0)(Q_n^{(2)})^{-1}y,
\qquad
\frac1n\|w_{\mathrm{fit}}\|^2
=y^\top(Q_n^{(2)})^{-1}y.
\]

Here (Q_n^{(2)}\to Q^{(2)}\succ0\) in probability. One can verify this directly: the bounded first-layer features give (Q_n^{(1)}\to qI_3\); conditional on (H^{(1)}\), the second-layer rows are independent bounded functions of Gaussian vectors with covariance (Q_n^{(1)}\), so each Gram entry has conditional variance (O(1/n)\). Its conditional expectation converges to the recursive Gaussian moment by continuity of the Gaussian covariance and boundedness of the activation. These two facts give entrywise, hence matrix, convergence in probability.

Continuity of inversion at the positive-definite limit yields

\[
\frac1n\|w_{\mathrm{fit}}\|^2
\longrightarrow y^\top(Q^{(2)})^{-1}y<\infty
\]

in probability. Thus with probability tending to one there is already a nonincreasing-loss path from the exact Gaussian zero-readout start to a fit that keeps the normalized readout norm below a fixed constant. A capture proof must distinguish the actual gradient trajectory from this available path through a dynamical argument or an additional invariant.

### What a finite activity budget would have to control

A strict initial descent gives a time (t_0>0\) with (L(t_0)<\|y\|^2/3\). Define

\[
\delta=\|y\|-\sqrt{3L(t_0)}>0.
\]

For all later times, the triangle inequality and loss monotonicity give (|f(t)|\ge\delta\). Let

\[
R(t)=\frac1n\|w(t)\|^2,\qquad
E_h(t)=\frac1n\sum_i\|h_i^{(2)}(t)\|^2.
\]

Cauchy–Schwarz in the neuron index yields

\[
\delta^2\le\|f(t)\|^2\le R(t)E_h(t).
\]

Accordingly, any proposed infinite migration in which all feature rows enter levels whose amplitudes tend to zero must have (R(t)\to\infty\) along that migration. A uniform-in-time readout bound at each finite width would prevent this particular infinite-level scenario. Because nonconstant analytic activations cannot have infinitely many critical points accumulating at a finite real preactivation, endlessly increasing well indices also require unbounded preactivations. For (\phi_1=\sin\),

\[
\|Z\|_F\le\|W\|_{\mathrm{op}}\|H^{(1)}\|_F
\le\sqrt{3n}\,\|W\|_{\mathrm{op}},
\]

so such a migration requires an unbounded second-layer weight norm as well.

Neither bound follows from the presently available dissipation. The exact readout norm identity is

\[
\dot R=-\frac43 f^\top r
=\frac43\bigl(y^\top f-\|f\|^2\bigr).
\]

Its sign is not fixed, and it only bounds the rate of growth using the bounded output. The energy law controls (int\|\dot w\|^2/n\,dt\), rather than (int\|\dot w\|/\sqrt n\,dt\). An (L^2\) speed budget does not imply a finite path length; for example, the positive speed (1/(1+t)\) has finite square integral and infinite integral. This observation only identifies the missing implication and does not substitute a different dynamics for the network.

Rapidly shrinking well slopes likewise do not by themselves give a finite total displacement. They slow the dynamics, but the task takes infinite time first. A valid summable-activity argument must prove a trajectory-dependent (L^1\) bound, a norm bound, or a barrier that is independent of the traversal time. Such a bound has not been established for the full coupled flow.

### A negative-homogeneity balance would work, but the admissible wells break it

There is a concrete exact balance that shows what a useful finite-width norm constraint could look like. For any nonzero real (p\), define

\[
I_p=\frac1n\|w\|^2-\frac1p\|W\|_F^2.
\]

The actual canonical (w,W\) equations, with the first layer still moving, give

\[
\dot I_p=-\frac4{3n}\sum_{i,a}w_i r_a
\left[\phi_2(Z_{ia})-\frac1p Z_{ia}\phi_2'(Z_{ia})\right].
\]

If (phi_2\) were homogeneous of degree (p\), the bracket would vanish. For (p<0\), (I_p\) would be a positive combination of squared norms, and its conserved initial value would bound both readouts and (W\) at every finite width. This exact balance is unaffected by the (W\dot H^{(1)}\) contribution to preactivation motion because the derivation uses the original parameter equations.

However, a nonzero activation analytic at zero cannot satisfy negative-degree homogeneity. Expanding (phi_2(z)=\sum_{m\ge0}a_mz^m\) in (z\phi_2'=p\phi_2\) gives ((m-p)a_m=0\) for every nonnegative integer (m\); if (p<0\), every coefficient vanishes. More directly for the interpolation construction, at each positive-valued critical point the balance defect is exactly (phi_2(Z_{ia})>0\). It cannot be removed while retaining these wells.

Making the defect small in absolute size at high levels does not close the argument. It is multiplied by the readout, which must grow as the feature amplitude shrinks, and is integrated over an unbounded time. No sign or integrable upper bound for the defect term has been proved. An approximate negative-homogeneity design would need that additional all-time estimate before it could enforce finite-level settling.

### Why the elementary row balance does not survive general Gram coupling

A related candidate conservation law can be tested without assuming the first layer is frozen in the final claim. In the diagnostic fixed-Gram row equations

\[
\dot z=-\frac23wG\operatorname{diag}(\phi_2'(z))r,
\qquad
\dot w=-\frac23\phi_2(z)^\top r,
\]

an invariant of the form (w^2-F(z)\), valid for arbitrary residual drives, must obey

\[
\nabla F(z)=2G^{-1}
\begin{pmatrix}
\phi_2(z_1)/\phi_2'(z_1)\\
\phi_2(z_2)/\phi_2'(z_2)\\
\phi_2(z_3)/\phi_2'(z_3)
\end{pmatrix}
\]

on a product region avoiding scalar critical points. For diagonal (G\), integrating each coordinate gives such a local balance. For a nondiagonal (G^{-1}\), equality of mixed partial derivatives requires, whenever ((G^{-1})_{ab}\ne0\),

\[
\frac{d}{dz_a}\left(\frac{\phi_2(z_a)}{\phi_2'(z_a)}\right)
=
\frac{d}{dz_b}\left(\frac{\phi_2(z_b)}{\phi_2'(z_b)}\right)
\]

throughout that product region. Because (z_a,z_b\) vary independently, both sides must be constant. This forces (phi_2/\phi_2'\) to be affine on an interval, and analyticity then forces the corresponding differential identity wherever it is defined. A positive-valued scalar critical point is incompatible with that identity: writing (phi_2=(az+b)\phi_2'\) would make its value zero at any critical point. Thus this elementary balance does not extend even to a generic constant row Gram for the interpolation wells. Evolving (G\) and the additional first-layer forcing require further terms still.

This calculation excludes a particular simple invariant, not every possible conserved or monotone function.

### Remaining obstruction to the requested probability theorem

No constant (p>0\) or events of Gaussian probability uniformly bounded below have been constructed. The compact loss-sublevel-component route is unavailable: almost surely every finite-time state of this activation pair remains connected to a fit by a nonincreasing-loss path. The countable wells and shrinking slopes do not provide a finite activity budget by themselves. A negative-homogeneity balance would supply a useful norm bound, but exact negative homogeneity is incompatible with the admissible analytic wells, and its defect has no proved all-time control.

The unresolved step is therefore an additional dynamical constraint, valid from the zero-readout Gaussian start, that keeps the actual flow in a bad basin despite the available fitting path and prevents unbounded migration. Neither a closed invariant nor a sufficiently strong monotone estimate has been found. This bounded continuation leaves the uniform-probability failure conjecture open.
