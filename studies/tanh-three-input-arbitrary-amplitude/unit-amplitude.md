# A finite-time sufficient test for the unit-amplitude trajectory

Fix $y=(3,4,-5)$ and the model and physical step $h$ of [the study](bounds.md). The question here is whether information at finitely many times can prove permanent fitting by every sufficiently fine Euler mesh. The test below has this implication. Its inequalities have not been verified for a successful trajectory from initialization at this amplitude.

## The target direction changes on the first actual Euler step

For $\sigma>0$ and a pair $(X,Y)$ of centered Gaussians of variance $\sigma^2$ and correlation $c$, let $k_\sigma(c)=\mathbb E[\tanh X\tanh Y]$. This function vanishes at zero and is increasing and strictly convex for $0<c<1$. Indeed, differentiating the Gaussian density in $c$ is the same as applying $\sigma^2\partial_x\partial_y$ to it, as follows by differentiating its Gaussian Fourier transform. Two integrations by parts give $k_\sigma'(c)=\sigma^2\mathbb E[\tanh'(X)\tanh'(Y)]>0$. Repeating gives $k_\sigma''(c)=\sigma^4\mathbb E[\tanh''(X)\tanh''(Y)]$. Gaussian decay and the bounded derivatives justify these steps on every compact subinterval of $(-1,1)$. Realize the pair by adding independent $N(0,\sigma^2(1-c))$ noises to the same $N(0,\sigma^2 c)$ variable. The last expectation is the mean square of the conditional mean of $\tanh''(X)$. For positive shared mean, that conditional mean is strictly negative: $\tanh''$ is odd and negative on the positive half-line, and the conditional Gaussian density gives $x>0$ more weight than $-x$. This proves strict convexity.

At initialization set $\sigma=1/\sqrt2$ and $v=k_\sigma(1)>0$. The second feature Gram entry at input cosine $c$ is $K(c)=k_{\sqrt v}(k_\sigma(c)/v)$. This follows from the covariance of the two first-layer features and the independence of the initialized middle matrix. In particular $K(0)=0$, and composition preserves strict increase and convexity on $(0,1)$. Thus $K(c)/c$ is strictly increasing there. If $G_0$ is the initialized top Gram, the first two entries of $G_0y$ are $3K(1)-5K(3/5)$ and $4K(1)-5K(4/5)$. For these to be proportional to $(3,4)$ would require $K(3/5)/(3/5)=K(4/5)/(4/5)$, which strict convexity excludes. Because the initial readout is zero, the first hidden update vanishes and $r_1=-y+(2h/3)G_0y$ exactly. Consequently the residual already has a nonzero component perpendicular to $y$ for every $h>0$.

## The Jacobian near one trained state

Use the canonical population spaces of the [fixed Gaussian program](../../docs/12-three-sample-learning.qmd#sec-docs-special-data-limits-l4072). Write $\theta=(U,B,A)$ for the first-layer weight row, the middle operator and the readout on these spaces. The raw increment norm is the product norm of $L^2(\Omega_1;\mathbb R^2)$, Hilbert–Schmidt operators and $L^2(\Omega_2)$. For each $v_i=x_i/\sqrt2$, put

$$
Q_i=\tanh(U\cdot v_i),\quad Z_i=BQ_i,\quad P_i=\tanh Z_i,\quad
f_i=\mathbb E_2[A P_i],\quad r=f-y.
$$

Let $J(\theta)$ map a raw increment to its first-order change in $f\in\mathbb R^3$. The row for sample $i$, written as a raw gradient, is

$$
\left(v_i\tanh'(U\cdot v_i) C_i,\ D_i\otimes Q_i,\ P_i\right),
\quad D_i=A\tanh'(Z_i),\quad C_i=B^*D_i .
$$

Here $D\otimes Q$ sends $g$ to $D\,\mathbb E_1[Qg]$. This follows from the [continuously differentiable scalar prediction theorem](../../docs/12-three-sample-learning.qmd#thm-docs-special-data-limits-l4214), which applies to tanh with bounded first and second derivatives and this affine space of middle operators. The population Euler update is exactly $\theta^+=\theta-(2h/3)J(\theta)^*r$. Every finite iterate in this common representation has the width-first loss in the question by finite-program identification. No continuous training flow is required below.

Take a reference state $\theta_*$ reached in a finite Gaussian program of Euler steps. Let $a$ bound $\|A_*\|_\infty$, $b$ bound $\|B_*\|_{\rm op}$, and $d=\max_i\|C_{i,*}\|_{L^4}$. These are finite. The readout bound comes from summing the residuals, the middle norm from the initialized norm and Hilbert–Schmidt increments, and the fourth moments from the Gaussian program theorem. Define

$$
d_1=1+2a(1+b),\quad d_2=a+(1+b)d_1,\quad
\delta(R)=\sqrt3\left[(1+b+d_1+a+d_2)R+d\sqrt{2R}\right].
$$

On the raw ball of radius $0<R\le1$ about $\theta_*$, one has $\|J(\theta)-J(\theta_*)\|_{\rm op}\le\delta(R)$. Indeed the changes in $Q_i,Z_i,P_i$ have $L^2$ norms at most $R,(1+b)R,(1+b)R$. Multiplication by the bounded reference readout then bounds the change in $D_i$ by $d_1R$, and the change in $C_i$ by $d_2R$. For the remaining bottom gate, $\tanh'$ takes values in $[0,1]$ and is 2-Lipschitz. Its change has $L^4$ norm at most $\sqrt{2R}$, by bounding its fourth power by its square. Hölder's inequality bounds its product with $C_{i,*}$ in $L^2$ by $d\sqrt{2R}$. The middle rank-one block changes by at most $(d_1+a)R$. Adding the block bounds and taking the sum of squared row norms proves the assertion.

For a sharper bound, one may replace $d\sqrt{2R}$ in $\delta$ by the smaller of that value and
$$
\inf_{H>0}\left(2HR+\max_i\|C_{i,*}\mathbf1_{\{|C_{i,*}|>H\}}\|_2\right).
$$
This follows by splitting the same bottom-gate product at $H$. At a fixed reference node $C_{i,*}$ is a centered Gaussian plus a bounded, possibly dependent, correction, by the two-sided conditioning calculation in [the fixed-step argument](bounds.md). If $B_i$ bounds that correction and $G_i$ is the Gaussian term, its tail norm is bounded by $\|(|G_i|+B_i)\mathbf1_{\{|G_i|>H-B_i\}}\|_2$. In particular the alternative bound is $O_*(R\sqrt{\log(1/R)})$ as $R\downarrow0$, by choosing $H=\max_i B_i+c_*\sqrt{\log(1/R)}$ with $c_*$ sufficiently large relative to the largest Gaussian standard deviation. These constants concern just the chosen finite node.

## Persistence from an enclosed state

Let $M=\|J(\theta_*)\|_{\rm op}$ and $m=\lambda_{\min}(J(\theta_*)J(\theta_*)^*)$. Strict positivity of the readout Gram gives $m>0$ at each finite trained reference state. Suppose at a mesh node the actual state lies within distance $e$ of $\theta_*$ and for some $0<R\le1$

$$
\begin{split}
\delta(R)(2M+\delta(R))&\le m/2,\\
e+\frac{2(M+\delta(R))}{m}
\left(\|f(\theta_*)-y\|_2+(M+\delta(R))e\right)&\le R .
\end{split} \tag{1}
$$

Use $\eta=2h/3\le M^{-2}$. Then the residual norm contracts by the factor $1-\eta m/2$ at every subsequent step. To prove this, integrate $J$ along the straight line from $\theta$ to $\theta-\eta J(\theta)^*r$. For a segment inside the ball, the resulting residual update differs from $(I-\eta J_*J_*^*)r$ by at most $\eta\delta(R)(2M+\delta(R))\|r\|_2$, where $J_*=J(\theta_*)$. Each step's raw displacement is at most $\eta(M+\delta(R))\|r\|_2$. Assuming contraction at the preceding steps, the geometric sum of these displacements, **including the step about to be taken**, is bounded by $2(M+\delta(R))\|r_{\rm entry}\|_2/m$. Since $\|r_{\rm entry}\|_2\le\|f(\theta_*)-y\|_2+(M+\delta(R))e$, (1) puts the entire next segment in the ball. This closes the induction also at its first step.

## One finite reference polygon for all finer step sizes

Let $F(\theta)=-(2/3)J(\theta)^*(f(\theta)-y)$. Choose a finite reference Euler polygon starting at the prescribed initialization, with nodes $\bar\theta_j$ at $t_j$, $0=t_0<\cdots<t_N=T_0$. Its velocity on $[t_j,t_{j+1}]$ is $F_j=F(\bar\theta_j)$ and its step length is $\Delta_j=t_{j+1}-t_j$. Set $V=\max_{j<N}\|F_j\|_{\rm raw}$.

Choose radii $0<R_j\le1$ and compute $M_j,\delta_j=\delta_j(R_j)$ using the reference node $j$. On its ball the difference between the actual velocity and $F_j$ is bounded by

$$
\omega_j=\tfrac23\left(\delta_j\|f(\bar\theta_j)-y\|_2+
                  (M_j+\delta_j)^2R_j\right).
$$

Indeed the change in $J$ multiplies the reference residual and the current $J$ multiplies the change in $f$. Integration along the segment from the reference gives $\|f-f(\bar\theta_j)\|_2\le (M_j+\delta_j)R_j$.

Define $E_0=0$ and $E_{j+1}=E_j+\Delta_j\omega_j$. For a proposed step ceiling $h_0>0$, require the finite list of inequalities

$$
E_{j+1}+\Delta_j\|F_j\|_{\rm raw}+h_0 V\le R_j
\qquad(0\le j<N). \tag{2}
$$

For every $0<h\le h_0$, linearly interpolate the parameters of its actual population Euler run. Its distance from the reference polygon through $T_0$ is bounded by the linear interpolant $E(t)$ of the $E_j$. To see this, induct over actual Euler steps. For $t$ in the current actual step starting at $t_k=kh$ and also in reference interval $j$, the bound at the left actual node gives

$$
\|\theta_k-\bar\theta_j\|_{\rm raw}
\le E(t_k)+Vh+\Delta_j\|F_j\|_{\rm raw}\le R_j .
$$

This comparison uses the reference polygon between $t_k$ and $t$ and thus permits step boundaries to cross. The two velocities on the overlapping interval differ by at most $\omega_j=E'(t)$, which proves the bound up to the next actual node by integration. The starting distance is zero.

In particular at the actual node $\lfloor T_0/h\rfloor h$, the distance to the final reference state is at most $e=E_N+h_0V$. If the last reference node satisfies (1) with this $e$ and $2h_0/3\le M^{-2}$, the all-time conclusion follows for $s=1$. For example the squared residual after that node decays by at least the factor $\exp[-(2m/3)kh]$ over a further $k$ steps. The reference quantities in (1) and (2) depend on a fixed finite program. They can be bounded using the Gaussian source expressions including adjoint reuse. A successful test requires actual bounds on those quantities. The strict positivity of $m$ at the final node by itself puts no upper bound on its residual.
