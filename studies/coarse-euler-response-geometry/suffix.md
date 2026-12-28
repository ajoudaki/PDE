# Convergence from a compressed comparison after a fixed prefix

## Experiment fixed before running

At unit scale and effective step 0.15 test the four dense Gaussian paths with widths 512 and 1,024 and seeds 47 and 71. Use the true state only through the proposed entry index. Start at 24 and, if needed, repeat the test from 28, 32, 36, 40, 44 or 48 on these same four paths until first passage. Compare with the recorded attraction-ball test. Construct a low-rank approximation to the change in the middle matrix and propagate a rigorous distance bound using the one-step defect of its singular-value truncation. All comparison parameters and subsequent residuals come from the candidate state alone. Up to 72 further comparison steps are permitted per entry attempt. Inspect both immediate capture and capture at a comparison endpoint. Keep the original fully trained, three-block simultaneous dynamics as the target.

Pass if the analytic enclosure puts the true trajectory strictly inside an attraction ball, with at least 1% slack in both the radius capacity and the maximum contraction factor's distance from one relative to its theoretical positive margin. Report the measured ratio directly. A failed test is inconclusive for fitting. Check the shared width-512 prefix predictions to 1e-8, residual finiteness, and the low-rank truncation against its discarded singular values. Repeat each design with fresh initialization from the same seed to check deterministic reproduction. Allow at most four distinct actual trajectories, two executions, and 15 minutes each. Numerical inequalities evaluated in floating point are evidence about these particular states. The proof must identify the additional strictly width-uniform quantities required for transfer to the Gaussian limit.

The comparison starts at zero middle displacement, and discards singular values below an absolute threshold of 1e-14 after each rank-three increment. Use the four leading singular directions of its starting middle matrix for the weighted operator bounds. Use clipping level 48 for the lower-layer backward column and allow its measured RMS tail in every bound. Cap the propagated distance at 0.01 for an inconclusive attempt. A finite width can have a zero measured clipped tail. Positive tails are included in the transfer conditions.

## Guarantee for an auxiliary path starting at step 24

Use the original three inputs, the columns of $X=[(1,0)^\top,(0,1)^\top,(0.6,0.8)^\top]$, and labels $y=(3,4,-5)^\top$. At width $n$, write $\theta=(A/\sqrt n,W,w/\sqrt n)$ for the scaled parameters and give this product space its Euclidean norm. The output and simultaneous step are
$$
 Q=\tanh(AX),\qquad V=\tanh(WQ),\qquad F(\theta)=V^\top w/n,
 \qquad T(\theta)=\theta+dJ(\theta)^\top(y-F(\theta)),
$$
where $J$ is the derivative of $F$ in the scaled coordinates and $d=0.15$. Write $\|u\|_n=\|u\|_2/\sqrt n$ for a neuron column. All matrices below use operator norm unless a Frobenius norm is indicated.

Let $z_0$ be the state at the proposed entry index $K$, and let $W_c$ be its middle matrix. At an auxiliary state $z_i$ let $r_i=y-F(z_i)$, $J_i=J(z_i)$, and $S_i=\|J_i\|$. Compute the three ordinary blocks of $T(z_i)$ and keep its first-layer and readout blocks. In its middle block, subtract $W_c$, discard singular values of this difference smaller than $10^{-14}$, then add $W_c$ back. This defines $z_{i+1}$. If $\epsilon_i$ is the square root of the sum of squares of the discarded singular values, the one-step displacement from $T(z_i)$ is exactly $\epsilon_i$ in the scaled metric. The attempted update to the difference is rank at most three more than the preceding retained rank, so two thin QR factorizations followed by an SVD of their small core suffice. Each output and all three gradients still depend on the nonlinear features at $z_i$.

Suppose $m_{ia}(t)$ bounds the change in row $a$ of the derivative in the closed radius-$t$ ball centered at $z_i$. Put $\delta_i(t)=(\sum_a m_{ia}(t)^2)^{1/2}$. Given a certified bound $\eta_0$ on the initial parameter error, compute
$$
\eta_{i+1}=\max(1,|1-dS_i^2|)\eta_i
+d\sum_a |r_{ia}|m_{ia}(\eta_i)
+d\delta_i(\eta_i)(2S_i+\delta_i(\eta_i))\eta_i+\epsilon_i.
$$
Then $\|T^i(\theta_K)-z_i\|\le\eta_i$. Indeed, for a displacement $h$ in the ball let $\bar J$ be the derivative averaged along $z_i+t h$, $0\le t\le1$. Substitution gives
$$
 T(z_i+h)-T(z_i)=(I-dJ_i^\top J_i)h
 +d(J(z_i+h)-J_i)^\top r_i
 -d(J(z_i+h)^\top\bar J-J_i^\top J_i)h .
$$
The spectral theorem bounds the first term by the first term of the recursion. The second uses the individual derivative rows. In the third, subtract and add $J_i^\top\bar J$ and use the two derivative-variation estimates. Triangle inequality with the exact truncation error completes the induction. A validated additional state-space error in computing an auxiliary step may simply be added to $\epsilon_i$.

At an endpoint $z_m$, abbreviate $S=S_m,\,\delta=\delta_m$, and let $\lambda_-$ and $\lambda_+$ be the extreme eigenvalues of $J_mJ_m^\top$. For a trial radius $R$ set
$$
 \alpha=\min(\lambda_-,2/d-\lambda_+)-\delta(R)(2S+\delta(R)),\qquad
 E=\|r_m\|+(S+\delta(\eta_m))\eta_m .
$$
If $\eta_m<R$, $\alpha>0$, and $E<(R-\eta_m)\alpha/(S+\delta(R))$, then at every subsequent step $l$ the true residual norm is at most $(1-d\alpha)^l E$. For a segment within the ball its residual map is $I-d\bar J J^\top$; subtract $I-dJ_mJ_m^\top$ to get operator norm at most $1-d\alpha$. A whole step costs at most $d(S+\delta(R))$ times its starting residual norm. The sum of all these lengths is bounded by $(S+\delta(R))E/\alpha$, strictly smaller than the available radius. Containment follows inductively by budgeting for the next segment before using contraction on it. The recursion uses only a fixed prefix and a finite auxiliary continuation. It imposes no tests on any later true residual. The same terminal result holds for subsequent positive steps bounded above by $d$ with divergent sum, by the identical length telescoping argument in [the original attraction proof](capture.md).

## A bound on each derivative row

The following formula is uniform in width for fixed choices of its scalar upper bounds. At a reference state and a unit input $x$, let
$$
 p=Ax,\quad q=\tanh p,\quad h=Wq,\quad v=\tanh h,\quad
 b=w\odot(1-v^2),\quad u=W^\top b,\quad c=(1-q^2)\odot u.
$$
The row's three gradient blocks are $cx^\top/\sqrt n$, $bq^\top/n$ and $v/\sqrt n$. Thus $J_iJ_i^\top$ is the sum of $V^\top V/n$, $(B^\top B/n)\odot(Q^\top Q/n)$ and $(C^\top C/n)\odot(X^\top X)$, where the upper-case matrices collect the corresponding columns.

Let $L=4/(3\sqrt3)$, the maximum of $|\tanh''|$. For a scalar $s$, choose $k(s)$ dominating the absolute secant slope of $\tanh'$ from $s$ to any real number. One admissible choice starts at $L$ and takes the minimum with
$$
 \max\{2\tanh(c)(1-\tanh^2 c),\ 1/(|s|-c)\}
$$
for each $c\in\{0.7,1,1.5,2,3,4,6\}$ below $|s|$. A segment remaining on the same side of zero with $|t|\ge c$ has derivative bounded by its magnitude at $c$, since $|\tanh''|$ decreases there. Any other segment has length at least $|s|-c$ and changes $\tanh'$ by at most one.

Form the nonnegative vector $g=|w|\odot k(h)$, write $G=\|g\|_\infty$, choose $H\ge\|\operatorname{diag}(\sqrt g)W\|$ and $M\ge\|W\|$. At radius $t$ define
$$
 Q_t=\min(1,\|q\|_n+t),\quad
 B_t=t(1+\sqrt G H+GQ_t),\quad
 U=\|\min(|u|,48)\odot k(p)\|_\infty,\quad
 T_u=\|(|u|-48)_+\|_n .
$$
For this row use $m(0)=0$ and for $t>0$ use
$$
 m(t)=t\lambda_{\max}\!\begin{pmatrix}
 H^2+U&\sqrt G H Q_t+\|b\|_n+B_t&M\\
 \sqrt G H Q_t+\|b\|_n+B_t&GQ_t^2&Q_t\\
 M&Q_t&0
 \end{pmatrix}+T_u.
$$

To verify the bound, let $a=\|\Delta A\|_F/\sqrt n$, $m_W=\|\Delta W\|_F$, $s_w=\|\Delta w\|_n$. Then $\|(a,m_W,s_w)\|_2\le t$, $\|\Delta q\|_n\le a$ and $\|q_{\rm new}\|_n\le Q_t$. Expand $\Delta h=W\Delta q+\Delta W q_{\rm new}$. In $\Delta b$ the contribution of $\Delta w$ has norm at most $s_w$. The remainder equals $D\Delta h$ for a diagonal matrix $D$ with $|D_{jj}|\le g_j$ by the secant inequality. Consequently
$$
 \|D W\|\le\sqrt G H,\quad
 \|W^\top D W\|\le H^2,\quad
 \|\Delta b\|_n\le s_w+\sqrt G H a+G Q_t m_W\le B_t.
$$
For the middle inequality apply $|z^\top W^\top D W z|\le\|\operatorname{diag}(\sqrt g)Wz\|^2$ to every unit vector $z$. In the first gradient block expand $\Delta u=W^\top\Delta b+\Delta W^\top b_{\rm new}$. The product of $u$ with the change in the lower activation derivative has norm at most $U a+T_u$ by splitting $|u|$ at 48 and using range one for the tail. These estimates give the first matrix row acting on $(a,m_W,s_w)$ plus $T_u$. In the middle block expand $\Delta(bq^\top)=\Delta b\,q_{\rm new}^\top+b\,\Delta q^\top$, giving the second row, even with $B_t$ removed from its first entry. The last block is bounded by $\|\Delta h\|_n\le M a+Q_t m_W$. The symmetric matrix is entrywise nonnegative, so $|z^\top H_0 z|\le |z|^\top H_0|z|\le\lambda_{\max}(H_0)\|z\|^2$ for this matrix $H_0$. Its largest eigenvalue bounds its operator norm. Adding the tail in the first block proves the claimed estimate.

For the numerical calculation decompose $W=W_c+U_r\Sigma_r V_r^\top$ with the retained singular factors of the current middle displacement. Let $P$ project onto the top four right singular vectors of $W_c$, set $D_g=\operatorname{diag}(\sqrt g)$, and denote the fifth singular value by $s_5$. An admissible bound is
$$
 H=\big(\|D_g W_cP\|^2+G s_5^2\big)^{1/2}+\|D_g U_r\Sigma_r\|.
$$
The two terms in $W_c=W_cP+W_c(I-P)$ act on orthogonal domain subspaces. Cauchy–Schwarz applied to their two image norms proves the squared-sum bound. Use $M=\|W_c\|+\|\Sigma_r\|$.

## Results

All four tests passed from $K=24$. The table gives the number $m$ of later **auxiliary** steps, the residual norm and distance bound at their endpoint, the largest allowable residual at that distance and the tested contraction rate for the infinite tail. Only the true path through $K=24$ generated the initial state.

| Width | Seed | $m$ | $\|r_m\|$ | $\eta_m$ | Residual capacity | $1-d\alpha$ |
|---:|---:|---:|---:|---:|---:|---:|
| 512 | 47 | 36 | $9.0152\,10^{-5}$ | $9.61\,10^{-11}$ | $1.07196\,10^{-4}$ | 0.90516 |
| 512 | 71 | 39 | $8.0585\,10^{-5}$ | $3.88\,10^{-10}$ | $9.28048\,10^{-5}$ | 0.90338 |
| 1,024 | 47 | 37 | $9.2097\,10^{-5}$ | $1.33\,10^{-10}$ | $1.01134\,10^{-4}$ | 0.89740 |
| 1,024 | 71 | 36 | $9.7095\,10^{-5}$ | $1.14\,10^{-10}$ | $1.18413\,10^{-4}$ | 0.90212 |

The maximum retained rank was 13 in every run. The largest per-step discarded Frobenius norm was $1.01\,10^{-14}$ across all runs. The comparison stores $W_c$, both neuron parameter arrays and the two sets of singular vectors. Its rank controls the learned middle displacement, while the cost of applying $W_c$ to nonlinear features and adjoints remains. At step 24 itself the new direct ball test still missed by factors of 1,432–1,880. The finite comparison bridges this gap. On the two width-512 paths the true starting predictions agreed to within $10^{-8}$ with the saved prefix at every overlapping step. Both complete executions gave byte-identical JSON. This is floating-point evidence for the hypotheses of the exact implication. In particular, the rank truncation errors do not enclose floating-point errors in the generated prefix, auxiliary states, SVD or derivative bounds.

The terminal tolerances quantify the accuracy a validated comparison would need. Write $V_R=S+\delta(R)$. With its center residual and derivatives fixed, any distance strictly below $(R\alpha-V_R\|r_m\|)/(\alpha+V_R^2)$ suffices, by substituting $E\le\|r_m\|+V_R\eta_m$ in the endpoint test. In the order of the table these tolerances were $6.27,4.48,3.36,8.25$ times $10^{-6}$, rounded down. Errors added earlier must first be propagated by the full recursion.

## Population obligation

Fix $K,m,d$, strict bounds on the scalar estimates above, and a deterministic lower bound $\alpha_0>0$ on the terminal rate. If with probability tending to one the corresponding finite widths pass these bounds with terminal residual ceiling $E_0$, then every fixed later deterministic Gaussian population residual is bounded by $(1-d\alpha_0)^l E_0$ at step $K+m+l$. This follows by convergence in probability at that fixed step and the simultaneous finite-width bound. The estimate then tends to zero as $l\to\infty$. This preserves width first. A population enclosure can use a prescribed rank schedule and bound each discarded squared singular-value sum from above, which avoids choosing a side of the numerical truncation threshold.

For bounds computable through fixed-prefix Gaussian averages, the four leading singular vectors of the full dense middle matrix can be dispensed with. Take $P$ instead to be any projection containing the row span of the trained middle increment $W_c-W_0$. Its span may be chosen from the at most $3K$ lower-feature columns in the prefix. Then $W_c(I-P)=W_0(I-P)$. A high-probability bound $M_0$ for $\|W_0\|$ gives
$$
 \|D_g W\|\le \big(\|D_g W_cP\|^2+G M_0^2\big)^{1/2}+\|D_g U_r\Sigma_r\|.
$$
Here the right-hand side is an admissible choice of $H$, and $\|D_g W_cP\|^2$ is the largest eigenvalue of the weighted Gram on a prefix orthonormal basis for $P$. The elementary initialization estimate in [the attraction proof](capture.md) permits $M_0=6$ with probability tending to one. For $M$ one may use $M_0+\|W_c-W_0\|_F+\|\Sigma_r\|$. The first trained perturbation's squared Frobenius norm is a sum of finite-prefix neuron correlations. Also $G\le L\|w\|_\infty$, with $\|w\|_\infty$ bounded by the sum of $d\|r_i\|_1$ over the true prefix and the auxiliary continuation, since each readout update is unchanged by compression and starts at zero. The universal bound $U\le48L$ and the clipped tail $T_u$ handle arbitrarily large individual adjoints. Positive population tails must enter the recursion even where all sampled tails vanish. These replacements can weaken the margins and require a fresh evaluation.

Thus one defined, finite population calculation is sufficient. It consists of enclosing the true Gaussian prefix through step 24 and the finite nonlinear queries, Grams, truncations, and clipped moments of a specified auxiliary path through a passing endpoint. More stringent integration or lower truncation thresholds can be used when necessary. No infinite Gaussian history needs to be integrated. The four sampled paths establish neither these enclosures nor a width-uniform rate for the Gaussian initialization. Entry for other label scales and for smaller steps taken from initialization remains a separate question.

### A comparison using only the Gaussian queries already made by the prefix

There is also a more restrictive sufficient condition in which every subsequent auxiliary integral uses the two row laws already conditioned at $K$. Let $P$ project onto the span of prefix lower columns queried against $W_0$, and let $P_b$ project onto the span of prefix upper columns queried against $W_0^\top$. Include all lower columns used in increments through $K-1$. Define
$$
 \widehat W_c=W_cP+P_bW_c(I-P),\qquad
 W_c-\widehat W_c=(I-P_b)W_0(I-P).
$$
The equality holds because $(W_c-W_0)(I-P)=0$. Actions of $\widehat W_c$ and its transpose are finite sums of known vectors with coefficients given by row inner products. Indeed, $W_cP$ needs the prefix images of the lower basis, and $P_b W_c$ needs the prefix transpose images of the upper basis. For numerical stability a rank-reduced choice of $P$ which omits any trained right direction must additionally bound $(I-P_b)(W_c-W_0)(I-P)$.

Starting from the same prefix, run the auxiliary update with $\widehat W=\widehat W_c+U_r\Sigma_r V_r^\top$ in its features and adjoints. Interpret its reference parameter state in the original network with $W=W_c+U_r\Sigma_r V_r^\top$; the raw $A,w$ and the displacement factors are shared. At each auxiliary point all hatted columns, outputs and derivatives are computed with $\widehat W$. For input $a$ define
$$
 a_h=M_0\|(I-P)q_a\|_n,\quad
 a_b=L\|w\|_\infty a_h,\quad
 a_u=M a_b+M_0\|(I-P_b)\widehat b_a\|_n,\quad
 j_a=\sqrt{a_h^2+\|q_a\|_n^2a_b^2+a_u^2}.
$$
Here $a_h,a_b,a_u$ are three scalar bounds for this input, $M_0\ge\|W_0\|$ and $M\ge\|W\|$. The first bounds $\|h_a-\widehat h_a\|_n$ by the displayed two-sided projection identity, and hence bounds the corresponding change in $v_a$. The second bounds the change in $b_a$ by the Lipschitz constant of $\tanh'$. For the third use $u_a-\widehat u_a=W^\top(b_a-\widehat b_a)+(W-\widehat W)^\top\widehat b_a$. Since $q_a$ is shared, $j_a$ bounds the change of the full derivative row. Put $f_a=\|w\|_n a_h$ and form the vector $f=(f_a)_a$ and scalar $j=(\sum_a j_a^2)^{1/2}$. Then $|r_a-\widehat r_a|\le f_a$, and the singular values of $J$ differ from those of $\widehat J$ by at most $j$, by the variational characterization.

To apply the earlier recursion one adds the following state-space defect to the usual singular-value truncation error at each step:
$$
 d\left[(\|\widehat J\|+j)\|f\|+\sum_a |\widehat r_a|j_a\right].
$$
This bounds $d\|J^\top r-\widehat J^\top\widehat r\|$ by adding and subtracting $J^\top\widehat r$. Use $|\widehat r_a|+f_a$ for the residual components and the singular-value bounds for the tangent. For an entirely prefix-based bound on the true row modulus above, use $G=L\|w\|_\infty$, $H=\sqrt G M$, $U=48L$, $\|b\|_n\le\|\widehat b\|_n+a_b$, and $T_u\le\|(|\widehat u|-48)_+\|_n+a_u$, the last inequality following from the unit Lipschitz constant of the clipping residual. These bounds apply at the starting point of each displacement ball, so the same final attraction theorem gives exact fitting once the endpoint passes.

For fixed ranks and a fixed auxiliary length, all quantities in this more restrictive test use pointwise arithmetic and expectations of functions of the prefix rows in their respective layers. The upper/lower coupling is through these finite scalar inner products and the known prefix images. No new independent Gaussian directions are requested by the auxiliary calculation. The decisive quantities are the lower and upper projection residuals appearing in $a_h$ and $a_u$. The four tests above use $W_c$ itself. The additional paired test below measures these two residuals and their effect on the certificate.

From the repository root, use fresh output directories.

```sh
study=studies/coarse-euler-response-geometry
out=data/generated/coarse-euler-response-geometry/suffix
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/suffix.py" "$out/run1"
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/suffix.py" "$out/run2"
diff -qr "$out/run1" "$out/run2"
```

## Additional test of the prefix-law criterion

The additional test was authorized after the four full-matrix comparisons. Start with width 512, seed 47, and freeze the forward and backward query spaces through the tangent evaluation at step 24, inclusive. Evolve one projected comparison through 72 auxiliary steps. Inspect the analytic error recurrence and the optimistic check that discards all growth and uses only the sum of the upper bounds on the one-step defects. Use $M_0=6$ and the readout supremum bound from the residual history for the primary test. As a favorable finite-state comparison use the measured initial and trained operator norms and readout supremum. Both tests share the same projected trajectory. End the tube recurrence when its upper bound exceeds 0.01, but continue the auxiliary trajectory to distinguish a small raw residual from a successful enclosure. Numerical gates are overlap with the saved step-24 predictions at width 512 within $10^{-8}$, orthonormal projection errors below $10^{-10}$, and an initial forward/adjoint projection error below $10^{-9}$. Repeat at width 1,024, seed 47, if at least one omitted forward or backward column exceeds $10^{-12}$ RMS or if a test passes. One deterministic repetition per tested design. Report the earliest pass or the smallest relevant observed gap. No new training data enters any test past step 24.

Both widths retained 72 lower and 72 upper query directions. The row spans include the $K=24$ starting tangent and exclude exact dependencies. The Frobenius bound on leakage of the past learned middle increment outside the chosen lower span was below $2.37\,10^{-14}$. It was included as an operator error in both the forward and backward estimates. Both programs passed the initial projection and orthogonality tests. The two complete first-order calculations reproduced byte for byte.

| Width | Bound on initial operator | First auxiliary step with $\eta>0.01$ | Distance upper bound there | Best residual/capacity ratio if $\eta$ is set to zero |
|---:|---|---:|---:|---:|
| 512 | 6 | 4 | 0.1055 | 545.98 |
| 512 | measured, 1.992 | 6 | 0.01975 | 11.39 |
| 1,024 | 6 | 4 | 0.2761 | 3,273.14 |
| 1,024 | measured, 1.992 | 6 | 0.07219 | 22.87 |

At auxiliary step 72 the two raw projected residual norms were $4.00\,10^{-8}$ and $6.35\,10^{-8}$ in width order. The three lower projected-column RMS errors then spanned $2.32\,10^{-5}$ to $4.12\,10^{-5}$ at width 512 and $3.10\,10^{-5}$ to $7.92\,10^{-5}$ at width 1,024. The corresponding upper adjoint errors spanned $1.16\,10^{-4}$ to $3.10\,10^{-4}$ and $1.29\,10^{-4}$ to $6.84\,10^{-4}$. The zero-distance column already rejects each first-order test on all inspected nodes.

### The output error is quadratic in the discarded columns

At one fixed auxiliary parameter state write $D=(I-P_b)W_0(I-P)$, $\widehat h=\widehat Wq$, $\widehat b=w\odot\tanh'(\widehat h)$, and $\langle u,v\rangle_n=u^\top v/n$. Taylor expansion at $\widehat h$, with $|\tanh''|\le L$, gives for the corresponding scalar output
$$
 \left|F-\widehat F-\langle\widehat b,Dq\rangle_n\right|
 \le \tfrac12 L\|w\|_\infty\|Dq\|_n^2 .
$$
Moreover $\langle\widehat b,Dq\rangle_n=\langle(I-P_b)\widehat b,W_0(I-P)q\rangle_n$. Hence, with $q_\perp=\|(I-P)q\|_n$ and $b_\perp=\|(I-P_b)\widehat b\|_n$,
$$
 |F-\widehat F|\le M_0 b_\perp q_\perp
         +\tfrac12 L\|w\|_\infty M_0^2 q_\perp^2 .
$$
If the trained increment leaks outside the projected lower span with operator norm at most $a$, add $a\|q\|_n\|\widehat b\|_n$ to the linear term and use $(M_0 q_\perp+a\|q\|_n)^2$ in the remainder. This form was used in the calculation.

Using the more favorable finite-state operator and readout bounds, the resulting Euclidean output error ceiling was at most $8.63\,10^{-8}$ at width 512 and $2.92\,10^{-7}$ at width 1,024 on every node. At step 72 the accumulated, unamplified upper bounds on the state-step defects from these output errors were $1.81\,10^{-6}$ and $5.96\,10^{-6}$. The corresponding accumulated bounds from derivative-row errors, $\sum_{i<m}d\sum_a |\widehat r_{ia}|j_{ia}$, were $1.986\,10^{-4}$ and $4.068\,10^{-4}$. Granting zero amplification, zero truncation error and zero direct prediction error throughout, the latter sum still rules out passage of this particular certificate at all tested endpoints. Indeed, denoting that sum by $g_m$ and the selected upper spectral bound on $\|J_m\|$ by $S_m^+$, every computed radius budget requires at least $\|\widehat r_m\|+S_m^+g_m$ to fall below the capacity computed with zero distance. Even this optimistic ratio had minima of 6.73 and 15.98. This identifies a loss in the upper bound on hidden-gradient perturbations. It gives no lower bound on the true trajectory error.

### Signed response on the held-out true continuation

A paired diagnostic separately continued the actual simultaneous network for 72 updates beyond the frozen prefix. These true states are used only to measure signed errors. Write $V_i,r_i$ for true features and residual, and $\widehat V_i,\widehat r_i$ for the projected comparison, indexing the step-24 state by $i=0$. Both readouts start at $w_c$. Telescoping their exact updates gives the signed identity
$$
 \widehat F_i-F_i=
 (\widehat V_i-V_i)^\top w_c/n
 +d\sum_{j<i}(\widehat V_i^\top\widehat V_j-V_i^\top V_j)r_j/n
 +d\sum_{j<i}\widehat V_i^\top\widehat V_j(\widehat r_j-r_j)/n .
$$
It reconstructs the full three-vector to a maximum component error of $1.29\,10^{-14}$ over both paths. The maximum Euclidean prediction discrepancy occurred at auxiliary step 8 for each width. In the input order $(e_1,e_2,(0.6,0.8)^\top)$ the signed difference was $10^{-9}(-4.191,-4.425,-1.159)$ at width 512 and $10^{-9}(-2.682,1.810,-0.829)$ at width 1,024. Their norms were $6.20\,10^{-9}$ and $3.34\,10^{-9}$. At auxiliary step 72 the three term norms on the right were respectively $(2.86,2.36,0.851)\,10^{-8}$ and $(1.75,1.82,0.550)\,10^{-8}$; their sums as vectors had norms below $1.4\,10^{-13}$ in both runs. Individual terms depend on the specified ordering of the algebraic decomposition. The true continuation never determines a surrogate coefficient.

These outcomes isolate a specific open proof obligation. The two-sided projection makes the output insensitive to an omitted matrix on fixed reference parameters. To justify the projected response on the evolving true parameters requires control of the signed history sums, or another bound on the effect of slaved feature and adjoint errors on future outputs. The agreement of two measured paths supplies no such population estimate.

To reproduce the additional results in fresh directories, run the prefix test twice with different output directories and compare the JSON row files. The full-matrix and prefix-only procedures were frozen before adding the paired diagnostic; their earlier executable hashes are recorded in their corresponding provenance files. The original full-matrix source consists of the text preceding the comment beginning “Prefix-law extension” followed by its original invocation of `main()`. The prefix-only extension ends immediately before the comment beginning “Output cancellation” and used the same two-way dispatcher as the current program with its signed branch omitted.

```sh
study=studies/coarse-euler-response-geometry
out=data/generated/coarse-euler-response-geometry/suffix
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/suffix.py" prefix-law "$out/prefix-a"
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/suffix.py" prefix-law "$out/prefix-b"
diff -qr "$out/prefix-a" "$out/prefix-b"
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/suffix.py" signed "$out/signed" "$out/prefix-a"
```
