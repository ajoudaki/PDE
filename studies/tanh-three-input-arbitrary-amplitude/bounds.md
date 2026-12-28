# Progress and cancellation on the three inputs

Let $x_1=(1,0)$, $x_2=(0,1)$, $x_3=(3/5,4/5)$, $y=s(3,4,-5)$ and $v_i=x_i/\sqrt2$. We use the book's unit mobility multipliers. Write $U=W^{(1)}$, $B=W^{(2)}$, $a=W^{(3)}$ and $\phi=\tanh$. At width $n$ the two feature columns for sample $i$, its prediction, its residual and the MSE are

$$
q_i=\phi(Uv_i),\qquad p_i=\phi(Bq_i),\qquad f_i=a^\top p_i/n,\qquad
r_i=f_i-y_i,\qquad L=\|r\|_2^2/3.
$$

All entries of $U_0$ and $B_0$ are independent, with laws $N(0,1)$ and $N(0,1/n)$ respectively, and $a_0=0$. Put $\eta=2h/3$ for physical step $h$. With $d_i=a\odot\phi'(Bq_i)$, simultaneous Euler gives

$$
\begin{aligned}
a^+&=a-\eta\sum_i r_i p_i,\\
B^+&=B-\frac{\eta}{n}\sum_i r_i d_i q_i^\top,\\
U^+&=U-\eta\sum_i r_i [\phi'(Uv_i)\odot B^\top d_i]v_i^\top .
\end{aligned} \tag{1}
$$

The raw squared norm of a displacement is $\|\Delta a\|_2^2/n+\|\Delta B\|_F^2+\|\Delta U\|_F^2/n$. The raw gradient is the negative of the displacement (1) divided by $h$.

## Positive feature Grams after every finite number of updates

For all $s,h>0$ and finite $k$, the loss has a deterministic width limit $\ell_k(h;s)$. At both layers the limiting $3\times3$ feature Gram is positive definite at each such $k$.

To see this, expand $B$ in (1) into $B_0$ and the preceding rank-one updates. Every forward use of $B_0$ has an input $q_j$ and every transpose use an input $d_j$. Each trained rank-one action reduces to a vector times a normalized scalar pairing. At a fixed number of updates this gives a finite program with independent Gaussian first-layer roots, the two orientations of one initialized Gaussian matrix, products, averages, scalar feedback and smooth functions with polynomially bounded derivatives of every order. The finite-program theorem therefore gives convergence of the scalar loss in every finite $L^p$ and convergence of the same-layer empirical laws in $\mathcal W_2$ in probability, including singular query histories. [Finite Gaussian program theorem and proof](../../docs/02-gaussian-reuse.qmd#thm-mfp-finite-derivative-program)

We give the part of the Gaussian law used for strict positivity. Write $Q_i$ and $P_i$ for the scalar representatives of $q_i$ and $p_i$ on the first and second population, and $A$ for the second-population readout. For a forward input $Q$, the initialized action is a centered Gaussian $\xi_Q$ plus a deterministic linear combination of earlier reverse inputs. For a reverse input $D$, its action is a centered Gaussian $\zeta_D$ plus a deterministic linear combination of earlier forward inputs. For example, the coefficient of an earlier reverse input $D'$ in the forward answer is $\mathbb E_1[\partial_{\zeta_{D'}}Q]$, differentiating the finite scalar expression with earlier expectations held fixed. The forward source covariance is $\mathbb E_1[QQ']$, and the reverse source covariance is $\mathbb E_2[DD']$. These Gaussian source groups are independent of the initial first-layer row $w\sim N(0,I_2)$. The response terms are necessary because the two actions use the same matrix. [Source-response formula](../../docs/02-gaussian-reuse.qmd#sec-mfp-source-evaluation)

For a fixed history, $\|A_k\|_\infty\le\eta\sum_{j<k}\|r_j\|_1<\infty$ by the first line of (1). Consequently all earlier reverse inputs $A\phi'(Z_i^{(2)})$ are bounded. All forward inputs are bounded by one. The response correction in each orientation is thus bounded by a deterministic finite constant. The rank-one increments of $B$ and $B^\top$ add further bounded terms, since they multiply these same inputs by finite scalar contractions.

In particular, the first-layer weight row at step $k$ is $w+e_k$, where

$$
|e_k|\le C_{k,h,s}\bigl(1+\sum_{j<k,i}|\zeta_{j,i}|\bigr).
$$

This follows from the third line of (1), $|\phi'|\le1$, and the preceding reverse-action formula. The right side depends on reverse Gaussian sources independent of $w$. On an event of positive probability it has a fixed finite bound. Independently send $w$ far out along each of the three rays $(1,1),(2,-1),(1,-2)$, using a fixed-radius ball about the point on the ray. The first feature vector $(Q_1,Q_2,Q_3)$ is then arbitrarily close, on events of positive probability, to each of

$$
(1,1,1),\qquad (1,-1,1),\qquad (1,-1,-1).
$$

The three vectors span $\mathbb R^3$. If $u\cdot Q=0$ almost surely, taking limits along the three events gives $u=0$. This proves strict positivity of the first Gram. The simultaneous forward Gaussian triple at step $k$ has exactly that Gram as its covariance. Its density is positive on all of $\mathbb R^3$. The entire second preactivation triple differs from it by a bounded vector, with arbitrary dependence allowed. Sending the Gaussian triple into the interiors of the same three sign octants proves strict positivity at the second layer as well.

Thus the readout update has positive limiting squared norm whenever $r_k\ne0$. Also $3x_1+4x_2-5x_3=0$, whereas the initialized second-layer Gram has full rank. The residual is initially invisible to linear predictors but is seen by the initialized nonlinear features. In fact with those hidden features fixed, solving the three-dimensional Gram system gives a readout interpolating all three labels for any $s$.

## Uniform all-time Euler convergence for small amplitude

Let $\gamma>0$ be the smallest eigenvalue of the population second-layer feature Gram at initialization. Define

$$
\rho=\min\{1,\sqrt{\gamma/2928}\},\qquad
s_0=\frac{\gamma\rho}{2\sqrt{150}} .
$$

For every $0<s\le s_0$, every $0<h\le1/2$, and every finite $K$,

$$
\ell_K(h;s)\le \frac{50s^2}{3}\exp[-(2\gamma/3)Kh]. \tag{2}
$$

The proof bounds the movement of both hidden layers along (1). It is deterministic on the initialization event $\|B_0\|_{\rm op}\le10$, $\lambda_{\min}(G_0)\ge3\gamma/4$, where $G_{ij}=p_i^\top p_j/n$. The event has probability tending to one by initialization Gram convergence and the Gaussian operator norm bound. [Gaussian operator norm bound](../../docs/12-three-sample-learning.qmd#lem-docs-special-data-limits-l3844)

Define the accumulated residual $S_k=\eta\sum_{j<k}\|r_j\|_1$ and its current increment $\delta=S_{k+1}-S_k$. For a vector at one layer, we write its RMS explicitly as $\|\cdot\|_2/\sqrt n$. From (1),

$$
\|a_k\|_\infty\le S_k,\qquad
\|B^+-B\|_{\rm op}\le S_k\delta,\qquad
\|U^+-U\|_F/\sqrt n\le \|B\|_{\rm op}S_k\delta.
$$

Indeed $\|p_i\|_2,\|q_i\|_2\le\sqrt n$, $\|d_i\|_2/\sqrt n\le S_k$, $\|v_i\|_2\le1$ and both gates are bounded by one. Summing the second bound gives $\|B_k-B_0\|_{\rm op}\le S_k^2/2$. As long as $S_{k+1}\le\rho$, $\|B_k\|_{\rm op}\le11$. The Lipschitz bound of $\phi$ applied twice gives

$$
\frac{\|p_i^+-p_i\|_2}{\sqrt n}
\le \|B^+-B\|_{\rm op}
    +\|B\|_{\rm op}\frac{\|U^+-U\|_F}{\sqrt n}
\le122 S_k\delta .
$$

Summation bounds the RMS change from initialization by $61S_k^2$. Each entry of $G_k-G_0$ consequently has absolute value at most $122S_k^2$, giving operator norm at most $366S_k^2$.

The prediction update has the exact residual form

$$
r^+=(I-\eta G_k)r+e,\qquad
e_i=(a^+)^\top(p_i^+-p_i)/n,\qquad
\|e\|_2\le366\,\eta S_{k+1}^2\|r\|_2 .
$$

The error bound uses $\delta=\eta\|r\|_1\le\sqrt3\eta\|r\|_2$ and $\|a^+\|_\infty\le S_{k+1}$. Since $\|G_k\|_{\rm op}\le3$ and $\eta\le1/3$, the linear map has norm at most $1-\eta\lambda_{\min}(G_k)$. The Gram change and $\|e\|_2/(\eta\|r\|_2)$ are each at most $\gamma/8$ in the stated region. Hence

$$
\|r_{k+1}\|_2\le(1-\eta\gamma/2)\|r_k\|_2 .
$$

To close the induction, if this contraction has held through the previous step, then the geometric sum including the current residual gives

$$
S_{k+1}\le\sqrt3\,\eta\|y\|_2
     \sum_{j=0}^{k}(1-\eta\gamma/2)^j
\le 2\sqrt{150}\,s/\gamma\le\rho .
$$

The same bound starts the induction at $k=0$. Squaring the contraction over $K$ steps yields (2) at finite width on the event. Taking width to infinity for each fixed $(h,K)$ yields the assertion, using the same constants for every such pair.

For arbitrary $s>0$ the same contraction holds through every $K$ with
$Kh\le 3\rho/(2\sqrt{150}\,s)$ and $h\le1/2$. Indeed, as long as the
previous contractions hold, $\|r_j\|_2\le\sqrt{50}\,s$, giving
$S_{k+1}\le(2/3)(k+1)h\sqrt{150}\,s$. This closes the induction through
the indicated interval. Thus the first decrease persists for a positive
physical time independent of the mesh even at large amplitude.

## Which cancellations are possible below a fixed loss

Here is a deterministic estimate for later states. It uses the first-layer Gram $G^{(1)}_{ij}=q_i^\top q_j/n$ and both the readout and middle-matrix gradients. It also holds on the two population spaces with pairings replaced by expectations. Write $\mathbb E_2$ for the uniform average over second-layer rows at finite width or the second-layer expectation in the limit. On that space $P=(P_1,P_2,P_3)$ is the vector of second-layer activations at one neuron, $A$ is its readout, and $f_i=\mathbb E_2[AP_i]$.

**Lemma.** Fix $0\le b<s^2/6$. For states with $L\le b$ and any unit vector $u\in\mathbb R^3$, there is a constant $c(s,b)>0$, uniform over these states and their width, such that

$$
(1+\|A\|_{L^2})^2
\left\{\mathbb E_2[(u\cdot P)^2]+
\sum_i u_i^2\mathbb E_2[A^2(1-P_i^2)^2]\right\}\ge c(s,b). \tag{3}
$$

For the proof suppose the left side tends to zero along a sequence. Pass to a subsequence on which $u\to u_*$, $f\to f_*$, and set $I=\{i:u_{*,i}\ne0\}$. Cauchy–Schwarz gives $\mathbb E_2[|A||u\cdot P|]\to0$. For $i\in I$, $\mathbb E_2[|A|(1-|P_i|)]\to0$ by the second term and $1-|P_i|\le1-P_i^2$. Choose $\sigma_i=\operatorname{sign}(P_i)$, assigning $1$ at zero. Call a sign pattern on $I$ admissible if $u_{*,I}\cdot\sigma_I=0$. Among the finitely many other patterns let $d>0$ be the smallest absolute value of this dot product. On those patterns

$$
d\le |u\cdot P|+\|u-u_*\|_1+
\sum_{i\in I}|u_{*,i}|(1-|P_i|).
$$

For all sufficiently late sequence indices the middle term is at most $d/2$ pointwise. Multiplying by $|A|$ and averaging over the inadmissible patterns shows their total $|A|$-weighted mass tends to zero. Hence $f_{*,I}$ belongs to the span of the admissible sign patterns. Indeed, replacing $P_I$ by $\sigma_I$ in $\mathbb E_2[AP_I]$ costs $o(1)$, deleting the inadmissible patterns costs $o(1)$, and the span is closed.

If there are no admissible patterns, $f_{*,I}=0$. Otherwise $|I|\ge2$. In dimensions two and three there is at most one admissible antipodal pair when every component of $u_{*,I}$ is nonzero. Two distinct pairs would give two signs that, after an overall sign flip, differ in exactly one position, forcing the corresponding component of $u_{*,I}$ to be zero. Thus some two of the $|f_{*,i}|$ coincide. The distance from $y$ to any coordinate zero is at least $3s$, and its distance to any plane $f_i=\pm f_j$ is at least $s/\sqrt2$. Both possibilities contradict $\|f_*-y\|_2\le\sqrt{3b}<s/\sqrt2$. This proves (3).

For $r\ne0$ apply (3) to $u=r/\|r\|_2$. In the middle block the squared norm of the normalized sum of rank-one terms is

$$
\mathbb E_2\!\left[
A^2 \big(u_i(1-P_i^2)\big)_{i=1}^3{}^\top G^{(1)}
       \big(u_i(1-P_i^2)\big)_{i=1}^3\right].
$$

Including the readout block and the MSE gradient factor $2/3$ gives

$$
\|\nabla_{\rm raw}L\|^2
\ge \frac{4c(s,b)}{3}
     \frac{\min(1,\lambda_{\min}(G^{(1)}))}{(1+\|A\|_{L^2})^2}\,L . \tag{4}
$$

For example, suppose for every sufficiently small $h$ the actual trajectory reaches $L\le b$ by a common physical time, and after entry its first Gram has a common positive lower eigenvalue bound and Euler satisfies $L^+\le L-\alpha h\|\nabla_{\rm raw}L\|^2$ for a common $\alpha>0$. These hypotheses imply the requested late-time conclusion. Indeed, the decrease keeps the trajectory below $b$ and gives $\sum h\|\nabla_{\rm raw}L\|^2\le b/\alpha$ after entry. The readout norm at entry is uniformly bounded, since $\|A^+\|_\infty\le\|A\|_\infty+2h(\|A\|_\infty+\|y\|_\infty)$ starting from zero. After a further physical time $t$, Cauchy–Schwarz on its Euler increments bounds $(1+\|A\|_{L^2})^2$ by $C(1+t)$. Equation (4) then gives a contraction factor at most $1-\kappa h/(1+t)$ for a common $\kappa>0$, decreased if necessary. The sum of $h/(1+jh)$ through $j=N-1$ is at least $\log(1+Nh)$ by integration. Thus the loss after entry is bounded by $b(1+Nh)^{-\kappa}$.

**Sharpness of the threshold for (3).** Keep the first-layer weight matrix at initialization. Let $H=[q_1,q_2,q_3]$ and assume its Gram is invertible. For even widths take a matrix $S$ whose first half of rows are $(1,1,1)$ and second half are $(1,1,-1)$. For $R>0$ set

$$
B_R=B_0+(RS-B_0H)(H^\top H)^{-1}H^\top .
$$

This changes the Gaussian middle matrix by rank at most three and gives $B_R H=RS$. Set the first and second half of the readout entries to $-3s/(2\tanh R)$ and $17s/(2\tanh R)$ respectively. Direct substitution gives

$$
f=(7s/2,7s/2,-5s),\qquad r=(s/2,-s/2,0),\qquad L=s^2/6.
$$

The readout gradient is exactly zero. All second-layer gates are $\operatorname{sech}^2 R$. On the initialization events that $\|B_0\|_{\rm op}$ is bounded and $\lambda_{\min}(H^\top H/n)$ is bounded below by a positive constant, $\|B_R\|_{\rm op}=O(1+R)$. This follows from $\|S\|_{\rm op}\le\sqrt{3n}$ and $\|(H^\top H)^{-1}H^\top\|_{\rm op}=1/\sigma_{\min}(H)$. In (1) the raw middle and first gradient norms are consequently $O_s(\operatorname{sech}^2 R)$ and $O_s((1+R)\operatorname{sech}^2 R)$ as $R\to\infty$, uniformly on those events. Their probabilities tend to one. This gives arbitrarily small full gradients at positive loss even with the initial first-layer features and bounded readout. The construction prescribes weights directly. Its accessibility from the specified initialization by (1) is unknown.

The same sign argument restricts the value of a hypothetical plateau even above this threshold. Fix $h>0$ and suppose the first Gram has a positive uniform lower eigenvalue and the stated Euler sufficient decrease holds from some finite step on. If $L_k\downarrow L_\infty>0$ on this tail, then for a nonempty subset $I\subseteq\{1,2,3\}$ and possibly a sign vector $p\in\{-1,1\}^I$,

$$
3L_\infty=\|y_I\|_2^2
\quad\text{or}\quad
3L_\infty=\|y_I\|_2^2-(p^\top y_I)^2/|I|.
$$

Indeed $\sum h\|\nabla_{\rm raw}L_k\|^2<\infty$ and $(1+\|A_k\|_{L^2})^2=O(1+kh)$ by the same path-energy estimate. Since $\sum h/(1+kh)=\infty$, some subsequence has $(1+kh)\|\nabla_{\rm raw}L_k\|^2\to0$. Extract a further subsequence with $r_k\to r_*\ne0$, set $u_k=r_k/\|r_k\|_2$, and let $I$ be the support of $r_*$. The exact gradient blocks and the first Gram lower bound force the left side of (3) to tend to zero on this subsequence. The proof preceding the distance estimate in (3) then gives either $f_{*,I}=0$ or $f_{*,I}=c p$ with $p^\top r_{*,I}=0$, where $f_*=y+r_*$. In the latter case $c=p^\top y_I/|I|$. Outside $I$ the residual vanishes. Substitution proves the two formulas. The least positive candidate is $s^2/6$, as also follows from the distance argument and the pair $I=\{1,2\}$, $p=(1,1)$.

## Outstanding trajectory estimate

For arbitrary amplitude, finite-step conditioning proves strict positivity with constants allowed to depend on the whole finite list of queries. Those constants supply no lower bound on the cumulative decrease through arbitrarily long runs. The small-amplitude proof closes the bound on $S_k$ using $s\le s_0$. For larger $s$ the trajectory might still fit; the estimate on $S_k$ no longer keeps the feature movement within the proved radius. The general-amplitude argument would have to prove a bound such as the entry and persistence hypotheses following (4), or control cumulative descent by another mechanism. No positive-loss trajectory from the required initialization has been exhibited here.

A related μP finite-time linear-independence theorem assumes all distinct input pairs have nonzero inner product, whereas $x_1^\top x_2=0$ here. Its optimization corollary assumes that the parameters become exactly constant after a finite iteration. [Chen, Yang, Zhao and Gu, Theorem 4.5 and Corollary 4.6](https://proceedings.mlr.press/v267/chen25cd.html)
