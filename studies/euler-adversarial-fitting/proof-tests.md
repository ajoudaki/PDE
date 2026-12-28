# Directional tests for fully trained Euler descent

Let $r=y-f$ on $m$ samples and put $h=2\eta/m$ for gradient descent on the unhalved mean squared error. The first hidden features are $q_i=\tanh(Ax_i)$, the last hidden features are $v_i=\tanh(Wq_i)$, and $f_i=w^\top v_i/n$ at width $n$. Both hidden layers have width $n$. The mobilities of $A,W,w$ are $n,1,n$, respectively. The entries of $A_0,W_0$ are independent centered Gaussians with variances $1,1/n$, and $w_0=0$. Write $K^v_{k,ib}=v_{k,i}^\top v_{k,b}/n$ for the last-hidden-feature Gram after $k$ Euler updates, with the same symbol for its population limit. The tests below concern the original simultaneous Euler updates.

## Loss of the readout Gram in the current residual direction

Take two orthogonal unit inputs $x_i=e_i\in\mathbb R^2$ and labels $y=\lambda l$, where $l=(1+a,1-a)$, $0<a<1$. Let $G\sim N(0,1)$, $q=\mathbb E[\tanh^2 G]$, and let $Z_1,Z_2$ be independent $N(0,q)$ variables. Define

$$
 V_i=\tanh Z_i,\qquad d_i=1-V_i^2,\qquad
 p=\mathbb E[V_1^2],\qquad U=l_1V_1+l_2V_2.
$$

The initial population Gram is $pI_2$. For every fixed $0<h<1/p$, the large-label limit after the **second** Euler step is

$$
 K^v_2\longrightarrow \mathbf1\mathbf1^\top,\qquad
 f_2/\lambda\longrightarrow h(2-hp)\mathbb E|U|\,\mathbf1,
 \qquad \mathbf1=(1,1)^\top.                                      \tag{1}
$$

The width limit precedes $\lambda\to\infty$. In particular, choose the unique $h\in(0,1/p)$ solving $h(2-hp)\mathbb E|U|=1$. Existence follows because $h(2-hp)$ increases from $0$ to $1/p$ and $\mathbb E|U|>\mathbb E[U^2]/2=p(1+a^2)$ by $0<|U|<2$ almost surely. For this choice,

$$
 \frac{r_2}{\lambda}\to a(1,-1)^\top,\qquad
 \frac{\|r_2\|}{\|y\|}\to\frac{a}{\sqrt{1+a^2}},\qquad
 \frac{r_2^\top K^v_2 r_2}{r_2^\top K^v_0 r_2}\to0.               \tag{2}
$$

Thus the deterioration can be arbitrarily severe on these same two separated inputs, with the relative residual bounded away from zero. For $h$ sufficiently close to $1/p$ from below, (1) instead gives $y^\top r_2/\lambda^2\to 2[1+a^2-h(2-hp)\mathbb E|U|]<0$. Step one strictly contracts both residual coordinates in both examples. The statements with strict inequalities hold for finite sufficiently large label scales. These parameter sequences test target-independent estimates. A step threshold or a cumulative lower bound that depends on the fixed labels could still hold. The estimates below extend (2) to all three trained layers.

### Proof of the collapse with both hidden updates included

At the first step only $w$ moves, with $w_{1,j}=h\lambda U_j$, where $U_j=\sum_i l_i v_{0,ji}$. The normalized residual $r_1/\lambda$ converges to $(1-hp)l$. Consequently $w_2/\lambda=h(2-hp)U$ up to an error vanishing in normalized Euclidean norm, with $U$ here evaluated rowwise. Put $s=h^2\lambda^2(1-hp)>0$. For a column $k$ of $W_0$, let $Q_{ki}=\tanh(A_{0,ki})$, $b_{ki}=1-Q_{ki}^2$, $d_{ji}=1-v_{0,ji}^2$, and

$$
 H_{ki}=\sum_j W_{0,jk}U_jd_{ji}.
$$

The second simultaneous updates, with the population value for $r_1/\lambda$ inserted, are

$$
 A_{2,ki}=A_{0,ki}+s l_i b_{ki}H_{ki},\qquad
 W_{2,jk}=W_{0,jk}+\frac{s}{n}U_j\sum_b l_b d_{jb}Q_{kb}.       \tag{3}
$$

The replacement error tends to zero at fixed $s,h$ in $n^{-1/2}\|\cdot\|_F$ for $A_2$ and in operator norm for $W_2$. Indeed the coefficients $r_{1,i}/\lambda-(1-hp)l_i$ tend to zero, the empirical second moments of the $H_{ki}$ are bounded in probability as shown below, and the matrices in the second correction are outer products of bounded feature vectors divided by $n$.

The law of a typical pair $(Q_{k1},Q_{k2})$ is that of $Q_i=\tanh G_i$ for independent standard normals $G_i$. For each $i$, the limiting conditional distribution of $H_{ki}$ given this pair is Gaussian with mean and variance

$$
 M_i=l_i D Q_i+l_{3-i} B Q_{3-i},\qquad
 \sigma_i^2=\mathbb E[U^2 d_i^2]>0,\qquad
 D=\mathbb E[(V_i d_i)'],\qquad B=(\mathbb E d_i)^2.            \tag{4}
$$

The prime denotes differentiation in $Z_i$. To verify (4), condition on all $A_0$. Each row of $W_0Q$ is a centered bivariate Gaussian with covariance $Q^\top Q/n\to qI_2$. For a smooth bounded row function $g$ with bounded derivatives, Gaussian integration by parts gives

$$
 n\mathbb E[W_{0,jk}g\mid A_0]=\sum_b Q_{kb}\mathbb E[\partial_b g\mid A_0].
$$

A second integration by parts gives $n\mathbb E[W_{0,jk}W_{0,jk'}g\mid A_0]=\delta_{kk'}\mathbb E[g\mid A_0]+O(n^{-1})$, uniformly in $k,k'$ because the $Q_{kb}$ and derivatives are bounded. Apply these identities to $g=Ud_i$ and the products of two such functions. Conditional on $A_0$, the summands from different rows are independent and their fourth moments are $O(n^{-2})$. The finite-dimensional triangular-array central limit theorem therefore applies to any fixed number of columns. It gives (4), with independent Gaussian noises on distinct columns. For $b=i$, the limit of $\mathbb E[\partial_b(Ud_i)]$ is $l_iD$, and for $b\ne i$ it is $l_b B$. Gaussian integration by parts also gives $D=\mathbb E[Z_i V_i d_i]/q>0$.

Let $H_i=M_i+\sigma_i N$ for an independent standard normal $N$ (only one marginal at a time is needed). For every fixed $s$, exchangeability in $k$ and the just-proved two-column independence in the limit give

$$
 \frac1n\sum_k Q_{kb}\tanh(A_{2,ki})\ \longrightarrow\
 \rho_{bi}(s)=\mathbb E[Q_b\tanh(G_i+s l_i(1-Q_i^2)H_i)]
$$

in mean square for the approximate variables in (3), and in probability for the exact update. Indeed the variance of an average of bounded exchangeable terms is its one-column variance divided by $n$, plus $(1-1/n)$ times the two-column covariance. As $s\to\infty$, dominated convergence gives $\rho_{bi}(s)\to\mathbb E[Q_b\operatorname{sign}H_i]>0$ for *every* $i,b$. Given the other $Q$, the conditional mean of $\operatorname{sign}H_i$ is strictly increasing in $Q_b$, since each coefficient in $M_i$ is positive and the Gaussian noise is nondegenerate. Its covariance with the centered nonconstant $Q_b$ is positive, as is seen by taking two independent copies and multiplying their differences.

For input $i$, multiplying (3) by its trained first-layer column gives a preactivation equal to

$$
 (W_0\tanh A_{2,\cdot i})_j+s U_j\sum_b l_b d_{jb}\rho_{bi}(s)
$$

up to vanishing normalized Euclidean error at fixed $s$. The first term has normalized Euclidean norm at most $\|W_0\|_{\mathrm{op}}$, bounded in probability uniformly in $n,s$. For completeness, a $1/4$-net of the unit sphere has at most $9^n$ elements by the volume packing bound. Approximating both unit test vectors by net points bounds $\|W_0\|_{\mathrm{op}}$ by twice the maximum absolute net bilinear form. Each such form is $N(0,1/n)$, so a union bound gives a uniform Gaussian upper tail beyond an absolute constant. In the second term the multiplier of $sU_j$ converges in law, in the successive width and $s$ limits, to a strictly positive variable since $d_{jb}>0$. The initial row law converges empirically by conditional independence given $A_0$. As $U\ne0$ almost surely, the fraction of rows for which the absolute second term stays below any fixed bound tends to zero. The fraction with first term larger than $R$ in absolute value is bounded by $\|W_0\|_{\mathrm{op}}^2/R^2$. Taking $R\to\infty$ proves that both trained output features converge in empirical mean square to the same rowwise sign of $U_j$. This proves (1) by multiplying the two feature columns and by pairing each column with $w_2/n$. The bounds also hold with a width limit superior if population convergence at fixed $s$ is not presumed.

### The full tangent Gram at step two

The same construction gives $K^{\mathrm{tan}}_2\to\mathbf1\mathbf1^\top$. Here $K^{\mathrm{tan}}$ is the Gram of output derivatives weighted by their mobilities, so the continuous-time output velocity at the same parameters would be $2K^{\mathrm{tan}}r/m$. To see this, write $z_{2,i}=sUD_i+R_i$ rowwise as above, with $D_i=\sum_b l_b d_b\rho_{bi}(s)$ and $R_i=W_0\tanh A_{2,\cdot i}$. Below, averages and normalized Euclidean norms refer to the width limit at fixed $s$. All the estimates also apply in width limit superior in probability. For sufficiently large $s$, $D_i\ge c d_1$ for a fixed $c>0$, while $\|R_i\|_{2,n}\le\|W_0\|_{\rm op}=O(1)$, with $\|u\|_{2,n}^2=n^{-1}\sum_j u_j^2$. For any $0<\epsilon<1/4$, on $D_i\ge s^{-\epsilon}$,

$$
 U^2\operatorname{sech}^2(z_{2,i})\le
 C s^{-2+2\epsilon}(1+R_i^2).
$$

Indeed, substitute $U=(z_{2,i}-R_i)/(sD_i)$ and use boundedness of $z^2\operatorname{sech}^2 z$. The complementary fraction decays faster than any fixed power of $s^{-1}$, since $d_1=\operatorname{sech}^2 Z_1\ge e^{-2|Z_1|}$ and $Z_1$ has a fixed Gaussian law. Consequently, putting $d_{2,i}=\operatorname{sech}^2(z_{2,i})$,

$$
 \langle U^2 d_{2,i}\rangle=O_\epsilon(s^{-2+2\epsilon}),           \tag{5}
$$

where brackets average over neurons. The population width limit allows replacement of the empirical coefficients by their deterministic values before this large-$s$ bound. Equivalently, use their empirical versions in $D_i$ and the exact bounded operator norm in the preceding estimates.

The $W$-gradient Gram diagonal at $i$ is $\|w_2 d_{2,i}\|_{2,n}^2\|\tanh A_{2,\cdot i}\|_{2,n}^2$. Since $w_2=h(2-hp)\lambda U$, this is $O_\epsilon(s^{-1+2\epsilon})$. The $A$-gradient Gram diagonal is at most $\|W_2^\top(w_2d_{2,i})\|_{2,n}^2$ because the input norm is one and the first-layer derivative has absolute value at most one. The $W_0^\top$ part is bounded in norm by $\|W_0\|_{\rm op}\|w_2d_{2,i}\|_{2,n}$. In the rank-two part of $W_2^\top$ in (3), each scalar coefficient has absolute value at most $C s\lambda\langle U^2d_{2,i}\rangle=O_\epsilon(s^{-1/2+2\epsilon})$. The first-layer feature columns it multiplies have normalized norm at most one. Thus both hidden-layer Gram diagonals tend to zero. Their off-diagonals do so by Cauchy–Schwarz. Initially $w_0=0$ gives $K^{\mathrm{tan}}_0=K^v_0=pI_2$. In particular (2) holds with both Gram matrices replaced by their full tangent counterparts. This is a statement about the local derivative at the Euler state, together with the exact nonlinear two-step construction reaching it.

## A decrease for one fixed dataset at every sufficiently small step

Keep the two orthogonal unit inputs and now fix $y=(1,1)$. Let $c=(1,-1)$, $F(s)=c^\top K^v_2c$ evaluated along the straight hidden update (3), with $l=y$ and $s=h^2(1-hp)$. Thus $F(0)=c^\top K^v_0c$. Then $F(s)<F(0)$ for all sufficiently small $s>0$, hence at **every sufficiently small positive Euler step** for this one fixed dataset.

To compute the slope, for $t\in\{y,c\}$ write $U_t=t_1V_1+t_2V_2$ and set $H_{ki}^t=\sum_j W_{0,jk}(U_t)_j d_{ji}$. Put $b=1-\tanh^2 G$ and $Q=\tanh G$. The two hidden-layer contributions at zero are

$$
 \frac{F'(0)}{2}
 =2(q+\mathbb E b^2)\operatorname{Cov}(V_1^2,d_1^2)
  +2\left[D^2\mathbb E(b^2Q^2)-B^2 q\mathbb E b^2\right].        \tag{6}
$$

For the $W$-update, multiply the gradient of $n^{-1}\sum_j (U_c)_j^2/2$ by the rank-two correction in (3). Since the initial $Q$ Gram is $qI_2$, this gives $q\sum_i c_i y_i\mathbb E[U_c U_y d_i^2]=2q\operatorname{Cov}(V_1^2,d_1^2)$, using $U_c U_y=V_1^2-V_2^2$. For the $A$-update the corresponding product is the empirical sum of $c_i y_i b_{ki}^2 H_{ki}^c H_{ki}^y$, averaged in $k$ and summed in $i$. The conditional covariance of $H_i^c,H_i^y$ is $\mathbb E[U_cU_y d_i^2]$ by the two integration-by-parts identities above. Its weighted contribution is $2\mathbb E b^2\operatorname{Cov}(V_1^2,d_1^2)$. The conditional mean products in (4) give $2[D^2\mathbb E(b^2 Q^2)-B^2q\mathbb E b^2]$, since $c_i c_{3-i}=-1$ and $Q_1,Q_2$ are independent. Empirical averages of these products converge also in expectation because conditional independent row sums have bounded moments of every fixed order, by expanding centered moments and using $\mathbb E|W_{0,jk}|^t\le C_t n^{-t/2}$ for moment order $t$. Here the implied constant depends only on the order.

The first covariance in (6) is strictly negative because $d_1^2=(1-V_1^2)^2$ decreases strictly on the support of $V_1^2$. To see $D<B$, observe that $Z_1V_1$ increases strictly and $d_1$ decreases strictly as functions of $|Z_1|$. Thus $qD=\mathbb E[Z_1V_1 d_1]<\mathbb E[Z_1V_1]\mathbb E[d_1]=q B$ by Gaussian integration by parts. Finally $\mathbb E[b^2Q^2]<q\mathbb E[b^2]$ by the same opposite-monotonicity argument. Both terms in (6) are negative.

For the small-$s$ expansion under the width limit, the row function $(\tanh z_1-\tanh z_2)^2$ has globally bounded first and second derivatives. The first-layer displacement in (3) has normalized second and fourth moments $O(s^2)$ and $O(s^4)$ in expectation, by the row-sum bounds for $H$. Taylor's formula for the inner tanh therefore gives a normalized Euclidean $O(s^2)$ remainder in expected norm. Applying $W_0$ preserves this order by its bounded operator-norm moments and Cauchy–Schwarz, using the same row-sum bounds at higher orders. The $W$ correction in (3) has operator norm $O(s)$, so multiplying it by the $O(s)$ inner feature displacement also gives an $O(s^2)$ remainder. Taylor's formula for the bounded-Hessian outer row function now gives $F(s)=F(0)+sF'(0)+O(s^2)$ uniformly in width in expectation, after replacing the limiting first derivative by its finite-width value. The exact and approximate updates have vanishing difference at each fixed $s$ as in (3). On this symmetric dataset the residual lies along $(1,1)$, so (6) tests the universal order $K^v_2\succeq K^v_0$, including directions orthogonal to that residual.

## Coordinate growth and delayed sign changes

A fixed dataset contradicts coordinatewise monotone residual magnitudes for every $h>0$ already at the first Euler step. Take $x_1=e_1$, $x_2=(-e_1+e_2)/\sqrt{2}$. The initial Gram has equal diagonals $p>0$ and strictly negative off-diagonal $-k$. For a pair of centered Gaussian preactivations of negative correlation, the conditional mean of the second tanh given the first preactivation is odd and strictly decreasing. Its product with the first tanh has strictly negative mean. Apply this argument first to $Ax_1,Ax_2$, then to the resulting Gaussian second-layer pair. Strict positive definiteness at each layer follows since both initial projections have a joint density, and their distinct tanh transforms cannot be proportional almost surely. Thus $0<k<p$. With the two **positive** labels $y=(k/(2p),1)$, the exact first-step identity $r_1=y-hK^v_0y$ gives $(r_1)_1=y_1+hk/2>y_1$.

Late coordinate sign changes occur even with acute unit inputs and positive labels. Replace $x_2$ by its negative so that the off-diagonal is $k>0$. Fix $0<h<1/(p+k)$, write $u=1-h(p+k)$, $v=1-h(p-k)$, and fix any integer $S\ge1$. Choose $(u/v)^{S+1}<\delta<(u/v)^S$, and labels $y=\lambda(1+\delta,1-\delta)$. To first order in $\lambda$ the second residual at step $j$ is $\lambda(u^j-\delta v^j)$. In particular it is positive at $S$ and negative at $S+1$, and the strict conclusion persists in the original fully trained Euler system for all sufficiently small fixed $\lambda>0$.

For completeness, the expansion at any fixed horizon follows directly from the updates. On an event with bounded $\|W_0\|_{\rm op}$, induction in the finitely many steps gives $\|r_j\|+\|w_j\|_\infty=O_S(\lambda)$. The $W$ increment is a sum of $m$ outer products $h r_{j,i}(w_j d_{j,i})q_{j,i}^\top/n$ of operator norm $O_S(\lambda^2)$. The $A$ increment has normalized Frobenius norm $O_S(\lambda^2)$ since its backpropagated vector has normalized norm bounded by $\|W_j\|_{\rm op}\|w_j\|_{2,n}$. The 1-Lipschitz activations then keep the normalized feature displacements $O_S(\lambda^2)$. In the output increment the readout update gives $hK^v_0 r_j+O_S(\lambda^3)$, and pairing the changing features with $w_{j+1}$ gives $O_S(\lambda^3)$. Iteration gives $r_j=(I-hK^v_0)^j y+O_S(\lambda^3)$ uniformly up to this fixed horizon, with probability tending to one for a suitably fixed operator-norm bound. Taking width to infinity and choosing the label scale after $S$ preserves the strict signs. This exhibits a crossing at any prescribed finite step by changing the labels. It gives neither an infinite sequence of crossings for one fixed dataset nor a positive limiting loss.

## A positive-residual plateau on any prescribed finite horizon

Keep the positive unequal labels and orthogonal inputs of (1). Fix $0<h<\min(1,1/p)$ and any finite integer $S\ge2$. In the successive width and large-label limits, simultaneously for $2\le j\le S$,

$$
 K^v_j\longrightarrow\mathbf1\mathbf1^\top,\qquad
 \frac{f_j}{\lambda}\longrightarrow b_j\mathbf1,\qquad
 b_2=h(2-hp)\mathbb E|U|,\qquad
 b_j=1+(1-2h)^{j-2}(b_2-1).                                   \tag{7}
$$

At $h=1/2$, every step $j\ge3$ in this finite window has limiting relative residual $a/\sqrt{1+a^2}$ and limiting residual-direction readout Rayleigh quotient zero. At any other fixed $0<h<1$, first choosing a sufficiently late finite start index makes $|b_j-1|$ uniformly small for the rest of the window. Indeed the limiting relative residual squared is $[(1-b_j)^2+a^2]/(1+a^2)$ and the limiting readout Rayleigh quotient is $2(1-b_j)^2/[(1-b_j)^2+a^2]$. Then choosing a sufficiently large finite $\lambda$ makes every index through the prescribed end obey the corresponding estimates to any specified positive tolerance. The inputs, their initial Gram, and $a$ stay fixed. The same reasoning works for a sequence of steps tending to zero with arbitrarily long physical times $hS$ if the labels are chosen after each horizon. The explicit order of limits leaves the fixed-label asymptotic fitting question open.

To prove (7), take $\lambda\ge1$ and first bound the updates on a fixed finite horizon, with constants depending on $h,S$. Bounded activations give $\max_i|f_{j,i}|\le\|w_j\|_\infty$, hence the readout update gives $\|w_j\|_\infty+\|r_j\|=O_S(\lambda)$ by induction. Each rank-one correction to $W_j$ has operator norm at most $h|r_{j,i}|\|w_j\|_\infty$. Thus $\|W_j\|_{\mathrm{op}}=O_S(\lambda^2)$ on the high-probability event of a fixed initial operator-norm bound. At the orthogonal unit inputs the $i$th column of the $A$ increment is
$$
 \operatorname{sech}^2(A_{j,\cdot i})\odot
 [h r_{j,i}W_j^\top(w_j\odot\operatorname{sech}^2 z_{j,i})],
 \qquad z_{j,i}=W_j\tanh A_{j,\cdot i},
$$
where $\odot$ denotes coordinatewise multiplication. The normalized Euclidean norm of the bracket is $O_S(\lambda^4)$. Hence the fraction of its coordinates exceeding $\lambda^6$ in magnitude at any step through $S$ is $O_S(\lambda^{-4})$, by summing the squared-norm estimate over the finite horizon and the two columns.

By (3)–(4), the width-limit law of $A_{2,ki}/\lambda^2$ tends as $\lambda\to\infty$ to $h^2(1-hp)l_i(1-Q_i^2)H_i$, which has no atom at zero. Thus the fraction of $k$ with $|A_{2,ki}|\le2\lambda$ tends to zero in the successive limits. On all remaining coordinates that also satisfy the preceding bracket bounds, each update of $A_{j,ki}$ has size at most $4\lambda^6 e^{-2\lambda}$ as long as $|A_{j,ki}|\ge\lambda$. The sum of these bounds through fixed $S$ is less than $\lambda$ for large $\lambda$. Induction keeps those coordinates within $o(1)$ of $A_{2,ki}$ throughout. Boundedness of tanh then yields $\|\tanh A_{j,\cdot i}-\tanh A_{2,\cdot i}\|_{2,n}\to0$ simultaneously.

At step two, (3) gives $z_{2,i}/\lambda^2$ equal, up to vanishing normalized Euclidean error, to the rowwise function $h^2(1-hp)U\sum_b l_b d_b\rho_{bi}(\infty)$, where $\rho_{bi}(\infty)=\mathbb E[Q_b\operatorname{sign}H_i]>0$. This function has the sign of $U$ and has no atom at zero. Suppose at a step $j\ge2$ the scaled $z_{j,i}$ is within vanishing normalized norm of the same function and $\|W_j-W_2\|_{\mathrm{op}}/\lambda^2\to0$. Then $v_{j,i}\to\operatorname{sign}U$ and $\operatorname{sech}^2 z_{j,i}\to0$ in normalized Euclidean norm: exclude arbitrarily small mass near zero of the limiting function and use the norm bound on the approximation error. The rank-one terms in the $W$ update obey
$$
 \frac{\|W_{j+1}-W_j\|_{\mathrm{op}}}{\lambda^2}
 \le \frac h{\lambda^2}\sum_i |r_{j,i}|\,
      \|w_j\|_\infty\,\|\operatorname{sech}^2 z_{j,i}\|_{2,n}
 \longrightarrow0 .
$$
It follows that $\|W_{j+1}-W_2\|_{\mathrm{op}}/\lambda^2\to0$. Multiplying by the bounded trained feature column and using its proximity to $\tanh A_{2,\cdot i}$ proves the preactivation induction for $j+1$ because $\|W_2\|_{\mathrm{op}}/\lambda^2=O_S(1)$. Thus both last hidden features remain close to the common sign at all steps in this finite window.

Finally, pair the readout update with this common sign. Since $w_j/\lambda$ is bounded, its normalized inner product with either last hidden feature equals its inner product with the sign up to $o(1)$. The readout increment contributes $h\sum_i(l_i-b_j)=2h(1-b_j)$ to this scalar in the limit. Formula (1) supplies its initial value $b_2$, giving (7).

## A fixed-data fitting certificate for sufficiently small labels

Fix the input vectors and suppose the population initialization feature Gram has smallest eigenvalue $\kappa>0$. There is a radius $\delta>0$ depending on the inputs such that every $\|y\|\le\delta$ fits geometrically in the original fully trained population Euler recursion, uniformly for $0<h\le1/m$ with $h=2\eta/m$. Here the width estimates give the result directly. With probability tending to one, $\|W_0\|_{\rm op}$ is bounded by an absolute constant, $\lambda_{\min}(K^v_0)\ge\kappa/2$, and $\lambda_{\max}(K^v_0)\le m$ since every entrywise feature has magnitude at most one. Convergence of the initial Gram follows from the independent Gaussian first-layer rows and then conditionally independent second-layer rows with convergent finite-dimensional Gaussian covariance.

Put $L_k=h\sum_{j<k}\|r_j\|$. Constants $C$ below depend only on the fixed inputs, their number, and the initial operator-norm bound. For any $k$ with $L_{k+1}\le B\le1$, the readout update gives $\|w_j\|_\infty\le\sqrt m L_j$ up to $k+1$. The rank-one $W$ terms give $\|\Delta W_j\|_{\rm op}\le C h\|r_j\|L_j$. Summation yields $\|W_j-W_0\|_{\rm op}\le C L_j^2$, hence $\|W_j\|_{\rm op}\le C$. The $A$ update is a sum of $m$ outer products with backpropagated normalized Euclidean norm at most $\|W_j\|_{\rm op}\|w_j\|_\infty$. Consequently $\|\Delta A_j\|_F/\sqrt n\le C h\|r_j\|L_j$. The 1-Lipschitz activations and bounded input norms then give
$$
 \max_i\|v_{j+1,i}-v_{j,i}\|_{2,n}\le C h\|r_j\|L_j,\qquad
 \|K^v_j-K^v_0\|_{\rm op}\le C L_j^2 .
$$
Indeed the preactivation displacement equals $\Delta W_j q_{j+1,i}+W_j(q_{j+1,i}-q_{j,i})$, and summing the feature-displacement bound and pairing against bounded feature columns gives the Gram estimate. The output increment at sample $i$ is exactly $h(K^v_jr_j)_i+w_{j+1}^\top(v_{j+1,i}-v_{j,i})/n$, so at $k$,
$$
 \|r_{k+1}-(I-hK^v_0)r_k\|\le C h B^2\|r_k\|.
$$
Choose $B\le1$ with $CB^2\le\kappa/4$ and assume $\|y\|\le\kappa B/4$. If $\|r_j\|\le(1-h\kappa/4)^j\|y\|$ through $k$, then $L_{k+1}\le4\|y\|/\kappa\le B$. The inequality just proved, together with $\|I-hK^v_0\|_{\rm op}\le1-h\kappa/2$, establishes the same decay at $k+1$. It holds at zero by initialization. This induction gives an all-horizon estimate on a single high-probability initialization event at finite width and gives the same bound at each population step upon taking width to infinity. The large-label plateau and this local certificate concern different sizes of the target on the same fully trained dynamics.
