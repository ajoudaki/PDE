# Arbitrary label scale on an equilateral planar triple

Let three unit input vectors in the plane obey \(x_1+x_2+x_3=0\), and give each input the same label \(s>0\). We use \(\phi=\tanh\), the loss \(\tfrac12\sum_{a=1}^3(f_a-s)^2\), and simultaneous Euler descent with block mobilities \(n,1,n\) for \(A,W,w\). The entries of the initial \(A,W\) are independent centered Gaussians of variances \(1,1/n\), respectively, and \(w_0=0\). Write \(\langle v,b\rangle_n=v^\top b/n\), with norm \(\|v\|_n\). The fields and outputs are
\[
z_a=Ax_a,\qquad H_a=\phi(z_a),\qquad Z_a=WH_a,\qquad
U_a=\phi(Z_a),\qquad f_a=\langle w,U_a\rangle_n.
\]

**Result.** For every \(s>0\), there exists \(h_s>0\) such that for every \(\epsilon>0\) there is \(T_{s,\epsilon}<\infty\) for which the width-first population predictions satisfy
\[
\max_a |s-f_{a,k}|\le\epsilon\qquad
(0<h\le h_s,\quad k<\infty,\quad kh\ge T_{s,\epsilon}).
\]
The inputs and relative labels are fixed for all scales. Their linear predictions sum to zero. Population permutation symmetry forces equal outputs throughout training, so the argument controls one scalar residual. Changing the sign of any input and its own label gives the corresponding signed statement by oddness. For the unhalved mean squared loss replace \(h\) in this note by \(2/3\) times the physical step.

The scalar ratio used below already appears in [the orthogonal result](continuation.md). The additional estimate controls simultaneous Euler updates with a nondiagonal input Gram. We prove it for a fixed finite list of \(m\) unit inputs, writing \(\overline{v_a}=m^{-1}\sum_a v_a\). This finite-width auxiliary calculation allows arbitrary input geometry.

## An Euler estimate for the average output

Define \(F=\overline{f_a}=\langle w,\overline{U_a}\rangle_n\). In ascent time consider arbitrary positive steps \(\delta\) of the mobility gradient of \(F\). Define the backward fields \(b_a=w\phi'(Z_a)\), \(c_a=W^\top b_a\), with coordinatewise products. The simultaneous updates are
\[
\Delta w=\delta\,\overline{U_a},\qquad
\Delta W=\delta\,\overline{b_aH_a^\top}/n,\qquad
\Delta A_{i:}=\delta\,\overline{c_{a,i}\phi'(z_{a,i})x_a^\top}.
\]
Set \(u_k=\sum_{j<k}\delta_j\), \(C_k=\|\overline{U_{a,k}}\|_n^2\), and \(B_k=\|w_k\|_n^2\). Fix \(S,D<\infty\) and suppose \(u_k\le S\), \(\|W_0\|_{\rm op}\le D\), \(w_0=0\). The update equations give \(\|w_k\|_\infty\le S\), \(\|W_k\|_{\rm op}\le D+S^2\), and \(\max_a\|c_{a,k}\|_n\le (D+S^2)S\). Write \(L\) for constants depending on \(S,D,m\), allowed to increase. On each step with both endpoints in this interval, the increments of \(w,W,z_a,H_a,Z_a,U_a,b_a,c_a\) have size at most \(L\delta\), in supremum norm for \(w\), Frobenius norm for the increment of \(W\), and normalized Euclidean norm for the six fields. Indeed \(\|bH^\top/n\|_F=\|b\|_n\|H\|_n\), tanh and its derivative are Lipschitz, and the matrix products use the indicated operator bound. These estimates bound the increments of \(F,B,C\) by \(L\delta\).

Consider any segment of nodes from \(p\) to \(q>p\) within \([0,S]\), and put \(d=\max_{p\le j<q}\delta_j\). For every \(R\ge1\),
\[
F_q-F_p\ \ge\
\sum_{j=p}^{q-1}\delta_j C_j
-L(R^{-1}+Rd)(u_q-u_p)-L/R. \tag{1}
\]
Retain those lower indices \(i\) for which every \(|c_{a,i,j}|\) on the segment is at most \(R\), writing \(P\) for their coordinate projection. For each \(a\), the normalized norm of the vector of coordinatewise maxima of \(|c_{a,i,j}|\) is bounded by
\(\|c_{a,p}\|_n+\sum_{j=p}^{q-1}\|\Delta c_{a,j}\|_n\le L\).
Thus the excluded fraction is at most \(L/R^2\). Keep this same projection at every node of the segment and evaluate
\[
F^P=\langle w,\overline{\phi(WPH_a)}\rangle_n,\qquad
b^P_a=w\phi'(WPH_a),\qquad c^P_a=W^\top b^P_a.
\]
Deleting the excluded entries from \(H_a\) costs at most \(L/R\) in normalized norm, since \(|H_{a,i}|\le1\). Thus \(|F^P-F|\le L/R\), and the upper features and \(b_a^P,c_a^P\) differ from their full counterparts by at most \(L/R\) in normalized norm.

Taylor expansion of the upper activation gives
\[
\Delta F^P=
\langle\Delta w,\overline{\phi(WPH_a)}\rangle_n
+\overline{\langle b_a^P,\Delta W P H_a\rangle_n}
+\overline{\langle c_a^P,P\Delta H_a\rangle_n}
+O(L\delta^2).
\]
Here \(\|\Delta(WPH_a)\|_n\le L\delta\), and the squared Taylor remainder pairs with a pointwise bounded readout. The mixed increments \(\Delta W P\Delta H_a\) and \(\langle\Delta w,\Delta\phi(WPH_a)\rangle_n\) obey the same bound. The first two terms differ by at most \(L\delta/R\) from their full versions, whose sum is
\(\delta C+\delta\|\overline{b_aH_a^\top}/n\|_F^2\).
For the lower term, \(\|P\Delta z_a\|_\infty\le R\delta\) by the row update and the unit input lengths. Its Taylor remainder satisfies
\[
\|P[\Delta H_a-\phi'(z_a)\Delta z_a]\|_n
\le L R\delta\|\Delta z_a\|_n\le LR\delta^2.
\]
Replacing \(c_a^P\) by \(c_a\) costs at most \(L\delta/R\). The retained linear term equals
\[
\overline{\langle c_a,P\phi'(z_a)\Delta z_a\rangle_n}
=\frac{\delta}{n}\sum_{i:\,P_{ii}=1}
\left|\overline{c_{a,i}\phi'(z_{a,i})x_a}\right|^2\ge0
\]
for any input Gram. Summing and converting the two endpoints from \(F^P\) to \(F\) proves (1). The projection changes only the evaluation of the output. Its row set may depend on the whole segment.

## Uniform control on bounded ascent intervals

Fix \(S,D\) and \(c_*>0\). Whenever \(C_0\ge c_*\), there is a width-independent \(d_*>0\) such that every ascent mesh of maximal step at most \(d_*\), throughout \(u_k\le S\), obeys
\[
C_k\ge c_*/2,\qquad F_k\ge c_*u_k-\tfrac14. \tag{2}
\]
The numerical slack \(1/4\) can be replaced by any positive constant. To prove this, consider any sequence of counterexamples with mesh tending to zero. Extend their ascent meshes from the offending nodes to \(S\), shortening the final step if needed. Linear interpolation in \(u\) makes the three scalar curves \(B,C,F\) uniformly bounded and Lipschitz on \([0,S]\). A uniformly converging subsequence exists by Arzelà–Ascoli. Denote its limits by \(B,C,F\). From \(B_{j+1}-B_j=2\delta_j F_j+\delta_j^2 C_j\) and \(F_j^2\le B_j C_j\), one obtains \(B'=2F\) and \(F^2\le BC\) on the interval. For any \(v\ge u\), apply (1) at fixed \(R\) and pass to the limit at mesh points approaching \(u,v\). Then take \(R\to\infty\). This gives \(F(v)-F(u)\ge\int_u^v C(t)\,dt\).

For small \(u\), the uniform step bounds give \(\|\overline{U_{a,k}}-\overline{U_{a,0}}\|_n\le Lu_k\), hence \(\|w_k-u_k\overline{U_{a,0}}\|_n\le Lu_k^2\). Therefore \(F(u)=C(0)u+O(Lu^2)\), \(B(u)=C(0)u^2+O(Lu^3)\), and \(C(0)\ge c_*\). Monotonicity of \(F\) makes it positive for positive \(u\). For almost every \(u>0\),
\[
\frac{d}{du}\frac{B}{F^2}
=\frac{2(F^2-BF')}{F^3}\le0
\]
because \(F'\ge C\) and \(F^2\le BC\). The quotient is locally absolutely continuous, and its limit at zero is \(1/C(0)\). Thus \(C(u)\ge F(u)^2/B(u)\ge C(0)\) at positive times, and integration gives \(F(u)\ge c_*u\). This contradicts either putative failure of (2), including at varying bad nodes by compactness of \([0,S]\).

## Physical steps and all later nodes

For scalar training against the common label, use \(\delta_j=mh(s-F_j)\). This is the Euler recurrence for the auxiliary scalar loss \(m(F-s)^2/2\). Take \(U=(s+1)/c_*\) and \(S=U+1\). Before the first passage of \(U\), the forward bounds give \(|F_j|\le u_j\) and \(s-F_j\le s+S\). Choose \(h_s\) so that \(mh_s(s+S)\le\min(1,d_*)\) and \(m L h_s<1\). Starting at positive deficit, each candidate step stays within \(S\), and \(|\Delta F|\le Lmh(s-F_j)<s-F_j\) preserves positive deficit at its endpoint. A first crossing node \(u_k\ge U\) would then obey (2) and give \(F_k\ge c_*U-1/4>s\). Thus \(\sum_j\delta_j\le U\), and \(C_j\ge c_*/2\) at every node. These conclusions hold deterministically for the auxiliary scalar problem.

To obtain a common accuracy time, choose \(0<\epsilon\le s\). Fix \(A_s\ge s\) large enough that \(L s/A_s\le c_*/8\) and \(L/A_s\le1/4\), and decrease \(h_s\) so \(Lm A_s h_s\le c_*/8\). On a segment starting at deficit at most \(\epsilon/2\), suppose \(q\) is the first subsequent node attaining deficit at least \(\epsilon\). Every departing step has \(\delta_j\le mh_s\epsilon\). In (1) take \(R=A_s/\epsilon\). The coefficient \(L(R^{-1}+Rd)\) is at most \(c_*/4\), and the endpoint cost \(L/R\) is at most \(\epsilon/4\). This implies \(F_q\ge F_p-\epsilon/4\), contradicting the required drop of at least \(\epsilon/2\). Finally
\[
mh\sum_{j<k}(s-F_j)=u_k\le U,
\]
so whenever \(kh>2U/(m\epsilon)\) some \(j<k\) has deficit at most \(\epsilon/2\). This proves the uniform late-time estimate, for instance with \(T_{s,\epsilon}=1+2U/(m\min\{s,\epsilon\})\).

The same estimate gives a logarithmic accuracy time. Once the deficit at \(p\) is at most \(\epsilon/2\), it stays below \(\epsilon\). Applying (1) on every subsequent segment from \(p\) to \(q\) with this same \(R\) gives
\[
(c_*/4)(u_q-u_p)\le F_q-F_p+\epsilon/4\le 3\epsilon/4,
\]
using \(F_q<s\) and \(F_p\ge s-\epsilon/2\). Until the deficit reaches \(\epsilon/4\), each step adds more than \(mh\epsilon/4\) to \(u\). Thus a node with deficit at most \(\epsilon/4\) occurs within \(12/(mc_*)+h_s\) additional physical time. Repeating with \(\epsilon\) halved each time yields geometrically shrinking bounds for all later nodes at equally spaced physical time bounds.

## Transfer to the equilateral data

At Gaussian initialization the lower covariance is positive definite. Indeed, Gaussian first-layer rows can approach \(-t x_i^\top\) for each \(i\), and as \(t\) increases the corresponding tanh rows approach the three sign vectors having one negative and two positive coordinates. These are the rows of the invertible matrix \(\mathbf1\mathbf1^\top-2I_3\). Positive density around each finite row and continuity show that the expectation of \(HH^\top\) for one feature vector \(H\in\mathbb R^3\) is positive definite. The initialized upper preactivation therefore has a nonsingular limiting Gaussian row law. There is positive probability that all its coordinates exceed one, so the average of its three tanh coordinates has strictly positive second moment \(c_0\). Conditional Gaussian sampling of the upper rows and bounded averaging give \(C_0\to c_0\) in probability. Also \(\|W_0\|_{\rm op}\le D\) with probability tending to one for a fixed sufficiently large \(D\). Use \(c_*=c_0/2\) in the deterministic bounds.

For a fixed \(h,k\) run the auxiliary and actual finite Gaussian programs together on the same initial arrays. The layer-one roots have the planar input covariance; singular roots are allowed. After \(j\) steps either middle matrix is \(W_0\) plus \(mj\) rank-one terms. Each correction in a forward or transposed product uses only a scalar normalized average and vector multiplication. Tanh and its derivatives have bounded derivatives of every positive order, and the other coordinate maps are sums and products of previously computed coordinates and scalar averages. These properties verify the finite-program hypotheses for both recursions, including the zero readout and the common transpose reuse. The theorem evaluates scalar averages as deterministic expectations, including when those averages feed back into subsequent instructions. [Finite Gaussian program statement and its application](population.md)

The auxiliary program is invariant in law under each permutation of these inputs, since each permutation comes from an orthogonal transformation and the initial first-layer Gaussian is isotropic. Thus its three deterministic prediction limits equal its average at every fixed node. Induct on the node in the joint population program. Both branches start with the same roots. If the row fields used in the two branches coincide through node \(j\), their predictions coincide, and the three actual coefficients \(h(s-f_{a,j})\) all equal the auxiliary coefficients \(\delta_j/m=h(s-F_j)\) in the population recursion. Consequently the next row fields agree as well: sums, products and activation maps have identical inputs; the initialized matrix and transpose act on identical fields in the same joint program. For an explicit check on this last point, equality of two row fields in the joint population law gives a vanishing empirical mean square difference by the theorem applied to their squared difference. On \(\|W_0\|_{\rm op}\le D\), multiplying that difference by \(W_0\) or \(W_0^\top\) increases its normalized norm by at most \(D\), even with dependence on the matrix. The joint limiting images therefore agree almost surely. This also covers a repeated matrix application at a singular covariance. This proves equality of the two population branches to node \(k\). The high-probability scalar inequality therefore passes to the actual population predictions separately for every finite \(h,k\).

More generally the same proof applies to a transitive finite orbit of unit inputs with equal masses and equal labels, provided the limiting \(C_0\) is positive. The fixed canonical data with labels \(s(3,4,-5)\) have unequal absolute labels and lack this permutation reduction.

## A common step bound over all equal angles

Let \(G_\gamma\) be the three-by-three input Gram with diagonal one and off-diagonal entries \(\gamma\in[-1/2,1]\). Its eigenvalues are \(1+2\gamma,1-\gamma,1-\gamma\), so it is realized by the columns of its positive semidefinite square root in \(\mathbb R^3\). Every permutation of those columns extends to an orthogonal map on their span because it preserves their Gram. The same scalar reduction thus holds throughout this interval.

Write \(\xi,\zeta\) for independent standard Gaussians in \(\mathbb R^3\) and set
\[
H(\gamma)=\tanh(G_\gamma^{1/2}\xi),\quad
K(\gamma)=\mathbb E[H(\gamma)H(\gamma)^\top],\quad
c_0(\gamma)=\mathbb E\!\left[\left(\frac13\mathbf1^\top
\tanh(K(\gamma)^{1/2}\zeta)\right)^2\right].
\]
The continuity of the positive semidefinite square root and bounded convergence make \(K(\gamma)\) and \(c_0(\gamma)\) continuous, including at the endpoints. For \(-1/2<\gamma<1\) the lower preactivation Gaussian has full support. Tanh takes neighborhoods with positive Gaussian mass to neighborhoods of each of three independent vectors in \((-1,1)^3\), so \(K(\gamma)\) is positive definite. As in the planar proof this implies \(c_0(\gamma)>0\). At \(\gamma=-1/2\) positivity was proved using the three planar sign patterns. At \(\gamma=1\) all three inputs coincide, and \(c_0(1)=\mathbb E[\tanh^2(\sqrt{\mathbb E[\tanh^2 N]}N')]>0\) for independent standard normals \(N,N'\). Compactness gives \(c_*=\tfrac12\min_{\gamma\in[-1/2,1]} c_0(\gamma)>0\). For each fixed \(\gamma\), conditional averaging at initialization gives \(C_0\to c_0(\gamma)\) in probability. The preceding deterministic ascent and training estimates use only \(c_*,D,m,s\), so the same \(h_s\) and the same accuracy times work for all these width-first input geometries, including the planar endpoint. This uniformity concerns the constants in the deterministic population conclusion, for which the width limit is taken at each fixed geometry and finite node.
