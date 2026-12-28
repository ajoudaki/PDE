# Scalar fitting for a symmetric Euler triple

Let $x_1,x_2,x_3$ be unit vectors at angles $120^\circ$, with $x_1+x_2+x_3=0$. Give each input the target $s>0$. Every permutation of the triple is realized by an orthogonal input transformation. The network is odd, so reversing the third input and its label gives the same loss on parameter space. In those coordinates $x'_3=x_1+x_2$ has label $-s$ while the summands each have label $s$. No linear predictor realizes those signs.

Write $\phi=\tanh$, let $n$ be the common hidden width, and set

$$
 u^a=Ax_a,\qquad H^a=\phi(u^a),\qquad z^a=WH^a,\qquad v^a=\phi(z^a),
 \qquad F_a=\langle w,v^a\rangle_n ,
$$

where activations act coordinatewise and $\langle b,c\rangle_n=b^\top c/n$. Write $\|\cdot\|_n$ for its norm. The scalar prediction is $f=(F_1+F_2+F_3)/3$ and the mean feature is $\bar v=(v^1+v^2+v^3)/3$.

## Scalar Euler estimate

For a deterministic finite network with $w_0=0$, train the scalar loss $(s-f)^2/2$ by simultaneous Euler descent with mobilities $n,1,n$ for $w,W,A$. Suppose two width-independent constants $B<\infty$ and $q>0$ satisfy $\|W_0\|_{\mathrm{op}}\le B$ and $\|\bar v_0\|_n^2\ge q$. For each $s>0$, there are $\eta_0>0$ and $L<\infty$, depending only on $B,q,s$, such that every $0<\eta\le\eta_0$ gives

$$
 f_k<s,\qquad \eta\sum_{k=0}^{\infty}(s-f_k)\le L,\qquad f_k\longrightarrow s .
$$

For every $\epsilon>0$ there is also $\eta_\epsilon\in(0,\eta_0]$ such that $0<s-f_k\le\epsilon$ whenever $0<\eta\le\eta_\epsilon$ and $k\eta\ge 2L/\epsilon+1$. These constants are uniform in width and in deterministic initializations satisfying the displayed conditions.

### Bounds in the cumulative step

Write $h_k=\eta(s-f_k)$ and $\tau_k=\sum_{j<k}h_j$. Initially consider an interval starting at zero on which the steps are nonnegative and the clock stays below a fixed $T$. An unindexed symbol denotes the old state of a single step of size $h$, and $\Delta$ denotes its increment. With $\odot$ denoting componentwise multiplication, differentiation gives

$$
\begin{aligned}
 p^a &= w\odot\phi'(z^a), & b^a&=W^\top p^a,\\
 G_W &=\frac1{3n}\sum_a p^a(H^a)^\top, &
 G_A&=\frac13\sum_a (b^a\odot\phi'(u^a))x_a^\top,\\
 \Delta w &= h\bar v, & \Delta W&=hG_W,\qquad \Delta A=hG_A .
\end{aligned}
$$

Let $C_T$ denote a finite constant depending only on $B,T$, enlarged when needed. We have $\|w\|_\infty\le\tau$, $\|G_W\|_{\mathrm{op}}\le\tau$, and $\|W\|_{\mathrm{op}}\le B+T^2$. The rank-one formula for $G_W$ uses $\|p^a\|_n\le\tau$ and $\|H^a\|_n\le1$. Consequently $\|b^a\|_n\le C_T$ and $\|G_A\|_F/\sqrt n\le C_T$. Each of the following increments has norm at most $C_T h$ in normalized Euclidean norm:

$$
 \Delta u^a,\quad \Delta H^a,\quad \Delta z^a,\quad \Delta v^a,\quad
 \Delta p^a,\quad \Delta b^a .
$$

Indeed $\|\Delta H^a\|_n\le\|\Delta u^a\|_n=\|\Delta A x_a\|_n$ since $|\phi'|\le1$. The product increment of $WH^a$ uses the operator norm bound and bounded coordinates of $H^a$. For $p^a$, use the coordinate bounds on $w,\Delta w$ and $|\phi''|\le2$. The product increment of $W^\top p^a$ gives the final bound. Applying the same product estimate to $f=\langle w,\bar v\rangle_n$ yields $|\Delta f|\le C_T h$.

### A lower bound on every interval

For any $\gamma>0$ and fixed $T$ there is a positive $\bar h$, depending only on $B,T,\gamma$, such that every sequence of these scalar ascent steps with $0\le h\le\bar h$, $\tau\le T$ satisfies

$$
 f_j-f_i\ \ge\ \sum_{k=i}^{j-1}h_k\|\bar v_k\|_n^2-\gamma
 \qquad(0\le i\le j).
 \tag{1}
$$

Expand a single step to first order in the middle preactivation:

$$
 \Delta f=h\|\bar v\|_n^2+h\|G_W\|_F^2+
 \frac13\sum_a\langle b^a,\Delta H^a\rangle_n+R,\qquad |R|\le C_T h^2 .
$$

The readout product remainder is bounded by $\|\Delta w\|_n\|\Delta\bar v\|_n$. The Taylor error of $\phi(z^a+\Delta z^a)$ paired with $w$ is bounded by $\|w\|_\infty\|\Delta z^a\|_n^2$. Expand $\Delta z^a=\Delta W H^a+W\Delta H^a+\Delta W\Delta H^a$. The last summand has norm at most $C_T h^2$. Pairing the first summand with $p^a$ and averaging yields $\langle G_W,\Delta W\rangle_F$.

Fix $0<\delta\le1$ and $M>0$. Partition the interval from $i$ to $j$ into successive blocks of clock length at most $\delta$, filling each greedily. If $\bar h\le\delta/2$, there are at most $1+2T/\delta$ blocks because each nonfinal block has length at least $\delta/2$. In each block starting at index $l$, freeze $b^a_l$. Retain a neuron row $d$ when $B_d=(\sum_a |b^a_{l,d}|^2)^{1/2}\le M$. The change of $b^a$ from its frozen value has normalized norm bounded by $C_T\delta$.

On the discarded rows the frozen pairing summed over the block telescopes to its pairing with $H^a_{\mathrm{end}}-H^a_l$. Its magnitude is at most $C_T/M$, because $|H^a_d|\le1$ and

$$
 n^{-1}\sum_{d:B_d>M} B_d\le (Mn)^{-1}\sum_d B_d^2\le C_T/M .
$$

Freezing the pairing costs at most $C_T\delta h$ per step by the bound on $\Delta H^a$. On retained rows expand $\Delta H^a=\phi'(u^a)\odot\Delta u^a+\mathrm{remainder}$. The remainder paired with the frozen coefficient is bounded by $M\|\Delta u^a\|_n^2\le C_T M h^2$. Restoring the current coefficient in the leading term costs another $C_T\delta h$. On these rows the average of the leading terms over the three examples equals $h\|P G_A\|_F^2/n$, where $P$ retains precisely the selected rows. This identity follows by substituting $\Delta u^a=hG_Ax_a$ and the definition of $G_A$. Hence the contribution is nonnegative regardless of the three signs at an individual neuron.

Dropping both nonnegative squared norms, the total error in (1) is bounded by

$$
 C_T\left(T\delta+\frac{1+2T/\delta}{M}+T(1+M)\bar h\right).
$$

Choose $\delta$ small, then $M$ large, then $\bar h$ small. This proves (1) on every interval, uniformly in width.

### Excluding an unbounded clock

Choose $d\in(0,1/4)$ so small that $\|\bar v_k\|_n^2\ge q/2$ whenever $\tau_k\le2d$ and the steps so far were nonnegative. This is possible by $\|\bar v_k-\bar v_0\|_n\le C_1\tau_k$. Put $c=qd/8>0$. Choose $L>2d+1$ satisfying

$$
 \frac{c^2}{2s+1}\log\frac{L}{2d}>s+1 .
$$

Take $T=L+1$. Choose $\gamma\le\min(c,1/2)$ in (1). Reduce $\eta_0\le1$ until $\eta_0(s+L)$ is below $d,1,\bar h$ and $\eta_0 C_T<1$.

Starting at $f_0=0$, suppose $f_k<s$ and $\tau_k<L$. Since $\|w_k\|_\infty\le\tau_k$, we have $f_k\ge-L$. Thus $0<h_k\le\eta(s+L)$ and $\tau_{k+1}\le T$. The estimate $|\Delta f|\le C_T h_k$ implies $f_{k+1}<s$. This induction allows a temporarily negative $f_k$. Continue until a putative first crossing of clock $L$, at index $N$. There is a first index $m\le N$ with $\tau_m\ge d$, and $\tau_m\le2d$. Equation (1) from zero to $m$ gives $f_m\ge qd/2-c\ge3c$. Applying it from $m$ to any $m\le k\le N$ yields $f_k\ge2c$.

Define $Q_k=\|w_k\|_n^2$. The readout update yields the identity and bound

$$
 Q_{k+1}-Q_k=2h_k f_k+h_k^2\|\bar v_k\|_n^2\le(2s+1)h_k .
$$

Therefore $Q_k\le(2s+1)\tau_k$. For $m\le k\le N$, Cauchy–Schwarz and $f_k\ge c$ give $\|\bar v_k\|_n^2\ge c^2/((2s+1)\tau_k)$. Since $1/t$ is decreasing on $(0,\infty)$, (1) gives

$$
 f_N\ge f_m-\gamma+\frac{c^2}{2s+1}\sum_{k=m}^{N-1}\frac{h_k}{\tau_k}
 \ge f_m-\gamma+\frac{c^2}{2s+1}\log\frac{\tau_N}{\tau_m}>s ,
$$

contradicting $f_N<s$. Consequently $\tau_k<L$ for all $k$. The nonnegative series $\sum_k\eta(s-f_k)$ is bounded by $L$, hence $f_k\to s$ at every fixed admissible $\eta$.

For the uniform physical-time assertion, reduce $\eta$ until (1) also holds with $\gamma\le\epsilon/2$, using the same $T,L$. The clock bound gives an index $m\le\lfloor2L/(\eta\epsilon)\rfloor$ with $s-f_m\le\epsilon/2$, since larger residuals at all these indices would make the clock exceed $L$. Applying (1) from $m$ to every later index gives $s-f_k\le\epsilon$.

## Gaussian initialization and transfer to the triple

With independent standard normal first-layer entries, the first preactivation triple has a Gaussian density on the plane $u_1+u_2+u_3=0$. Its feature covariance $\mathbb E[\phi(u)\phi(u)^\top]$ is positive definite. A linear combination of the three features which vanishes almost surely must vanish on the whole plane by continuity and full support. Evaluating at permutations of $(t,-t,0)$, $t>0$, forces its three coefficients to agree. At $(t,t,-2t)$ the sum is $2\tanh t-\tanh(2t)>0$, so the common coefficient is zero. Conditional on the first layer, the upper preactivation rows are independent Gaussian triples with covariance the empirical first feature Gram matrix. That matrix tends to its positive definite limit by the law of large numbers. The Gaussian expectation of the bounded continuous function $(\sum_a\tanh z_a/3)^2$ converges to a strictly positive number $q_*$, since the limiting Gaussian law gives positive probability to the positive orthant. Conditional concentration of the bounded upper feature average gives $\|\bar v_0\|_n^2\to q_*$ in probability. Thus one can take $q=q_*/2$. For independent $N(0,1/n)$ entries of $W_0$, a sufficiently large fixed $B$ bounds its operator norm with probability tending to one. For example, the maximum of $|u^\top W_0v|$ over pairs in a $1/4$-net of the unit sphere is at least $\|W_0\|_{\mathrm{op}}/2$. A net with at most $9^n$ points gives by the normal tail bound and the union bound a probability at most $2\cdot 9^{2n}e^{-nB^2/8}$ that $\|W_0\|_{\mathrm{op}}>B$.

The deterministic proof used the scalar loss. Its transfer to the three-example loss is at width first, using fixed-finite-iteration deterministic Euler width-limit identification. Permuting the three inputs by an orthogonal transformation preserves the Gaussian initialization law, and the simultaneous three-example update is equivariant under those permutations. Thus the three limiting outputs agree at each fixed iterate. Their common residual is $s-f_k$. Substituting that residual into the three-example update gives precisely the three scalar updates above. Equivalently the scalar proxy and the ordinary algorithm have identical deterministic limiting recursions on successive finite prefixes. One can pass (1) and the clock bound for the scalar proxy to each fixed width-limit prefix. The bound on every partial sum then gives convergence of the limiting sequence at every fixed sufficiently small step. The uniform physical-time assertion also applies to all later finite horizons, with a width limit taken separately at each horizon. The three ordinary finite-width residuals generally differ, so the finite-width scalar proxy estimate alone gives no uniform-in-training-time approximation for the ordinary algorithm.

One may also transfer the estimates directly, assuming just the deterministic finite-prefix limits for ordinary outputs. Fix any finite $K$ and let $f_j$ be their common value at iterate $j$. In a prefix for which $h_j=\eta(s-f_j)\ge0$, write

$$
 e_n=\max_{j<K,a}\left|\eta(s-F^n_{a,j})-h_j\right| .
$$

Convergence at the finitely many indices gives $e_n\to0$ in probability. In the ordinary network substitute $h_j$ for each of its three residual coefficients. The errors in $\Delta w$ in coordinate supremum norm, $\Delta W$ in operator norm, and $\Delta A$ in Frobenius norm divided by $\sqrt n$ are at most $C_T e_n$. To verify this bound first use the larger cumulative sum $\sum_{j<K}(h_j+e_n)$ in the bounds for $w,W,b$. It is at most $T+1$ with probability tending to one when $\sum_{j<K}h_j\le T$. The update formulas then give the three error estimates directly, without comparing hidden states of two different trajectories. Each speed bound holds with $h_j+e_n$ in place of $h_j$. In the Taylor expansion and the retained-row squared gradient identity the errors from replacing the increments by their common-coefficient formulas are $O_T(e_n)$, by the same normalized Cauchy–Schwarz estimates. For fixed $K,\delta,M$, all such errors summed over the prefix vanish in probability. The block cuts can use the deterministic clock $\sum_{i<j}h_i$. The frozen coefficient changes within one block by at most $C_T(\delta+Ke_n)$ in normalized norm. Also the readout energy identity acquires an additive $O_T(e_n)$ per step. Thus (1), the readout bound and the no-crossing induction pass to each width-first prefix. If needed, from any sequence of widths one may pass to a subsequence along which the output errors vanish almost surely, and then to a further samplewise subsequence along which the finitely many bounded scalar norms $\|\bar v_j\|_n^2,Q_j$ converge. All the ensuing bounds on the common limiting outputs are deterministic and independent of these subsequences. The first crossing of $L$, if it existed in the limiting recursion, would already be detected on one such finite prefix. This argument uses no comparison of the hidden states at different widths.
