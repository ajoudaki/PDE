# A common readout over a training prefix and a lower-layer tail test

Consider the original inputs \(x_1=e_1,x_2=e_2,x_3=(3,4)/5\), labels \(y=(3,4,-5)^\top\), and simultaneous steps of size \(\eta=2h/3\) for the half-sum of squared errors. Write \(H_k=\tanh(A_k X)\), \(V_k=\tanh(W_kH_k)\), \(r_k=y-f_k\), where \(f_k=V_k^\top w_k/n\) and \(w_0=0\). Population row inner products below are expectations. Each finite prefix takes the width limit at its own \(h\).

## A single readout can interpolate at every node of a fixed prefix

For a fixed finite \(m\), concatenate the three upper features at all nodes in a single upper-row random vector \(v=(V_0,\ldots,V_m)\in\mathbb R^{3(m+1)}\). Here each \(V_k\) in a random tuple denotes the three values on one population row. For every \(a\in\mathbb R^3\) there is a bounded upper-row function \(g\) such that
\[
 \mathbb E[g V_k]=a,\qquad 0\le k\le m.
\]
The readout \(g\) is fixed across this whole prefix. Its least possible squared \(L^2\) norm equals \(b^\top S^\dagger b\), where \(S=\mathbb E[vv^\top]\), \(b=(a,\ldots,a)\) and the dagger denotes the Moore–Penrose inverse.

Here are the support details needed for the simultaneous assertion. The fixed-program two-sided Gaussian conditioning construction writes a collection of forward products of the initial matrix as an isonormal Gaussian field on their query vectors, plus linear combinations of earlier reverse query vectors on the upper row space. For each new forward input one projects it onto the span of earlier forward inputs. The orthogonal part contributes a fresh Gaussian of variance its squared normalized norm. Conditioning on earlier transpose calls adds a linear combination of their input vectors, with coefficients obtained by regression on their Gram matrix on its range. This gives the Gaussian covariance \(\mathbb E[H_{k,i}H_{\ell,j}]\) for all pairs of forward queries. The reverse construction exchanges upper and lower rows and its Gaussian innovations are independent of \(A_0\). On a fixed finite prefix the forward corrections are bounded row functions because the reverse inputs are gated readouts and the readouts have a deterministic supremum bound from their updates. The reverse corrections use bounded lower features. The learned middle increments are outer products of these same bounded fields. All correction bounds here may depend on the particular step and prefix.

Restrict all reverse Gaussian innovations to a bounded set of positive probability. The first parameter row then moves a bounded distance up to \(m\), uniformly in its initial two coordinates. In each of the three open initial cones containing \((1,1),(2,-1),(1,-2)\), respectively, send the initial row to infinity along its central ray. The corresponding constant tuples \((s,\ldots,s)\) belong to the support of the lower feature tuple, for
\[
 s=(1,1,1),\quad (1,-1,1),\quad (1,-1,-1).
\]
Indeed every neighborhood of a listed tuple contains all the lower trajectories on a sufficiently remote open ball of initial rows and the chosen reverse-noise event. These events have positive joint probability by independence. The three signs span \(\mathbb R^3\). The range of the second moment matrix of the lower tuple contains all \((a,\ldots,a)\), since its null vectors annihilate the support. This range is the support of the joint centered forward Gaussian. For any cube sign \(\sigma\), take an open neighborhood of \((t\sigma,\ldots,t\sigma)\) of fixed radius there. For sufficiently large \(t\) it puts the actual upper activations arbitrarily close to \((\sigma,\ldots,\sigma)\), even after all bounded corrections. Consequently \(b\in\operatorname{range} S\), and \(g=v^\top S^\dagger b\) gives the stated equations. Any other solution differs from this one by a function orthogonal to all entries of \(v\), proving minimality.

For \(a=y\), let \(C_m(h)\) denote this least norm. The exact trained readout update, with \(V_k\cdot r_k\) the scalar pairing on an upper row, gives
\[
 \|w_{k+1}-g\|_{L^2}^2-\|w_k-g\|_{L^2}^2
 =-2\eta\|r_k\|_2^2+\eta^2\mathbb E(V_k\cdot r_k)^2
 \le -\eta(2-3\eta)\|r_k\|_2^2 .
\]
In particular \(\eta(2-3\eta)\sum_{k=0}^m\|r_k\|_2^2\le C_m(h)^2\) for \(0<\eta<2/3\). This inequality allows arbitrary hidden updates once a common readout exists. A bound on \(C_m(h)\) independent of \(m\) would give convergence to zero for that individual fixed step. Finiteness for each prefix gives no rate in physical time or control uniform in the step.

The possible divergence of the stacked interpolation norm already occurs in a smooth finite-horizon example. Let \(Z_1,Z_2,Z_3\) be independent standard Gaussians and consider the prescribed features \(V_i(t)=\tanh(Z_i+t)\) on \(0\le t\le1\). Every constant sign corner has arbitrarily close common sectors of strictly positive probability over the whole continuum interval, by taking all three initial coordinates sufficiently far out. Thus each finite grid admits an exact bounded comparator by the support argument, and all pointwise Grams have a common positive lower bound. Nevertheless the least comparator norms for the original nonzero labels diverge on successively refined dyadic grids. Otherwise a subsequence of the comparators would converge weakly in \(L^2\) to some \(g\). Nested grids and continuity would give \(F_i(t)=\mathbb E[g\tanh(Z_i+t)]=y_i\) on \([0,1]\). For \(|\operatorname{Im}t|<\pi/2\), the function \(F_i\) is holomorphic because tanh is holomorphic there and uniformly bounded on each smaller closed strip, while \(g\) is integrable. The identity theorem makes \(F_i\) constant on the real line. Dominated convergence at the two ends gives \(y_i=\mathbb E g=-\mathbb E g\), which contradicts \(y_i\ne0\). These features serve as a counterexample to the inference from common tails and time regularity to a bounded exact comparator. The approximate comparator below has a different norm guarantee.

## A sector estimate requiring no independence of the reverse fields

For a lower row let \(a_k\in\mathbb R^2\) be its weights and let \(c_{k,i}\) be the same row of \(W_k^\top(w_k\odot(1-V_{k,i}^2))\). The lower update is exactly
\[
 a_{k+1}-a_k=\eta\sum_{i=1}^3 r_{k,i}c_{k,i}D(a_k\cdot x_i)x_i,
 \qquad D(u)=\operatorname{sech}^2u .
\]
Fix a physical horizon \(T\), and define a nonnegative random variable for one lower row by
\[
 B_T=\sum_{k<\lfloor T/h\rfloor}\eta\sum_{i=1}^3 |r_{k,i}c_{k,i}|.
\]
Choose a unit vector \(d\) on one of the three rays above, set \(s_i=\operatorname{sign}(d\cdot x_i)\), and put \(u=\min_i|d\cdot x_i|>0\). For \(R\ge 4/u\) the initial event \(a_0\in B(Rd,1)\) has probability at least \(\tfrac12 e^{-(R+1)^2/2}\) and starts with \(s_i a_0\cdot x_i\ge 3uR/4\). On its intersection with
\[
 B_T < (uR/16)e^{uR}
\]
every node up to \(T\) has \(s_i a_k\cdot x_i\ge uR/2\). Until the first possible exit, \(D(a_k\cdot x_i)\le 4e^{-uR}\). The full accumulated displacement, including the step to the candidate exit, is bounded by \(4e^{-uR}B_T<uR/4\). This proves the claim for simultaneous discrete updates.

Only the transpose reuse of the initial matrix requires a tail estimate here. To see this at finite width, let \(b_{k,i}=w_k\odot(1-V_{k,i}^2)\) and use normalized row inner products \(\langle v,v'\rangle=v^\top v'/n\). Summing the middle updates gives, as vector identities,
\[
\begin{aligned}
 (W_k-W_0)^\top b_{k,i}
   &=\eta\sum_{\ell<k,a} r_{\ell,a}\,H_{\ell,a}\langle b_{\ell,a},b_{k,i}\rangle,\\
 (W_k-W_0)H_{k,i}
   &=\eta\sum_{\ell<k,a} r_{\ell,a}\,b_{\ell,a}\langle H_{\ell,a},H_{k,i}\rangle .
\end{aligned}
\]
The readout supremum and residual bounds on \([0,T]\), obtained from the readout recursion below, bound every summand entry by \(C_T\eta\). Thus both learned-matrix contributions have uniformly bounded supremum norm, for all meshes on the fixed horizon. In particular \(B_T\) is bounded by a constant depending on \(T\) plus \(\sum_{k,i}\eta|r_{k,i}(W_0^\top b_{k,i})_{\rm row}|\). The analogous forward identity removes the learned matrix increments from the upper-tail test below up to an additive constant.

A direct unconditional upper-tail estimate for \(B_T\) can therefore supply a common lower sign event on the entire time grid. For instance, if for some \(p>0,L<\infty\),
\[
 \sup_{0<h<h_0}\mathbb E\exp[(B_T/L)^p]<\infty ,
\]
then Markov's inequality makes the excluded probability at most \(\tfrac14e^{-(R+1)^2/2}\) for sufficiently large \(R\), uniformly in \(h\). The same reasoning works with a bound on \(\mathbb E\exp[\alpha\log^2(1+B_T)]\) when \(\alpha u^2>1/2\). The resulting probabilities can be very small. Taking all three rays, enlarge \(R\) so each lower feature on its event differs from the indicated sign by at most \(1/6\) in every entry. With \(p_*\) the smallest of the three positive probability bounds, the population lower-feature Gram has smallest eigenvalue at least \(p_*/4\) at all nodes on the horizon. Indeed the three events are disjoint. The matrix of their conditional mean feature rows differs by operator norm at most \(1/2\) from the matrix of three signs, which has singular values \(2,2,1\). Jensen's inequality on the three events gives the bound.

## One Gaussian shift controls the whole upper history

Suppose the three disjoint lower events just constructed each have probability at least \(p_*>0\) uniformly in \(h\), and their features stay within \(1/6\) coordinatewise of the indicated signs on the time grid. Let \(\Sigma\) be the three-by-three matrix with those signs as rows. For a desired upper cube sign \(\sigma\), put \(\beta=\Sigma^{-\top}\sigma\), and let \(u=\sum_s\beta_s\mathbf1_{E_s}/\Pr(E_s)\) on the lower row space, with \(s\) indexing the three events. Then
\[
 \|u\|_{L^2}^2\le 3/p_*,
 \qquad \sigma_i\mathbb E[u H_{k,i}]\ge 1/2\quad\hbox{for every }k,i.
\]
Indeed \(\|\beta\|_2\le\sqrt3\) and the coordinate error against \(\Sigma^\top\beta=\sigma\) is at most \(\|\beta\|_1/6\le 1/2\).

Write \(\xi_{k,i}\) for the centered forward Gaussian component and \(z_{k,i}\) for the actual upper preactivation on one row. On a fixed physical horizon, the quantity
\[
 D_T=\sup_h\sum_{i=1}^3\left(\|H_{0,i}\|_{L^2}+
             \sum_{k<\lfloor T/h\rfloor}\|H_{k+1,i}-H_{k,i}\|_{L^2}\right)
\]
is finite over sufficiently fine meshes. The readout update and \(\|r_k\|_2\le\|y\|_2+\sqrt3\|w_k\|_\infty\) first bound \(w\) and \(r\) on \([0,T]\). The middle updates then bound the operator norm of \(W\), given the bounded initial Gaussian operator norm with probability tending to one. The lower update and the unit Lipschitz bound of tanh give an \(O_T(h)\) bound for every displayed increment before and after the fixed-program width limit. By the covariance identity for \(\xi\) and the triangle inequality, \(\mathbb E\max_{k,i}|\xi_{k,i}|\le D_T\).

For \(t>0\), shifting the isonormal Gaussian by \(tu\) increases every signed component \(\sigma_i\xi_{k,i}\) by at least \(t/2\). The event \(\max_{k,i}|\xi_{k,i}|\le2D_T\) has probability at least \(1/2\). Its translate has unshifted probability at least \(\tfrac14\exp(-3t^2/p_*)\). To see this, restrict the shift to the finite-dimensional span of the lower query fields, where it has norm at most \(t\|u\|_{L^2}\). The translated Gaussian density relative to the original Gaussian has second moment at most \(\exp(t^2\|u\|_{L^2}^2)\). Cauchy–Schwarz applied to the translated event gives the claimed bound. In particular, with \(l>0\), it suffices to find one \(t>4D_T+2l\) with
\[
 \sup_h\Pr\!\left(\max_{k,i}|z_{k,i}-\xi_{k,i}|>t/2-2D_T-l\right)
 \le \tfrac18 e^{-3t^2/p_*}.
\]
Then every chosen \(\sigma\) has probability at least \(\tfrac18 e^{-3t^2/p_*}\) of satisfying \(\sigma_i z_{k,i}\ge l\) throughout the horizon. A uniform tail bound \(C\exp(-a x^q)\), \(a>0,q>2\), for the displayed maximum suffices by increasing \(t\). These are sufficient tests on the actual correction including the trained middle increments. They allow dependence between that correction and \(\xi\).

For three such upper sign events with mass at least \(p\) each, write \(\delta=1-\tanh l<1/3\). The same conditional-mean argument gives the pointwise lower bound \(p(1-3\delta)^2\) on the readout Gram. There also exists a single comparator \(g_\delta\) of norm at most \(\|y\|_2/\sqrt p\) with prefix error \(\max_k\|\mathbb E[g_\delta V_k]-y\|_2\le 3\delta\|y\|_2\). Use the three weighted indicators as in the lower construction, now with coefficients \(\Sigma^{-\top}y\). In the readout energy identity this adds at most \(6\eta\delta\|y\|_2\|r_k\|_2\) to the right side on each step.

In particular put \(\lambda_T=p(1-3\delta)^2\). The finite-window descent and capture estimates give the original all-later-step conclusion if at one fixed \(T\) these uniform-in-mesh sector bounds satisfy
\[
 \sqrt{50}\exp[-(2/3)T\lambda_T]<
 \frac{\lambda_T}{\sqrt{3+2(4+\sqrt{50T/3})^2}} .
\]
Indeed the readout-plus-middle Gram dominates the readout Gram at each node. Its integrated gain on \([0,T]\) is at least \(T\lambda_T\) in the lower limit. The middle operator norm at entry has upper limit at most \(4+\sqrt{50T/3}\) using the initial Gaussian bound and the finite-window energy estimate. The strict inequality supplies slack in the capture criterion. For example, a sequence of fixed physical horizons tending to infinity with \(T\lambda_T/\log T\to\infty\) suffices, since then \(1/\lambda_T\le T\) eventually and the exponentially small left side beats \(T^{-3/2}\). The only limit sent through the finite-window energy estimates is mesh refinement on each separate fixed horizon. [Finite-window estimates and capture theorem](triplet_window.md)

Even a uniform Gaussian tail bound on an unrestricted correction can be insufficient. Given a fixed nonsingular three-dimensional centered Gaussian \(\xi\), take \(z_N=\xi-\operatorname{clip}(\xi,-N,N)\) coordinatewise. The correction is bounded at each \(N\) and has uniform Gaussian tails. All sign corners belong to the activation support at each \(N\), while \(\mathbb E[\tanh(z_N)\tanh(z_N)^\top]\to0\) by dominated convergence. This example concerns estimates based on marginal tails alone.

## Finite moments and finite-prefix positivity do not imply the lower-sector estimate

The lower update with externally prescribed reverse fields gives a counterexample to an inference using only those two measurements. Start with exactly the bivariate Gaussian lower law, hold \(r=(3,4,-5)\) fixed, use \(\eta=1/N\), and choose \(M_N\uparrow\infty\). With \(E_N=\{\|a_0\|_2\le M_N\}\), prescribe
\[
 c_{k,1}=-\frac{a_{0,1}\mathbf1_{E_N}}{3D(a_k\cdot e_1)},\qquad
 c_{k,2}=-\frac{a_{0,2}\mathbf1_{E_N}}{4D(a_k\cdot e_2)},\qquad
 c_{k,3}=0 .
\]
Then \(a_k=(1-k/N)a_0\) on \(E_N\), and \(a_k=a_0\) elsewhere, through \(k=N\). Each prefix has bounded drives in row supremum norm and retains the three simultaneous sign sectors because its exterior Gaussian tail is frozen. The integrated drive through \(N\) is bounded by \(2\|a_0\|_2 e^{2\|a_0\|_2}\), hence has every finite moment uniformly in \(N\). Yet the endpoint first-feature Gram has operator norm at most \(3\Pr(E_N^c)\longrightarrow0\). The construction prescribes the reverse fields. It establishes the insufficiency of the two lower-layer measurements; occurrence on the initialized training trajectory is a separate question.

Nor does multiplying a bounded adaptive vector by an initial Gaussian transpose automatically preserve Gaussian tails. For example, choose a mean-square-integrable row function \(g(a_0)\) with a lognormal tail, form its row vector \(g\) at finite width, and let \(b=\tanh(W_0g)\). Conditional on \(g\), each Gaussian row of \(W_0\) splits into its component along \(g\) and an independent orthogonal part. Writing \(t=W_0g\), this gives
\[
 W_0^\top b
 =g\,\frac{\sum_i t_i\tanh t_i}{\|g\|_2^2}
 +(I-P_g)\widetilde W^\top b
\]
in conditional law given \(g,t\), with \(\widetilde W\) a fresh initial Gaussian matrix and \(P_g\) the Euclidean projection onto \(g\). In the one-row limit the first coefficient is \(\mathbb E[Z\tanh Z]/\mathbb E[g(a_0)^2]>0\) for \(Z\sim N(0,\mathbb E[g(a_0)^2])\). The second term has an independent Gaussian limit of variance \(\mathbb E[\tanh^2 Z]\); the removed projection has normalized mean square \(O(1/n)\). Thus the reverse field inherits the lognormal tail although \(|b|\le1\). This illustrative query uses an unbounded input \(g\), whereas actual forward queries are bounded lower features. Excluding such feedback in a uniform limit of many bounded queries needs an estimate on their causal combination.

For the initialized training problem the uniform tail of \(B_T\) above remains unproved. A lower sign-sector estimate alone would also leave the upper response and the size of the finite-window contraction to control.
