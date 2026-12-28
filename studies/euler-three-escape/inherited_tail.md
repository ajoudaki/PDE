# Propagating errors from a finite population reference

Consider the original scale-one tanh triplet, with inputs \(e_1,e_2,(3e_1+4e_2)/5\), target \(y=(3,4,-5)^\top\), Gaussian lower initialization, and zero initial readout. A single finite reference transcript gives a computable bound on the distance to **every finer initialized population Euler computation**, through any fixed physical time \(T\). The reference can use a coarse mesh or a finite bank of queries. The bound carries the error already present at every checkpoint. Its size depends on the tails measured on the reference. No useful numerical upper bound for the scale-one entrance time is certified here.

## A comparison using only the reference tails

Use the common Gaussian population action \(W_0\) for the original program and the reference, as in the [subsequential construction](overlap_limit.md). At parameters \(\theta=(A,D,w)\), the middle action is \(W=W_0+D\). With \(\phi=\tanh\), \(g=\phi'\), define

\[
 H_i=\phi(Ax_i),\quad Z_i=WH_i,\quad V_i=\phi(Z_i),\quad
 r_i=y_i-\langle w,V_i\rangle,\quad
 b_i=w g(Z_i),\quad c_i=W^*b_i.
\]

Inner products are expectations on the indicated upper or lower row space. The original Euler velocity \(F=(F_A,F_D,F_w)\) has components

\[
 F_A=\tfrac23\sum_i r_i c_i g(Ax_i)x_i^\top,\quad
 F_D=\tfrac23\sum_i r_i b_i\otimes H_i,\quad
 F_w=\tfrac23\sum_i r_i V_i .
\]

Here \(b\otimes H\) sends \(u\) to \(b\langle H,u\rangle\). Let \(d(\theta,\bar\theta)=\|A-\bar A\|_2+\|D-\bar D\|_{\rm HS}+\|w-\bar w\|_2\), using row RMS and Hilbert–Schmidt norms. Write \(\|\cdot\|_\Sigma\) for this same sum on increments.

Suppose both states satisfy \(\|W\|_{\rm op}\le B\), \(\|w\|_\infty\le M\), and \(\max_i |r_i|\le S\), with \(B\ge1\). Put

\[
 k_z=B,\quad k_b=1+M\|g'\|_\infty B,\quad
 k_r=1+MB,\quad k_c=M+B k_b .
\]

Differences of \(H_i,Z_i,V_i,b_i,r_i,c_i\) are bounded respectively by \(1,k_z,k_z,k_b,k_r,k_c\) times \(d=d(\theta,\bar\theta)\), in RMS or absolute value for the residual. For example \(Z_i-\bar Z_i=(D-\bar D)H_i+\bar W(H_i-\bar H_i)\). For \(c_i-\bar c_i\) use the analogous adjoint difference and \(\|b_i\|_2\le M\). Set

\[
 C=2\{ k_r+S k_z+ k_rM+S(k_b+M)+ k_r BM+S k_c\}.
\]

At the reference define the lower fields \(p_i=(2/3)\bar r_i\bar c_i\). For any deterministic cutoffs \(R_i\ge0\), let

\[
 L=C+\|g'\|_\infty\sum_i R_i,
 \qquad q=\sum_i\|(|p_i|-R_i)_+\|_2.
\]

Then

\[
 \|F(\theta)-F(\bar\theta)\|_\Sigma\le Ld+q.                 \tag{1}
\]

Indeed, expanding the rank-one and readout terms costs at most the first four terms in \(C\) times \(d\). In the lower block, split \(r_i c_i-\bar r_i\bar c_i=(r_i-\bar r_i)c_i+\bar r_i(c_i-\bar c_i)\). This gives the last two terms in \(C\). The remaining lower term has multiplier \(p_i\) times the gate difference. Its part with multiplier clipped at \(R_i\) costs at most \(R_i\|g'\|_\infty d\). Its excess costs at most \(\|(|p_i|-R_i)_+\|_2\) because both gates lie in \([0,1]\).

Uniform elementary choices of \(B,M,S\) exist for the entire original family up to \(T+1\). The initialized population action has norm at most two. The update gives \(\|w_{k+1}\|_\infty\le (1+2h)\|w_k\|_\infty+2h\|y\|_1/3\), and then \(S=\|y\|_\infty+M\) suffices. The middle speed is at most \(2SM\), so \(B=2+2(T+1)SM\) suffices. The total speed is at most \(V=2S(1+M+BM)\). For another reference, enlarge these bounds to include its nodes.

## A finite certificate for all finer meshes

Fix reference times \(0=t_0<\cdots<t_J=T\), increments \(d_j=t_{j+1}-t_j\), and parameter states \(\bar\theta_j\) on the common Gaussian carrier. Over segment \(j\) take the constant velocity \(v_j=(\bar\theta_{j+1}-\bar\theta_j)/d_j\). At each departing reference node compute

\[
 e_j=\|v_j-F(\bar\theta_j)\|_\Sigma,\qquad u_j=\|v_j\|_\Sigma,
\]

and \(L_j,q_j\) from (1), allowing separate cutoffs for each input and node. A coarse original Euler reference has \(e_j=0\). For a projected or mean-matrix reference, \(F(\bar\theta_j)\) uses the restored original matrix. Its exact same-state discrepancy can be obtained from the [finite-bank conditional formula](overlap_bank.md), including the fresh reverse field.

Let \(a_0\) bound the initial distance. For \(j=0,\ldots,J-1\) calculate

\[
 a_{j+1}=e^{L_jd_j}a_j
  +\frac{e^{L_jd_j}-1}{L_j}(q_j+e_j)
  +\frac{e^{L_jd_j}-1-L_jd_j}{L_j}u_j .                        \tag{2}
\]

For every original Euler mesh \(h\downarrow0\), the limsup of the distance at the node nearest \(t_j\) to \(\bar\theta_j\) is at most \(a_j\). To see this, linearly interpolate the original and reference parameter paths. At a time \(t\) in reference segment \(j\) the distance of their **departing nodes** is at most their current interpolated distance \(E(t)\) plus \(Vh+u_j(t-t_j)\). The derivative of a norm is bounded above almost everywhere by the norm of the derivative. Applying (1) to the two departing states gives

\[
 E'(t)\le L_j E(t)+q_j+e_j+L_j[Vh+u_j(t-t_j)] .
\]

Integrating the inequality gives (2) and an additional \(Vh(e^{L_jd_j}-1)\) per segment. There are finitely many reference segments at fixed \(T\). Taking \(h\downarrow0\) removes these terms and the at-most-\(Vh\) mismatch with an original node. This calculation allows arbitrary alignment of the two meshes.

All tail terms are single-transcript quantities. At each node of a fixed original Euler program the Gaussian source representation writes the initial adjoint action as a centered Gaussian plus a finite deterministic linear combination of past and current forward operands \(H_i\). Each operand is bounded by one. The trained adjoint action is also a finite deterministic combination of earlier \(H_i\). Hence each \(p_i\) is a Gaussian plus a bounded shift that can depend on that Gaussian. For a reference restoring an omitted matrix block, the conditional formula gives the same property when its banks consist of training queries. The finite forward projections use bounded forward operands, and images of the finite reverse operands consist of bounded shifts plus finitely many Gaussian sources. Dependence between shift and source causes no problem for a tail upper bound. Constants for a fixed transcript may depend on all its response coefficients.

The terminal test is explicit. Write \(a=a_J\), \(B_*\ge\|\bar W_J\|_{\rm op}\), \(m_*=\max(1,B_*)\), \(n_*=\max(1,\|\bar w_J\|_2m_*)\), and let \(\bar\mu\) be the least singular value of the three reference upper feature columns as a map from \(\mathbb R^3\) to upper-row \(L^2\). Use the restored features in these quantities. Each endpoint feature difference costs at most \(m_*d\) and each prediction difference at most \(n_*d\), by expanding around the reference matrix and readout. Thus if \(\bar\mu>\sqrt3m_*a\) and

\[
 (\|\bar r_J\|+\sqrt3 n_*a)\sqrt{3+2(B_*+a)^2}
  < (\bar\mu-\sqrt3m_*a)^2,                                     \tag{3}
\]

the strict [entrance theorem](triplet_window.md) applies to all sufficiently fine initialized programs. Indeed the operator-norm difference of the three columns is at most \(\sqrt3m_*d\), and the middle operator norm is at most \(B_*+d\). Strictness absorbs the limsup in (2).

## A time-averaged sufficient tail bound for mesh convergence

A weaker condition than uniform subGaussian tails suffices to propagate vanishing mesh error. At the nodes of a coarse **original** Euler polygon of maximal step \(\delta\), take numbers \(K_{ij}>0\) satisfying

\[
 \mathbb E e^{|p_{ij}|/K_{ij}}\le2,\qquad
 K_j=\sum_{i=1}^3 K_{ij}.
\]

Zero fields can be omitted. Markov's inequality and integration of the tail give \(\|(|p_{ij}|-R)_+\|_2\le2K_{ij}e^{-R/(2K_{ij})}\). At a comparison distance \(0<s\le1\), choose \(R_i=2K_{ij}\log(1/s)\) in (1). Thus the velocity difference is at most

\[
 [C+cK_j]\,s\log(e/s),\qquad c=2\max(1,\|g'\|_\infty).
\]

The same expression at any larger \(s\le1\) bounds it, by monotonicity. For a comparison with an original mesh \(h\), the departing-node distance is bounded by \(s(t)=E(t)+V(h+\delta)\). With identical initialization, integration up to the first \(s=1\) gives

\[
 s(t)\le e\exp\left[
 -\log\!\frac{e}{V(h+\delta)}
 \exp\!\left(-CT-c\sum_j d_jK_j\right)\right].                  \tag{4}
\]

Indeed \(s'\le(C+cK_j)s\log(e/s)\), so \(\log(e/s)\) decreases at most at the proportional rate \(C+cK_j\). If the right side of (4) is below one, continuity excludes a first crossing. Consequently a sequence of coarse original transcripts with \(\delta\downarrow0\) for which

\[
 \log(1/\delta)\exp\!\left(-c\sum_j d_jK_j\right)
   \longrightarrow\infty                                          \tag{5}
\]

proves uniform Cauchy convergence of all original meshes through \(T\) on their common Gaussian carrier. For each accuracy first choose one such coarse polygon and then compare every \(h\le\delta\) to it in (4). In particular a uniform bound on the *time integral* of exponential-tail scales suffices. Condition (5) pertains to the residual-weighted lower backfields of the original coarse transcripts. The fixed-program Gaussian representation proves finiteness of each \(K_{ij}\). Its finite-program constants have yet to be controlled as \(\delta\downarrow0\). A bound establishing (5) through physical time two and a reference satisfying the fitting test (3) both remain open.

## Failure of uniform continuity on a bounded set of finite-query states

For this triplet the original population gradient has no modulus of continuity depending only on upper bounds for readout supremum, middle operator norm, lower-weight RMS and residual. The counterexample uses the original Gaussian action and the actual three inputs and targets. The states in this construction are tests of a bound on parameter space. Their occurrence under initialized training is unproved.

Use the Gaussian decomposition \(W_0=U+L^*\) of the [common population action](overlap_limit.md). The forward Gaussian field \(Uu\) has variance \(\|u\|_2^2\). The reverse Gaussian fields \(Lq\) are jointly independent of the initial lower row. Choose an event \(E\) determined by that lower row with probability \(p\in(0,1)\), and put \(u=\mathbf 1_E/\sqrt p\). Independence and centering give \(L^*u=0\), so one forward query gives \(G=W_0u=Uu\sim N(0,1)\). At both states take \(D=0\) and \(w=\tanh G\). For \(\alpha=\mathbb E[G\tanh G]>0\), Gaussian regression against \(Uu\) gives \(U^*w=\alpha u\). In fact \(\mathbb E[(Uv)w]=\langle u,v\rangle\alpha\) for any lower \(v\), by the joint Gaussian law. The common test backfield is therefore

\[
 c=W_0^*w=\alpha u+Lw,\qquad
 \|\mathbf 1_Ec\|_2^2=\alpha^2+p\|w\|_2^2 .
\]

The reverse source \(Lw\) has mean zero even conditional on \(E\). In particular \(\mathbb E\exp(|c|/K)\ge(p/2)\exp[\alpha/(K\sqrt p)]\), by retaining \(E\cap\{Lw\ge0\}\). A common exponential-tail scale for these states is impossible.

Compare \(\bar A=0\) with \(A=\mathbf1_E e_1^\top\), at distance \(\sqrt p\). In the first state, \(H_i=V_i=0,\ b_i=w,\ r_i=y_i\), and \(F_A=0\) because \(\sum_i y_i x_i=0\). In the second, \(H_i=\phi(e_1^\top x_i)\mathbf1_E\), hence \(Z_i=\sqrt p\,\phi(e_1^\top x_i)G\). The bounded Lipschitz gates give \(r_i=y_i+O(\sqrt p)\), \(\|b_i-w\|_2=O(\sqrt p)\), and \(\|c_i-c\|_2=O(\sqrt p)\) since \(\|W_0\|\le2\). It follows in lower-row RMS that

\[
 F_A=\tfrac23\mathbf1_E c\left(\sum_i y_i g(e_1^\top x_i)x_i\right)^\top
          +O(\sqrt p).
\]

The sum has second component \(4[1-g(3/5)]>0\). Consequently the lower velocity difference has strictly positive limiting lower bound as \(p\downarrow0\). Both states have \(\|w\|_\infty\le1,\ \|W\|\le2,\ \|A\|_2\le1\) and uniformly bounded residual. The large velocity change comes from the response \(U^*w\) concentrating on the rare lower event. Establishing (5), or any uniform stability result on initialized trajectories, requires a property of the training history beyond these bounds.

The same witness permits smooth coordinate instructions. Let \(X\) be one initial lower Gaussian coordinate. Choose a smooth function \(v=v_\epsilon(X)\) between zero and one, supported in \(0<X<\epsilon\), equal to one on its middle third. Take \(u=v/\|v\|_2\) and \(A=v e_1^\top\). Write \(p=\Pr(0<X<\epsilon)\). The middle third has probability at least \(p/4\) for small \(\epsilon\), by continuity and positivity of the Gaussian density at zero. Each \(\|H_i\|_2\le\sqrt p\), so the errors in \(r_i,b_i,c_i\) still have order \(\sqrt p\). On the middle third, the same nonzero vector coefficient multiplies \(c=\alpha u+Lw\), and the RMS of \(c\) restricted there is at least \(\alpha/2\) since \(\|v\|_2\le\sqrt p\). Thus the lower velocity discrepancy persists with a bounded smooth root function at each separately fixed \(\epsilon\).

## Endpoint tests using the readout history

At node \(k\) of an original initialized Euler program, let \(V_k\) map a vector in \(\mathbb R^3\) to its linear combination of the three actual upper feature columns. Set \(G_k=V_k^*V_k\) and \(\eta=2h/3\). Thus \(0\preceq G_k\preceq3I\) and \(w_{k+1}=w_k+\eta V_k r_k\), with \(w_0=0\) and \(r_k=y-V_k^*w_k\). All tests below use these actual features, even if their trial coefficients come from a different computation.

**Pointwise endpoint error.** Choose trial residual vectors \(\rho_k\), form the upper field \(u_k=\eta\sum_{j<k}V_j\rho_j\), and define the trial defect \(d_k=y-\rho_k-V_k^*u_k\). Assume \(3\eta<2\). With \(z_k=w_k-u_k\) and \(e_k=r_k-\rho_k\), one has \(e_k=d_k-V_k^*z_k\) and \(z_{k+1}=z_k+\eta V_ke_k\). The matrix \(S_k=2I-\eta G_k\) is positive definite. Completing the square gives

\[
 \|z_{k+1}\|_2^2-\|z_k\|_2^2
 =\eta\,d_k^\top S_k^{-1}d_k
  -\eta(e_k-S_k^{-1}d_k)^\top S_k(e_k-S_k^{-1}d_k).
\]

Define \(A_N=\eta\sum_{j<N} d_j^\top S_j^{-1}d_j\). It may always be bounded above by \(\eta\sum_{j<N}\|d_j\|^2/(2-3\eta)\), using no measured same-time Gram. Summing the identity from \(z_0=0\) gives \(\|z_N\|_2^2\le A_N\). For every sample-space vector \(q\), Cauchy–Schwarz now gives

\[
 |q^\top(r_N-y+V_N^*u_N)|\le\sqrt{A_N\,q^\top G_N q}.
\]

This ellipsoid bound controls a specific endpoint even at a singular feature Gram. In particular \(\|r_N\|\le\|y-V_N^*u_N\|+\sqrt{3A_N}\). The contractions needed for \(d_k\) are \(V_k^*\sum_{j<k}V_j\rho_j\), one vector per time. The horizon enters through the time-weighted squared defects.

**Three temporal probes for the terminal Gram.** Choose matrices \(P_j\in\mathbb R^{3\times3}\) and let \(U_k=\eta\sum_{j<k}V_jP_j\), from \(\mathbb R^3\) to upper-row \(L^2\). If \(s_{\min}(V_N^*U_N)>0\), then

\[
 \lambda_{\min}(G_N)
 \ \ge\ \frac{s_{\min}(V_N^*U_N)^2}{\|U_N\|_{\rm op}^2}.
\]

Indeed \(\|U_N^*V_Nq\|\le\|U_N\|_{\rm op}\|V_Nq\|_2\). Besides the elementary upper bound \(\|U_N\|_{\rm op}\le\sqrt3\eta\sum_{j<N}\|P_j\|_{\rm op}\), one can use contractions of exactly the same form as the trial defects. Put \(D_j=I-P_j-V_j^*U_j\) for this calculation. Expanding \(U_{j+1}^*U_{j+1}\) and using \(G_j\preceq3I\) gives

\[
 U_N^*U_N\preceq
 \eta\sum_{j<N}\left[
 P_j+P_j^\top-P_j^\top D_j-D_j^\top P_j
 -(2-3\eta)P_j^\top P_j\right].
\]

The largest eigenvalue of this upper bound controls the denominator. Thus a vector of trial defects, its terminal contraction and a set of three upper probes suffice for the [finite entrance test](triplet_window.md) along with the middle operator bound there. All probes may be picked before checking the unknown original contractions.

**A target-specific window test.** A static upper-row comparator \(v\) gives an alternative for reaching a specified accuracy. For example, \(v\) may be a prescribed linear combination of the upper features saved at one time. Let \(a<b\) be Euler node indices. The update of \(\|w_k-v\|_2^2\), together with the identity \(y-V_k^*v=r_k+V_k^*(w_k-v)\), yields

\[
 (1-3\eta)\eta\sum_{k=a}^{b-1}\|r_k\|^2
 +\eta\sum_{k=a}^{b-1}\|V_k^*(w_k-v)\|^2
 \le\|w_a-v\|_2^2+\eta\sum_{k=a}^{b-1}\|y-V_k^*v\|^2 .
\]

Here the second-order Euler cost is \(\eta^2r_k^\top G_kr_k\le 3\eta^2\|r_k\|^2\). Fix physical times \(s<t\), and let \(ah\to s,\ bh\to t\). Along every realizing subsequence, the original loss converges uniformly to a nonincreasing loss by the [energy identity](overlap_limit.md). Its terminal squared residual is bounded by its own window average. Consequently a uniform upper limit below \(\varepsilon^2\) for

\[
 \frac{\|w_a-v\|_2^2}{\eta(b-a)}
 +\frac1{b-a}\sum_{k=a}^{b-1}\|y-V_k^*v\|^2
\]

implies an original squared residual below \(\varepsilon^2\) at the terminal physical time for every sufficiently small mesh. This individual accuracy test needs only the time-averaged prediction error of the fixed comparator and its initial distance from the trained readout. To reach arbitrary accuracy this way would require such certificates for every \(\varepsilon>0\). Exponential fitting from a single strict entrance instead uses the endpoint Gram test above. The needed original contracted moments around physical time two remain unverified.

### Explicit control of the omitted causal operator at physical time two

In a [realized limit](overlap_limit.md) write \(V(t)\) for the three feature columns and \(E(t)=\|r(t)\|^2/3\). Fix a physical grid partitioning \([0,T]\) into intervals \(I=[a,b]\). Let \(Q\) be the orthogonal projection onto the complement of the span of all upper feature columns at the grid points. Replacing \(V(t)\) by \((I-Q)V(t)\) in the causal readout equation omits precisely the integral operator with kernel

\[
 K(t,s)=\tfrac23\mathbf 1_{s<t} V(t)^*Q V(s) .
\]

If \(B_I\) bounds \(\|W(t)\|_{\rm op}\) on \(I\), then

\[
 \|K\|_{\rm HS}\le
 \frac{2}{3\sqrt2\,\pi^2}
 \sum_{I=[a,b]}(b-a)^2(3+2B_I^2)\,[E(a)-E(b)] .                 \tag{6}
\]

Here the Hilbert–Schmidt norm is for the operator on \(L^2([0,T];\mathbb R^3)\). To verify the derivative bound used in (6), apply the chain rule columnwise to \(V_i=\tanh(W H_i)\). The three terms \(\dot D H_i\) have combined RMS at most \(\sqrt3\|\dot D\|_{\rm HS}\), and the three terms \(W[g(Ax_i)\dot A x_i]\) have combined RMS at most \(\sqrt2 B_I\|\dot A\|_2\) since \(\|\sum_i x_ix_i^\top\|_{\rm op}=2\). The upper gate has absolute value at most one. Squaring the sum gives

\[
 \|\dot V(t)\|_{\rm HS}^2\le (3+2B_I^2)(\|\dot D(t)\|_{\rm HS}^2+\|\dot A(t)\|_2^2).
\]

The integral of the squared parameter speeds is at most the loss drop on \(I\). Also \(QV\) vanishes at both ends of \(I\). The Dirichlet interval inequality gives \(\int_I\|QV\|_{\rm HS}^2\le((b-a)/\pi)^2\int_I\|\dot V\|_{\rm HS}^2\). Indeed, the sine series of a scalar zero-endpoint \(H^1\) function has derivative energy weights \((j\pi/(b-a))^2\), \(j\ge1\). Expansion in an orthonormal basis of the separable row space and summation gives the stated vector-valued inequality. Finally \(\|V(t)^*Q V(s)\|_{\rm HS}^2\le\|QV(t)\|_{\rm HS}^2\|QV(s)\|_{\rm HS}^2\). Integration on \(s<t\) produces one half of the square of the full time integral. This proves (6).

The bound passes to the limsup on the original initialized Euler meshes, taking the nearest node to each fixed grid point. View the node columns as step functions in physical time. Along any realizing subsequence all their two-time overlaps converge uniformly. For clarity, let \(S_h\) be the Gram of the finite grid bank, and \(C_h(t)\) its cross Gram with the current three columns. Their pointwise projected Gram dominates \(C_h(t)^\top(S_h+\rho I)^{-1} C_h(t)\) for each \(\rho>0\). These regularized lower bounds converge uniformly to the corresponding limit, since \(\rho\) is fixed. Letting \(\rho\downarrow0\) recovers the actual limiting projected Gram, since the cross Gram vanishes in every null direction of the bank. Monotone convergence after integration shows that the limsup of the integrated *omitted* column energy is at most the limiting omitted energy. Integrating the own-mesh squared causal kernel over \(s<t\) (or retaining only earlier node rectangles) gives the same one-half upper bound as above. Every vanishing mesh sequence admits a realizing subsequence, so universal choices of \(B_I\) and the initial total loss budget give a bound for the whole family.

In particular at \(T=2\) every limit has \(B_I\le2+\sqrt{100/3}\), by the energy bound on the trained middle displacement and \(E(0)=50/3\). If the largest grid spacing is \(\Delta\), the resulting upper limit for \(\|K\|_{\rm HS}\) is less than \(98.60\Delta^2\), or \(0.089\) at spacing \(0.03\). This unconditional bound controls what the grid bank omits on the original fine meshes. The size and orientation of the resolved contractions still have to be established.

### A finite system using only time-averaged upper-feature Grams

A different choice of measurements eliminates all off-grid contractions at quadratic order for the **bin-mean residuals**. On a realized limit let the time bins \(I_j\) have lengths \(d_j\le\Delta\), and put \(\bar V_j=d_j^{-1}\int_{I_j}V(t)\,dt\). Given their finite block Gram, solve the causal three-vector system

\[
 F_j+\alpha\sum_{i<j}d_i\bar V_j^*\bar V_i F_i
      +\tfrac12\alpha d_j\bar V_j^*\bar V_jF_j=y,\qquad \alpha=2/3 .
\]

Let \(P\) denote bin averaging of time-dependent sample vectors, write \(F(t)=F_j\) on \(I_j\), and put \(S=\sqrt3\), \(D=(\int_0^T\|\dot V(t)\|_{\rm HS}^2dt)^{1/2}\), \(M=\alpha(S\sqrt T D+S^2)\). Then

\[
 \|Pr-F\|_{L^2_t}
 \le \Delta^2\|y\|\left(\frac{M^2\sqrt T}{\pi^2}
                              +\frac{\alpha SD}{\sqrt{30}}\right).          \tag{7}
\]

The estimate above for the derivative of \(V\) gives a universal \(D\le\sqrt{(3+2B^2)E(0)}\) for \(B=2+\sqrt{TE(0)}\).

For the proof now let \(K\) be the **full** causal integral operator, with kernel \(\alpha\mathbf1_{s<t}V(t)^*V(s)\), so \(r+Kr=y\). Both \(K\) and its adjoint map \(L^2_t\) into \(H^1_t\) with derivative norm at most \(M\). For \(K\), differentiate \(V(t)^*\int_0^t V(s)f(s)ds\); the integral is bounded in row RMS by \(S\sqrt T\|f\|_{L^2_t}\), while the other product-rule term is \(V(t)^*V(t)f(t)\). The adjoint uses \(\int_t^T\) and has the same bound. For any \(H^1\) time function, removing its bin mean costs at most \(\Delta/\pi\) times its derivative in \(L^2_t\), by the cosine expansion on each interval with the constant mode removed. Hence

\[
 \|PK(I-P)r\|_{L^2_t}
 \le(\Delta M/\pi)^2\|r\|_{L^2_t},
\]

using adjunction for the first factor and \(r=y-Kr\) for the second. The squared-loss identity bounds \(\sup_t\|r(t)\|\le\|y\|\).

On distinct bins \(PKP\) acts exactly by the stated finite off-diagonal blocks. Its block on \(I=[a,b]\) of length \(d\) has symmetric part \((\alpha d/2)\bar V^*\bar V\), by splitting the double integral on \(I^2\) into its two triangles. Its skew part is \(\alpha/(2d)\) times the integral over \(a<s<t<b\) of \(V(t)^*V(s)-V(s)^*V(t)\). The integrand norm is at most \(2S\int_s^t\|\dot V(u)\|_{\rm HS}du\). Integration over \(s,t\) and Cauchy–Schwarz in \(u\) give skew-block norm at most

\[
 \frac{\alpha S}{d}\int_a^b (u-a)(b-u)\|\dot V(u)\|_{\rm HS}du
 \ \le\ \frac{\alpha S d^{3/2}}{\sqrt{30}}
               \left(\int_I\|\dot V(u)\|_{\rm HS}^2du\right)^{1/2}.
\]

Applying this block to \(Pr\), squaring, multiplying by \(d\), and summing gives total norm at most \(\alpha S\Delta^2D\|y\|/\sqrt{30}\). The finite left-hand operator has inverse norm at most one in the bin-weighted norm. Indeed the quadratic form of its part beyond identity equals \(\alpha\|\sum_jd_j\bar V_jF_j\|_2^2/2\) for any trial vectors \(F_j\). Comparing its equation with the bin average of \(r+Kr=y\) proves (7).

On original Euler meshes use bin averages of the physical-time step functions. Their finite block Gram entries are double integrals of the two-time overlaps, so they converge to exactly the Gram used here along each realizing subsequence. Each diagonal solve has smallest eigenvalue at least one. Continuity therefore passes the finite system to the same limit, as do the actual bin-mean residuals. This proves the corresponding limsup estimate for all original fine meshes with the universal \(D\). Each required measurement is now a Gram entry of two bin averages of the actual upper features. Numerical or analytic enclosures of those entries at scale one are still needed.

## Necessary growth and cancellation at a first response singularity

Fix \(T<\infty\). At node \(k\) let \(\xi_{ki}\) and \(\zeta_{ki}\) be the forward and reverse Gaussian source slots for the original middle matrix and sample \(i\). Their covariance tables are respectively the lower feature and upper backward-operand overlaps. Use the [finite-program derivative convention](../../docs/03-local-population.qmd#sec-docs-global-nonlinear-l2953) with all deterministic coefficients frozen, including at singular source covariances. Define

\[
 a_{ki,sj}=\mathbb E\,\partial_{\xi_{sj}}b_{ki},\qquad
 A_{ki}^{\rm resp}=\sum_{s\le k,j}|a_{ki,sj}|,\qquad
 m_k=h\sum_{u<k,i}|r_{ui}|A_{ui}^{\rm resp}.
\]

There is a mesh-independent constant \(C_T\) such that at every node through \(T\),

\[
 A_{ki}^{\rm resp}\le C_T e^{2m_k},\qquad
 e^{-2m_k}-e^{-2m_l}\le 2C_T h\sum_{u=k}^{l-1}\|r_u\|_1
 \quad(k\le l).                                                    \tag{8}
\]

In particular, consider any sequence of rows with unbounded absolute sum, passing to a subsequence on which the sum tends to infinity and the physical time tends to \(\tau\le T\). Then \(m_l\to\infty\) at these endpoints. For each \(0\le t<\tau\), (8) implies

\[
 \liminf_{h\downarrow0} m_{\lfloor t/h\rfloor}
 \ge \tfrac12\log\frac{1}{2C_T R_T(\tau-t)},\qquad
 R_T=\sup_{h,k:kh\le T}\|r_k\|_1<\infty,
\]

where the lower limit is along the selected sequence. Thus any first finite-time divergence of the absolute rows entails at least logarithmic divergence of their residual-weighted time integral. A spike confined to its final time step cannot cause such divergence. The constants do not establish that the bounded-response interval includes physical time \(2\) or \(2.4\).

**Proof of (8).** Write \(\gamma=2/3\) and \(C_{ki,sj}=\mathbb E\,\partial_{\zeta_{sj}}H_{ki}\), which vanishes for \(s\ge k\). The exact finite program has

\[
 \begin{aligned}
 Z_{ki}&=\xi_{ki}+\sum_{s<k,j} f_{ki,sj} b_{sj},
 & f_{ki,sj}&=C_{ki,sj}+\gamma h r_{sj}\langle H_{ki},H_{sj}\rangle,\\
 c_{ki}&=\zeta_{ki}+\sum_{s\le k,j} d_{ki,sj} H_{sj},
 & d_{ki,sj}&=a_{ki,sj}
     +\mathbf1_{s<k}\gamma h r_{sj}\langle b_{ki},b_{sj}\rangle .
 \end{aligned}
\]

The residual, readout supremum and operand RMS norms have deterministic bounds depending only on \(T\). In particular \(\sum_{s,j}|d_{ki,sj}|\le A_{ki}^{\rm resp}+C_T'\) and \(|c_{ki}|\le|\zeta_{ki}|+A_{ki}^{\rm resp}+C_T'\) since \(|H_{sj}|\le1\).

Differentiate the lower Euler update in the single reverse slot \(\zeta_{sj}\). The derivative of the lower weight is zero through node \(s\) and has magnitude at most \(\gamma h|r_{sj}|\) at \(s+1\). At a later node \(u\), the reverse-field derivative is bounded by \(\sum_{v,l}|d_{ui,vl}|\) times the running maximum of the magnitudes of the lower-weight derivatives. This uses \(|g|\le1\) and \(\|x_i\|=1\) in differentiating \(H_{vl}\). Differentiating the lower gate adds at most \(\|g'\|_\infty |c_{ui}|\) times the same maximum. Thus from \(u\) to \(u+1\) the running maximum is multiplied by at most one plus

\[
 2(m_{u+1}-m_u)+C_T'h
     +\gamma h\|g'\|_\infty\sum_i |r_{ui}|\,|\zeta_{ui}|,
\]

using \(\gamma(1+\|g'\|_\infty)\le2\). Bound the product by the exponential of the sum. The expectation of the exponential of the last sum, over all steps up to \(T\), is bounded uniformly. Indeed its time/sample weights have bounded total mass, so convexity reduces the bound to Gaussian exponential absolute moments with uniformly bounded variances. Consequently

\[
 |C_{ki,sj}|\le C_T' h|r_{sj}|e^{2(m_k-m_s)} .
\]

The trained term of \(f\) satisfies the same bound after increasing \(C_T'\). This explicit difference \(m_k-m_s\) is important in the upper equation.

At each upper node let \(z_k'\) and \(b_k'\) bound, uniformly in the upper row and sample, the sums of absolute derivatives of its \(Z\) and \(b\) in all forward slots. These bounds are finite at each fixed program by the causal recursion and bounded readout. The direct source has derivative sum one. Differentiating the memory, the accumulated readout update, and \(b_{ki}=w_k g(Z_{ki})\), gives

\[
 z_k'\le1+C_T' h\sum_{s<k}\|r_s\|_1e^{2(m_k-m_s)}b_s',
 \qquad
 b_k'\le C_T'z_k'+\gamma h\sum_{s<k}\|r_s\|_1 z_s' .
\]

For example, take the two bounds to be the actual maxima in sample and essential suprema on the row space. Multiply both inequalities by \(e^{-2m_k}\). In the first the memory exponential cancels; in the second use \(m_s\le m_k\). Substitution of the first into the second bounds the sum of the two rescaled quantities by \(C_T''\) plus \(C_T''h\sum_{s<k}\|r_s\|_1\) times their respective past values inside the sum. Discrete Grönwall now gives \(b_k'\le C_T e^{2m_k}\), and the sum of absolute expected derivatives is bounded by \(b_k'\). Finally,

\[
 e^{-2m_k}-e^{-2m_{k+1}}
 \le 2 e^{-2m_k}(m_{k+1}-m_k)
 \le 2 C_T h\|r_k\|_1.
\]

Summation proves (8). Its scalar comparison allows finite-time divergence once the integrated right-hand side exceeds the initial value one. The loss identity bounds the integrated squared parameter speeds; it supplies no estimate of \(m_k\) closing this comparison on the requested time interval.

There is an additional necessary cancellation on any diverging sequence of rows. Divide each row \(a_{ki,sj}\) by \(A_{ki}^{\rm resp}\) and place that signed mass at \((sh,j)\) in \([0,T]\times\{1,2,3\}\). The resulting signed measures have total variation one. Extract a weak-star limit \(\nu\) along a subsequence on which the lower two-time feature Gram converges uniformly to \(G^H\), using the [original mesh compactness theorem](overlap_limit.md). Then

\[
 \sum_{i,j}\iint G^H_{ij}(t,s)\,d\nu_i(t)\,d\nu_j(s)=0 .
\]

Indeed Gaussian integration by parts gives
\(\mathbb E[\xi_{vj}b_{ki}]=\sum_{s,l}\langle H_{vj},H_{sl}\rangle a_{ki,sl}\).
Multiply by \(a_{ki,vj}\) and sum. Cauchy–Schwarz on the upper Gaussian source combination shows \(\|\sum_{s,l}a_{ki,sl}H_{sl}\|_2\le\|b_{ki}\|_2\). After division by the diverging row sum this squared norm tends to zero. Uniform convergence of the Gram passes the integral to its continuous limit, since the two measures have bounded total variation and products of continuous one-time tests approximate continuous two-time tests uniformly. Thus a nonzero limiting signed mass must lie in the null space of the realized history Gram. A zero limiting mass permits rapid signed cancellation. The energy and covariance controls presently available do not exclude these possibilities.
