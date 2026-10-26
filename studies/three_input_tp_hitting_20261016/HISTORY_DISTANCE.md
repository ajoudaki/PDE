# Full-history interpolation, parameter distance, and its exact obstruction

This scoped derivation uses only the complete `RESULT.md` in
`studies/three_input_explicit_tp_geometry_20261016/` and this study's
`POTENTIAL_ROUTE.md` as scientific inputs. The rigorous-math and
canonical-notation instructions were applied. Every expectation below is
the finite Wick evaluation of the exact response program. No stochastic
experiment or change to the training rule is used.

**Status.** Every finite historical readout interpolation problem is
feasible, including planar input triples and singular historical Grams.
Its minimum-norm certificate has an exact Schur-complement increment.
On an actual admissible trajectory this increment stays bounded away from
zero as the common Euler step tends to zero. Consequently the natural
joint squared-distance potential, including both trained hidden blocks,
increases at the first nontrivial feature update. A soft-constraint repair
removes that discontinuity. Its complete increment, including hidden
training, is derived below; the remaining coercivity and curvature bounds
are not proved. This is not a proof or disproof of the requested hitting
theorem, or an impossibility result for other historical potentials.

## Setup

There are three unit inputs \(x_a\in\mathbb R^3\), with
\(C_{ab}=x_a^\top x_b\) and \(|C_{ab}|<1\) for distinct samples, and fixed
labels \(y\in\mathbb R^3\). Use the source network

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\quad f_a=w^\top h_a^{(2)}/n,
\quad r=f-y,\quad L=\|r\|^2/3.
\]

Here \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\); initialization is the source's independent Gaussian
initialization with \(w_0=0\). Set \(\tau=2h/3\). With

\[
\delta_a^{(2)}=2w\odot z_a^{(2)}/\sqrt3,\quad
\delta_a^{(1)}=2z_a^{(1)}\odot(W^\top\delta_a^{(2)})/\sqrt3,
\]

the directions including residuals are

\[
u=\sum_a r_a h_a^{(2)},\qquad
D=\frac1n\sum_a r_a\delta_a^{(2)}h_a^{(1)\top},\qquad
V=\sum_a r_a\delta_a^{(1)}x_a^\top.
\]

The simultaneous updates are \(w^+=w-\tau u\),
\(W^+=W-\tau D\), and \(A^+=A-\tau V\).
All subsequent identities mean their exact fixed-program population
limits. Write

\[
e_w=\lim\|u\|^2/n,\quad e_W=\lim\|D\|_F^2,\quad
e_A=\lim\|V\|_F^2/n.
\]

For an arbitrary finite horizon, realize all its upper Gaussian sources
jointly and use their \(L^2\) space \(\mathcal H_2\). Define the current
feature operator \(F_t:\mathbb R^3\to\mathcal H_2\) by

\[
F_tv=\sum_a v_a H_a^{(2),t},\qquad Q_t=F_t^*F_t.
\]

Then \(f_t=F_t^*w_t\), \(w_{t+1}=w_t-\tau F_tr_t\), and
\(e_{w,t}=r_t^\top Q_tr_t\). The definitions agree under extension of
the finite horizon, so all constructions below depend only on their
recorded prefix.

## Every finite history admits an exact common readout

Let \(\mathcal S_t=\operatorname{span}\{H_a^{(2),s}:s\le t\}\).
There is a unique minimum-norm \(q_t\in\mathcal S_t\) satisfying

\[
F_s^*q_t=y\qquad(0\le s\le t).                         \tag{1}
\]

The point requiring proof is consistency when the historical Gram is
singular. Suppose
\(\sum_{s,a}c_{a,s}H_a^{(2),s}=0\) almost surely. The exact recursion has
the following lowest homogeneous components in its formal Gaussian
sources:

\[
Z_a^{(1),s}=X_a+\text{terms of degree at least two},\qquad
H_a^{(1),s}=X_a^2/\sqrt3+\text{terms of degree at least three},
\]
\[
Z_a^{(2),s}=G_{a,s}+\text{terms of degree at least three},\qquad
H_a^{(2),s}=G_{a,s}^2/\sqrt3+
                 \text{terms of degree at least four}.
\]

These assertions follow inductively because \(w_s\) has minimum degree
two, \(\Delta_a^{(2),s}\) has minimum degree three, \(B_a\) has minimum
degree one, and \(\Delta_a^{(1)}\) has minimum degree two. A polynomial
zero on a Gaussian support is zero on that linear subspace; restricting
to scalar multiples of each point shows that each homogeneous component
vanishes there separately. Thus

\[
\sum_{s,a}c_{a,s}G_{a,s}^2=0.                             \tag{2}
\]

The covariance identity for the forward sources realizes
\(G_{a,s}\) as a Gaussian isometry applied to the lower features
\(H_a^{(1),s}\). For vectors \(v_i\) in a finite-dimensional Hilbert
space, Gaussian fourth moments give

\[
\operatorname{Var}\!\left(\sum_i c_iG(v_i)^2\right)
 =2\left\|\sum_i c_i v_i\otimes v_i\right\|^2.
\]

Applying this identity to (2) proves
\(\sum_{s,a}c_{a,s}H_a^{(1),s}\otimes H_a^{(1),s}=0\).
Represent the tensor on two independent copies of the lower Gaussian
space and take its homogeneous degree-four component. The result is

\[
\sum_a\left(\sum_s c_{a,s}\right)X_a^2X_a'^2=0.           \tag{3}
\]

The three \(X_a^2\) are linearly independent. Indeed, a dependence is a
dependence among the rank-one matrices \(x_ax_a^\top\). Two nonzero
terms would identify two input lines. With three nonzero terms, moving
terms of one sign to the other side equates a positive combination of
two distinct rank-one matrices, of rank two, to a matrix of rank one.
Both possibilities contradict the input assumption. Their tensor
squares are also independent: apply a dual linear functional selecting
one of the three independent vectors in the first tensor factor.
Equation (3) therefore gives \(\sum_s c_{a,s}=0\) for each \(a\), and
hence \(\sum_{s,a}c_{a,s}y_a=0\). This is exactly consistency of (1).

For an explicit construction, let \(\mathbb F_t\) concatenate
\(F_0,\ldots,F_t\), let \(\Gamma_t=\mathbb F_t^*\mathbb F_t\), and let
\(Y_t\) concatenate \(t+1\) copies of \(y\). With the Moore--Penrose
inverse,

\[
q_t=\mathbb F_t\Gamma_t^\dagger Y_t,\qquad
\|q_t\|^2=Y_t^\top\Gamma_t^\dagger Y_t<\infty.            \tag{4}
\]

All entries of \(\Gamma_t\) are explicit historical Wick pairings.
The argument proves finite-prefix feasibility and finiteness, not a
bound uniform in \(t\).

## Exact change of the historical certificate

Let \(\Pi_t\) project orthogonally onto \(\mathcal S_t\), and define

\[
B_{t+1}=(I-\Pi_t)F_{t+1},\quad
J_{t+1}=B_{t+1}^*B_{t+1},\quad
d_{t+1}=y-F_{t+1}^*q_t.
\]

Every common interpolant for the enlarged history projects to \(q_t\)
on \(\mathcal S_t\). Consequently

\[
q_{t+1}-q_t=B_{t+1}J_{t+1}^\dagger d_{t+1},\qquad
\sigma_t:=\|q_{t+1}-q_t\|^2
 =d_{t+1}^\top J_{t+1}^\dagger d_{t+1},                  \tag{5}
\]

and \(q_{t+1}-q_t\perp\mathcal S_t\). Feasibility already proved
ensures \(d_{t+1}\in\operatorname{range}J_{t+1}\), including singular
cases. Since \(w_{t+1}\in\mathcal S_t\), Pythagoras and the actual
readout update give

\[
\|w_{t+1}-q_{t+1}\|^2-\|w_t-q_t\|^2
 =-2\tau\|r_t\|^2+\tau^2 e_{w,t}+\sigma_t.              \tag{6}
\]

Moreover \(L_t\le\lambda_{\max}(Q_t)\|w_t-q_t\|^2/3\).
Thus loss domination also needs a scale controlling the current feature
operator; it does not follow with a fixed scale from (4) alone.

Both trained hidden blocks can be included without omitting their
matrix-reuse terms. Define their nonnegative anchored distances by

\[
d_{A,t}=\lim\|A_t-A_0\|_F^2/n,\qquad
d_{W,t}=\lim\|W_t-W_0\|_F^2.
\]

Define the sample vectors \(g_{A,t},g_{W,t}\in\mathbb R^3\) by

\[
(g_{A,t})_a=\lim\delta_a^{(1),t\top}A_0x_a/n
 =\mathbb E_1[X_a\Delta_a^{(1),t}],\qquad
(g_{W,t})_a=\lim\delta_a^{(2),t\top}W_0h_a^{(1),t}/n.
\]

The last initialized-matrix action is evaluated by the exact response
formula, including its source-response correction. Separate homogeneity
of degrees four and two gives

\[
d_{A,t+1}-d_{A,t}=-2\tau r_t^\top(4f_t-g_{A,t})+\tau^2e_{A,t},
\]
\[
d_{W,t+1}-d_{W,t}=-2\tau r_t^\top(2f_t-g_{W,t})+\tau^2e_{W,t}.
\]

For fixed nonnegative weights \(c_A,c_W\), put

\[
\mathcal D_t=c_A d_{A,t}+c_Wd_{W,t}+\|w_t-q_t\|^2,
\quad E_t^{c}=e_{w,t}+c_Ae_{A,t}+c_We_{W,t},
\]
\[
\eta_t=(4c_A+2c_W)f_t-c_Ag_{A,t}-c_Wg_{W,t}.
\]

The complete joint increment is

\[
\mathcal D_{t+1}-\mathcal D_t
 =-2\tau\|r_t\|^2-2\tau r_t^\top\eta_t
   +\tau^2E_t^c+\sigma_t.                                \tag{7}
\]

The hidden term is a directional derivative in the actual hidden
displacement. It has no algebraic identity equating it to the
nonnegative Schur cost.

## A positive certificate jump on the actual trajectory

Take \(C=I_3\), \(y=ke_1\), where \(k=2\) ensures \(L_0=4/3>1/2\).
Write \(G=(G_1,G_2,G_3)\) for the initial upper Gaussian vector. Its
covariance has diagonal one and off-diagonal \(1/3\). The initial
readout Gram has diagonal one and off-diagonal \(11/27\). Consequently

\[
q_0=k\sum_{c=1}^3\beta_cG_c^2/\sqrt3,\qquad
(\beta_1,\beta_2,\beta_3)
 =\left(\frac{513}{392},-\frac{297}{784},-\frac{297}{784}\right).
                                                               \tag{8}
\]

The first hidden update is zero, so \(q_1=q_0\).
At step one, \(r_{1,1}=-k+O(\tau)\), whereas the residuals on samples
two and three are \(O(\tau)\), and every backward field is \(O(\tau)\)
in every fixed finite moment. Since \(C_{21}=0\), the lower feature
of sample two changes by \(O_{L^p}(\tau^3)\) at step two. The source
covariance identity therefore gives
\(G_{2,2}-G_2=O_{L^p}(\tau^3)\).

The exact step-two response formula has
\(\Gamma_{21}=k\tau/3+O(\tau^2)\) and
\(\Delta_1^{(2),1}=2k\tau G_1^3/3\); all other contributions here
are \(O_{L^p}(\tau^3)\). Thus

\[
H_2^{(2),2}-H_2^{(2),0}
 =k^2\tau^2 F+O_{L^2}(\tau^3),\qquad
F=\frac4{9\sqrt3}G_2G_1^3.                               \tag{9}
\]

Wick evaluation gives

\[
\mathbb E[G_1^5G_2]=5,\quad
\mathbb E[G_2^3G_1^3]=29/9,\quad
\mathbb E[G_3^2G_2G_1^3]=17/9,
\quad \mathbb E[G_2^2G_1^6]=25.
\]

Substitution into (8)--(9) yields the exact constants

\[
\langle q_0/k,F\rangle=43/63,\qquad \|F\|^2=400/243.
                                                               \tag{10}
\]

Let \(v=q_2-q_1\). Because \(v\perp\mathcal S_1\) and \(q_2\)
fits the new sample-two feature,

\[
\langle v,H_2^{(2),2}-H_2^{(2),0}\rangle
 =-\langle q_0,H_2^{(2),2}-H_2^{(2),0}\rangle.
\]

Cauchy--Schwarz and (9)--(10) imply

\[
\liminf_{\tau\downarrow0}\sigma_1
 \ge k^2\frac{(43/63)^2}{400/243}
 =k^2\frac{5547}{19600}>0.                               \tag{11}
\]

Meanwhile the readout part of (6) excluding \(\sigma_1\) is
\(-2k^2\tau+O(\tau^2)\). Both anchored hidden distances are zero
at step one and \(O(\tau^4)\) at step two. Therefore (7) is positive
for every sufficiently small positive common step, for every fixed
\(c_A,c_W\ge0\). For such steps \(L_1>1/2\), so the obstruction
occurs before the desired loss threshold.

The same discontinuity cannot be canceled by fixed finite coefficients
of ordinary initialization cross terms: the population pairings
\(\langle A_0,A_2-A_0\rangle_F/n\) and
\(\langle W_0,W_2-W_0\rangle_F\) are \(O(\tau^2)\).
This conclusion concerns these specified distances and cross terms,
not arbitrary singularly weighted or nonlinear historical functionals.
The rational arithmetic in (10)--(11) was checked by exact finite
pairing recursion, without sampling.

## A soft-constraint repair and its full increment

The jump in (11) is caused by enforcing an exact new constraint at a
feature distance of order \(\tau^2\). The following repair is defined
entirely from the observed prefix and has a finite initial value.
Retain exact interpolation only of the initial features. Let
\(\mathcal E=\mathcal S_0^\perp\), let \(P_{\mathcal E}\) be its
orthogonal projector, and fix \(\lambda>0\). For \(s\ge1\), define

\[
\widetilde B_s=P_{\mathcal E}F_s,\qquad
a_s=y-F_s^*q_0.
\]

Choose \(v_t\in\mathcal E\) to minimize the strictly convex quadratic

\[
J_t(v)=\frac12\|v\|^2+
 \frac1{2\lambda}\sum_{s=1}^t\|\widetilde B_s^*v-a_s\|^2,
\qquad \widetilde q_t=q_0+v_t.                            \tag{12}
\]

The minimizer belongs to the finite span of the \(\widetilde B_s\),
so (12) is a finite historical Gram computation. Put

\[
R_t=I_{\mathcal E}+\lambda^{-1}
           \sum_{s=1}^t\widetilde B_s\widetilde B_s^*.
\]

For the new constraint, set
\(d=y-F_{t+1}^*\widetilde q_t\) and
\(B=\widetilde B_{t+1}\). Solving the new normal equation gives

\[
\delta q_t:=\widetilde q_{t+1}-\widetilde q_t
 =R_t^{-1}B(\lambda I+B^*R_t^{-1}B)^{-1}d.                \tag{13}
\]

The same completion of squares gives

\[
\min J_{t+1}-\min J_t
 =\frac12d^\top(\lambda I+B^*R_t^{-1}B)^{-1}d.             \tag{14}
\]

All inverses are regular, since \(R_t\succeq I\) and \(\lambda>0\).
On the trajectory above, \(B=O(\tau^2)\) and \(d=O(\tau^2)\) when
adding step two, so \(\delta q_1=O(\tau^4)\) and (14) is
\(O(\tau^4)\). In fact \(w_2-q_0\in\mathcal S_0\) and
\(\delta q_1\perp\mathcal S_0\), so the squared-distance transport
cost at that update is only \(\|\delta q_1\|^2=O(\tau^8)\).
This repairs the specific discontinuity in (11).

It introduces a current interpolation error
\(\varepsilon_t=F_t^*\widetilde q_t-y\). Define the repaired joint
distance

\[
\widetilde{\mathcal D}_t
 =c_A d_{A,t}+c_Wd_{W,t}+\|w_t-\widetilde q_t\|^2.
\]

Expansion before and after the comparator move, with no approximation,
gives

\[
\widetilde{\mathcal D}_{t+1}-\widetilde{\mathcal D}_t
 =-2\tau\|r_t\|^2+\tau^2E_t^c+\mathcal R_t,              \tag{15}
\]
\[
\mathcal R_t=
 2\tau r_t^\top\varepsilon_t-2\tau r_t^\top\eta_t
 -2\langle w_{t+1}-\widetilde q_t,\delta q_t\rangle
 +\|\delta q_t\|^2.                                      \tag{16}
\]

Thus the complete defects are the soft interpolation bias, both hidden
anchor terms, and comparator transport. None has been suppressed or
replaced by an independent initialization.

There is also no automatic loss domination: from
\(r_t=F_t^*(w_t-\widetilde q_t)+\varepsilon_t\),

\[
L_t\le\frac23\left(
 \lambda_{\max}(Q_t)\widetilde{\mathcal D}_t+
 \|\varepsilon_t\|^2\right).                            \tag{17}
\]

Adding a penalty for the bias would require controlling its own change.
Equations (13)--(16) specify that problem exactly, but (14) by itself
does not supply the required bounds or signs.

## Signed cancellation and the precise remaining inequality

One can cancel all the terms in (16) by an explicit signed history
correction:

\[
\mathcal F_t=\widetilde{\mathcal D}_t-
                  \sum_{s<t}\mathcal R_s.
\]

This is not a future oracle: each summand is evaluated when its step is
completed. It has the finite initial value
\(\mathcal F_0=\|q_0\|^2=y^\top Q_0^{-1}y\), and

\[
\mathcal F_{t+1}-\mathcal F_t
 =-2\tau\|r_t\|^2+\tau^2E_t^c.                          \tag{18}
\]

However, direct telescoping shows what the cancellation costs:

\[
\mathcal F_t=\|q_0\|^2+\|w_t\|^2
 +2\tau\sum_{s<t}r_s^\top y
 +\tau^2\sum_{s<t}(c_Ae_{A,s}+c_We_{W,s}).               \tag{19}
\]

Indeed \(\|w_{t+1}\|^2-\|w_t\|^2
=-2\tau r_t^\top f_t+\tau^2e_{w,t}\), which proves (19) from
(18) and the initial value. The soft certificate disappears entirely
from this signed expression. Its norm regularization does not provide
a lower bound for (19). For the exact interpolant, the corresponding
readout expression is
\(\|q_0\|^2+\|w_t-q_t\|^2-\|q_t\|^2\); finite-prefix
finiteness of \(q_t\) does not make this nonnegative.

A concrete sufficient completion of this route would be constants
\(a,b,B>0\), obtained from the data and the chosen common step without
future information, such that the actual trajectory satisfies

\[
aL_t\le\mathcal F_t\le bL_t,\qquad
E_t^c\le B\|r_t\|^2,                                   \tag{20}
\]

at every state where the proposed potential is at least \(1/2\), with
the lower inequality also holding at the ensuing state. If
\(0<\tau B<2\) and \(0<3\tau(2-\tau B)/b<1\), then

\[
P_t=\mathcal F_t/a\ge L_t,\qquad
P_{t+1}\le\left(1-\frac{3\tau(2-\tau B)}b\right)P_t.
\]

Its initial value would be the explicit finite
\(y^\top Q_0^{-1}y/a\). This implication follows from
\(\|r_t\|^2=3L_t\ge3\mathcal F_t/b\) and (18).
Neither side of the comparison in (20), nor its uniform energy bound,
has been established. An alternative completion could keep (15) and
prove a strict budget for (16), together with loss domination and a
comparison of distance to loss. The raw exact-history construction
fails that budget by (11), while soft constraints repair only that
particular failure.

These are bounds on the actual full-training trajectory, not generic
comparator inequalities. The calculation locates the unresolved issue:
removing moving-comparator and hidden-state work is algebraically
possible, but its signed history correction has no proved coercivity.
The requested constant-step contracting potential remains open in this
route.

## Full tangent distance: an additional candidate without exact history constraints

The supervisor suggested replacing the historical interpolant by the
minimum-norm correction in the full current tangent space. This uses
all three trained blocks, not merely the current readout Gram.
At finite width equip parameter increments
\(\xi=(U,M,v)\) with the mobility metric

\[
\|\xi\|_{\mathrm{par}}^2
 =\|U\|_F^2/n+\|M\|_F^2+\|v\|^2/n.
\]

Let \(\mathscr J\xi\in\mathbb R^3\) be the output derivative in
direction \(\xi\), and let \(\mathscr J^*\) be its adjoint for this
metric. Then \(\mathscr J^*r=(V,D,u)\), and

\[
K=\mathscr J\mathscr J^*,\qquad
K_{ab}=\mathbb E_2[H_a^{(2)}H_b^{(2)}]
 +\mathbb E_2[\Delta_a^{(2)}\Delta_b^{(2)}]
       \mathbb E_1[H_a^{(1)}H_b^{(1)}]
 +C_{ab}\mathbb E_1[\Delta_a^{(1)}\Delta_b^{(1)}].
\]

These formulas pass to every finite-program population state. Since
\(K\succeq Q\succ0\), define

\[
D^{\mathrm{tan}}=r^\top K^{-1}r,
\qquad z=K^{-1}r,\qquad v_{\mathrm{tan}}=\mathscr J^*z.
\]

The vector \(v_{\mathrm{tan}}\) is the minimum-parameter-norm solution
of \(\mathscr Jv_{\mathrm{tan}}=r\), and its squared norm is
\(D^{\mathrm{tan}}\). This follows by decomposing any other solution
into \(v_{\mathrm{tan}}\in\operatorname{range}\mathscr J^*\) plus a
vector in \(\ker\mathscr J\).

Here is an explicit Hessian formula so that the signed curvature below
contains no undefined differentiation of the response program. For
increments \(\xi=(U,M,v)\) and \(\zeta=(\widehat U,\widehat M,
\widehat v)\), define at the current finite-width state

\[
p_a=Ux_a,\quad \widehat p_a=\widehat Ux_a,\quad
q_a=2z_a^{(1)}\odot p_a/\sqrt3,\quad
\widehat q_a=2z_a^{(1)}\odot\widehat p_a/\sqrt3,
\]
\[
s_a=Mh_a^{(1)}+Wq_a,\quad
\widehat s_a=\widehat M h_a^{(1)}+W\widehat q_a,
\]
\[
t_a=M\widehat q_a+\widehat Mq_a
              +\frac2{\sqrt3}W(p_a\odot\widehat p_a).
\]

Twice differentiating the two square activations and the linear readout
gives the exact symmetric mixed derivative

\[
\mathrm d^2 f_a[\xi,\zeta]
 =\frac2{n\sqrt3}\left[
 v^\top(z_a^{(2)}\odot\widehat s_a)
 +\widehat v^\top(z_a^{(2)}\odot s_a)
 +w^\top(s_a\odot\widehat s_a+z_a^{(2)}\odot t_a)
 \right].                                                   \tag{21}
\]

Each term has a finite-program Wick limit for the directions under
consideration. Hold the current gradient
\(g=\mathscr J^*r\) fixed and take the actual Euler trial line
\(\theta(s)=\theta-sg\). This is only differentiation of a trial
step, not a replacement of training by a flow. Differentiation of
\(r^\top K^{-1}r\), using \(r'(0)=-Kr\), gives

\[
\left.\frac{\mathrm d}{\mathrm ds}D^{\mathrm{tan}}(\theta(s))
 \right|_{s=0}
 =-2\|r\|^2+2\sum_a z_a\,
       \mathrm d^2f_a[v_{\mathrm{tan}},g].                   \tag{22}
\]

Indeed \(z^\top K'(0)z
=-2\sum_a z_a\,\mathrm d^2f_a[v_{\mathrm{tan}},g]\).
Thus the unresolved first-order sign is a full-network Hessian
contraction. It is not the derivative of a readout-only Rayleigh
quotient.

At initialization both \(g\) and \(v_{\mathrm{tan}}\) have only
readout components, so (21) vanishes and (22) is
\(-2\|y\|^2\). More strongly, the first actual step has unchanged
hidden features, \(r_1=-(I-\tau Q_0)y\), and
\(K_1\succeq Q_0=K_0\). Therefore

\[
D_1^{\mathrm{tan}}
 \le y^\top Q_0^{-1}y-2\tau\|y\|^2
                       +\tau^2y^\top Q_0y.                \tag{23}
\]

For later steps an exact discrete formula also isolates all the terms.
Let \(K^+\) be the full tangent matrix after the actual update and put

\[
\Delta K=K^+-K,\qquad
\mathcal U=f^+-f+\tau Kr,
\qquad r^+=r-\tau Kr+\mathcal U.
\]

The vector \(\mathcal U\) is the exact sum of the degree-two through
degree-seven output terms of the current trial step. Expanding the
quadratic form and using
\((K^+)^{-1}-K^{-1}=-K^{-1}\Delta K(K^+)^{-1}\) gives

\[
\begin{aligned}
D^{\mathrm{tan},+}-D^{\mathrm{tan}}
={}&-2\tau\|r\|^2+\tau^2r^\top Kr
 +2\mathcal U^\top(K^{-1}r-\tau r)
 +\mathcal U^\top K^{-1}\mathcal U\\
&-(r^+)^\top K^{-1}\Delta K(K^+)^{-1}r^+.
\end{aligned}                                               \tag{24}
\]

For any fixed \(\alpha>0\), the candidate

\[
P=L+\alpha D^{\mathrm{tan}}
\]

always dominates the MSE and has explicit finite initial value
\(\|y\|^2/3+\alpha y^\top Q_0^{-1}y\). Its exact increment is

\[
P^+-P=-\frac{2\tau}{3}r^\top Kr-2\alpha\tau\|r\|^2
                   +\Omega,                               \tag{25}
\]

where the completely determined remainder is

\[
\begin{aligned}
\Omega={}&\frac13\left[
 \tau^2\|Kr\|^2+2r^\top\mathcal U
 -2\tau(Kr)^\top\mathcal U+\|\mathcal U\|^2\right]\\
&+\alpha\left[
 \tau^2r^\top Kr+2\mathcal U^\top(K^{-1}r-\tau r)
 +\mathcal U^\top K^{-1}\mathcal U
 -(r^+)^\top K^{-1}\Delta K(K^+)^{-1}r^+\right].
\end{aligned}                                               \tag{26}
\]

A precise sufficient completion is a data-dependent
\(\kappa>0\), \(0\le\vartheta<1\), and common \(\tau>0\) such
that, whenever \(P_t\ge1/2\) on the actual trajectory,

\[
\lambda_{\min}(K_t)\ge\kappa,\qquad
\Omega_t\le\vartheta\tau
       \left(\frac23r_t^\top K_tr_t+2\alpha\|r_t\|^2\right).
                                                               \tag{27}
\]

Then \(P_t\le(1/3+\alpha/\kappa)\|r_t\|^2\), and (25) implies

\[
P_{t+1}\le\left(
1-\frac{2\alpha(1-\vartheta)\tau}{1/3+\alpha/\kappa}
\right)P_t,
\]

provided the displayed factor lies in \((0,1)\). The issue is proving
(27) uniformly with one common step; finite-stage invertibility does
not prove it. Even before higher-order Euler terms, (22) requires
controlling the signed contraction in (21) along reachable states.
The initial calculation (23) verifies this candidate's first step but
does not establish that uniform control at later steps.
