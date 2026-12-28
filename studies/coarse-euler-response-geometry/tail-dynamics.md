# Length of the trajectory after a low-loss crossing

## Four-path diagnostic fixed before computation

Use the original simultaneous three-block update at widths 512 and 1024, seed 47, for each of label scales 1 and 2. Reuse the same initialization at each width. Use effective step \(0.075/s^2\) at scale \(s\), so the second scale diagnoses the criterion on another actual training trajectory. Start evaluating the criterion at the first node below one percent of the initial squared residual. Stop at relative residual norm \(10^{-8}\) or physical effective time 36. Record every intervening residual, gradient norm, one-step decrease, and length increment. The two hypotheses are that sufficient descent and alignment between predictions and residuals persist on this window, or that cancellations or discrete overshoot defeat at least one condition. We test the absolute pairing divided by the target and residual norms against 0.01, and the squared residual decrease divided by effective step times squared gradient norm against 0.25. A pass requires both lower thresholds on every intervening node and completion at the stated accuracy. A violation beyond \(10^{-7}\) fails the relevant observable. Values within \(10^{-7}\) of either threshold, failure to enter and finish, or nonfinite values are inconclusive for a pass. Compare the actual cumulative distance with the bound obtained from the observed minima. Compare the unit-scale width-512 predictions against the saved coupled trajectory through its common horizon to absolute tolerance \(10^{-8}\), and verify the readout norm increment identity to \(10^{-10}\) relative to the larger of one and the two squared norms. Use float64, two BLAS threads, four trajectories with no repeats, a ten-minute limit and no subsequent scale search. A pass supplies a dynamic hypothesis on the tested window. It leaves bounds for the population and for all later steps to proof.

## A finite-length estimate from the readout equation

The network has first features \(Q=\tanh(AX)\), top features \(V=\tanh(WQ)\), and prediction \(F=V^\top w/n\). The columns of \(X\) are \(e_1,e_2,(3/5,4/5)^\top\), the target is \(y=s(3,4,-5)^\top\), and the residual is \(r=y-F\). Use the product Euclidean coordinates \(\theta=(A/\sqrt n,W,w/\sqrt n)\), with Frobenius norms for matrices. Write \(J=\partial F/\partial\theta\), \(g=J^\top r\), \(R=\|r\|_2\), and \(m=\|w\|_2/\sqrt n\). One effective Euler step is \(\theta^+=\theta+d g\).

Suppose a tail starting at index \(k_*\) satisfies, at every step with \(R_k>0\),
\[
  R_k^2-R_{k+1}^2\ \ge c d_k\|g_k\|^2,\qquad
  |F_k^\top r_k|\ \ge \gamma R_k,
  \qquad c,\gamma>0 .
\]
Then its total length \(P=\sum_{k\ge k_*}d_k\|g_k\|\) satisfies
\[
   P\le m_{k_*}\{\exp(2R_{k_*}/(c\gamma))-1\}.
\]
In particular all three parameter blocks remain bounded relative to their entry state. If \(\sum_k d_k=\infty\), the predictions fit. At a fixed step the squared residual contracts geometrically, with factor at most \(1-cd\gamma^2/(m_{k_*}+P)^2\) while the residual is positive. These implications also hold on finite windows with \(P\) replaced throughout by the corresponding upper bound. One may replace \(R_{k_*}\) in the exponent for the length through an endpoint \(j\) by \(R_{k_*}-R_j\).

Indeed, \(|F^\top r|=|w^\top Vr|/n\le m\|g\|\) by Cauchy–Schwarz on the readout block. For the accumulated length \(P_k=\sum_{i=k_*}^{k-1}d_i\|g_i\|\), the triangle inequality gives \(m_k\le m_{k_*}+P_k\). Sufficient decrease gives
\[
  R_k-R_{k+1}\ge c d_k\|g_k\|^2/(2R_k)
     \ge c\gamma (P_{k+1}-P_k)/[2(m_{k_*}+P_k)] .
\]
A positive entry residual and the pairing assumption force \(m_{k_*}>0\). Multiply the resulting inequalities for \(m_{k_*}+P_{k+1}\), using \(1+x\le e^x\), to obtain the claimed bound. Substituting the bounded readout norm back into squared decrease gives the contraction. For varying steps its product is bounded by \(\exp(-c\gamma^2\sum d_k/(m_{k_*}+P)^2)\).

For population statements one can pass every finite-window residual estimate to a fixed-step width limit if the finite networks satisfy the premises with common margins and a common upper bound on entry readout RMS with probability tending to one. The lengths are in scaled parameter space. Their bounds give a width-independent bound on the operator norm of the middle perturbation even though the initial middle matrix may have growing Frobenius norm.

### Results on the four actual trajectories

| Width | \(s\) | Effective step | Window, initial to terminal node | Minimum \(\lvert F^\top r\rvert/(\|y\|R)\) | Minimum squared-decrease coefficient \(c\) | Actual length | Length bound |
|---:|---:|---:|---:|---:|---:|---:|---:|
|512|1|0.075|39–193|0.80696|1.88270|0.5240|0.7335|
|1024|1|0.075|38–196|0.79699|1.88213|0.5857|0.8256|
|512|2|0.01875|108–954|0.60637|1.96871|1.3017|1.7981|
|1024|2|0.01875|107–950|0.60694|1.96827|1.3263|1.8102|

Every window began below one percent of initial squared error and ended below \(10^{-8}\) of initial residual norm. The displayed minima are rounded down, and the length bounds are rounded up using the unrounded measurements. All four windows passed both prespecified thresholds. The maximum readout-energy identity error was below \(4.1\times10^{-16}\), and comparison with the saved unit-scale width-512 prefix gave zero difference. At scale two the first two residual coordinates change sign on both paths, while \(F^\top r\) stays positive. A coordinatewise same-sign assumption would exclude these two observed trajectories. The measured minima establish neither population margins nor persistence after the observed terminal nodes. The measurements, program hashes and all node values are in [tail-dynamics.json](../../data/generated/coarse-euler-response-geometry/tail-dynamics.json). Reproduce using a fresh output filename.

~~~sh
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B \
  studies/coarse-euler-response-geometry/tail_dynamics.py /tmp/pde-tail-dynamics.json
~~~

## How a lower feature Gram gap controls length at unrestricted parameter size

For three examples, let \(\Delta(F)=\min\{\min_i|F_i|,\min_{i<j}||F_i|-|F_j||\}\). If \(Q^\top Q/n\succeq\lambda I_3\) with \(\lambda>0\), every unit direction \(u\in\mathbb R^3\) satisfies
\[
  \Delta(F)\le 16\left(m+\frac{1+\sqrt3}{\sqrt\lambda}\right)\|J^\top u\|.
\]
This needs no parameter norm hypotheses. It uses only the readout and middle blocks of \(J\).

Set \(h=\|J^\top u\|\), use \(\mathbb E_n\) for an average over upper rows, and put \(D_{ji}=w_j u_i(1-V_{ji}^2)\). The two gradient blocks give \(\|Vu\|_2/\sqrt n\le h\) and \((\mathbb E_n\sum_i D_{ji}^2)^{1/2}\le h/\sqrt\lambda\). The second inequality follows by squaring \(\|DQ^\top/n\|_F\). Let \(I=\{i: |u_i|\ge 1/8\}\). Round the active coordinates in each feature row \(v\) to a sign vector \(\epsilon\) (choose either sign at zero). A sign profile qualifies if
\[
  \left|\sum_{i\in I}u_i\epsilon_i\right|
       \le \frac18+\sum_{i\notin I}|u_i| .
\]
The \(|w|\)-weighted mass of nonqualifying rows is at most \(8(mh+\sqrt 3 h/\sqrt\lambda)\). Indeed on such a row \(1/8\le |v\cdot u|+\sum_{i\in I}|u_i|(1-|v_i|)\). Use Cauchy–Schwarz on the first term paired with \(|w|\), and \(1-|v_i|\le1-v_i^2\) on the others.

When \(|I|=1\) no sign qualifies, since the largest coefficient is at least \(1/\sqrt3>3/8\). When \(|I|=2\) at most one sign pair up to reversal qualifies, since aligned coefficients have sum greater than \(1/4\). When \(|I|=3\) at most two sign pairs up to reversal qualify. Any three distinct sign vectors up to reversal are independent in dimension three. For example, flipping coordinates and row signs sends one to \((1,1,1)\) and the other two to different single-coordinate sign flips. Their matrix has determinant of magnitude four and each two-by-two cofactor has magnitude at most two. Three pairings bounded by \(1/8\) would therefore force \(\max_i|u_i|\le3/16\), impossible. Any one or two retained sign patterns on three coordinates, up to reversal, share a signed equality between a pair of coordinates: among the three relative signs of two patterns, two agree. The same conclusion holds for a single retained pair pattern on two coordinates.

If no sign qualifies then \(|F_i|\) is at most the preceding mass bound. Otherwise compare the signed-equal components in \(F\). Nonqualifying rows contribute at most twice their mass to the signed output difference. On qualifying rows replacing either active \(v_i\) by \(\epsilon_i\) costs at most \(\mathbb E_n|D_{ji}|/|u_i|\le 8h/\sqrt\lambda\). The stated inequality follows.

In a closed residual ball \(R\le R_*<s/\sqrt2\), the initial target separations give \(\Delta(F)\ge s-\sqrt2 R_*>0\) by the reverse triangle inequality applied to each closest equality plane (and \(|F_i|\ge3s-R_*\)). Consequently a uniform Gram gap and sufficient descent alone give finite length and fitting. Apply the preceding length proof with \(m_{k_*}\) enlarged by \((1+\sqrt3)/\sqrt\lambda\) and \(\gamma=(s-\sqrt2R_*)/16\), using the new inequality in place of the radial pairing. This gives an implication for actual trajectories at every scale while exposing precisely the persistence needed for its Gram hypothesis.

## Removing the first-layer parameter bound from the tangent-rank theorem

On a compact set of correctly signed outputs with pairwise distinct magnitudes, \(\inf_{\|u\|=1}\|J^\top u\|\) has a positive lower bound over all widths if just \(\|W\|_{\rm op}\) and \(\|w\|_2/\sqrt n\) are bounded. In this result the first features may approach a singular Gram. The individual first-layer weights can have arbitrarily large magnitude and RMS.

Here are the changes needed in the [bounded-state proof](output-rank.md). Suppose the asserted bound fails. Pass to a subsequence on which outputs converge to \(f\), bad unit directions converge to \(u\), and the lower feature row \(q\in[-1,1]^3\) and upper row \((z,\omega)\) of \((WQ,w)\) each have a limiting law. Compactness of the first-feature cube replaces tightness of the lower parameter. Bounded second moments of \(z,\omega\) follow as before. Let \(v=\tanh z\) and \(S=\operatorname{range}\mathbb E[q^\top q]\). The readout and middle gradients give \(f=\mathbb E[\omega v^\top]\), \(u\cdot f=0\), \(u\cdot v=0\), \(z\in S\), and \(\omega(u_i(1-v_i^2))_i\in S^\perp\) almost surely. The argument for one- and two-coordinate directions and for \(\dim S=0,3\) only uses these facts. The rank-one proof additionally uses that if \(q_1,q_2\) have the same strict sign then \(q_3\) has that sign. This remains true on the closure of the realizable rows: if the first two are bounded away from zero with the same sign, the positive input relation bounds the third away from zero with that sign. Thus rank two with all three coordinates of \(u\) nonzero is the only case needing a new argument.

Let a unit \(c\) span \(S^\perp\). On active rows (\(\omega\ne0\)), write \(u_i(1-v_i^2)=t c_i\) with \(t>0\) after a common choice of the sign of \(c\). All \(c_i\ne0\) and its signs agree with \(u\). The signs of \(u\) differ from those of \(f\) up to reversal, since \(u\cdot f=0\). For finite states in this sequence define \(D_{ji}=w_j u_{n,i}(1-V_{ji}^2)\), \(\eta=W^\top D c\), and let \(\|\cdot\|_n\) denote RMS with the Frobenius norm for a matrix. The middle gradient and the two retained norm bounds give \(\|D-(Dc)c^\top\|_n\to0\) and \(\|\eta\|_n=O(1)\). The first gradient then gives
\[
 \mathbb E_n[\,|\eta_j|^2\|X\operatorname{diag}(1-Q_{j:}^2)c\|^2\,]\longrightarrow 0 .
\]
On the compact cube the vector inside vanishes only at its vertices. Indeed any nonzero member of \(\ker X\) has the signs of the label vector up to reversal and no zero entries. The vector \(\operatorname{diag}(1-q^2)c\) cannot have these signs, and it vanishes exactly at cube vertices.

In the plane \(S\), there is at most one pair of opposite cube vertices. Orthogonality of \(c\) to two distinct sign patterns up to reversal would imply a signed sum involving a single nonzero \(c_i\) vanishes, by subtracting and adding the two relations. Let \(T=\{0\}\) if the plane contains no vertex, and otherwise let \(T\) be the line of that vertex \(\epsilon\). Then \(\mathbb E_n[\eta_j Q_{j:}]\) has vanishing projection onto \(T^\perp\). To see this, the finite signed row measures with density \(\eta_j\) relative to the empirical lower law have bounded total variations by Cauchy–Schwarz. Every weak limit is supported on \(S\) since the lower law is supported there in the limit and the densities have bounded second moments. It is supported on the zero set of the vector in the last display by the same inequality. Integrating \(q\) against this signed measure now gives the claim. Pairing \(\eta\) with \(Q\) also pairs \(Dc\) with \(WQ\). Replacing \(c_i(Dc)\) by \(D_{:i}\) costs \(o(1)\) against the bounded RMS preactivations. Since \(z_i\operatorname{sech}^2(z_i)\) is bounded, truncating the readout using its second moment allows passage to the limit. Consequently
\[
          \mathbb E[\omega t z]\ \in T ,
\]
where only active rows contribute. If \(T=\{0\}\) the existing rank-two proof applies directly.

When \(T=\operatorname{span}(\epsilon)\), replace \(z_i\) by \(\epsilon_i z_i\) and make the corresponding sign changes in \(c,u,f\). Coordinate permutations and a common rescaling of the normal put the plane in the form \(z_3=p z_1+(1-p)z_2\), with \(1/2\le p<1\). This follows since the transformed normal has three nonzero coordinates summing to zero. Write \(q_0=1-p\) in the remainder of this argument. The line \(T\) is now the constant-coordinate line. Eliminating \(u_i\) from \(u\cdot\tanh z=0\) with \(u_i\operatorname{sech}^2z_i=t c_i\) yields
\[
          p\sinh(2z_1)+q_0\sinh(2z_2)=\sinh(2z_3).
\]
In addition, \(\cosh z_1/\cosh z_3\) is fixed on all active rows because \(u,c\) are fixed.

These two identities permit at most one nonconstant profile up to reversal. Orient it so \(D=z_1-z_2>0\) and write \(z=z_3\), \(z_1=z+q_0D,\ z_2=z-pD\). The hyperbolic identity gives
\[
 z(D)=\tfrac14\log\!\frac{B(-D)}{B(D)},\qquad
 B(D)=p e^{2q_0D}+q_0e^{-2pD}-1>0 .
\]
The strict inequality follows from strict convexity. We have \(z(D)\ge0\) since \(B(D)-B(-D)=2[p\sinh(2q_0D)-q_0\sinh(2pD)]\le0\), by monotonicity of \(\sinh x/x\) on \(x>0\). Taylor's integral remainder for each exponential, with the two linear terms canceling, expresses \(B(D)=D^2\int_{-p}^{q_0}e^{2Dh}\,\mu(dh)\) for a fixed positive measure with mass in the interior. Substitution with \(-D\) shows that \(z'(D)\) is minus the average of two tilted means of \(h\), hence \(-q_0<z'(D)<p\). In particular \(z_1'(D)>0\). The ratio \(\cosh z_1/\cosh z\) strictly increases with \(D\). If \(z'\ge0\), its logarithmic derivative is \(q_0\tanh z_1+z'(\tanh z_1-\tanh z)>0\). If \(z'<0\), the derivative is \(z_1'\tanh z_1-z'\tanh z>0\). This ratio exceeds one since \(z_1>z\ge0\), whereas every constant-coordinate profile gives ratio one.

Thus either every active row has constant coordinates, forcing equal output magnitudes, or every active row equals one profile \(z^0\) up to sign. In the latter case \(t\) is constant there and \(f\ne0\) implies the sign-weighted average of the active readout is nonzero. The balance \(\mathbb E[\omega t z]\in T\) then forces \(z^0\in T\), also giving constant coordinates. Undoing the sign changes, either case contradicts pairwise distinct \(|f_i|\). This proves the claimed uniform lower bound.

## The two feature Grams are positive at every fixed canonical population step

Fix \(s,d>0\) and a finite step \(K\). In the width-first limit both \(\mathbb E[q_K^\top q_K]\) and \(\mathbb E[v_K^\top v_K]\) are positive definite. This applies at arbitrary loss and does not assume the entry event. In particular, the readout block already has no zero-gradient direction on the three predictions. This statement concerns the derivative at each finite step. Large Euler steps can still increase the loss.

Use the [Gaussian conditioning recursion](tp_history.md) with target \(s(3,4,-5)^\top\); changing the fixed finite coefficients \(y\) only changes its deterministic moments. Each positive-pivot forward basis direction in the lower-neuron space is a finite deterministic linear combination of columns \(q_j\), hence is bounded as a function of all neuron variables. Each transpose response to an orthonormal direction is a deterministic linear combination of these bounded lower basis variables plus a fresh centered standard normal. A zero pivot simply reuses prior responses. Expanding each query and the explicit history update for \(u_j=W_j^\top b_j\) therefore gives a lower row response of the form
\[
       u_{j,i}=\sum_m c_{j i m} Z_m + h_{j,i},\qquad |h_{j,i}|\le H_{j,i}<\infty .
\]
All coefficients and bounds here are deterministic prefix-dependent constants. The \(Z_m\) are independent standard lower innovations, independent of the initial \(a_0\sim N(0,I_2)\). Although the bounded remainder can depend on \(a_0\) and the innovations, its displayed bound is uniform in them. All admitted pivots are strictly positive at this fixed prefix. No bound on their reciprocal uniform in \(K\) is used.

On a box for the finitely many \(Z_m\), of positive probability, there is consequently a finite bound \(U_K\ge d\sum_{j<K}\|u_j\|_1\) uniform in \(a_0\). The lower parameter obeys \(a_{j+1}=a_j+d\sum_i u_{ji}(1-q_{ji}^2)x_i^\top\), in row convention. On the unit ball about \(a_0\), if all initial projections \(a_0x_i\) have magnitude at least \(M+1\), with \(M>0\), the derivatives there satisfy \(1-q_{ji}^2\le4e^{-2M}\). Hence \(4e^{-2M}U_K\le1\) keeps the trajectory on that ball through step \(K\), by induction. For arbitrarily large \(M\) take independent initial Gaussian \(a_0\) in a sufficiently distant open subset of each of the cones with signs
\[
             (+,+,+),\quad (+,-,+),\quad (+,-,-).
\]
All three cones contain open sets for this data geometry. Gaussian mass on each set is strictly positive. The resulting lower rows \(q_K\) lie arbitrarily close to their respective sign vertices, which are linearly independent. A null direction of their Gram would have to be orthogonal to all three.

For the upper layer, the normalized transpose basis directions are deterministic finite linear combinations of previous upper columns \(b_j\). These columns are bounded uniformly over upper random variables: the readout starts at zero, its finite-step increments \(d v_jr_j\) are bounded, and \(r_j\) is deterministic in the population. Each orthonormal forward direction therefore has upper response equal to its own independent standard normal plus a bounded correction from the transpose basis. Expand the three columns of \(q_K\) in the admitted forward orthonormal basis including the present query and let \(C\) be their coefficient matrix. The full \(h_K=W_K q_K\) in population row convention has the representation
\[
       h_K=Z^\top C+b,\qquad
       C^\top C=\mathbb E[q_K^\top q_K],\qquad
       \|b\|_\infty\le B_K<\infty .
\]
Here \(Z\) lists the independent forward Gaussian innovations and \(b\) includes both query corrections and the bounded explicit trained-matrix history. Dependence between \(b\) and \(Z\) is allowed. The linear Gaussian term has a positive definite covariance by the lower-layer result. It therefore has positive probability arbitrarily far inside each of the eight coordinate orthants. Adding a bounded vector preserves arbitrarily large signed margins on smaller positive-probability subsets. Thus \(v_K=\tanh h_K\) has every cube vertex in its support closure and its Gram is positive definite.

The same representation gives full support at every fixed step: the lower weight row \(a_K\) has support \(\mathbb R^2\) and the upper preactivation row \(h_K\) has support \(\mathbb R^3\). Fix the lower Gaussian innovations. Then \(a_0\mapsto a_K\) is the identity plus a bounded continuous function, by the uniform response bound and the finite update recursion. Any map \(x\mapsto x+b(x)\) with continuous bounded \(b:\mathbb R^m\to\mathbb R^m\) is onto. For any prescribed \(t\), Brouwer's fixed-point theorem applied to \(x\mapsto t-b(x)\) on the closed ball about \(t\) of radius \(1+\sup\|b\|\) gives a preimage. Every nonempty open target set thus has a nonempty open preimage and positive Gaussian mass. The same argument for the upper Gaussian variables uses the full rank of \(C\). Restrict \(Z=C(C^\top C)^{-1}x\) so the linear term is \(x\) in column convention. The bounded correction is continuous by the finite query recursion. Onto on this three-dimensional slice implies nonempty open preimages in the full Gaussian space by continuity. In particular the lower features have the full support closure of \(\tanh(aX)\) over \(a\in\mathbb R^2\), and the upper features have support \([-1,1]^3\).

### The rate available from protected Gaussian rows

If there are \(m\ge1\) lower innovations, the box \(\max_i|Z_i|\le\sqrt{2\log(4m)}\) has probability at least one half by a Gaussian tail union bound. For \(m=0\) use the whole space. Each of the three lower cones admits a fixed ray with a strictly positive margin per unit radius. An initial Gaussian disk of fixed small radius centered far enough on this ray has probability at least \(c_1\exp[-c_2(M+1)^2]\), with constants depending only on the three inputs. Set \(M\) to the larger of a fixed constant and \(\tfrac12\log(4\max\{1,U_K\})\), with \(U_K\) obtained on that box. Taking the fixed constant large enough gives a lower Gram eigenvalue at least
\[
             c_3\exp[-c_4(1+\log(1+U_K))^2].
\]
Indeed any unit direction has a pairing bounded away from zero with at least one of the three independent sign rows, uniformly on sufficiently small neighborhoods of those rows. Even a linear upper bound on \(U_K\) would give only a summable lower estimate at constant step. The conditioning argument alone provides no uniform bound of this strength on \(U_K\).

One can demonstrate this loss of rate for the first-layer update with bounded prescribed response coefficients. Start its two coordinates as independent standard normals and choose the responses on the first two inputs separately so each scalar coordinate obeys
\[
     z^+=\operatorname{sgn}(z)\,[|z|-d\,\operatorname{sech}^2 z]_+ .
\]
Choose the third response zero. Each prescribed coefficient has absolute value at most one, including the last step that hits zero. The movement in each coordinate is monotone towards zero and each increment has magnitude at most \(d\), so \(\sum_k \mathbb E|z_{k+1}-z_k|^2/d\le\mathbb E|z_0|\). A coordinate hits zero by step \(\lceil |z_0|\cosh^2(z_0)/d\rceil\), since its available decrement increases as its magnitude falls. For large \(k\), at fixed \(d\), any coordinate with \(|z_0|\le\tfrac14\log k\) has already hit zero. Outside a set of probability at most \(4e^{-(\log k)^2/32}\), both coordinates have then vanished. In particular even the upper eigenvalue of the lower feature Gram is at most \(12e^{-(\log k)^2/32}\), while every finite-step Gram remains positive by the same Gaussian-ray argument.

These coefficient choices are a test of the isolated lower update. In the canonical network \(u_j\) must come from the trained upper layer and \(W_j^\top b_j\). The example shows exactly why finite dissipation, saturation and Gaussian initial support alone cannot prevent rapid decay of lower feature strength. To exclude collapse on the true trajectory requires an estimate using that feedback, or a proof of persistent radial pairing and sufficient descent.
