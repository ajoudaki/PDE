# Fitting the constant label on an equilateral triple

Let $x_1,x_2,x_3$ be unit planar vectors with pairwise inner products $-1/2$. Choose any signs $\epsilon_\ell\in\{-1,1\}$ and any $s>0$. For inputs $\epsilon_\ell x_\ell$ and labels $\epsilon_\ell s$, oddness of the network in each input identifies its loss, including all parameter derivatives, with the loss on the unsigned triple with constant label $s$. A linear predictor cannot fit this triple because $\sum_\ell x_\ell=0$.

The argument uses the deterministic fixed-step width limit of the original network at each finite iteration. Its scalar ascent bounds hold at finite width. The loss convention is $\frac16\sum_\ell(F_\ell-s)^2$.

## Identification of the scalar dynamics

For parameters $A,W,w$ of sizes $n\times 2,n\times n,n$, let
$$
 u_\ell=Ax_\ell,\quad q_\ell=\tanh u_\ell,\quad z_\ell=Wq_\ell,\quad
 v_\ell=\tanh z_\ell,\quad F_\ell=n^{-1}w^\top v_\ell .
$$
Write bars for averages over the three examples and $\langle a,b\rangle_n=a^\top b/n$, with associated norm $\|a\|_n$. The scalar $f=\bar F=\langle w,\bar v\rangle_n$ has mobility-scaled gradient $(\bar v,H,G)$ in parameter order $(w,W,A)$, where
$$
 b_\ell=w\odot\tanh'(z_\ell),\qquad c_\ell=W^\top b_\ell,\qquad
 H=n^{-1}\overline{b_\ell q_\ell^\top},\qquad
 G=\overline{(c_\ell\odot\tanh'(u_\ell))x_\ell^\top}.
$$
One scalar ascent step adds $\delta(\bar v,H,G)$ to these parameters. Its adaptive clock sets $\delta=h(s-f)$ at the beginning of the step.

Every input permutation is induced by an orthogonal transformation of the plane. Gaussian initialization is invariant under that transformation, and original vector GD is equivariant since the labels are equal. Its deterministic width-limit output therefore has equal components at each fixed iteration.

To identify the finite-step width-limit scalar recursion with the original, initialize the two finite networks identically. Track differences of $w$ in $\|\cdot\|_n$, of $W$ in operator norm, and of each column of $A$ in empirical measure. They vanish initially. For a fixed finite horizon, $\|w\|_\infty,\|W\|_{\rm op}$ remain bounded in probability in both networks. Indeed $v,q$ have sup norms at most one, the residual is bounded by $s+\|w\|_\infty$, and each middle update is a sum of three scaled rank-one terms with overall operator norm bounded by $h(s+\|w\|_\infty)\|w\|_\infty$. The initial Gaussian middle matrix has operator norm at most $8$ with probability tending to one. Indeed a $1/4$-net of the unit sphere has size at most $9^n$ by the disjoint-ball volume bound. Its maximal absolute bilinear form is at least $\|W_0\|_{\rm op}/2$ by approximation of both singular vectors. Each fixed bilinear form is $N(0,1/n)$, so $\Pr(\|W_0\|_{\rm op}>8)\le2\cdot9^{2n}e^{-8n}$. Assuming the tracked differences vanish in probability at one step, boundedness of tanh turns the first-layer differences into vanishing differences of $q_\ell$ in $\|\cdot\|_n$. Thus differences of $z,v,b,c$ vanish in this norm. The three original residual components differ from their mean by $o_P(1)$ by symmetry of their deterministic limit. The residual means of the two systems differ by $o_P(1)$ by the readout and feature bounds. Substitution in the updates gives the inductive claims for $w,W$. For $A$, products of derivative differences vanishing in empirical measure and vectors $c_\ell$ bounded in $\|\cdot\|_n$ vanish in empirical measure, by truncation of the second factor. This gives fixed-step output agreement in probability.

The initial squared norm $\|\bar v_0\|_n^2$ has a positive limit $\beta$. For a standard planar Gaussian $a$, define $Q_\ell=\tanh(a^\top x_\ell)$. The covariance $E[QQ^\top]$ is permutation invariant. Its constant eigenvalue is positive because $\sum_\ell Q_\ell$ is nonzero at $a=x_1$, where it equals $\tanh(1)-2\tanh(1/2)$. Its other eigenvalue is positive because $Q_1-Q_2$ is nonzero there. Both tests persist on an open set. The empirical first-layer feature Gram converges to this positive definite matrix. Conditionally on the first layer the rows of $z$ are independent Gaussian triples with this empirical covariance. Hence $\|\bar v_0\|_n^2$ tends in probability to $\beta=E[(\overline{\tanh Z})^2]>0$, where $Z$ is Gaussian with covariance $E[QQ^\top]$. Its positive-orthant event has positive probability.

## Positivity of macroscopic ascent

Consider an arbitrary scalar ascent clock partition of length at most $L$, with steps $0\le\delta_k\le d$. On $\|W_0\|_{\rm op}\le B$, constants $C_L$ depend only on $L,B$ and the fixed inputs and may increase between inequalities. Summing the updates gives $\|w\|_\infty\le L$, $\|W\|_{\rm op}\le B+L^2$, and $\|c_\ell\|_n\le C_L$. Each step changes $w,q_\ell,z_\ell,v_\ell,b_\ell,c_\ell$ in $\|\cdot\|_n$, $W$ in operator norm, and each column of $A$ in $\|\cdot\|_n$, by at most $C_L\delta_k$. This follows by substitution first in the parameter updates, next in $q,z,v$, and finally in $b,c$, using bounded tanh derivatives. In particular $|\Delta f|\le C_L\delta_k$.

Taylor expansion of the outer tanh gives
$$
 \Delta f=\delta_k\|\bar v\|_n^2+\delta_k\|H\|_F^2+
 \overline{\langle c_\ell,\Delta q_\ell\rangle_n}
 +O(C_L\delta_k^2).
$$
Indeed $\Delta z_\ell=(\Delta W)q_\ell+W\Delta q_\ell+(\Delta W)\Delta q_\ell$. Pairing the first term with $b_\ell$ gives $\delta_k\|H\|_F^2$ after averaging, and the second gives the displayed pairing with $c_\ell$. The outer tanh remainder is bounded using $\|w\|_\infty\|\Delta z_\ell\|_n^2$. All crossed terms are $O(C_L\delta_k^2)$.

For $M>0$, let $J$ contain the first-layer neuron indices at which $|c_{j\ell,k}|$ exceeds $M$ at some time and input. The normalized norm of the coordinatewise maximum for each input is bounded by $\|c_{\ell,0}\|_n+\sum_k\|\Delta c_{\ell,k}\|_n\le C_L$. Consequently $|J|/n\le C_L/M^2$. For indices outside $J$, Taylor expand the inner tanh and use $\|\Delta u_\ell\|_n\le C_L\delta_k$ to obtain
$$
 \overline{\langle 1_{J^c}c_\ell,\Delta q_\ell\rangle_n}
 =\frac{\delta_k}{n}\sum_{j\notin J}\|G_{j,:}\|_2^2
 +O(C_L M\delta_k^2).
$$
For $j\in J$, sum by parts in time. On each subinterval of grid indices $[a,b]$, boundedness of $q$ gives
$$
 \left|\sum_{k=a}^{b-1}\langle 1_Jc_{\ell,k},q_{\ell,k+1}-q_{\ell,k}\rangle_n\right|
 \le \sqrt{|J|/n}\left(2\max_k\|c_{\ell,k}\|_n+\sum_k\|\Delta c_{\ell,k}\|_n\right)
 \le C_L/M .
$$
Summing the one-step formula and taking $M=d^{-1/2}$, for $0<d\le1$, gives on every subinterval
$$
 f_b-f_a\ge \sum_{k=a}^{b-1}\delta_k\|\bar v_k\|_n^2-C_L\sqrt d .
 \tag{1}
$$
The readout also gives exactly
$$
 \|w_{k+1}\|_n^2-\|w_k\|_n^2
 =2\delta_k f_k+\delta_k^2\|\bar v_k\|_n^2 .
 \tag{2}
$$

## Bounded residual clock and all later physical times

Take partitions with $d\to0$ covering a fixed $[0,L]$ and initial states satisfying $\|W_0\|_{\rm op}\le B$, $\|\bar v_0\|_n\ge b>0$, $w_0=0$. Linear interpolation of $f,\|w\|_n^2,\|\bar v\|_n$ gives uniformly bounded equicontinuous families. Subsequences converge uniformly to Lipschitz limits $p,U,V$. Passing (1) and (2) to arbitrary subintervals and using $|f|\le\|w\|_n\|\bar v\|_n$ yields
$$
 p'\ge V^2,\qquad U'=2p,\qquad p^2\le UV^2
$$
almost everywhere. The last inequality holds everywhere. Choose a small $t_0\in(0,1)$ using the bounds on $[0,1]$, so that every limit has $V(t)\ge b/2$ on $[0,t_0]$. Then $p(t_0)\ge t_0 b^2/4$, $U(t_0)>0$, and $\sqrt{U(t_0)}\le t_0$ since $\|w\|_\infty\le t$. Subsequently $p$ and $U$ are positive, and
$$
 (p/\sqrt U)'=U^{-1/2}(p'-p^2/U)\ge0,\qquad
 p'\ge p^2/U\ge b^4/16.
$$
Choose $L>t_0+16(s+1)/b^4$. Every such limit has $p(L)>s+1$. By compactness there is a uniform mesh threshold below which no partition that stays at $f\le s$ can reach $L$. For a final step passing $L$, interpolate at $L$ and use the $C_{L+1}d$ bound.

Apply this conclusion to $\delta_k=h(s-f_k)$. Until reaching clock $L$, the one-step estimate yields $|\Delta f|\le C_{L+1}h(s-f)$ when $f<s$ and $\delta_k\le1$. Choose $h$ with $hC_{L+1}<1$ and $h(s+L)\le1$. Induction gives $f<s$ up to and including a potential first crossing of clock $L$, since $|f|\le\|w\|_\infty\le L$ before that crossing. The mesh is bounded by $h(s+L)$. For sufficiently small $h$ the crossing is therefore impossible. At every iteration the residual stays positive, and $\sum_k h(s-f_k)\le L$, so $f_k\to s$ for each fixed such $h$.

For $\eta>0$, decrease the mesh threshold so $C_L\sqrt{h(s+L)}<\eta/2$. If $s-f_k\ge\eta$, (1) gives $s-f_j\ge\eta/2$ at every earlier step $j$. Thus $kh\le2L/\eta$. All $kh>2L/\eta$ have residual in $[0,\eta)$ uniformly in all eligible widths and initial states. Gaussian initialization satisfies the initial bounds with probability tending to one for $B=8$ and $0<b<\sqrt\beta$. Fixed-step proxy identification transfers this estimate to the original signed vector system in the width-first quantifiers.

## Local vector contraction near a checkpoint with a tangent gap

This part applies also to nonsymmetric triples. Let $r_\ell=y_\ell-F_\ell$ and $R=(\overline{r_\ell^2})^{1/2}$. Each original vector update uses the same formulas as above with $h$ in place of $\delta$ and a factor $r_\ell$ inside each example average. The readout and middle gradient contributions are
$$
 Q(r)=\|\overline{r_\ell v_\ell}\|_n^2+
 \left\|n^{-1}\overline{r_\ell b_\ell q_\ell^\top}\right\|_F^2 .
$$
Assume that at a checkpoint $R=R_0$ is small, $\|w\|_\infty,\|W\|_{\rm op}$ are bounded, and $Q(a)\ge\lambda\overline{a_\ell^2}$ for every real triple $a$, for a given $\lambda>0$. The constants below are uniform under these conditions for inputs in a bounded set. The same statement applies if these bounds hold with probability tending to one as width increases at the checkpoint.

For a block of $N=\lceil1/h\rceil$ consecutive updates, until the accumulated length $\sum hR_k$ reaches a fixed small radius, the updates give
$$
 \|\Delta w\|_\infty+\|\Delta W\|_{\rm op}
 +\max_\ell(\|\Delta q_\ell\|_n+\|\Delta z_\ell\|_n+
 \|\Delta v_\ell\|_n+\|\Delta b_\ell\|_n+\|\Delta c_\ell\|_n)
 +\max_\ell|\Delta r_\ell|\le C hR_k .
$$
The quadratic form $Q$ changes by at most a constant times this path length in operator norm, since all feature norms are bounded and the Frobenius norm of $bq^\top/n$ is $\|b\|_n\|q\|_n$. Choose the radius so the gap remains at least $\lambda/2$. If $R_*$ denotes the residual norm at the start of a block, the increment bounds give $cR_*\le R_k\le CR_*$ on that block by iteration of factors $1\pm Ch$. Thus the length of the whole block is at most $CR_*$ if it stays within the radius. These estimates hold on a block stopped at first exit as well, with slightly enlarged bounds for its last step.

Set $E=R^2/2$. In a single step $-\Delta E=\overline{r_\ell\Delta F_\ell}-\overline{(\Delta F_\ell)^2}/2$. The outer feature expansion used in (1) yields
$$
 -\Delta E=hQ(r)+\overline{\langle r_\ell c_\ell,\Delta q_\ell\rangle_n}
 + O(C h^2R_*^2)
$$
for $R_*\le1$. The outer tanh and crossed terms are $O(h^2R_*^3)$ after multiplication by $r$, and the squared-output increment is $O(h^2R_*^2)$.

On this block use the same exceptional set $J$ defined by the magnitudes of $c$, with threshold $M$. The increment bounds give $|J|/n\le C/M^2$. Outside $J$, the inner tanh expansion summed over examples produces the nonnegative squared norm of the mobility-scaled first-layer gradient restricted to those rows, times $h/n$. The summed Taylor error over the block is bounded by $CMhR_*^3$, since each step has coefficient size $CMR_*$ and $\|\Delta u_\ell\|_n\le ChR_*$. On $J$, the vectors $r_\ell c_\ell$ have endpoint norms and total $\|\cdot\|_n$ variation bounded by $CR_*$. This follows from $\sum|\Delta r_\ell|\le CR_*$, bounded norms of $c_\ell$, and $\sum\|\Delta c_\ell\|_n\le CR_*$. Summation by parts bounds the exceptional contribution by $CR_*/M$. For $R_*>0$ choose $M=1/(R_*\sqrt h)$. The total error is at most $C\sqrt h\,R_*^2$. The case $R_*=0$ is stationary. The main loss decrease on a complete block is at least $h\sum_k(\lambda/2)R_k^2\ge c_\lambda R_*^2$. Hence for sufficiently small $h$ the end residual is at most $\rho R_*$ for some $\rho<1$ uniform in $h,n,R_*$. Starting sufficiently close ensures that $CR_0/(1-\rho)$ is smaller than the chosen path radius. Induction closes the stopping argument and gives geometric contraction, including the upper bound $C\rho^jR_0$ inside block $j$.

### Gap at symmetric fitting checkpoints

At a symmetric width-limit checkpoint with $f\ge c>0$ and bounded $\|w\|_\infty,\|W\|_{\rm op}$, the quadratic form $Q$ has a positive spectral gap uniform under these bounds. Symmetry here includes the permutation-invariant tangent Gram, by equivariance and the deterministic fixed-step limit of the finitely many empirical inner products in that Gram. The constant mode has readout energy $\|\bar v\|_n^2\ge f^2/\|w\|_n^2$. If transverse eigenvalues tended to zero, permutation invariance would force $\|v_i-v_j\|_n\to0$ and $\|b_iq_i^\top/n-b_jq_j^\top/n\|_F\to0$ for each pair. These statements concern width-limit empirical norms, or a diagonal sequence of finite-width checkpoints realizing them. Because $b_i=w\odot(1-v_i^2)$, the first convergence implies $\|b_i-b_j\|_n\to0$. Also $\|b_i\|_n$ is bounded below. At $\|z_i\|_n\le C$, the contribution of $|z_i|>D$ to $|\langle w,v_i\rangle_n|$ is at most $C\|w\|_\infty/D$. On the complementary set $\tanh'(z_i)\ge\operatorname{sech}^2(D)$. Since each output is at least $c$, taking $D$ large gives a fixed positive lower bound. The middle-feature convergence and this bound imply $\|q_i-q_j\|_n\to0$ for each pair by subtracting $(b_i-b_j)q_j^\top/n$. Rowwise $u_1+u_2+u_3=0$, so $\min_i q_i\le0\le\max_i q_i$. Thus $|q_i|$ is bounded entrywise by the sum of the three pairwise absolute differences. All $\|q_i\|_n$ tend to zero, hence so do $\|v_i\|_n\le\|W\|_{\rm op}\|q_i\|_n$ and the outputs, a contradiction.

Consequently the arbitrary-amplitude symmetric checkpoints above have a uniform gap once their common output reaches $s/2$. A nonsymmetric trajectory that reaches a checkpoint satisfying the gap and residual conditions fits by local contraction. To obtain a fixed neighborhood of perturbed datasets uniformly as $h\downarrow0$ via this argument requires robust finite-physical-time entry. Continuity at finite iteration for each fixed step size alone gives a neighborhood that can depend on step size.
