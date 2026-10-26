# Independent audit of angular collapse and the cone-margin theorem

**Verdict: PASS for the stated mathematical claims in Sections 1–4 of the frozen angular report.** The adaptive construction with rank \(n-1\), its nondegenerate angular minimum, the canonical embedding, the fixed-width full-flow trapping lemma, and the deterministic theorem with a uniform cone margin are correct. The Gaussian probability statements have the claimed quantifiers. Two small proof-language clarifications are supplied below; neither changes a theorem or adds an assumption.

These results do not establish capture from the prescribed zero-readout Gaussian initialization, a width-uniform probability of full-flow collapse, or eventual fitting. The frozen report correctly retains those limitations.

## Scope and frozen inputs

The complete scientific inputs read were:

- `EVEN_MINIMUM_ANGULAR_ESCAPE.md`, SHA-256 `8af2517c4917368c5973489c99fa5697251e5608f3a3ec12181dd6cb2afb0984`;
- `EVEN_MINIMUM_CAPTURE.md`, SHA-256 `5899c661bdebbd893c8200ad0c43e38e41634392ca4791da00d7e73efa385502`, used for the exact model and flow.

The canonical-notation skill, its neural-network reference, and the rigorous-proof skill were applied. A prompt-only subcheck independently verified the cone-margin theorem and its constants. No README, study history, earlier audit, other study, or `STRUCTURAL_ROUTE.md` was read. No experiments or Git operations were performed. The comparison with an independent Wishart calculation in `STRUCTURAL_ROUTE.md` is consequently outside this verdict; none of the proofs certified here requires that comparison.

## Model and angular calculus

Fix an integer \(k>1\), a label \(Y>0\), and a finite width \(n\). The exact model has \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\), with
\[
U=g(A),\quad Z=WU,\quad G=\phi(Z),\quad
g(s)=\tanh^{2k}s,\quad\phi(s)=\tanh^2s,\quad
f=G^\top w/n,
\]
\[
y=(-1,-1,Y)^\top,\qquad r=f-y,\qquad
\mathcal L=\tfrac13\|r\|^2.
\]
The inputs are the three coordinate vectors, and the mobilities are \((n,1,n)\). Thus
\[
\begin{aligned}
\dot w&=-\tfrac23\sum_a r_aG_a,\\
\dot W&=-\tfrac{2}{3n}\sum_a r_a
(w\odot\phi'(Z_a))U_a^\top,\\
\dot A_a&=-\tfrac23r_a\,g'(A_a)\odot
W^\top(w\odot\phi'(Z_a)).
\end{aligned}
\]
The network matrix entering the angular potential is \(S=W^\top\operatorname{diag}(w)W\). Below, \(L>0\) denotes the magnitude of one negative readout, not the loss. Vector norms are Euclidean.

In the angular calculation, \(A\) denotes a single first-layer column. For a symmetric matrix \(S\), the homogeneous potential
\(\mathcal H_S(A)=(A^{2k})^\top S A^{2k}\) has degree \(4k\), and its restriction to the unit sphere is \(V_S(\theta)=\mathcal H_S(\theta)\). Euler's identity and the polar decomposition \(A=R\theta\), \(\|\theta\|=1\), give exactly the report's radial and spherical equations for \(\dot A=-\nabla\mathcal H_S(A)\).

At full support put \(q=1/k\), \(u=\theta^{2k}>0\), \(a=u^{q-1}\), and \(F=u^\top Su\). Then \(\sum_i u_i^q=1\) and \(a^\top u=1\). Lagrange multipliers give
\[
Su=Fa,\qquad
H=S+(1-q)F\operatorname{diag}(u^{q-2}),
\]
where \(2H\) is the constrained Lagrangian Hessian and the constraint tangent is \(a^\perp\). In particular,
\[
Hu=(2-q)Fa,\qquad u^\top Hu=(2-q)F.
\]
For any \(x\), set \(d=x-(a^\top x)u\). Then \(d\in a^\perp\) and
\[
x^\top Hx=(2-q)F(a^\top x)^2+d^\top Hd.
\]
For \(F>0\), a negative direction of \(H\) therefore gives a negative tangent direction, and nonnegative tangent curvature implies \(H\succeq0\).

The correspondence with the actual spherical Hessian is exact. Define
\(T=\operatorname{diag}(2k\theta_i^{2k-1})\). At full support, \(T\) maps \(\theta^\perp\) bijectively onto \(a^\perp\), because \(a^\top Th=2k\theta^\top h\). At a stationary point,
\[
\operatorname{Hess}_{\mathbb S}V_S(\theta)[h,h]
=2(Th)^\top H(Th),\qquad h\perp\theta.
\]
This checks both the nondegeneracy and strict-saddle transfers used later.

If \(\theta_j=0\), the report's perturbation has second derivative
\(-4kV_S(\theta)\). The terms involving the new coordinate are of order \(\varepsilon^{2k}\), which is higher than quadratic because \(k>1\). Thus every positive-valued boundary stationary point has a strictly negative spherical Hessian direction. This conclusion is not asserted for \(k=1\).

## Adaptive positive part and its probability statement

For this construction assume \(n\ge4\), and let \(S=P-Lbb^\top\). Under the report's two-coordinate hypothesis
\[
b_{j_+}>0,\qquad b_{j_-}<0,\qquad
L\|b_J\|^2<M/2,\qquad J=\{j_+,j_-\},
\]
the two active coordinates can be chosen positive with
\(b^\top u=0\), \(\sum_i u_i^q=1\), and \(u_i=\varepsilon\) on \(K=J^c\).

There is a minor regularity clarification in the stated implicit-function argument. Since \(q<1\), \(\varepsilon^q\) is not differentiable at zero. Apply the inverse function theorem instead to the map of the two positive active coordinates
\[
(x,y)\longmapsto
(b_{j_+}x+b_{j_-}y,\ x^q+y^q).
\]
Its Jacobian determinant is
\(q(b_{j_+}y^{q-1}-b_{j_-}x^{q-1})>0\).
Evaluate its local inverse at
\((-\varepsilon\sum_{i\in K}b_i,\ 1-|K|\varepsilon^q)\), which converges to \((0,1)\). This proves the claimed existence and convergence without differentiating in \(\varepsilon\) at zero.

For a unit vector \(e\) supported on \(K\) with zero coordinate sum, one has \(e\perp u,a\). With
\[
\mu=M/2,\qquad F=\frac{M}{4\|a\|^2},\qquad
P=\mu\Pi_{\operatorname{span}(u,e)^\perp}+Faa^\top,
\]
both summands are positive semidefinite. Their kernels intersect in exactly \(\operatorname{span}(e)\): a vector in \(\operatorname{span}(u,e)\) has zero inner product with \(a\) precisely when its \(u\)-coefficient is zero. Hence
\[
\ker P=\operatorname{span}(e),\quad
\operatorname{rank}P=n-1,\quad
\|P\|_{\rm op}\le3M/4,\quad Pu=Fa.
\]
The stationary value for \(S\) is indeed \(F>0\), since \(b^\top u=0\).

The Hessian estimate is valid with all stated powers. Let
\(D=(1-q)F\operatorname{diag}(u^{q-2})\), and decompose \(b=b_0+h\) as in the report. At fixed width and fixed row,
\[
F\asymp\varepsilon^{2-2q},\qquad
h_J=O(\varepsilon),\qquad h_K=b_K,
\]
so
\[
h^\top D^{-1}h
=O(\varepsilon^2/F)+O(\varepsilon^{2-q}/F)
=O(\varepsilon^{2q})+O(\varepsilon^q)\longrightarrow0.
\]
Here the constants may depend on the fixed row and width. Because \(b_0\perp u,e\), weighted Cauchy–Schwarz gives exactly the report's lower bound for \(H=P-Lbb^\top+D\). One can first choose \(\eta>0\) so that
\(\mu-L(1+\eta)\|b_J\|^2>0\), then choose \(\varepsilon>0\) so that the coefficient of \(z^\top Dz\) is positive. Since \(D\) is positive definite, this proves \(H\succ0\), not merely semidefiniteness. The resulting angular minimum is nondegenerate.

For independent \(b_i\sim N(0,1/n)\), the probability that one coordinate lies in each of
\[
(0,\sqrt{M/(8L_n)})\quad\hbox{and}\quad
(-\sqrt{M/(8L_n)},0)
\]
tends to one whenever \(L_n=o(n^3)\). Each interval has probability comparable to
\(\min(1,\sqrt{n/L_n})\), with fixed \(M>0\), so its expected count diverges and its empty-count probability is at most the exponential of minus that expected count. The selected pair satisfies the required strict inequality with slack.

Also,
\[
b_+^\top Sb_+\le
M\|b_+\|^2-L\|b_+\|^4<0
\quad\hbox{if }L\|b_+\|^2>M.
\]
The Gaussian limit \(\|b_+\|^2\to1/2\) makes every fixed \(L>4M\) sufficient with probability tending to one. This is a probability statement about the one row \(b\); the remaining matrix is constructed adaptively from it.

For each fixed \(\varepsilon\), the kernel vector \(e\) has mixed signs, so \(P\) is strictly positive on nonzero nonnegative vectors. Nevertheless,
\[
\inf_{z\ge0,\ \|z\|=1}z^\top Pz
\le\frac{F}{\|u\|^2}\longrightarrow0.
\]
Thus this example supplies no cone margin uniform in its small parameter. There is no contradiction with the later theorem requiring a fixed \(\lambda>0\).

## Canonical embedding and the fitted third sample

The extra row event in Section 3 is sufficient. Writing
\[
v=\tfrac12\left(\mathbf1-
\frac{b^\top\mathbf1}{\|b\|^2}b\right)
\]
gives \(b^\top v=0\) and \(v_i\in[1/4,3/4]\). Its Gaussian probability tends to one because \(b^\top\mathbf1=O_{\mathbb P}(1)\), \(\|b\|^2\to1\), and \(\|b\|_\infty\to0\) in probability. The additional norm bound \(\|b\|^2\le2\) also holds with probability tending to one.

For \(e=(e_\ell-e_m)/\sqrt2\), the projection of \(v\) onto \(\operatorname{span}(u,e)\) has squared norm tending, as \(\varepsilon\to0\) at fixed width, to at most
\[
\|v_J\|^2+(v^\top e)^2\le9/8+1/8=5/4.
\]
It can therefore be bounded by \(2\) by taking \(\varepsilon\) sufficiently small. Since \(\|v\|^2\ge n/16\), for \(n\ge64\),
\[
v^\top Pv\ge\frac M2(n/16-2)\ge Mn/64.
\]
This confirms the report's absolute constant. Choosing \(\varepsilon\) after the row and width is essential and explicitly allowed by the fixed-width construction.

The factorization \(P=R^\top R\) needs exactly \(n-1\) rows. An orthogonal transformation of those rows can send \(Rv\) to the constant vector with the same norm. For \(B=2M\), the resulting
\[
W=\begin{pmatrix}R/\sqrt B\\b^\top\end{pmatrix},
\qquad w=(B,\ldots,B,-L)^\top
\]
realizes \(S=P-Lbb^\top\) with the canonical network normalization. In fact the matrix itself is bounded:
\[
\|W\|_{\rm op}^2\le\|P\|_{\rm op}/B+\|b\|^2\le19/8.
\]

For \(U_3=tv\), the negative row contributes zero and
\[
f_3(t)=\frac{B(n-1)}n
\tanh^2\!\left(t\sqrt{\frac{v^\top Pv}{B(n-1)}}\right).
\]
The squared argument at \(t=1\) is at most
\(27n/[128(n-1)]<1\). Using \(\tanh^2z\ge z^2/2\) on \([-1,1]\) gives
\[
f_3(1)\ge\frac{v^\top Pv}{2n}\ge M/128=2Y
\]
when \(M=256Y\). The function is strictly increasing for \(t>0\), starts at zero, and therefore has a unique fitting value \(t\in(0,1)\). Each feature \(tv_i\in(0,1)\) is realized by the finite coordinate
\(A_{i3}=\operatorname{arctanh}((tv_i)^{1/(2k)})\).

Setting \(A_1=A_2=0\) then gives a stationary point of the full canonical equations with loss \(2/3\). When the preceding strict noncopositivity condition is imposed, its \(S\) remains noncopositive. This stationary point is not asserted to be a local minimum of the full loss; the claim is attraction from an open angular sector.

## Full-flow local lifting

The lifting lemma is valid at fixed finite width. Its proof accounts for both bad columns and all shared parameters, with no frozen-parameter assumption.

Let \(\beta=(W,w,A_3)\), and consider a stationary point with \(A_1=A_2=0\), \(f_3=Y\), and a positive-valued nondegenerate spherical local minimum \(\theta_*>0\) of \(V_{S_*}\). For each nonzero bad column put \(R_a=\|A_a\|\), \(\theta_a=A_a/R_a\), where \(a=1,2\). The exact Taylor expansions on a compact neighborhood are
\[
g(A_a)=A_a^{2k}+O(R_a^{2k+2}),\qquad
g'(A_a)=2kA_a^{2k-1}+O(R_a^{2k+1}),
\]
and \(\phi'(z)=2z+O(z^3)\). They give exactly
\[
\begin{aligned}
\dot R_a&=-\tfrac{8k}{3}r_aR_a^{4k-1}
V_{S(\beta)}(\theta_a)+O(R_a^{4k+1}),\\
\dot\theta_a&=-\tfrac23r_aR_a^{4k-2}
\nabla_{\mathbb S}V_{S(\beta)}(\theta_a)+O(R_a^{4k}).
\end{aligned}
\]
There are no missing mobility or normalization factors.

A sufficiently small spherical ball about \(\theta_*\) has positive potential and positive definite spherical Hessian. The leading angular vector field points strictly inward on its boundary. Small changes in \(\beta\) and the relative \(O(R_a^2)\) angular error preserve this sign. Also \(r_a=1+O(R_a^{4k})\) for \(a=1,2\), so the residuals remain positive. On this neighborhood,
\[
-CR_a^{4k-1}\le\dot R_a\le-cR_a^{4k-1}.
\]
In particular, \(R_a\) cannot reach zero in finite time, decreases to zero if trapping persists, and
\[
\int_0^T R_a^{4k}\,dt
\le\frac{R_a(0)^2}{2c}
\]
for every time \(T\) before a possible exit. The last inequality follows directly by differentiating \(R_a^2\).

The transverse residual estimate closes that trapping argument. Define the mobility-weighted output Gram matrix \(\mathcal K\) by
\(\dot r=-(2/3)\mathcal K r\). For \(a=1,2\), orthogonal inputs make the first-layer cross term vanish exactly, leaving
\[
\mathcal K_{3a}=\frac1nG_3^\top G_a
+\frac1{n^2}(U_3^\top U_a)
(w\odot\phi'(Z_3))^\top(w\odot\phi'(Z_a))
=O(R_a^{4k}).
\]

The second small wording correction is the justification of \(\mathcal K_{33}>0\). A nonzero first-layer feature column alone is insufficient in general. Here the existing assumption \(f_3=Y>0\) implies \(G_3\ne0\), and the readout contribution gives
\[
\mathcal K_{33}\ge\|G_3\|^2/n>0.
\]
Continuity supplies \(\mathcal K_{33}\ge\kappa>0\) in a neighborhood. No new hypothesis is needed.

Variation of constants in the exact scalar equation for \(r_3\) now gives, up to any exit time,
\[
\int_0^T|r_3(t)|\,dt
\le C\left(|r_3(0)|+
\sum_{a=1}^2\int_0^T R_a(t)^{4k}\,dt\right).
\]
The exact remaining parameter equations obey
\[
\|\dot\beta\|\le C(|r_3|+R_1^{4k}+R_2^{4k}),
\]
so their movement before exit is at most
\[
C\bigl(|r_3(0)|+R_1(0)^2+R_2(0)^2\bigr).
\]
Choose the initial \(\beta\)-displacement, residual, and radii sufficiently small relative to the fixed trapping neighborhood. This estimate prevents a parameter exit, and the inward angular field prevents an angular exit. The trajectory stays in a compact neighborhood and consequently exists for all time. The radial comparison gives \(A_1,A_2\to0\); the exponentially damped convolution gives \(r_3\to0\); finite total \(\beta\)-movement gives convergence of all remaining parameters. Strict noncopositivity persists by continuity after shrinking the neighborhood.

The allowed initial states form an open set of the full parameter space. Its size, its angular radius, and every local constant may depend on the width and on the constructed row and matrix. Its readouts are near \((B,\ldots,B,-L)\), so this argument does not give an intersection with, or probability under, the prescribed initialization \(w(0)=0\).

## Uniform cone margin and adaptive matrices

The theorem assumes a symmetric \(P\) satisfying
\[
\|P\|_{\rm op}\le M,\qquad
z^\top Pz\ge\lambda\|z\|^2\quad(z\ge0),
\qquad0<\lambda\le M.
\]
Define \(b_+=\max(b,0)\), \(b_-=\max(-b,0)\),
\(d=\min(\|b_+\|^2,\|b_-\|^2)>0\), and \(G=\|b\|^2\). Assume every coordinate set of cardinality at least \(3n/4\) has row energy at least \(\eta>0\).

At an interior stationary point with \(F>0\), let \(m=b^\top u\). Testing \(Pu-Lbm=Fa\) against \(b_+\) when \(m\ge0\), and against \(b_-\) when \(m<0\), proves
\[
L|m|\sqrt d\le M\|u\|.
\]
Consequently the first threshold \(L\ge2M^2/(\lambda d)\) gives
\[
F\ge\lambda\|u\|^2-Lm^2
\ge\tfrac\lambda2\|u\|^2,
\]
while stationarity also gives
\[
F\|a\|\le M(1+\sqrt{G/d})\|u\|.
\]
Therefore
\[
\|u\|^2\|a\|^2\le C,
\qquad C=\left[\frac{2M(1+\sqrt{G/d})}{\lambda}\right]^2.
\]

For \(v=u/\|u\|\), the normalization implies
\[
\sum_i v_i^{-2(1-q)}
\le C\left(\sum_i v_i^q\right)^2
\le Cn^{2-q}.
\]
With \(\alpha=(4C)^{-1/[2(1-q)]}\), fewer than \(n/4\) coordinates can satisfy \(v_i<\alpha/\sqrt n\). On the complementary set \(J\),
\[
\sum_i v_i^q\ge\tfrac34\alpha^q n^{1-q/2},
\qquad
(1-q)Fu_i^{q-2}
\le\frac43(1-q)M\alpha^{-2}=D_{\max}.
\]
This verifies the exact exponent and factor in the report's \(D_{\max}\).

Testing \(H\) against \(x=b_J\), extended by zero outside \(J\), yields
\[
x^\top Hx\le
\|b_J\|^2(M+D_{\max}-L\|b_J\|^2)<0
\]
when \(L>(M+D_{\max})/\eta\). The vector
\(x-(a^\top x)u\in a^\perp\) has an even smaller \(H\)-quadratic value, by the decomposition proved above. The spherical Hessian therefore has a negative direction. Together with the boundary argument, this proves the theorem for every positive-valued angular stationary point, including degenerate candidates for local minima.

For \(b_i\sim N(0,1/n)\), all three row conditions have exponentially small exceptional probability. The norm and sign-part bounds follow from the finite exponential moments of \(N^2\) and \(N^2\mathbf1_{\{N>0\}}\). For the subset condition, fewer than \(n/4\) coordinates have \(|\sqrt n b_i|<1/10\), except on an exponentially unlikely binomial event. Every set of at least \(3n/4\) coordinates then contains at least \(n/2\) coordinates with squared size at least \(1/(100n)\), giving energy at least \(1/200\). The stated \(\eta=1/400\) is conservative. Integer cardinalities do not weaken these bounds.

On \(G\le2\), \(d\ge1/4\),
\[
C\le4(1+\sqrt8)^2(M/\lambda)^2
<64(M/\lambda)^2,
\qquad
2M^2/(\lambda d)\le8M^2/\lambda.
\]
The report's Gaussian substitutions are valid. For fixed \(k>1\), \(M\), and \(\lambda\), the resulting sufficient \(L\) is fixed independently of width. The same row event works simultaneously for every \(P\) satisfying the deterministic hypotheses, even when \(P\) is selected adaptively from \(b\). No independence between \(P\) and \(b\) was used.

## Claim boundary and disposition

The fixed-width existence result and the uniform-margin exclusion theorem both survive the audit. The two suggested wording changes are to apply the inverse function theorem in the two active coordinates and to justify \(\mathcal K_{33}>0\) from \(f_3=Y>0\), as detailed above.

The exclusion theorem concerns positive-valued angular stationary points of a fixed matrix. It does not exclude zero-valued angular stationary points, prove avoidance of evolving saddle stable sets, control additional negative rows, or establish that trained row geometry and a positive cone margin persist. The collapse-sector construction establishes an open basin near specifically engineered nonzero readouts, without an initialization-probability conclusion. These distinctions are stated correctly in the frozen report. No substantive repair or additional scientific input is needed for the scoped conclusions certified here.
