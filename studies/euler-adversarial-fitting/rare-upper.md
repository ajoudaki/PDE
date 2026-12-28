# Sharp-order upper bound for the second-step feature Gram

Use the three-input Gram $P$ with unit diagonal and off-diagonal entries $P_{12}=0.04$, $P_{13}=0.06$, $P_{23}=0.08$. The labels are $y=\lambda l$ with $l=(1/2,1,3/2)^\top$. At width $n$ the network is $f_i=w^\top\tanh(W\tanh(Ax_i))/n$, with independent initial Gaussian entries of variances $1,1/n$ in $A,W$, and $w_0=0$. Simultaneous Euler descent on the unhalved mean squared error uses mobilities $n,1,n$ on $A,W,w$. For physical step $0<\eta\le1/2$, set $\alpha=2\eta/3$ and $s=(\alpha\lambda)^2$. Let $K_2^v$ be the population Gram of the last hidden features after two steps. There exist $s_0,C>0$ independent of $\eta,\lambda$ such that
$$
 \|K_2^v-\mathbf1\mathbf1^\top\|_{\rm op}\le C/s\qquad(s\ge s_0),\qquad \mathbf1=(1,1,1)^\top .             \tag{1}
$$
In particular every unit contrast $c$ with $c^\top\mathbf1=0$ has $c^\top K_2^v c\le C/s$. Width tends to infinity at each fixed pair $(\eta,\lambda)$. The constants may depend on the fixed geometry and $l$. The same proof applies wherever the positive-overlap hypotheses below hold. A matching transverse lower bound, when established, makes the order $1/s$ sharp.

## Trained signal and the conditional Gaussian remainder

Use $Q\in\mathbb R^{n\times3}$ for the initial first hidden features with columns $\tanh(A_0x_i)$, $Z=W_0Q$, $V=\tanh Z$ entrywise, and $U=Vl$. For $z\in\mathbb R^3$, use the scalar row function $u(z)=\sum_b l_b\tanh z_b$, with $U_k=u(Z_{k,\cdot})$. Put $d_b(z)=\operatorname{sech}^2 z_b$, $D_{kb}=U_k d_b(Z_{k,\cdot})$, $H=W_0^\top D$, and $R=(I-\alpha V^\top V/n)l$. Let $T_i=\tanh(A_2x_i)$ be the trained first hidden column. The second-step update gives the exact finite-width preactivation
$$
 (W_2 T_i)_k=(W_0 T_i)_k+s U_k B_i(Z_{k,\cdot}),\qquad
 B_i(z)=\sum_b R_b d_b(z)\,\frac{Q_{\cdot b}^\top T_i}{n}.         \tag{2}
$$
In particular $T_i$ is measurable given $(A_0,Z,H)$: writing $a_{ki}=(A_0x_i)_k$, its $k$th entry is the tanh of $a_{ki}+s\sum_b P_{ib}R_b(1-Q_{kb}^2)H_{kb}$.

For the present geometry, the three $R_b$ and nine $Q_{\cdot b}^\top T_i/n$ are bounded below by a single positive constant with probability tending to one in width, at each fixed $\alpha\in(0,1/3]$ and sufficiently large $s$. Both the lower constant and the threshold $s_0$ can be chosen independent of $\alpha$. In detail, the width limit of the overlap has the form $\mathbb E[\tanh a_b\,\tanh(a_i+s\,t_i(\alpha))]$, where the law of $a$ is fixed Gaussian and $t_i(\alpha)$ is continuous in $\alpha$ almost surely under one coupling. Every $t_i(\alpha)$ has no atom at zero and all $\mathbb E[\tanh a_b\,\operatorname{sign}t_i(\alpha)]$ are strictly positive, including at $\alpha=0$. Compactness of $[0,1/3]$ and bounded convergence along convergent subsequences give the uniform lower bound. The exact conditional drift and verification at the numerical Gram are in [the three-point proof, equations (4)–(9)](three-plateau.md). This is the model-specific positivity input for (1).

Conditional on $A_0$ the rows of $Z$ are independent $N(0,Q^\top Q/n)$. Write $\Pi_Q$ and $\Pi_D$ for the orthogonal projections onto the column spans of $Q$ and $D$. Conditioning successively on $Z$ and $H$, the old Gaussian matrix has the conditional representation
$$
 W_0
 = Z(Q^\top Q)^{-1}Q^\top
 + D(D^\top D)^{-1}H^\top(I-\Pi_Q)
 + (I-\Pi_D)\widetilde W(I-\Pi_Q),                               \tag{3}
$$
on the full-column-rank event, where $\widetilde W$ is an independent matrix with entries $N(0,1/n)$. Indeed $W_0\Pi_Q$ is fixed by $Z$ and its Gaussian complement $W_0(I-\Pi_Q)$ retains its independent projected law. Given $Z$, $D$ is fixed. The observation $H$ determines $\Pi_D W_0(I-\Pi_Q)$, and the complementary Gaussian row projection is independent of this observation. This gives (3).

With probability tending to one, the smallest eigenvalues of $Q^\top Q/n,D^\top D/n$ are bounded below by positive constants. The first limiting covariance is positive definite since the input Gaussian has full support and the separate tanh transforms are linearly independent. In the second matrix the limit is $\mathbb E[u(Z)^2 d(Z)d(Z)^\top]$, with a nondegenerate Gaussian three-vector $Z$ and $d=(d_1,d_2,d_3)^\top$. The function $u(Z)$ has no atom at zero, since it is strictly increasing in its first coordinate conditional on the other two. A linear combination of the $d_b$ that vanishes on the full support must have zero coefficients, by varying each coordinate separately. These Gram convergences follow by averaging independent first-layer rows and then conditionally independent second-layer rows. Also $\|H\|_{\rm op}/\sqrt n$ is bounded with probability tending to one since $\|H\|_{\rm op}\le\|W_0\|_{\rm op}\|D\|_{\rm op}$, the entries of $D$ are bounded, and the initial Gaussian operator norm is bounded with probability tending to one.

Use the joint event comprising those bounds and the overlap and $R$ bounds above. This event is measurable given $(A_0,Z,H)$. On it, the conditional mean of $(W_0 T_i)_k$ has magnitude at most $C(1+\|Z_{k,\cdot}\|_\infty)$, uniformly in $\alpha,s$. Indeed the coefficients $(Q^\top Q)^{-1}Q^\top T_i$ and $(D^\top D)^{-1}H^\top(I-\Pi_Q)T_i$ from (3) are bounded because $\|T_i\|\le\sqrt n$, and $D$ has bounded entries. The conditional centered Gaussian term has variance
$$
 (1-(\Pi_D)_{kk})\,\|(I-\Pi_Q)T_i\|^2/n\le1.
$$
No independence across rows of this remainder is needed. Equation (2) also gives $B_i(z)\ge c\exp(-2\|z\|_\infty)$ since every coefficient is positive and $\operatorname{sech}^2 t\ge e^{-2|t|}$.

## Integration over the small-margin region

Let $G\sim N(0,1)$ represent a single standardized conditional remainder from (3). On the shell $j\le\|z\|_\infty<j+1$, $j=0,1,\ldots$, bound that old term in absolute value by $M_j=C(2+j)+|G|$ and put $L_j=c e^{-2(j+1)}$. On the joint event, writing $v_{2,ki}=\tanh((W_2T_i)_k)$ and $z=Z_{k,\cdot}$ gives the conditional bound
$$
 |v_{2,ki}-\operatorname{sign}u(z)|
 \le 2\,{\bf1}_{\{|u(z)|\le2M_j/(sL_j)\}}+
           2 e^{-sL_j|u(z)|}.                                   \tag{4}
$$
Away from the indicated strip the trained preactivation has the sign of $u(z)$ and absolute value at least $sL_j|u(z)|/2$. The inequality then follows from $1-\tanh t\le2e^{-2t}$ for $t\ge0$. For the conditional expectation, $G$ in (4) can be integrated with an independent standard Gaussian law even though the actual conditional mean and variance depend on all the conditioned variables.

On the event that $Q^\top Q/n$ has a fixed eigenvalue lower bound it also has a fixed upper bound by boundedness of $Q$. Thus each initial row $z$, conditional on $A_0$, has a density at most $C_1 e^{-c_1 j^2}$ on shell $j$. After bounding (4), one may drop the other event restrictions since its right-hand side is nonnegative and depends only on $z$ and an independent $G$. For fixed $z_2,z_3$ make the change of variable $u=l_1\tanh z_1+l_2\tanh z_2+l_3\tanh z_3$. Throughout the shell its derivative in $z_1$ is at least $l_1e^{-2(j+1)}$. Extending the resulting nonnegative $u$ integral to the whole line gives
$$
 \int_{\mathbb R}\left[2{\bf1}_{\{|u|\le2M_j/(sL_j)\}}+
                         2 e^{-sL_j|u|}\right]du
 =\frac{8M_j+4}{sL_j}.
$$
The area for $z_2,z_3$ is at most $4(j+1)^2$. Including the Jacobian bound, the shell contributes at most
$$
 \frac C s (j+1)^2(1+\mathbb E M_j)\exp\!\left(4(j+1)-c_1j^2\right)
$$
to the expected absolute feature error. Summation is finite and independent of $s,\alpha$. The omitted joint event has vanishing complementary probability in the width limit at each fixed $(s,\alpha)$, and the feature error is bounded by two. Thus in the width limit the expected empirical average of $|v_{2,ki}-\operatorname{sign}U_k|$ is at most $C/s$ for each $i$.

Finally $|1-v_{2,ki}v_{2,kb}|\le|v_{2,ki}-\operatorname{sign}U_k|+|v_{2,kb}-\operatorname{sign}U_k|$ almost surely. This gives the entrywise $C/s$ estimate for the deterministic population Gram. Dimension three gives (1). The argument also bounds the width limit superior of the expected entry errors if one works directly with finite widths.
