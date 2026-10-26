# Structural checks for the Gaussian-initialized flow

These are internally derived structural results. They do not establish the requested width-uniform probability of positive limiting loss. The scientific inputs for this scoped route were the stated model and the constructions developed within this route; no other study or external source was used.

## Model and flow

For three inputs \(x_a\in\mathbb R^3\), let
\[
h_a^{(1)}=\phi_1(Ax_a),\qquad
z_a=Wh_a^{(1)},\qquad h_a^{(2)}=\phi_2(z_a),
\qquad f_a=\frac1n w^\top h_a^{(2)}.
\]
Here \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Activations act coordinatewise. Define \(H_\ell=[h_1^{(\ell)},h_2^{(\ell)},h_3^{(\ell)}]\in\mathbb R^{n\times3}\), the residual \(r=f-y\in\mathbb R^3\), and the loss \(\mathcal L=\|r\|^2/3\). With mobilities \(n,1,n\) for \(A,W,w\), respectively,
\[
\begin{aligned}
\dot w&=-\frac23 H_2r,\\
\dot W&=-\frac{2}{3n}\sum_{a=1}^3
 r_a\bigl(w\odot\phi_2'(z_a)\bigr)h_a^{(1)\top},\\
\dot A&=-\frac23\sum_{a=1}^3 r_a
 \left[\phi_1'(Ax_a)\odot
 W^\top\bigl(w\odot\phi_2'(z_a)\bigr)\right]x_a^\top.
\end{aligned}
\]
The initialization in the question has independent \(A_{ij}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and \(w=0\).

## Positive readouts are not preserved

Even positive labels and a strictly positive bounded activation do not ensure that readouts starting at zero remain nonnegative. The counterexample uses
\[
x_a=e_a,\qquad \phi_1(u)=\tanh u,\qquad
\phi_2(u)=2+\sin u,\qquad y=(1,1,5)^\top.
\]
Both activations are nonlinear and holomorphic on a common strip of positive width, with bounded derivatives of every fixed order there after narrowing the strip for \(\tanh\).

Let \(n=3k\), with \(k\ge1\). Split the second-layer neurons into three equally sized groups, with feature rows
\[
v_1=(3,1,1),\qquad v_2=(1,3,1),\qquad v_3=(1,1,3).
\]
Choose their preactivation rows as
\[
(\pi/2,-\pi/2,-\pi/2),\quad
(-\pi/2,\pi/2,-\pi/2),\quad
(-\pi/2,-\pi/2,\pi/2),
\]
respectively. These have \(\phi_2'=0\) in every coordinate.

Such parameters exist with \(\operatorname{rank}H_1=3\). For example, fix \(0<\alpha<1\), set the first three rows of \(H_1\) to \(\alpha I_3\) and the remaining rows to zero, and realize this by the corresponding entries \(\operatorname{arctanh}\alpha\) of \(A\). Set the first three columns of \(W\) equal to the desired preactivation matrix divided by \(\alpha\), and the other columns to zero.

Starting from \(w=0\), the hidden parameters remain exactly constant because every term in their velocity contains \(\phi_2'\). The readouts are equal within each group; write the three group values as \(u(t)\in\mathbb R^3\). With \(V=2I_3+\mathbf1\mathbf1^\top\), whose rows are \(v_1,v_2,v_3\),
\[
f=\frac13 Vu,\qquad
\dot u=\frac23 V\left(y-\frac13 Vu\right),\qquad u(0)=0.
\]
The eigenvalues of \(V\) are \(5\) on the constant vectors and \(2\) on their orthogonal complement. Decomposing
\[
y=\frac73\mathbf1+(-4/3,-4/3,8/3)^\top
\]
therefore gives
\[
\begin{aligned}
u_1(t)=u_2(t)
 &=\frac75(1-e^{-50t/9})-2(1-e^{-8t/9}),\\
u_3(t)
 &=\frac75(1-e^{-50t/9})+4(1-e^{-8t/9}).
\end{aligned}
\]
In particular, \(\dot u_1(0)=\dot u_2(0)=6>0\), but
\[
u_1(2)=u_2(2)=-\frac35+2e^{-16/9}-\frac75e^{-100/9}<0,
\qquad
u(\infty)=(-3/5,-3/5,27/5)^\top.
\]
This is an exact trajectory of the full coupled model, not a separately frozen-feature model: the hidden velocities vanish along this particular trajectory by their own equations.

The exact initialization above has Gaussian probability zero. Nevertheless, its readout sign change is robust and occurs with positive Gaussian probability at every fixed width \(n=3k\). Smooth dependence of the flow on initial parameters over the finite interval \([0,2]\) supplies an open neighborhood in \((A,W)\), always with \(w(0)=0\), on which a designated first-group readout is still negative at time \(2\). The Gaussian law has positive density everywhere, so this open neighborhood has positive probability.

Generic initializations in this neighborhood also move both hidden layers. To see this directly, write
\[
b=\dot w(0)=\frac23H_2(0)y,
\qquad
B_a=b\odot\phi_2'(z_a(0)).
\]
Every \(b_i\) is positive, since \(y\) and every feature are positive. Differentiating the flow at \(w(0)=0\) yields
\[
\begin{aligned}
\ddot W(0)&=\frac{2}{3n}\sum_a y_aB_ah_a^{(1)}(0)^\top,\\
\ddot A(0)e_a&=\frac23 y_a\,
 \phi_1'(A(0)e_a)\odot W(0)^\top B_a.
\end{aligned}
\]
On a sufficiently small neighborhood, \(H_1\) retains rank three. Thus \(\ddot W(0)\ne0\) whenever some \(B_a\ne0\). Gaussian \(W\) is invertible almost surely, \(\tanh'\) is strictly positive, and \(\cos z_{ia}\ne0\) almost surely; consequently \(\ddot A(0)\ne0\) as well.

Both hidden feature matrices themselves move. For the orthogonal inputs used here, \(H_1=\tanh(A)\), and \(\dot A(0)=0\) gives
\[
\ddot H_1(0)=\tanh'(A(0))\odot\ddot A(0)\ne0.
\]
To verify the second-layer feature motion without a possible cancellation between the two parameter contributions, collect the hidden parameters into \(\eta=(\operatorname{vec}A,\operatorname{vec}W)\in\mathbb R^{3n+n^2}\). Define their mobility matrix \(M_h=\operatorname{diag}(nI_{3n},I_{n^2})\), let \(J\in\mathbb R^{3n\times(3n+n^2)}\) be the Jacobian of \(\operatorname{vec}H_2\) with respect to \(\eta\), evaluated at initialization, and define \(g\in\mathbb R^{3n}\) by \(g_{ia}=b_i y_a\), using the same ordering as \(\operatorname{vec}H_2\). Since \(\dot\eta(0)=0\), the differentiated parameter flow and the chain rule give exactly
\[
\ddot\eta(0)=\frac{2}{3n}M_hJ^\top g,
\qquad
\operatorname{vec}\ddot H_2(0)=J\ddot\eta(0).
\]
Consequently,
\[
g^\top\operatorname{vec}\ddot H_2(0)
=\frac{2}{3n}\|M_h^{1/2}J^\top g\|^2>0
\]
whenever \(\ddot\eta(0)\ne0\), as holds for the generic initializations above. Thus \(\ddot H_2(0)\ne0\) as well. The initial loss decreases strictly because
\[
\dot{\mathcal L}(0)=-\frac{4}{9n}\|H_2(0)y\|^2<0.
\]

For completeness, the recursive Gaussian feature Grams are nondegenerate for these choices. If \(G\sim N(0,1)\) and \(q=\mathbb E\tanh^2G>0\), independence of the three input coordinates gives \(Q_1=qI_3\). Independent \(Z_a\sim N(0,q)\) then give
\[
Q_2=4\mathbf1\mathbf1^\top+
\frac{1-e^{-2q}}2 I_3\succ0.
\]
The exact trajectory also demonstrates realizability: its limiting output is \(Vu(\infty)/3=y\).

**Limitations.** This counterexample disproves an unconditional positivity invariant. It supplies no width-uniform lower probability bound, and the displayed exact trajectory converges to zero loss. It is not a failure construction for the main existence question.

## A finite stationary-loss spectrum from finitely many critical values

Assume \(\phi_2\) is differentiable and its set of critical values
\[
C=\{\phi_2(s):s\in\mathbb R,\ \phi_2'(s)=0\}
\]
is finite; the set of critical points itself may be infinite. Fix any finite stationary parameter point with \(\operatorname{rank}H_1=3\). No sign condition on labels or readouts is required.

Let \(I=\{a:r_a\ne0\}\). If \(I\) is empty, the loss is zero. Otherwise, for every active readout \(w_i\ne0\), the row stationarity equation for \(W\) is
\[
\sum_{a=1}^3 r_aw_i\phi_2'(z_{ia})h_a^{(1)}=0.
\]
Since the three columns of \(H_1\) are linearly independent,
\[
r_aw_i\phi_2'(z_{ia})=0\quad\text{for every }a.
\]
Therefore the restricted feature vector \(h_{i,I}^{(2)}=(\phi_2(z_{ia}))_{a\in I}\) belongs to the finite grid \(C^I\) for every active readout. Let
\[
S=\operatorname{span}\{h_{i,I}^{(2)}:w_i\ne0\}
\subseteq\mathbb R^I,
\]
where the span of the empty family is \(\{0\}\). The forward pass gives \(f_I\in S\). Stationarity in each readout gives \(r^\top h_i^{(2)}=0\), hence \(r_I\perp S\), because the omitted residual coordinates are zero. Since \(y_I=f_I-r_I\), these two relations imply
\[
f_I=P_Sy_I,\qquad
\mathcal L=\frac13\operatorname{dist}(y_I,S)^2.
\]
Here \(P_S\) is Euclidean orthogonal projection onto \(S\).

For each of the finitely many nonempty subsets \(I\subseteq\{1,2,3\}\), the space \(S\) is spanned by a subset of the finite grid \(C^I\). Thus all such stationary losses belong to the fixed finite set
\[
\{0\}\ \cup
\left\{\frac13\operatorname{dist}(y_I,S)^2:
\varnothing\ne I\subseteq\{1,2,3\},\quad
S=\operatorname{span}D,\quad D\subseteq C^I\right\}.
\]
This set depends on \(y\) and \(C\), but not on width. It is an upper bound on the possible loss values; some listed values may not occur. If \(y\ne0\), its positive entries have a strictly positive minimum, so every positive stationary loss covered by the argument exceeds a width-independent positive number.

The proof includes all stationary readout cases. In particular, if all readouts vanish, then \(S=\{0\}\) and the actual loss is \(\|y\|^2/3\). If \(C\) is empty, a nonzero residual is incompatible with an active readout, leaving only this all-zero-readout case when it is stationary.

**Limitations.** The rank assumption concerns the stationary point, not just initialization. The argument gives no guarantee that rank survives training. It applies to a finite parameter limit of gradient flow, which must be stationary, if that limit retains rank three; it does not establish existence or boundedness of the limit. Escape to infinity, rank-deficient limits, and activations with infinitely many critical values are outside the conclusion. In particular, a sequence of positive endpoint losses tending to zero with width cannot be realized by full-rank finite stationary points for a fixed activation with finitely many critical values. The result does not itself establish global fitting or any probability estimate.

## A related local-minimum restriction for two critical values

Suppose additionally that \(\phi_2\) is nonconstant and real analytic, takes values in \([m,M]\), with \(0<m<M\), and every critical point is either a nondegenerate minimum with value \(m\) or a nondegenerate maximum with value \(M\). At a positive-loss local minimum with \(\operatorname{rank}H_1=3\), every readout is nonzero.

Indeed, if \(w_i=0\), stationarity gives \(r^\top h_i^{(2)}=0\). Varying row \(W_i\) permits arbitrary small changes of its three preactivations. For nonconstant analytic \(\phi_2\) and \(r\ne0\), the function \(z\mapsto\sum_a r_a\phi_2(z_a)\) is not identically zero in any neighborhood: differentiating it in a coordinate with \(r_a\ne0\) would otherwise force \(\phi_2'\) to vanish on an interval. Consequently, choose an arbitrarily nearby row feature \(h\) with \(r^\top h\ne0\), and set
\[
w_i=-n\frac{r^\top h}{\|h\|^2}.
\]
This readout perturbation tends to zero with the feature perturbation, because \(\|h\|^2\ge3m^2\). The loss changes by
\[
-\frac{(r^\top h)^2}{3\|h\|^2}<0,
\]
contradicting local minimality.

At any active row, independently varying its preactivation coordinate \(z_{ia}\) at a stationary point shows that a local minimum requires
\[
w_ir_a\phi_2''(z_{ia})\ge0\qquad(a\in I).
\]
Define \(R_+=\sum_{r_a>0}r_a\) and \(R_-=-\sum_{r_a<0}r_a\). A positive readout must use feature value \(m\) on positive residual coordinates and \(M\) on negative residual coordinates. Its readout stationarity therefore requires \(mR_+=MR_-\). A negative readout requires \(MR_+=mR_-\). Both identities cannot hold at positive loss, so all readouts have the same sign. For strictly positive labels, the common sign must be positive: negative readouts would make all predictions negative and all residuals negative, which contradicts readout stationarity against strictly positive features.

This restriction explains why the elementary sinusoidal-box local minima demand eventual positivity of every readout. The preceding explicit trajectory shows that such positivity cannot be assumed from zero initialization alone.
