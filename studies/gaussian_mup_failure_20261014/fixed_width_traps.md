# Positive-probability traps at each fixed width

Status: internally derived partial result. This proves positive failure probability separately at each finite width. It supplies no probability lower bound uniform in width and therefore does not settle the study's conjecture.

The scientific inputs for this scoped derivation were the supervisor's problem statement and this route's first-round derivation. No other study, repository scientific source, or external literature was consulted.

## Model and statement

There are three inputs in \(\mathbb R^3\). At width \(n\), the parameters are \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Define

\[
\begin{aligned}
h_a^{(1)}&=\phi_1(Ax_a),& H_1&=[h_1^{(1)},h_2^{(1)},h_3^{(1)}],\\
z_a^{(2)}&=Wh_a^{(1)},& Z&=WH_1,\\
h_a^{(2)}&=\phi_2(z_a^{(2)}),& H_2&=[h_1^{(2)},h_2^{(2)},h_3^{(2)}],\\
f_a&=\frac1n w^\top h_a^{(2)},& L&=\frac13\|f-y\|^2.
\end{aligned}
\]

Activations act coordinatewise. Training is

\[
\dot A=-n\nabla_A L,\qquad
\dot W=-\nabla_W L,\qquad
\dot w=-n\nabla_w L.
\]

**Proposition.** Set

\[
x_a=e_a,\qquad \phi_1(z)=\tanh z,\qquad
\phi_2(z)=3+\cos z,\qquad y=(1,1,5)^\top.
\]

For every fixed \(n\ge3\), independent initial entries \(A_{ij}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and exact \(w(0)=0\) have strictly positive probability of the following joint event:

1. \(L(t)\to1>0\);
2. \(\dot L(0)<0\);
3. both hidden feature matrices \(H_1(t)\) and \(H_2(t)\) are nonconstant, in fact \(\ddot H_1(0)\ne0\) and \(\ddot H_2(0)\ne0\); the parameter accelerations \(\ddot A(0)\) and \(\ddot W(0)\) are also nonzero.

The inputs are distinct up to sign, both activations are nonlinear and holomorphic with bounded first derivatives on the common strip \(|\operatorname{Im}z|<\pi/4\), the recursive Gaussian second-layer feature covariance is strictly positive definite, and the labels are realizable at every \(n\ge3\).

## Regularity and global existence

The derivative of \(\cos z\) is bounded on every strip of finite height. The poles of \(\tanh z\) lie at \(i\pi(k+1/2)\), and \(\operatorname{sech}^2z\) is bounded on \(|\operatorname{Im}z|<\pi/4\). Thus the vector field is real analytic on the full real parameter space.

Flatten the parameters into \(\theta\), and let \(M\) be the constant diagonal mobility matrix, with entries \(n\) in the \(A,w\) blocks and \(1\) in the \(W\) block. Along any local solution,

\[
\dot L=-\nabla L^\top M\nabla L
=-\|\dot\theta\|_{M^{-1}}^2.
\]

Since \(L\ge0\), Cauchy–Schwarz gives, for finite \(T\),

\[
\|\theta(t)-\theta(0)\|_{M^{-1}}
\le\sqrt{t}\left(\int_0^t\|\dot\theta(s)\|_{M^{-1}}^2ds\right)^{1/2}
\le\sqrt{T L(0)}\qquad(0\le t\le T).
\]

For fixed \(n\), this bounds the solution in an ordinary finite-dimensional bounded set on every finite time interval. The smooth vector field is bounded and locally Lipschitz on its closure. Therefore a solution cannot have a finite maximal existence time, and it exists for all \(t\ge0\).

## A manifold of bad minima

Let

\[
v=(2,2,4)^\top,\qquad r=(1,1,-1)^\top.
\]

Then \(y=v-r\), \(r^\top v=0\), and \(\|r\|^2=3\). Choose any \(A\) for which \(H_1\) has rank three, choose \(W\) such that each row of \(Z\) is \((\pi,\pi,0)\), and choose positive readouts with mean one. This gives \(H_2=\mathbf1v^\top\), \(f=v\), and \(L=1\).

For every real triple \(z\),

\[
r^\top\phi_2(z)=3+\cos z_1+\cos z_2-\cos z_3\ge0.
\]

Consequently, all parameters with positive readouts satisfy \(r^\top f\ge0\), and

\[
L=\frac13\|f-v+r\|^2
=1+\frac23r^\top f+\frac13\|f-v\|^2\ge1.
\]

This proves local minimality of the specified parameter points. In a sufficiently small neighborhood, equality requires every row of \(Z\) to remain \((\pi,\pi,0)\) and the mean readout to remain one: each positive-weight summand in \(r^\top f\) is nonnegative, and equality in \(3+\cos z_1+\cos z_2-\cos z_3\ge0\) locally forces those three preactivations.

Rank three of \(H_1\) makes \(Z\) independent local coordinates alongside \(A\) and the remaining components of \(W\). Explicitly, choose an invertible three-row submatrix \((H_1)_I\). Then

\[
W_{:,I}=(Z-W_{:,I^c}(H_1)_{I^c})(H_1)_I^{-1}.
\]

At a specified minimum, the first variation of \(f\) is \(v\,n^{-1}\sum_i\delta w_i\), because \(\phi_2'(\pi)=\phi_2'(0)=0\). Since \(\phi_2''(\pi)=1\) and \(\phi_2''(0)=-1\), direct differentiation gives

\[
D^2L[\delta Z,\delta w]^2
=16\left(\frac1n\sum_i\delta w_i\right)^2
+\frac{2}{3n}\sum_iw_i\|\delta Z_i\|^2.
\]

The Hessian kernel is exactly the tangent space of the smooth manifold

\[
\mathcal M=\{Z_i=(\pi,\pi,0),\ n^{-1}\textstyle\sum_iw_i=1,\ w_i>0\}
\]

in these local coordinates. All normal quadratic forms are strictly positive.

Here is a local attraction argument with its needed hypotheses explicit. Around any fixed point of \(\mathcal M\), take smooth coordinates \((u,\xi)\), where \(\xi=0\) defines \(\mathcal M\), and restrict \(u\) to a relatively compact chart. Smoothness, the displayed Hessian, and positive readouts give constants depending on this chart and on \(n\) such that

\[
c_1\|\xi\|^2\le L-1\le c_2\|\xi\|^2,
\qquad
c_3\|\xi\|\le\|\nabla L\|\le c_4\|\xi\|.
\]

These inequalities follow by Taylor expansion in \(\xi\); the coordinate maps and their inverses have bounded derivatives on the chosen smaller chart. Positive definiteness of the fixed matrix \(M\) therefore yields

\[
\dot L\le-c_5(L-1),\qquad
\|\dot\theta\|\le c_6\sqrt{L-1}.
\]

As long as the trajectory remains in this chart, its remaining length is bounded by a constant times \(\sqrt{L(0)-1}\). Starting sufficiently close to the specified minimum makes this bound smaller than the distance to the chart boundary. A first-exit argument then proves that the trajectory stays in the chart. Its finite remaining length gives a limit point, and the exponential loss bound places that limit on \(\mathcal M\). Thus there is an open attracting neighborhood of each specified minimum.

## Reaching the attracting neighborhood from exact zero readout

A concrete initial hidden state is obtained by setting \(a=\operatorname{arctanh}(1/2)\), taking the first three rows of \(A_*\) to be \(ae_1^\top,ae_2^\top,ae_3^\top\), and taking its remaining rows to be zero. Thus the first three rows of \(H_{1,*}\) form \(\tfrac12 I_3\). Let every row of \(W_*\) have first two entries \(2\pi,2\pi\) and all remaining entries zero. Then every row of \(W_*H_{1,*}\) is \((\pi,\pi,0)\).

Start at \((A_*,W_*,0)\). The hidden layers remain fixed because their gradients contain \(\phi_2'(Z)=0\). Every readout solves

\[
\dot w_i=-\frac23v^\top(\bar wv-y)
=16(1-\bar w),\qquad \bar w=\frac1n\sum_iw_i,
\]

and hence \(w_i(t)=1-e^{-16t}\). The trajectory converges to \((A_*,W_*,\mathbf1)\in\mathcal M\).

Choose a finite time \(T\) at which this trajectory lies in an attracting neighborhood constructed above. The time-\(T\) solution map is continuous in the initial parameters. Its inverse image of that neighborhood, restricted to the plane \(w=0\), contains an open neighborhood \(U_n\) of \((A_*,W_*)\). Every hidden initialization in \(U_n\), with exact zero readout, converges to \(\mathcal M\) and has limiting loss one.

The joint Gaussian law of \((A,W)\) has a strictly positive density everywhere in its finite-dimensional ambient space. Therefore \(\mathbb P((A,W)\in U_n)>0\) for every fixed \(n\).

## Strict descent and actual motion of both hidden layers

At exact zero readout, \(f=0\), both hidden gradients vanish, and

\[
\dot L(0)=-\frac{4}{9n}\|H_2(0)y\|^2<0.
\]

The strict inequality holds for every hidden initialization here, since each feature lies in \([2,4]\) and every label is positive.

It remains to exclude the stationary-hidden special trajectory from the claimed positive-probability event. Write

\[
c=\dot w(0)=\frac23\sum_a y_a h_a^{(2)}(0),
\]

whose components are all positive. Differentiating the hidden gradient equations at \(w=0\), using \(\dot A(0)=\dot W(0)=0\), gives

\[
\begin{aligned}
\ddot W(0)
&=\frac{2}{3n}\sum_a y_a
\bigl(c\odot\phi_2'(z_a^{(2)})\bigr)h_a^{(1)\top},\\
\ddot A(0)
&=\frac23\sum_a y_a
\left[\phi_1'(Ax_a)\odot
W^\top\bigl(c\odot\phi_2'(z_a^{(2)})\bigr)\right]x_a^\top.
\end{aligned}
\]

At the concrete base point, change only \(W_{11}\) by \(2\varepsilon\), with \(0<|\varepsilon|\) sufficiently small. Then only \(Z_{11}\) changes, to \(\pi+\varepsilon\), and only the first component of \(\phi_2'(z_1^{(2)})\) is nonzero, with value \(d=\sin\varepsilon\). The vector \(h_1^{(1)}\) is nonzero, and row one of \(W\) is nonzero. Every entry of \(\phi_1'(Ax_1)\) is positive. Both displayed parameter accelerations are consequently nonzero.

Parameter motion alone would not prove feature motion. Because both hidden parameter velocities vanish initially, the feature accelerations at this perturbed point satisfy

\[
\ddot H_{1,j1}(0)
=\frac23c_1d\,\phi_1'(A_{j1})^2W_{1j},
\]

where \(y_1=1\) was used. This column is nonzero. Also \(\ddot Z=\ddot W H_1+W\ddot H_1\) at time zero, and therefore

\[
\ddot H_{2,11}(0)
=\frac23c_1d^2
\left[
\frac{\|h_1^{(1)}\|^2}{n}
+\sum_jW_{1j}^2\phi_1'(A_{j1})^2
\right]>0.
\]

Thus both hidden feature matrices genuinely move. The perturbation can be chosen inside \(U_n\). By continuity, a nonempty open neighborhood \(V_n\subset U_n\) retains both nonzero feature accelerations and both nonzero parameter accelerations. Gaussian initialization has positive probability of landing in \(V_n\), proving the joint event in the proposition.

## Recursive covariance and realizability

For the specified orthogonal inputs, the first-layer Gaussian features are independent across samples, with zero mean. Thus

\[
Q_1=qI_3,\qquad q=\mathbb E[\tanh^2G]>0,
\quad G\sim N(0,1).
\]

If \(Z_1,Z_2,Z_3\) are independent \(N(0,q)\) variables, then

\[
Q_2=\operatorname{Var}(\cos Z_1)I_3
+\bigl(3+\mathbb E[\cos Z_1]\bigr)^2\mathbf1\mathbf1^\top\succ0.
\]

The variance is positive because a nondegenerate Gaussian has positive density on every interval and cosine is not constant.

To realize \(y\), retain any rank-three \(H_1\). Choose three rows of \(Z\) so their features are \((4,2,2)\), \((2,4,2)\), and \((2,2,4)\), which is possible using preactivations zero and \(\pi\). Rank three permits solving for the corresponding rows of \(W\). The readouts

\[
(w_1,w_2,w_3)=n(-3/8,-3/8,13/8),\qquad w_i=0\ (i>3)
\]

give \(f=(1,1,5)^\top\) exactly.

## What remains unproved

The neighborhoods \(U_n,V_n\), the local attraction constants, and their Gaussian probabilities depend on \(n\). This argument gives neither \(\liminf_n\mathbb P(L(\infty)>0)>0\) nor any useful quantitative estimate on these probabilities. In particular, the concrete all-neuron neighborhood is not a justification for a uniform probability claim. It also gives no conclusion about an infinite-width limit taken before infinite training time.
