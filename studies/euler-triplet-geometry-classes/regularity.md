# Euler estimates for the common prediction

Let $x_1,x_2,x_3\in\mathbb R^d$ have norm one and let $\phi=\tanh$ act coordinatewise. Write $\langle u,v\rangle_n=u^\top v/n$ and $\|u\|_n^2=\langle u,u\rangle_n$. For a width $n$, the parameters are $A\in\mathbb R^{n\times d}$, $W\in\mathbb R^{n\times n}$, and $w\in\mathbb R^n$. Define
$$
 a^p=Ax_p,\quad y^p=\phi(a^p),\quad z^p=Wy^p,\quad
 v^p=\phi(z^p),\qquad q=\tfrac13\sum_p v^p,\qquad g=\langle w,q\rangle_n.
$$
Here $g$ is the arithmetic mean of the three predictions. The estimates concern the scalar surrogate with loss $(g-s)^2/2$. Its simultaneous Euler update increments $(w,W,A)$ by $\lambda(D_w,D_W,D_A)$, where $\lambda=h(s-g)$. For $w_0=0$ it suffices to consider $s>0$ since replacing $w,s$ by $-w,-s$ gives the reflected trajectory, and the initial state fits $s=0$. The directions are
$$
\begin{aligned}
 d^p&=w\odot\phi'(z^p),\qquad b^p=W^\top d^p,\\
 D_w&=q,\qquad
 D_W=\tfrac1{3n}\sum_p d^p(y^p)^\top,\qquad
 D_A=\tfrac13\sum_p (b^p\odot\phi'(a^p))x_p^\top .
\end{aligned}
$$
They are the gradients of $g$ in the product inner product with weights $1/n,1,1/n$ on the Euclidean or Frobenius products for $w,W,A$, respectively. In the notation of [the global clock estimate](energy.md), $g=f$, $q=\bar v$, $h=\eta$, and $\lambda_j=h_j$. Equivalence of the scalar surrogate to a symmetric infinite-width trajectory is a separate step.

## Bounds on a residual-clock interval

Let the clock start at zero and increase by $|\lambda_j|$ at step $j$. Assume $\|W_0\|_{\rm op}\le L$. On all steps up to cumulative clock $R<\infty$, the following constants depend only on $L,R$. They are independent of the width, the number of steps and $A_0$. Bounds for an affine segment include its endpoint in the clock budget. Since $\|D_w\|_\infty\le1$ and $\|D_W\|_F\le\|w\|_\infty$, summation gives
$$
 \|w\|_\infty\le R,\qquad \|W\|_{\rm op}\le L+R^2.
$$
Also $\|b^p\|_n\le (L+R^2)R$, hence $\|D_A\|_F/\sqrt n$ is bounded by the same constant. The changes in $w,W,A$, measured in the product norm, are bounded by $C_R|\lambda_j|$. Throughout, $C_R\ge1$ can be enlarged to accommodate these finitely many inequalities.

The maps $y^p,z^p,v^p,q,d^p,b^p$ along a step change by at most $C_R|\lambda_j|$ in $\|\cdot\|_n$. Indeed $\phi,\phi'$ are Lipschitz, $y^p$ is bounded coordinatewise by one, $w$ is bounded coordinatewise by $R$, and both multiplication by $W$ and by $W^\top$ have norm at most $L+R^2$. For instance
$$
 \|b^p_{j+1}-b^p_j\|_n
 \le \|W_{j+1}-W_j\|_{\rm op}\|d^p_{j+1}\|_n
     +\|W_j\|_{\rm op}\|d^p_{j+1}-d^p_j\|_n .
$$
Thus $|g_{j+1}-g_j|\le C_R|\lambda_j|$. In particular $s-g_j>0$ implies $s-g_{j+1}>0$ whenever $h C_R<1$.

Fix a finite block $I=\{a,\ldots,b-1\}$ on which all $\lambda_j\ge0$ and the enclosing clock is at most $R$. Put $T=\sum_{j\in I}\lambda_j$ and $\lambda_*=\max_{j\in I}\lambda_j$. For any $M\ge1$,
$$
 g_b-g_a\ \ge\
 \sum_{j\in I}\lambda_j\|q_j\|_n^2
 -C_R\bigl[(1+T)/M+(1+M)\lambda_*T\bigr],
 \qquad
 |g_b-g_a|\le C_R T. \tag{1}
$$
The sum on the right can also retain the squared $W$-gradient and the squared $A$-gradient restricted to the coordinates kept below.

To prove (1), define $H_i=\max_{j\in I,p}|(b^p_j)_i|$. The coordinatewise estimate by initial values and total variations gives
$$
 \|H\|_n\le\sum_p\left(\|b^p_a\|_n+
            \sum_{j=a}^{b-2}\|b^p_{j+1}-b^p_j\|_n\right)\le C_R.
$$
Let $P$ be the diagonal projection retaining precisely $H_i\le M$. Use the same $P$ throughout the block. At most $nC_R^2/M^2$ coordinates are removed. Define $g_P$ by replacing $y^p$ with $P y^p$ in its forward evaluation while following the original parameter trajectory. Since $\|(I-P)y^p\|_n\le C_R/M$, every subsequent forward vector changes by at most $C_R/M$ in $\|\cdot\|_n$, and $|g_P-g|\le C_R/M$.

Write $D^P$ for the product-metric gradient of $g_P$. Its formulas replace $y^p$ by $P y^p$ in the forward evaluation and the $W$-gradient, and apply $P$ to the backpropagated first-layer gradient. The Lipschitz bound on $\phi'$, the uniform bound on $w$, and the bound on $\|W\|_{\rm op}$ give
$$
 \|D_w^P-D_w\|_n+\|D_W^P-D_W\|_F+
     n^{-1/2}\|D_A^P-PD_A\|_F\le C_R/M .
$$
For the middle term, use $\|u v^\top/n\|_F=\|u\|_n\|v\|_n$ on the two differences in each outer product. The last term follows by multiplying the change in $d^p$ by $W^\top$, then by the bounded first-layer derivative and the projection. Since $D_A^P=PD_A^P$, the derivative of $g_P$ in the actual direction $D$ is bounded below by
$$
 \|q_j\|_n^2+\|D_{W,j}\|_F^2+n^{-1}\|PD_{A,j}\|_F^2-C_R/M .
$$

On the affine segment from step $j$, differentiate in the clock argument $u\in[0,\lambda_j]$ with constant direction $D_j$. The row bound $\|(PD_{A,j})_{i,:}\|_2\le M$ follows from the definition of $H$. For each input, $\|P D_{A,j}x_p\|_n\le C_R$. The first and second derivatives of $P\phi((A_j+uD_{A,j})x_p)$ therefore have normalized norms bounded by $C_R$ and $C_R M$, respectively. Indeed the second derivative is $P\big(\phi''(a^p(u))\odot(D_{A,j}x_p)^2\big)$, with the square taken coordinatewise. The product rule for the masked second-layer preactivation $z_P^p=(W_j+uD_{W,j})P\phi(a^p(u))$ then gives $\|(z_P^p)'\|_n\le C_R$ and $\|(z_P^p)''\|_n\le C_R(1+M)$. Differentiating $\langle w_j+uD_{w,j},\phi(z_P^p)\rangle_n$ twice requires only the normalized first moment of $((z_P^p)')^2$, since the multiplier $w_j+uD_{w,j}$ is bounded in supremum norm. Consequently $|g_P''(u)|\le C_R(1+M)$. Taylor's formula, summation and the two endpoint discrepancies prove (1).

## Capture from a small residual

Assume at a checkpoint $a$ that $\delta=s-g_a>0$, the initial clock through $a$ is at most $R-1$, and $R>1$. There exist $\delta_0>0$, $h_0>0$ and $D<\infty$, depending only on $s,R,L$, such that $\delta\le\delta_0$ and $0<h<h_0$ imply convergence $g_k\to s$. The remaining clock is at most $2(D+1)\delta$. This gives convergence of the bounded parameter trajectory in its product norm. In particular the total motion after the checkpoint in each scaled parameter norm is at most $2C_R(D+1)\delta$.

Here are the choices and the stopping argument. Put $\kappa=(s/(2R))^2$, $D=4/\kappa$, and $Q=1+C_R(D+1)$. Take $\delta_0\le \min\{1/[2(D+1)],s/(2Q),1\}$. Consider a single stage beginning with residual $e\le\delta_0$. Stop on the first endpoint where the residual is at most $e/2$ or the stage clock reaches $De$. Until that final step the clock is below $De$, so the pre-step residual is bounded by $(1+C_R D)e\le Qe$. If $hQ\le1$, the last step adds at most $e$ to the clock. Every endpoint up to stopping then has residual at most $Qe$, and each one has positive residual for $h C_R<1$. The estimates apply up to those endpoints as long as the stage has $(D+1)e$ remaining clock available. Termination occurs after finitely many steps because every step before reaching $e/2$ adds at least $he/2$ to the clock.

Throughout the stage $g\ge s-Qe\ge s/2$. Hence $\|q\|_n^2\ge\kappa$ by $g=\langle w,q\rangle_n$ and $\|w\|_n\le R$. In (1) choose $M=B/e$, with $B\ge1$ large enough that $2C_R/B\le1/4$. There is $T\le (D+1)e\le1$, and the two error bounds are
$$
 C_R(1+T)/M\le e/4,\qquad
 C_R(1+M)\lambda_*\le C_R(1+B)hQ\le\kappa/2
$$
by reducing $h_0$. If $T\ge De$, (1) would give $g_b-g_a\ge\kappa D e/2-e/4>e$, contradicting positivity of the residual. Therefore the residual halves within clock $(D+1)e$. Restarting this argument costs at most $2(D+1)\delta\le1$ over all stages, justifying every clock bound. All intervening residuals are bounded by $Qe$ at the corresponding stage, and the stage-start residuals decrease geometrically. This proves the assertion for all later iterates.

If the full trajectory has a uniform clock bound $L_*$ from initialization, take $R=L_*+1$. Some index $m\le\lfloor L_* /(h\delta_0)\rfloor$ has residual at most $\delta_0$. Otherwise the partial clock through $m+1$ exceeds $L_*$. Each subsequent halving stage lasts at most $N_h=\lceil 2D/h\rceil+1$ steps, since every preterminal step starts with residual greater than half the initial residual of that stage. For all $k\ge m$ this gives
$$
 0<s-g_k\le Q\delta_0\,2^{-\lfloor(k-m)/N_h\rfloor}.
$$
For every sufficiently small $h$ the resulting convergence in physical time $kh$ is uniform in width and in the choice of $h$.

The cutoffs in this proof act only in the observable used for the inequality. The training update uses all coordinates.
