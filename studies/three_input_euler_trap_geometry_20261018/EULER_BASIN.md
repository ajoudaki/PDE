# A checkable open basin for simultaneous Euler training

Author: scoped agent `trap_euler_basin`, 2026-10-18. Claim status: exact
finite-width conditional theorems with proofs below; not independently reviewed
or promoted. The input scope was the supervisor's network specification,
required instructions and skills, and `docs/notation.qmd`. No other study or
scientific source was read. Before this candidate was frozen, the supervisor
communicated another route's proposed full-rank/sign classification and suggested
the mixed-label extension. Accordingly this is a guided derivation, not an
independent blind attempt. Every estimate used below is derived here.

The sufficient condition is concrete: the three lower feature columns are
linearly independent, all stored readout coordinates have one strict sign,
the network fits the labels of that sign, and the second preactivations vanish
on the other samples. These equilibria have open basins for the exact
simultaneous Euler update, uniformly over all sufficiently small future step
choices. No block is frozen. Zero labels can be included, at the cost of a
weaker convergence rate.

## Model and the equilibrium certificate

Fix width \(n\ge3\), three unit inputs \(x_a\in\mathbb R^3\), and real labels
\(y_a\), where \(a=1,2,3\). The state consists of
\(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\). Componentwise powers are understood in

\[
 z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^{\odot2}/\sqrt3,\quad
 z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=(z_a^{(2)})^{\odot2}/\sqrt3,
 \qquad f_a=\frac{w^Th_a^{(2)}}n.
\]

Thus the first-layer convention here is exactly the assignment's \(Ax_a\),
without an additional input normalization. Define

\[
 r_a=f_a-y_a,\qquad \mathcal L=\frac13\sum_{a=1}^3r_a^2,
 \qquad H=[h_1^{(1)},h_2^{(1)},h_3^{(1)}]\in\mathbb R^{n\times3}.
\]

Writing the flattened parameter as \(\theta=(A,W,w)\), the mobility matrix is
\(D=\operatorname{diag}(nI,I,nI)\). The exact update is

\[
 \theta_{j+1}=\theta_j-h_jD\nabla_\theta\mathcal L(\theta_j).
\]

This is the assignment's update with \(\tau_j=2h_j/3\). Introduce only for
the proof the Euclidean coordinate

\[
 \xi=(A/\sqrt n,W,w/\sqrt n),\qquad
 \Phi(\xi)=\mathcal L(\sqrt n\xi_A,\xi_W,\sqrt n\xi_w).
\]

Then \(\xi_{j+1}=\xi_j-h_j\nabla\Phi(\xi_j)\), and explicitly

\[
 \|\xi-\xi_*\|_2^2
 =\frac{\|A-A_*\|_F^2}{n}+\|W-W_*\|_F^2
  +\frac{\|w-w_*\|_2^2}{n}.
\]

Fix a sign \(s\in\{-1,1\}\). At states with \(b_i=sw_i>0\), set

\[
 t_a=sf_a=\frac1{n\sqrt3}\sum_{i=1}^n b_i(z_{ia}^{(2)})^2\ge0,
 \qquad v_a=sy_a.
\]

The index sets \(P=\{a:v_a>0\}\), \(N=\{a:v_a<0\}\), and
\(Z=\{a:y_a=0\}\) depend only on the fixed data and \(s\). A certified
equilibrium \(\theta_*\) satisfies

\[
 \sigma_*:=\sigma_{\min}(H_*)>0,\qquad
 b_*:=\min_i(sw_{*,i})>0,
 \qquad
 t_{*,a}=v_a\quad(a\in P),\qquad
 z_{*,a}^{(2)}=0\quad(a\in N\cup Z).
 \tag{1}
\]

We require \(N\ne\varnothing\), so its loss is strictly positive:

\[
 \mathcal L_*:=\frac13\sum_{a\in N}y_a^2>0.
 \tag{2}
\]

This is an equilibrium of all three blocks: on \(P\), the residual vanishes;
on \(N\cup Z\), both \(h_a^{(2)}\) and the backpropagated second-layer
signal \(2w\odot z_a^{(2)}/\sqrt3\) vanish.

For every state with the same strict readout sign, the excess loss has the
exact nonnegative decomposition

\[
 \begin{split}
 E:=\mathcal L-\mathcal L_*
 =\frac13\bigg[
   \sum_{a\in P}(t_a-v_a)^2
   +\sum_{a\in N}\bigl(t_a^2+2|v_a|t_a\bigr)
   +\sum_{a\in Z}t_a^2\bigg].
 \end{split}
 \tag{3}
\]

In particular, every state of that sign has loss at least \(\mathcal L_*\).
Within this sign region, \(E=0\) holds exactly at the configurations described
by the prediction/preactivation conditions in (1), and all such configurations
are stationary. The sign region alone is not asserted to be invariant; that
fact is proved locally below from a finite path-length estimate.

## Explicit constants from the present equilibrium

The following conservative formulas make the neighborhood and step restriction
fully checkable using current data. All norms are ordinary Euclidean/Frobenius
norms. Set

\[
 \begin{gathered}
 a_* = \|A_*\|_F,\qquad
 \alpha=a_*+1,\quad B=\|W_*\|_F+1,\quad c=\|w_*\|_2+1,\quad
 Y=\max_a|y_a|,\quad C=\frac1{3\sqrt3\,n},\\
 F_0=CcB^2\alpha^4,\\
 F_1=C\left(4\sqrt n\,cB^2\alpha^3+2cB\alpha^4+\sqrt n\,B^2\alpha^4\right),\\
 F_2=C\left(12ncB^2\alpha^2+2c\alpha^4+16\sqrt n\,cB\alpha^3
                  +8nB^2\alpha^3+4\sqrt n\,B\alpha^4\right),\\
 M=2\left(F_1^2+(F_0+Y)F_2\right),\qquad
 \nu=\min_{a:y_a\ne0}|y_a|.
 \end{gathered}
 \tag{4}
\]

The minimum defining \(\nu\) is nonempty because \(N\ne\varnothing\).
Choose

\[
 \rho=\min\left\{
 \frac1{2\sqrt n},\quad
 \frac{b_*}{2\sqrt n},\quad
 \frac{\sigma_*}{2\sqrt n(2a_*+1)},\quad
 \frac{\nu}{2F_1}\right\}>0.
 \tag{5}
\]

The last entry may be omitted when \(P\) is empty. On the closed Euclidean
ball \(\|\xi-\xi_*\|_2\le\rho\), these constants ensure

\[
 sw_i\ge b_*/2,\qquad \sigma_{\min}(H)\ge\sigma_*/2,
 \qquad t_a\ge v_a/2\quad(a\in P).
 \tag{6}
\]

Here are the derivations. For \(\|\xi-\xi_*\|_2\le1/\sqrt n\), the raw
parameter norms are bounded by \(\alpha,B,c\), respectively. The explicit
multilinear form of \(f_a\) contains four factors \(A\), two \(W\), and one
\(w\), with coefficient \(C\):

\[
 f_a=C\sum_iw_i
  \left[\sum_jW_{ij}(A_jx_a)^2\right]^2.
 \tag{7}
\]

The corresponding seven-linear form has absolute value bounded by the product
of the Euclidean/Frobenius norms times \(C\). Indeed, for four independent
first-layer matrices and two hidden matrices its two inner vectors are
\(W_1[(A_1x_a)\odot(A_2x_a)]\) and
\(W_2[(A_3x_a)\odot(A_4x_a)]\); apply
\(\|u\odot v\|_2\le\|u\|_2\|v\|_2\) and Cauchy--Schwarz to their
pairing with \(w\). A unit direction in \(\xi\) changes raw \(A,W,w\) by
norms at most \(\sqrt n,1,\sqrt n\). Differentiating (7) once and twice
therefore gives exactly the upper bounds \(F_1,F_2\) in (4): the second
derivative counts are \(4\cdot3\), \(2\cdot1\), \(2\cdot4\cdot2\),
\(2\cdot4\cdot1\), and \(2\cdot2\cdot1\) for the respective block pairs.
Consequently

\[
 |f_a|\le F_0,\quad \|\nabla_\xi f_a\|_2\le F_1,\quad
 \|\nabla_\xi^2f_a\|_{\mathrm{op}}\le F_2,\quad
 \|\nabla^2\Phi\|_{\mathrm{op}}\le M
 \tag{8}
\]

throughout that larger ball. The last inequality follows by differentiating
\(\Phi=\sum_a(f_a-y_a)^2/3\).

The readout margin in (6) follows from
\(\|w-w_*\|_\infty\le\sqrt n\rho\). For the feature rank, the unit-input
assumption and the difference of two squares give

\[
 \|H-H_*\|_{\mathrm{op}}
 \le\|H-H_*\|_F
 \le\|A-A_*\|_F(\|A\|_F+\|A_*\|_F)
 \le\sqrt n\rho(2a_*+1)\le\sigma_*/2.
 \tag{9}
\]

In the middle inequality the factor \(1/\sqrt3\) in each of the three
feature columns cancels against the square root from summing their squared
bounds. The singular-value conclusion follows by applying the triangle
inequality to \(Hu=H_*u+(H-H_*)u\) for unit \(u\in\mathbb R^3\).
Finally, \(|t_a-t_{*,a}|\le F_1\rho\le\nu/2\) proves the good-sample
margin. Every constant is obtained before evolving the system.

## Gradient bounds from the lower feature geometry

Define the \(n\times3\) matrix \(Q\) by its columns

\[
 Q_a=\frac4{3n\sqrt3}(t_a-v_a)b\odot z_a^{(2)}.
\]

Direct differentiation of the actual loss gives
\(\nabla_W\mathcal L=QH^T\). For any row vector \(q\in\mathbb R^3\),
\(\|qH^T\|_2\ge\sigma_{\min}(H)\|q\|_2\), and hence

\[
 \begin{split}
 \|\nabla\Phi\|_2^2
 &\ge\|\nabla_W\mathcal L\|_F^2
 \ge \sigma_{\min}(H)^2\|Q\|_F^2\\
 &\ge\frac{16\sigma_{\min}(H)^2\min_i b_i}{9\sqrt3\,n}
       \sum_{a=1}^3(t_a-v_a)^2t_a\\
 &\ge\frac{2\sigma_*^2b_*}{9\sqrt3\,n}
       \sum_{a=1}^3(t_a-v_a)^2t_a.
 \end{split}
 \tag{10}
\]

For the second line, substitute
\(\sum_i b_i^2(z_{ia}^{(2)})^2\ge(\min_i b_i)\sum_i b_i(z_{ia}^{(2)})^2
=(\min_i b_i)n\sqrt3\,t_a\). This lower bound uses one block of the
gradient; the norm on the left still controls the simultaneous motion of
every block.

Suppose first that all labels are nonzero. On \(P\), (6) gives
\((t-v)^2t\ge(\nu/2)(t-v)^2\). On \(N\), put \(q=|v|\ge\nu\). Since

\[
 (t+q)^2t-\frac q2(t^2+2qt)=t^3+\frac{3q}{2}t^2\ge0,
\]

equations (3) and (10) yield the explicit local gradient inequality

\[
 \|\nabla\Phi\|_2^2\ge\lambda E,
 \qquad \lambda=\frac{\sigma_*^2b_*\nu}{3\sqrt3\,n}>0.
 \tag{11}
\]

If zero labels are present, retain all the same constants and set

\[
 E_{\max}=(F_0+Y)^2,\qquad
 m_0=\min\left\{1,\frac{\nu}{2\sqrt{3E_{\max}}}\right\},\qquad
 \kappa=\frac{2\sigma_*^2b_*m_0}{3\sqrt3\,n}>0.
 \tag{12}
\]

Writing \(e_a\) for each sample's nonnegative summand in the brackets of
(3), one has \(e_a\le3E_{\max}\). For a nonzero label, the preceding bound
gives \((t_a-v_a)^2t_a\ge(\nu/2)e_a\ge m_0e_a^{3/2}\). For a zero label,
the left side equals \(t_a^3=e_a^{3/2}\). Convexity of \(u^{3/2}\) gives

\[
 \sum_a e_a^{3/2}\ge\frac{(\sum_a e_a)^{3/2}}{\sqrt3}=3E^{3/2},
\]

so the general-label replacement of (11) is

\[
 \|\nabla\Phi\|_2^2\ge\kappa E^{3/2}.
 \tag{13}
\]

## Open Euler basin and convergence

**Theorem 1 (nonzero labels).** Let (1)--(2) hold and assume every label is
nonzero. Compute (4)--(5) and (11), and set

\[
 h_0=\min\{M^{-1},\lambda^{-1}\},\qquad
 \mathcal U=\left\{\xi:\ \|\xi-\xi_*\|_2<\rho,
 \quad\|\xi-\xi_*\|_2+4\sqrt{E(\xi)/\lambda}<\rho/2\right\}.
 \tag{14}
\]

The set \(\mathcal U\) is an open neighborhood of \(\xi_*\), and every
trajectory started in it, with arbitrary steps \(0\le h_j\le h_0\), satisfies

\[
 \begin{gathered}
 \|\xi_j-\xi_*\|_2<\rho/2,\qquad
 \mathcal L(\theta_j)\ge\mathcal L_*>0,\\
 \sum_{j=0}^{\infty}\|\xi_{j+1}-\xi_j\|_2
 \le4\sqrt{E(\xi_0)/\lambda},\\
 E(\xi_j)\le E(\xi_0)
 \exp\left(-\frac\lambda2\sum_{k<j}h_k\right).
 \end{gathered}
 \tag{15}
\]

Thus the full state converges. If \(\sum_jh_j=\infty\), its limit is an
equilibrium satisfying (1) with loss exactly \(\mathcal L_*\).

The restriction \(\|\xi-\xi_*\|<\rho\) in (14) merely places the
definition in the region where the nonnegative expression for \(E\) is
certified; the other inequality already implies distance less than \(\rho/2\).

**Proof.** Put \(g_j=\nabla\Phi(\xi_j)\). At the equilibrium,
\(\nabla\Phi(\xi_*)=0\). Equation (8), integrated along the segment from
\(\xi_*\) to a point in the ball of radius \(\rho/2\), gives
\(\|g_j\|_2\le M\|\xi_j-\xi_*\|_2\). Consequently an Euler candidate
with \(h_j\le1/M\) lies in the ball of radius \(\rho\):

\[
 \|\xi_j-h_jg_j-\xi_*\|_2
 \le(1+h_jM)\|\xi_j-\xi_*\|_2<\rho.
 \tag{16}
\]

The whole step segment lies in that convex ball, so integrating the Hessian
bound in (8) gives the descent estimate

\[
 0\le E_{j+1}\le E_j-h_j(1-Mh_j/2)\|g_j\|_2^2
             \le E_j-\frac{h_j}{2}\|g_j\|_2^2.
 \tag{17}
\]

The initial nonnegativity on the left is justified by (3) at the candidate
point; it has not been assumed for an unknown future trajectory. For
\(E_j>0\), use (11) to obtain

\[
 \sqrt{E_j}-\sqrt{E_{j+1}}
 \ge\frac{h_j\|g_j\|_2^2}{4\sqrt{E_j}}
 \ge\frac{\sqrt\lambda}{4}h_j\|g_j\|_2.
 \tag{18}
\]

When \(E_j=0\), the state is stationary by (3), so the step is zero and
(18) remains valid. Summing (18) up to any candidate step proves that its
distance from the starting point is at most \(4\sqrt{E_0/\lambda}\).
The strict budget in (14) therefore places that candidate back in the ball
of radius \(\rho/2\). This closes the induction and proves invariance
without presupposing it. Summing to infinity yields the path-length bound.

Equations (11) and (17) also give
\(E_{j+1}\le(1-\lambda h_j/2)E_j\), with the factor in \([1/2,1]\)
by (14). The inequality \(1-u\le e^{-u}\) proves the rate. Finite total
path length makes the state sequence Cauchy, and the finite-dimensional
Euclidean space is complete. If the total step sum diverges, the rate gives
\(E_j\to0\). Continuity and the positive margins preserved in the smaller
ball then give exactly the equilibrium conditions and loss claimed. \(\square\)

**Theorem 2 (zero labels permitted).** Under (1)--(2), with arbitrary labels,
compute (12), set \(h_0=M^{-1}\), and replace (14) by the open neighborhood

\[
 \mathcal U_0=\left\{\xi:\ \|\xi-\xi_*\|_2<\rho,
 \quad\|\xi-\xi_*\|_2+\frac{8E(\xi)^{1/4}}{\sqrt\kappa}<\rho/2\right\}.
 \tag{19}
\]

Every sequence \(0\le h_j\le h_0\) started there stays in the same smaller
ball, has loss at least \(\mathcal L_*>0\), and has total path length at most
\(8E(\xi_0)^{1/4}/\sqrt\kappa\). If the initial excess is positive and no
iterate has already reached zero excess, then

\[
 E(\xi_j)\le
 \left(E(\xi_0)^{-1/2}+\frac\kappa4\sum_{k<j}h_k\right)^{-2}.
 \tag{20}
\]

The full state again converges, and a divergent step sum makes its limit a
positive-loss equilibrium of loss \(\mathcal L_*\).

**Proof.** Keep the candidate-step argument (16)--(17). Concavity of
\(u^{1/4}\), or direct integration of its decreasing derivative, gives

\[
 E_j^{1/4}-E_{j+1}^{1/4}
 \ge\frac{E_j-E_{j+1}}{4E_j^{3/4}}
 \ge\frac{h_j\|g_j\|_2^2}{8E_j^{3/4}}
 \ge\frac{\sqrt\kappa}{8}h_j\|g_j\|_2,
\]

using (13). The same induction now uses the budget in (19). For positive
excess, convexity of \(u^{-1/2}\) and (13),(17) give

\[
 E_{j+1}^{-1/2}-E_j^{-1/2}
 \ge\frac{E_j-E_{j+1}}{2E_j^{3/2}}\ge\frac\kappa4h_j.
\]

Summing proves (20). If a step reaches \(E=0\), all subsequent steps vanish;
the conclusions hold directly. The remaining assertions follow exactly as
in Theorem 1. \(\square\)

The path-length estimates also apply after any restart within the proved
trajectory. The steps may be chosen adaptively from all past states. Neither
the proof nor its constants use their future values, a positive lower bound
on individual steps, or square-summability of the steps. If \(\sum_jh_j<\infty\),
the state still converges and its loss remains positive, but its limit need
not be stationary or have loss exactly \(\mathcal L_*\).

## A certificate using only the current state

The reference equilibrium need not be supplied by an oracle or a future
trajectory. Suppose the current state has \(\sigma_{\min}(H)>0\), a strict
common readout sign \(s\), and at least one label with \(sy_a<0\). Compute
\(b,t,v\) as above. Keep \(A_*=A\) and \(w_*=w\), and prescribe target second
preactivation columns by

\[
 \widehat z_a^{(2)}=
 \begin{cases}
   \sqrt{v_a/t_a}\,z_a^{(2)}, & v_a>0,\ t_a>0,\\
   \sqrt{n\sqrt3\,v_a/b_1}\,e_1, & v_a>0,\ t_a=0,\\
   0, & v_a\le0,
 \end{cases}
\]

where \(e_1\in\mathbb R^n\) is the first coordinate vector. Set

\[
 W_*=W+
 [\widehat z_1^{(2)}-z_1^{(2)},
  \widehat z_2^{(2)}-z_2^{(2)},
  \widehat z_3^{(2)}-z_3^{(2)}](H^TH)^{-1}H^T.
 \tag{22}
\]

Multiplication by \(H\) gives exactly
\(W_*h_a^{(1)}=\widehat z_a^{(2)}\). The displayed rescaling or single-coordinate
choice gives \(sf_{*,a}=v_a\) on \(P\), and the zero choice gives the remaining
conditions in (1). Thus this is an explicit equilibrium with loss (2).
All quantities are calculated from the current state and fixed data.

Compute the constants of the applicable theorem at this constructed
equilibrium. The current transformed distance is exactly
\(d_0=\|W-W_*\|_F\), because the other two blocks were kept fixed. Therefore
the directly checkable inequalities

\[
 d_0+4\sqrt{(\mathcal L(\theta)-\mathcal L_*)/\lambda}<\rho/2
 \quad\hbox{or}\quad
 d_0+\frac{8(\mathcal L(\theta)-\mathcal L_*)^{1/4}}{\sqrt\kappa}<\rho/2
 \tag{23}
\]

certify the all-future-step trapping conclusions of Theorem 1 or Theorem 2,
respectively. No invariant region or future bound is an input to this test.
Failure of the test is inconclusive; its constants are deliberately
conservative. At every equilibrium satisfying (1), the construction returns
that equilibrium, and locally all good \(t_a\)'s are positive. The construction
is continuous there, so (23) holds on an open neighborhood of each such
equilibrium.

## Nondegeneracy and existence in the specified input geometry

When all labels are nonzero, (1) defines a smooth manifold of local minima
near \(\theta_*\), with positive Hessian transverse to that manifold. This
statement can be checked without assuming a critical manifold in advance.
Because \(H_*\) has rank three, select three of its rows forming an invertible
matrix. The same minor remains invertible nearby. Given nearby \(A,w\), the
remaining columns of \(W\), and any desired \(n\times3\) matrix of second
preactivations, the three selected columns of \(W\) are determined by a
linear equation with that invertible minor. Thus the second preactivation
columns are independent local coordinates.

For a good sample \(a\in P\), choose an index \(i_a\) with
\(z_{*,i_a a}^{(2)}\ne0\), which exists because \(t_{*,a}=v_a>0\).
The constraint \(t_a=v_a\) can be solved explicitly in these local coordinates:

\[
 z_{i_a a}^{(2)}
 =\operatorname{sign}(z_{*,i_a a}^{(2)})
 \sqrt{\frac{n\sqrt3\,v_a-\sum_{i\ne i_a}b_i(z_{ia}^{(2)})^2}{b_{i_a}}}.
\]

The argument of the square root is strictly positive near the reference
state. Bad samples instead impose all \(n\) coordinate equations
\(z_a^{(2)}=0\). The constraints are independent across samples, so this
explicit construction gives a local manifold of codimension
\(|P|+n|N|\). Its tangent space is the common kernel of those linearized
constraints. Differentiating (3) twice at the equilibrium, for a parameter
direction \(u\), gives

\[
 \begin{split}
 \nabla^2\mathcal L(\theta_*)[u,u]
 &=\frac23\sum_{a\in P}(df_a[u])^2\\
 &\quad+\frac4{3n\sqrt3}\sum_{a\in N}|y_a|
         \sum_i b_{*,i}\bigl(dz_{ia}^{(2)}[u]\bigr)^2.
 \end{split}
 \tag{21}
\]

All coefficients are positive, so the Hessian is positive away from the
tangent kernel. In the Euclidean \(\xi\) coordinate this gives the same
kernel and positivity after the corresponding invertible linear coordinate
change. The manifold includes scale symmetries; an isolated positive-definite
minimum in the full parameter coordinates is neither needed nor asserted.
Zero labels contribute quartic normal directions, explaining the weaker
gradient inequality in Theorem 2.

The certificate is nonempty for the assignment's data. If the three unit
inputs have no parallel or antiparallel pair, then the three symmetric matrices
\(x_ax_a^T\) are linearly independent. To prove this, a dependence with two
nonzero coefficients would identify two rank-one ranges and force a parallel
pair. A dependence with three nonzero coefficients must have both signs,
since these matrices are nonzero positive semidefinite. Moving one sign to
the other side would then equate a positive multiple of one rank-one matrix
with a positive combination of two matrices having independent ranges. The
two sides have ranks one and two, a contradiction.

It follows that the vectors
\( ((u^Tx_1)^2,(u^Tx_2)^2,(u^Tx_3)^2)\), as \(u\in\mathbb R^3\) varies,
span \(\mathbb R^3\). Otherwise a nonzero vector of coefficients would
produce a symmetric matrix \(\sum_ac_ax_ax_a^T\) whose quadratic form
vanishes on every \(u\), contradicting the proved independence. Choose three
such \(u\)'s as rows of \(A\), and append arbitrary rows if \(n>3\). Then
\(H\) has rank three.

For any labels with at least one nonzero entry, choose \(s\) so that
\(N\ne\varnothing\), choose arbitrary \(b_i>0\), and set \(w_i=sb_i\).
Choose second preactivations by

\[
 z_{1a}^{(2)}=\sqrt{n\sqrt3\,v_a/b_1},\quad
 z_{ia}^{(2)}=0\ (i>1),\qquad a\in P,
 \qquad z_a^{(2)}=0\quad(a\in N\cup Z).
\]

Using these chosen columns, the finite matrix

\[
 W=[z_1^{(2)},z_2^{(2)},z_3^{(2)}](H^TH)^{-1}H^T
\]

satisfies \(Wh_a^{(1)}=z_a^{(2)}\) for all three samples. Thus (1)--(2)
hold for every \(n\ge3\), and the theorems produce a full-parameter open
basin.

## Exact scope and remaining limitations

- The theorem is about the original all-block nonlinear Euler updates, not a
  frozen-feature model or gradient flow. \(h_0\) is a bound on the physical
  loss step; the assignment's alternative step obeys
  \(\tau_j\le2h_0/3\).
- Full rank of the three columns of \(H\), the strict common readout sign,
  and the fitting/vanishing equations are sufficient current-state
  certificates. They are not claimed necessary for every possible trapping
  geometry. Rank-deficient lower features and zero readout coordinates are
  outside this argument. All-zero labels yield \(\mathcal L_*=0\), so this
  particular mechanism does not produce a positive-loss trap for them.
- The neighborhood is open in every parameter coordinate. The proof permits
  all three blocks to move and controls their total motion. It does not
  assert large feature movement within this deliberately local basin.
- All constants can depend on \(n\) and on the particular equilibrium.
  In particular, the certificate may shrink with width; neither its radius,
  its step bound, its path estimate, nor its positive loss is asserted to
  have a uniform-width bound. No finite-dimensional compactness or rank
  argument has been passed to a population limit. No population conclusion
  follows without a separate uniform estimate and an independently defined
  limiting state space and dynamics.
- Reachability from Gaussian initialization, its probability as width grows,
  and the dynamics outside the local basin are explicitly not addressed.
  Existence of an open finite-width basin does not supply those results.
- This candidate was checked algebraically by its author, including the loss
  normalization, mobility change of coordinates, rank and readout margins,
  the Euler segment bootstrap, zero excess, zero labels, finite total step
  sum, and construction for nonparallel data. No computation, empirical
  claim, external theorem dependency, independent review, or promotion is
  claimed.
