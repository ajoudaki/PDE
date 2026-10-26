# Full-gradient creation, historical alignment, and an inverse-rate potential

This scoped route uses only the selected `RESULT.md`, `POTENTIAL_ROUTE.md`,
and `INITIAL_DIRECTION.md`, together with direct differentiation of their
finite network. The conjecture-investigation and canonical-notation
instructions were applied. All derivatives below are derivatives of one
finite polynomial trial step; none assumes a population gradient flow.
The only computation was exact rational Gaussian pairing and finite
principal-minor evaluation. No stochastic experiment was run.

**Status.** There is an explicit, positive candidate with a finite,
data-computable initial value, and an exact finite-Euler contraction test.
Its rate includes all three trained parameter blocks and a genuine
hidden-feature creation term. The required lower bound for that rate at
every reachable step is not proved. The historical cross terms and the
Euler remainder are the precise outstanding controls. Section 7 proves
the local coefficient-four inequality for the trained-middle-layer
contribution at every admissible input geometry, and for the complete
network when the inputs are orthogonal.

## 1. Setup and the full gradient

Preserve the source network and its normalizations:

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\quad z_a^{(2)}=Wh_a^{(1)},\quad
h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\quad f_a=w^\top h_a^{(2)}/n.
\]

There are three unit inputs, no parallel or antiparallel pair, and arbitrary
fixed labels \(y\in\mathbb R^3\). Write \(r=f-y\),
\(R=\|r\|^2=3L\), and \(\tau=2h/3\). On the three parameter blocks use
the inner product

\[
\langle (A,W,w),(\widetilde A,\widetilde W,\widetilde w)\rangle_\mu
=\frac{\langle A,\widetilde A\rangle_F}{n}
 +\langle W,\widetilde W\rangle_F
 +\frac{w^\top\widetilde w}{n}.
\]

Let \(J\) be the derivative of the three outputs in this metric, and let
\(J^*\) be its adjoint. The actual residual-weighted update direction is

\[
g=J^*r=(V,D,u),\qquad
u=\sum_a r_a h_a^{(2)},\quad
D=\frac1n\sum_a r_a\delta_a^{(2)}h_a^{(1)\top},\quad
V=\sum_a r_a\delta_a^{(1)}x_a^\top.
\]

Thus \(\theta^+=\theta-\tau g\), where \(\theta=(A,W,w)\). Set

\[
K=JJ^*,\qquad E=\|g\|_\mu^2=e_A+e_W+e_w=r^\top Kr,
\qquad \kappa=\frac{E}{R}\quad(R>0).
\]

Every object here is first defined at finite width and then passed to its
fixed-finite-program population value. In particular all matrix-reuse
responses are retained. The finite-stage strict positivity of the current
readout Gram proved in `POTENTIAL_ROUTE.md` implies \(E>0\), hence
\(\kappa>0\), at every finite reachable state with \(R>0\).

## 2. A positive potential and its exact Euler increment

For a fixed data-dependent number \(c>0\), consider

\[
\boxed{\quad P=L\exp(c/\kappa).\quad}                         \tag{1}
\]

This is a particular candidate, not a definition through future hitting
times. It uses the full gradient energy rather than only the readout Gram.
It satisfies \(P\ge L\). If the residual is exactly zero, define \(P=0\);
the Euler update then vanishes. At initialization,

\[
Q_{ab}=\frac{11+8C_{ab}^2+8C_{ab}^4}{27},\qquad
\kappa_0=\frac{y^\top Qy}{\|y\|^2},\qquad
P_0=\frac{\|y\|^2}{3}
 \exp\!\left(\frac{c\|y\|^2}{y^\top Qy}\right),             \tag{2}
\]

for \(y\ne0\). This is finite and explicitly determined by the data. The
case \(y=0\) is already fitted. One may also bound (2) by
\(\|y\|^2\exp(c/\lambda_{\min}(Q))/3\).

Whenever \(R^+>0\), the exact logarithmic decrease is

\[
\boxed{\quad
\log\frac{P}{P^+}
=\log\frac{R}{R^+}
 +c\frac{\kappa^+-\kappa}{\kappa\kappa^+}.
\quad}                                                       \tag{3}
\]

Thus an increase of the full tangent rate contributes positively even
when the loss itself decreases slowly. There is no positivity budget to
initialize, and no upper bound on the tangent rate is needed just to
establish \(P\ge L\). A uniform lower bound for (3) is a separate issue.

To expose that issue without taking a time-continuum limit, keep the
current state and direction \(g\) fixed and introduce the trial state
\(\theta(s)=\theta-sg\). The exact output polynomial is

\[
f(s)=f+\sum_{j=1}^7s^jp_j,\qquad p_1=-Kr.
\]

Write

\[
R(s)=R-2sE+\sum_{j=2}^{14}b_js^j,
\qquad
E(s)=E+d_1s+\sum_{j=2}^{26}d_js^j.                            \tag{4}
\]

Here \(E(s)\) is the norm of the **recomputed** gradient at
\(\theta(s)\), not the norm of the frozen direction. Its degree is at
most 26 because the residual has degree at most seven in \(s\), each
output gradient has degree at most six, and their product is squared.
Every coefficient in (4) is an exact finite-program Wick contraction.

Define the directional second-derivative contraction and the tangent
dispersion by

\[
T=-\sum_a r_aD^2f_a[g,g]=-2r^\top p_2,
\qquad
\mathcal V=\frac{\|Kr\|^2}{R}-\kappa^2\ge0.                  \tag{5}
\]

The nonnegativity follows from
\((r^\top Kr)^2\le\|r\|^2\|Kr\|^2\). Differentiating the actual
gradient of \(R/2\) gives

\[
d_1=-2\|Kr\|^2+2T,
\qquad
\left.\frac{d}{ds}\kappa(\theta(s))\right|_{s=0}
=2\left(\frac{T}{R}-\mathcal V\right).                       \tag{6}
\]

For clarity, the Hessian of \(R/2\) is
\(J^*J+\sum_a r_aD^2f_a\); contracting it with \(g\) twice gives
\(\|Kr\|^2-T\), which proves the first identity in (6). The second
uses \(R'(0)=-2E\).

At the actual common step define

\[
\mathcal R_R(\tau)=\sum_{j=2}^{14}b_j\tau^j,\qquad
\mathcal R_E(\tau)=\sum_{j=2}^{26}d_j\tau^j,\qquad
\Xi(\tau)=\mathcal R_E(\tau)-\kappa\mathcal R_R(\tau).
\]

Equations (4)--(6) give the **exact**, untruncated rate increment

\[
\boxed{\quad
\kappa^+-\kappa
=\frac{2\tau(T-R\mathcal V)+\Xi(\tau)}{R^+}.
\quad}                                                       \tag{7}
\]

Using \(-\log(1-z)\ge z\) for \(z<1\) in (3), one obtains

\[
\log\frac{P}{P^+}
\ge
2\tau\left[\kappa+
 \frac{c(T-R\mathcal V)}{R^+\kappa\kappa^+}\right]
-\frac{|\mathcal R_R(\tau)|}{R}
-\frac{c|\Xi(\tau)|}{R^+\kappa\kappa^+}.                    \tag{8}
\]

All denominators are positive at a nonfitting next state; an exactly
fitting next state satisfies the desired contraction automatically.
Equation (8) is a genuine sufficient certificate, with every quantity
computed from the current finite program and the prescribed next Euler
update. It uses no convergence oracle.

For example, a data-dependent \(\lambda>0\) and one common \(\tau>0\)
would prove \(P^+\le e^{-\tau\lambda}P\) if, whenever \(P\ge1/2\),

\[
\kappa+\frac{c(T-R\mathcal V)}{R^+\kappa\kappa^+}\ge\lambda,
\qquad
\frac{|\mathcal R_R(\tau)|}{R}
+\frac{c|\Xi(\tau)|}{R^+\kappa\kappa^+}\le\tau\lambda.       \tag{9}
\]

The requirement really is on the segment \(P\ge1/2\), which can include
states where \(L<1/2\). A bound valid only while \(L\ge1/2\) would not
by itself establish the user's requested potential statement.

## 3. What the productive term contains: both hidden layers and all history

Write \(\theta_h=(A,W)\) and let \(g_h=(V,D)\) be the hidden part of
the actual direction. For an arbitrary readout vector \(z\) and sample
coefficient vector \(q\), define

\[
G_h(z,q)=\nabla_{\mu,h}
 \left(\frac1n\sum_a q_a z^\top h_a^{(2)}\right).
\]

This is the two-block hidden gradient at the **current** hidden weights.
It is bilinear in \(z,q\), and it contains the source's complete backward
propagation through both hidden layers. Put

\[
F=\frac{\|u\|^2}{n}=r^\top Qr,\qquad
v_h=G_h(u,r)=\nabla_{\mu,h}(F/2),
\]

where the residual coefficients are held fixed in this last derivative.
Because the output is linear in the readout, direct differentiation gives

\[
T=-2\langle v_h,g_h\rangle_\mu-\mathcal B,
\qquad
\mathcal B=\frac1n\sum_a r_a
 w^\top D_h^2h_a^{(2)}[g_h,g_h].                              \tag{10}
\]

The first term is the cross term between readout motion and hidden motion.
The second includes the curvature internal to the two hidden layers.

The readout starts at zero, so its exact historical identity is

\[
w_t=-\tau\sum_{s<t}u_s,\qquad
u_s=\sum_a r_{a,s}h_a^{(2),s}.
\]

Substituting into (10) yields

\[
\boxed{\quad
T_t=2\tau\sum_{s<t}
 \langle v_{h,t},G_h^t(u_s,r_t)\rangle_\mu-\mathcal B_t.
\quad}                                                       \tag{11}
\]

This is an actual full-history creation term. In particular,
\(G_h^t(u_s,r_t)\) must **not** be replaced by a past gradient: its
readout is historical, but its hidden Jacobian and residual coefficients
are current. The sum is not automatically a sum of squares.

One can isolate its alignment defect explicitly. Set

\[
\alpha=-\frac{r^\top f}{F},\qquad e=w+\alpha u.
\]

Then \(\langle e,u\rangle/n=0\), and bilinearity gives

\[
T=2\alpha\|v_h\|_\mu^2
 -2\langle v_h,G_h(e,r)\rangle_\mu-\mathcal B.                \tag{12}
\]

If \(\alpha>0\), Young's inequality gives

\[
T\ge\alpha\|v_h\|_\mu^2
 -\frac{\|G_h(e,r)\|_\mu^2}{\alpha}-|\mathcal B|.
\]

Let \(a=\|A\|_F^2/n\). Since \(F\) has degree eight in \(A\),
Euler's homogeneous identity and Cauchy--Schwarz imply
\(\|v_h\|_\mu^2\ge\|v_A\|_F^2/n\ge16F^2/a\). Consequently

\[
\boxed{\quad
T-R\mathcal V\ge
\frac{16\alpha F^2}{a}
-\frac{\|G_h(e,r)\|_\mu^2}{\alpha}
-|\mathcal B|-R\mathcal V.
\quad}                                                       \tag{13}
\]

The quotient version (13) is used only for \(\alpha>0\); the regular
identities (10)--(12) also apply when \(\alpha=0\) or has the other
sign. Formula (13) explains the purpose of the inverse-rate exponential:
a positive creation term quadratic in the tangent scale can produce a
fixed decrease of \(\log P\). It also displays the three quantities that
can destroy that benefit: historical misalignment, hidden curvature, and
residual rotation across distinct tangent eigenvalues.

## 4. Actual first- and second-step coefficients

These computations are along the canonical initialization, with the same
\(\tau\) used at both steps. Let

\[
H_y=\sum_a y_a h_a^{(2),0},\qquad
v_y=G_h^0(H_y,y),
\]

and let \(M_y\) be the hidden tangent matrix at the initial hidden
weights with surrogate readout \(H_y\). Explicitly,

\[
v^\top M_yv=\|G_h^0(H_y,v)\|_\mu^2,\qquad
\beta=\frac{y^\top M_yy}{\|y\|^2}
=\frac{\|v_y\|_\mu^2}{\|y\|^2}>0.
\]

The positivity follows also from
\(\|v_y\|_\mu^2\ge16(y^\top Qy)^2/3\).
Since the first update changes only the readout,

\[
r_1=-(I-\tau Q)y,\qquad K_1=Q+\tau^2M_y                  \tag{14}
\]

are exact. In particular, if \(Qy=\lambda y\) and the residual is
nonzero,

\[
\kappa_1=\lambda+\beta\tau^2,
\quad
\frac{P_1}{P_0}
=(1-\tau\lambda)^2
 \exp\!\left[c\left(\frac1{\lambda+\beta\tau^2}
                         -\frac1\lambda\right)\right].     \tag{15}
\]

For \(0<\tau\lambda<2\), the feature-creation term strictly improves
the first-step contraction factor, unless the step already fits exactly.

Let \(DQ_y\) denote the derivative of the readout Gram when the hidden
weights move in direction \(v_y\). Then

\[
v^\top DQ_yv=2\langle G_h^0(H_v,v),v_y\rangle_\mu,
\qquad y^\top DQ_yy=2\|v_y\|_\mu^2.
\]

The actual second hidden state is
\(\theta_{h,2}=\theta_{h,0}+\tau^2v_y+O(\tau^3)\), and
\(w_2=2\tau H_y-\tau^2H_{Qy}\) exactly. It follows that

\[
K_2=Q+\tau^2(DQ_y+4M_y)+O(\tau^3),\qquad
r_2=-y+2\tau Qy-\tau^2Q^2y+O(\tau^3).                       \tag{16}
\]

For an initial eigenvector label this gives

\[
\kappa_2=\lambda+6\beta\tau^2+O(\tau^3),\qquad
\kappa_2-\kappa_1=5\beta\tau^2+O(\tau^3).                   \tag{17}
\]

For arbitrary labels define \(m_j=y^\top Q^jy/\|y\|^2\). Expanding
the actual ratios in (14)--(16), rather than assuming the residual keeps
its initial direction, gives

\[
\begin{aligned}
\kappa_1={}&m_1-2\tau(m_2-m_1^2)
 +\tau^2(4m_1^3-5m_1m_2+m_3+\beta)+O(\tau^3),\\
\kappa_2={}&m_1-4\tau(m_2-m_1^2)
 +\tau^2(16m_1^3-22m_1m_2+6m_3+6\beta)+O(\tau^3).
\end{aligned}                                                \tag{18}
\]

Therefore the full tangent rate need not initially increase. For the
admissible example \(C=I_3\), \(y=(1,0,0)\), one has

\[
m_1=1,\qquad m_2-m_1^2=\frac{242}{729},\qquad
\beta=\frac{380}{9},
\]

so \(\kappa_1=1-484\tau/729+O(\tau^2)\) and
\(\kappa_2=1-968\tau/729+O(\tau^2)\).
Here the hidden-gradient contributions to \(\beta\) are
\(e_W=20/3\) and \(e_A=320/9\), obtained directly from the sixth
Gaussian moments. These signs concern a changing residual Rayleigh
quotient; they do not imply that \(K_1-Q\) or \(K_2-K_1\) is indefinite.

At the initial state, (6) gives \(T_0=0\) and
\(\mathcal V_0=m_2-m_1^2\). Thus

\[
\left.\frac{d}{ds}\log P(\theta_0-sg_0)\right|_{s=0}
=-2m_1+\frac{2c(m_2-m_1^2)}{m_1^2}.
\]

Choosing \(0<c<m_1^3/(m_2-m_1^2)\) when the denominator is positive
does certify local first-step decrease. When it vanishes, (15) gives the
stronger explicit statement. Neither choice supplies an all-step bound.

## 5. Exact initial full-matrix test

The stronger possible initial inequality
\(DQ_y+3M_y\succeq0\), which would make the leading coefficient of
\(K_2-K_1\) nonnegative, survives the following bounded exact tests.
It is not proved here.

For reproducibility, its entire contraction can be evaluated without
expanding the step-two program. Put
\(S_{ab}=(1+2C_{ab}^2)/3\) and define

\[
\begin{aligned}
\alpha_{ac}(p)&=\frac23\left(\mathbf1_{a=c}\sum_jp_j
                                     +2p_cS_{ac}\right),\\
T_{ab}(p,z)&=\frac49\sum_{c,d}p_cz_d\,
 \operatorname{Wick}_S[G_aG_bG_c^2G_d^2].
\end{aligned}
\]

Direct use of the initialized backward response gives

\[
\begin{aligned}
&\langle G_h^0(H_p,q),G_h^0(H_z,s)\rangle_\mu\\
&=\sum_{a,b}q_as_b\left[
 \left(S_{ab}+\frac43C_{ab}^2\right)T_{ab}(p,z)
 +\frac49C_{ab}\sum_{c,d}\alpha_{ac}(p)\alpha_{bd}(z)
       \operatorname{Wick}_C[X_aX_bX_c^2X_d^2]\right].         \tag{19}
\end{aligned}
\]

Formula (19) includes both trained hidden matrices and the Gaussian-reuse
response. Substitution yields all entries of \(DQ_y\) and \(M_y\).
For \(C=I_3\), \(y=(1,-3,-3)\), it gives

\[
(DQ_y)_{11}=-72,\qquad (M_y)_{11}=\frac{3412}{27},
\]

yet

\[
DQ_y+3M_y=
\begin{pmatrix}
2764/9&4804/27&4804/27\\
4804/27&671620/243&110308/243\\
4804/27&110308/243&671620/243
\end{pmatrix}\succ0.                                        \tag{20}
\]

Indeed the antisymmetric last-coordinate eigenvalue is
\(561312/243>0\); on the symmetric subspace the first diagonal is
positive and the two-by-two determinant is
\(2022778496/2187>0\).

All principal minors were evaluated with rational arithmetic for every
nonzero integer label in \([-3,3]^3\) at \(C=I_3\). They were also
evaluated for every nonzero integer label in \([-2,2]^3\) at each of six
fixed rational geometries: equicorrelation \(1/2,-2/5,99/100\);
the planar Gram with off-diagonal entries \((3/5,-3/5,7/25)\);
the planar Gram with off-diagonal entries
\((99/101,99/101,9401/10201)\); and the Gram with off-diagonal
entries \((9/10,0,0)\). No negative principal minor occurred. This is
finite exact evidence, not a universal positivity proof or an all-step
invariant. In particular the nonorthogonal planar tests do not remove the
need for a general argument.

A simple attempted sum-of-squares proof fails. Write
\(H_{ij,kl}=\langle G_h^0(H_{e_i},e_j),
G_h^0(H_{e_k},e_l)\rangle_\mu\). The direct matrix on the nine
monomials \(y_iv_j\) has entries
\(3H_{ij,kl}+H_{jl,ik}+H_{lj,ki}\). At \(C=I_3\) this symmetric
matrix is indefinite: exact elimination has eight positive pivots and
last pivot \(-635989063160/3025502361\). This defeats only that direct
Gram representation; the monomials satisfy rank-one relations, so it is
not a counterexample to \(DQ_y+3M_y\succeq0\).

## 6. The exact remaining gap

Equations (1)--(13) do not establish a fixed contraction factor. They
replace an unexplained feature-learning benefit by the exact quantity
\(T-R\mathcal V\) and separate its productive term from its defects.
No supplied result bounds those defects by the positive term along every
canonical reachable state. In particular, the history in (11) can have
cross terms of either sign, and no invariant forcing \(\alpha>0\) has
been established.

The Euler issue is stronger for this candidate than for the loss alone:
the gradient-energy polynomial has degree 26, and the inverse-rate
potential divides its remainder by \(R^+\kappa\kappa^+\). Finite Wick
computability does not bound these expressions uniformly in the step
number. Second-moment norm balances do not control the required higher
moments by themselves.

There is also a useful diagnostic against a state-independent shortcut.
Consider the off-trajectory states with \(w=0\), initial \(W\), and
\(A\) scaled by \(\varepsilon>0\). Then
\(\kappa=\varepsilon^8m_1\),
\(\mathcal V=\varepsilon^{16}(m_2-m_1^2)\), and \(T=0\).
For labels with \(m_2>m_1^2\), the trial logarithmic derivative of (1) is

\[
-2\varepsilon^8m_1+
 \frac{2c(m_2-m_1^2)}{m_1^2}>0
\]

for sufficiently small \(\varepsilon\). These states are not asserted
to be reachable from the prescribed initialization. They show why a
generic polynomial-state inequality cannot certify this candidate:
the missing argument must exploit canonical reachability.

The route therefore supplies a concrete candidate, its finite initial
bound, its exact one-step inequality, and a computable full-history
creation term. A proof still needs reachable-state bounds of the form
(9), or a stronger structural identity that implies them. The universal
initial full-matrix positivity question is distinct. The following local
extension proves two special statements and gives a finite factorization
criterion for the remaining general question.

## 7. Local structural extension: two proved coefficient-four inequalities

This extension concerns only the leading initialization coefficient
\(DQ_y+4M_y\), not all-step contraction. The rigorous-math instructions
were also applied. No finite scan is used as a proof.

### 7.1 The trained-middle-layer contribution for arbitrary input geometry

Write \(DQ_y^{(W)}\) and \(M_y^{(W)}\) for the contributions obtained
by taking the hidden inner products only in the \(W\) block. Then

\[
DQ_y^{(W)}+4M_y^{(W)}\succeq0                              \tag{21}
\]

for every admissible \(C\) and every label vector \(y\).

Here is a proof. Let \(G\sim N(0,S)\) be the initialized upper
preactivation vector. For a direction \(v\), put
\(H_v(G)=\sum_a v_aG_a^2/\sqrt3\), and define \(H_y\) similarly.
The middle-layer rank-one gradient formula gives

\[
\begin{aligned}
v^\top M_y^{(W)}v
 &=\mathbb E[H_y^2\,\nabla_GH_v^\top S\nabla_GH_v],\\
v^\top DQ_y^{(W)}v
 &=2\mathbb E[H_vH_y\,\nabla_GH_v^\top S\nabla_GH_y].
\end{aligned}                                                \tag{22}
\]

Whiten \(G=S^{1/2}Z\), where \(Z\) has at most three independent
standard Gaussian coordinates. Write the resulting quadratic forms as
\(\mathsf f(Z)=Z^\top VZ\) and \(\mathsf g(Z)=Z^\top YZ\),
with \(V,Y\) symmetric; the factors \(1/\sqrt3\) are included in
these matrices. Thus the right sides of (22) are

\[
M=\mathbb E[\mathsf g^2\|\nabla\mathsf f\|^2],\qquad
D=2\mathbb E[\mathsf f\mathsf g\,
                   \nabla\mathsf f^\top\nabla\mathsf g].
\]

Set \(M'=\mathbb E[\mathsf f^2\|\nabla\mathsf g\|^2]\).
Cauchy--Schwarz gives \(D\ge-2\sqrt{MM'}\). We will prove
\(M'\le4M\).

For that purpose define

\[
\begin{gathered}
a=\operatorname{tr}V,\quad b=\operatorname{tr}Y,\quad
p=\operatorname{tr}V^2,\quad q=\operatorname{tr}Y^2,\\
u=\operatorname{tr}(V^2Y),\quad
z=\operatorname{tr}(VY^2),\quad
w=\operatorname{tr}(V^2Y^2)=\|VY\|_F^2\ge0.
\end{gathered}
\]

Pairing the six Gaussian coordinates in the two expectations yields

\[
\frac M4=p(b^2+2q)+4bu+8w,
\qquad
\frac{M'}4=q(a^2+2p)+4az+8w.                                \tag{23}
\]

The first expression satisfies

\[
\frac M4
=\|bV+2VY\|_F^2+2pq+4w\ge2pq+4w.
\]

If \(q=0\), then \(Y=0\) and the claim is immediate. Otherwise,
\(z^2\le qw\), by applying Cauchy--Schwarz to \(Y\) and \(VY\).
Since the matrix dimension is at most three, \(a^2\le3p\). Hence

\[
\begin{aligned}
\frac{M'}4
&\le 2a^2q+2pq+12w\\
&\le8pq+12w
\le4(2pq+4w)
\le M.
\end{aligned}
\]

The first inequality uses
\(4az\le a^2q+4z^2/q\le a^2q+4w\).
Thus \(M'\le4M\), and
\(D+4M\ge-2\sqrt{MM'}+4M\ge0\), proving (21).

This proof includes the trained \(W\) block exactly. It does not cover
the first-layer backward source or its Gaussian-reuse response. Those
terms cannot be silently absorbed into the metric \(S\) in (22).

### 7.2 An explicit algebraic criterion for the complete inequality

The complete tensor in (19) gives a finite sufficient factorization test
for either coefficient \(\eta=3\) or \(\eta=4\). Let \(e_i\) be
the coordinate vectors of \(\mathbb R^3\) and define

\[
H_{ij,kl}
=\langle G_h^0(H_{e_i},e_j),G_h^0(H_{e_k},e_l)\rangle_\mu.
\]

On the nine coordinates of a matrix \(Z=(Z_{ij})\), define the symmetric
matrix \(A_\eta(C)\) by

\[
(A_\eta)_{ij,kl}
=\eta H_{ij,kl}+H_{jl,ik}+H_{lj,ki}.                         \tag{24}
\]

For \(Z=yv^\top\), direct substitution gives

\[
\operatorname{vec}(Z)^\top A_\eta(C)\operatorname{vec}(Z)
=v^\top(DQ_y+\eta M_y)v.                                    \tag{25}
\]

For every \(i<k\) and \(j<l\), let \(N_{ik;jl}\) be the symmetric
matrix representing the quadratic polynomial
\(Z_{ij}Z_{kl}-Z_{il}Z_{kj}\). More explicitly, it has entries
\(+1/2\) at \(((i,j),(k,l))\) and its transpose, entries
\(-1/2\) at \(((i,l),(k,j))\) and its transpose, and zeros elsewhere.
There are nine such matrices. Every rank-one \(Z\) annihilates these
quadratic forms. Consequently, any coefficients \(\lambda_{ik;jl}(C)\)
for which

\[
A_\eta(C)+\sum_{i<k,\ j<l}\lambda_{ik;jl}(C)N_{ik;jl}
\succeq0                                                     \tag{26}
\]

prove the desired inequality at that \(C\).

This is an explicit nine-by-nine semidefinite factorization criterion
with nine scalar corrections, all coefficients given by the finite
sixth-moment formula (19). It is sufficient for the inequality, not an
assertion that every nonnegative biquadratic form admits such a sum of
squares. A universal proof through this route must exhibit coefficients
in (26), or an equivalent factorization, for every admissible \(C\).
The initial Gaussian-mobility match alone has not supplied those
coefficients for the first-layer response.

### 7.3 Complete coefficient-four positivity when \(C=I_3\)

For orthogonal inputs there is an exact certificate for all labels and
directions, stronger than the finite checks in Section 5:

\[
DQ_y+4M_y\succ0\qquad\text{for every }y\ne0.                 \tag{27}
\]

To prove it, modify the quadratic form (24) at \(\eta=4\) by

\[
\operatorname{vec}(Z)^\top\widetilde A_4\operatorname{vec}(Z)
:=\operatorname{vec}(Z)^\top A_4\operatorname{vec}(Z)
-18\sum_{i<j}(Z_{ii}Z_{jj}-Z_{ij}Z_{ji}),                    \tag{28}
\]

This is an instance of (26), and the modification vanishes for
\(Z=yv^\top\).
The following exact congruence proves \(\widetilde A_4\succ0\).

Use the nine-dimensional matrix basis consisting of \(I\), the matrix
\(O\) with zero diagonal and off-diagonal entries one, the skew matrix
\(T\) with \(T_{12}=T_{23}=T_{31}=1\), and six further matrices.
For \(a=(1,-1,0)\) and \(b=(1,1,-2)\), these are

\[
\begin{aligned}
D(a)_{ij}&=\mathbf1_{i=j}a_i,&
E(a)_{ij}&=\begin{cases}a_k,&i\ne j,\ \{i,j,k\}=\{1,2,3\},\\
0,&i=j,\end{cases}&
F(a)_{ij}&=a_i-a_j,
\end{aligned}
\]

and the same three matrices with \(b\) in place of \(a\).
They form a basis: the diagonal, symmetric off-diagonal, and
skew-symmetric subspaces are each spanned by the corresponding three
listed matrices.

Substituting (19) into (24)--(28), the matrix of this quadratic form in
the ordered basis
\((I,O,T,D(a),E(a),F(a),D(b),E(b),F(b))\) is exactly

\[
\operatorname{diag}(B_0,26/9,B_1,3B_1),
\]

where

\[
B_0=\frac1{81}
\begin{pmatrix}66386&48208\\48208&37046\end{pmatrix},
\qquad
B_1=\frac1{243}
\begin{pmatrix}
118294&-37504&-80640\\
-37504&31276&32256\\
-80640&32256&100476
\end{pmatrix}.                                               \tag{29}
\]

Both blocks are positive definite. The determinant of the unscaled
two-by-two block is \(135324492>0\), and its first diagonal is
positive. The leading principal minors of the unscaled three-by-three
block are
\(118294\), \(2293213128\), and \(99057168778464\), all positive.
This establishes the positive definite congruence, so (25) and the
rank-one cancellation in (28) prove (27).

All entries of (29), their zero cross blocks, and the displayed integer
minors were evaluated with exact rational arithmetic. They are a finite
algebraic certificate applying to every \(y,v\), rather than a label
scan. In particular, for fixed nonzero labels and orthogonal inputs,
the leading coefficient of \(K_2-Q\) is positive definite. This does not
prove the coefficient-three statement about \(K_2-K_1\), and neither
statement supplies an invariant at later training steps.

The outstanding local question is now precise: prove or disprove (26),
or the weaker rank-one positivity (25), for \(\eta=3\) or \(4\) and
general admissible \(C\). The two results (21) and (27) do not settle
that question or the original all-step potential requirement.
