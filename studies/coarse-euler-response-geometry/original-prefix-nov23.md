# Selective signed moments of the original Euler prefix

## Decision fixed before computation

At effective step (3/20), test the actual fourth population readout on the original third-node features and on the initial label direction. Retain the actual simultaneous hidden update in evaluating the fourth-node loss or bounding its range. The primary decision is whether a deterministic bound proves fourth-node loss below initialization. Secondary decisions are strict loss reduction when the actual fourth readout is paired with the preceding features, and a positive quantitative lower bound on the pairing with the initial label direction. Also test how far bounded readout energy and the resulting bounds on feature changes exclude a one-third crossing for the original trajectory. Record any smaller certified intervals even if the primary test is inconclusive. Use the signed-four population enclosures and the initial Gaussian Gram matrices, exact readout update identities, Gaussian conditional moments, and outward arithmetic. Allow one deterministic computation and an identical replay, with corrections to the same enclosures and no parameter search. Stop at the fourth update and any following nodes reachable with the same energy bounds. The experimental crossing at late nodes supplies no coefficients or error bars.

## Original loss and selective readout moments

For the original width-limit trajectory, the fourth and fifth loss fractions satisfy
\[
  0.80077<L_4/L_0<1.235,\qquad L_5/L_0>0.40851.
\]
The first one-third crossing can therefore occur no earlier than node six. At the third node the existing prediction enclosure also implies a strict readout energy gain at the following update,
\[
  \|w_4\|_2^2-\|w_3\|_2^2>0.018374.
\]
Pairing the actual fourth readout with the initial features gives a loss fraction below 0.996, and pairing it with the third features gives a fraction below 0.99714. These two cross-time observations quantify how much signal is present in the fourth readout. Its loss with the simultaneous fourth features remains unresolved relative to initialization, and the terminal crossing remains open.

### A pointwise estimate on the label direction

Let the columns of $X$ be $e_1,e_2,(3/5,4/5)^\top$, let $y=(3,4,-5)^\top$, and let $d=3/20$. Use row blocks $Q_k=\tanh(A_k X)$, $H_k=W_kQ_k$, $V_k=\tanh H_k$, and $F_k=V_k^*w_k$. A block maps a data vector into a neuron field, its adjoint uses the normalized neuron inner product, and the limiting scalar inner product is expectation. Thus $L_k/L_0=\|y-F_k\|^2/50$. The middle operator is initially Gaussian with entry variance $1/n$ at width $n$, the input matrix has independent standard normal entries and $w_0=0$. All statements below are for width tending to infinity at fixed node. The Gaussian operator norm bound at initialization is $2+o_{\mathbb P}(1)$, as used in the earlier prefix estimates. The same normalized norm bounds can first be applied at finite width and then passed to the fixed-node law. [Signed-four certificate](signed-four.md) and [population identification](tp_history.md).

We use the following inequality for real $a,b,c$:
\[
 |3\tanh a+4\tanh b+5\tanh c|^2\le 38+6(a+b+c)^2.                         \tag{1}
\]
Reflection makes the weighted sum nonnegative, and rearranging $a,b,c$ in increasing order can only increase it at fixed sum. When $|a+b+c|\ge5$ the bound $12$ on the weighted sum suffices. If the smallest argument $a\le-2$, the sum is at most $9-3\tanh 2<6.11<\sqrt{38}$. In the remaining case all arguments lie in $[-2,9]$. The attached proof checks this real-variable inequality on boxes of side $1/64$ using the three upper endpoints for the increasing weighted sum. A cell with summed lower index $s$ in this dyadic grid has minimum absolute sum $\max(0,s,-s-3)/64$. Taking this minimum on the right of (1) verifies the full cell, including all boundaries. Monotonicity and the finite covering provide the error bound without estimating derivatives of the three-dimensional expression.

Put $e=(1,1,-1)^\top$. The exact lower-layer relation $p_3=(3p_1+4p_2)/5$ in each row of $AX$ gives $|Q_ke|\le1$ at every node. Indeed, if $p_1,p_2$ have unlike signs, $p_3$ lies between them. With like nonnegative signs $p_3\ge\min(p_1,p_2)$, while each activation is in $[0,1]$. Reflection covers the two negative signs. Applying (1) to $(H_{k,1},H_{k,2},-H_{k,3})$ and using $H_k e=W_kQ_k e$ proves that for $\|W_k\|_{\rm op}\le M_k$,
\[
       \|V_k y\|_2\le Y_k:=\sqrt{38+6M_k^2}.                                 \tag{2}
\]
This estimate preserves the sign conflict imposed by the input geometry.

### Applying the envelope at the fourth and fifth nodes

Write $r_k=y-F_k$, $B_k=w_k r_k^\top\odot(1-V_k^2)$ and $W_k=W_0+d\sum_{i<k}B_iQ_i^*$. Let $b=0.638104$, $q=\|Q_0\|_{\rm op}$, $\delta=0.030194$, $e_2=0.03214$, and $e_3=0.89999$. The signed-four proof gives $\|B_1\|_F\le b$, $\|B_i-iB_1\|_F\le e_i$ at nodes two and three, $\|Q_2-Q_0\|_F\le\delta$ and
\[
     \|Q_3-Q_0\|_F\le\delta_3:=3\delta+0.032754+3(0.77)(0.003176).
\]
Here the Frobenius norm is the root of the sum of column mean squares. Put $T=Q_0^*Q_0$ and $C=B_1^*B_1$. The Hilbert–Schmidt norm $\beta=\|B_1Q_0^*\|_{\mathrm{HS}}=\sqrt{\operatorname{tr}(CT)}$ is below $0.113602$. Direct integration of $B_1TB_1^\top$ under the three-dimensional initial top Gaussian gives its square. The cubature and tails for each of the nine $C$ entries carry the signed-four allowance $5\cdot10^{-6}$, and each $|T_{ij}|<0.4$, so $1.8\cdot10^{-5}$ encloses the total error in this grouped integral. The interval arithmetic also propagates the initial Gram entry uncertainties.

Since $B_0=0$, $Q_1=Q_0$, separating the six copies of $B_1Q_0^*$ in the three increments gives
\[
   M_4=2+d\{6\beta+e_2(q+\delta)+2b\delta
                   +e_3(q+\delta_3)+3b\delta_3\}<2.28638                       \tag{3}
\]
when the upper enclosure is used for $\beta$. For the next increment, every row $Q_4$ has at least one wrongly signed or zero component relative to $(+,+,-)$, and also relative to $(-,-,+)$. This follows from the same linear relation of its preactivations. Thus for any three gates $0\le c_j\le1$, $|\sum_jy_j c_jQ_{4,j}|\le9$. Across any two neurons, the kernel of $B_4 Q_4^*$ consequently has absolute value at most $|w_4|(9+\sqrt3\|F_4\|)$. The Hilbert–Schmidt bound, $\|F_4\|\le\sqrt3\|w_4\|_2$, and $\|w_4\|_2<0.6312$ give
\[
     M_5=M_4+d(0.6312)(9+3(0.6312))<3.31779.
\]
Equations (2) and (3) yield $Y_4<8.32858$ and $Y_5<10.20031$.

To control the fifth readout use the simultaneous update
$w_5=(I-dV_4V_4^*)w_4+dV_4y$. For a scalar neuron field $u$ of unit RMS put $z=V_4^*u$ and $t=|y^\top z|$. Since $\|V_4\|_{\rm op}^2\le 3$ and $\|z\|^2\ge t^2/50$,
\[
 \|(I-dV_4V_4^*)u\|_2^2
 \le 1-d(2-3d)\|z\|^2\le1-d(2-3d)t^2/50 .
\]
Duality bounds $\|w_5\|_2$ by the maximum for $0\le t\le Y_4$ of
$0.6312\sqrt{1-d(2-3d)t^2/50}+dt$. This increases on $[0,8.33]$, since the derivative of the subtracted square-root contribution in magnitude is at most $0.6312d(2-3d)(8.33)/(50\sqrt{1-d(2-3d)(8.33)^2/50})<0.031$. It follows that $\|w_5\|_2<1.76882$.

At either node $y^\top F_k\le \|w_k\|_2Y_k<50$. Projecting $y-F_k$ onto $y/\sqrt{50}$ gives $L_k/L_0\ge(1-\|w_k\|_2Y_k/50)^2$. The upper bound at four uses $|y^\top F_4|\le0.6312Y_4$ and $\|F_4\|^2\le3(0.6312)^2$. The initial Gaussian Gram gives the first loss, the trained two-step certificate bounds the second, and the prediction enclosure below gives $\|F_3\|<0.094$. All three preceding losses exceed one third. [Two-step enclosure](trained-proof.md).

### Actual readout gain and cross-time predictions

Define $f_3=(0.0256,0.0238,-0.0377)^\top$ and $G=V_0^*V_0$. Converting the trial defect in signed-four to the actual prediction gives
\[
 \|F_3-f_3\|\le\eta:=0.04127+3d(0.000038+0.000218).
\]
Thus $F_3^\top r_3\ge y^\top f_3-\sqrt{50}\eta-(\|f_3\|+\eta)^2>0.05925$. The same source gives $\|w_3-3w_1\|_2\le0.018454$, with $w_1=dV_0y$. Consequently $\|V_3r_3\|_2\ge F_3^\top r_3/(3\|w_1\|_2+0.018454)$. Expanding $\|w_3+dV_3r_3\|_2^2$ proves the reported fourth readout gain. At unchanged third features the post-update residual is $(I-dV_3^*V_3)r_3$. Its square is bounded by
\[
 (\|y-f_3\|+\eta)^2-d(2-d\|V_3\|_{\rm op}^2)\|V_3r_3\|_2^2 .
\]
Here $\|V_3\|_{\rm op}\le\sqrt{\|G\|_{\rm op}}+3(0.039244)+0.095592$. Dividing by 50 yields the third-feature cross-time loss bound.

Finally, with $r_1=y-dGy$ the second actual readout is $w_2=dV_0(y+r_1)$. The trial fourth readout $a_4$ in signed-four satisfies $\|a_4-2w_2\|_2\le0.179732$. The true and trial readouts differ by at most $d\sum_{i=1}^3\|V_i\|_{\rm op}\|F_i-f_i\|$. The errors at the first two nodes are at most $0.000038$ and $0.000218$, and at the third are at most $\eta$. Using the preceding bound on $\|V_3\|_{\rm op}$ and $\|V_2\|_{\rm op}\le\sqrt{\|G\|_{\rm op}}+0.039244$ gives
\[
 \langle w_4,V_0y\rangle\ge 2d y^\top G(y+r_1)
  -(0.179732+\|a_4-w_4\|_2)\sqrt{y^\top Gy}>0.20982 .
\]
Since $\|V_0^*w_4\|^2\le\|G\|_{\rm op}(0.6312)^2<0.185$, expanding $\|y-V_0^*w_4\|^2/50$ gives the stated initial-feature loss fraction.

The [source](original-prefix-nov23.cpp) inherits the outward arithmetic and analytic Gaussian quadrature from the [trained certificate](trained-proof.md). Build with the indicated binary64 assumptions and no floating-point contraction. The [output](../../data/generated/coarse-euler-response-geometry/original-prefix-nov23.log) and [repeat](../../data/generated/coarse-euler-response-geometry/original-prefix-nov23.repeat.log) agree byte for byte.

~~~sh
g++ -std=c++17 -O3 -ffp-contract=off studies/coarse-euler-response-geometry/original-prefix-nov23.cpp -o /tmp/pde-original-prefix-nov23
/tmp/pde-original-prefix-nov23
~~~

### Follow-up decision fixed before evaluation

Test whether the existing signed and norm enclosures determine the sign of fourth-node fitting after the final Gaussian innovation has been retained. In the conditional fourth-row formula, test opposite candidate means with coordinates proportional to the initial scalar $V_0y$ and keep the genuine residual covariance. Use the fixed coefficient $7/20$ and the existing sixth-moment bound to enclose the signed scalar pairing. The decision requires both candidates to fit the quoted fourth-domain error bound, give strictly opposite loss signs, and put the adverse candidate outside the trial-defect radius 0.131. Such a result localizes a missing conditional mean, while a valid enclosure of the mean generated by the actual query would decide the original sign. Allow one interval calculation and replay of these same observables.

As an additional structural check before running the calculation, require the alternative mean to lie in the span of past transpose queries. Use the observable $S=(V_0y)\sum_{j=1}^3(1-V_{0,j}^2)/3$, and the fixed displacement coefficient $1/2$. Enclose the actual signed moment $\langle w_4,S\rangle$ by comparison to $2w_2$. The same scalar remainder test will report whether opposite fitting signs and the 0.131 discrepancy persist under this additional restriction.

### Conditioning the final forward query

The actual fourth readout has a positive projection on an observed backward query direction:
\[
 S=(V_0y)\frac13\sum_{j=1}^3(1-V_{0,j}^2)
   =\frac{1}{3d}\sum_{j=1}^3\frac{B_{1,j}}{r_{1,j}},
 \qquad \langle w_4,S\rangle>0.15225 .
\]
All three $r_{1,j}$ are nonzero by the initial Gram calculation. In the relaxed comparison below, the actual readout and the exact terminal innovation covariance are retained while the mandatory old-forward response is omitted. This comparison admits opposite fourth loss signs.

To isolate the missing information, let $P$ project onto the span of the past lower forward query columns $Q_0,Q_2,Q_3$. The last population query gives
\[
 H_{4,j}=m_j+\zeta_j,\qquad
 \operatorname{Cov}(\zeta_i,\zeta_j)=
 \langle(I-P)Q_{4,i},(I-P)Q_{4,j}\rangle .
\]
The jointly Gaussian innovation $\zeta$ is centered and independent of the previous upper-row variables, including $w_4$. Write $\sigma_j^2=\mathbb E\zeta_j^2$. As $Q_0+6(Q_2-Q_0)$ lies in the forward span, the fourth source estimate of signed-four gives
\[
    \sum_j\sigma_j^2\le \rho^2,
    \qquad \rho=0.859596+15(0.77)(0.003176)<0.897.
\]
The actual coefficients of $m_j$ can be specified directly. Write $a_l$ for the old orthonormal forward directions and $s_l$ for their returned upper images, and $b_m,t_m$ for the old orthonormal transpose directions and their returned lower images. Then the exact original mean is
\[
 m_j=\sum_l s_l\langle a_l,Q_{4,j}\rangle+
       \sum_m b_m\langle t_m,(I-P)Q_{4,j}\rangle+
       d\sum_{i=1}^3 B_i (Q_i^*Q_{4,j}).
\]
The last term includes the trained middle displacement. In this formula $b_m$ denotes an orthonormal scalar query direction, whereas $B_i$ denotes an unnormalized three-column backward block. For a standard scalar normal $Z$, set $g_\sigma(x)=\mathbb E\tanh(x+\sigma Z)$. The original prediction is exactly $F_{4,j}=\langle w_4,g_{\sigma_j}(m_j)\rangle$. Determining the signed pairings involving these actual coefficients remains open.

Here is a test of what is implied by the available scalar enclosures. Retain the exact past, $w_4$, the previous trial readout $a_4$, and the exact jointly Gaussian innovation $\zeta$. Set two alternative means
\[
    m_j^{\pm}=\pm c\,\operatorname{sign}(y_j) U .
\]
Use $(U,c)=(V_0y,7/20)$ or $(S,1/2)$. In the second case all alternative means lie in the actual old transpose-query span. This imposes only membership in that backward-query span. Both candidate means are bounded in every component. The true fourth source forces an additional old-forward Gaussian contribution excluded by these candidates. In fact, $Q_0+6(Q_2-Q_0)$ lies in the range of $P$, so the signed-four source estimate implies
\[
 \|P Q_4\|_F\ge \|Q_0\|_F-6\|Q_2-Q_0\|_F
                 -\|Q_4-Q_0-6(Q_2-Q_0)\|_F
 >\sqrt{3(0.3942944903)}-6(0.030194)-\rho>0.010 .
\]
Consequently at least one coefficient vector $(\langle a_l,Q_{4,j}\rangle)_l$ is nonzero. Each $s_l$ equals its own independent standard Gaussian plus a finite linear combination of earlier orthonormal upper transpose-query directions. The latter directions are linear combinations of bounded $B_i$ columns. The other two sums in the original mean formula are also bounded upper fields. Hence at least one component of the true conditional mean is the sum of a nondegenerate old Gaussian and a bounded field and is unbounded. This holds even when those terms are dependent.

The candidate tests retain selected signed readout moments, the true fresh covariance and the displayed total hidden and geometric error bounds. They omit the old-forward source constraint above and its coupling to the backward and trained coefficients. Neither candidate is an admissible fourth conditional mean under all known original constraints.

The scalar function $g_\sigma$ is odd, $|g_\sigma'|\le1$, and
\[
 g_\sigma'(0)=\mathbb E\operatorname{sech}^2(\sigma Z)
 \ge \mathbb E e^{-\sigma^2 Z^2}=(1+2\sigma^2)^{-1/2}.
\]
Here $2\log\cosh u\le u^2$ follows by integration of $\tanh u\le u$ for $u\ge0$. Also $\sup|\tanh'''|\le2$, since $\tanh'''x=(1-t^2)(6t^2-2)$ with $t=\tanh x$. Bounded real derivatives permit differentiation under the Gaussian integral. Taylor expansion at zero and Cauchy–Schwarz therefore give, for either $w=w_4$ or $w=a_4$ with $\langle w,U\rangle>0$,
\[
 \langle w,g_{\sigma_j}(cU)\rangle
 \ge c(1+2\sigma_j^2)^{-1/2}\langle w,U\rangle
       -\tfrac13 c^3\|w\|_2\|U^3\|_2,\qquad
 |\langle w,g_{\sigma_j}(cU)\rangle|
 \le c\|w\|_2\|U\|_2 .
\]
In averaging the lower bound with weights $|y_j|/12$, convexity and $\sum_j |y_j|\sigma_j^2/12\le 5\rho^2/12$ allow the common slope $(1+5\rho^2/6)^{-1/2}$. This uses the full variance budget only once. Denote the resulting weighted lower bound by $l_w$ and the single-coordinate upper bound by $u_w$. For $F^\pm_j=\langle w_4,g_{\sigma_j}(m_j^\pm)\rangle$, oddness gives
\[
 \frac{\|y-F^+\|^2}{50}\le 1-\frac{24l_{w_4}-3u_{w_4}^2}{50},
 \qquad
 \frac{\|y-F^-\|^2}{50}\ge 1+\frac{24l_{w_4}}{50}.
\]
For the prescribed fourth trial output $f_4=(0.0396,0.0422,-0.0679)^\top$, the adverse trial defect has norm at least $(y^\top f_4+12l_{a_4})/\sqrt{50}$ by projection on $y$.

The two choices obey the existing fourth hidden discrepancy bound. Indeed, with $H=H_0$ and $z=H_2-H$ from signed-four, the new innovation is independent of $H,z,U$. Thus
\[
 \|m^\pm+\zeta-H-6z\|_F
 \le \sqrt{(\sqrt{\operatorname{tr} T}+6\|z\|_F+c\sqrt3\|U\|_2)^2+\rho^2}.
\]
This is below 2.04 in both cases, inside the earlier $H_4-H-6z$ budget of approximately 2.264. Lipschitz continuity of tanh and the Taylor estimates in signed-four also put their fourth features inside its 2.298 extrapolation bound. For $e=(1,1,-1)^\top$ the signed preactivation norm is at most $\sqrt{(3c\|U\|_2)^2+3\rho^2}<1.785$ for both. In particular they obey the fourth signed preactivation bound $\|H_4 e\|_2<2.28638$ used in (2).

For the cubature, use $\|w_4-2w_2\|_2<0.1855$, $\|a_4-2w_2\|_2<0.179732$ and $\|a_4\|_2<0.6255$ from the preceding comparison. The new integrals are the three original-initialization moments $\langle 2w_2,U\rangle$, $\|U\|_2^2$, and $\|U^3\|_2^2$. In particular $\langle w_4,U\rangle\ge\langle 2w_2,U\rangle-0.1855\|U\|_2$. On the same radius-one complex coordinate disks as the previous initial top integrals, $|U|\le24$ and $|2w_2|<7.2$, using $|\tanh H_j|\le1$ and $|1-\tanh^2 H_j|\le2$. The trained-proof rule with $R=1$, panel length $1/2$ and dimension three has error prefactor below $1.72\cdot10^{-13}$ on the cube. On the real tail $|U|\le12$. These give per-integral allowances $2\cdot10^{-9},2\cdot10^{-9},4\cdot10^{-5}$, respectively. All integrands are even under simultaneous reflection.

| $U$ | Actual $\langle w_4,U\rangle$ lower bound | Favorable alternative loss fraction upper bound | Adverse alternative loss fraction lower bound | Adverse alternative $\|D_4\|$ lower bound |
|---|---:|---:|---:|---:|
| $V_0y$ | 0.20966 | 0.98203 | 1.01969 | 0.16059 |
| $S$ | 0.15225 | 0.98568 | 1.01638 | 0.14920 |

The table establishes insufficiency only for the relaxed tests specified above. In particular it gives no counterexample after enforcing the nonzero old-forward Gaussian contribution, the actual coefficients of that contribution, or its source coupling to the backward drift. Whether all currently known original constraints imply a fourth loss decrease or $\|D_4\|\le0.131$ remains open.

The [conditional-moment source](original-prefix-nov23.conditional.cpp) uses the same compiler and flags as above. The [interval output](../../data/generated/coarse-euler-response-geometry/original-prefix-nov23.conditional.log) and [repeat](../../data/generated/coarse-euler-response-geometry/original-prefix-nov23.conditional.repeat.log) agree byte for byte.
