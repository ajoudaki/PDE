# Fitting while the third residual component dominates

For the three original inputs and simultaneous full-MSE Euler, a suitable cone about the third coordinate axis gives geometric decay of the residual until it exits the cone. The cone width, permissible step size, and rate are determined at entry. The argument controls the later readout, middle weights and first-layer displacement from the loss decrease itself.

## Statement

Let \(x_1=e_1,\ x_2=e_2,\ x_3=(3e_1+4e_2)/5\), \(y=s(3,4,-5)\), and \(s>0\). Both hidden layers have width \(n\). At one step define the three vectors of first preactivations, first activations, second preactivations, and second activations by

\[
 a_\alpha=Ax_\alpha,\qquad H_\alpha=\tanh a_\alpha,\qquad
 z_\alpha=WH_\alpha,\qquad T_\alpha=\tanh z_\alpha .
\]

Use \(\langle u,v\rangle_n=u^\top v/n\) and \(\|u\|_n=\sqrt{\langle u,u\rangle_n}\). The prediction and residual are \(f_\alpha=\langle w,T_\alpha\rangle_n\), \(r=y-f\), and \(R=\|r\|_2\). The loss is \(R^2/3\), the mobilities of \((A,W,w)\) are \((n,1,n)\), and \(\eta=2h/3\) for physical step \(h\). Define \(D(t)=1-\tanh^2t\) and use entrywise products in \(b_\alpha=w\odot D(z_\alpha)\), \(c_\alpha=W^\top b_\alpha\).

Consider any entry checkpoint of residual norm \(d\) with \(0<d<5s\). Subscript \(e\) denotes values there. Choose upper bounds \(p_0\ge\|w_e\|_n,\ Q_e\ge\|W_e\|_{\rm op},\ M_e\ge\|w_e\|_\infty\). One may also use a fixed upper bound \(d<5s\) on the entry residual throughout. In either case \(p_0>0\), since \(\|y\|_2>d\). Define

\[
 \begin{aligned}
 \gamma&=(5s-d)/2, &P&=p_0\exp(2d/\gamma),&
 \ell_*&=P-p_0,\\
 Q&=1+Q_e+\ell_*,&&&
 M&=M_e+2\sqrt3 P^2d/\gamma^2.
 \end{aligned}
\]

The following constants bound the finite Euler step:

\[
 Z_*=\sqrt3P(1+Q^2),\qquad
 E_*=3QP^3+M Z_*^2/2+\sqrt3Z_*,
 \qquad L_*=2\sqrt3 E_* d+(3+\sqrt3P Z_*)^2 .
\]

Choose a cone width \(\kappa>0\) and step \(\eta>0\) satisfying

\[
 \kappa\le(5s-d)/(20s),\qquad
 4\kappa Q^2P^2+\eta L_*\le\gamma^2/P^2.                 \tag{1}
\]

Positive choices always exist. For example one can allot half the right side of the second inequality to each term. At every step from entry through the first step **starting outside** the cone, exclusive, assume the starting residual belongs to

\[
 \sqrt{r_1^2+r_2^2}\le\kappa R.                           \tag{2}
\]

Equivalently, apply the following bound up to and including the first iterate outside (2), if there is one. After \(j\) such steps,

\[
 R_{e+j}\le d\exp[-j\eta\gamma^2/(2P^2)] .              \tag{3}
\]

Thus remaining in the cone guarantees fitting. The result allows both signs of the dominant residual. It establishes neither entry nor cone invariance for the Gaussian initialization.

## One exact Euler step

Use \(\delta\) for a simultaneous parameter increment and \(g_{\alpha\beta}=x_\alpha^\top x_\beta\). The actual updates at the start of a step are

\[
 \delta w=\eta\sum_\alpha r_\alpha T_\alpha,\quad
 \delta W=\frac{\eta}{n}\sum_\alpha r_\alpha b_\alpha H_\alpha^\top,\quad
 \delta a_\beta=\eta\sum_\alpha r_\alpha g_{\alpha\beta}
                       c_\alpha\odot D(a_\alpha).
\]

Let \(G_w=\|\delta w\|_n^2/\eta^2\), \(G_W=\|\delta W\|_F^2/\eta^2\), and \(g=G_w+G_W\). If (2) holds and \(R\le d\), then

\[
 \frac{|r^\top y|}{R}\ge 5s(\sqrt{1-\kappa^2}-\kappa),
 \qquad |r^\top f|\ge \gamma R .
\]

Here the first two labels have joint norm \(5s\), and \(\sqrt{1-\kappa^2}\ge1-\kappa\). The estimate for \(r^\top f=r^\top y-R^2\) follows from (1). Since \(r^\top f=\langle w,\delta w/\eta\rangle_n\), we have

\[
 G_w\ \ge\ \gamma^2R^2/\|w\|_n^2                       \tag{4}
\]

at every nonzero residual under consideration.

Suppose for this step that \(\|w\|_n\le P,\ \|W\|_{\rm op}\le Q,\ \|w\|_\infty\le M\). These start-of-step bounds will follow inductively. Write \(S_\beta\) for the vector \(\int_0^1 D(a_\beta+t\delta a_\beta)\,dt\). It obeys \(0\le S_\beta\le1\) and \(\delta H_\beta=S_\beta\odot\delta a_\beta\) exactly. Expanding the upper-layer output gives

\[
 \begin{aligned}
 r^\top\delta f={}&
 \eta g+
 \eta\sum_{\alpha,\beta}r_\alpha r_\beta g_{\alpha\beta}
 \langle c_\beta,S_\beta\odot c_\alpha\odot D(a_\alpha)\rangle_n
 +r^\top e .
 \end{aligned}                                             \tag{5}
\]

Indeed \(\delta z_\beta=W\delta H_\beta+\delta W H_\beta+\delta W\delta H_\beta\). In \(\delta f_\beta\), the terms \(\langle\delta w,T_\beta\rangle_n\) and \(\langle b_\beta,\delta W H_\beta\rangle_n\) sum against the residual to \(\eta g\). The term \(\langle b_\beta,W\delta H_\beta\rangle_n\) gives the displayed sum. Its diagonal terms are nonnegative for every actual lower-layer secant. The terms with index pair \((1,2)\) vanish. Using \(\|c_\alpha\|_n\le QP\), \(g_{13}=3/5,\ g_{23}=4/5\), the total possible negative contribution inside the sum is at most

\[
 2Q^2P^2 |r_3|(3|r_1|/5+4|r_2|/5)
 \le 2\kappa Q^2P^2 R^2.                                   \tag{6}
\]

The remainder contains \(\langle b_\beta,\delta W\delta H_\beta\rangle_n\), the scalar Taylor remainder \( \langle w,\delta T_\beta-D(z_\beta)\odot\delta z_\beta\rangle_n\), and \(\langle\delta w,\delta T_\beta\rangle_n\). The start-of-step bounds give

\[
 \|\delta W\|_F\le\eta\sqrt3P R,\quad
 \|\delta H_\beta\|_n\le\eta\sqrt3 QP R,\quad
 \|\delta w\|_n\le\eta\sqrt3 R,\quad
 \|\delta z_\beta\|_n\le\eta Z_* R .
\]

The last inequality uses \(\delta z_\beta=W\delta H_\beta+\delta W(H_\beta+\delta H_\beta)\) and \(\|H_\beta+\delta H_\beta\|_n\le1\). Since \(|D'|\le1\), Taylor's formula bounds the middle remainder by \(M\|\delta z_\beta\|_n^2/2\). Thus \(|e_\beta|\le\eta^2 E_* R^2\). Also

\[
 |\delta f_\beta|
 \le\|\delta w\|_n+\|w\|_n\|\delta T_\beta\|_n
 \le \eta(\sqrt3+PZ_*)R.
\]

Substituting (5) and (6) in \(R^2-R_+^2=2r^\top\delta f-\|\delta f\|_2^2\) proves

\[
 R^2-R_+^2\ \ge\
 2\eta g-\eta[4\kappa Q^2P^2+\eta L_*]R^2
 \ \ge\ \eta g,                                           \tag{7}
\]

where (1) and (4) give the last inequality. No upper bound on individual \(c_\alpha\) coordinates was used.

## Closing the norm estimates

Let \(\ell_j=\sum_{k=e}^{e+j-1}\eta\sqrt{g_k}\), the total length traveled by the upper two blocks in their joint training metric. The triangle inequality gives
\(\|w_{e+j}\|_n\le p_0+\ell_j\) and \(\|W_{e+j}\|_{\rm op}\le Q_e+\ell_j\). For each step where (7) was proved, (4) gives

\[
 R-R_+\ge \frac{\eta g}{2R}
 \ge \frac{\eta\sqrt g\,\gamma}{2(p_0+\ell_j)} .
\]

Therefore \(p_0+\ell_{j+1}\le(p_0+\ell_j)(1+2(R-R_+)/\gamma)\). Iteration using \(1+t\le e^t\) gives \(\ell_{j+1}\le p_0\exp[2(d-R_{e+j+1})/\gamma]-p_0\le\ell_*\). Moreover (7) and (4) yield \(R-R_+\ge \eta\gamma^2 R/(2P^2)\), hence

\[
 \sum_{k=e}^{e+j}\eta R_k\le 2P^2 d/\gamma^2,\qquad
 \|w_{e+j+1}\|_\infty
 \le M_e+\sqrt3\sum_{k=e}^{e+j}\eta R_k\le M .
\]

These bounds hold at entry with empty sums and propagate the assumptions of (5)–(7) to the next step whenever it starts inside the cone. From the same estimate for \(R-R_+\) follows (3). If \(R=0\), the following increments vanish.

## A sharper cone width from the checkpoint

The loss estimate can use differences between the three backward-field strengths. Set

\[
 A_*=2\sqrt3QP^3d/\gamma^2,\qquad
 B_*=\ell_*+M_e(\ell_*+Q_e A_*).
\]

In the induction above the total movement in \(\|A\|_F/\sqrt n\) through already accepted steps is at most \(A_*\), since each increment has norm at most \(\eta\sqrt3 QP R\). Consequently \(\|z_\beta-z_{\beta,e}\|_n\le\ell_*+Q_e A_*\). Splitting the variation in \(b_\beta\) into the readout variation and the change of its gate gives \(\|b_\beta-b_{\beta,e}\|_n\le B_*\). Define computable bounds

\[
 B_\beta=\min(P,\|b_{\beta,e}\|_n+B_*),\qquad
 C_\beta=\min(QB_\beta,\ \|c_{\beta,e}\|_n+
                   \ell_* B_\beta+Q_e B_*).
\]

They bound \(\|b_\beta\|_n,\|c_\beta\|_n\), respectively, at every start reached by the induction. The second bound also follows by expanding \(W^\top b_\beta-W_e^\top b_{\beta,e}\). In (1) one may therefore replace \(Q^2P^2\) by

\[
 C_3 \sqrt{(3C_1/5)^2+(4C_2/5)^2}.
\]

This follows directly by inserting the two participating field norms into (6). The alternative proof starts from the available checkpoint bounds and propagates them by the very same induction. For entry very close to fitting, \(\ell_*,A_*,B_*\) tend to zero at fixed \(s,p_0,Q_e,M_e\). The sharper cone coefficient is then at most the product formed from the measured root-mean-square backward fields. Even in this limit the unsharpened condition requires \(\kappa\le [400s^2(1+Q_e)^2]^{-1}+o(1)\) at fixed \(s,Q_e\), since \(p_0\ge|f_{e,3}|\ge5s-d\). As \(d\) approaches \(5s\) from below, the factor \(\exp(2d/\gamma)\) can make both allowances in (1) very small.

## Width and step quantifiers

The estimates are deterministic and independent of width given the displayed entry bounds. For fixed \(h\) and a finite entry step, strict width-first inequalities for the residual, entry bounds and the cone tests on a fixed finite prefix pass to large finite widths when their row moments converge. The initial middle matrix norm and the finite-history Frobenius norm of its updates can bound \(Q_e\); the finite residual history bounds \(M_e\). The optional improvement uses second moments of \(b_{\beta,e},c_{\beta,e}\). Applying the deterministic estimate on each fixed prefix then gives the same result after taking width to infinity first. If the limiting cone bound is attained on its boundary, first prove the estimates with slightly wider cone parameters still satisfying (1), or take limits of the one-step inequalities allowing vanishing additive errors on the fixed prefix.

For a family \(h\downarrow0\), bounded physical entry times, common strict entry bounds with \(d<5s\), and persistence in one admissible cone give a common physical decay rate in (3), since \(\eta=2h/3\). No data in this argument verify those entry or persistence conditions. The formulas determine which cone angles and step sizes a proposed checkpoint can support, with no subsequent smoothness or parameter-tail assumption.
