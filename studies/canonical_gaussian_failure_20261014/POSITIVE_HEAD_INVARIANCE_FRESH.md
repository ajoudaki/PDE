# Positive readout invariance: a geometric obstruction and an actual-flow counterexample

This is a fresh scoped attempt using only the assignment, the maintained notation contract, and the required presentation and proof skills. It contains no experiments and no claim of positive terminal loss. The proposed all-time nonnegative-readout barrier was not obtained. Two exact obstructions are established below. The second concerns the actual dense network: all heads initially move strictly positive, but a fixed positive fraction become negative at a fixed later time with probability tending to one.

## Setup and exact flow

Use the assignment's normalization, with three unit inputs
\(x_a=e_a\in\mathbb R^3\), \(a=1,2,3\). These inputs are pairwise nonparallel. For width \(n\), the parameters are \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\), and

\[
h_a^{(1)}=\phi_1(Ae_a),\qquad
z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=\phi_2(z_a^{(2)}),\qquad
f_a=\frac{w^\top h_a^{(2)}}n.
\]

The loss is the half-sum \(\mathcal L=\frac12\sum_{a=1}^3(f_a-y_a)^2\). The book's mean-square loss is \(\mathcal L_{\mathrm{canonical}}=\frac13\sum_a(f_a-y_a)^2=\frac23\mathcal L\), so the same parameter trajectory satisfies \(t=\frac23t_{\mathrm{canonical}}\). With block mobilities \((n,1,n)\), define the residual as \(r_a=f_a-y_a\). The exact equations are

\[
\begin{aligned}
\dot w&=-\sum_a r_a h_a^{(2)},\\
\dot W&=-\frac1n\sum_a r_a
   \bigl(w\odot\phi_2'(z_a^{(2)})\bigr)h_a^{(1)\top},\\
\dot A&=-\sum_a r_a
 \left[\phi_1'(Ae_a)\odot
 W^\top\bigl(w\odot\phi_2'(z_a^{(2)})\bigr)\right]e_a^\top.
\end{aligned}
\]

In particular, at a boundary point \(w_i=0\),

\[
\dot w_i=\sum_a(y_a-f_a)h_{i,a}^{(2)}.
\tag{1}
\]

The vanishing of this neuron's row velocity \(\dot W_{i,:}\) at that boundary does not force (1) to be nonnegative. Its features can also keep moving through the shared first layer.

## Loss-sublevel geometry does not supply the boundary condition

Let \(S\subset\mathbb R^3\) be a family of strictly positive feature vectors spanning \(\mathbb R^3\), and let \(C=\overline{\operatorname{cone}(S)}\). Positive heads imply \(f\in C\). Suppose \(y\notin C\), and let \(p\) minimize \(\|y-f\|_2\) over \(f\in C\). Set \(q=y-p\). Taking one-sided derivatives along \(p+sh\), for \(h\in C\) and \(s\ge0\), gives \(q^\top h\le0\). Varying the positive scale of \(p\) gives \(q^\top p=0\). Hence

\[
\|y-p\|_2^2=\|y\|_2^2-\|p\|_2^2.
\]

Since \(q\ne0\) and \(S\) spans \(\mathbb R^3\), some \(h\in S\) has \(q^\top h<0\). If \(p\ne0\), it is strictly inside the initial loss sublevel, and cone combinations approximating \(p\) retain both strict inequalities. Appending a zero-head neuron with feature vector \(h\) makes its boundary derivative negative. If \(p=0\), the same negative derivative already occurs at zero output. Thus membership in the positive feature cone and loss decrease cannot, by themselves, imply inward derivatives on every head boundary. Joint attainability of the features is the only architectural issue in turning this geometric argument into a network state; the following explicit example verifies it.

Take

\[
\phi_1(z)=\tanh z,\qquad \phi_2(z)=2+\tanh z,
\qquad y=\delta(10,-1,-1)^\top,
\tag{2}
\]

where \(\delta>0\). Both activations are nonlinear, holomorphic on a fixed strip about the real axis, and have bounded real derivatives of every fixed order. They and their derivatives are bounded on any closed narrower strip. The outer features lie in \((1,3)^3\).

For any \(n\ge3\), choose \(A\) whose first three rows are \(s e_j^\top\), with \(s\ne0\), and whose other rows vanish. Then the first three rows of the first feature matrix are \(\tanh(s)I_3\). Therefore each row of \(W\) can independently realize any prescribed second preactivation vector in \(\mathbb R^3\), and any outer feature vector in \((1,3)^3\).

Choose one active outer feature vector \((5/2,3/2,3/2)\), with head \(3\delta n\), and a second outer feature vector \((3/2,5/2,5/2)\), with head zero. Set the remaining heads to zero. Then

\[
f=\delta(15/2,9/2,9/2)^\top,
\qquad
\mathcal L(f)=\frac{267}{8}\delta^2<51\delta^2=\mathcal L(0).
\]

Nevertheless the second head has

\[
\dot w_2
=\delta(5/2,-11/2,-11/2)\cdot(3/2,5/2,5/2)
=-\frac{95}{4}\delta<0.
\tag{3}
\]

This is a counterexample to an invariant-region proof using only nonnegative heads, bounded positive features, and the initial loss sublevel. It is not asserted to be a state reached from Gaussian initialization.

## Sign loss in the actual dense Gaussian flow

The next result removes that last limitation for the weaker claim that positive initial head derivatives should preserve head signs.

**Proposition.** For (2), there exist fixed constants \(\delta>0\), \(T<\infty\), and \(c>0\), independent of width, such that the following holds under the assignment's independent initialization

\[
A_{j,k}(0)\sim N(0,1),\qquad
W_{i,j}(0)\sim N(0,1/n),\qquad w(0)=0.
\]

Every head has \(\dot w_i(0)>4\delta\), for every initialization. Nevertheless

\[
\mathbb P\left(
 f_2(T)\le-\frac\delta2,
 \quad \frac1n\#\{i:w_i(T)<0\}\ge c
\right)\longrightarrow1.
\tag{4}
\]

The labels are exactly realizable at every width \(n\ge3\), and the initial infinite-width second-feature second-moment matrix \(Q_2\) is positive definite.

In the original canonical mean-square clock, (4) holds at \(T_{\mathrm{canonical}}=3T/2\), with the same \(\delta\) and \(c\). The initial head derivatives in that clock are strictly greater than \(8\delta/3\).

**Proof.** Write \(\bar y=(10,-1,-1)^\top\), so \(y=\delta\bar y\), and rescale only the readout and output:

\[
w=\delta u,\qquad f=\delta F,\qquad
q=\bar y-F.
\]

The actual residual is \(r=-\delta q\). Let \(H(t)\in\mathbb R^{n\times3}\) be the matrix whose columns are the current \(h_a^{(2)}\). Then

\[
F=H^\top u/n,\qquad \dot u=Hq.
\tag{5}
\]

Both hidden-layer velocities carry the factor \(\delta^2\):

\[
\begin{aligned}
\dot W&=\frac{\delta^2}{n}\sum_a q_a
  \bigl(u\odot\phi_2'(z_a^{(2)})\bigr)h_a^{(1)\top},\\
\dot A&=\delta^2\sum_a q_a
 \left[\phi_1'(Ae_a)\odot
 W^\top\bigl(u\odot\phi_2'(z_a^{(2)})\bigr)\right]e_a^\top.
\end{aligned}
\tag{6}
\]

The weighted gradient identity gives

\[
\frac{d\mathcal L}{dt}
=-n\|\nabla_A\mathcal L\|_F^2
 -\|\nabla_W\mathcal L\|_F^2
 -n\|\nabla_w\mathcal L\|_2^2\le0.
\]

Put \(Y=\|\bar y\|_2=\sqrt{102}\) and \(R=\sqrt3Y\). Then \(\|q(t)\|_2\le Y\), \(\|q(t)\|_1\le R\), and (5), using \(|H_{i,a}|<3\), implies

\[
\|u(t)\|_\infty\le3Rt,
\qquad \frac{\|u(t)\|_2}{\sqrt n}\le3Rt.
\tag{7}
\]

These bounds and (6) also prevent finite-time escape: \(W\) has bounded velocity on every finite interval, and then so does \(A\). The smooth finite-dimensional flow therefore exists for all finite times.

We next compare it with the flow in which only the features are frozen. The comparison is uniform in width. Fix \(T<\infty\), \(K<\infty\), and \(0<\delta\le1\), and assume \(\|W(0)\|_{\mathrm{op}}\le K\). Since \(|\phi_1|\le1\) and both first derivatives are bounded by one, (6) and (7) give, for \(0\le t\le T\),

\[
\begin{aligned}
\|W(t)-W(0)\|_{\mathrm{op}}
 &\le\frac32\delta^2R^2T^2,\\
\|W(t)\|_{\mathrm{op}}&\le B_T:=K+\frac32R^2T^2,\\
\frac{\|A(t)-A(0)\|_F}{\sqrt n}
 &\le\frac32\delta^2B_TR^2T^2.
\end{aligned}
\tag{8}
\]

For example, the integrands giving these bounds are respectively at most \(3\delta^2R^2t\) and \(3\delta^2B_TR^2t\). For each sample, the Lipschitz bound on \(\phi_1\) gives the same bound on its first-feature difference as on \(\|A(t)-A(0)\|_F/\sqrt n\). Expanding

\[
Wh_a^{(1)}-W(0)h_a^{(1)}(0)
=[W-W(0)]h_a^{(1)}+W(0)[h_a^{(1)}-h_a^{(1)}(0)]
\]

and applying the Lipschitz bound on \(\phi_2\) therefore yields

\[
\sup_{0\le t\le T}\frac{\|H(t)-H(0)\|_F}{\sqrt n}
\le\delta^2D_T,
\qquad
D_T=\sqrt3\,\frac32R^2T^2(1+KB_T).
\tag{9}
\]

Set \(H_0=H(0)\). Define the frozen-feature readout \(u^{\mathrm{fr}}\) and prediction \(F^{\mathrm{fr}}\) by

\[
\dot u^{\mathrm{fr}}=H_0(\bar y-F^{\mathrm{fr}}),\qquad
F^{\mathrm{fr}}=H_0^\top u^{\mathrm{fr}}/n,
\qquad u^{\mathrm{fr}}(0)=0.
\]

Let \(v=u-u^{\mathrm{fr}}\) and \(M=3\sqrt3\). The bounded features imply \(\|H_0\|_{\mathrm{op}}/\sqrt n\le M\). Subtracting the two exact readout equations gives

\[
\dot v=-\frac{H_0H_0^\top}{n}v
-H_0\frac{(H-H_0)^\top u}{n}
+(H-H_0)q.
\]

The first matrix is negative semidefinite, so its exponential has operator norm at most one. Integrating the other two terms, using (7) and (9), gives

\[
\frac{\|v(T)\|_2}{\sqrt n}
\le\delta^2D_T\left(\frac32MR T^2+YT\right).
\]

Consequently

\[
\|F(T)-F^{\mathrm{fr}}(T)\|_2
\le\delta^2 C_T,
\quad
C_T=D_T\left(\frac32M^2RT^2+MYT+3RT\right).
\tag{10}
\]

Every constant in (10) is independent of \(n\).

We now check the random-feature matrix. For a standard normal scalar \(G\), define

\[
v_1=\mathbb E\tanh^2(G)>0,
\qquad
v_2=\mathbb E\tanh^2(\sqrt{v_1}G)>0.
\]

Because the three input columns of \(A(0)\) are independent and \(\tanh\) is odd, their first-feature empirical second-moment matrix converges in probability to \(v_1I_3\). Conditional on that first-feature matrix, the rows of the initial second preactivation matrix are independent centered Gaussians with precisely that empirical covariance. Their bounded transformed second moments obey the conditional law of large numbers. Continuity of the corresponding bounded Gaussian expectations then gives

\[
Q_{2,n}:=\frac{H_0^\top H_0}{n}
\ \longrightarrow\
Q_2=v_2I_3+4\mathbf1\mathbf1^\top
\quad\text{in probability}.
\tag{11}
\]

All entries in these law-of-large-numbers steps are bounded, so each empirical error can also be checked directly by a conditional variance bound and Chebyshev's inequality. The matrix on the right has smallest eigenvalue \(v_2>0\). Thus \(\lambda_{\min}(Q_{2,n})\ge v_2/2\) with probability tending to one.

Also \(\|W(0)\|_{\mathrm{op}}\le6\) with probability tending to one. One elementary proof takes a \(1/4\)-net of the unit sphere of size at most \(9^n\). Approximating both unit vectors in a bilinear form gives

\[
\mathbb P(\|W(0)\|_{\mathrm{op}}>6)
\le2\,9^{2n}e^{-9n/2}\longrightarrow0,
\]

using that each fixed unit-vector bilinear form is \(N(0,1/n)\). No independence between this event and (11) is needed.

Take \(K=6\) in (8)--(10) and fix

\[
T=\frac2{v_2}\log(4Y).
\]

On the event \(\lambda_{\min}(Q_{2,n})\ge v_2/2\), the exact frozen-feature solution satisfies

\[
F^{\mathrm{fr}}(T)=(I_3-e^{-Q_{2,n}T})\bar y,
\qquad
\|F^{\mathrm{fr}}(T)-\bar y\|_2\le\frac14.
\]

In particular, \(F^{\mathrm{fr}}_2(T)\le-3/4\). Choose a fixed \(\delta>0\) with \(\delta\le1\) and \(\delta^2C_T\le1/4\). Equation (10) yields \(F_2(T)\le-1/2\) on the intersection of the two events above, whose probability tends to one.

Since all outer features are positive and at most three, the negative heads must satisfy

\[
\frac1n\sum_{i:w_i(T)<0}|w_i(T)|\ge\frac\delta6.
\]

By (7), every head has magnitude at most \(3\delta RT\). Hence (4) holds with

\[
c=\frac1{18RT}>0.
\]

At time zero, the same bounded-feature inequalities give, deterministically,

\[
\dot w_i(0)
=\delta\left(10h_{i,1}^{(2)}(0)-h_{i,2}^{(2)}(0)-h_{i,3}^{(2)}(0)\right)
>4\delta.
\]

Finally, exact realizability does not rely on a limiting approximation. With the rank-three first-feature matrix constructed above, choose three outer feature rows to form

\[
B=2\mathbf1\mathbf1^\top+\varepsilon I_3,
\qquad 0<\varepsilon<1.
\]

They are attainable by setting the corresponding second preactivation to \(\operatorname{arctanh}\varepsilon\) on the diagonal and zero elsewhere. The matrix \(B\) is invertible: its eigenvalues are \(\varepsilon,\varepsilon,6+\varepsilon\). Setting the first three heads to \(nB^{-1}y\), and all other heads to zero, produces \(f=y\). This proves all claims. \(\square\)

## Precise consequence for the proposed failure mechanism

The cone projection argument rules out a boundary-sign proof based solely on loss decrease and bounded positive outer features. The proposition additionally rules out promoting uniformly positive initial head derivatives to an all-time sign invariant, even for the exact canonical dense Gaussian initialization, realizable labels, analytic bounded activations, and \(Q_2\succ0\).

These statements do not rule out a specially constructed activation and label geometry that forces a stronger invariant along its particular trajectory. Such a construction would have to use additional evolving information about the shared hidden layers and prove that it prevents the boundary configurations above. No such invariant, Gaussian capture event, or positive-terminal-loss theorem is established here. The finite-time sign-change result is an obstruction to this proof route, not a substitute for the requested all-time failure construction.
