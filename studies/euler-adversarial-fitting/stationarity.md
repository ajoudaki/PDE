# Positive-error stationary states for independent inputs

Consider $m$ fixed, linearly independent unit inputs $x_i$, labels $y_i$, and the two-hidden-layer network of width $n$. Write

\[
a_i=Ax_i,\quad q_i=\tanh a_i,\quad p_i=Wq_i,\quad
v_i=\tanh p_i,\quad f_i=w^\top v_i/n,\quad r_i=f_i-y_i.
\]

The loss is $L=m^{-1}\sum_i r_i^2$. Write $\langle u,v\rangle_n=u^\top v/n$ and $\|u\|_n^2=\langle u,u\rangle_n$. The mobility-weighted squared norm of a parameter perturbation is $\|\Delta A\|_F^2/n+\|\Delta W\|_F^2+\|\Delta w\|_n^2$.

## A necessary collapse of first-layer features

Write $Q_{ij}=\langle q_i,q_j\rangle_n$. This obstruction also applies to linearly dependent inputs. Assume $\|w\|_n,\|W\|_{\rm op}\le C$ and $\sqrt{L(0)}-\sqrt L\ge\delta>0$, where $w_0=0$. The triangle inequality gives $\max_i |f_i|\ge\delta$, so $n^{-1}\sum_k |w_k|\ge\delta$. For each $i$, $\|p_i\|_n\le C$. On its coordinates with $|p_{ik}|>R$, Cauchy–Schwarz bounds the average absolute readout mass by $C^2/R$. Choose $R=2C^2/\delta$. Then

\[
 \left\langle w^2,(\tanh' p_i)^2\right\rangle_n
 \ge \left( n^{-1}\sum_k |w_k|\tanh'(p_{ik})\right)^2
 \ge \big(\delta\tanh'(R)/2\big)^2 .
\]

The $k$-th row of $\nabla_W L$ is $2w_k(mn)^{-1}\sum_i r_i\tanh'(p_{ik})q_i^\top$. Squaring the rows and bounding the sample quadratic form below by $\lambda_{\min}(Q)$ gives

\[
 \|\nabla_W L\|_F^2\ge
 \frac{4\lambda_{\min}(Q)}{m^2}\sum_i r_i^2\,
      \left\langle w^2,(\tanh' p_i)^2\right\rangle_n
 \ge \frac{\delta^2\tanh'(R)^2}{m}\,\lambda_{\min}(Q)L.
\]

Thus along any sequence satisfying these bounds with loss bounded away from zero and vanishing middle-layer gradient, the first-hidden-feature Gram has smallest eigenvalue tending to zero. These are necessary conditions for a bounded stationary trapping mechanism after an initial loss reduction.

## A negative-curvature direction

**Proposition.** At any point with $L>0$ and $\operatorname{rank}W>m$, the Hessian of $L$ has a negative direction. In particular, every positive-loss stationary point satisfying this rank condition is a strict saddle. The labels can have any size.

Choose $i$ with $r_i\ne0$. Linear independence gives a fixed dual vector $u_i$ satisfying $u_i^\top x_j=\mathbf 1_{i=j}$. For a vector $d\in\mathbb R^n$, consider the first-layer variation $\Delta A=d u_i^\top$. It changes only $a_i$, with derivative $d$. Define

\[
B_i=\operatorname{diag}(\tanh' p_i)W\operatorname{diag}(\tanh' a_i).
\]

The resulting derivative of $v_i$ is $B_i d$. Let $P$ be orthogonal projection onto the complement of the span of the $m$ vectors $v_j$. A pure readout variation $e=P B_i d$ has zero first derivative for every prediction. Since predictions are affine in the readout, its pure second derivative of loss also vanishes. Its mixed derivative with the variation of $A$ is

\[
D^2L[e,d u_i^\top]=\frac{2r_i}{m}\langle e,B_i d\rangle_n
                    =\frac{2r_i}{m}\|P B_i d\|_n^2.
\]

The diagonal factors in $B_i$ are invertible, so $\operatorname{rank}B_i>m$ and one can choose $P B_i d\ne0$. The Hessian on these two directions has negative determinant. First-layer stationarity itself forces $W^\top(w\odot\tanh' p_i)=0$ for each nonzero residual, since the variation $d$ is arbitrary and $\tanh' a_i>0$ coordinatewise. Consequently a stationary point with nonzero output and positive loss requires a singular middle matrix.

## A bound that survives increasing width

Suppose $m$ and the input geometry are fixed. Let $C,c,\rho>0$ be independent of width, and assume

\[
\|W\|_{\rm op},\quad \max_i\|a_i\|_n,\quad \|w\|_n\le C,
\qquad \|W\|_F^2/n\ge c,\qquad L\ge\rho^2 .
\]

Then there are constants $\kappa,\gamma>0$ depending only on these bounds, the fixed labels, and the input geometry such that at least $\kappa n$ mobility-weighted Hessian eigenvalues are at most $-\gamma$ at all sufficiently large widths.

Choose $i$ with $|r_i|\ge\rho$. Since $\|p_i\|_n\le C$, the fractions of coordinates with $|a_i|>R$ or $|p_i|>R$ are each at most $C^2/R^2$. Deleting the corresponding columns and rows of $W$ removes at most $2nC^4/R^2$ squared Frobenius mass because each row and column has Euclidean norm at most $C$. Choose $R$ with $2C^4/R^2<c/2$. On the retained entries both diagonal factors of $B_i$ exceed or equal $\tanh'(R)>0$, and projection onto a space of dimension at most $m$ removes at most $m C^2$ squared mass. Consequently, for some $b>0$ and all large widths,

\[
 n^{-1}\|P B_i\|_F^2\ge (c/2)\tanh'(R)^4-m C^2/n \ge b .
\]

Because $\|P B_i\|_{\rm op}\le C$, at least $\eta n$ right singular vectors of $P B_i$ have squared singular values at least $b/2$, where $\eta=b/(2C^2)$. Otherwise their total squared mass would be less than $bn$. Let $E$ be their span.

Write $D_a=\operatorname{diag}(\tanh' a_i)$, and write $\odot$ for the coordinatewise product. On the variations $\Delta A=d u_i^\top$ alone, the Hessian quadratic form is $\langle d,H_i d\rangle_n$ with

\[
 H_i=\frac 2m\left(\frac{(B_i^\top w)(B_i^\top w)^\top}{n}
 +r_i D_a W^\top\operatorname{diag}(w\odot\tanh'' p_i)W D_a
 +r_i\operatorname{diag}\big((\tanh'' a_i)\odot W^\top(w\odot\tanh' p_i)\big)\right).
\]

Indeed the first term squares the prediction derivative. The two other terms differentiate the two tanh activations a second time. The trace norm of $H_i$ is at most $M n$ for a constant $M$ independent of width. The rank-one term inside parentheses has trace $\|B_i^\top w\|_n^2\le C^4$. For the middle term use $\|W D_a\|_{\rm op}\le C$ and $\sum_j|w_j|\le nC$ to bound its trace norm by $|r_i| n C^3\|\tanh''\|_\infty$. The last diagonal term contributes at most $|r_i| n C^2\|\tanh''\|_\infty$ by Cauchy–Schwarz. Here $|r_i|\le C+\max_j |y_j|$.

The space of eigenvectors of $H_i$ with eigenvalue greater than $2M/\eta$ has dimension at most $\eta n/2$. Its orthogonal complement intersects $E$ in a subspace of dimension at least $\eta n/2$. For each $d$ in that intersection, pair $\Delta A=d u_i^\top$ with $\Delta w=-t\,\mathrm{sign}(r_i)P B_i d$ and $\Delta W=0$. The mixed derivative above gives a joint quadratic form bounded above by

\[
 \left(2M/\eta - 2t\rho b/m\right)\|d\|_n^2 .
\]

Choose a fixed $t>0$ making the coefficient at most $-1$. The squared metric norm of each joint variation is at most $(\|u_i\|^2+t^2 C^2)\|d\|_n^2$. The linear map from $d$ to this variation is injective, so the min–max principle gives the stated number and size of negative eigenvalues. In particular a bounded Frobenius displacement from the initial Gaussian $W_0$ preserves its order-$n$ squared Frobenius mass and bounded operator norm whenever the corresponding initial bounds hold.

## A stationary near-pair with a fitted third sample

There are positive-error saddles within these bounds. Choose independent unit vectors $x_1,x_2,x_3$, with $x_1,x_2$ as close as desired at fixed nonzero separation. Fix labels $y=(b,-b,Y)$ with $bY\ne0$. Select $A$ so $Ax_1=Ax_2=0$ and $Ax_3=\operatorname{atanh}(1/2)\mathbf1$, using the dual vector $u_3$. Start the construction with a Gaussian matrix $W_0$ from the prescribed initialization and define $p=W_0\mathbf1/2$. For $D=\operatorname{diag}((1+|p_k|)^{-1})$, set

\[
 \lambda=\frac{p^\top D\tanh(p)}{p^\top Dp},\qquad
 z=D(\tanh(p)-\lambda p),\qquad
 W=(I-zz^\top/\|z\|^2)W_0,\qquad
 w=\frac{Y z}{\langle z,\tanh p\rangle_n}.
\]

For $n\ge2$, $z\ne0$ almost surely and $z^\top p=0$. We have $0<\lambda\le1$ and $\|z\|_\infty\le1$. The denominator of $w$ is the minimum of $n^{-1}\sum_k (1+|p_k|)^{-1}(\tanh p_k-tp_k)^2$ over scalar $t$. The coordinates of $p$ are independent centered Gaussians of variance $1/4$. By the law of large numbers applied to the three weighted second moments, this minimum converges in probability to its strictly positive population value. In particular even $\|w\|_\infty$ is bounded with probability tending to one. The middle matrix changes by at most $\|W_0\|_{\rm op}$ in Frobenius norm. We have $Wq_1=Wq_2=0$, $Wq_3=p$, and $W^\top w=0$. The predictions are $(0,0,Y)$. The readout and middle derivatives vanish on the first two examples after residual weighting since both features $q_i,v_i$ vanish. The first-layer derivatives vanish since $W^\top w=0$ and $\tanh'(0)=1$. The third residual vanishes. The loss $2b^2/3$ lies strictly below its initial value $(2b^2+Y^2)/3$. To realize the labels, a single repeated scalar channel can prescribe the three first-layer preactivations independently and invert two successive tanh activations after choosing the readout large enough.

This construction establishes a stationary state for one fixed compatible dataset. Its reachability from the specified initialization is open. Uniform negative curvature excludes positive-loss local minima among the bounded states above. A deterministic width-first Euler trajectory could still approach the stable set of a saddle, and transferring a finite-width strict-saddle avoidance result would require a uniform escape argument for that trajectory.
