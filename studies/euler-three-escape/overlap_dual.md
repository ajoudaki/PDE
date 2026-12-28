# The first variation of a full overlap history

Consider the three unit inputs \(x_1=e_1,x_2=e_2,x_3=(3e_1+4e_2)/5\), target \(y=(3,4,-5)^\top\), two trained tanh layers and zero initial readout of the [window test](triplet_window.md). The lower initial row is standard Gaussian in two dimensions, and the initial middle matrix has independent entries of variance \(1/n\) at width \(n\). Take the width limit at each fixed finite program. The first-variation bound below depends on its number of steps, and the subsequent short-time expansion is uniform over Euler meshes. Write \(\eta=2h/3\) for physical step \(h\) with unhalved mean square loss, \(g=\tanh'\), and \(\langle\cdot,\cdot\rangle\) for the corresponding lower or upper row expectation. At a node, \(H_i=\tanh(Ax_i)\), \(Z_i=WH_i\), \(V_i=\tanh Z_i\), \(b_i=w g(Z_i)\) and \(r_i=y_i-\langle w,V_i\rangle\). The requested table entries are inner products of an earlier and a current \(H,V,b\). A scalar observation below can include either factor evaluated on the trajectory, including both at the snapshot.

For every such entry, one finite backward Gaussian program gives its first variation under arbitrary errors in the earlier initialized matrix products. The backward pass can detect a discarded reverse Gaussian field through a later forward multiplication. This occurs already at the first trained hidden update on the stated inputs.

## Correcting one finite reference history

Use the initialized action \(W_0\) and its adjoint on the joint population carrier, with \(\|W_0\|_{\rm op}\le4\) as in the window test. For any earlier forward and reverse query spans with orthogonal projections \(P,Q\), the conditional-mean action is

\[
 T=W_0P+QW_0(I-P),\qquad E=W_0-T=(I-Q)W_0(I-P).
\]

Fix a reference obtained by retaining or dropping finitely many queries as in the [conditional integration rule](overlap_population.md), with exact row expectations. At call \(\ell\), its mean action \(T_\ell\) can use the spans available at that call. A retained query can be included in these spans after recording its response, so the call gives its full action. A dropped query uses the spans available before the call. Freeze these choices and the nominal row fields. This allows the reference to use different spans at different times and does not require replaying it after the backward pass.

Expand the trained middle increments separately using \(W_k=W_0+\eta\sum_{s<k,i}r_{s,i} b_{s,i}\otimes H_{s,i}\), where \((b\otimes H)v=b\langle H,v\rangle\). Along with \(w_{k+1}=w_k+\eta\sum_i r_{k,i}V_{k,i}\) and \(A_{k+1}=A_k+\eta\sum_i r_{k,i}g(A_kx_i)(W_k^* b_{k,i})x_i^\top\) (with the input vector placed in the row), this gives a finite list of initialized matrix products, row expectations, linear combinations, smooth gates, scalar products with fields, and pointwise multiplication by bounded gates. All statements apply to this graph. The same graph is used in the [integration code](overlap_integration.py) before numerical quadrature.

At each reference call, with row operand \(\bar v_\ell\), put \(d_\ell=(W_0-T_\ell)\bar v_\ell\) for a forward call and \(d_\ell=(W_0-T_\ell)^*\bar v_\ell\) for a reverse call. To vary the history continuously, run every call using **the full initialized action** on its current operand, then add the fixed forcing \(-d_\ell+e_\ell\) to its result. All other operations run as given. At \(e=0\) this reproduces the reference by induction. At \(e=d\) it gives the original trajectory. Define \(\rho=\sum_\ell\|e_\ell\|_2\) and denote any scalar table entry of this forced program by \(S(e)\).

At the fixed reference run the usual reverse differentiation of the scalar arithmetic and gates, starting with cotangent 1 on \(S\) and adding contributions when a field has several uses. A cotangent is the row multiplier paired by expectation with a variation, or the ordinary derivative for a deterministic scalar. At an initialized forward multiplication transfer its output cotangent to its operand using \(W_0^*\). At a reverse multiplication use \(W_0\). Denote by \(p_\ell\) the output cotangent accumulated at call \(\ell\). These two transfers use full actions, so the additional queries include paths that return through the opposite orientation.

For each \(0<\delta<1\), the observation satisfies

\[
 S(e)-S(0)=\sum_\ell\langle p_\ell,e_\ell\rangle
                +O_{h,K,\mathrm{ref},\delta}(\rho^{2-\delta})
 \qquad (\rho\downarrow0),                                      \tag{1}
\]

where \(K\) is the number of steps. The error estimate is uniform over the forcing directions. In particular the first variation is a bounded linear functional in the row RMS norms, even though multiplication by a reference lower backward field can be unbounded in the state RMS norm.

Here are the bounds proving (1), also giving a finite-error test. Every reference row field has all finite moments. Each fixed Gaussian call produces a linear combination of previous fields with deterministic coefficients plus a fresh Gaussian whose variance is the squared residual query norm. A dependent query uses the known linear combination. The operations between calls preserve all finite moments by Hölder. The same induction in reverse graph order applies to the cotangents, including queries on new cotangents. Thus every constant used below is a reference moment or an initialized operator bound.

At a graph vertex let \(D_u\) be a bound on the RMS of the difference in field \(u\), with ordinary absolute value for scalar vertices. At a matrix call use \(4 D_v+\|e_\ell\|_2\), where \(v\) is its operand. At bounded Lipschitz gates multiply the input bound by the Lipschitz constant. At an inner product use \(\|\bar u\|_2D_v+\|\bar v\|_2D_u+D_uD_v\). The same rule with the appropriate scalar norm bounds a scalar times a field. A linear combination uses the triangle inequality. For a pointwise row product \(u a\), with \(|a|,|\bar a|\le G\), expand the difference as \(a(u-\bar u)+\bar u(a-\bar a)\). For any \(p>2\), Hölder and interpolation between \(L^2\) and \(L^\infty\) give

\[
 D_{ua}\le G D_u+\|\bar u\|_p(2G)^{2/p}D_a^{1-2/p},           \tag{2}
\]

where each displayed right side can be used as the bound. The proof also applies componentwise to the two lower weight coordinates. The graph has finitely many products. Hence for every \(0<\gamma<1\), every node error is \(O(\rho^\gamma)\) as \(\rho\downarrow0\). Indeed choose \(p\) with \((1-2/p)^m\ge\gamma\) where \(m\) is the total number of pointwise products, then induct on graph order. Constants can depend on \(p,m\) and the reference.

To control the scalar remainder, subtract the first-order expansion in the incoming differences at each vertex. Pair the remainder with that vertex's cotangent. The linear terms telescope by the reverse recursion, leaving exactly the sum in (1) and the paired remainders. This algebra applies for linearized pointwise products by pairing each term directly with the all-moment reference cotangent and moving the reference factor onto that cotangent. At a matrix call the input difference is in \(L^2\), allowing adjunction there. The paired remainder of a dot product or scalar times a field is bounded by the cotangent norm times \(D_uD_v\). For a pointwise product and output cotangent \(p_0\), the remainder estimate is

\[
 |\langle p_0,(u-\bar u)(a-\bar a)\rangle|
 \le \|p_0\|_p D_u(2G)^{2/p}D_a^{1-2/p}.
\]

For a gate \(F=\tanh\) or \(g\), its Taylor remainder along a scalar displacement \(z\) is bounded by \(\min(2\|F'\|_\infty |z|,\|F''\|_\infty z^2/2)\). For \(p\ge2\) this is at most \(C_{F,p}|z|^{2-2/p}\), by considering \(|z|\le1\) and \(|z|>1\). Pairing with \(p_0\) by Hölder gives \(C_{F,p}\|p_0\|_p D_z^{2-2/p}\) with \(D_z\) the input difference bound. Linear operations have zero remainder. Choose \(p\) sufficiently large and \(\gamma\) sufficiently close to one that \(\gamma(2-2/p)\ge 2-\delta\). Summing the preceding bounds proves (1). For any finite \(e\), using the actual recursive bounds (2) and the displayed local remainder bounds gives an absolute error allowance for the linear correction. Its size can grow quickly with \(K\).

The necessary enrichment can be made after generating the reference. Enlarge \(Q\) to contain the output cotangents of all forward calls, and \(P\) to contain those of all reverse calls, along with their respective original retained queries. Store the corresponding adjoint or forward images when querying them. Write \(\widehat T=W_0\widehat P+\widehat Q W_0(I-\widehat P)\) for this final conditional mean. For a forward call \(p_\ell\in\operatorname{ran}\widehat Q\) implies \(\widehat T^*p_\ell=W_0^*p_\ell\). For a reverse call \(p_\ell\in\operatorname{ran}\widehat P\) implies \(\widehat T p_\ell=W_0p_\ell\). Thus at \(e=d\) each term of (1) is exactly its value with \(W_0-T_\ell\) replaced by \(\widehat T-T_\ell\), with the same adjoint convention. The unobserved complement of \(\widehat T\) contributes zero to this linear functional. The enriched queries determine the generally nonzero correction. At each forward call its magnitude also admits the bound \(4\|(I-Q_\ell)p_\ell\|_2\|(I-P_\ell)\bar v_\ell\|_2\), directly from the two projections. Interchange the sides at reverse calls.

## A positive return at fixed short physical times

At initialization take \(P\) to project onto the three lower features \(H_i=\tanh(\alpha\cdot x_i)\) with standard Gaussian lower row \(\alpha\), and set \(Q=0\). Put \(E=W_0(I-P)\) and use initialized action \(W_\lambda=W_0P+\lambda E\), for \(0\le\lambda\le1\), with ordinary trained increments thereafter. All these systems have initial upper preactivations \(Z_i=W_0H_i\). Their first readout is \(w_1=\eta q\), where \(q=\sum_i y_i\tanh Z_i\). Let \(U_i=qg(Z_i)\), \(n_i=PW_0^*U_i\), and \(\Gamma_i=E^*U_i\). Gaussian conditioning on the initial forward queries gives a centered Gaussian vector \(\Gamma\) independent of \(\alpha\) with Gram \(\mathbb E[\Gamma_i\Gamma_j]=\langle U_i,U_j\rangle\). Each \(n_i\) is a bounded linear combination of the initial \(H_j\). The lower backward field at node 1 is \(\eta(n_i+\lambda\Gamma_i)\), with common residual \(r_1=y+O(\eta)\).

At node \(k\) of physical time \(t=kh\), measure the feature overlap against node zero by \(S_\lambda(t)=\sum_j y_j\langle q,V_{k,j}^{\lambda}\rangle\). Uniformly for all meshes with \(0\le t\le t_0\) on a fixed short interval and all \(0\le\lambda\le1\),
\[
\begin{aligned}
 S_\lambda(t)-S_0(t)&=B_t\lambda^2 D+O(t^3),\qquad
 B_t=\tfrac12(2/3)^2 t(t-h),\\
 D&=\mathbb E_{\alpha,Z}\!\left[q^2\left\|\sum_i y_i g(\alpha\cdot x_i)g(Z_i)x_i\right\|^2\right]>0 .
\end{aligned}                                                       \tag{3}
\]
Here \(\mathbb E_{\alpha,Z}\) takes the product of the lower and upper row laws. In particular, at the first trained hidden update \(k=2\), the difference is \(\eta^2\lambda^2 D+O(\eta^3)\).

To prove the uniform expansion, write \(a=2/3\), \(t_s=sh\), and \(R_i=n_i+\lambda\Gamma_i\). Since \(\|r_s\|\le\|y\|+\sqrt3\|w_s\|_\infty\) and \(\|w_{s+1}-w_s\|_\infty\le ah\sqrt3\|r_s\|\), summing the scalar geometric bound gives \(\|w_s\|_\infty=O(t_s)\). The middle increments are therefore \(O(ht_s)\) in Hilbert–Schmidt norm. As \(\|W_\lambda\|_{\rm op}\le4\), the lower backward fields have RMS \(O(t_s)\). Summation of their gated lower updates and the middle increments gives \(\|A_s-A_0\|_2+\|W_s-W_\lambda\|_{\rm op}=O(t_s^2)\). Both feature layers are within \(O(t_s^2)\) RMS of their initial values by the bounded middle norm and tanh contraction. Here and below all constants can be chosen uniformly in mesh and \(\lambda\).

Summing the readout update again, with \(r_s=y+O(t_s)\) and the feature estimate, gives \(w_s=at_s q+O_{L^2}(t_s^2)\). Therefore \(b_{s,i}=at_s U_i+O_{L^2}(t_s^2)\) and \(W_s^* b_{s,i}=at_s R_i+O_{L^2}(t_s^2)\). In the lower update replace \(g(A_sx_i)\) multiplying \(at_s R_i\) by \(g(\alpha\cdot x_i)\). Its gate difference is bounded pointwise and \(O(t_s^2)\) in RMS, hence \(O(t_s)\) in \(L^4\). Since \(R_i\) has bounded fourth moment, the replacement has RMS cost \(O(t_s^2)\). Summing the updates uses \(a^2h\sum_{s<k}t_s=B_t\) and \(h\sum_{s<k}t_s^2\le t^3\), with the result
\[
\begin{aligned}
 A_k-A_0&=B_t\sum_i y_i g(\alpha\cdot x_i)R_i x_i^\top+O_{L^2}(t^3),\\
 W_k-W_\lambda&=B_t\sum_i y_i U_i\otimes H_i+O_{\rm HS}(t^3).
\end{aligned}
\]
The leading lower displacement has \(L^4\) norm \(O(t^2)\). Replacing the full displacement by this one inside tanh costs \(O(t^3)\) in RMS by Lipschitz continuity, and its own gate Taylor remainder is \(O_{L^2}(t^4)\). Thus
\[
 H_{k,j}^{\lambda}-H_j=B_t g(\alpha\cdot x_j)\sum_i y_i(x_i\cdot x_j)g(\alpha\cdot x_i)R_i+O_{L^2}(t^3).
\]
The leading trained middle increment is common to all \(\lambda\). Its application to \(H_j\) cancels on subtraction, and its application to the feature change is \(O_{L^2}(t^4)\). The total upper preactivation displacement has RMS \(O(t^2)\), so the upper gate Taylor remainder contributes \(O(t^4)\) after pairing with bounded \(q\). Its linear term pairs the displayed lower difference with \(W_\lambda^*U_j=R_j\). The terms with a single \(\Gamma\) vanish by independence and centering. The term with two such fields gives (3) by their Gram identity.

For positivity, the initial Gaussian \(Z\) has full support in \(\mathbb R^3\). Its covariance is the Gram of the initial \(H_i\). A linear relation among them would hold everywhere in \(\alpha\) by continuity, and differentiating in both coordinates forces the coefficient of the mixed third tanh to vanish. The remaining two coefficients vanish by restricting to the axes. At \(\alpha=0\), \(Z=(0,0,z)\) for any \(z\ne0\), the vector inside the norm equals \(5[1-g(z)]x_3\) and \(q=-5\tanh z\). The continuous integrand is positive on a set of positive product probability. Thus for every sufficiently small fixed \(t>0\) and all corresponding meshes with \(k\ge2\), the full overlap exceeds its conditional-mean value by at least \((2/3)^2 D t^2/8\). Indeed \(B_t\ge (2/3)^2t^2/4\) there and the uniform cubic remainder can absorb half this leading bound. The dependence on \(\lambda\) at order \(t^2\) is quadratic. The two uses of the same complementary matrix account for the positive coefficient.

### Finite query sets that recover the leading physical-time overlaps

The same expansion supplies a constructive test. Continue using the three forward queries \(H_i\). Also query the transpose on the nine upper fields \(V_{0,i}g(Z_j)\). For their span \(Q\) and the initial span \(P\), evolve the reference with initialized action \(T=W_0P+QW_0(I-P)\), keeping every learned increment. Its norm is at most 8 by the triangle inequality, sufficient for the same short-time bounds. Each \(U_i\) belongs to \(Q\), so \(T^*U_i=W_0^*U_i\). The displayed leading lower displacement and learned middle increment are therefore identical. At each upper feature, the linear term in its overlap against \(V_{0,i}\) uses the adjoint operand \(V_{0,i}g(Z_j)\), also in \(Q\). Thus all nine overlaps against the initial upper features agree to \(O(t^3)\).

In fact, for any two nodes of times \(s,t\le t_0\), all 27 entries involving \(H,V,b\) agree to \(O(\max(s,t)^3)\) uniformly in the mesh. The lower features agree in RMS to that order by their expansion. In the upper cross product expand both features about node zero. Each paired linear term is an overlap against an initial feature, just controlled. The product of the two displacements has absolute expectation \(O(s^2t^2)\). Finally both programs have \(b_{s,i}=(2/3)sU_i+O_{L^2}(s^2)\), so their backward cross products agree up to \(O(s^2t+st^2+s^2t^2)\).

A different finite choice also controls the upper features themselves in RMS. After the initial three forwards, query the three reverse operands \(U_i\) and form the three lower fields
\[
 v_j=g(\alpha\cdot x_j)\sum_i y_i(x_i\cdot x_j)g(\alpha\cdot x_i)W_0^*U_i .
\]
Add their forward queries to \(P\) and retain \(Q=\operatorname{span}\{U_i\}\). The lower feature expansion is now \(H_{k,j}=H_j+B_t v_j+O_{L^2}(t^3)\) in both programs. The conditional mean agrees with \(W_0\) on both \(H_j\) and \(v_j\), giving \(O(t^3)\) RMS error in upper preactivations and features by the common leading middle increment. Both constructions concern the initial action. They use ordinary training of the readout, lower layer and middle increments afterwards.

The fixed-mesh estimates determine the historical first variation and give a reference-only remainder test. They supply no uniform bounds for the cotangent moments, the recursive allowances, or numerical quadrature as \(K\) grows to \(18/h\). The integrated and terminal population margins in the window test remain open. This derivation uses the linked window test, conditional integration description and code, and the [common-carrier comparison](overlap_mesh.md). No numerical estimate is used in (1) or (3).
