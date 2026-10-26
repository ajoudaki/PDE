# Homogeneous energy and exact finite-step descent

This scoped proof attempt uses only `studies/three_input_explicit_tp_geometry_20261016/RESULT.md` as scientific input. The rigorous-math and canonical-notation instructions were applied. No stochastic experiment, population-flow limit, frozen-feature substitution, or adaptive-step training result is used.

**Status:** the requested constant-step hitting theorem is not proved. The exact results below establish strict local descent at every finite reachable nonfitting state, the complete one-step polynomial remainder, and discrete homogeneous balance identities. They do not supply one common positive step that remains admissible until the target is reached. An explicit small-step calculation rules out one proposed shortcut: the current readout Gram need not dominate its initial value.

## Setup and the actual tangent energy

There are three unit inputs \(x_a\in\mathbb R^3\), with \(C_{ab}=x_a^\top x_b\) and \(|C_{ab}|<1\) for \(a\ne b\). The labels \(y\in\mathbb R^3\) are fixed. Preserve the source network and loss:

\[
z_a^{(1)}=Ax_a,\qquad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\qquad z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\qquad f_a=w^\top h_a^{(2)}/n,
\qquad L=\|f-y\|^2/3.
\]

The matrices have shapes \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Set \(r=f-y\) and \(\tau=2h/3\), where \(h\) is the physical Euler step. At a current state define the three update directions, with the residual factors included, by

\[
u=\sum_a r_a h_a^{(2)},\qquad
D=\frac1n\sum_a r_a\delta_a^{(2)}h_a^{(1)\top},\qquad
V=\sum_a r_a\delta_a^{(1)}x_a^\top.
\]

Thus the simultaneous update is \(w^+=w-\tau u\), \(W^+=W-\tau D\), \(A^+=A-\tau V\). Here the backward fields are exactly those in the source, including all matrix-reuse terms. Define

\[
e_w=\|u\|^2/n,\qquad e_W=\|D\|_F^2,
\qquad e_A=\|V\|_F^2/n,\qquad E=e_w+e_W+e_A.
\]

At each fixed finite program these quantities converge to their population values. In the remainder of the note the same symbols denote those limits. The population tangent matrix is

\[
\begin{aligned}
K_{ab}={}&\mathbb E_2[H_a^{(2)}H_b^{(2)}]
 +\mathbb E_2[\Delta_a^{(2)}\Delta_b^{(2)}]
       \mathbb E_1[H_a^{(1)}H_b^{(1)}]\\
&+C_{ab}\mathbb E_1[\Delta_a^{(1)}\Delta_b^{(1)}].
\end{aligned}
\]

Each summand is a Gram matrix, and \(E=r^\top Kr\). All displayed expectations mean the exact Wick evaluation in the source, not numerical estimates. If only the trial step size varies while the current state and directions remain fixed, differentiation of the finite network and then passage to its finite-program limit gives

\[
\left.\frac{d}{ds}f(A-sV,W-sD,w-su)\right|_{s=0}=-Kr.
\]

## Every finite current readout Gram is positive definite

Write \(Q_{ab,t}=\mathbb E_2[H_a^{(2),t}H_b^{(2),t}]\). In fact \(Q_t\succ0\) at every finite reachable step, even when \(C\) is singular.

First, the three symmetric matrices \(x_ax_a^\top\) are linearly independent. A dependence involving two nonzero coefficients would make two of the input lines equal. A dependence with three nonzero coefficients must, after changing its overall sign, equate a positive combination of two distinct rank-one matrices with a positive multiple of the third. The left side has rank two and the right side rank one, which is impossible.

Now use total polynomial degree in the formal Gaussian sources of the exact recursion, with all deterministic coefficients held fixed. Inductively:

- \(Z_a^{(1),t}\) has homogeneous degree-one part \(X_a\), because each lower backward field \(B_a\) has minimum degree one and each product \(Z_a^{(1)}B_a\) has minimum degree two.
- Consequently \(H_a^{(1),t}\) has homogeneous degree-two part \(X_a^2/\sqrt3\).
- Every upper readout \(w_t\) has minimum degree two. Every upper backward field \(\Delta_a^{(2),t}=2w_tZ_a^{(2),t}/\sqrt3\) has minimum degree three.
- The upper forward formula therefore gives \(Z_a^{(2),t}\) homogeneous degree-one part \(G_{a,t}\), and \(H_a^{(2),t}\) homogeneous degree-two part \(G_{a,t}^2/\sqrt3\).

These statements survive singular Gaussian source covariances: their support is a linear subspace, so a polynomial that vanishes on the support has every homogeneous component vanishing on that support.

If \(\sum_a v_aH_a^{(1),t}=0\) almost surely, its homogeneous degree-two component gives \(\sum_a v_aX_a^2=0\). Writing \(X_a=x_a^\top g\), \(g\sim N(0,I_3)\), yields \(\sum_a v_ax_ax_a^\top=0\); the preceding independence forces \(v=0\). Thus

\[
S_{ab,t}:=\mathbb E_1[H_a^{(1),t}H_b^{(1),t}]
\]

is positive definite. The current Gaussian forward source \(G_t\) has covariance \(S_t\), hence full support in \(\mathbb R^3\). If \(\sum_a v_aH_a^{(2),t}=0\), its degree-two component gives \(\sum_a v_aG_{a,t}^2=0\); full support forces \(v=0\). This proves \(Q_t\succ0\).

In particular \(E_t\ge\lambda_{\min}(Q_t)\|r_t\|^2>0\) whenever \(r_t\ne0\). This is a finite-stage statement; it contains no positive lower bound uniform in the number of stages.

## Exact degree-fourteen loss polynomial

At a fixed current state take a fresh scalar trial step \(s\), retaining the directions \(V,D,u\) just defined. The first activation has degree at most two in \(s\); its multiplication by \(W-sD\) has degree at most three; the second activation has degree at most six; and multiplication by \(w-su\) has degree at most seven. Therefore

\[
f(s)=f+\sum_{j=1}^7s^jp_j,\qquad p_1=-Kr,
\]

where \(p_j\in\mathbb R^3\) are exactly computable finite-program coefficients. Set \(p_j=0\) outside \(1\le j\le7\). Squaring the residual gives the exact identity

\[
L(s)-L=-\frac{2s}{3}E+\sum_{j=2}^{14}c_js^j,
\qquad
c_j=\frac23r^\top p_j+
       \frac13\sum_{i+k=j\atop 1\le i,k\le7}p_i^\top p_k.
\]

Let \(R=\sum_{j=2}^{14}|c_j|\). If \(R>0\), every

\[
0<s\le\min\{1,E/(3R)\}
\]

satisfies \(L(s)\le L-sE/3\). If \(R=0\), the same decrease holds for all \(0<s\le1\). This follows directly from 

\[
\left|\sum_{j=2}^{14}c_js^j\right|\le s^2R.
\]

Thus every finite reachable state with nonzero residual admits a strictly improving fresh trial step. The actual program uses the already chosen common \(\tau\), so this is not yet a descent theorem for that program: its state, \(E_t\), and \(R_t\) all depend on the same \(\tau\).

## Exact discrete homogeneous balances

Define the population quantities

\[
a_t=\lim_{n\to\infty}\|A_t\|_F^2/n,
\qquad b_t=\lim_{n\to\infty}\|w_t\|^2/n,
\qquad m_t=\lim_{n\to\infty}
       (\|W_t\|_F^2-\|W_0\|_F^2).
\]

The last difference has a finite-program limit through the exact finite-rank update identity; the two unrenormalized terms themselves diverge. Initialization gives \(a_0=3\), \(b_0=m_0=0\).

The output is separately homogeneous of degrees four, two, and one in \(A,W,w\). Direct substitution of the backward formulas verifies

\[
\langle A,V\rangle_F/n=4r^\top f,\qquad
\langle W,D\rangle_F=2r^\top f,\qquad
\langle w,u\rangle/n=r^\top f.
\]

For example \(z_a^{(1)\top}\delta_a^{(1)}=2h_a^{(1)\top}b_a
=2z_a^{(2)\top}\delta_a^{(2)}=4w^\top h_a^{(2)}\), which establishes the first identity with its normalization. Expanding the three squared norms gives the exact discrete formulas

\[
\begin{aligned}
a_{t+1}-a_t&=-8\tau r_t^\top f_t+\tau^2e_{A,t},\\
b_{t+1}-b_t&=-2\tau r_t^\top f_t+\tau^2e_{w,t},\\
m_{t+1}-m_t&=-4\tau r_t^\top f_t+\tau^2e_{W,t}.
\end{aligned}
\]

In particular

\[
\begin{aligned}
a_t-4b_t
 &=3+\tau^2\sum_{s<t}(e_{A,s}-4e_{w,s}),\\
m_t-2b_t
 &=\tau^2\sum_{s<t}(e_{W,s}-2e_{w,s}),\\
a_t+m_t+b_t
 &=3-14\tau\sum_{s<t}r_s^\top f_s
       +\tau^2\sum_{s<t}E_s.
\end{aligned}
\]

The coefficients on the right of the first two identities have no fixed sign. Also \(m_t=2\langle W_0,W_t-W_0\rangle_F+\|W_t-W_0\|_F^2\), so the renormalized middle norm is not a nonnegative coercive potential.

On a segment where the exact descent test has already been verified at every step, summation gives

\[
\tau\sum_{s<t}E_s\le3L_0.
\]

Hence 

\[
|a_t-4b_t-3|\le12\tau L_0,
\qquad |m_t-2b_t|\le6\tau L_0,
\]

and Cauchy--Schwarz gives the displacement estimate

\[
\|W_t-W_0\|_F
\le\sum_{s<t}\tau\sqrt{e_{W,s}}
\le\sqrt{3t\tau L_0}.
\]

The same estimate holds for the normalized Frobenius displacement of \(A\) and the normalized Euclidean displacement of \(w\). These useful bounds are consequences of an already certified descent segment. They do not certify the next descent step by themselves.

The polynomial coefficients \(c_j\) require higher mixed moments, which are not bounded by second-moment energy alone uniformly over growing polynomial degrees. For a concrete obstruction to such a general functional inequality, let \(g\sim N(0,1)\) and \(P_d(g)=g^d/\sqrt{\mathbb E[g^{2d}]}\). Then

\[
\mathbb E[P_d^2]=1,\qquad
\mathbb E[P_d^4]=\frac{(4d-1)!!}{((2d-1)!!)^2}\ge3^d.
\]

The inequality follows because the ratio of successive fourth moments is \((4d+3)(4d+1)/(2d+1)^2\ge3\). This polynomial family is not asserted to be a reachable network trajectory. It shows why a bound based only on Gaussian polynomial structure and second moments cannot close the estimate; an additional reachable-state argument is required.

## A decreasing Gram entry at arbitrarily small common step

This calculation tests the proposed invariant \(Q_t\succeq Q_0\). Take \(C=I_3\), so \(S_{aa}=1\), \(S_{ab}=1/3\) for \(a\ne b\), and \(Q_{aa,0}=1\), \(Q_{ab,0}=11/27\). The source gives \(r_1=-y+O(\tau)\).

Fix the first sample. In the source's step-two lower field \(P_1=Z_1^{(1),2}\), the source \(T_{1,1}\) is independent of \(X\) and centered. It therefore has zero contribution to the order-\(\tau^2\) coefficient of \(\mathbb E[P_1^4]/3\). Write \(s_y=y_1+y_2+y_3\). Using

\[
\alpha_{1c}=\frac{2\tau}{3}
      (\mathbf1_{c=1}s_y+2y_cS_{1c}),
\qquad
\mathbb E[X_1^4X_c^2]=
\begin{cases}15,&c=1,\\3,&c\ne1,\end{cases}
\]

gives

\[
\operatorname{Var}(G_{1,2})
=\frac13\mathbb E[P_1^4]
=1+\frac{16\tau^2}{27}y_1(17s_y+28y_1)+O(\tau^3).
\]

Its contribution to \(Q_{11,2}=\mathbb E[(Z_1^{(2),2})^4]/3\) is the square of this variance, hence has order-\(\tau^2\) coefficient \(32y_1(17s_y+28y_1)/27\).

For the forward response term define only in this calculation

\[
J_{1b}=\frac13+2\mathbf1_{b=1}.
\]

The source's coefficient and backward field obey

\[
\Gamma_{1b}=\tau y_bJ_{1b}+O(\tau^2),\qquad
\Delta_b^{(2),1}=\frac{2\tau}{3}G_b\sum_cy_cG_c^2.
\]

The order-\(\tau^2\) cross contribution to \(Q_{11,2}\) is therefore

\[
\frac89\sum_{b,c}J_{1b}y_by_c
       \operatorname{Wick}_S[G_1^3G_bG_c^2].
\]

At \(\tau=0\), the new forward source equals the original one on its Gaussian support, which justifies using \(G_1\) in this coefficient. Combining the two contributions and evaluating the sixth Gaussian moments gives

\[
\begin{aligned}
Q_{11,2}=1+\tau^2\bigg[&\frac{760}{9}y_1^2
 +\frac{232}{243}(y_2^2+y_3^2)\\
&+\frac{2480}{81}y_1(y_2+y_3)
 +\frac{272}{243}y_2y_3\bigg]+O(\tau^3).
\end{aligned}
\]

For \(y=(1,-3,-3)\), the bracket is exactly \(-72\). Thus

\[
Q_{11,2}=1-72\tau^2+O(\tau^3)<Q_{11,0}
\]

for every sufficiently small positive \(\tau\). Meanwhile \(f_1=\tau Q_0y\) implies

\[
L_1-L_0=-\frac{2\tau}{3}y^\top Q_0y
                 +\frac{\tau^2}{3}\|Q_0y\|^2<0
\]

for all sufficiently small positive \(\tau\). Hence initial-Gram domination fails on an actual small-step trajectory, with a loss-decreasing first step. This calculation concerns Loewner domination; it does not establish a decrease of the label-aligned quadratic form \(y^\top Q_2y\), or of a residual-aligned quadratic form. It does not rule out a weaker reachable-state lower bound and does not disprove the hitting theorem.

The Gaussian sixth moments and the final rational coefficient were independently evaluated by the finite pairing recursion with Python `fractions.Fraction`; no samples or floating-point approximations were used. The resulting diagonal quadratic coefficients were \(760/9,232/243,232/243\), the cross coefficients were \(2480/81,2480/81,272/243\), and substitution of \((1,-3,-3)\) returned exactly \(-72\).

## Exact remaining bridge

To obtain the requested result from this route, one must prove that some single \(\tau>0\) makes the actual successive states satisfy a loss-decrease estimate until \(L_t\le1/2\), with enough cumulative decrease to force this event at a finite step. The formulas above would suffice if one could establish, along that actual pre-hitting trajectory, both a common bound \(\tau R_t\le E_t/3\) and a positive lower bound for \(E_t\) while \(L_t>1/2\). More flexible summability estimates could replace either uniform bound, but they must be proved on the same fixed-step trajectory.

Finite-stage positive definiteness gives \(E_t>0\) individually; it does not exclude \(E_t\to0\) while the loss remains above the target. Finite-stage polynomial closure gives finite \(R_t\) individually; it does not give a positive infimum of the admissible ratios \(E_t/(3R_t)\). The homogeneous balances do not supply either missing uniform statement, and the initial-Gram shortcut is false. No argument in this note establishes that one may choose a finite horizon first, certify a step for that horizon, and also force the required amount of progress within that same horizon.
