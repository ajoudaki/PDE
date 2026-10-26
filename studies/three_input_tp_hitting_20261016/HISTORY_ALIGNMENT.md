# A full-history comparator potential and its exact alignment gap

**Status.** This route constructs a finite, nonoracle potential using all three
parameter histories, proves its exact increment, and gives a conditional
constant-factor contraction theorem. The missing condition is a signed
reachable-history alignment estimate together with control of the exact Euler
remainder. Neither condition is proved uniformly up to hitting. Thus this note
does not prove the requested hitting theorem. It does remove the need for a
uniform lower bound on the current readout Gram from this particular route.
The general favorable-alignment sign is **false**: the final local test below
gives admissible planar inputs and fixed labels for which the first nonlinear
historical-work contribution is positive at arbitrarily small common step.

The scientific inputs are precisely the selected explicit-geometry `RESULT.md`
and this study's `INITIAL_DIRECTION.md` and `POTENTIAL_ROUTE.md`. No other route
or study findings were read. The research and canonical-notation skills,
including the neural-network conventions, were applied. The finite Wick
calculations below use exact rational arithmetic; no stochastic experiment or
continuous-time replacement is used.

## Canonical model and a fixed interpolating comparator

There are three unit inputs \(x_a\in\mathbb R^3\), with
\(C_{ab}=x_a^\top x_b\) and \(|C_{ab}|<1\) for distinct samples. Labels
\(y\in\mathbb R^3\) are fixed. The finite network and loss are

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\quad z_a^{(2)}=Wh_a^{(1)},\quad
h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\quad f_a=w^\top h_a^{(2)}/n,\qquad L=\|f-y\|^2/3.
\]

Initialization is the source's independent Gaussian \(A_0,W_0\), with
\(w_0=0\). Put \(r_t=f_t-y\) and \(\tau=2h/3\). The simultaneous updates
are

\[
\begin{aligned}
w_{t+1}&=w_t-\tau\sum_a r_{a,t}h_a^{(2),t},\\
W_{t+1}&=W_t-\frac\tau n\sum_a r_{a,t}
                 \delta_a^{(2),t}h_a^{(1),t\top},\\
A_{t+1}&=A_t-\tau\sum_a r_{a,t}\delta_a^{(1),t}x_a^\top,
\end{aligned}
\]

where
\(\delta_a^{(2)}=2wz_a^{(2)}/\sqrt3\) and
\(\delta_a^{(1)}=2z_a^{(1)}(W^\top\delta_a^{(2)})/\sqrt3\).
Capital field letters denote the exact population coordinates from the source.
Every statement below is for a fixed finite Euler program before taking
\(n\to\infty\); passage to its population pairings is justified by that source.

Define the initial readout Gram and an initial-feature comparator by

\[
Q_{0,ab}=\frac{11+8C_{ab}^2+8C_{ab}^4}{27},\qquad
q=Q_0^{-1}y,\qquad
u_*=\sum_aq_aH_a^{(2),0},\qquad
B=y^\top Q_0^{-1}y.
\tag{1}
\]

Here \(u_*\) is a fixed upper-neuron random variable, not an evolving
readout. It is computed from initialization and the given labels. It satisfies

\[
\mathbb E_2[u_*H_a^{(2),0}]=y_a,
\qquad \mathbb E_2[u_*^2]=B<\infty.
\tag{2}
\]

The inverse exists also for planar inputs: the matrices
\(x_ax_a^\top\) are linearly independent for three distinct input lines, by
the rank-one versus rank-two argument in `POTENTIAL_ROUTE.md`. Their Gram is
\(C\odot C\succ0\). Since
\(Q_0=(11\mathbf1\mathbf1^\top+8C\odot C+8(C\odot C)\odot(C\odot C))/27\),
it is positive definite. The finite-network comparator
\(u_{*,n}=\sum_aq_ah_a^{(2),0}\) interpolates in the population limit;
exact finite-width interpolation is not asserted or needed.

## The proposed potential retains all parameter histories

Use the mobility-compatible parameter distance to the fixed comparator
\((A_0,W_0,u_*)\):

\[
\begin{aligned}
D_t={}&\mathbb E_2[(w_t-u_*)^2]
  +\lim_{n\to\infty}\frac{\|A_t-A_0\|_F^2}{n}
  +\lim_{n\to\infty}\|W_t-W_0\|_F^2,\\
c&=\frac1{16(1+B)},\qquad P_t=L_t+cD_t.
\end{aligned}
\tag{3}
\]

All three distance terms are nonnegative and finite at each finite program.
Unlike an unrenormalized middle-matrix norm, the last term has a finite limit:
the difference is a finite sum of the source's trained rank-one updates.
In particular

\[
P_t\ge L_t,\qquad D_0=B,\qquad
P_0=\|y\|^2/3+\frac{B}{16(1+B)}.
\tag{4}
\]

The construction is causal and uses no future losses or unknown hitting time.
Its full-history content can be displayed explicitly. For past times \(s,t\),
define the mixed Gram blocks

\[
\begin{aligned}
Q_{ab}(s,t)&=\mathbb E_2[H_a^{(2),s}H_b^{(2),t}],\\
K^A_{ab}(s,t)&=C_{ab}\mathbb E_1[
                  \Delta_a^{(1),s}\Delta_b^{(1),t}],\\
K^W_{ab}(s,t)&=\mathbb E_2[\Delta_a^{(2),s}\Delta_b^{(2),t}]
                  \mathbb E_1[H_a^{(1),s}H_b^{(1),t}],\\
K(s,t)&=Q(s,t)+K^A(s,t)+K^W(s,t).
\end{aligned}
\tag{5}
\]

The product defining \(K^W\) is exactly the normalized rank-one update
inner product, not a replacement of the forward or backward fields by fresh
independent features. The complete block matrix is a Gram, whereas an
individual block with \(s\ne t\) need not be symmetric or positive
semidefinite. Telescoping all three parameter updates gives

\[
D_t=B+2\tau\sum_{s<t}r_s^\top Q(s,0)q
       +\tau^2\sum_{s,u<t}r_s^\top K(s,u)r_u.
\tag{6}
\]

This is a scalar expression in the entire historical geometry. Its
nonnegativity comes from (3), rather than a claimed sign for its individual
cross-time terms.

## Exact increment and the signed term that matters

The fixed comparator's current interpolation error is

\[
\varepsilon_{a,t}=\mathbb E_2[u_*H_a^{(2),t}]-y_a.
\tag{7}
\]

Define the tangent energy and the signed historical work by

\[
\begin{aligned}
E_t&=r_t^\top K(t,t)r_t,\\
M_t&=r_t^\top\varepsilon_t+
  \tau\sum_{s<t}r_s^\top\bigl(K^A(s,t)+K^W(s,t)\bigr)r_t.
\end{aligned}
\tag{8}
\]

Then the exact identity is

\[
\boxed{D_{t+1}-D_t
 =-2\tau\|r_t\|^2+2\tau M_t+\tau^2E_t.}
\tag{9}
\]

For the readout term, expanding its squared norm gives

\[
\begin{aligned}
\mathbb E_2[(w_{t+1}-u_*)^2-(w_t-u_*)^2]
 &=-2\tau r_t^\top(f_t-y-\varepsilon_t)
       +\tau^2r_t^\top Q(t,t)r_t\\
 &=-2\tau\|r_t\|^2+2\tau r_t^\top\varepsilon_t
       +\tau^2r_t^\top Q(t,t)r_t.
\end{aligned}
\]

Each hidden displacement equals minus \(\tau\) times its accumulated
gradient updates. Its norm expansion therefore adds the corresponding
\(2\tau^2\sum_{s<t}r_s^\top K^\ell(s,t)r_t\) cross term and
\(\tau^2r_t^\top K^\ell(t,t)r_t\) diagonal term. This proves (9), with
the past-current signs intact.

The source also supplies the exact loss expansion

\[
L_{t+1}-L_t=-\frac{2\tau}{3}E_t+\mathcal R_t,
\qquad \mathcal R_t=\sum_{j=2}^{14}c_{j,t}\tau^j,
\tag{10}
\]

where the coefficients are evaluated at the actual current state, with the
current update direction held fixed while expanding the trial step.
Consequently the proposed potential has the exact increment

\[
\boxed{P_{t+1}-P_t
 =-\frac{2\tau}{3}E_t+\mathcal R_t
   -2c\tau\|r_t\|^2+2c\tau M_t+c\tau^2E_t.}
\tag{11}
\]

No uniform positive lower bound on \(Q(t,t)\) was used: the direct residual
term in (9) comes from a fixed interpolating comparator.

## Why this would give the requested contraction

Here is a precise conditional theorem, not an established invariant.
Suppose one common \(\tau>0\), depending only on the dataset, satisfies
\(\tau<8/(21c)\) and the following two inequalities at every actual
pre-hitting state with \(P_t\ge1/2\):

\[
2M_t+\tau E_t\le\|r_t\|^2,
\qquad
\mathcal R_t\le\frac{\tau}{3}E_t.
\tag{12}
\]

The first inequality and (9) give
\(D_{t+1}\le D_t-\tau\|r_t\|^2\), hence \(0\le D_t\le B\) before
hitting. The second gives \(L_{t+1}-L_t\le-\tau E_t/3\). Therefore

\[
P_{t+1}-P_t\le-c\tau\|r_t\|^2=-3c\tau L_t.
\]

Since \(cD_t<1/16\), the condition \(P_t\ge1/2\) implies
\(L_t\ge7/16\) and \(P_t\le(8/7)L_t\). It follows that

\[
P_{t+1}\le\rho P_t,\qquad
\rho=1-\frac{21}{8}c\tau\in(0,1).
\tag{13}
\]

Thus (12), on that same fixed-step trajectory, would prove finite hitting
from the explicit initial bound (4). This argument does not require
\(D_t\) to vanish at every interpolating state: its coefficient was chosen
so that the entire remaining distance contributes less than \(1/16\).
It does not replace (12) by a future-loss sum or a horizon-dependent choice
of \(\tau\).

## The feature drift includes both layer histories and matrix reuse

Equation (7) is not a frozen-feature approximation. To expose its dependence,
write the source's upper forward field at time \(t\ge1\) as

\[
Z_a^{(2),t}=G_{a,t}+\sum_{s=1}^{t-1}\sum_b
                 \Gamma_{ab}^{s,t}\Delta_b^{(2),s},
\]

with the exact coefficients

\[
\Gamma_{ab}^{s,t}=
 \mathbb E_1[\partial_{T_{b,s}}H_a^{(1),t}]
 -\tau r_{b,s}\mathbb E_1[H_b^{(1),s}H_a^{(1),t}].
\tag{14}
\]

Formal source derivatives hold all deterministic coefficients fixed. Each
expectation denotes the source's finite Wick sum. The first term is the
Gaussian-reuse response; the second is the trained rank-one matrix action.
The new source covariance is
\(\mathbb E[G_{a,t}G_{b,u}]=
\mathbb E_1[H_a^{(1),t}H_b^{(1),u}]\), so it also contains the complete
lower feature history. Substitution in (7) yields

\[
\begin{aligned}
\varepsilon_{a,t}={}&\frac1{\sqrt3}\mathbb E_2[u_*G_{a,t}^2]-y_a\\
&+\frac2{\sqrt3}\sum_{s,b}\Gamma_{ab}^{s,t}
       \mathbb E_2[u_*G_{a,t}\Delta_b^{(2),s}]\\
&+\frac1{\sqrt3}\sum_{s,b,u,d}\Gamma_{ab}^{s,t}\Gamma_{ad}^{u,t}
       \mathbb E_2[u_*\Delta_b^{(2),s}\Delta_d^{(2),u}].
\end{aligned}
\tag{15}
\]

These sums use \(1\le s,u<t\). In particular, positive semidefiniteness
of the historical Gram does not assign a sign to
\(r_t^\top\varepsilon_t\), to the mixed blocks in (8), or to their
sum. Dropping either term of (14) would change the actual mechanism.

## An explicit favorable test at the first hidden update

At times zero and one, \(\varepsilon_t=0\) and the hidden displacements
vanish. Hence \(M_0=M_1=0\). At time zero, both inequalities in (12) hold
whenever \(\tau\le1/\lambda_{\max}(Q_0)\). For any fixed nonzero labels,
they also hold at time one for sufficiently small \(\tau>0\), by the
finite polynomial formulas. This is only a finite-stage statement.

There is a more informative signed calculation for \(C=I_3\). At
initialization put \(H_v=\sum_a v_aG_a^2/\sqrt3\). For a readout \(H_v\),
the source's upper backward field is

\[
\Delta_a^{(2)}[v]=\frac23G_a\sum_i v_iG_i^2,
\qquad
\alpha_{ac}[v]=\frac23\left(\mathbf1_{a=c}\sum_i v_i+2v_cS_{ac}\right),
\]

where \(S_{aa}=1,S_{ab}=1/3\) for \(a\ne b\). Define the two hidden
gradient directions with residual coefficients \(y\) and readout \(H_v\)
by

\[
V[y,v]=\sum_a y_a\delta_a^{(1)}[v]x_a^\top,
\qquad
D[y,v]=\frac1n\sum_a y_a\delta_a^{(2)}[v]h_a^{(1)\top}.
\]

As in `INITIAL_DIRECTION.md`, the first hidden motion is
\((A_2-A_0,W_2-W_0)=\tau^2(V[y,y],D[y,y])+O(\tau^3)\).
Differentiating the fixed comparator's output, rather than moving the
comparator with the features, gives

\[
y^\top\varepsilon_2=\tau^2\mathcal C(y)+O(\tau^3),\qquad
\mathcal C(y)=\lim_{n\to\infty}
 \left\{\frac{\langle V[y,q],V[y,y]\rangle_F}{n}
              +\langle D[y,q],D[y,y]\rangle_F\right\}.
\tag{16}
\]

Here \(q=(27/16)y-(297/784)(\sum_a y_a)\mathbf1\). Both the random
transpose source and its Gaussian-reuse response contribute to the first
inner product. Explicitly, if

\[
U_{ab}=\frac49\sum_{i,j}q_i y_j
       \operatorname{Wick}_S[G_aG_bG_i^2G_j^2],
\]

then

\[
\begin{aligned}
\mathcal C(y)={}&\sum_{a,b}y_ay_bS_{ab}U_{ab}
 +\frac43\sum_a y_a^2U_{aa}\\
&+\frac49\sum_{a,c,d}y_a^2\alpha_{ac}[q]\alpha_{ad}[y]
       \operatorname{Wick}_{I_3}[X_a^2X_c^2X_d^2].
\end{aligned}
\tag{17}
\]

Evaluation gives the symmetric quartic

\[
\begin{aligned}
\mathcal C(y)={}&\frac{6500}{147}\sum_a y_a^4
 +\frac{614}{49}\sum_{a\ne b}y_a^3y_b
 +\frac{3412}{441}\sum_{a<b}y_a^2y_b^2\\
&-\frac{656}{441}y_1y_2y_3(y_1+y_2+y_3).
\end{aligned}
\tag{18}
\]

The elementary weighted arithmetic-geometric mean inequalities imply
\(\sum_{a\ne b}|y_a^3y_b|\le2\sum_a y_a^4\) and
\(|y_1y_2y_3(y_1+y_2+y_3)|\le\sum_a y_a^4\). Consequently

\[
\mathcal C(y)\ge\frac{7792}{441}\sum_a y_a^4>0
\quad\text{for }y\ne0.
\tag{19}
\]

For reproducibility, (17) is a quartic symmetric in the three labels. Its
values at \((1,0,0),(1,1,0),(1,-1,0),(1,1,1)\), computed by rational Wick
pairing, are respectively
\(6500/147,53464/441,640/9,33308/147\); these determine the four
coefficients in (18). At \((1,-3,-3)\) its value is \(1369820/147\).

Since \(r_2=-y+O(\tau)\), this proves
\(r_2^\top\varepsilon_2=-\tau^2\mathcal C(y)+O(\tau^3)\).
The hidden mixed-block contribution in (8) is only \(O(\tau^3)\):
both nonzero backward fields are \(O(\tau)\), and (8) has another
factor \(\tau\). Thus

\[
M_2=-\tau^2\mathcal C(y)+O(\tau^3)<0
\]

for each fixed nonzero \(y\) and sufficiently small \(\tau>0\).
This is a genuine favorable test of the historical comparator, including
both trained hidden layers. It is not an all-time sign theorem.

## A reachable test that prevents assuming favorable alignment

Even for \(C=I_3\), a favorable sign cannot be asserted for every step
size and label scale merely from Gram positivity. Take
\(y=a\mathbf1\), \(a>0\), and let
\(\lambda=49/27\) be the common-direction eigenvalue of \(Q_0\).
Fix any \(\tau\) with \(0<\tau\lambda<1\), and put
\(d=1-\tau\lambda\). The exact first residual is
\(r_1=-ad\mathbf1\), and the next readout is

\[
w_2=\tau a(1+d)H_{\mathbf1}
    =k u_*,\qquad k=\tau\lambda(2-\tau\lambda)=1-d^2\in(0,1).
\tag{20}
\]

The hidden step is exactly

\[
A_2=A_0+sV[\mathbf1,\mathbf1],\quad
W_2=W_0+sD[\mathbf1,\mathbf1],\qquad s=\tau^2a^2d>0.
\tag{21}
\]

Keeping these initial directions fixed, \(H_b^{(2),2}\) is a polynomial
of degree six in \(s\) with a nonnegative nonzero leading coefficient.
For clarity, the leading preactivation for sample \(b\) is
\(s^3D[\mathbf1,\mathbf1](V[\mathbf1,\mathbf1]x_b)^2/\sqrt3\).
Its population coefficient is a positive linear combination of the
\(\Delta_c^{(2)}[\mathbf1]\): the coefficients are lower expectations
of \(H_c^{(1),0}(V[\mathbf1,\mathbf1]x_b)^2/\sqrt3\), which are
strictly positive. The combination is nonzero because
\(\Delta_c^{(2)}[\mathbf1]=(2/3)G_c\sum_jG_j^2\) and \(S\succ0\).
Squaring and pairing with \(H_{\mathbf1}>0\) almost surely proves that
the leading coefficient in its comparator prediction is strictly positive.

Permutation symmetry therefore gives
\(\varepsilon_2=e(a)\mathbf1\), with \(e(a)/a\to+\infty\) as
\(a\to\infty\). Equation (20) gives the exact identity

\[
r_2=k\varepsilon_2-(1-k)y.
\tag{22}
\]

Thus \(r_2^\top\varepsilon_2>0\) for all sufficiently large \(a\).
These are actual reachable states, and \(L_0=a^2,L_1=a^2d^2\) both
exceed \(1/2\) for large \(a\). The first condition in (12) already
fails at time one for sufficiently large \(a\): there \(M_1=0\), but
the hidden part of \(E_1\) grows like \(\tau^2a^4\), whereas
\(\|r_1\|^2\) grows like \(a^2\). Also \(L_2\) grows like a positive
constant times \(a^{26}\), so this potential cannot contract at that
step for a fixed label-independent \(\tau\).

This test rules out an unconditional historical-comparator sign argument
and a label-independent step. It does **not** refute the requested theorem,
which permits the common step to depend on the fixed labels. It also does
not establish that the complete \(M_2\) is positive: the hidden
past-current terms in (8) must still be retained.

## General geometry: an adverse local sign at every sufficiently small step

The orthogonal-input positivity in (19) does not extend to arbitrary
admissible input geometry. The following exact counterexample uses fixed
inputs and fixed labels, and remains strictly before hitting as
\(\tau\downarrow0\). In particular it is stronger, for the sign question,
than the preceding fixed-step large-label example.

First derive the general coefficient. Preserve \(S_{ab}=(1+2C_{ab}^2)/3\),
\(q=Q_0^{-1}y\), and the definitions of \(V[y,v],D[y,v]\) from (16).
For arbitrary \(C\), set

\[
U_{ab}=\frac49\sum_{i,j}q_i y_j
   \operatorname{Wick}_S[G_aG_bG_i^2G_j^2],
\qquad
\alpha_{ac}[v]=\frac23
   \left(\mathbf1_{a=c}\sum_i v_i+2v_cS_{ac}\right).
\]

The source's transpose Gaussian covariance and its reuse response give

\[
\begin{aligned}
\mathcal C_C(y)
={}&\lim_{n\to\infty}\left\{
 \frac{\langle V[y,q],V[y,y]\rangle_F}{n}
       +\langle D[y,q],D[y,y]\rangle_F\right\}\\
={}&\sum_{a,b}y_ay_b
 \left(S_{ab}+\frac43C_{ab}^2\right)U_{ab}\\
&+\frac49\sum_{a,b,c,d}y_ay_b C_{ab}
 \alpha_{ac}[q]\alpha_{bd}[y]
 \operatorname{Wick}_C[X_aX_bX_c^2X_d^2].
\end{aligned}
\tag{23}
\]

The derivation is direct: the mixed upper-backward pairing is \(U_{ab}\).
The lower Gaussian-source pairing contributes \((4/3)C_{ab}U_{ab}\),
and the product of the two response terms contributes the last Wick sum
before multiplication by the read-in factor \(C_{ab}\). Thus both hidden
layers and both parts of Gaussian matrix reuse are present.

For the one-coordinate label \(y=e_1=(1,0,0)^\top\), this formula reduces
to a particularly simple exact expression. Put \(q=Q_0^{-1}e_1\) and
\(u_i=C_{1i}^2\). Since

\[
\begin{gathered}
U_{11}=\frac43\sum_iq_i(1+4S_{1i}^2),\qquad
\alpha_{1d}[e_1]=2\mathbf1_{d=1},\\
\operatorname{Wick}_C[X_1^4X_i^2]=3+12u_i,
\end{gathered}
\]

equation (23) becomes

\[
\begin{aligned}
\mathcal C_C(e_1)
 &=\frac73U_{11}
   +\frac89\sum_i\alpha_{1i}[q](3+12u_i)\\
 &=\sum_iq_i\frac{1180+1024u_i+1216u_i^2}{81}\\
 &=\frac{152}{3}-\frac{164}{27}\sum_iq_i
                     -\frac{64}{27}\sum_iq_i u_i.
\end{aligned}
\tag{24}
\]

The last equality uses exactly \((Q_0q)_1=1\) and
\(Q_{0,1i}=(11+8u_i+8u_i^2)/27\). It exposes the issue: interpolation
in the initial output kernel does not bound the signed lower-degree
projections \(\sum_iq_i\) and \(\sum_iq_iC_{1i}^2\) with the sign
needed here.

Choose the fixed planar unit inputs

\[
x_1=(1,0,0),\qquad
x_2=\left(\frac{\sqrt{99}}{10},\frac1{10},0\right),\qquad
x_3=\left(\frac{49}{50},\frac{\sqrt{99}}{50},0\right).
\tag{25}
\]

Their Gram is

\[
C=\begin{pmatrix}
1&\sqrt{99}/10&49/50\\
\sqrt{99}/10&1&\sqrt{99}/10\\
49/50&\sqrt{99}/10&1
\end{pmatrix}.
\]

All off-diagonal entries have absolute value strictly below one. The
corresponding initial readout Gram is the rational positive-definite matrix

\[
Q_0=\begin{pmatrix}1&k&l\\k&1&k\\l&k&1\end{pmatrix},
\qquad k=\frac{33451}{33750},\quad l=\frac{754113}{781250}.
\tag{26}
\]

For exact reproducibility, its first inverse column is

\[
q=\frac{(1-k^2,\,-k(1-l),\,k^2-l)^\top}
          {(1-l)(1+l-2k^2)}.
\]

Substituting this column and
\((u_1,u_2,u_3)=(1,99/100,2401/2500)\) into (24) gives

\[
\boxed{\mathcal C_C(e_1)
       =-\frac{7379299394}{163998759}<0.}
\tag{27}
\]

The two hidden parameter groups each contribute negatively: the middle
matrix contribution is \(U_{11}=-2122846/155113\), and the read-in
contribution is \(-35943912512/1147991313\). Their sum is (27).
As independent arithmetic checks, \(Q_0q=e_1\),
\(\sum_iq_i=5045625/310226\), and
\(\sum_iq_i u_i=-504996300/382663771\). These checks evaluate (23) and
the reduced identity (24) in two equivalent forms using rational arithmetic.

To place this local obstruction strictly above the requested target, now
fix \(y=2e_1\). The coefficient is homogeneous of degree four in the
labels, so \(\mathcal C_C(2e_1)=16\mathcal C_C(e_1)\). The exact
finite-program expansion used in (16) remains valid for this fixed data:

\[
\begin{aligned}
y^\top\varepsilon_2
   &=-\frac{118068790304}{163998759}\tau^2+O(\tau^3),\\
r_2^\top\varepsilon_2
   &=\frac{118068790304}{163998759}\tau^2+O(\tau^3),\\
M_2&=\frac{118068790304}{163998759}\tau^2+O(\tau^3)>0
\end{aligned}
\tag{28}
\]

for every sufficiently small \(\tau>0\). In the second line use
\(r_2=-y+O(\tau)\). In the third, retain all hidden histories: the only
nonzero old backward time is one, and its pairing with time two is
\(O(\tau^2)\), so the extra \(\tau\) in (8) makes that entire
contribution \(O(\tau^3)\). It cannot cancel the adverse order-two term.
The initial loss is \(L_0=4/3\), while \(L_1,L_2\to4/3\) as
\(\tau\downarrow0\), so these are pre-hitting states for all sufficiently
small common steps.

This refutes the proposed general nonnegativity
\(\langle B(y,Q_0^{-1}y),B(y,y)\rangle\ge0\), when \(B\) denotes
the combined hidden gradient direction with the mobility metric, and it
refutes the ensuing blanket claim \(M_t\le0\) even at the first
nonlinear hidden stage. It does **not** refute (12): at this fixed stage
\(M_2=O(\tau^2)\) and \(\tau E_2=O(\tau)\), while
\(\|r_2\|^2\to4\). The adverse term can still be absorbed for a
sufficiently small dataset-dependent step. Its eventual accumulation,
rather than an always-favorable sign, would have to be controlled.

## Remaining bridge

The candidate (3) is richer than a current-feature Gram potential and has
an explicit finite initial bound. Its useful mechanism is the residual term
\(-2\tau\|r_t\|^2\) furnished by an initial interpolating comparator.
Its exact cost is the signed drift (8), whose first nonlinear contribution
is favorable in the fully computed orthogonal-input test but adverse in
the fixed planar counterexample (25), (28). A general favorable-sign
invariant for this comparator is therefore unavailable.

To complete this route, one must prove (12), or an alternative estimate
strong enough in (11), along one actual dataset-dependent fixed-step
trajectory until \(P_t<1/2\). A bound on the complete historical Gram's
norm does not assign the needed sign, and positive definiteness at each
finite time does not make the step uniform. Even the putative bound
\(D_t\le B\) controls parameter second moments and displacement norms,
not the growing mixed moments in (14), (15), and the Euler coefficients.
It cannot by itself certify the next step. No claim is made that this gap
is merely technical or that failure of this candidate would rule out
another admissible history potential.

## Bounded repair check: a dual-Hermite interpolant also has adverse alignment

A natural richer initial comparator uses all centered quadratic Gaussian
features, including cross-sample products. Define

\[
\widetilde u_*=\frac{\sqrt3}{2}\left[
 G^\top S^{-1}\operatorname{diag}(y)S^{-1}G
       -\operatorname{tr}(S^{-1}\operatorname{diag}(y))\right].
\tag{29}
\]

Gaussian quadratic-form pairing gives
\(\mathbb E[\widetilde u_*H_a^{(2),0}]=y_a\), because
\(\operatorname{Cov}(S^{-1}G,G)=I\). Its finite initial norm is

\[
\widetilde B=\mathbb E[\widetilde u_*^2]
 =\frac32\operatorname{tr}\left[
 S^{-1}\operatorname{diag}(y)S^{-1}\operatorname{diag}(y)\right].
\tag{30}
\]

Replacing the comparator in (3) requires replacing \(B\) by
\(\widetilde B\) and using \(c=1/[16(1+\widetilde B)]\). The direct
distance and increment formulas remain valid, with the comparator-history
pairings evaluated by Wick; the special \(Q(s,0)q\) representation in
(6) is not asserted for this enriched comparator.

For \(y=e_1\), put \(p=S^{-1}e_1\) and \(\xi=p^\top G\).
Then \(\widetilde u_*=(\sqrt3/2)(\xi^2-p_1)\),
\(\operatorname{Cov}(\xi,G_a)=\mathbf1_{a=1}\), and
\(\operatorname{Var}(\xi)=p_1\). Its sample-one upper backward field is
\((\xi^2-p_1)G_1\). Pairing this with the actual first-update field
\((2/3)G_1^3\) gives
\(\widetilde U_{11}=(2/3)\mathbb E[(\xi^2-p_1)G_1^4]=8\).
The transpose response is
\(\widetilde\alpha_{1c}=
\mathbb E[\partial_{G_c}((\xi^2-p_1)G_1)]=2p_c\).
Thus the same fully retained lower/upper calculation as (24) gives

\[
\begin{aligned}
\widetilde{\mathcal C}_C(e_1)
 &=\frac73\,8+\frac89\sum_c2p_c(3+12C_{1c}^2)\\
 &=\frac{152}{3}-\frac{16}{3}(S^{-1}\mathbf1)_1.
\end{aligned}
\tag{31}
\]

The second equality uses \(3+12C_{1c}^2=18S_{1c}-3\) and
\(\sum_cS_{1c}p_c=1\). On the fixed planar data (25), exact inversion
gives \(S^{-1}\mathbf1=(75/2,-147/2,75/2)^\top\), hence

\[
\boxed{\widetilde{\mathcal C}_C(e_1)=-448/3<0.}
\tag{32}
\]

Here \(\widetilde B=34922265625/2904\) for \(y=e_1\). For the fixed
pre-hitting labels \(y=2e_1\), \(\widetilde B\) is four times this value,
the alignment coefficient is \(-7168/3\), and the corresponding
historical work is \(\widetilde M_2=(7168/3)\tau^2+O(\tau^3)>0\).
This adverse sign comes from the Gaussian-reuse response: retaining only
the middle and lower Gaussian-source terms would incorrectly give
\(56/3>0\). It rules out this particular favorable-sign repair, not
all initial interpolating comparators, and still does not violate the
weaker small-step budget (12). No further repair route is pursued here.
