# Fitting three comparable unequal labels near orthogonal inputs

Fix a scale \(s>0\). The two-hidden-layer network uses unit inputs \(x_a\in\mathbb R^3\), \(1\le a\le3\), independent standard Gaussian entries of \(A_0\in\mathbb R^{n\times3}\), independent \(N(0,1/n)\) entries of \(W_0\in\mathbb R^{n\times n}\), and zero readout \(w_0\in\mathbb R^n\). Let \(\phi=\tanh\) act coordinatewise and write

\[
z_a=Ax_a,\quad H_a=\phi(z_a),\quad Z_a=WH_a,\quad U_a=\phi(Z_a),\quad f_a=\langle w,U_a\rangle_n,\quad r_a=f_a-y_a,
\]

where \(\langle v,u\rangle_n=v^\top u/n\) and \(\|v\|_n^2=\langle v,v\rangle_n\). With \(b_a=w\phi'(Z_a)\), the joint readout and middle Gram matrix is

\[
K_{ab}=\langle U_a,U_b\rangle_n + \langle b_a,b_b\rangle_n\langle H_a,H_b\rangle_n.
\]

The loss convention in this note is \(\frac12\sum_a r_a^2\), and the block mobilities are \(n,1,n\). For half the mean squared loss replace the step in this note by one third of the physical step. Set \(G_{ab}=x_a^\top x_b\).

**Proposition.** For each \(s>0\) there are \(d_s,h_s,T_s,c_s>0\) such that the following holds. Fix unit inputs and labels with \(\max_a |x_a-e_a|+|y-s\mathbf 1|<d_s\), where \(e_1,e_2,e_3\) are coordinate vectors, and take any deterministic \(h=h_n\in(0,h_s]\). With probability tending to one as \(n\to\infty\), the full simultaneous Euler iterates fit, with all three blocks converging to a finite-width fitting state and \(\|r_{k+j}\|_2\le e^{-c_s h j}\|r_k\|_2\) for \(k=\lceil T_s/h\rceil\) and every \(j\ge0\).

One choice of data uses three common off-diagonal inner products \(\gamma_s>0\) and labels \((s-\epsilon_s,s,s+\epsilon_s)\), with both perturbations strictly positive and sufficiently small for the indicated scale. The positive square root of \(G\) supplies input columns close to the basis. All labels are comparable, and all samples have nonzero initial residual. The initialized limiting readout Gram has a common diagonal and a strictly positive common off-diagonal: twice apply Gaussian conditioning, strict monotonicity of tanh and the law of large numbers, first for the first-layer features and then conditionally over the upper rows. In detail for correlated centered normal coordinates of positive correlation, the conditional expectation of the second tanh given the first Gaussian coordinate is strictly increasing and odd, so its product with the first tanh has strictly positive expectation. The initialized readout-only first step is therefore proportional to \(K(0)y\), which is noncollinear with \(y\) since the latter has a nonzero constant component and a nonzero contrast. The positive neighborhoods may shrink as \(s\) increases. The construction uses a rank-three input Gram.

## Scalar reference

Use the reference inputs \(x_a=e_a\) and the scalar functional \(F=(f_1+f_2+f_3)/3=\langle w,\bar U\rangle_n\), \(\bar U=(U_1+U_2+U_3)/3\). A star on a state below denotes this scalar reference. Work initially in ascent time \(u\), following the mobility gradient of \(F\). Define the strictly increasing scalar function \(P(z)=\int_0^z\cosh^2(t)\,dt\), its coordinates \(p_a=P(z_a)\), and \(g=\phi\circ P^{-1}\). The exact equations are

\[
p_a'=W^\top b_a/3,\qquad W'=\tfrac13\sum_a b_a H_a^\top/n,\qquad w'=\bar U,\qquad H_a=g(p_a).
\]

All coordinates of \(w\) are bounded by \(u\), \(\|W-W_0\|_{\rm op}\le u^2/2\), and \(\|p_a'\|_n\le (\|W_0\|_{\rm op}+u^2/2)u/3\). The estimates imply existence on every finite ascent interval at each width.

Let \(B=\|w\|_n^2\), \(C=\|\bar U\|_n^2\), and \(D_F=\|\nabla F\|^2\) in the mobility metric. Exactly \(F'=D_F\ge C\), \(B'=2F\), and \(F^2\le BC\). At initialization \(F=B=0\), \(D_F(0)=C(0)\), and \(B/F^2\to1/C(0)\) as \(u\downarrow0\) if \(C(0)>0\). The derivative of \(B/F^2\) is \(2(F^2-BD_F)/F^3\le0\). Positivity of \(F\) for \(u>0\) follows from its positive initial derivative and its monotonicity. Hence \(C(u)\ge C(0)\) for every \(u\). In physical time use \(du/dt=3(s-F)\); this makes the physical reference gradient on predictions with equal residual. The scalar deficit satisfies \(0<s-F\le s e^{-3 C(0)t}\), and \(u\le s/C(0)\).

For a standard normal \(N\), put \(v=\mathbb E\tanh^2 N\) and \(c=\mathbb E\tanh^2(\sqrt v N)>0\). At the orthogonal initialization the first-layer Gram converges to \(vI\), and conditioning on the lower features and then taking the Gaussian row law gives the second-layer Gram limit \(cI\). Thus \(C(0)\to c/3\) in probability. Also \(\max_a\|P(z_a(0))\|_n\) is bounded with probability tending to one by Gaussian exponential moments and the law of large numbers. The Gaussian matrix satisfies \(\|W_0\|_{\rm op}\le D\) with probability tending to one for some fixed \(D\), by two fixed-resolution sphere nets and Gaussian tail bounds. On these good events the deterministic feature-time interval \([0,S]\) with \(S=6s/c\) contains the full physical trajectory, and all the bounds just given are deterministic constants depending on \(s\).

## Lower-feature separation and transverse trainability

For \(i\ne j\), put \(d(u)=\|H_i(u)-H_j(u)\|_n\). On \([0,S]\) there is a deterministic \(L\) such that

\[
\|p_i'-p_j'\|_n\le Ld(u).
\]

Indeed \(\phi'=1-\phi^2\), so \(\|b_i-b_j\|_n\le2S\|U_i-U_j\|_n\le2S\|W\|_{\rm op}d(u)\). The normalized second moments of all \(p_a\) are bounded by some deterministic \(M^2\) on this interval. Fix any terminal ascent time \(u\le S\). The rows where \(|p_i(u)|\) or \(|p_j(u)|\) exceed \(R\) have fraction at most \(2M^2/R^2\). On the others \(|p_i(u)-p_j(u)|\le L_R|H_i(u)-H_j(u)|\), where \(L_R=1/\min_{|p|\le R}g'(p)<\infty\). On the bad rows at any time \(|H_i-H_j|\le2\). Since \(g\) is 1-Lipschitz, integrate the differences of \(p_i,p_j\) backward on the good rows. For \(0\le t\le u\) this gives

\[
d(t)\le L_R d(u)+2\sqrt2 M/R+L\int_t^u d(v)\,dv.
\]

Now \(d(0)\to\sqrt{2v}\) in probability for each pair, and there are only three pairs. Grönwall's inequality at \(t=0\), with \(R\) large enough that \(e^{LS}2\sqrt2 M/R<\sqrt{2v}/4\), gives \(\inf_{u\le S,\,i\ne j}\|H_i-H_j\|_n\ge\alpha_s>0\) with high probability, for a deterministic constant \(\alpha_s\).

At every time with \(F\ge s/2\), \(\|w\|_n\ge s/2\) by Cauchy–Schwarz and \(\|\bar U\|_n\le1\). Since \(\|w\|_\infty\le S\) and \(\|Z_i\|_n\le \|W\|_{\rm op}\), deleting rows with \(|Z_i|>R'\) costs at most \(S^2\|W\|_{\rm op}^2/(R')^2\) in squared readout norm. Take \(R'\) large enough to retain at least \(s^2/8\). Then every \(b_i=w\phi'(Z_i)\) satisfies \(\|b_i\|_n\ge\beta_s=(s/\sqrt8)\operatorname{sech}^2 R'>0\).

Write \(b\otimes H=bH^\top/n\), whose Frobenius norm is \(\|b\|_n\|H\|_n\). The triangle inequality gives

\[
\beta_s\alpha_s\le \|b_i\otimes H_i-b_j\otimes H_j\|_F+2S\|U_i-U_j\|_n.
\]

Squaring by Cauchy–Schwarz gives a deterministic positive lower bound for \((e_i-e_j)^\top K(e_i-e_j)\). The common direction satisfies \(\mathbf1^\top K\mathbf1/3\ge3C(0)\) at every time. The conversion of these directional tests into a full eigenvalue bound requires sample-permutation concentration.

## Concentration along the scalar trajectory

On \([0,S]\), solutions of the transformed ascent system are Lipschitz with respect to their initial data in the sum of the operator distance for \(W\) and the normalized Euclidean distances for \(p_a,w\). The bound is uniform over the good initial matrix event and over all initial lower coordinates. To verify it, \(g,\phi\) are both 1-Lipschitz, \(\phi'\) is 2-Lipschitz, and both solutions have bounded readouts pointwise and bounded matrix norms. After expanding a product in the three differential equations, each difference of right sides is bounded by a fixed constant times the current distance. For the matrix equation use \(\|b\otimes H\|_{\rm op}\le\|b\|_n\|H\|_n\), and for \(W^\top b\) use the operator bound. Integration and Grönwall prove the claim. The same bounds make \(f_i,K_{ij}\) Lipschitz functions of these states, and they are uniformly Lipschitz in \(u\).

For a clip level \(R\), initially replace \(P(z)\) by \(P(\operatorname{clip}_R z)\). The clipped initial map on Gaussian coordinates \((A_0,\sqrt n W_0)\) has Lipschitz constant \(O_R(1/\sqrt n)\) in the indicated metric. For each fixed time, each clipped observable on \(\|W_0\|_{\rm op}\le D\) is consequently \(O_{R,s}(1/\sqrt n)\)-Lipschitz. Scalar Gaussian concentration applies through a Lipschitz extension from this event to the whole Euclidean space: for an \(L\)-Lipschitz observable \(J\) use \(\inf_z[J(z)+L\|z-\cdot\|_2]\), with infimum over the event. For any permutation of the three inputs, the difference of a clipped scalar observable and its permuted observable has a distribution symmetric around zero on the event for a transposition, since initial law and event are invariant and the ascent equations are equivariant. Apply the extension to the difference and antisymmetrize it by that transposition. Its centered Gaussian concentration then shows the difference tends to zero in probability. Transpositions generate the permutations. Removing the clip costs at most a fixed stability constant times \(\sum_a\|P(z_a(0))-P(\operatorname{clip}_R z_a(0))\|_n\), whose limit as \(n\to\infty\) can be made arbitrarily small by taking \(R\to\infty\). A fixed fine time mesh and the bounded observable speeds give uniformity on \([0,S]\).

In particular all three scalar predictions are \(o_{\mathbb P}(1)\) apart at all these times, and \(K\) differs by \(o_{\mathbb P}(1)\) in operator norm from its average over the six permutation conjugations. The latter matrix is scalar on the two-dimensional contrast space and scalar on the constant line. Its contrast eigenvalue is the average of \((e_i-e_j)^\top K(e_i-e_j)/2\) over the three unordered pairs. The previous directional estimates thus imply \(\lambda_{\min}(K)\ge4\lambda_s>0\) with probability tending to one, uniformly on all reference times with \(F\ge s/2\), for some deterministic \(\lambda_s\). At the same times the physical reference is an approximate solution of full training at the equal labels: replacing each scalar residual \(F-s\) by \(f_a-s\) introduces \(o_{\mathbb P}(1)\) uniformly in the residual coefficients.

## A width-independent local fitting neighborhood

With \(c_a=W^\top b_a\), one Euler step has the exact updates

\[
\Delta w=-h\sum_b r_b U_b,\qquad
\Delta W=-h\sum_b r_b b_b H_b^\top/n,\qquad
\Delta z_a=-h\sum_b G_{ab}r_b\phi'(z_b)c_b .
\]

Here the middle expression uses the backward vector \(b_b=w\phi'(Z_b)\) of sample \(b\). Fix bounds on \(\|w\|_\infty,\|W\|_{\rm op}\), \(\|r\|_2\le1\). With constants depending on the two parameter bounds and the sample count, the normalized sizes of \(\Delta z_a,\Delta H_a,\Delta Z_a,\Delta U_a\), the operator norm of \(\Delta W\), and \(\|\Delta w\|_\infty\) are all at most \(C_*h\|r\|_2\) for \(h\le1\). Expand the output using the scalar upper Taylor bound \( |\phi(Z+v)-\phi(Z)-\phi'(Z)v|\le \|\phi''\|_\infty v^2/2\). Pairing with the pointwise-bounded readout makes its remainder at most \(C_*h^2\|r\|_2^2\). The products \(\Delta W\Delta H_a\) and \(\langle\Delta w,\Delta U_a\rangle_n\) obey that same bound. This gives

\[
\Delta f_a=\langle\Delta w,U_a\rangle_n+\langle b_a,\Delta W H_a\rangle_n+\langle c_a,\Delta H_a\rangle_n+O(C_*h^2\|r\|_2^2).
\]

The first two terms paired with \(r\) sum to \(-hr^\top K r\). Let \(S_a\in[0,1]^n\) be the coordinatewise secant slope of \(\phi\) over the actual first-layer step, taking \(\phi'(z_a)\) at a zero increment. Exactly \(\Delta H_a=S_a\Delta z_a\). The diagonal contribution of the third term to \(\sum_a r_a\Delta f_a\) equals

\[
-h\sum_a r_a^2\langle c_a^2,S_a\phi'(z_a)\rangle_n\le0 .
\]

The off-diagonal contribution has absolute value at most \(C_*h\gamma\|r\|_2^2\) by Cauchy–Schwarz and \(\|c_a\|_n\le\|W\|_{\rm op}\|w\|_\infty\), where \(\gamma=\max_{a\ne b}|G_{ab}|\). Expanding \(\|r+\Delta f\|_2^2\) now gives a factor \(1-\lambda h\) for the squared residual whenever \(\lambda_{\min}(K)\ge\lambda>0\) and \(h,\gamma\) are sufficiently small for the parameter bounds and \(\lambda\).

Consequently a starting node with \(\lambda_{\min}(K)\ge2\lambda\), the indicated parameter bounds, and sufficiently small \(\|r\|_2\le\rho\) lies in a fitting neighborhood. Enlarge the parameter bounds by one when choosing constants. On every good prefix the geometric estimate gives \(\sum h\|r_k\|_2\le 2\rho/\lambda\). The increment bounds imply that the total drift of \(w,W\) and \(K\) is \(O(\rho/\lambda)\), including the first putative exit node. For \(K\), use the expansions of its two Gram terms and \(\|\Delta b_a\|_n\le\|\Delta w\|_\infty+2\|w+\Delta w\|_\infty\|\Delta Z_a\|_n\). Choose \(\rho\) to keep that drift inside the margins \(1,\lambda\). All subsequent nodes stay inside and \(r\to0\). Every block has finite total movement at each width. For \(A\), use \(\Delta A=-h\sum_a r_a(\phi'(z_a)c_a)x_a^\top\) and its normalized Frobenius norm. For \(W\) its Frobenius increments also obey the same order estimate by its rank-one update.

## Finite-time transfer to raw Euler descent

A star denotes the equal-label orthogonal scalar reference in physical time. Fix a time \(T\); all constants in this subsection may depend on \(s,T\). Couple both initial matrices exactly. Let \(d=\max_a|x_a-e_a|\) and \(\delta=|y-s\mathbf1|\). Linearly interpolate the updated parameters, and recompute all features between nodes. Stop initially when the accumulated residual \(B(t)=\int_0^t\|r_{\lfloor v/h\rfloor}\|_2\,dv\) reaches \(B_0=2+2\sqrt3 S\), or at \(T+1\). On this interval \(\|w\|_\infty\le\sqrt3 B_0\), and integrating the matrix update bounds its operator norm by \(D+3B_0^2\). Residuals are then bounded since \(|f_a|\le\|w\|_\infty\). All parameter and forward feature displacements over part of one step in the indicated normalized norms are \(O(h)\), by the exact displayed Euler updates. In particular the first-layer velocity has bounded normalized Euclidean norm. Operator estimates always use Euclidean operator norm.

For \(t\in[kh,(k+1)h)\) define the vector \(Q_a(t)=-r_{a,k}c_{a,k}\), using the actual preceding node. The interpolated lower preactivations solve
\[
\dot z_a=\phi'(z_a)Q_a+E_a.
\]
The off-diagonal Gram terms in \(E_a\) have time-integrated normalized \(L^1\) norm \(O(\gamma)\), where the normalized \(L^1\) norm is \(n^{-1}\sum_i|v_i|\). The remaining error is \([\phi'(z_{a,k})-\phi'(z_a)]Q_a\). Its time-integrated normalized \(L^1\) norm is \(O(h)\) by Cauchy–Schwarz, because the gate difference has normalized Euclidean norm \(O(h)\), and \(\|Q_a\|_n\) is bounded. Thus \(\int\|E_a\|_{1,n}\le C(\gamma+h)\) and the vector \(L_a=\int |Q_a|\) has \(\|L_a\|_n\le C\), both uniformly on this stopped interval.

For a single coordinate with prescribed \(Q\), the exact unforced propagation from value \(z\) at time \(v\) to time \(t\) is \(\Phi(t,v,z)=P^{-1}(P(z)+\int_v^tQ)\). Its derivative in the initial \(z\) is bounded by \(1+2\int_v^t|Q|\): indeed \(\partial_z\Phi=P'(z)/P'(\Phi)\), \(P'(\Phi)\ge1\), and the derivative of \(p\mapsto P'(P^{-1}(p))\) is \(2\tanh(P^{-1}(p))\). The same bound gives
\[
|z_a(t)-\Phi(t,0,z_a^*(0))|
\le (1+2L_a)(|z_a(0)-z_a^*(0)|+\textstyle\int_0^t |E_a|).
\]
Here \(\Phi\) is applied separately in each row using its actual \(Q_a\). Differentiate \(\Phi(t,v,z_a(v))\) in \(v\) and integrate to verify the forcing inequality.

The good rows \(L_a\le R\) have sensitivity at most \(1+2R\); on the remaining rows the output feature difference is at most two and their fraction is at most \(C^2/R^2\). Also \(n^{-1}\sum|z_a(0)-z_a^*(0)|\le C d\) with probability tending to one, since \(\|A_0\|_{\rm op}/\sqrt n\) is bounded in this fixed input dimension. Since the squared difference of two tanh values is bounded by twice their absolute difference, these estimates bound the normalized feature error by
\[
\omega(d+\gamma+h)=C\inf_{R\ge1}\{\sqrt{(1+2R)(d+\gamma+h)}+1/R\},
\]
which tends to zero at zero. Use \(Q_a^*(t)=-(F^*(t)-s)c_a^*(t)\) for the reference lower forcing. At the common initial value \(z_a^*(0)\) the feature response to replacing \(Q_a\) by \(Q_a^*\) has normalized norm at most \(\int_0^t\|Q_a-Q_a^*\|_n\), since \(g=\phi\circ P^{-1}\) is 1-Lipschitz. We have proved the comparison
\[
\|H_a(t)-H_a^*(t)\|_n\le \omega(d+\gamma+h)+\int_0^t\|Q_a-Q_a^*\|_n.
\]

Write \(D(t)=\|w-w^*\|_n+\|W-W^*\|_{\rm op}+\sum_a\|H_a-H_a^*\|_n\). Let \(\xi_n=\sup_{u\in[0,S],a}|f_a^*(u)-F^*(u)|=o_{\mathbb P}(1)\) on the reference good events. Expanding \(WH_a,w\phi'(Z_a),W^\top b_a,\langle w,U_a\rangle_n\) gives difference bounds \(C D(t)\) in their respective norms. Use the readout supremum bounds for gate products and the operator bounds for matrix actions. Thus all \(\|Q_a-Q_a^*\|_n\) are at most \(C[D(t)+h+\delta+\xi_n]\), including the preceding-node error \(O(h)\). Expanding the two matrix and readout velocity sums gives the same bound for their differences in operator norm and normalized Euclidean norm, since their reference residual coefficients are \(F^*-s\). Integrating, the last displayed estimate and Grönwall's inequality give
\[
\sup_{v\le t} D(v)\le C_{s,T}[\omega(d+\gamma+h)+h+\delta+\xi_n].
\]
The stopping rule is inactive when \(d,h,\delta,\xi_n\) are small enough. Indeed \(\|r_k\|_2\le\sqrt3(s-F^*(t))+C(D(t)+h+\delta+\xi_n)\) on each stopped slab, and \(\int_0^{T+1}(s-F^*)\,dt\le S/3\). This also bounds the actual \(\|w\|_\infty,\|W\|_{\rm op}\) uniformly by constants depending only on \(s\).

Finally choose \(\lambda=\lambda_s\) and the local basin radius \(\rho\) using those last parameter bounds, which are independent of \(T\). Choose \(T=T_s\) so large that \(F^*(t)\ge s/2\) and \(\sqrt3(s-F^*(t))<\rho/3\) for \(t\ge T\) on the good events; the uniform scalar exponential estimate permits this. Choose the input and label neighborhood and the allowable step so small that the finite-time transfer through \(T+1\) keeps the residual perturbation below \(2\rho/3\) and the \(K\) perturbation below \(\lambda_s\), with probability tending to one. For the latter use the same Lipschitz expansion in the distance \(D\) as for the scalar Gram. The mesh node \(k=\lceil T/h\rceil\) then satisfies the basin hypotheses, proving the proposition.
