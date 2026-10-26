# An optimal local comparator repair and the unresolved cumulative budget

**Status.** An initialization-only polynomial comparator can repair the adverse
first nonlinear history sign for every admissible input geometry. The repair
below has finite, explicitly computable norm and is the minimum-norm repair
subject to the stated local alignment constraint. This is a proved local
result, not an unconditional hitting theorem. Exact norm-balance identities
and a hard-history transport obstruction explain why the cumulative budget
is still missing. No all-step contraction is asserted.

The scientific inputs read in full were precisely
`studies/three_input_explicit_tp_geometry_20261016/RESULT.md`,
`FULL_HISTORY_POTENTIAL.md`, and `HISTORY_ALIGNMENT.md`. The proof, research,
and canonical-notation skills, including their neural-network conventions,
were applied. All checks below are bounded exact rational Wick calculations;
there was no stochastic experiment or replacement by gradient flow.

## Canonical problem and the local quantity being repaired

Let the three inputs satisfy \(x_a\in\mathbb R^3\), \(\|x_a\|=1\),
and \(|x_a^\top x_b|<1\) for \(a\ne b\). Set
\(C_{ab}=x_a^\top x_b\), and fix arbitrary labels \(y\in\mathbb R^3\).
The network is

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,\quad
f_a=w^\top h_a^{(2)}/n,\qquad L=\|f-y\|^2/3.
\]

The independent initial matrices have entries \(A_{ij}\sim N(0,1)\)
and \(W_{ij}\sim N(0,1/n)\), and \(w_0=0\). With
\(\tau=2h/3\), residual \(r=f-y\), and

\[
\delta_a^{(2)}=2w\odot z_a^{(2)}/\sqrt3,\qquad
\delta_a^{(1)}=2z_a^{(1)}\odot(W^\top\delta_a^{(2)})/\sqrt3,
\]

the simultaneous Euler updates are

\[
\begin{aligned}
w_{t+1}&=w_t-\tau\sum_a r_{a,t}h_a^{(2),t},\\
W_{t+1}&=W_t-\frac\tau n\sum_a r_{a,t}
              \delta_a^{(2),t}h_a^{(1),t\top},\\
A_{t+1}&=A_t-\tau\sum_a r_{a,t}\delta_a^{(1),t}x_a^\top.
\end{aligned}
\]

One common positive step and a finite number of updates must be selected
before taking width to infinity. The target remains loss at most \(1/2\)
for every such dataset; no conclusion here weakens that target to small labels.

Write

\[
S_{ab}=\frac{1+2C_{ab}^2}{3},\qquad
Q_{ab}=\frac{1+2S_{ab}^2}{3}.
\]

Both matrices are positive definite. Indeed, three distinct input lines give
linearly independent rank-one matrices \(x_ax_a^\top\): a dependence
with both signs would equate one rank-one matrix to a positive combination
of two distinct rank-one matrices. A one-sign dependence is impossible
because those matrices are nonzero positive semidefinite. Thus
\(C\odot C\succ0\), which implies both assertions from the displayed
formulas and the Schur-product positive semidefiniteness of the other terms.

Let \(G\sim N(0,S)\) be the initial upper Gaussian triple and define

\[
H_a=G_a^2/\sqrt3,\qquad H_y=\sum_a y_aH_a,\qquad
u_0=\sum_a(Q^{-1}y)_aH_a,\qquad B=\mathbb E[u_0^2]=y^\top Q^{-1}y.
\]

Then \(\mathbb E[u_0H_a]=y_a\). All expectations in this note mean
the explicit finite Wick sums specified in the source; none requires
sampling or an unevaluated Gaussian integral.

For any polynomial comparison readout \(u=u(G)\), form its initialized
upper backward field and transpose-response coefficients

\[
\Delta_a^{(2)}[u]=\frac2{\sqrt3}uG_a,\qquad
\alpha_{ac}[u]=\mathbb E[\partial_{G_c}\Delta_a^{(2)}[u]].
\]

Let \(X\sim N(0,C)\) be the lower Gaussian triple. The source's exact
transpose rule gives

\[
B_a[u]=T_a[u]+\frac1{\sqrt3}\sum_c\alpha_{ac}[u]X_c^2,\qquad
\Delta_a^{(1)}[u]=\frac2{\sqrt3}X_aB_a[u],
\]

where the jointly centered transpose sources are independent of \(X\),
and
\(\mathbb E[T_a[u]T_b[v]]=
\mathbb E[\Delta_a^{(2)}[u]\Delta_b^{(2)}[v]]\).
These comparison queries do not change training.

Define the hidden directions with residual coefficients \(y\) by

\[
V[y,u]=\sum_a y_a\delta_a^{(1)}[u]x_a^\top,
\qquad
D[y,u]=\frac1n\sum_a y_a\delta_a^{(2)}[u]h_a^{(1),0\top}.
\]

Their mixed mobility inner product is the linear functional

\[
\mathcal C(u;y)=\lim_{n\to\infty}
\left\{\frac{\langle V[y,u],V[y,H_y]\rangle_F}{n}
             +\langle D[y,u],D[y,H_y]\rangle_F\right\}.
\tag{1}
\]

For a fixed comparator interpolating at initialization, the exact
first-hidden-update expansion from the source gives

\[
M_2=-\tau^2\mathcal C(u;y)+O(\tau^3),
\tag{2}
\]

where \(M_t\) is the full signed history defect for that comparator.
Explicitly, with the comparator evaluated on the initial upper sources,
\[
\begin{aligned}
M_t={}&r_t^\top\bigl(\mathbb E_2[uH^{(2),t}]-y\bigr)\\
&-\sum_a r_{a,t}\lim_{n\to\infty}\left\{
\frac{\langle A_t-A_0,\delta_a^{(1),t}x_a^\top\rangle_F}{n}
+\frac{\langle W_t-W_0,
       \delta_a^{(2),t}h_a^{(1),t\top}\rangle_F}{n}\right\}.
\end{aligned}
\]
Substituting the accumulated Euler updates for the two displacements
expresses its second line as the past-current hidden-gradient pairings.
The hidden past-current contribution in \(M_2\) is \(O(\tau^3)\);
the order-two term is the comparator feature drift. Equation (2) is a
fixed-data, fixed-stage expansion. It is not uniform in the step index.

## Exact representation of the alignment functional

Set

\[
T_{ab}=S_{ab}+\frac43C_{ab}^2,
\qquad
m_{abcd}=\operatorname{Wick}_{C}[X_aX_bX_c^2X_d^2],
\]

and define the following degree-four-plus-degree-two polynomial:

\[
\begin{aligned}
\Psi_y(G)={}&\frac43H_y\sum_{a,b}y_ay_bT_{ab}G_aG_b\\
&+\frac{8}{9\sqrt3}
\sum_{a,b,c,d}y_ay_bC_{ab}m_{abcd}\,
       \alpha_{bd}[H_y]G_a(S^{-1}G)_c.
\end{aligned}
\tag{3}
\]

The remaining coefficient is explicitly

\[
\alpha_{bd}[H_y]=\frac23
\left(\mathbf1_{b=d}\sum_i y_i+2y_dS_{bd}\right).
\tag{4}
\]

Then, exactly for every polynomial \(u\),

\[
\mathcal C(u;y)=\mathbb E[u\Psi_y].
\tag{5}
\]

To verify this, the upper mixed backward pairing is
\((4/3)\mathbb E[uH_yG_aG_b]\). The middle-matrix term multiplies
it by \(S_{ab}\). The independent transpose-source part of the
read-in term multiplies it by \((4/3)C_{ab}^2\). These give the first
line of (3). The response-response part of the read-in term is

\[
\frac49\sum_{a,b,c,d}y_ay_bC_{ab}m_{abcd}
                 \alpha_{ac}[u]\alpha_{bd}[H_y].
\]

Gaussian integration by parts, permissible since \(S\succ0\) and
the integrands are polynomials, yields

\[
\alpha_{ac}[u]
=\frac2{\sqrt3}\mathbb E[uG_a(S^{-1}G)_c].
\]

Substitution gives the second line of (3). In particular, the Gaussian
reuse response has not been omitted from the representer.

## Optimal finite-norm enrichment

Let \(\Pi\) denote orthogonal projection in \(L^2(N(0,S))\) onto
\(\operatorname{span}\{H_1,H_2,H_3\}\). It is computed explicitly by

\[
v_a=\mathbb E[\Psi_yH_a],\qquad
\Pi\Psi_y=\sum_a(Q^{-1}v)_aH_a.
\]

Put

\[
\Psi_y^\perp=\Psi_y-\Pi\Psi_y,\qquad
d^2=\mathbb E[(\Psi_y^\perp)^2],\qquad
C_0=\mathbb E[u_0\Psi_y].
\]

For every \(y\ne0\), one has \(d^2>0\). The degree-four part of
\(\Psi_y\) is

\[
\frac{4}{3\sqrt3}
\left(\sum_i y_iG_i^2\right)
\left(\sum_{a,b}y_ay_bT_{ab}G_aG_b\right).
\tag{6}
\]

For any \(i\) with \(y_i\ne0\), its coefficient of \(G_i^4\)
is \(28y_i^3/(9\sqrt3)\), since \(T_{ii}=7/3\). Thus (6) is a
nonzero polynomial. Projection onto the initial features subtracts only
degree-two terms. A nonzero polynomial cannot vanish almost surely under
the full-support Gaussian \(N(0,S)\): if it vanished almost everywhere,
continuity would make it vanish everywhere, contradicting the nonzero
coefficient. This proves \(d^2>0\).

Choose the entirely data-dependent target \(\eta=\|y\|^4\), and set

\[
u_*=u_0+\frac{(\eta-C_0)_+}{d^2}\Psi_y^\perp,
\qquad (z)_+=\max\{z,0\}.
\tag{7}
\]

Then

\[
\mathbb E[u_*H_a]=y_a,\qquad
\mathcal C(u_*;y)=\max\{C_0,\|y\|^4\}>0,
\tag{8}
\]

and its exact finite initial squared norm is

\[
B_* =\mathbb E[u_*^2]
= B+\frac{(\|y\|^4-C_0)_+^2}{d^2}.
\tag{9}
\]

Moreover, (7) minimizes the norm among all square-integrable comparison
readouts satisfying both initial interpolation and
\(\mathbb E[u\Psi_y]\ge\eta\). Indeed, every interpolator has
the orthogonal decomposition \(u=u_0+v\), where
\(v\perp\operatorname{span}\{H_a\}\). If \(C_0<\eta\), its
constraint is \(\langle v,\Psi_y^\perp\rangle\ge\eta-C_0\),
so Cauchy--Schwarz gives
\(\|v\|^2\ge(\eta-C_0)^2/d^2\), with equality at (7).
If \(C_0\ge\eta\), \(v=0\) is already optimal.

Consequently the repaired comparator satisfies

\[
M_2=-\tau^2\max\{C_0,\|y\|^4\}+O(\tau^3)<0
\]

for every fixed nonzero dataset and every sufficiently small positive
step. It is causal, independent of the step, and uses only degree-four
initial Gaussian polynomials. It introduces neither future losses nor a
future hitting time. For \(y=0\), the initial loss is already zero.

This result shows that the two adverse local comparators in
`HISTORY_ALIGNMENT.md` do not rule out favorable local alignment for
finite-norm initial comparators in general. They rule out the specific
comparators tested there.

## Exact arithmetic checks

For \(C=I_3\) and \(y=e_1\), (3) reduces to

\[
\Psi_y=\frac1{\sqrt3}
\left[\frac{28}{9}G_1^4+\frac{144}{5}G_1^2
 -\frac{16}{5}G_1(G_2+G_3)\right].
\]

Exact rational Wick evaluation gives

\[
C_0=\frac{6500}{147},\qquad
d^2=\frac{1815328}{19845},\qquad
\mathbb E[\Psi_y^\perp H_a]=0\quad(a=1,2,3).
\]

The first value independently reproduces the source's coefficient.
For the source's adverse planar inputs, whose squared Gram entries are
\(C_{12}^2=C_{23}^2=99/100\) and \(C_{13}^2=2401/2500\), with
\(y=e_1\), the same calculation gives

\[
\begin{aligned}
C_0&=-\frac{7379299394}{163998759},\\
d^2&=\frac{254923217058296}{2767479058125},\\
B&=\frac{7848866796875}{8418602962},\\
B_*-B&=\frac{320070077015924314175625}
                  {13935697079282724884888},\\
\mathcal C(u_*;e_1)&=1.
\end{aligned}
\]

Here the extra squared norm is approximately \(23\), while \(B\)
is approximately \(932\). For the pre-hitting labels \(y=2e_1\),
homogeneity gives \(u_*=2u_*[e_1]\), \(B_*=4B_*[e_1]\), and
\(M_2=-16\tau^2+O(\tau^3)\). All three projection pairings were
checked to be exactly zero. These checks used Python integer fractions
and recursive Wick pairing, not floating-point Gaussian estimates.

## Exact block balances do not yet give the missing high-moment budget

Define the nonnegative current gradient energies

\[
\begin{aligned}
E_t^w&=\lim_{n\to\infty}\frac1n
             \left\|\sum_a r_{a,t}h_a^{(2),t}\right\|^2,\\
E_t^W&=\lim_{n\to\infty}
             \left\|\frac1n\sum_a r_{a,t}
               \delta_a^{(2),t}h_a^{(1),t\top}\right\|_F^2,\\
E_t^A&=\lim_{n\to\infty}\frac1n
             \left\|\sum_a r_{a,t}\delta_a^{(1),t}x_a^\top\right\|_F^2,
\qquad E_t=E_t^w+E_t^W+E_t^A.
\end{aligned}
\]

Also let \(N_t^w=\mathbb E[w_t^2]\),
\(N_t^A=\lim_n\|A_t\|_F^2/n\), and
\(N_t^W=\lim_n(\|W_t\|_F^2-\|W_0\|_F^2)\). The last quantity is
a signed renormalized norm, not a squared displacement. Its limit exists
by telescoping the following exact identity. Homogeneity of the output
in the three blocks has degrees \(1,2,4\), respectively. Expanding
the Euler squared norms gives

\[
\begin{aligned}
N_{t+1}^w-N_t^w&=-2\tau r_t^\top f_t+\tau^2E_t^w,\\
N_{t+1}^W-N_t^W&=-4\tau r_t^\top f_t+\tau^2E_t^W,\\
N_{t+1}^A-N_t^A&=-8\tau r_t^\top f_t+\tau^2E_t^A.
\end{aligned}
\tag{10}
\]

For example, the middle cross term is
\(n^{-1}\sum_a r_a\langle W,\delta_a^{(2)}h_a^{(1)\top}\rangle_F
=n^{-1}\sum_a r_a\delta_a^{(2)\top}z_a^{(2)}=2r^\top f\).
The read-in calculation gives \(4r^\top f\). Therefore

\[
\begin{aligned}
N_t^A-4N_t^w&=3+\tau^2\sum_{s<t}(E_s^A-4E_s^w),\\
N_t^W-2N_t^w&=\tau^2\sum_{s<t}(E_s^W-2E_s^w).
\end{aligned}
\tag{11}
\]

These are exact discrete balance laws; setting their right-hand
corrections to zero would silently substitute a flow identity.

Since
\(r^\top f=\|f-y/2\|^2-\|y\|^2/4\), (10) also gives the
unconditional estimate

\[
N_t^w\le\frac{t\tau}{2}\|y\|^2+\tau^2\sum_{s<t}E_s^w.
\tag{12}
\]

If one separately establishes the exact descent inequality
\(L_{s+1}-L_s\le-\tau E_s/3\) up to a fixed index \(t\), then
\(\tau\sum_{s<t}E_s\le3L_0\). Thus (11)--(12) give finite
second-moment bounds on each fixed physical horizon \(t\tau\le T\),
and Cauchy--Schwarz bounds the total squared mobility displacement by
\(3TL_0\). This is only a consequence of an already justified descent
bound. It does not justify that bound or control the higher Gaussian
moments in the degree-fourteen Euler loss remainder. In particular,
renormalized \(N^W\) must not be used as a bound on
\(\|W-W_0\|_F^2\).

## Why innovation positivity alone does not fund adaptive interpolation

Suppose a comparator \(q_t\) interpolates every feature history through
time \(t\) with minimum norm. If the next feature list has residual
innovation \(V\) after projection on the old feature span, and
\(d_a=y_a-\mathbb E[q_tH_a^{(2),t+1}]\), then the new orthogonal
comparator correction has squared norm

\[
\|q_{t+1}-q_t\|^2=d^\top\mathbb E[VV^\top]^\dagger d,
\tag{13}
\]

whenever the new interpolation constraints are consistent. Here the
dagger is the Moore--Penrose inverse on the innovation range. To verify
(13), write a minimum-norm correction as \(\sum_a c_aV_a\); its
constraints are \(\mathbb E[VV^\top]c=d\), and its squared norm is
\(c^\top\mathbb E[VV^\top]c\). Components orthogonal to the
innovation span cannot reduce that norm. A positive definite innovation
covariance ensures solvability for every discrepancy vector, but gives no
uniform upper bound on transport cost without a quantitative estimate.

There is already an exact canonical obstruction to the natural cost
estimate \(\|q_{t+1}-q_t\|^2\le C\tau E_t\), with \(C\)
fixed by the dataset and uniform as \(\tau\downarrow0\).
The allowed `FULL_HISTORY_POTENTIAL.md` source records, for
\(C=I_3,y=2e_1\),

\[
\liminf_{\tau\downarrow0}\|q_2-q_1\|^2\ge\frac{5547}{4900}>0.
\]

But at this fixed stage the source's polynomial recursion gives
\(E_1=O(1)\), so \(C\tau E_1\to0\). This disproves that
hard-history cost estimate. It does not disprove current-only, soft,
or compensated comparator transport, and it does not disprove fitting.

## A sharp cost limit for orthogonal halfspace corrections

One can weaken hard interpolation to a single current alignment halfspace.
The following calculation includes the simultaneous readout motion and
identifies exactly what such a correction can buy.

At a fixed step, let \(u\) be the old comparator and let \(\mathcal H\)
be a finite-dimensional subspace containing \(u\) and every past upper
feature. Thus \(w_t\in\mathcal H\). Set

\[
g=\sum_a r_{a,t}H_a^{(2),t},\qquad
V=g-\operatorname{Proj}_{\mathcal H}g.
\]

The choice \(v\in\mathcal H^\perp\) for a comparator correction
preserves every old feature constraint and every old coefficient in
\(\mathcal H\). Since the comparator enters the signed defect through
\(r_t^\top\mathbb E[uH^{(2),t}]=\langle u,g\rangle\), reducing
that defect by a prescribed \(\delta>0\) requires
\(\langle v,V\rangle=-\delta\). If \(V=0\), no such correction
exists. Otherwise the minimum squared correction norm is

\[
\|v\|^2=\frac{\delta^2}{\|V\|^2},\qquad
v=-\frac{\delta}{\|V\|^2}V,
\tag{14}
\]

by Cauchy--Schwarz, with equality for the displayed vector. This is the
exact deficit-squared/innovation-variance ratio for the current halfspace.

Updating the comparator at the same time as
\(w_{t+1}=w_t-\tau g\) changes the next readout distance by

\[
\begin{aligned}
\|w_{t+1}-u-v\|^2-\|w_{t+1}-u\|^2
&=\|v\|^2-2\langle w_t-u-\tau g,v\rangle\\
&=\frac{\delta^2}{\|V\|^2}-2\tau\delta.
\end{aligned}
\tag{15}
\]

The first inner product vanishes because \(w_t-u\in\mathcal H\).
The other parameter distances are unaffected. Completing the square gives

\[
\frac{\delta^2}{\|V\|^2}-2\tau\delta
=\frac{(\delta-\tau\|V\|^2)^2}{\|V\|^2}
 -\tau^2\|V\|^2.
\tag{16}
\]

Consequently even the best unconstrained alignment correction in this
orthogonal class can improve the next squared-distance potential by at
most \(\tau^2\|V\|^2\). This is exactly the readout innovation's
contribution to the positive Euler gradient-energy term. If a prescribed
deficit satisfies \(\delta>2\tau\|V\|^2\), paying it makes the
next distance larger. If the requirement is to remove at least a deficit
\(d>0\), the optimum is attained at
\(\delta=\max\{d,\tau\|V\|^2\}\).

These statements hold without any small-step approximation. They rule out
the proposed inference that an available orthogonal innovation can remove
arbitrarily large historical work at negligible potential cost. They do
not rule out a reachable estimate making the required deficit small
relative to \(\tau\|V\|^2\), or corrections that also change old
comparator coefficients, or a different compensated potential. A positive
innovation variance alone proves none of those estimates.

## Precise remaining gap

Replacing \(u_0\) by (7) in the full-history squared distance gives
a valid nonnegative potential with finite initial value \(B_*\), and
the same exact drift identity

\[
D_{t+1}-D_t=-2\tau\|r_t\|^2+2\tau M_t+\tau^2E_t.
\]

The new proof controls \(M_2\) and minimizes its initial-comparator
cost. It supplies no bound on \(\tau\sum_{t<K}M_t\) on a horizon
long enough to force hitting, nor a common-step bound on the exact Euler
remainder there. The norm balances control second moments only after
descent has been established, and the hard-history innovation route
cannot pay its transport cost from a uniform per-step gradient budget.
The softer orthogonal halfspace repair has the sharp cost (15), so it
still needs a reachable bound on deficit divided by innovation energy.

An integrated defect estimate or a different compensated potential must
still be proved from the actual reachable source polynomials. Declaring
the accumulated defect bounded because the corrected distance is
nonnegative would be circular: subtracting the defect sum removes the
very nonnegativity on which that argument relies. The unconditional
finite-Euler hitting theorem remains open in this route.
