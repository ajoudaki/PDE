# Output Jacobian at separated predictions

Use the exact [network and raw metric](bounds.md) with $s=1$. Write $v_i=x_i/\sqrt2$, let $\phi=\tanh$, and write $Q_i=\phi(Uv_i)$, $Z_i=BQ_i$, $P_i=\phi(Z_i)$, $f_i=\mathbb E_2[AP_i]$. At finite width the expectations are the normalized neuron averages and $A=a$. At population width the layers have their own probability spaces and $B:L^2(\Omega_1)\to L^2(\Omega_2)$ is the actual bounded weight operator. Let $J$ be the Jacobian of the three predictions in the raw metric. Finite-dimensional differentiation or the [population scalar prediction derivative](../../docs/12-three-sample-learning.qmd#thm-docs-special-data-limits-l4214) gives the three blocks used below.

**Theorem.** Whenever $f_1,f_2>0$, $f_3<0$ and $|f_1|,|f_2|,|f_3|$ are distinct, $JJ^*$ is positive definite. Quantitatively, given $M<\infty,\delta>0$, it has a strictly positive lower eigenvalue bound depending only on $M,\delta$ and the three given inputs if

$$
\|B\|_{\rm op},\ \|A\|_{L^2(\Omega_2)}\le M,
\qquad f_1,f_2,-f_3\ge\delta,\qquad
\big||f_i|-|f_j|\big|\ge\delta\ (i\ne j).
$$

At finite width the readout norm is $\|a\|_2/\sqrt n$. The statement is uniform in width and in the size of the first-layer weights. The first-layer feature columns can be linearly dependent.

For example, at MSE at most $b<1/6$ the margins hold with $\delta=\min(3-\sqrt{3b},1-\sqrt{6b})>0$. This follows from the distance $1/\sqrt2$ of $y$ to the nearest equal-magnitude plane or directly by Cauchy–Schwarz. Thus a bounded sequence of states inside this sublevel cannot have both a positive limiting loss and vanishing raw gradient. The theorem gives no bound on the time of entry from initialization or on the subsequent parameter norms.

## Passing near-null Jacobian directions to row laws

Suppose for contradiction that there is a sequence satisfying the bounds with unit vectors $u^{(n)}\in\mathbb R^3$ and $\|J^*u^{(n)}\|\to0$. Here $n$ indexes the sequence, whose widths and probability spaces may vary. Pass to a subsequence with $u^{(n)}\to u$. The covectors may be replaced by $u$ because their Jacobian row norms are uniformly bounded: the top row block has norm at most one, the middle at most $M$, and the bottom at most $\|v_i\|M^2$. Write $d_i=\operatorname{sech}^2 Z_i$. The three limits say

$$
\begin{aligned}
\left\|\sum_i u_i P_i\right\|_{L^2(\Omega_2)}&\to0,\\
\left\|\sum_i (A u_i d_i)\otimes Q_i\right\|_{\rm HS}&\to0,\\
\left\|\sum_i v_i\,\phi'(U v_i)\,B^*(A u_i d_i)\right\|_{L^2(\Omega_1;\mathbb R^2)}&\to0 .
\end{aligned} \tag{1}
$$

The row laws of $Q=(Q_1,Q_2,Q_3)$ and $(A,Z_1,Z_2,Z_3)$ have weakly convergent subsequences, by boundedness of $Q$ and uniform second moments of the upper variables in fixed Euclidean dimensions. Denote the limits by $\mu,\nu$. Let $G_{ij}=\mathbb E_\mu[Q_i Q_j]$ be the limiting bottom Gram, and write $a,z$ for the coordinates on the upper limiting row law. The predictions converge to $f_i^*=\mathbb E_\nu[a\phi(z_i)]$ by uniform integrability of $|A|$. The margins pass to the limit.

The first line of (1) gives $u\cdot\phi(z)=0$ almost surely, and hence $u\cdot f^*=0$. The squared second line is the expectation of the quadratic form of the current bottom Gram on the vector $(A u_i d_i)_i$. Replacing that Gram by $G$ costs $o(1)$ by the second-moment bound on $A$. Consequently the $L^2$ distance of this vector to $\ker G$ tends to zero (use the least strictly positive eigenvalue of this fixed matrix when its rank is positive). In particular

$$
(a u_i\operatorname{sech}^2 z_i)_i\in\ker G\qquad \nu\text{-almost surely}. \tag{2}
$$

One may pass this last assertion to the weak limit by truncating the continuous nonnegative squared distance at one. Also, any $c\in\ker G$ satisfies $\|\sum_i c_i Q_i\|_2\to0$ on the sequence. Applying $B$ with $\|B\|_{\rm op}\le M$ gives $c\cdot z=0$ under $\nu$. In particular if $G_{ii}=0$, then $f_i^*=0$, contrary to the margins.

We use the following elementary zero count. A nonzero sum of $N$ exponentials with distinct real frequencies has at most $N-1$ real zeros counting multiplicity. Divide by the exponential of smallest frequency and differentiate. The derivative has at most $N-1$ terms, and Rolle's theorem, including the multiplicities at repeated zeros, proves the claim by induction.

## One or two active components of the covector

A single nonzero $u_i$ forces $P_i=0$ in the limit by (1), contradicting $f_i^*\ne0$. For support $\{i,j\}$ choose an upper row in the full-measure set (2) with $a\ne0$; such rows have positive mass. Its two nonzero coefficients imply that $Q_j=d Q_i$ under $\mu$ for a constant $d\ne0$. Thus $z_j=d z_i$ under $\nu$. We have $|d|\ne1$ since $|d|=1$ would give $|f_i^*|=|f_j^*|$.

Put $F(t)=u_i\tanh t+u_j\tanh(dt)$. The top equation gives $F(z_i)=0$, and (2) gives $F'(z_i)=0$ whenever $a\ne0$. There must be such a row with $z_i\ne0$, since $f_i^*\ne0$. The function $F$ is nonzero by its first and third Taylor coefficients and $d^2\ne1$. Multiplying by $\cosh(t)\cosh(dt)$ gives an odd sum of at most four real exponentials, with a zero at zero and double zeros at $\pm|z_i|$. This contradicts the zero count.

## Full support and the bottom feature rank

All $u_i$ are now nonzero. Rank zero of $G$ has already been excluded. At rank three, (2) forces $a=0$ almost surely. It remains to exclude ranks one and two.

**Rank one.** Write $Q_i=p_i Q_1$ under $\mu$, with $p_1=1$; thus $z_i=p_i z_1$ under $\nu$. Nonzero and distinct output magnitudes force all $p_i$ to be nonzero with distinct $|p_i|$. For $F(t)=\sum_i u_i\tanh(p_i t)$ the two conditions again give $F(z_1)=0$ and $a F'(z_1)=0$. The coefficients of $t,t^3,t^5$ show $F$ is nonzero: otherwise $(u_i p_i)_i$ is in the kernel of the Vandermonde matrix with nodes $p_i^2$. Multiplication by $\prod_i\cosh(p_i t)$ gives an odd sum of at most eight exponentials. It has a zero at zero, so it has at most one positive double root, since two would entail at least nine zeros including their negatives. It follows that all rows with $a\ne0$ and $z_1\ne0$ are given by $z_1=\pm t_*$ for the same $t_*>0$. Hence $f^*$ is proportional to $(\tanh(p_i t_*))_i$.

Under $\mu$ a set of positive probability has $Q_1\ne0$ and $Q_i=p_iQ_1$ for every $i$. Thus, up to simultaneous reversal, the signs of $f^*$ occur with positive limiting probability on the bottom layer. For every member of the sequence the relation $v_3=(3v_1+4v_2)/5$ excludes both open orthants $(+,+,-)$ and $(-,-,+)$ for $Q$. Their probabilities remain zero in any weak limit. This contradicts the required signs of $f^*$.

**Rank two.** Let $c$ span $\ker G$. On rows with $a\ne0$, (2) gives

$$
u_i\operatorname{sech}^2 z_i=\tau c_i\quad (i=1,2,3).
$$

All $c_i$ are nonzero. Choose its orientation so that $\rho_i=c_i/u_i>0$ for every $i$ and $\tau>0$. The signs of $c$ cannot agree with the prescribed output signs up to reversal, since they agree with $u$ up to reversal and $u\cdot f^*=0$. For $q\in[-1,1]^3$ put

$$
g(q)=\sum_i c_i(1-q_i^2)v_i.
$$

If $g(q)=0$, the coefficient triple belongs to $\operatorname{span}(3,4,-5)$. The signs of $c$ rule out nonzero multiples of that vector, so $q$ must be a corner of the cube.

On each member of the sequence define $W=A u_1 d_1/c_1$. The middle-block conclusion before (2) gives $\|A u_i d_i-c_iW\|_2\to0$ by projection onto the line spanned by $c$. The third line of (1) and boundedness of $B$ give $\|(B^*W)g(Q)\|_2\to0$. Consider the signed measures $\lambda_n(E)=\mathbb E_1[(B^*W)\mathbf1_{Q\in E}]$ on the compact cube. Their total variations are uniformly bounded since $\|B^*W\|_2$ is bounded. Along a weakly convergent subsequence the limit $\lambda$ satisfies $g\lambda=0$ by this last gradient estimate. It also satisfies $(c\cdot q)\lambda=0$ since $\|c\cdot Q\|_2\to0$. These continuous multipliers show that $\lambda$ is supported on the corners $\sigma$ satisfying $c\cdot\sigma=0$. Because all three $c_i$ are nonzero, at most one pair of opposite corners satisfies this equation. Let $S$ be its linear span, or the zero subspace if there is no such corner. Then $\int q\,d\lambda\in S$.

For each coordinate, $\mathbb E_2[WZ_i]=\mathbb E_1[(B^*W)Q_i]\to\int q_i\,d\lambda$. To pass the left side to the upper weak law, replace $W Z_i$ by $A u_i d_i Z_i/c_i$. Their mean difference tends to zero by the $L^2$ bounds on $Z_i$ and the preceding projection. The replacements are uniformly integrable because $z\operatorname{sech}^2z$ is bounded and $A$ has a uniform second moment. We obtain

$$
\int_{\{a\ne0\}} a\tau z\,d\nu\in S. \tag{3}
$$

It remains to use the top equation $u\cdot\tanh z=0$. For a given $\tau$, the three lengths $|u_i|\sqrt{1-\tau\rho_i}$ must have a signed sum of zero. When nonzero, these lengths determine their signs up to simultaneous reversal: with three positive lengths the largest is the sum of the other two, and with one zero the other two must be equal. Thus each $\tau$ determines at most one nonzero preactivation profile up to reversal. Put $X_i(t)=u_i^2(1-t\rho_i)$. The signed equality implies the polynomial equation

$$
(X_1(t)-X_2(t)-X_3(t))^2-4X_2(t)X_3(t)=0,\qquad t=\tau .
$$

If all $\rho_i$ coincide, every nonzero profile has equal coordinate magnitudes. Its signs are unique up to reversal by the signed sum condition. Thus all $|f_i^*|$ are equal. If exactly two $\rho_i$ coincide, recall also $c\cdot z=0$ from $c\in\ker G$. The gate and readout equations give $c\cdot\sinh(2z)=0$ as well, since $u_i=\tau c_i\cosh^2 z_i$. The function $\sinh(2x)/x$, continued by $2$ at zero, increases strictly with $|x|$. Grouping the two linear relations by the two distinct magnitudes of $z_i$ shows the sum of $c_i z_i$ within each group vanishes separately. The singleton coordinate is zero on every active row and so is its prediction.

It remains to consider three distinct $\rho_i$. The polynomial above is nonzero: if it vanished identically then the nonconstant linear polynomials $X_2,X_3$ would share a root by the even multiplicity of every root of a square, and the same point would be a root of $X_1$. The three $\rho_i$ would be equal. Thus there are at most two candidate values of $\tau$. In fact there is **at most one**. The two linear relations for $(c_i z_i)_i$, with multipliers one and $\sinh(2z_i)/z_i$, imply that these three products have alternating signs when ordered by $|z_i|$. This is the null vector of a two-by-three matrix with first row ones and second row strictly increasing. None of the products vanishes, since that would force all to vanish, which is impossible for distinct $\rho_i$. Their order is fixed by $\rho_i$, so the signs of $z_i$ are the same for all candidate profiles up to overall reversal. Choose that orientation and call the signs $\epsilon_i$.

For $0<t<\min_i 1/\rho_i$ set

$$
F(t)=\sum_i c_i\epsilon_i\operatorname{arcosh}((t\rho_i)^{-1/2}),\qquad
H(t)=\sum_i u_i\epsilon_i\sqrt{1-t\rho_i}.
$$

A candidate value $t=\tau$ must be a common root of both by the preactivation and readout relations. Differentiation gives $H'(t)=tF'(t)$ since $u_i\rho_i=c_i$. Between two distinct common roots $t_1,t_2$, integration by parts would give

$$
0=\int_{t_1}^{t_2}F'(t)\,dt
 =\left[H(t)/t\right]_{t_1}^{t_2}+\int_{t_1}^{t_2} H(t)/t^2\,dt.
$$

Thus $H$ would have a third root in the interior, or vanish there identically. But every root of $H$ satisfies the nonzero quadratic above. This excludes two distinct common roots.

Consequently all active rows lie on a single antipodal pair $\pm z_*$ in this case. Writing $m$ for the signed readout mass on the pair gives $f^*=m\tanh z_*$ and $m\ne0$. By (3), $m\tau z_*\in S$. Every vector in $S$ has equal absolute coordinate magnitudes, contradicting the distinct $|z_{*,i}|$.

In every case either a sign or a magnitude margin is violated. This proves the uniform bound by contradiction. Applying the bound with constants chosen for one state gives exact full row rank there. The proof uses both directions of the same middle operator, especially in (3). Neither a generic-position assumption on the hidden features nor a pointwise lower bound on a tanh derivative is used.

## Exact saddles and an escape direction

Every finite-width positive-loss stationary point with $f_1,f_2>0$, $f_3<0$ is a strict saddle when $n\ge4$. This includes tied magnitudes. The following proof also yields nearby points of smaller loss in the canonical population whenever the bottom space has a nonzero bounded vector orthogonal to the three bottom features.

At a stationary state put $r=f-y$. Readout stationarity implies $r\cdot f=0$. In particular $r$ is nonzero and cannot have the signs of $y$ or $-y$ in every position. The readout $A$ is nonzero. Choose a nonzero bounded bottom vector $g$ perpendicular to $Q_1,Q_2,Q_3$, and vary the middle operator by $t A\otimes g$. This changes none of the three preactivations at fixed $U$. It does change the first-layer gradient. By the third block of (1), now evaluated for the loss itself, the change is $t$ times

$$
\frac23\,g\sum_i r_i\,\mathbb E_2[A^2\operatorname{sech}^2 Z_i]\,
\phi'(U v_i)\,v_i . \tag{4}
$$

Each expectation is positive, and all bottom gates are positive at finite preactivations. The coefficient vector in this sum has the signs and zeros of $r$. It cannot be in the one-dimensional nullspace spanned by $y$ at any bottom row. Therefore (4) is nonzero. In the population a bounded $g$ exists, for instance by taking four linearly independent bounded functions on the nonatomic bottom space and solving three homogeneous linear equations. Arbitrarily close to the proposed stationary state there are thus states at exactly the same loss with a genuine descending first-layer direction. They admit arbitrarily small further perturbations which lower the loss.

At finite width the loss is smooth. Its pure second derivative along $A\otimes g$ is zero, and its mixed second derivative against the first-layer direction (4) is the squared raw norm of (4), strictly positive. The Hessian restricted to this plane has negative determinant. Actual Euler updates use middle directions spanned on the right by the current $Q_i$. Showing that the dynamics escape a saddle would require controlling excitation of its unstable directions; the existence of (4) does not provide that control.

There are finite stationary states at the nearest threshold even with bounded weights. For example, let each bottom row be $(w,w)$ for a fixed $w>0$, so $Q_1=Q_2=q\,1$ and $Q_3=q'\,1$ with $q'=\tanh(1.4w/\sqrt2)>q=\tanh(w/\sqrt2)>0$. Take three equal groups of upper neurons with preactivations $q b,q b,q' b$, where $b$ takes a distinct value on each group. Choose those three values so that the evaluation vectors of the functions

$$
b\longmapsto\tanh(qb),\qquad \tanh(q'b),\qquad b\operatorname{sech}^2(qb)
$$

are independent. Such points exist because the functions are linearly independent: sending $b\to+\infty$ in any linear relation gives that the first two coefficients sum to zero. Multiplication of the remaining relation by $e^{2qb}$ shows that the term linear in $b$ has zero coefficient, then that the first coefficient is zero. Solve the resulting three linear equations in the three readout values for
$\mathbb E[A\tanh(qb)]=3.5$, $\mathbb E[A\tanh(q'b)]=-5$, $\mathbb E[A b\operatorname{sech}^2(qb)]=0$. Set $D=A\operatorname{sech}^2(qb)$ and use

$$
B=b\otimes1+P_{D^\perp}B_0P_{1^\perp},
$$

where the $P$ are the indicated orthogonal projections. Then $B1=b$ and $B^*D=0$. Compared with the initialized middle matrix this is a bounded finite-rank change on any bounded-$\|B_0\|_{\rm op}$ event. The readout and middle gradients vanish because the first two samples have identical activations and opposite residuals, and the third residual is zero. The first gradient vanishes since $B^*D=0$. The prediction is $(3.5,3.5,-5)$ and the MSE is $1/6$. The construction gives a saddle on a sequence of widths divisible by three and in the population. None of these are asserted to be reachable from initialization.
