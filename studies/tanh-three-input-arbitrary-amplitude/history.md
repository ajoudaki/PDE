# A single comparison readout for an entire trained history

Use the two-hidden-layer tanh network, canonical Gaussian initialization, zero readout, unit mobilities and three inputs of [the model](bounds.md). In particular $y=(3,4,-5)$ is allowed throughout. For step $k$, let $P_{k,i}\in L^2(\Omega_2)$ be the top activation on sample $i$, $A_k$ the readout, $f_{k,i}=\mathbb E_2[A_kP_{k,i}]$, $r_k=f_k-y$ and $\ell_k=\|r_k\|_2^2/3$. Write $P_k u=\sum_{i=1}^3 u_iP_{k,i}$ for $u\in\mathbb R^3$, so $P_k^*A_k=f_k$. The width-first update of the readout is $A_{k+1}=A_k-\eta P_k r_k$, with $\eta=2h/3$. Every hidden activation in this note is computed with the simultaneous updates of both hidden layers unless a comparison is expressly specified.

## Exact interpolation across finitely many steps

For every finite list of trained nodes with the same initialization on the canonical population spaces, there is a single $V\in L^2(\Omega_2)$ such that $P_k^*V=y$ at every listed node. The list can include different step sizes. The readout $V$ is an auxiliary vector, and all dynamics use their own actual readout.

To prove this, concatenate the three bottom feature coordinates at each node into a single first-population vector $Q$. All calls in the union of finitely many programs have joint Gaussian source laws with the response terms for matrix reuse included. For each of the three sign vectors $\sigma=(1,1,1),(1,-1,1),(1,-1,-1)$, the point formed by repeating $\sigma$ at every node belongs to the support of $Q$. Indeed, the displacement of every bottom row is bounded by a finite constant times one plus the sum of finitely many absolute reverse Gaussian sources. The sources are independent of the initial row. Bound that sum on a common event of positive probability and send the initial row along the corresponding ray $(1,1),(2,-1),(1,-2)$, in a fixed-radius ball. This is the [two-sided conditioning calculation](bounds.md#positive-feature-grams-after-every-finite-number-of-updates) applied simultaneously.

The centered joint top forward Gaussian has covariance $\mathbb E_1[QQ^\top]$. A vector in the kernel of this covariance is orthogonal to $Q$ almost surely and hence to its support. Since the three sign vectors are independent, the Gaussian support therefore contains $(v,\ldots,v)$ for every $v\in\mathbb R^3$. On every listed node the top preactivation differs from its Gaussian coordinate by a bounded response and a bounded learned-matrix increment. These bounds are deterministic for the fixed list and hold regardless of dependence on the Gaussian. For any $\sigma\in\{-1,1\}^3$ a ball around $(R\sigma,\ldots,R\sigma)$ has positive Gaussian probability at every $R$. Sending $R\to\infty$ proves that the support of the concatenated top feature vector $P=(P_{k,i})_{k,i}$ contains **all eight** repeated sign patterns.

Let $\mathcal G=\mathbb E_2[PP^\top]$ and let $Y$ repeat $y$ across the list. The same kernel argument proves $Y\in\operatorname{ran}\mathcal G$. With the Moore–Penrose inverse $\mathcal G^+$ the minimum-norm comparison readout is

$$
V=P^\top\mathcal G^+Y,\qquad \|V\|_2^2=Y^\top\mathcal G^+Y.
$$

Indeed its feature pairings are $\mathcal G\mathcal G^+Y=Y$. Any other solution differs by a vector orthogonal to the span of the listed activations. This proves existence even when the full Gram is singular, as occurs when the first two nodes have identical hidden features.

## Consequences on the actual Euler trajectory

For a window $J\le k<K$ take the same comparison readout throughout. Its squared distance from the actual readout changes by exactly

$$
\|A_{k+1}-V\|_2^2-\|A_k-V\|_2^2
=-2\eta\|r_k\|_2^2+\eta^2\|P_k r_k\|_2^2 .
$$

Since $|P_{k,i}|\le1$, $\|P_k r_k\|_2^2\le3\|r_k\|_2^2$. Thus, for $0<h<1$,

$$
\|A_K-V\|_2^2+4h(1-h)\sum_{k=J}^{K-1}\ell_k
\ \le\ \|A_J-V\|_2^2. \tag{1}
$$

This requires neither a loss-decrease assumption nor an eigenvalue lower bound. In particular a positive-loss trajectory cannot return to any earlier readout in finitely many steps. For $J=0$ put $m_K^2=Y^\top\mathcal G^+Y$ on this window. If the loss stays above $\epsilon$ through $K$ steps, then $m_K^2\ge4(1-h)\epsilon Kh$. More generally the average loss is at most $m_K^2/[4(1-h)Kh]$. A sublinear bound on $m_K^2$ would therefore prove small average loss. By itself that averaged conclusion would still allow isolated late increases. A bound on $m_K^2$ uniform in $K$ would imply summability of the loss for each fixed $h<1$, and hence convergence to zero at that step size. A common late-time bound over all small $h$ is an additional requirement.

## A necessary loss of probability mass for positive average error

Take $y=(3,4,-5)$. An occupation estimate makes the size issue explicit without a Gram inverse. Write $e_k=y-f_k$, $\bar e=K^{-1}\sum_{k<K}e_k$, $b=K^{-1}\sum_{k<K}\|e_k\|_2^2$ and $T=K\eta$, for $K\ge1$. Choose $p_i=\operatorname{sign}(\bar e_i)$, with either convention at zero. For a tolerance $\delta>0$ let $\pi$ be the probability, under the joint top-neuron law, of the event

$$
\frac1K\sum_{k<K}\sum_{i=1}^3 |P_{k,i}-p_i|^2\le\delta^2 .
$$

The support argument proves $\pi>0$. In fact the actual training updates imply

$$
(1-h)b\le 5\delta\sqrt b+\frac{25}{2T\pi}. \tag{2}
$$

To see this, on that event $A_K/T=K^{-1}\sum e_k\cdot(P_{k,i})_i$ differs from $\|\bar e\|_1$ by at most $\delta\sqrt b$, by Cauchy–Schwarz over time and samples. Thus $\|\bar e\|_1\le\delta\sqrt b+\|A_K\|_2/(T\sqrt\pi)$. Expanding $\|A_{k+1}\|_2^2$ and summing from zero gives

$$
\tfrac1{2T}\|A_K\|_2^2
=y\cdot\bar e-b+\tfrac{\eta}{2K}\sum_{k<K}\|P_ke_k\|_2^2
\le y\cdot\bar e-(1-h)b .
$$

Use $\|y\|_\infty=5$ and maximize $5x/(T\sqrt\pi)-x^2/(2T)$ over $x\ge0$ to get (2). For example, for $h\le1/2$ and average MSE at least $\epsilon>0$, choose $\delta=\sqrt{3\epsilon}/20$. Then $b\ge3\epsilon$ and $\pi\le50/(3\epsilon T)$. Thus lasting positive error requires at least one sign pattern's time-averaged probability to fall to order inverse elapsed time. Finite-step support gives positivity at every $T$, with no rate.

## Why the size of the comparison readout matters

The following comparison shows quantitatively why the support proof cannot alone guarantee a good norm. Keep the bottom layer at its initialization, write $Q_i$ for its three features, and write $G_{ij}=\mathbb E_1[Q_iQ_j]$. The initialized top preactivations $\xi_i=B_0Q_i$ form a nondegenerate Gaussian triple. Set $\widetilde Q_i=\sum_j (G^{-1})_{ij}Q_j$ and $\sigma=\operatorname{sign}(\xi_1+\xi_2)$. Prescribe the middle operator at physical time $t$ to be

$$
B(t)=B_0+\log(1+t)\,\sigma\otimes(\widetilde Q_1+\widetilde Q_2).
$$

This comparison starts at $B_0$, has finite integrated squared Hilbert–Schmidt speed, and keeps the bottom Gram equal to $G$. On samples one and two the preactivations are $\xi_i+\sigma\log(1+t)$. Sample three keeps $\xi_3$. All finite history sign patterns used above survive, since the correction is bounded on each finite history and a nondegenerate Gaussian triple can enter any sufficiently distant octant.

For $i=1,2$,

$$
\big|\tanh(\xi_i+\sigma\log(1+t))-\sigma\big|
\le 2(1+t)^{-2}\exp(2|\xi_i|).
$$

The right side has $L^2$ norm $O((1+t)^{-2})$. Consequently any readout resolving $y_2-y_1=1$ at time $t$ needs norm at least $c(1+t)^2$, by Cauchy–Schwarz against $P_2(t)-P_1(t)$. This comparison also defeats approximate readouts of norm $o(\sqrt T)$ on $T/2\le t\le T$. Their predictions on the first two samples differ by $o(1)$ uniformly there, forcing MSE at least $1/6-o(1)$ by the distance from $y$ to the plane $f_1=f_2$.

One can even train the readout by the specified Euler rule on this prescribed hidden path. Let $P_\infty u=(u_1+u_2)\sigma+u_3\tanh\xi_3$. Its two spanning fields are linearly independent since $|\tanh\xi_3|$ is nonconstant and $|\sigma|=1$. There exists $V_\infty$ in their span fitting the projection $(3.5,3.5,-5)$ of $y$. Then $P_\infty(P_\infty^*V_\infty-y)=0$, and $\|P_k-P_\infty\|_{\rm op}=O((1+kh)^{-2})$. Subtract $V_\infty$ from the readout update. The map $I-\eta P_kP_k^*$ is a contraction in the sense of operator norm at most one for $0<h<1$; the additive error $\eta P_k(y-P_k^*V_\infty)$ is summable. Hence $A_k$ is bounded. Replacing $P_k$ by $P_\infty$ in the recursion for $A_k-V_\infty$ now introduces a summable error. Projecting onto the two-dimensional span gives a linear recursion whose constant operator has spectral radius strictly below one. Its error tends to zero by summing the geometric kernel against the summable perturbations. Thus the readout predictions converge to $(3.5,3.5,-5)$. The prescribed middle motion obeys no hidden Euler equation in this comparison. Establishing that the actual hidden updates exclude such growth of comparison norms is the missing dynamical step.
