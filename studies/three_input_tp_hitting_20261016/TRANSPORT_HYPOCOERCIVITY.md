# Endpoint compensation for moving-feature transport

**Status: exact compensation established; the hitting theorem remains open.**
The signed transport accumulated through any finite number of simultaneous
Euler updates is exactly an endpoint change in the middle matrix's energy
outside the current lower-feature span. This yields a full-state balance
without a transport sum. Its compensating term is not controlled above by
the balances proved here. An explicit historical-feature Schur complement
identifies the missing term. The first nonzero transport has a strictly
positive leading small-step coefficient for every admissible input triple
and every nonzero label vector, but that fact supplies no sign at later
steps.

This is one bounded theoretical attempt in the assigned study. Its only
scientific inputs are the complete
[exact geometry result](../three_input_explicit_tp_geometry_20261016/RESULT.md)
and [moving-subspace balance](MOVING_SUBSPACE_BALANCE.md). The proof,
research, and canonical-notation skills, including the neural-network
reference, govern the presentation. No other research artifact, stochastic
simulation, or continuous-time limit is used.

## Contract and notation

For three unit inputs \(x_a\in\mathbb R^3\), let
\(C_{ab}=x_a^\top x_b\), and assume \(|C_{ab}|<1\) for distinct
indices. Labels \(y\in\mathbb R^3\) are arbitrary and fixed. At width
\(n\), the forward pass is

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^{\circ2}/\sqrt3,
\quad z_a^{(2)}=Wh_a^{(1)},\quad
h_a^{(2)}=(z_a^{(2)})^{\circ2}/\sqrt3,
\quad f_a=w^\top h_a^{(2)}/n.
\]

The loss is \(L=\|f-y\|^2/3\), and \(r=f-y\). Initially, the entries
of \(A_0\) are independent standard Gaussians, those of \(W_0\) are
independent \(N(0,1/n)\), the matrices are independent, and \(w_0=0\).
With \(\tau=2h/3>0\), define

\[
\begin{aligned}
\delta_a^{(2)}&=2w\odot z_a^{(2)}/\sqrt3,\qquad
\delta_a^{(1)}=2z_a^{(1)}\odot(W^\top\delta_a^{(2)})/\sqrt3,\\
u&=\sum_a r_a h_a^{(2)},\qquad
D=\frac1n\sum_a r_a\delta_a^{(2)}h_a^{(1)\top},\qquad
V=\sum_a r_a\delta_a^{(1)}x_a^\top.
\end{aligned}
\]

The exact simultaneous update is
\((w^+,W^+,A^+)=(w-\tau u,W-\tau D,A-\tau V)\).
Its three nonnegative squared update directions are

\[
e_w=\|u\|^2/n,\qquad e_W=\|D\|_F^2,\qquad
e_A=\|V\|_F^2/n.
\]

The target is to prove, for each admissible \((C,y)\), existence of one
common step \(h>0\) and one finite \(K\), both chosen before
\(n\to\infty\), such that the resulting population loss satisfies
\(L_K\le1/2\). A changed optimizer, frozen layer, or flow conclusion
would not establish this target.

At finite width put

\[
H_t=[h_1^{(1),t},h_2^{(1),t},h_3^{(1),t}],\qquad
S_{n,t}=H_t^\top H_t/n,\qquad
P_t=H_t(H_t^\top H_t)^{-1}H_t^\top.
\]

All projector identities below apply when the displayed feature Grams are
invertible. The assigned moving-subspace source supplies positive definite
population Grams at each fixed canonical stage, so these identities pass
to the fixed-stage population limits there. We do not assert a bound
uniform in the stage. Define

\[
q_{n,t}=\|W_tP_t\|_F^2,\quad
b_{n,t}=\|w_t\|^2/n,\quad
a_{n,t}=\|A_t\|_F^2/n,\quad
m_{n,t}=\|W_t\|_F^2-\|W_0\|_F^2.
\]

The subscript \(n\) is omitted for their population limits.

## Exact full-state balances

The radial contractions, with all normalization factors retained, are

\[
\frac1n\langle w,u\rangle=r^\top f,\qquad
\langle W,D\rangle_F=2r^\top f,\qquad
\frac1n\langle A,V\rangle_F=4r^\top f.                 \tag{1}
\]

For the middle identity, substitute \(Wh_a^{(1)}=z_a^{(2)}\) and
\(z_a^{(2)}\odot\delta_a^{(2)}=2w\odot h_a^{(2)}\).
For the last identity, first use
\(z_a^{(1)}\odot\delta_a^{(1)}
=2h_a^{(1)}\odot(W^\top\delta_a^{(2)})\), then the same middle
contraction. Thus expansion of the three squared norms gives

\[
\begin{aligned}
b_{n,t+1}-b_{n,t}&=-2\tau r_t^\top f_t+\tau^2e_{w,t},\\
m_{n,t+1}-m_{n,t}&=-4\tau r_t^\top f_t+\tau^2e_{W,t},\\
a_{n,t+1}-a_{n,t}&=-8\tau r_t^\top f_t+\tau^2e_{A,t}.
\end{aligned}                                                    \tag{2}
\]

Consequently the exact finite-width identities are

\[
\begin{aligned}
m_{n,K}-2b_{n,K}
 &=\tau^2\sum_{t<K}(e_{W,t}-2e_{w,t}),\\
a_{n,K}-4b_{n,K}
 &=a_{n,0}+\tau^2\sum_{t<K}(e_{A,t}-4e_{w,t}).
\end{aligned}                                                    \tag{3}
\]

Although each of \(\|W_K\|_F^2\) and \(\|W_0\|_F^2\) is of
order \(n\), their difference has a fixed-program limit: the first
identity expresses it as a finite sum of scalar quantities whose limits
are supplied by the exact geometry result. The lower initialization has
\(a_0=3\). Hence

\[
m_K-2b_K=\tau^2\sum_{t<K}(e_{W,t}-2e_{w,t}),\qquad
a_K-4b_K=3+\tau^2\sum_{t<K}(e_{A,t}-4e_{w,t}).             \tag{4}
\]

In particular, the full-state potential \(m-2b\) cancels every
first-order drift, and its exact defect satisfies

\[
|m_K-2b_K|\le\tau^2\sum_{t<K}(e_{W,t}+2e_{w,t}).          \tag{5}
\]

This estimate does not itself establish a descent energy budget, control
the current feature Gram, or prevent energy from moving into its
orthogonal complement.

## The signed transport is an endpoint quantity

Define the change in complementary energy relative to initialization by

\[
c_{n,t}=\|W_t(I-P_t)\|_F^2
             -\|W_0(I-P_0)\|_F^2.                           \tag{6}
\]

Then the transport from the assigned source satisfies the exact identities

\[
c_{n,t+1}-c_{n,t}=-\mathcal T_{n,t},\qquad
\sum_{t<K}\mathcal T_{n,t}=-c_{n,K}.                        \tag{7}
\]

Indeed, every row of \(D_t\) belongs to \(\operatorname{col}H_t\),
so \(D_t(I-P_t)=0\). Therefore

\[
\begin{aligned}
\|W_{t+1}(I-P_{t+1})\|_F^2
 -\|W_t(I-P_t)\|_F^2
 &=\operatorname{tr}\!\left[
 W_{t+1}^\top W_{t+1}(P_t-P_{t+1})\right]\\
 &=-\mathcal T_{n,t}.
\end{aligned}
\]

The two complementary squared norms separately diverge with width, but
their difference has a finite fixed-stage limit, either by (7) or by the
identity \(c_{n,t}=m_{n,t}-q_{n,t}+q_{n,0}\). Since \(q_0=3\),

\[
q_K-2b_K+c_K
 =3+\tau^2\sum_{t<K}(e_{W,t}-2e_{w,t}),\qquad
\sum_{t<K}\mathcal T_t=-c_K.                               \tag{8}
\]

Thus accumulation of absolute subspace travel is avoidable at the level
of an exact identity. To obtain a lower bound on \(q_K\) from (8),
however, one needs an upper bound on \(c_K\). The elementary inequality
\(\|W_K(I-P_K)\|_F^2\ge0\) supplies the opposite bound and loses an
order-\(n\) initialization term. Neither (4) nor (5) bounds \(c_K\)
above. This is the unresolved coercivity issue for this compensation.

## The exact historical-feature Schur complement

The endpoint remainder can be written using only finite historical
pairings. This calculation identifies what a nontrivial upper bound on
\(c_K\) would have to control.

Fix a finite stage \(t\). Index past sample calls by
\(\alpha=(s,a)\), \(0\le s<t\), and form the matrices

\[
H_{<t}=[h_a^{(1),s}]_\alpha,\qquad
\Delta_{<t}=[\delta_a^{(2),s}]_\alpha,\qquad
R=\operatorname{diag}(r_{a,s})_\alpha.
\]

Zero backward fields at \(s=0\) cause no problem. Define

\[
K=H_{<t}^\top H_{<t}/n,\quad
F=H_{<t}^\top H_t/n,\quad
B=\Delta_{<t}^\top\Delta_{<t}/n,\quad
K^\perp=K-FS_{n,t}^{-1}F^\top.                             \tag{9}
\]

Here \(F\) is a historical-to-current lower-feature Gram, not the
network output. Since

\[
K^\perp=H_{<t}^\top(I-P_t)H_{<t}/n,
\]

it is positive semidefinite, including when the historical Gram is
singular. The trained middle increment is exactly

\[
W_t-W_0=-\frac\tau n\Delta_{<t}RH_{<t}^\top.
\]

Its complementary squared norm therefore equals

\[
\|(W_t-W_0)(I-P_t)\|_F^2
       =\tau^2\operatorname{tr}(BRK^\perp R)\ge0.           \tag{10}
\]

For the signed cross term, let

\[
U_{<t}=W_0H_{<t},\quad U_t=W_0H_t,\qquad
J^\perp=\frac1n\Delta_{<t}^\top
          (U_{<t}-U_tS_{n,t}^{-1}F^\top).                   \tag{11}
\]

Substituting the middle increment into (6), and expanding its square,
gives the complete endpoint formula

\[
\begin{aligned}
c_{n,t}
={}&q_{n,0}-\|W_0P_t\|_F^2
       -2\tau\operatorname{tr}(RJ^\perp)
       +\tau^2\operatorname{tr}(BRK^\perp R).              \tag{12}
\end{aligned}
\]

To check the cross term, use
\(W_0(I-P_t)H_{<t}=U_{<t}-U_tS_{n,t}^{-1}F^\top\), followed by
cyclicity of the trace. The initialization term follows from
\(\|W_0(I-P_t)\|_F^2-\|W_0(I-P_0)\|_F^2
=q_{n,0}-\|W_0P_t\|_F^2\). These give every term in (12).

All the normalized scalar quantities in (9)--(12) have fixed-stage limits
by the assigned exact geometry and continuity of the current Gram inverse.
For example, \(W_0H_t=W_tH_t+\tau\Delta_{<t}RF\), so the apparently
new initial-matrix action in (11) is reconstructed from already permitted
fields. The population counterpart of (12) is therefore an explicit
finite-history identity.

The positive term in (10) measures trained middle-matrix energy attached
to historical lower features after their projection onto the current
features has been removed. It enters \(c_t\) with a positive sign.
The cross term in (12) is signed. Positive semidefiniteness of
\(B\), \(K^\perp\), and \(S_t\) alone does not assign its sign.
The missing estimate is an upper bound on the entire expression (12)
along the canonical trajectory, strong enough to retain a useful amount
of the initial value \(q_0=3\) in (8). No such estimate is established
here.

## A second Schur complement does not supply the missing floor

There is also an exact Schur complement directly in the population source
representation. At the fixed stage \(t\), collect the past upper backward
fields with \(1\le s<t\) in a vector \(d\). The supplied source
recursion gives

\[
Z^{(2),t}=G_t+\Gamma_t d,\qquad
\operatorname{Cov}(G_t)=S_t,                               \tag{13}
\]

where the deterministic coefficient of \(\Delta_b^{(2),s}\) is

\[
(\Gamma_t)_{a,(s,b)}
=\mathbb E_1[\partial_{T_{b,s}}H_a^{(1),t}]
 -\tau r_{b,s}\mathbb E_1[H_b^{(1),s}H_a^{(1),t}].          \tag{14}
\]

These expectations are the finite Wick evaluations defined in the source,
with its formal derivative convention. Define the uncentered second
moments

\[
\mathcal D=\mathbb E_2[dd^\top],\qquad
\mathcal C=\mathbb E_2[G_t d^\top],\qquad
\mathcal R=S_t-\mathcal C\mathcal D^\dagger\mathcal C^\top,
\]

where \(\dagger\) denotes the Moore--Penrose inverse. Then

\[
\begin{aligned}
\mathcal R&\succeq0,\\
\mathbb E_2[Z^{(2),t}Z^{(2),t\top}]
 &=\mathcal R+
 (\Gamma_t+\mathcal C\mathcal D^\dagger)\mathcal D
 (\Gamma_t+\mathcal C\mathcal D^\dagger)^\top.              \tag{15}
\end{aligned}
\]

For proof, \(v\in\ker\mathcal D\) implies
\(\mathbb E[(v^\top d)^2]=0\), and hence \(\mathcal Cv=0\).
Thus \(\mathcal C\mathcal D^\dagger\mathcal D=\mathcal C\).
The second moment of
\(G_t-\mathcal C\mathcal D^\dagger d\) is precisely
\(\mathcal R\), proving its nonnegativity. Expanding the square in
(15) and applying this kernel identity proves equality.

Consequently

\[
\begin{aligned}
q_t={}&\operatorname{tr}(S_t^{-1}\mathcal R)\\
 &+\left\|S_t^{-1/2}
       (\Gamma_t+\mathcal C\mathcal D^\dagger)
          \mathcal D^{1/2}\right\|_F^2.                    \tag{16}
\end{aligned}
\]

This gives nonnegativity, but no established positive lower bound uniform
in the number of updates. The source Gram \(S_t\) is the covariance of
\(G_t\), not of the complete preactivation \(Z^{(2),t}\).
The subtraction \(\mathcal C\mathcal D^\dagger\mathcal C^\top\)
in (15) records the part of the Gaussian source that can be predicted from
past backward fields; it cannot be dropped. In particular, the presence
of a fresh named Gaussian source in (13) does not by itself imply
\(\mathbb E[Z^{(2),t}Z^{(2),t\top}]\succeq S_t\).
No failure on an arbitrary noncanonical collection of fields is being
used to reject a trajectory-specific bound.

## What coordinate homogeneity permits

The squared activation gives exact neuronwise versions of (3). If \(a_i\)
is row \(i\) of \(A\), and \(W_{:i}\) is column \(i\) of \(W\),
then

\[
\begin{aligned}
&\Delta\left\{\|a_i\|^2
      -2n\bigl(\|W_{:i}\|^2-\|W_{0,:i}\|^2\bigr)\right\}
 =\tau^2\bigl(\|V_i\|^2-2n\|D_{:i}\|^2\bigr),\\
&\Delta\left\{n\bigl(\|W_{j:}\|^2-\|W_{0,j:}\|^2\bigr)
                     -2w_j^2\right\}
 =\tau^2\bigl(n\|D_{j:}\|^2-2u_j^2\bigr).                \tag{17}
\end{aligned}
\]

Here \(\Delta\) means the next value minus the current value. The first
identity uses \(\langle a_i,V_i\rangle
=2n\langle W_{:i},D_{:i}\rangle\); the second uses
\(n\langle W_{j:},D_{j:}\rangle=2w_ju_j\).
Expanding squared norms proves (17).

These identities come from coordinate scaling. They do not extend to the
arbitrary hidden-coordinate mixing that produces matrix balances for a
linear activation. Precisely, if linear matrices \(M,N\) obey

\[
D\phi(v)[Mv]=N\phi(v)\qquad\text{for every }v\in\mathbb R^n,
\]

then comparing the coefficient of \(v_iv_j\), \(i\ne j\), in
\(2v_i\sum_jM_{ij}v_j=\sum_jN_{ij}v_j^2\) gives
\(M_{ij}=0\). Comparing squared monomials then gives
\(N_{ij}=0\) for \(i\ne j\) and \(N_{ii}=2M_{ii}\).
Thus such infinitesimal linear mixing symmetries are diagonal. This
calculation limits this particular symmetry-based construction; it does
not exclude a different nonlinear matrix potential.

## Universally positive first transport coefficient

The first reachable transport has a useful exact small-step diagnostic.
Let \(K_0=C\circ C\), where \(\circ\) denotes entrywise product, and
put

\[
S=(\mathbf1\mathbf1^\top+2K_0)/3,\qquad
Q=(\mathbf1\mathbf1^\top+2S\circ S)/3,\qquad
J=S+\tfrac43K_0,\qquad D_y=\operatorname{diag}(y),\quad
s=\mathbf1^\top y.
\]

For every fixed admissible \((C,y)\), the actual canonical transport
at the first hidden update satisfies

\[
\mathcal T_1
=\frac{16}{9}\tau^2
  \left[s^2+2y^\top(S\circ K_0)y\right]+O_{C,y}(\tau^3).
                                                               \tag{18}
\]

In particular its coefficient is at least

\[
\frac{32}{27}\lambda_{\min}(K_0)\|y\|^2,                 \tag{19}
\]

which is strictly positive for \(y\ne0\). Thus
\(\mathcal T_1>0\) for all sufficiently small positive \(\tau\)
depending on the fixed nonzero instance.

To derive (18), use the exact step-one fields from the source:

\[
f_1=\tau Qy,\quad r_1=-y+\tau Qy,\quad
\Delta_a^{(2),1}=\frac{2\tau}{3}G_a\sum_cy_cG_c^2,
\quad G\sim N(0,S).
\]

Since \(S_{aa}=1\), Wick pairing gives

\[
\mathbb E[G\Delta^{(2),1\top}]
       =\frac{2\tau}{3}(sS+2SD_yS).                        \tag{20}
\]

The first hidden update changes the lower preactivation by
\(O(\tau^2)\) in each fixed Gaussian norm, hence
\(S_2=S+O(\tau^2)\). The source's exact step-two formula gives

\[
Z^{(2),2}=G_2+\Gamma\Delta^{(2),1},\qquad
\Gamma=\tau JD_y+O(\tau^2),
\]

and the cross covariance with \(G_2\) has the same leading coefficient
as (20). The purely Gaussian contribution to \(q_2\) is exactly
\(\operatorname{tr}(S_2^{-1}S_2)=3\). The response square is
\(O(\tau^4)\), so its cross term yields

\[
q_2=3+\frac43\tau^2
 \left[s\operatorname{tr}(D_yJ)
           +2\operatorname{tr}(D_ySD_yJ)\right]+O(\tau^3).
                                                               \tag{21}
\]

Here \(J_{aa}=7/3\), giving
\(s\operatorname{tr}(D_yJ)=7s^2/3\), and
\(\operatorname{tr}(D_ySD_yJ)=y^\top(S\circ J)y\).
The old-projector middle-energy change is

\[
-4\tau r_1^\top f_1+\tau^2e_{W,1}
             =4\tau^2 y^\top Qy+O(\tau^3),
\]

because \(e_{W,1}=O(\tau^2)\). Subtract this quantity from
\(q_2-q_1\), with \(q_1=3\), and use
\(J-S=4K_0/3\). The resulting coefficient is exactly (18).

For completeness, \(K_0\) is positive definite for every admissible
three-input configuration. It is the Gram of the three matrices
\(x_ax_a^\top\). If the inputs are linearly independent, multiplying
\(\sum_a c_ax_ax_a^\top=0\) by left and right inverses proves
\(c_a=0\). If their span is two-dimensional, write
\(x_3=\alpha x_1+\beta x_2\), where both coefficients are nonzero
because no pair is parallel. In the basis \((x_1,x_2)\), the off-diagonal
entry of that matrix relation is \(c_3\alpha\beta=0\), and then its
diagonal entries give \(c_1=c_2=0\). A one-dimensional span is excluded.
Finally

\[
S\circ K_0=\tfrac13K_0+\tfrac23(K_0\circ K_0)
                 \succeq\tfrac13K_0,
\]

since \(K_0\circ K_0\) is the Gram of the tensor squares of the
vectors whose Gram is \(K_0\). This proves (19). For \(C=I_3\) and
\(y=(1,-3,-3)\), (18) gives \(112\tau^2+O(\tau^3)\), agreeing
with the assigned source. This sign check concerns an actual canonical
update and does not assume a trajectory outside the model.

## Exact stopping point

The route has established the full-state identities (4), the exact signed
endpoint compensation (8), its historical-feature decomposition (12), and
the universally positive first transport coefficient (18). These are
unconditional identities or asymptotics for the stipulated discrete
system. No external theorem beyond the two assigned source results is
used.

The remaining decisive implication is an upper bound on the complementary
endpoint energy \(c_K\), or a stronger residual-dependent matrix estimate
that bypasses it, along the actual canonical trajectory. The positive
historical Schur term and the signed initialization cross term in (12)
are not controlled by (4). The direct source Schur complement (16) does
not supply a proved persistent lower bound. A positive first transport
coefficient does not control their later accumulated contribution.

Even a useful scalar bound on \(q_K\) would still have to be connected
to the readout energy
\(\mathbb E_2[(\sum_a r_a H_a^{(2),K})^2]\) in the current residual
direction, together with a discrete remainder estimate for one common
step. Those implications are not proved here. The compensation therefore
does not yet yield a finite hitting time, and this bounded attempt ends
with the canonical target open. A new trajectory-specific estimate for
(12), or a nonlinear potential that controls it, is required to reopen
this route; another fixed-stage positivity statement is insufficient.
