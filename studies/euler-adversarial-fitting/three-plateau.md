# A three-point plateau on an open set of input geometries

Consider three inputs $x_i\in\mathbb R^3$ collected as the rows of a matrix $X$ and labels $y=\lambda l$, where $l=(1/2,1,3/2)^\top$ and $\lambda>0$. Write $P=XX^\top$ for the input Gram. At width $n$, the network has first hidden features $q_i=\tanh(Ax_i)$, last hidden features $v_i=\tanh(Wq_i)$, and outputs $f_i=w^\top v_i/n$. The entries of $A_0,W_0$ are independent centered Gaussians with variances $1,1/n$, and $w_0=0$. All three layers train simultaneously with mobilities $n,1,n$ for $A,W,w$. For physical Euler step $\eta$, put $\alpha=2\eta/3$ for gradient descent on the unhalved mean squared loss. Write $r_j=y-f_j$ and $K^v_{j,ib}=v_{j,i}^\top v_{j,b}/n$ at step $j$, also using these symbols for their population values.

**Result.** There is an open neighborhood of $I_3$ in the space of positive-definite input Gram matrices such that **every** geometry in this neighborhood has the following property for **every** fixed $0<\eta\le1/2$. For each prescribed finite integer $S\ge2$, taking the width limit first and then $\lambda\to\infty$ gives, simultaneously for $2\le j\le S$,
$$
 K^v_j\longrightarrow\mathbf1\mathbf1^\top,\qquad
 f_j/\lambda\longrightarrow b_j\mathbf1,\qquad
 b_j=1+(1-2\eta)^{j-2}(b_2-1),\qquad \mathbf1=(1,1,1)^\top,       \tag{1}
$$
where $b_2$ is determined explicitly below and the power at $j=2$ is one. In particular, for $\eta=1/2$ and any $3\le j\le S$,
$$
 r_j/\lambda\longrightarrow(-1/2,0,1/2)^\top,\qquad
 \frac{\|r_j\|^2}{\|y\|^2}\longrightarrow\frac17,\qquad
 \frac{r_j^\top K^v_jr_j}{\|r_j\|^2}\longrightarrow0 .           \tag{2}
$$
At every smaller positive fixed step the two limits on the right in (2) are approached in arbitrarily late finite windows. For a finite window one first chooses its start and end, then chooses a sufficiently large finite label scale. The same fixed geometry works for a sequence $\eta\downarrow0$ and arbitrarily long elapsed times $\eta S$, choosing the scale after each step and horizon.

The explicit Gram (8) below gives pairwise inner products $0.04,0.06,0.08$ and the same property on an open neighborhood. These are compatible inputs. Indeed $K^v_0$ is positive definite throughout the neighborhood, so the population linear readout on the initial features can realize all three labels. To see that the example includes a fixed open set with all three pairwise angles different and nonright, take $x_1=e_1$, $x_2=(t,1,0)^\top/\sqrt{1+t^2}$ and $x_3=(2t,3t,1)^\top/\sqrt{1+13t^2}$. For sufficiently small $t>0$ the three cross inner products are positive and distinct, with leading terms $t,2t,3t$ respectively. These strict properties and membership in the neighborhood persist under small input perturbations.

## The exact first two steps

Let $a\sim N(0,P)$ be the vector of first-layer preactivations of one initial neuron. Write $Q_i=\tanh a_i$, $B_i=1-Q_i^2$, and $C_Q=\mathbb E[QQ^\top]$. Let $Z\sim N(0,C_Q)$ be the initial second-layer preactivation vector of a typical output-side neuron and put
$$
 V_i=\tanh Z_i,\qquad d_i=1-V_i^2,\qquad
 K=\mathbb E[VV^\top],\qquad U=l^\top V,\qquad R=(I-\alpha K)l .
$$
The matrices $P,C_Q,K$ are positive definite near $I_3$. In fact a nondegenerate first Gaussian has full support, so a linear combination of its three separate tanh transforms vanishing almost surely would vanish everywhere and then on each coordinate axis. The same reasoning applies to $Z$ and $V$. At $P=I_3$, $C_Q=qI_3$ with $q=\mathbb E\tanh^2 N(0,1)>0$ and $K=pI_3$ with $p=\mathbb E\tanh^2 N(0,q)\in(0,1)$. In particular $R=(1-\alpha p)l$ at $I_3$. The positivity of all $R_i$ persists jointly for $P$ in a neighborhood and $\alpha\in[0,1/3]$, by continuity and compactness.

Define $s=\alpha^2\lambda^2$. The first update has $w_1/\lambda=\alpha U$ rowwise and $r_1/\lambda\to R$ as width tends to infinity. At step two the readout is
$$
 w_2/\lambda=g(Z),\qquad g(Z)=\alpha(l+R)^\top V                 \tag{3}
$$
up to vanishing normalized Euclidean error. For the $k$th first-layer neuron, let $a_{ki}=(A_0x_i)_k$, $Q_{ki}=\tanh a_{ki}$ and $B_{ki}=1-Q_{ki}^2$. For the $u$th second-layer neuron, let $(U_u,d_{ui})$ denote the rowwise initialization functions above. Define $H_{kb}=\sum_u W_{0,uk}U_ud_{ub}$. The simultaneous hidden updates are
$$
 (A_2x_i)_k=a_{ki}+s\sum_b P_{ib}R_b B_{kb}H_{kb},\qquad
 W_{2,uk}=W_{0,uk}+\frac{s}{n}U_u\sum_b R_b d_{ub}Q_{kb}.         \tag{4}
$$
Here and in (3) the finite-width exact formula uses $r_1/\lambda=(I-\alpha K^v_0)l$ in place of $R$. At each fixed $s$ that coefficient replacement gives vanishing error in normalized Euclidean norm for each first-layer projection, and in operator norm for $W_2$. The second correction in (4) is a sum of three bounded-feature outer products divided by $n$, and the conditional second moments of the $H_{kb}$ are uniformly bounded by the computation below.

In the width limit the conditional law of the vector $H_k$ at a given first-layer row $a$ is
$$
 H_b=M_b(a)+\xi_b,\qquad M_b(a)=\sum_e Q_e\,\mathbb E[\partial_e(Ud_b)],
 \qquad \xi\sim N(0,C),\qquad C_{bc}=\mathbb E[U^2d_b d_c],       \tag{5}
$$
where $\xi$ is independent of $a$ and $\partial_e$ differentiates in $Z_e$. To obtain this law, condition on $A_0$. The preactivation vectors in distinct rows of $W_0Q$ are independent Gaussian vectors with covariance $Q^\top Q/n\to C_Q$, with $Q$ here the matrix of first-layer features. For any bounded row function $F$ with bounded first and second derivatives, Gaussian integration by parts once and twice gives
$$
 \begin{aligned}
 n\,\mathbb E[W_{0,uk}F\mid A_0]&=\sum_e Q_{ke}\mathbb E[\partial_e F\mid A_0],\\
 n\,\mathbb E[W_{0,uk}W_{0,uk'}F\mid A_0]&=\delta_{kk'}\mathbb E[F\mid A_0]+O(n^{-1}).
 \end{aligned}
$$
Apply the first formula to $Ud_b$, the second to $U^2 d_bd_c$. The conditional independent row summands have fourth moments $O(n^{-2})$. Their Lyapunov central limit condition follows by summation and their means have order $O(1/n)$. Applying this argument jointly to any fixed two columns yields independent limiting $\xi$ across those columns. The scalar $U$ is nonzero almost surely because it is strictly increasing in $Z_1$ conditional on the other arguments and the conditional normal law has a density. A zero quadratic form for $C$ would give $\sum_b t_b\operatorname{sech}^2 Z_b=0$ almost surely, hence everywhere by continuity and full Gaussian support. Varying each individual argument proves $t_b=0$ for every $b$, hence $C$ is positive definite.

Define the scalar projection drift and its three overlaps by
$$
 T_i=\sum_b P_{ib}R_b B_bH_b,\qquad
 \rho_{ei}(P,\alpha)=\mathbb E[Q_e\operatorname{sign}T_i] .        \tag{6}
$$
The conditional variance of $T_i$ given $a$ is strictly positive since $C$ is positive definite and $P_{ii}R_iB_i>0$. In particular $T_i$ has no atom at zero. The two-column convergence used for (5), followed by exchangeability and the variance formula for a bounded average, yields
$$
 \frac1n\sum_k Q_{ke}\tanh((A_2x_i)_k)\longrightarrow
 \mathbb E[Q_e\tanh(a_i+sT_i)]\longrightarrow \rho_{ei}(P,\alpha).
                                                                        \tag{7}
$$
The first convergence is in probability at fixed $s$. The second is dominated convergence as $s\to\infty$.

## Positivity for one geometry neighborhood at every small physical step

At $P=I_3$, $T_i=R_iB_i H_i$, so its sign equals that of $H_i$. Independence of the $Z_e$ gives
$$
 M_i(a)=l_i D Q_i+\sum_{e\ne i}l_e B Q_e,\qquad
 D=\mathbb E[Z_i\tanh Z_i\,d_i]/q>0,\qquad B=(\mathbb E d_i)^2>0.
$$
For the diagonal coefficient, Gaussian integration by parts yields $\mathbb E[(\tanh Z_i\,d_i)']=\mathbb E[Z_i\tanh Z_i\,d_i]/q$. For the off-diagonals, differentiating in $Z_e$ gives $l_e\mathbb E[d_e d_i]=l_e B$. Each coefficient in $M_i$ is positive. Given the other two $Q$ variables, the mean of $\operatorname{sign} H_i$ is therefore a strictly increasing function of the independent, centered, nonconstant $Q_e$ because $\xi_i$ has positive variance. The covariance with $Q_e$ is strictly positive, as seen by multiplying differences of two independent copies. Thus all nine overlaps in (6) are strictly positive at $P=I_3$, independently of $\alpha\in[0,1/3]$.

The matrix $C_Q$, the expectations in (5), and $K$ depend continuously on positive-definite $P$ by using Gaussian matrix square roots and dominated convergence. Couple the variables as $a=P^{1/2}N$ and $\xi=C^{1/2}N'$ for independent standard normal vectors $N,N'$. Then $T_i$ is almost surely continuous in $(P,\alpha)$, and its limiting value has no atom at zero at each point under consideration. This gives continuity of (6) by bounded convergence. Since there are finitely many pairs $(e,i)$ and the interval $[0,1/3]$ is compact, a single open neighborhood of $I_3$ makes all $R_i$ and $\rho_{ei}$ strictly positive for that whole interval. In particular the geometry can be fixed before the physical step is chosen.

### An explicit input Gram with unequal angles

The same plateau holds on an open neighborhood of the following concrete matrix, with the same step interval.
$$
 P_*=\begin{pmatrix}
 1&0.04&0.06\\
 0.04&1&0.08\\
 0.06&0.08&1
 \end{pmatrix}.                                                    \tag{8}
$$
One can use the three rows of its Cholesky factor as the inputs. It is positive definite by strict diagonal dominance. Its inverse has negative off-diagonals since $(P_*^{-1})_{ib}=(P_{ic}P_{cb}-P_{ib})/\det P_*$ for distinct $i,b,c$, and each numerator is negative.

Write $a_{be}=\mathbb E[\partial_e(Ud_b)]$ for the coefficients of the conditional Gaussian mean in (5). All $a_{be}$ are positive at (8). For $e\ne b$ this follows directly from $a_{be}=l_e\mathbb E[d_b d_e]$. For the diagonal, all marginals $Z_b$ have variance $q=\mathbb E\tanh^2 N(0,1)$ and
$$
 a_{bb}=l_bD-2\sum_{e\ne b}l_e\mathbb E[V_e V_b d_b],
 \qquad D=\mathbb E[Z_b V_b d_b]/q>0 .
$$
The conditional mean of $V_e$ given $Z_b=z$ is an odd function vanishing at zero with Lipschitz constant at most $|(C_Q)_{eb}|/q$, by conditional Gaussian regression and the 1-Lipschitz tanh. Thus $|\mathbb E[V_e V_b d_b]|\le |(C_Q)_{eb}|D$. In the first layer the same argument, together with $|\tanh a_b|\le|a_b|$, gives $|(C_Q)_{eb}|\le |P_{eb}|$ for $e\ne b$. Applied in the second layer it also gives $|K_{eb}|\le|(C_Q)_{eb}|$. Hence $a_{bb}/D$ is bounded below by $l_b-2\sum_{e\ne b}l_e|P_{eb}|$. At (8) these three lower bounds are $0.24,0.72,1.28$. Since $K_{bb}\le1$, each $R_b$ is at least $l_b-(l_b+\sum_{e\ne b}|P_{eb}|l_e)/3>0$ throughout $0\le\alpha\le1/3$.

Condition the Gaussian first-layer vector $a$ on all its magnitudes $u_b=|a_b|$, positive almost surely. The signs $\sigma_b=\operatorname{sign}a_b$ have probabilities proportional to $\exp(\sum_{b<e}J_{be}\sigma_b\sigma_e)$, with $J_{be}=-(P_*^{-1})_{be}u_bu_e>0$, by expansion of the Gaussian density. Conditional on these magnitudes, the noise in $T_i$ is a centered Gaussian independent of the signs with strictly positive variance, because each $B_b$ is a function of $u_b$ only. Its conditional mean given the signs is $\sum_e L_e\sigma_e$, where
$$
 L_e=\tanh(u_e)\sum_b P_{ib}R_bB_ba_{be}>0.
$$
The conditional expectation $F(\sigma)$ of $\operatorname{sign}T_i$ is consequently a strictly increasing function of each sign.

For completeness, fix a coordinate $e$ and call the two other indices $u,v$ in the following sign comparison. The conditional odds for $\sigma_u=+1$ given $\sigma_e=+1$ equal
$$
 \exp(2J_{ue})\frac{\cosh(J_{uv}+J_{ve})}{\cosh(J_{uv}-J_{ve})}\ \ge1 .
$$
Given $\sigma_e=-1$ the odds are reciprocal by global sign reversal. Coupling the two conditional draws of $\sigma_u$ with the same uniform variable therefore gives the larger sign when $\sigma_e=+1$. Given both those signs, the conditional probability that $\sigma_v=+1$ is $[1+\exp(-2J_{uv}\sigma_u-2J_{ve}\sigma_e)]^{-1}$, increasing in both arguments. A second shared uniform variable couples $\sigma_v$ in the same order. Since $F$ increases strictly in $\sigma_e$ itself, the two conditional means of $F$ obey a strict inequality. The two signs of $\sigma_e$ each have marginal probability $1/2$. It follows that $\mathbb E[\sigma_e F(\sigma)\mid |a|]>0$. Multiplying by $\tanh |a_e|$ and integrating yields $\rho_{ei}(P_*,\alpha)>0$ for all nine pairs. Joint continuity and compactness as above give an open neighborhood of (8) valid for every $\alpha\in[0,1/3]$.

## Common features at step two

For a geometry in either neighborhood, multiply the second formula of (4) by its trained feature column and divide by $s$. Equations (4) and (7) give, up to vanishing normalized Euclidean error in the successive width and large-label limits,
$$
 z_{2,i}/s=U\sum_e R_e d_e\,\rho_{ei}(P,\alpha),\qquad
 z_{j,i}=W_j\tanh(A_jx_i).
$$
Indeed $\|W_0\tanh(A_2x_i)\|_{2,n}\le\|W_0\|_{\mathrm{op}}=O(1)$, where $\|u\|_{2,n}^2=n^{-1}\sum_k u_k^2$. A uniform bound in probability for the Gaussian operator norm follows by taking $1/4$-nets of both unit spheres of size at most $9^n$ each and applying the Gaussian tail bound for each bilinear form, of variance $1/n$. Every summand in the multiplier of $U$ is strictly positive almost surely. Its product with $U$ has no atom at zero and has the sign of $U$. The initialized rows have the Gaussian limiting empirical law specified above. Excluding a region of arbitrarily small mass near zero now shows that $v_{2,i}$ tends in normalized Euclidean norm to the common rowwise $\operatorname{sign} U$ and $\operatorname{sech}^2 z_{2,i}$ tends to zero. Pairing with (3) gives the coefficient in (1),
$$
 b_2=\mathbb E[g(Z)\operatorname{sign}U].
$$
This formula allows the correlation-induced difference between the two readout updates.

## Persistence on each prescribed finite horizon

For each fixed $S$ and $\eta>0$, bounded features and the readout update first give $\|w_j\|_\infty+\|r_j\|=O_{\eta,S}(\lambda)$ through $S$, for $\lambda\ge1$. The $W$ increments are sums of three rank-one terms of operator norm at most $\alpha|r_{j,b}|\|w_j\|_\infty$. Hence $\|W_j\|_{\rm op}=O_{\eta,S}(\lambda^2)$ on the high-probability initial operator-norm event. The full update of each first-layer projection is
$$
 \Delta(A_jx_i)_k=\sum_b P_{ib}\operatorname{sech}^2((A_jx_b)_k)
  \left[\alpha r_{j,b}W_j^\top(w_j\odot\operatorname{sech}^2 z_{j,b})\right]_k ,
$$
where $\odot$ denotes coordinatewise multiplication. Each bracket has normalized Euclidean norm $O_{\eta,S}(\lambda^4)$. The fraction of coordinates exceeding $\lambda^6$ in absolute value in any bracket over the entire horizon is consequently $O_{\eta,S}(\lambda^{-4})$. By (4)–(6) the fraction of coordinates with $|(A_2x_b)_k|\le2\lambda$ tends to zero for each $b$, since $(A_2x_b)_k/\lambda^2$ tends in empirical law to $\alpha^2 T_b$ with no atom at zero. Exclude the union of these exceptional sets across all three samples. On every remaining coordinate, as long as all three projection magnitudes exceed $\lambda$, each update has magnitude at most $4\lambda^6 e^{-2\lambda}\sum_b |P_{ib}|$. Their total through the prescribed horizon is $o(1)$. This closes the induction on the simultaneous three projection bounds. Thus every trained first-layer feature column stays within vanishing normalized Euclidean distance of its step-two value.

Suppose that $\|W_j-W_2\|_{\rm op}/s\to0$ and that $z_{j,i}/s$ stays within vanishing normalized Euclidean norm of the same nonzero rowwise function as $z_{2,i}/s$. This holds at $j=2$. Then all three last hidden features converge to $\operatorname{sign}U$ and their derivatives converge to zero in normalized norm, by the preceding small-mass argument. The rank-one update gives
$$
 \frac{\|W_{j+1}-W_j\|_{\rm op}}s
 \le \frac{\alpha}{s}\sum_b |r_{j,b}|\|w_j\|_\infty
                \|\operatorname{sech}^2 z_{j,b}\|_{2,n}\ \longrightarrow 0 .
$$
Together with first-layer feature stability and $\|W_2\|_{\rm op}/s=O_{\eta,S}(1)$, this proves both induction claims at $j+1$. Finally $w_j/\lambda$ is uniformly bounded over the finite horizon. Pairing the readout update with the common sign yields $b_{j+1}=b_j+\alpha\sum_i(l_i-b_j)=b_j+2\eta(1-b_j)$, which proves (1).

At each step in this limit the relative loss is $[1/2+3(1-b_j)^2]/(7/2)$, and the residual-direction readout Rayleigh quotient is $9(1-b_j)^2/[1/2+3(1-b_j)^2]$. These expressions prove (2) and the late-window assertions at all smaller fixed steps. This construction controls the readout Gram and actual outputs. It supplies no fixed finite label scale for which the residual stays positive for infinitely many steps.

## The step-size and label-scale product at the second update

Fix the three inputs with Gram (8) and $l=(1/2,1,3/2)^\top$. For any sequence of physical steps $0<\eta\le1/2$ and label scales $\lambda>0$, take width to infinity at each fixed pair $(\eta,\lambda)$ before taking the sequence limit. The last-hidden-feature Gram obeys
$$
 \begin{aligned}
  \eta\lambda\to\infty &\quad\Longrightarrow\quad
        K^v_2\longrightarrow\mathbf1\mathbf1^\top,\\
  \eta\lambda\to0 &\quad\Longrightarrow\quad
        \|K^v_2-K^v_0\|_{\rm op}=O((\eta\lambda)^2).
 \end{aligned}                                                       \tag{9}
$$
The implied constant depends only on the inputs and $l$. The same argument applies to any fixed geometry in either neighborhood above.

For the large-product limit, $\alpha=2\eta/3$ belongs to $(0,1/3]$ and $s=(\alpha\lambda)^2\to\infty$. From any subsequence extract one with $\alpha\to\alpha_*\in[0,1/3]$. In (5)–(6) use the same Gaussian draws $a,\xi$ at every term. Then $T_i(\alpha)\to T_i(\alpha_*)$ almost surely by continuity of $R=(I-\alpha K)l$. The limit has no atom at zero, including at $\alpha_*=0$. Hence $\tanh(a_i+sT_i(\alpha))\to\operatorname{sign}T_i(\alpha_*)$ almost surely. Applying bounded convergence in (7) gives overlaps tending to $\rho_{ei}(P_*,\alpha_*)>0$. Also $R_e\to R_e(\alpha_*)>0$. The term from $W_0$ in $z_{2,i}/s$ has normalized norm bounded by $\|W_0\|_{\rm op}/s$. Thus the scaled preactivation approaches the rowwise function $U\sum_e R_e(\alpha_*)d_e\rho_{ei}(P_*,\alpha_*)$, whose sign is $\operatorname{sign}U$ almost surely. Excluding an arbitrarily small fraction of rows near its zero set, as above, proves convergence of all three features to the common sign. Every subsequence admits such a further subsequence with the same limiting Gram, which yields the first conclusion.

For the small-product estimate one can use (4) directly at finite width, retaining the exact $R=(I-\alpha K_0^v)l$. Its coordinates are uniformly bounded since the entries of $K_0^v$ have magnitude at most one. On the high-probability event $\|W_0\|_{\rm op}\le C$, the normalized norm of each $H_{\cdot b}=W_0^\top(U\odot d_b)$ is at most $C\sum_e|l_e|$. Equation (4) then gives $\max_i\|(A_2-A_0)x_i\|_{2,n}\le C' s$ and $\|W_2-W_0\|_{\rm op}\le C' s$, uniformly in $\alpha,\lambda,n$ on that event. The rank-one terms of the latter bound use $\|Q_{\cdot b}\|_{2,n}\le1$. By the 1-Lipschitz tanh, the normalized displacement of each second-layer preactivation is at most
$$
 \|(W_2-W_0)\tanh(A_2x_i)\|_{2,n}
 +\|W_0[\tanh(A_2x_i)-\tanh(A_0x_i)]\|_{2,n}
 \le C''s .
$$
The same bound holds for each last hidden feature displacement. Pairing against bounded feature columns gives an $O(s)$ change in each Gram entry, hence in operator norm in dimension three. This passes to the width limit and proves (9).

In particular, at a fixed finite label scale the second-step Gram approaches its positive-definite initialization as $\eta\downarrow0$. The contrasting large-product limit permits the targets to grow while the step shrinks. Both conclusions concern step two. Long-time fitting at fixed labels requires control of subsequent steps.
