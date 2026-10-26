# Common-step shooting: an exact two-step obstruction and next-step rebound

This bounded proof-search attempt does not resolve the arbitrary-step hitting
claim. It proves two new facts about the actual trained recurrence. For
orthogonal inputs with labels \(y=(R,0,0)\), uniformly small common steps cannot
give bounded loss after two updates when \(R\) is large. Moreover, a natural
two-step choice that fits the first output exactly leaves diverging transverse
errors, and the next simultaneous update produces a still larger error in the
fitted output. All constants below are exact Gaussian moments.

The only scientific inputs are the complete supplied files
`studies/three_input_explicit_tp_geometry_20261016/RESULT.md` and
`studies/three_input_tp_hitting_20261016/ALGEBRA_ROUTE.md`. Their fixed-program
population identification is used as supplied. No other scientific source,
continuous-time model, stochastic experiment, or all-time boundedness claim
is used. The required rigorous-proof, conjecture-investigation, and canonical
notation instructions, including the neural-network reference, were read.

## Contract and exact specialization

The network and simultaneous Euler updates are those of the supplied result:

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,\quad
f_a=w^\top h_a^{(2)}/n.
\]

The initialization is \(A_{ij}\sim N(0,1)\),
\(W_{ij}\sim N(0,1/n)\), independently, and \(w_0=0\). The loss is
\(L=\|f-y\|^2/3\), the mobilities are \((n,1,n)\), and
\(\tau=2h/3\). One common positive \(h\), and the number of updates, must be
chosen before the width limit. The unresolved universal claim permits an
arbitrary finite number of updates, so neither result below is its
counterexample.

Choose the admissible data \(x_a=e_a\), \(y=Re_1\), \(R>0\), and write

\[
q=\frac{11}{27},\qquad s=\tau R,\qquad
S_{aa}=1,\quad S_{ab}=\frac13\quad(a\ne b).
\]

Let \(X\sim N(0,I_3)\) be the lower roots and \(G\sim N(0,S)\) the
initial upper roots. Let \(\widetilde T\) be centered Gaussian, independent
of \(X\), with

\[
\mathbb E[\widetilde T_a\widetilde T_b]
=\frac49\mathbb E[G_aG_bG_1^4].
\tag{1}
\]

Thus the first reverse source is \(T_{a,1}=s\widetilde T_a\). The moments
needed below are

\[
\mathbb E\widetilde T_1^2=\frac{20}{3},\qquad
\mathbb E\widetilde T_2^2=\mathbb E\widetilde T_3^2=\frac{52}{27}.
\tag{2}
\]

For example, \(\mathbb E[G_2^2G_1^4]=13/3\): condition on \(G_1\), use
\(\mathbb E[G_2^2\mid G_1]=G_1^2/9+8/9\), and use the fourth and sixth
standard Gaussian moments. Define the fixed lower polynomials

\[
\begin{aligned}
D_1&=\frac2{\sqrt3}X_1\widetilde T_1+\frac43X_1^3,\\
D_a&=\frac2{\sqrt3}X_a\widetilde T_a
       +\frac49X_a^3+\frac8{27}X_aX_1^2,\qquad a=2,3.
\end{aligned}
\tag{3}
\]

Substitution into equations (3)--(11) of the supplied result gives the
following exact second-step lower preactivations and readout:

\[
\begin{aligned}
P_1:=Z_1^{(1),2}&=X_1+(1-\tau)s^2D_1,\\
P_a:=Z_a^{(1),2}&=X_a-q\tau s^2D_a,\qquad a=2,3,\\
w_2&=\frac{s}{\sqrt3}
 \bigl[(2-\tau)G_1^2-q\tau(G_2^2+G_3^2)\bigr].
\end{aligned}
\tag{4}
\]

The first residual is \(R(\tau-1,q\tau,q\tau)\). Write its factor in
parentheses as \(d=(\tau-1,q\tau,q\tau)\), and define

\[
\Gamma_{ab}=-s d_b\left(
 \frac43\mathbf1_{a=b}\mathbb E[X_bP_a]
 +\frac13\mathbb E[X_b^2P_a^2]\right).
\tag{5}
\]

If \(G_{a,2}\) is the new jointly Gaussian upper source of the supplied
result, the exact second-step upper preactivation is

\[
Z_a:=Z_a^{(2),2}
=G_{a,2}+\frac{2s}{3}G_1^2\sum_b\Gamma_{ab}G_b,
\qquad
f_{a,2}=\frac1{\sqrt3}\mathbb E[w_2Z_a^2].
\tag{6}
\]

Its source covariance is
\(\mathbb E[G_{a,2}G_{b,2}]=\mathbb E[P_a^2P_b^2]/3\), with the old-new
blocks specified in the supplied result. In particular \(Z_a\) has total
degree at most three in jointly Gaussian upper sources. All moments in
(1)--(6) are finite Wick sums. The formulas show that \(f_{a,2}\) is a
polynomial in \((s,\tau)\), extending continuously to \(\tau=0\); there is
no additional dependence on \(R\).

## 1. A uniform obstruction for small common steps at two updates

There exist constants \(\tau_0,c_0>0\), independent of \(R\), such that

\[
0<\tau\le\tau_0
\quad\Longrightarrow\quad
f_{2,2}=f_{3,2}\ge c_0(\tau R)^5.
\tag{7}
\]

Consequently, for every finite loss bound \(B\), there is \(R_0(B)\) such
that no \(R>R_0(B)\) and \(0<\tau\le\tau_0\) satisfy \(L_2\le B\).
In particular no choice \(\tau_R\to0\) gives bounded two-step full loss as
\(R\to\infty\).

Here is a proof with explicit constants. Put

\[
c_-=3-\sqrt6,\qquad c_+=5+\sqrt{10},\qquad
M=\frac{c_+}{c_-},\qquad
\tau_0=\frac1{1+2qM}<\frac12.
\tag{8}
\]

For any polynomial \(P\) of total degree at most three in jointly Gaussian
sources, and any standard Gaussian linear coordinate \(g\) in their span,

\[
c_-\mathbb E[P^2]\le\mathbb E[g^2P^2]
\le c_+\mathbb E[P^2].
\tag{9}
\]

To verify this, express all sources as linear images of independent standard
Gaussians and choose \(g\) as the first coordinate. Expand in orthonormal
Hermite polynomials in the remaining coordinates. Each coefficient has
degree at most three in \(g\). Multiplication by \(g\), followed by taking
its squared norm, has matrices

\[
\begin{pmatrix}1&\sqrt2\\\sqrt2&5\end{pmatrix},\qquad
\begin{pmatrix}3&\sqrt6\\\sqrt6&7\end{pmatrix}
\]

on the even and odd degree-at-most-three subspaces. Their eigenvalues are
\(3\pm\sqrt6\) and \(5\pm\sqrt{10}\). Lower-degree coefficient spaces
are restrictions of these spaces. This proves (9), including singular joint
source covariances. Applied to \(G_1,G_2,G_3\), it gives
\(\mathbb E[G_b^2P^2]\le M\mathbb E[G_1^2P^2]\).

Equations (4), (6), (8), and (9) therefore imply, for every sample,

\[
f_{a,2}
\ge\frac{s}{3}(2-\tau-2q\tau M)\mathbb E[G_1^2Z_a^2]
\ge\frac{c_-s}{3}\mathbb E[Z_a^2].
\tag{10}
\]

The linear Gaussian source in (6) cannot cancel its third Hermite chaos.
For any deterministic vector \(v\in\mathbb R^3\), that chaos in
\(G_1^2(v^\top G)\) has squared norm

\[
2v^\top Sv+4\bigl(v^\top S e_1\bigr)^2
\ge\frac43\|v\|^2,
\tag{11}
\]

because \(\lambda_{\min}(S)=2/3\). For the identity, write
\(v^\top G=\rho G_1+V\), with \(V\) independent of \(G_1\). The third
chaos is \(\rho(G_1^3-3G_1)+V(G_1^2-1)\), whose squared norm is
\(6\rho^2+2\mathbb E[V^2]\). Consequently

\[
\mathbb E[Z_2^2]\ge\frac{16s^2}{27}\Gamma_{21}^2,
\qquad
\Gamma_{21}=\frac{s(1-\tau)}3\mathbb E[X_1^2P_2^2].
\tag{12}
\]

Set \(v=q\tau s^2\ge0\), so \(P_2=X_2-vD_2\). Independence of the
lower roots and sources, (2), and (3) give

\[
\begin{aligned}
\mathbb E[X_1^2X_2D_2]&=\frac{20}{9},\\
\mathbb E[X_1^2D_2^2]&=\frac{2240}{243},\\
\mathbb E[X_1^2P_2^2]
 &=1-\frac{40}{9}v+\frac{2240}{243}v^2
 \ge\frac{13}{28}.
\end{aligned}
\tag{13}
\]

For the second moment in (13), the four contributions, over denominator
243, are \(624,720,576,320\): respectively the Gaussian-source square,
the \(X_2^3\) square, the deterministic cross term, and the
\(X_2X_1^2\) square. Completing the quadratic gives its minimum
\(13/28\), at \(v=27/112\).

Combining (10)--(13), with \(1-\tau\ge1/2\), proves (7) with

\[
c_0=\frac{4c_-}{729}\left(\frac{13}{28}\right)^2
=\frac{169(3-\sqrt6)}{142884}.
\tag{14}
\]

If \(L_2\le B\), then the zero second label implies
\(|f_{2,2}|\le\sqrt{3B}\). Equation (7) bounds \(s\) by a constant
depending only on \(B\). The polynomial \(f_{1,2}(s,\tau)\) is then
bounded on the compact rectangle of allowed \((s,\tau)\), whereas
\(L_2\le B\) also requires \(|f_{1,2}-R|\le\sqrt{3B}\). These two
statements contradict sufficiently large \(R\), proving the claim.

This result excludes a fixed interval of common steps for large labels at
\(K=2\). It does not exclude larger steps at \(K=2\), and it supplies no
uniform statement over \(K\).

## 2. Exact nonlinear shooting scale and its next-step rebound

Consider the regime

\[
\tau\to0,\qquad s=\tau R\to\infty,\qquad \tau s^2\to0.
\tag{15}
\]

All limits of random fields below hold in every fixed finite \(L^p\).
They can equivalently be checked term by term through the exact Wick
formulas. The upper sources vary with the parameters; their stated norm
bounds and the common fixed law of \(G\) suffice for all expectation limits,
so no convergence of an infinite source process is being asserted.

Equations (3)--(4) give
\(P_1/s^2\to D_1\) and \(P_a\to X_a\) for \(a=2,3\). Also

\[
\mathbb E[X_1^2D_1^2]
=\frac43\mathbb E[X_1^4]\mathbb E[\widetilde T_1^2]
 +\frac{16}{9}\mathbb E[X_1^8]
=\frac{640}{3}.
\tag{16}
\]

The Gaussian source \(G_{1,2}\) has norm \(O(s^4)\), while
\(G_{2,2}\) and \(G_{3,2}\) have bounded norms, by their covariance
definition. In (5)--(6), the trained-matrix contribution from \(b=1\)
therefore gives

\[
\begin{aligned}
\frac{Z_1}{s^6}&\longrightarrow\frac{1280}{27}G_1^3,\\
\frac{Z_a}{s^2}&\longrightarrow\frac29G_1^3,\qquad a=2,3,\\
\frac{w_2}{s}&\longrightarrow\frac2{\sqrt3}G_1^2.
\end{aligned}
\tag{17}
\]

For the first line, the leading coefficient is
\((2/9)\mathbb E[X_1^2D_1^2]=1280/27\). The response part containing
\(\mathbb E[X_1P_1]\) is only \(O(s^4)\) after multiplication by the
backward field, and the \(b=2,3\) terms are \(O(\tau s^6)\). For the
second line, \(\mathbb E[X_1^2P_a^2]\to1\); the other trained terms are
\(O(\tau s^2)\). These estimates justify all terms discarded in (17).

Since \(\mathbb E[G_1^8]=105\), (6) and (17) imply

\[
f_{1,2}=A_*s^{13}(1+o(1)),\qquad
f_{2,2}=f_{3,2}=B_*s^5(1+o(1)),
\tag{18}
\]

where

\[
A_* =70\left(\frac{1280}{27}\right)^2
     =\frac{114688000}{729},\qquad
B_* =70\left(\frac29\right)^2=\frac{280}{81}.
\tag{19}
\]

There are actual positive choices \(\tau_R\) for all sufficiently large
\(R\) such that

\[
f_{1,2}(R,\tau_R)=R,\qquad
s_R=\tau_RR\sim (R/A_*)^{1/13}.
\tag{20}
\]

Indeed set \(\tau=aR^{-12/13}\), with \(a\) in a fixed compact positive
interval containing \(A_*^{-1/13}\) in its interior. The exact polynomial
formula and (18) give
\(f_{1,2}/R\to A_*a^{13}\), uniformly on that interval. At endpoints
chosen on opposite sides of \(A_*^{-1/13}\), continuity gives a root of
\(f_{1,2}-R\). Every such root within the chosen interval obeys (20),
again by the uniform asymptotic formula. This constructs a common-step
shooting choice; it does not fit the other two outputs.

The next simultaneous update along these choices satisfies the sharper
statement

\[
f_{1,3}-R=-C_*s_R^9(1+o(1)),\qquad
C_* =\frac{12320}{729}>0.
\tag{21}
\]

To derive it, suppress \(R\) in \(s_R\) and put
\(b=f_{2,2}=f_{3,2}\). At step two, the residual is exactly \((0,b,b)\).
Since \(C=I_3\), the first sample's lower population preactivation is
unchanged by the next update: \(Z_1^{(1),3}=P_1\). The finite-program
matrix identity therefore gives the following exact population formulas,
with expectations in the lower population space defining \(M_a\):

\[
\begin{aligned}
M_a&=\mathbb E[H_a^{(1),2}H_1^{(1),2}],\qquad a=2,3,\\
U&=\tau b\bigl(H_2^{(2),2}+H_3^{(2),2}\bigr),\\
V&=\tau b\sum_{a=2}^3\Delta_a^{(2),2}M_a,\\
w_3&=w_2-U,\qquad Z_1^{(2),3}=Z_1-V.
\end{aligned}
\tag{22}
\]

Here \(H_a^{(2),2}=Z_a^2/\sqrt3\) and
\(\Delta_a^{(2),2}=2w_2Z_a/\sqrt3\), with their original meanings and
normalizations. The equality of the target lower features is a statement
about the population trajectory; it does not require the finite-width
residual to vanish exactly.

Equations (17)--(20) yield

\[
\tau s^{12}\to A_*^{-1},\quad b\sim B_*s^5,\quad
M_a=O(s^4),\quad
\Delta_a^{(2),2}=O_{L^p}(s^3),\quad
U=O_{L^p}(s^{-3}),\quad V=O_{L^p}(1).
\tag{23}
\]

Expanding the output using (22) gives exactly

\[
\begin{aligned}
f_{1,3}-f_{1,2}
=\frac1{\sqrt3}\mathbb E[
 -UZ_1^2-2w_2Z_1V+2UZ_1V+w_2V^2-UV^2].
\end{aligned}
\tag{24}
\]

The last four terms are \(O(s^7)\) by (17), (23), and Hölder's
inequality. For the first term, (17)--(20) give

\[
\begin{aligned}
s^3U&\longrightarrow
 \frac{2B_*}{A_*\sqrt3}\left(\frac29\right)^2G_1^6,\\
\frac{\mathbb E[UZ_1^2]}{\sqrt3s^9}
&\longrightarrow
\frac{2B_*}{3A_*}
 \left(\frac29\right)^2\left(\frac{1280}{27}\right)^2
 \mathbb E[G_1^{12}]
=\frac{12320}{729}.
\end{aligned}
\tag{25}
\]

The last equality uses \(\mathbb E[G_1^{12}]=10395\), and proves (21).
In particular

\[
L_2\sim\frac{2B_*^2}{3}s_R^{10},\qquad
L_3\ge\frac{C_*^2}{3}s_R^{18}(1+o(1)),\qquad
\frac{L_3}{L_2}\longrightarrow\infty.
\tag{26}
\]

This rebound comes from the actual readout update: correcting the two
transverse residuals changes the already fitted target output through a
large current feature overlap. Changes in the middle matrix contribute at
lower order in (24); they do not cancel the leading term.

## 3. Complement of the learned middle-matrix increment

After the preceding conclusions were frozen, the supervisor requested the
leading lower features and middle-matrix increment for a cross-check of a
separate transport route. The following additional calculation uses only
the fields already derived here; it makes no claim about that route's
transport identity.

In regime (15), the current lower feature span converges, after scaling its
first generator by \(s^{-4}\), to the span of
\(F=(D_1^2,X_2^2,X_3^2)\) in the lower \(L^2\) space. Here
\(D_1\) is independent of \(X_2,X_3\). Direct Gaussian moments give

\[
\mathbb E[D_1^2]=\frac{320}{9},\qquad
\mathbb E[D_1^4]=43520,\qquad
\mathbb E[X_1^2D_1^2]=\frac{640}{3}.
\tag{27}
\]

For example, expansion of (3) gives

\[
\mathbb E[D_1^4]
=\frac{16}{9}\,3\,\frac{400}{3}
 +6\frac43\frac{16}{9}\,105\,\frac{20}{3}
 +\frac{256}{81}\,10395=43520.
\]

Thus the Gram of \(F\), and its pairing with \(X_1^2\), are

\[
\mathcal G_F=
\begin{pmatrix}
43520&320/9&320/9\\
320/9&3&1\\
320/9&1&3
\end{pmatrix},\qquad
\mathbb E[F X_1^2]=\begin{pmatrix}640/3\\1\\1\end{pmatrix}.
\tag{28}
\]

The lower two-by-two block is positive definite and its Schur complement
is \(43520-(320/9)^2/2>0\), so the limiting Gram is invertible. If
\(\Pi_F\) denotes orthogonal projection onto this span, the squared
residual norm is

\[
\begin{aligned}
\|(I-\Pi_F)X_1^2\|_{L^2}^2
&=3-\frac12
 -\frac{(640/3-160/9)^2}{43520-(320/9)^2/2}
 =\frac{4365}{2714},\\
\|(I-\Pi_F)(X_1^2/\sqrt3)\|_{L^2}^2
&=\frac{1455}{2714}>0.
\end{aligned}
\tag{29}
\]

The exact trained-matrix formula gives the leading normalized rank-one
increment

\[
\frac{W_2-W_0}{s^2}
\ \sim\ 
\left(\frac23G_1^3\right)\otimes\left(\frac{X_1^2}{\sqrt3}\right).
\tag{30}
\]

In (30), the tensor denotes the population geometry of a finite-width
outer product divided by \(n\), whose squared Frobenius norm is the product
of the two population squared norms. Its coefficient is \(1-\tau\) at
finite parameters; the other two rank-one terms have coefficients
\(-q\tau\), so they vanish in the stated regime. Since
\(\mathbb E[(2G_1^3/3)^2]=20/3\), the component perpendicular to the
current lower feature span has leading squared-norm coefficient

\[
\frac{20}{3}\frac{1455}{2714}=\frac{4850}{1357}>0.
\tag{31}
\]

The invertible limiting Gram in (28) justifies taking the limit of the
three-dimensional projections. This is a learned-increment statement;
it does not evaluate cross terms with the initialized matrix.

## Claim status and exact remaining gap

**Proved under the supplied finite-program identification:** the explicit
two-step lower and upper representations (4)--(6); the uniform lower bound
(7) and consequent small-step exclusion at large \(R\); the shooting
asymptotics and target roots (18)--(20); and the genuine next-update loss
rebound (21)--(26). A short exact rational-arithmetic check independently
verified the displayed constants. The additional projection calculation
(27)--(31) is exact in the same asymptotic regime. No stochastic experiment
was performed.

**Not proved:** that two updates cannot hit for all larger common steps;
that any analogous obstruction persists uniformly through arbitrarily many
updates; or the universal finite-step hitting claim itself. The asymptotic
family above uses one and the same step for all updates in each trajectory,
with \(R\) fixed before width tends to infinity. The subsequent
\(R\to\infty\) comparison is across admissible fixed-data problems, not an
interchange of width, time, or step limits.

The proposed mechanism “use a nonlinear common-step shot to fit the large
target, then append an update to remove the smaller transverse errors” fails
for this exact family. That does not rule out other common-step choices or
later recoveries. The route is therefore **blocked for the universal claim**,
with a concrete obstruction recorded. Reopening it requires a bound on the
optimized loss over arbitrary iteration counts, or a different shooting
invariant controlling all residual components simultaneously; fixed-step
polynomiality and scalar first-crossing continuity do not supply either.
