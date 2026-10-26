# Exact balance with moving lower features

This bounded extension uses the selected exact geometry result and this
route's frozen `CANONICAL_ESCAPE_ATTACK.md`. It does not amend that frozen
candidate. It is an extension for root checking, outside the independent
audit of the frozen candidate. No stochastic experiment or population-flow
limit is used. The first-update coefficients below were checked by finite
Gaussian pairings with exact rational arithmetic.

**Status.** There is an exact discrete balance that isolates the obstruction
to importing the fixed-feature particle invariant. Its extra term is motion
of the lower-feature subspace against the current middle matrix. A general
bound requires mixed higher moments and accumulated parameter travel. An
actual canonical first-update calculation rules out a particular local
attempt to charge a decreasing feature variance solely to the lower-layer
descent energy. It does not rule out a more refined amortized invariant,
and the actual subspace-transport term in that same example is positive.

## Setup and normalization

Use the canonical network

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\quad z_a^{(2)}=Wh_a^{(1)},\quad
h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\quad f_a=w^\top h_a^{(2)}/n,\quad L=\|f-y\|^2/3.
\]

The three inputs are unit vectors in \(\mathbb R^3\), with no parallel
or antiparallel pair. Initialization and simultaneous Euler mobilities are
exactly those in the selected source. Put \(\tau=2h/3\), \(r=f-y\),
and define the residual-weighted update directions

\[
u=\sum_a r_a h_a^{(2)},\qquad
D=\frac1n\sum_a r_a\delta_a^{(2)}h_a^{(1)\top},\qquad
V=\sum_a r_a\delta_a^{(1)}x_a^\top.
\]

Thus \(w^+=w-\tau u\), \(W^+=W-\tau D\), and
\(A^+=A-\tau V\). Here
\(\delta_a^{(2)}=2w\odot z_a^{(2)}/\sqrt3\), and the lower backward
field includes the complete matrix-reuse response from the source. Define

\[
e_w=\|u\|^2/n,\qquad e_W=\|D\|_F^2,\qquad
e_A=\|V\|_F^2/n.
\]

At finite width, collect the lower features in
\(H_t=[h_1^{(1),t},h_2^{(1),t},h_3^{(1),t}]\in\mathbb R^{n\times3}\)
and set

\[
S_{n,t}=H_t^\top H_t/n,\qquad
P_t=H_t(H_t^\top H_t)^{-1}H_t^\top,
\qquad q_{n,t}=\|W_tP_t\|_F^2,
\qquad b_{n,t}=\|w_t\|^2/n.
\tag{1}
\]

The projector is defined whenever the feature Gram is invertible. At every
fixed finite canonical state its Gram converges to the positive definite
population matrix \(S_t\); invertibility therefore holds with probability
tending to one. No assertion uniform in the number of steps is needed.

For row \(j\) of the middle matrix, let
\(z_j^{(2),t}=(z_{j,1}^{(2),t},z_{j,2}^{(2),t},z_{j,3}^{(2),t})^\top\).
Since \(H_t^\top W_{j,t}^\top=z_j^{(2),t}\),

\[
q_{n,t}=\frac1n\sum_j
        z_j^{(2),t\top}S_{n,t}^{-1}z_j^{(2),t}.
\]

The fixed-program limit is consequently

\[
q_t=\mathbb E_2\!\left[
  Z^{(2),t\top}S_t^{-1}Z^{(2),t}\right],\qquad
b_t=\mathbb E_2[w_t^2],
\tag{2}
\]

where \(\mathbb E_2\) is over the complete upper Gaussian source history.
Entrywise Gram convergence, positive definiteness of \(S_t\), and
continuity of matrix inversion justify this limit in probability. No
uniform integrability of a finite-width inverse is asserted. Initially
\(Z^{(2),0}=G_0\sim N(0,S_0)\), hence \(q_0=3\) and \(b_0=0\).

## Exact discrete identity

At every finite-width step where both projectors are defined,

\[
\begin{aligned}
q_{n,t+1}-2b_{n,t+1}
={}&q_{n,t}-2b_{n,t}
 +\tau^2(e_{W,t}-2e_{w,t})+\mathcal T_{n,t},\\
\mathcal T_{n,t}
={}&\operatorname{tr}\!\left[
 W_{t+1}^\top W_{t+1}(P_{t+1}-P_t)\right].
\end{aligned}
\tag{3}
\]

To prove it, every row of \(D_t\) belongs to the column space of
\(H_t\), so \(D_tP_t=D_t\). Expanding the projected norm at the old
projector gives

\[
\begin{aligned}
\|W_{t+1}P_t\|_F^2-\|W_tP_t\|_F^2
 &=-2\tau\langle W_t,D_t\rangle_F+\tau^2e_{W,t}\\
 &=-4\tau r_t^\top f_t+\tau^2e_{W,t}.
\end{aligned}
\]

The last equality follows directly from
\(\langle W,D\rangle_F=n^{-1}\sum_a r_a z_a^{(2)\top}
\delta_a^{(2)}=2r^\top f\). Similarly,
\(b_{n,t+1}-b_{n,t}=-2\tau r_t^\top f_t+\tau^2e_{w,t}\).
Subtract twice this readout identity. Changing the projector from \(P_t\)
to \(P_{t+1}\) contributes exactly \(\mathcal T_{n,t}\), proving (3).

All scalar terms other than \(\mathcal T_{n,t}\) have the fixed-program
population limits just specified. Thus \(\mathcal T_t\) also has a limit,
defined equivalently by (3), and

\[
q_{t+1}-2b_{t+1}
=q_t-2b_t+\tau^2(e_{W,t}-2e_{w,t})+\mathcal T_t.
\tag{4}
\]

This is an exact simultaneous-Euler identity. The fixed-feature balance
omits precisely \(\mathcal T_t\); setting that term to zero changes the
system.

## A general bound and what it costs

Write \(s_{n,t}=\lambda_{\min}(S_{n,t})>0\). The exact finite-width
transport satisfies

\[
|\mathcal T_{n,t}|
\le\sqrt{12}\,\|W_{t+1}\|_{\mathrm{op}}^2
       \frac{\|H_{t+1}-H_t\|_F}{\sqrt{n s_{n,t}}}.
\tag{5}
\]

Indeed, \(P_{t+1}-P_t\) has rank at most six, so its nuclear norm is
at most \(\sqrt6\) times its Frobenius norm. For two rank-three
orthogonal projectors,

\[
\begin{aligned}
\|P_{t+1}-P_t\|_F^2
 &=2\|(I-P_{t+1})P_t\|_F^2\\
 &=2\|(I-P_{t+1})H_t(H_t^\top H_t)^{-1/2}\|_F^2\\
 &\le\frac{2\|H_{t+1}-H_t\|_F^2}{n s_{n,t}},
\end{aligned}
\]

where the last line uses \((I-P_{t+1})H_{t+1}=0\). Applying
\(|\operatorname{tr}(BU)|\le\|B\|_{\mathrm{op}}\|U\|_*\)
with \(B=W_{t+1}^\top W_{t+1}\) proves (5). No bound on the operator
norm of the trained matrix is assumed or inserted.

The lower-feature difference in (5) is exactly

\[
h_a^{(1),t+1}-h_a^{(1),t}
=-\frac{2\tau}{\sqrt3}z_a^{(1),t}\odot(V_tx_a)
  +\frac{\tau^2}{\sqrt3}(V_tx_a)^{\circ2}.
\tag{6}
\]

Its norm involves mixed moments of
\(z_a^{(1),t}(V_tx_a)\) and fourth moments of \(V_tx_a\).
The quantity \(e_{A,t}\) supplies only the second moment of the row
vector \(V_t\). Finiteness of every such moment at each fixed stage
does not provide a common bound on the required ratios.

Even if additional trajectory estimates supplied uniform constants in
\(\|H_{t+1}-H_t\|_F/\sqrt n\le B\tau\sqrt{e_{A,t}}\), in the
operator norm, and in \(1/s_{n,t}\), (5) would only yield a bound by
\(C\tau\sqrt{e_{A,t}}\). On a segment with certified descent,
\(\tau\sum_{t<K}e_{A,t}\le3L_0\), and Cauchy--Schwarz gives

\[
\tau\sum_{t<K}\sqrt{e_{A,t}}
\le\sqrt{K\tau}\sqrt{3L_0}.
\tag{7}
\]

This grows with the elapsed horizon. Squared-gradient summability alone
does not give a uniform accumulated transport bound. This is a limitation
of the derived estimate, not a constructed canonical trajectory with
diverging travel.

## Actual first-update test

Take the admissible orthogonal data \(C=I_3\), and labels
\(y=(1,-3,-3)\). The first update changes only \(w\). Thus
\(S_{11,1}=1\). The selected source gives, at the first hidden update,

\[
Z_a^{(1),2}
=X_a-\frac{2\tau}{\sqrt3}r_{a,1}X_a
 \left(T_{a,1}+\frac1{\sqrt3}\sum_c\alpha_{ac}X_c^2\right),
\quad
\alpha_{ac}=\frac{2\tau}{3}
 \left(\mathbf1_{a=c}\sum_b y_b+2y_cS_{ac,0}\right).
\tag{8}
\]

Here \(r_1=-y+O(\tau)\), \(T_1\) is independent of \(X\), is
centered, and has size \(O(\tau)\) in each fixed Gaussian norm.
For \(a=1\), the vector in parentheses defining
\(3\alpha_{1c}/(2\tau)\) is \((-3,-2,-2)\). The centered
\(T_1\) term contributes zero to the order-\(\tau^2\) coefficient
of \(\mathbb E_1[(Z_1^{(1),2})^4]/3\). Therefore (8) gives

\[
\begin{aligned}
S_{11,2}
&=1+\frac{16\tau^2}{27}
 \mathbb E[X_1^4(-3X_1^2-2X_2^2-2X_3^2)]+O(\tau^3)\\
&=1-\frac{304}{9}\tau^2+O(\tau^3),
\end{aligned}
\tag{9}
\]

using independent standard \(X_a\), with fourth and sixth moments
\(3\) and \(15\). This is an actual decrease of a lower-feature
variance, not an arbitrary off-trajectory polynomial construction.

The actual lower-gradient energy at step one is

\[
e_{A,1}=\frac{249152}{27}\tau^2+O(\tau^3).
\tag{10}
\]

Here is an explicit coefficient check. Put
\(B_{ac}=\mathbf1_{a=c}\sum_b y_b+2y_cS_{ac,0}\) only for this
calculation, and \(G\sim N(0,S_0)\). The coefficient is

\[
\frac{16}{27}\sum_a y_a^2
       \mathbb E\left[G_a^2\left(\sum_c y_cG_c^2\right)^2\right]
+\frac{16}{81}\sum_a y_a^2
       \mathbb E\left[X_a^2\left(\sum_c B_{ac}X_c^2\right)^2\right].
\]

For \(a=1,2,3\), the first expectation is respectively
\(229/3,1967/9,1967/9\), and the second is
\(239,5741/3,5741/3\). Finite sixth-moment pairings give these numbers;
the two weighted contributions are \(192496/81\) and \(554960/81\),
whose sum is \(249152/27\).

Consequently

\[
\frac{-\log S_{11,2}+\log S_{11,1}}{\tau e_{A,1}}
=\frac{57}{15572}\frac1\tau+O(1)
\longrightarrow+\infty.
\tag{11}
\]

Thus no constant independent of sufficiently small \(\tau\), even for
this one fixed dataset and this first hidden update, can bound this
negative logarithmic-variance increment by \(C\tau e_{A,1}\).
Charging it to the squared parameter displacement
\(\tau^2e_{A,1}\) fails still more strongly. This does not exclude an
estimate that also uses readout energy, a compensating potential, or
cancellation between steps.

The actual transport term in (4) is positive in this example, which is an
important distinction. To check it, for arbitrary fixed \(y\) with
\(C=I_3\), put \(s=\sum_a y_a\), \(D_y=\operatorname{diag}(y)\),
and \(J=S_0+(4/3)I\). The step-two source formula gives

\[
\frac1\tau\mathbb E_2[G_0\Delta^{(2),1\top}]
=\frac23(sS_0+2S_0D_yS_0),\qquad
\Gamma=\tau JD_y+O(\tau^2).
\]

In \(q_2\), the new Gaussian source's contribution is exactly
\(\operatorname{tr}(S_2^{-1}S_2)=3\). Its cross term with
\(\Gamma\Delta^{(2),1}\) gives

\[
q_2=3+\frac{160\|y\|^2+92s^2}{27}\tau^2+O(\tau^3).
\tag{12}
\]

For verification, the coefficient equals
\((4/3)[s\operatorname{tr}(D_yJ)
+2\operatorname{tr}(D_yS_0D_yJ)]\), with
\(\operatorname{tr}(D_yJ)=7s/3\) and
\(\operatorname{tr}(D_yS_0D_yJ)=(20\|y\|^2+s^2)/9\).
For the chosen labels, \(y^\top Q_0y=193/9\), so (12) becomes
\(q_2=3+(1780/9)\tau^2+O(\tau^3)\). The old-projector change is
\(-4\tau r_1^\top f_1+\tau^2e_{W,1}
=(772/9)\tau^2+O(\tau^3)\). Subtraction yields

\[
\mathcal T_1=112\tau^2+O(\tau^3)>0
\]

for all sufficiently small positive steps. Decrease of the one variance
in (9) therefore cannot be presented as negative subspace transport.

## Stopping point

The exact frozen-feature cancellation survives as (4) with an additional
term, but this term has no proved useful sign or finite accumulated bound
along the actual canonical trajectory. The direct bound (5) first needs
mixed higher-moment control and then only gives the horizon-dependent
travel estimate (7). The actual calculation (11) rules out one simple
lower-gradient-energy payment for logarithmic covariance contraction;
the positive transport calculation shows why it does not rule out a more
subtle balance.

A usable escape theorem would still need a trajectory-specific signed or
amortized estimate for \(\mathcal T_t\), together with persistent
residual-relevant readout support and the fixed-step remainder estimate.
No such estimate was proved in this bounded extension. The route stops
at this transport and higher-moment gap.
