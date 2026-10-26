# Quartic factorization route: exact geometry and the unresolved dynamical bridge

This independent route does **not** prove the requested universal population-Euler hitting statement. It proves explicit interpolation in the quartic predictor space, a useful classification of stationary errors in the factorized model, and exact discrete norm identities. It also gives positive-loss stationary factorizations, including ones with the initial global norm values. Consequently, expressivity, the convex lifted loss, and homogeneity balances cannot by themselves furnish the missing trajectory estimate.

The sole scientific input read for this route was the complete `RESULT.md` in `studies/three_input_explicit_tp_geometry_20261016/`. The derivations below are self-contained finite algebra. No external theorem, simulation, other study artifact, or other route's findings was used. The required research, rigorous-proof, and canonical-notation skills, including the neural-network reference, govern the presentation.

## 1. Unchanged target and exact lift

The inputs are unit vectors \(x_1,x_2,x_3\in\mathbb R^3\), with no parallel or antiparallel pair, and the labels \(y\in\mathbb R^3\) are arbitrary and fixed. Let \(C_{ab}=x_a^\top x_b\). At width \(n\), the parameters are \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). The forward pass, residuals, and loss are

\[
z_a^{(1)}=Ax_a,\qquad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\qquad z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\qquad f_a=\frac1n w^\top h_a^{(2)},
\qquad r=f-y,\quad L=\frac13\|r\|^2.
\]

Squares of vectors are componentwise. Initialization is exactly the prescribed independent Gaussian initialization for \(A,W\), with \(w_0=0\). The update is simultaneous Euler with mobilities \((n,1,n)\) and one common physical step \(h>0\). Set \(\tau=2h/3\). The requested conclusion is: for every admissible \((x,y)\), some fixed \(h>0\) and finite integer \(K\), both chosen before \(n\to\infty\), give deterministic population loss \(L_K\le1/2\). No change to this update or limit order is made below.

Write \(a_j\in\mathbb R^3\) for the transpose of row \(j\) of \(A\), and define the symmetric matrix

\[
M_i=\frac1{\sqrt3}\sum_{j=1}^n W_{ij}a_ja_j^\top.
\]

Substitution into the forward pass gives the exact predictor

\[
z_i^{(2)}(x)=x^\top M_i x,
\qquad
f(x)=\frac1{n\sqrt3}\sum_{i=1}^n w_i(x^\top M_i x)^2. \tag{1}
\]

Thus the predictor is homogeneous of degree four in the input. Its scalar polynomial coefficient space has dimension \(\binom64=15\).

For a matrix form, choose any Frobenius-orthonormal basis of the six-dimensional space \(\operatorname{Sym}_3\), and let \(\operatorname{svec}\) denote its coordinate isometry. Define

\[
v(x)=\operatorname{svec}(xx^\top),\qquad
u_j=\operatorname{svec}(a_ja_j^\top),\qquad
m_i=\operatorname{svec}(M_i).
\]

Let \(U\in\mathbb R^{n\times6}\) and \(M\in\mathbb R^{n\times6}\) have rows \(u_j^\top\) and \(m_i^\top\). Then

\[
M=\frac1{\sqrt3}WU,
\qquad
B=\frac1{n\sqrt3}M^\top\operatorname{diag}(w)M,
\qquad f(x)=v(x)^\top Bv(x). \tag{2}
\]

The symmetric matrix \(B\) has 21 entries, of which six are redundant as quartic coefficients. This redundancy is harmless for evaluation, but (2) is not an autonomous training equation for either 15 or 21 coefficients.

## 2. Every admissible dataset has an explicit quartic interpolant

The three matrices \(P_a=x_ax_a^\top\) are linearly independent. Here is a proof covering planar triples as well. A nonzero relation \(\sum_a c_aP_a=0\) cannot have all its nonzero coefficients of one sign, since its quadratic form would be a nonzero sum of nonnegative squares. A relation with only two nonzero coefficients makes the corresponding rank-one ranges equal, contradicting the input assumption. In a three-term relation, one sign occurs once and the other twice. Moving the single term to the other side expresses a rank-one positive semidefinite matrix as a positive combination of two rank-one matrices with distinct ranges. That combination has rank two: its kernel is the intersection of the two distinct orthogonal planes. This is a contradiction.

Consequently the matrix

\[
R_{ab}=\langle P_a,P_b\rangle_F=C_{ab}^2
\]

is positive definite. Define three symmetric matrices

\[
D_a=\sum_{b=1}^3(R^{-1})_{ab}P_b.
\]

They satisfy

\[
x_c^\top D_ax_c=\sum_b(R^{-1})_{ab}C_{bc}^2=\delta_{ac}.
\]

Therefore the explicit homogeneous quartic

\[
p_y(x)=\sum_{a=1}^3 y_a(x^\top D_ax)^2 \tag{3}
\]

interpolates the dataset exactly, for arbitrary signed labels.

It is also representable by the original architecture whenever the lower matrices \(a_ja_j^\top\) span \(\operatorname{Sym}_3\): choose three rows of \(W\) so that their matrices \(M_i\) equal \(D_1,D_2,D_3\), set the corresponding \(w_i=n\sqrt3\,y_i\), and set other readout weights to zero. This is an expressivity construction, not the initialized training trajectory. Such a lower spanning set exists already with six rows, for example the three coordinate vectors and their three pairwise sums. At Gaussian initialization with \(n\ge6\), spanning holds almost surely: the associated determinant is a nonzero polynomial in the first six rows, and a nonzero polynomial has a Lebesgue-null zero set, by induction using the finitely many roots of a nonzero one-variable polynomial and Fubini's theorem.

The convex lifted loss has no corresponding residual degeneracy. If \(v_a=v(x_a)\), its gradient with respect to \(B\) is

\[
\nabla_B L=\frac23\sum_a r_av_av_a^\top.
\]

The matrices \(v_av_a^\top\) are independent: if \(d_a=\operatorname{svec}(D_a)\), then \(d_a^\top v_b=\delta_{ab}\), so contraction of a purported dependence with \(d_a\) on both sides extracts its \(a\)-th coefficient. In particular,

\[
\left\|\nabla_B L\right\|_F^2
=\frac49 r^\top C^{\circ4}r
\ge\frac43\lambda_{\min}(C^{\circ4})L, \tag{4}
\]

where \(C^{\circ4}_{ab}=C_{ab}^4\) and its smallest eigenvalue is strictly positive. Equation (4) concerns gradient descent in \(B\); it does not apply unchanged to training \(A,W,w\).

## 3. The lift does not close the original dynamics

An exact Euler step has increments \(\Delta A,\Delta W,\Delta w\). If \(\Delta a_j\) is the corresponding lower-row increment, then

\[
\Delta u_j=\operatorname{svec}
\left(a_j\Delta a_j^\top+\Delta a_j a_j^\top+
\Delta a_j\Delta a_j^\top\right),
\]

and direct multiplication gives

\[
M^+=M+\frac1{\sqrt3}
\left(W\Delta U+\Delta W U+\Delta W\Delta U\right),
\qquad
B^+=\frac1{n\sqrt3}(M^+)^\top
\operatorname{diag}(w+\Delta w)M^+. \tag{5}
\]

These equations depend on the factorization, not only on \(B\). For a concrete check, every state with \(w=0\) has \(B=0\), but its first update is

\[
f_a^+=\tau\sum_bQ_{ab}y_b,
\qquad Q_{ab}=\frac1n(h_a^{(2)})^\top h_b^{(2)}.
\]

Replacing \(A\) by \(sA\), while keeping \(W\) fixed and \(w=0\), preserves \(B=0\) and multiplies \(Q\) by \(s^8\). Thus no update depending only on the current quartic predictor and residual can reproduce all the original factorized updates.

For reference, define the empirical Gram matrices

\[
Q_{ab}=\frac1n(h_a^{(2)})^\top h_b^{(2)},\quad
S_{ab}=\frac1n(h_a^{(1)})^\top h_b^{(1)},\quad
T^{(\ell)}_{ab}=\frac1n(\delta_a^{(\ell)})^\top
\delta_b^{(\ell)},
\]

where

\[
\delta_a^{(2)}=\frac2{\sqrt3}w\odot z_a^{(2)},\qquad
\delta_a^{(1)}=\frac2{\sqrt3}z_a^{(1)}\odot
(W^\top\delta_a^{(2)}).
\]

The exact first variation of the prediction under the Euler direction is

\[
f^+=f-\tau Kr+O(\tau^2),\qquad
K=Q+S\circ T^{(2)}+C\circ T^{(1)}. \tag{6}
\]

The remainder here is only a fixed-state finite-width polynomial expansion; no uniform time or width bound is asserted. Each term in \(K\) is a parameter-gradient Gram. Formula (6) displays the missing bridge: the coercive lifted gradient in (4) is pulled back through a factor-dependent map that may be singular, and simultaneous Euler also has higher-order terms.

The missing moments can be identified directly in coefficient space. At the current state define

\[
\mathcal R=\sum_a r_av_av_a^\top,\qquad
H=\frac1nU^\top U,\qquad
J=\frac1n\sum_i w_i^2m_im_i^\top,
\]

and the fourth-moment operator on symmetric six-by-six matrices

\[
\mathcal M_4(D)=\frac1n\sum_i(m_i^\top Dm_i)m_im_i^\top.
\]

Here \(B\) is a third-degree factor moment, whereas \(\mathcal M_4\) and \(J\) are fourth-degree moments. Taking the first variation along the actual simultaneous Euler direction and separating its parameter blocks gives

\[
\left.\frac{dB^+}{d\tau}\right|_{\tau=0}
=-\frac13\mathcal M_4(\mathcal R)
-\frac29(H\mathcal R J+J\mathcal R H)
+\left.\frac{dB^+}{d\tau}\right|_{A\text{ block}}. \tag{6a}
\]

This is a decomposition of the actual direction, not a proposal to freeze any layer. To verify the first term, use
\(dw_i^+/d\tau=-m_i^\top\mathcal Rm_i/\sqrt3\) in (2). For the second, the \(W\) block alone contributes

\[
\left.\frac{dm_i^+}{d\tau}\right|_{W\text{ block}}
=-\frac{2w_i}{3\sqrt3}H\mathcal Rm_i.
\]

Substitution into the two occurrences of \(M\) in (2) yields the displayed coefficient \(-2/9\). The final term includes the lower factor correlations; the first two terms already demonstrate what must be closed in addition to \(B\).

Three samples restrict \(\mathcal R\) to the span of \(v_av_a^\top\), but do not express the required three fourth-moment queries in terms of \(B\). In sample coordinates \(q_i=(z_{i,1}^{(2)},z_{i,2}^{(2)},z_{i,3}^{(2)})\), this discrepancy is simply

\[
f_a=\frac1{n\sqrt3}\sum_i w_iq_{i,a}^2,
\quad Q_{ab}=\frac1{3n}\sum_iq_{i,a}^2q_{i,b}^2,
\quad T^{(2)}_{ab}=\frac4{3n}\sum_iw_i^2q_{i,a}q_{i,b}.
\tag{6b}
\]

The three predictions do not determine the even moments in the last two expressions. Nor does simply adjoining \(J\) close the elementary moment algebra: the first canonical readout update already gives, with \(\mathcal R_y=\sum_a y_av_av_a^\top\),

\[
J_1=\frac{\tau^2}{3n}\sum_i
(m_{i,0}^\top\mathcal R_y m_{i,0})^2m_{i,0}m_{i,0}^\top, \tag{6c}
\]

a sixth-degree moment. Its initial Gaussian evaluation is available; the subsequent trained law is not asserted to remain Gaussian. The supplied source explicitly computes its non-Gaussian polynomial responses and additional source covariances.

The exact sign symmetries do not remove these quantities. Flipping one upper row of \(W\) flips that neuron's entire \(q_i\) and preserves \(w_i\), its squared features, and the lower update. Thus the canonical initialization and updates preserve upper-row sign symmetry, which forces odd \(q_i\)-moments to vanish but leaves every moment in (6a)–(6c) even. Lower-row sign symmetry similarly preserves \(a_ja_j^\top\). Input-rotation symmetry states dependence on \(C\); it does not identify different even factor moments for a fixed dataset. Generic fixed data and unequal labels give no additional sample-permutation symmetry to use.

This establishes a precise **missing closure**, not a theorem that every possible finite closure is impossible. To obtain a quotient proof, one must derive identities on the actual canonical history that evaluate the restricted operator \(\mathcal M_4\), the matrix \(J\), the lower contribution in (6a), and the finite-Euler higher-order terms from a fixed finite state, or control their cumulative residual pairing without closing them. The fixed input degree, three-sample restriction, and these sign symmetries supply no such identity. An arbitrary-factor example cannot rule out an additional identity restricted to the canonical history; none has been proved here.

## 4. Stationary errors are completely unfitted samples

There is a sharper factor-geometry statement than expressivity. Suppose at a finite-width stationary point that the three vectors \(h_a^{(1)}\in\mathbb R^n\) are linearly independent. Stationarity of row \(i\) of \(W\) gives

\[
0=\sum_a r_aw_i z_{i,a}^{(2)}h_a^{(1)}.
\]

The omitted multiplicative constant is \(4/(3n\sqrt3)\), which is nonzero. Independence implies

\[
w_i r_a z_{i,a}^{(2)}=0\quad\text{for every }i,a. \tag{7}
\]

If \(r_a\ne0\), every term \(w_i(z_{i,a}^{(2)})^2\) therefore vanishes. Equation (1) gives \(f_a=0\), and hence \(r_a=-y_a\). Thus every stationary sample is either fitted exactly or has zero prediction. In particular, the possible stationary loss values under this rank condition are among

\[
\left\{\frac13\sum_{a\in I}y_a^2:
I\subseteq\{1,2,3\}\right\}. \tag{8}
\]

There is also an explicit negative-curvature direction when the stationary readout has both positive and negative entries. Choose a sample \(a\) with \(r_a\ne0\), and a neuron \(i\) with \(w_i r_a<0\). By (7), \(z_{i,a}^{(2)}=0\). The lower-feature independence supplies a row perturbation \(d\in\mathbb R^n\) with

\[
d^\top h_b^{(1)}=\delta_{ab}.
\]

Change only row \(i\) of \(W\) to \(W_{i,:}+t d^\top\). Only sample \(a\)'s prediction changes, by exactly \(w_i t^2/(n\sqrt3)\). Therefore

\[
L(t)-L(0)
=\frac{2r_aw_i}{3n\sqrt3}t^2+
\frac{w_i^2}{9n^2}t^4. \tag{9}
\]

The quadratic coefficient is negative. This proves that a noninterpolating stationary point with the stated feature rank and both readout signs is a saddle.

Neither feature-rank preservation at finite steps nor (8)–(9) proves convergence or finite hitting. A trajectory may fail to have a controlled limiting state; a limiting factorization may lose rank or readout signs; avoiding saddles requires an argument for this exact initialization and dynamics; and a population limit needs estimates independent of width. None of these is supplied by the stationary classification alone.

## 5. Homogeneity balances have nonzero Euler defects

Define the finite-width squared parameter sizes

\[
E_A=\frac1n\|A\|_F^2,\qquad
E_W=\|W\|_F^2,\qquad
E_w=\frac1n\|w\|^2.
\]

The predictor has parameter degrees four in \(A\), two in \(W\), and one in \(w\). The exact update can be written

\[
\Delta A=-\tau\sum_a r_a\delta_a^{(1)}x_a^\top,
\quad
\Delta W=-\frac\tau n\sum_a r_a
\delta_a^{(2)}(h_a^{(1)})^\top,
\quad
\Delta w=-\tau\sum_a r_a h_a^{(2)}.
\]

For example,
\((\delta_a^{(1)})^\top z_a^{(1)}=4nf_a\),
\((\delta_a^{(2)})^\top z_a^{(2)}=2nf_a\),
and \(w^\top h_a^{(2)}=nf_a\).
Expanding squared norms, including the squared increments, yields

\[
\begin{aligned}
E_A^+-E_A&=-8\tau r^\top f+
\tau^2r^\top(C\circ T^{(1)})r,\\
E_W^+-E_W&=-4\tau r^\top f+
\tau^2r^\top(S\circ T^{(2)})r,\\
E_w^+-E_w&=-2\tau r^\top f+
\tau^2r^\top Qr.
\end{aligned} \tag{10}
\]

Consequently the two radial balances obey the exact discrete identities

\[
\begin{aligned}
(E_A-4E_w)^+-(E_A-4E_w)
&=\tau^2r^\top(C\circ T^{(1)}-4Q)r,\\
(E_W-2E_w)^+-(E_W-2E_w)
&=\tau^2r^\top(S\circ T^{(2)}-2Q)r.
\end{aligned} \tag{11}
\]

At the prescribed initialization both backward Grams vanish. Already the first step changes these quantities by

\[
-4\tau^2 y^\top Q_0y,
\qquad -2\tau^2 y^\top Q_0y,
\]

respectively. In population,
\((Q_0)_{ab}=(11+8C_{ab}^2+8C_{ab}^4)/27\), as in the assigned source. It is positive definite because it includes the positive definite summand \((8/27)C^{\circ2}\). Thus these defects are strictly negative whenever \(y\ne0\). Treating the corresponding continuous-time radial invariants as exact invariants of the required Euler scheme is invalid even at the first step.

The identities hold at every finite width and fixed step. Their finite products and normalized pairings have the fixed-step population limits supplied by the assigned source. For the diverging initial quantity \(E_W\), one may equivalently use \(E_W-E_{W,0}\) in (10)–(11); the increments are finite and the formulas are unchanged.

## 6. Exact obstructions to geometry-only global progress

Positive-loss stationary factorizations exist despite the interpolation construction (3). They can match any positive prescribed global size values \(\alpha,\rho\). For any \(n\ge2\), choose a unit vector \(u\in\mathbb R^3\) and set all rows of \(A\) equal to \(\sqrt\alpha\,u^\top\). Then \(E_A=\alpha\), and every \(h_a^{(1)}\) is a scalar multiple of the all-ones vector \(\mathbf1\in\mathbb R^n\). Choose a nonzero matrix \(W\) with

\[
W\mathbf1=0,\qquad \|W\|_F^2=\rho,
\]

and set \(w=0\). Such a matrix exists because \(\mathbf1^\perp\) has positive dimension; choose a nonzero row in that space and rescale its norm to \(\sqrt\rho\). Then \(z_a^{(2)}=h_a^{(2)}=0\) on all three samples, so all parameter gradients vanish and

\[
f=0,\qquad L=\frac13\|y\|^2,
\qquad E_A-4E_w=\alpha,\qquad E_W-2E_w=\rho. \tag{12}
\]

One may take \(\alpha=E_{A,0}\) and \(\rho=E_{W,0}\) for any realized Gaussian initialization; in population \(\alpha\to3\) and \(\rho/n\to1\). For \(\|y\|^2>3/2\), this stationary point exceeds the target threshold. It is **not** asserted to be reachable from the prescribed Gaussian initialization. Its role is precise: no positive progress bound depending only on the dataset and these global radial balances can hold on their entire level set.

Even keeping full lower-feature rank does not make every local minimum global. Choose any \(A\) whose lower features are independent, set \(W=0\), take every \(w_i>0\), and let every label satisfy \(y_a<0\). All gradients vanish. In a neighborhood retaining \(w_i>0\), every output is nonnegative because it is a positive sum of squares. Hence

\[
(f_a-y_a)^2\ge y_a^2
\]

for each sample, with equality at \(W=0\). This is a positive-loss, non-strict local minimum. Again this changes the parameter state, not the initialization of the question; it refutes a landscape-only assertion that unrestricted signed readout weights automatically remove all bad local minima.

The remaining implication needed for the actual problem is therefore dynamical and specific to the initialized population Euler path. One would need a proved estimate that prevents the relevant factor degeneracy or other loss of residual progress until \(L\le1/2\), together with control of the higher-order simultaneous-Euler terms for one fixed common step. Alternatively, a direct finite-step witness could bypass asymptotic dynamics. The quartic lift, exact interpolation, stationary classification, and radial identities above do not currently provide either bridge. Fixed-step positive definiteness, an assumed invariant region, convergence of a substituted gradient flow, or convergence of gradient descent in \(B\) would not resolve that gap.

**Route status:** exact structural results established; the universal hitting theorem remains open on this route. Reopen this route upon a trajectory-specific factor coercivity estimate, or a discrete mechanism controlling the defects in (11) and excluding the singular stationary configurations before the target loss is reached.
