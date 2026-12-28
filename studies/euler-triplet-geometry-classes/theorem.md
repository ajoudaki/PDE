# All-scale fitting of a transitive set by the original two-layer population Euler updates

**Scope.** Let \(u_1,\ldots,u_m\in\mathbb R^d\) be distinct unit vectors, no two antipodal, and suppose a group of orthogonal transformations acts transitively on this finite set. Give the \(a\)-th example input \(x_a=\sigma_a u_a\) and target \(y_a=\sigma_a s\), where the \(\sigma_a\) are any signs and \(s>0\) is any fixed number. All examples have weight \(1/m\). The finite network has first preactivations \(Ax\), features \(q=\tanh(Ax)\), upper features \(v=\tanh(Wq)\), and output \(w^\top v/n\). Initially \(A_{ij}\sim N(0,1)\) and \(W_{ij}\sim N(0,1/n)\) independently and \(w=0\). All three blocks train simultaneously on mean squared loss, with physical step \(h\) and mobilities \(n,1,n\) in \(A,W,w\). Equivalently, for the maintained model with division by \(\sqrt d\), supply inputs \(\sqrt d\,x_a\).

Let \(\ell_K(h)\) be the limit in probability of training loss as \(n\to\infty\) for each fixed \(h\) and finite \(K\). **For every \(s>0\) there is \(h_0>0\) such that \(\ell_K(h)\to0\) as \(K\to\infty\) for each \(0<h\le h_0\).** For every \(\varepsilon>0\), there are width-independent \(h_*>0,T<\infty\) such that, for every constant \(0<h\le h_*\) and every finite integer \(K\) with \(Kh\ge T\), \(\ell_K(h)\le\varepsilon\).

In fact one can choose \(h_0\) independently of the accuracy and find finite \(C,c>0\) depending only on the data and \(s\) such that \(\ell_K(h)\le C e^{-cKh}\) for all \(0<h\le h_0\) and every finite \(K\). The constants in this fixed-step bound need not give the sharp rate under step refinement below.

There is a quantitative time bound in the fine-step limit. For a standard Gaussian row \(a\), let \(C_{ij}=\mathbb E[\tanh(a u_i)\tanh(a u_j)]\). For \(Z\sim N(0,C)\), set
\[
 \beta=\mathbb E\left[\left(\frac1m\sum_{a=1}^m\tanh Z_a\right)^2\right].
\]
Then \(\beta>0\). For every \(T\ge0\),
\[
 \limsup_{h\downarrow0}\ \sup_{\substack{K\ {\rm finite}\\Kh\ge T}}\ell_K(h)
 \ \le\ s^2 e^{-4\beta T}.                                      \tag{1}
\]
In particular any positive \(T\) for which the right-hand side is strictly below the desired absolute tolerance works once \(h_*\) is small enough. The proof gives no practical numerical lower bound for \(h_*\). Each supremum in (1) concerns population values already obtained separately from fixed finite programs.

## Symmetry and the finite-width scalar comparison

The network is odd in its input at every parameter state. Reversing an input and its target together preserves the entire training trajectory. Work with \(u_a\) and common target \(s\). The initialized network and the original update are equivariant in distribution under the transitive group. For fixed \(h,K\) the predictions have deterministic limits, hence their limits are all the same. The finite-program theorem used here takes independent Gaussian first-layer coordinates as roots, allows a single named middle Gaussian matrix and its transpose, and allows coordinate expressions built from sums, products, tanh and its derivatives, with normalized neuron averages as causal coefficients. The readout is a constant zero root, the tanh and derivative products are admitted, and each trained middle matrix is its initializer plus at most \(mK\) rank-one terms evaluated via neuron averages. Thus the theorem applies with the prescribed order of limits. [Fixed-program theorem and proof](../../docs/02-gaussian-reuse.qmd#thm-mfp-finite-derivative-program)

At finite width compare the network trained to minimize \((s-f)^2\), where \(f\) is its mean prediction across the \(u_a\). The limiting update agrees with that of the original loss at each fixed step, since all limiting residuals coincide. One can also couple the two finite systems at initialization, propagating readout RMS errors and middle operator errors tending to zero in probability, and first-weight row errors tending to zero in empirical measure. Bounded tanh turns the latter errors into vanishing feature RMS errors. Backward products in the first-weight update preserve convergence in measure because their unbounded factor has bounded empirical second moment in probability at that fixed step. This induction only uses fixed finite prefixes. The actual finite-width vector-training procedure is the one used in the experiments. [Coupling details](symmetry.md)

The initial signal is positive. If \(\sum c_i\tanh(a u_i)=0\) almost surely, continuity and full Gaussian support imply the identity for every \(a\). Choose a line \(a=t b\) for which \(|b u_i|\) are distinct and nonzero. Such a \(b\) avoids finitely many proper hyperplanes since the unit inputs are distinct and non-antipodal. By oddness, absorb the signs into the coefficients. Taking \(t\to+\infty\) first shows the sum of those coefficients is zero. Use \(1-\tanh(\lambda t)=2e^{-2\lambda t}(1+o(1))\) for \(\lambda>0\); the smallest \(\lambda\) with a nonzero coefficient would have an uncancelled term. Thus \(C\) is positive definite. The upper Gaussian has positive probability in the strictly positive orthant, proving \(\beta>0\). Conditionally on the initial first weights, the upper rows are iid Gaussian with covariance the empirical lower Gram. The law of large numbers, continuity of the Gaussian square root and boundedness of tanh imply that the squared RMS of their mean feature tends in probability to \(\beta\). Also \(\|W_0\|_{\mathrm{op}}\le B\) with probability tending to one for a fixed \(B\), for instance \(B=10\) by the Gaussian tail and a \(1/4\)-net in both spheres. Work first with the deterministic scalar algorithm on such width-independent initial bounds.

## An interval inequality for simultaneous discrete updates

Write \(q_a=\tanh(Au_a)\), \(v_a=\tanh(Wq_a)\), \(\bar v=m^{-1}\sum_a v_a\), and \(f=w^\top\bar v/n\). A scalar update is ascent of \(f\) by its mobility-weighted gradient with clock increment \(\delta=2h(s-f)\). Allow arbitrary nonnegative clock increments temporarily. Put \(b_a=w\odot\tanh'(Wq_a)\), \(c_a=W^\top b_a\). The ascent directions in \(w,W,A\) are
\[
 \bar v,\qquad D_W=\frac1{mn}\sum_a b_a q_a^\top,\qquad
 D_A=\frac1m\sum_a[c_a\odot\tanh'(Au_a)]u_a^\top .
\]
Write \(\langle z,z'\rangle_n=z^\top z'/n\), and \(\|z\|_n^2=\langle z,z\rangle_n\).

On any artificial clock interval starting from initialization with total clock bounded by \(R\), \(\|w\|_\infty\le R\), \(\|W\|_{\rm op}\le B+R^2\). Consequently the RMS increments of \(q_a,v_a,b_a,c_a\), the increments of \(f\), and \(\|\Delta A\|_F/\sqrt n\) are each at most \(C_R\delta\). Indeed \(\|D_W\|_F\le R\), \(\|D_A\|_F/\sqrt n\le (B+R^2)R\); then use the Lipschitz bounds on tanh and its derivative, bounded \(w\), and the product rule for finite differences. Constants can depend on \(B,m,R\). They are uniform in width, mesh, and the initial first-layer weights.

For mesh \(d_0=\max_k\delta_k\le1\), every subinterval \([i,j]\) on this clock satisfies
\[
 f_j-f_i\ \ge\ \sum_{k=i}^{j-1}\delta_k\|\bar v_k\|_n^2-C_R\sqrt{d_0}.        \tag{2}
\]
Here is the step that permits unbounded first-layer backward coordinates. Taylor expansion at the upper layer gives the increment of \(f\) as
\[
 \delta\|\bar v\|_n^2+\delta\|D_W\|_F^2+
 \frac1m\sum_a\langle c_a,\Delta q_a\rangle_n+O_R(\delta^2).
\]
The upper remainder is bounded using \(\|w\|_\infty\|\Delta(Wq_a)\|_n^2\). The two product remainders pair bounded RMS factors each of order \(\delta\). Let \(J\) contain the neuron indices where some \(|(c_{a,k})_i|>M\) during the interval. The coordinatewise maximum has RMS bounded by the sum over samples of the initial RMS and all RMS increments of \(c_a\), hence \(|J|/n\le C_R/M^2\). On its complement Taylor-expand \(\Delta q_a\). Summing the linear terms over the samples gives the nonnegative quantity \(\delta\|1_{J^c}D_A\|_F^2/n\). The total Taylor charge there is at most \(C_R M\sum\delta^2\). On \(J\), sum the signed pairing by parts over steps. Since \(|q_a|\le1\), the two boundary terms and the total variation of the coefficients cost at most
\[
 \sqrt{|J|/n}\left(2\sup_k\|c_{a,k}\|_n+\sum_k\|\Delta c_{a,k}\|_n\right)
 \le C_R/M.
\]
Choose \(M=d_0^{-1/2}\). This proves (2). Every neuron participated in the exact Euler updates. [Independent discrete proof](regularity.md)

## Why a positive residual cannot persist

The squared readout norm \(Q=\|w\|_n^2\) obeys the exact identity
\[
 Q_{k+1}-Q_k=2\delta_k f_k+\delta_k^2\|\bar v_k\|_n^2.                  \tag{3}
\]
On a bounded artificial clock interval, take any sequence of partitions with mesh tending to zero and widths or initializations varying subject to the stated bounds. The piecewise-linear scalar curves \(f,Q,\|\bar v\|_n\) have uniformly bounded Lipschitz constants. On a convergent subsequence denote their uniform limits by \(p,U,V\), and write \(V(0)=b>0\). Equations (2) and (3), passed on every subinterval, and ordinary Cauchy–Schwarz give
\[
 p'\ge V^2,\qquad U'=2p,\qquad p^2\le U V^2 .
\]
The differential assertions hold almost everywhere. At short clock time \(\tau\), \(\|w-\tau\bar v_0\|_n\le C_R\tau^2\) at nodes by summing the readout updates, so \(\sqrt{U(\tau)}=b\tau+O_R(\tau^2)\). Also \(p(\tau)\ge b^2\tau-O_R(\tau^2)\). Thus \(p,U>0\) for \(\tau>0\), \(\liminf_{\tau\downarrow0}p/\sqrt U\ge b\), and
\[
 (p/\sqrt U)'=\frac{p'-p^2/U}{\sqrt U}\ge0 .
\]
It follows that \(p'\ge b^2\) on the entire artificial interval. This is an inequality for every subsequential scalar limit; a unique continuous parameter flow is unnecessary.

For good initializations take \(\|\bar v_0\|_n^2\ge\beta/2\). Choose \(R>2(s+1)/\beta+1\). For every sufficiently small physical \(h\), the adaptive clock can never reach \(R\). Indeed until a putative first crossing, \(\delta=2h(s-f)\le2h(s+R)\) and \(|\Delta f|\le C_{R+1}\delta\) ensure \(f<s\) by induction if \(2hC_{R+1}<1\). A sequence of finer and finer meshes reaching \(R\) would then give the preceding scalar limit with \(p(R)\le s\) and \(p(R)\ge R\beta/2>s\), a contradiction. A crossing step may be interpolated at \(R\); its overshoot in clock tends to zero. This compactness argument supplies one \(h_0>0\) for all good initializations (shrink it to include the endpoint). Hence \(\sum 2h(s-f_k)\le R\). The partial-sum bound and nonnegative residuals pass to every fixed population prefix. At any fixed admissible \(h\) the residuals are summable, and therefore tend to zero.

For the sharper physical-time bound, take vanishing meshes and initial RMS converging to \(\sqrt\beta\). On any fixed physical interval the piecewise-linear clock is uniformly Lipschitz. Extend the artificial trajectory beyond its needed prefix, if necessary, by arbitrary nonnegative steps of vanishing mesh to cover \([0,R+1]\). In every convergent subsequence, the limiting physical prediction is \(P(t)=p(\tau(t))\), and the physical clock obeys \(\tau'=2(s-P)\) by its discrete definition. The function \(p(\tau)-\beta\tau\) is nondecreasing. Its composition with the nondecreasing Lipschitz clock is nondecreasing. Thus \(P'\ge 2\beta(s-P)\) almost everywhere, and \(0\le s-P(t)\le se^{-2\beta t}\). Finally apply (2) from \(\lfloor T/h\rfloor\) to *any* later finite \(K\): the residual can increase over this interval by at most \(C_R\sqrt{2h(s+R)}\). This gives (1). To formalize width first, for any purported violating sequence \(h_j,K_j\) choose widths separately large enough at each **finite** pair so that the scalar proxy predictions at both \(K_j\) and \(\lfloor T/h_j\rfloor\) approximate their respective deterministic population predictions to within \(1/j\) on good initializations with initial signal converging to \(\beta\). The original population loss at \(K_j\) is the square of its common residual by the fixed-prefix identification. Fixed-program convergence supplies these choices. No rate uniform in \(K\) for a width approximation has been used.

## One step threshold for every accuracy

Here is the uniform tail argument. Before optimizing the cutoff in the proof of (2), on a subinterval with clock length \(H\le R\), maximum step \(d\le1\) and cutoff \(M\ge1\), that proof gives
\[
 f_j-f_i\ \ge\ \sum_{k=i}^{j-1}\delta_k\|\bar v_k\|_n^2
       -C_R\big[M^{-1}+(1+M)dH\big].                              \tag{4}
\]
All norms now have the global clock bound \(R\) just proved. Set \(\kappa=(s/(2R))^2\) and \(D=4/\kappa\). Start a stage with residual \(e=s-f_i>0\), and stop when the residual first reaches \(e/2\) or less, or the stage clock first reaches \(De\). Before the last step the stage clock is less than \(De\), so the Lipschitz bound on \(f\) gives \(s-f_k\le (1+C_RD)e=:A e\). Thus \(d\le2hAe\) and the terminal clock is at most \((D+1)e\) for small enough \(h\). Until stopping every step adds at least \(he\) to the clock, so there are at most \(\lceil D/h\rceil+1\) steps. The residual at every node of the stage is at most \(B e\) for \(B=1+C_R(D+1)\).

Choose \(e_0>0\) small enough that \(e_0\le1\) and \(B e_0\le s/2\). When \(e\le e_0\), \(f\ge s/2\) throughout the stage, hence \(\|\bar v\|_n^2\ge\kappa\) by Cauchy–Schwarz and \(\|w\|_n\le R\). In (4) take \(M=N/e\), with \(N\ge1\) large enough that \(C_R/M\le e/4\). Decrease \(h_0\) once so that \(C_R(1+M)d\le 2C_Rh_0 A(1+N)\le\kappa/2\). The stage clock cannot reach \(De\), since then \(f_j-f_i\ge (\kappa/2)De-e/4>e\), contradicting \(f_j<s\). Each stage therefore halves the residual within physical time \(D+2h_0\), and every intervening residual is bounded by \(B e\).

An initial stage with \(e\le e_0\) must occur by physical time \(R/(2e_0)+h_0\), since every earlier step with residual larger than \(e_0\) adds more than \(2he_0\) to the global clock. Iterating the halving argument gives an exponential upper bound on the squared residual with constants independent of \(h\). Before this initial stage the residual is at most \(s+R\), so the prefactor can be enlarged to cover every step. The bound transfers to each fixed finite population prefix as above. [Discrete halving argument with the half-loss convention](regularity.md#capture-from-a-small-residual)

## Relation to established results

The maintained book proves a related readout ratio inequality for a fixed-order closure in continuous time and treats a cyclic triple there. The new argument above works directly with the original, fully trained dense Euler updates, handles unbounded backward coordinates over an entire interval, and gives the width-first conclusion for each later finite step. The self-protection of a scalar readout is shared with the closure argument. [Closure inequality](../../docs/09-trainability.qmd#sec-fixed-closure-scalar-clock) · [Cyclic closure result](../../docs/12-three-sample-learning.qmd#sec-fixed-closure-cyclic-triples)

## Hard configurations covered

* **Mixed-sign planar triple.** Use the equilateral orbit and flip one input and its target. In coordinates \(x_1=(1,0)\), \(x_2=(-1/2,\sqrt3/2)\), \(x_3=(1/2,\sqrt3/2)=x_1+x_2\), the target is \(s(1,1,-1)\). Its projection onto homogeneous linear predictions is zero. All three examples contribute to the nonzero residual. The hidden update is genuinely active: on the first step \(w_1=2hs\bar v_0\); on the next step the squared middle-gradient norm is bounded below in the limit by the smallest eigenvalue of \(C\) times \(m^{-2}\sum_a\mathbb E[(w_1\tanh' Z_a)^2]>0\) for the scalar prediction gradient. Multiplication by the positive second clock step preserves this motion.
* **Odd regular polygons.** Every fixed regular odd \(m\)-gon with constant target, and every paired sign flip, is covered. For \(m\ge3\), each odd polynomial \(P(-x)=-P(x)\) of total degree below \(m\) restricts to the unit circle as a sum of nonzero odd Fourier frequencies of magnitude below \(m\). Each has zero sum over the vertices by the finite geometric series. Consequently even these nonlinear predictors have squared loss at least \(s^2\). The theorem also applies when the initialized signal is extremely small.
* **Near incompatible data at fixed sample count.** There are four-input configurations with unequal pair angles for which the available signal tends to zero and no separation-independent finite fitting time is possible, yet each fixed positive separation fits at every scale. [Construction and proof](boundary.md)

Changing labels or angles can destroy transitivity of the signed task. A scalar population reduction has not been proved for such configurations. The present result does not assert a global theorem for them.
