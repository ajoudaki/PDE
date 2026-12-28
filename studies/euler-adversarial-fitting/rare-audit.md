# Rare unsaturated neurons after the second Euler update

Use the three unit inputs with Gram (8) of `three-plateau.md`, labels $\lambda l$ with $l=(1/2,1,3/2)^\top$, physical step $\eta$, $\alpha=2\eta/3\in(0,1/3]$, and $s=(\alpha\lambda)^2$. Width tends to infinity at each fixed parameter pair. At step two, for constants depending only on the inputs and $l$ and for all sufficiently large $s$,

$$
 K^v_2\succeq c s^{-1}I,\qquad \|K^v_2-\mathbf1\mathbf1^\top\|_{\rm op}\le C s^{-1},\qquad K^W_2\succeq c\alpha^2 I .
$$

Here $K^v_2$ is the readout feature Gram and $K^W_2$ is the contribution to the tangent Gram from training the middle matrix. In particular the contrast eigenvalues of the readout Gram have order $s^{-1}$. At fixed positive step the middle-layer tangent retains a strictly positive lower bound.

**Gaussian remainder.** Let $Q=\tanh(A_0X^\top)$, $Z=W_0Q$, $V=\tanh Z$, $U=Vl$ and $D_{ui}=U_u\operatorname{sech}^2 Z_{ui}$. Let $H=W_0^\top D$ and $Q_2=\tanh(A_2X^\top)$. All these arrays except $U$ have three columns. Conditional on $A_0,Z,H$, the exact Euler $Q_2$ is known, including the empirical coefficient $R=(I-\alpha V^\top V/n)l$. Write $P_Q,P_D$ for orthogonal projections onto column spaces, $P^\perp=I-P$, and $Q^+$ for the pseudoinverse. The conditional representation is

$$
 W_2 Q_2= Z Q^+ Q_2+D(D^\top D)^{-1} H^\top P_Q^\perp Q_2
   +s D\operatorname{diag}(R)Q^\top Q_2/n+P_D^\perp E .
$$

Indeed, conditioning the Gaussian matrix first on $W_0Q=Z$ fixes its $P_Q$ part. This makes $D$ known. Conditioning next on $W_0^\top D=H$ fixes the $P_D$ part on the remaining columns. Thus $E$ has conditionally independent centered Gaussian rows of covariance $S_n=Q_2^\top P_Q^\perp Q_2/n$. Removing $P_D$ from $P_D^\perp E$ changes the normalized Frobenius norm by $o_{\mathbb P}(1)$ since the conditional expected squared norm of $P_D E$ is at most $3\operatorname{tr} S_n$. Lipschitz bounded feature and derivative observables are unaffected in the width limit. The empirical Grams of $Q,D$ have positive-definite limits by (5) of `three-plateau.md`. Also $\|H\|_F/\sqrt n\le\|W_0\|_{\rm op}\|D\|_F/\sqrt n=O(1)$ with probability tending to one. Thus the two regression coefficient matrices in the first two terms are bounded independently of $s$.

**Innovation covariance.** In the width limit $S_n$ is the residual covariance from least-squares regression of $Y=\tanh(a+sT)$ on $Q=\tanh a$, with $a,T$ from (5)–(6) of `three-plateau.md`. This follows by the same bounded one- and two-column limits used for the overlaps there. For every subsequence with $s\to\infty$ choose a further one with $\alpha\to\alpha_*$. On the common Gaussian coupling, $Y\to\operatorname{sign} T(\alpha_*)$ almost surely. Conditional on $a$, $T=P\operatorname{diag}(R_b\operatorname{sech}^2 a_b)(M(a)+\xi)$ is a nondegenerate Gaussian since $P$, the diagonal factor, and the covariance of $\xi$ are invertible. All eight sign patterns have positive conditional probability. Thus every nonzero linear combination of its sign vector has strictly positive conditional variance. Regression on $Q$ retains at least this expected conditional variance. Bounded convergence and compactness of $[0,1/3]$ give $S_n\succeq\kappa I$ with probability tending to one at each parameter pair with sufficiently large $s$, for a uniform $\kappa>0$. Also $S_n\preceq3I$.

**Readout bound.** On rows with bounded $Z$ and $|U|\le1/s$ all three conditional means are bounded. A compact patch around $Z=0$ of this kind has limiting mass at least $c/s$, by the smooth change of variables $V=\tanh Z$ and the positive density of $V$ there. For any bounded mean $m$ and $\kappa I\preceq S_n\preceq3I$, the second moment of $\tanh(m+N(0,S_n))$ has smallest eigenvalue bounded below uniformly. Full Gaussian support makes each quadratic form on the unit sphere strictly positive and compactness gives uniformity. Conditional row independence after removing the projection and bounded conditional variances justify the empirical average. This proves the lower bound.

For the upper bound, on the shell $k\le\|Z\|_\infty<k+1$ the first two conditional means are $O(1+k)$. Each trained overlap and each $R_i$ has a strictly positive uniform lower bound for large $s$ by (7) and (9) of the plateau proof. The third mean therefore has sign $U$ and magnitude at least $cs|U|e^{-2(k+1)}$ in each coordinate. For a Gaussian innovation of bounded variance, $|\tanh z-\operatorname{sign}U|\le 2\exp(-2\operatorname{sign}(U)z)$ bounds the conditional expected discrepancy by $C e^{Ck}\exp(-cs|U|e^{-2(k+1)})$. In the limiting initial Gaussian row law the shell density is at most $Ce^{-c k^2}$. At fixed $Z_2,Z_3$, integrate in $U$ using $\partial U/\partial Z_1=l_1\operatorname{sech}^2 Z_1\ge l_1 e^{-2(k+1)}$. The integral over the shell is bounded by $C(k+1)^2e^{-ck^2+C' k}/s$, summable in $k$. Thus the average absolute feature discrepancy is $O(1/s)$, which gives the stated operator-norm upper bound by entrywise multiplication of bounded features.

**Middle-layer bound.** Put $t=Kl$ for the initial readout Gram $K=\mathbb E[VV^\top]$. Its three cross terms satisfy $0<k_{12}<k_{13}<k_{23}$ because the scalar covariance map at each tanh layer has strictly positive derivative in the incoming covariance, $\mathbb E[\tanh'(G_1)\tanh'(G_2)]$, by Gaussian integration by parts for a bivariate Gaussian of fixed marginal variances. Hence $t_2/l_2-t_3/l_3=k_{12}/2+5k_{23}/6-k_{13}/3>0$. Take a bounded patch in the interior of the $V$ cube at $l^\top V=0$ with $t^\top V>d>0$, which exists since $l,t$ are linearly independent. Its adjacent slice $-1/s<U<-1/(2s)$ has mass at least $c/s$. There $w_2=\sqrt{s}(2U-\alpha t^\top V)$ satisfies $|w_2|\ge d\alpha\sqrt{s}$ in the width limit. All conditional means are bounded on this slice, and with uniformly positive conditional probability all three $|(W_2Q_2)_i|$ lie in a fixed finite interval. Equivalently one can average the bounded Lipschitz functions $\operatorname{sech}^4$ on this slice before restoring the projection. It follows that $n^{-1}\sum_u w_{2,u}^2\operatorname{sech}^4((W_2 Q_2)_{ui})\ge c\alpha^2$ for each $i$ in the width limit.

For every $v\in\mathbb R^3$, the squared middle-matrix output derivative in direction $v$ obeys

$$
 v^\top K^W_2 v\ge \lambda_{\min}(Q_2^\top Q_2/n)\sum_i v_i^2\,n^{-1}\sum_u w_{2,u}^2\operatorname{sech}^4((W_2Q_2)_{ui}).
$$

This is the squared norm of the derivative rows $w_{2,u}n^{-1}\sum_i v_i\operatorname{sech}^2((W_2Q_2)_{ui})Q_{2,\cdot i}^\top$ bounded via the trained first-layer Gram, which dominates $S_n$. This proves the middle-layer assertion. For the unhalved MSE the mobility-weighted squared gradient at step two is at least $(4/9)c(s^{-1}+\alpha^2)\|r_2\|^2$. Since $\|r_2\|\ge c\lambda$ for large $s$ by the plateau and the unequal labels, the lower bound is of order at least $\lambda^2(s^{-1}+\alpha^2)$. This concerns the local gradient. The nonlinear simultaneous third Euler step and the later loss remain governed by the finite-horizon plateau estimates.

**Matching scale for the full tangent on contrasts.** On the same negative $U$ slice, $|w_2|\ge\sqrt s(s^{-1}+d\alpha)$, which also gives $K^W_2\succeq c(s^{-2}+\alpha^2)I$. For an upper bound, insert $|U|^k$ in the shell integration for $k=0,1,2$. Since $\operatorname{sech}^2 z\le4\exp(-2\operatorname{sign}(U)z)$, the change of variable and the integral of $|u|^k e^{-a|u|}$ give

$$
 \left\langle |U|^k \operatorname{sech}^2 z_{2,i}\right\rangle=O(s^{-k-1}),\qquad z_{2,i}=(W_2Q_2)_{\cdot i},
$$

where brackets denote a width-limit neuron average. The extra shell factor $e^{2k(j+1)}$ on shell $j$ remains summable against its Gaussian tail. Now $|w_2|\le C\sqrt s(|U|+\alpha)$ gives $\langle w_2^2\operatorname{sech}^4 z_{2,i}\rangle=O(s^{-2}+\alpha^2)$. This bounds every diagonal of the positive semidefinite middle Gram from above. For the first-layer Gram, the normalized norm of $W_0^\top(w_2\odot\operatorname{sech}^2 z_{2,i})$ is $O(s^{-1}+\alpha)$ by the operator-norm bound on $W_0$. The rank-three part of $W_2^\top$ adds at most

$$
 C s\langle |Uw_2|\operatorname{sech}^2 z_{2,i}\rangle
 =O(s^{-3/2}+\alpha s^{-1/2}).
$$

First-layer activation derivatives are bounded by one, and all inputs have unit norm. Thus the first-layer Gram has operator norm $O(s^{-2}+\alpha^2)$ as well. Every unit vector $v$ with $v^\top\mathbf1=0$ consequently satisfies

$$
 c(s^{-1}+\alpha^2)\le v^\top K^{\rm tan}_2v\le C(s^{-1}+\alpha^2).
$$

Along $s\to\infty$, the full tangent Gram approaches $\mathbf1\mathbf1^\top$ precisely on sequences for which $\alpha\to0$. This criterion applies at step two of this explicit correlated dataset.

The middle Gram also determines an **actual simultaneous Euler displacement**. Its two-sided bounds and $\|r_2\|\asymp\lambda$ give

$$
 \|W_3-W_2\|_F=\alpha\sqrt{r_2^\top K^W_2r_2}\asymp \alpha\lambda(\alpha+s^{-1}).
$$

The increment has rank at most three, so its operator norm has the same order. At any fixed positive step the third update changes the middle matrix by order $\alpha^2\lambda$ while the three upper feature columns continue to approach the same sign vector. The increment divided by $s$ tends to zero as required by the plateau induction.
