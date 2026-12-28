# Critical residuals for the original three samples

Let \(X=[e_1,e_2,(3e_1+4e_2)/5]\), let \(q=(3,4,-5)^\top\), and take \(y=sq\) with \(s>0\). Thus \(\ker X=\operatorname{span}(q)\). For width \(n\), put
\[
 U=AX,\qquad H=\tanh U,\qquad Z=WH,\qquad T=\tanh Z,\qquad f=T^\top w/n,\qquad r=y-f.
\]
The squared loss used here is \(L=\|r\|_2^2/2\). Multiplying it by a fixed averaging factor rescales gradients. Write \(D(t)=1-\tanh^2t\), entrywise, let \(h_j,z_j\) be rows of \(H,Z\) written as vectors in \(\mathbb R^3\), and write \(\mathbb E_n\) for the empirical row average. Define \(K=H^\top H/n\), \(u_j=r\odot D(z_j)\), and the matrix \(V\) by \(V_{j,:}=w_ju_j^\top\). The squared gradient in the parameter metric for mobilities \((n,1,n)\) in the order \((A,W,w)\) is the sum
\[
 G_w=\mathbb E_n(r^\top\tanh z_j)^2,\qquad
 G_W=\mathbb E_n w_j^2 u_j^\top K u_j,\qquad
 G_A=\|(D(U)\odot W^\top V)X^\top\|_F^2/n.
\]
These identities follow by differentiating \(T^\top w/n\) through its two layers.

## A width-uniform gap, including collapse of the first layer

**Proposition.** Fix any \(0<d<s/\sqrt2\) and \(B<\infty\). At every width, whenever \(\|y-f\|_2\le d\), \(\|w\|_2/\sqrt n\le B\), and \(\|W\|_{\rm op}\le B\), the smallest eigenvalue of the three-by-three tangent Gram is bounded below by a positive constant depending only on \(s,d,B\). Here the tangent Gram is \(J M J^\top\), where \(J\) is the Jacobian of \(f\) and \(M\) multiplies the Euclidean blocks \((A,W,w)\) by \((n,1,n)\). There is no assumption on \(A\). In particular \(G_w+G_W+G_A\ge c(s,d,B)\|r\|_2^2\), including arbitrarily close to interpolation. Every finite stationary point therefore has residual norm zero or at least \(s/\sqrt2\).

**Proof.** A failure gives networks satisfying the bounds and unit vectors \(\rho_n\in\mathbb R^3\) along which the tangent Gram tends to zero in quadratic form. The three nonnegative block formulas above with \(r\) replaced by \(\rho_n\) must each vanish in the limit. In this proof \(u_j=\rho_n\odot D(z_j)\), and the gradient block names refer to these test covectors. Passing to a subsequence, let \(\rho_n\to\rho\) with \(\|\rho\|_2=1\) and \(f\to f_*\) with \(\|y-f_*\|_2\le d\). Each coordinate of \(f_*\) has the sign of its label. Its three absolute values are nonzero and distinct, since any two label magnitudes differ by at least \(s\), and \(|y_i-f_{*,i}|+|y_j-f_{*,j}|\le\sqrt2d\). Take a further subsequence with \(K\to K_*\). The empirical laws of \((z_j,w_j)\) are tight because \(\|Z\|_F/\sqrt n\le\sqrt3\|W\|_{\rm op}\) and \(w\) has bounded second moments. Write \((z,w)\) for a weak limit. Uniform integrability of \(|w_j|\) gives \(f_*=\mathbb E[w\tanh z]\). For every \(v\in\ker K_*\),
\[
 \mathbb E_n(z_j^\top v)^2\le\|W\|_{\rm op}^2v^\top K v\to0.
\]
Consequently \(z\in\operatorname{range} K_*\) almost surely. Vanishing of \(G_w,G_W\) yields, almost surely,
\[
 \rho^\top\tanh z=0,\qquad w K_*^{1/2}(\rho\odot D(z))=0.
\]
For the second statement, replacing \(K\) by \(K_*\) costs \(o(1)\) by the uniform second moment of \(w\) and boundedness of \(u_j\). Truncation of nonnegative continuous integrands passes the resulting zero identities to the limit.

If \(K_*\) has rank zero, \(z=0\). If it has rank three, positivity of \(D\) at every finite \(z\) forces \(w=0\). Both give \(f_*=0\).

If \(K_*\) has rank one, choose a unit vector \(v\) spanning its range. Then \(z=t v\), and the two identities above say that \(g(t)=0\) and \(w g'(t)=0\) for \(g(t)=\rho^\top\tanh(tv)\). A zero or repeated coordinate magnitude of \(v\) forces the same zero or equal magnitudes in \(f_*\). We may therefore take the three \(|v_i|\) positive and distinct. The coefficients of \(t,t^3,t^5\) in \(g\) and the Vandermonde determinant in \(v_i^2\) show that \(g\) cannot vanish identically. The odd function \(g(t)\prod_i\cosh(tv_i)\) is a sum of at most eight exponentials with real exponents \(\pm v_1\pm v_2\pm v_3\). A nonzero sum with \(m\) distinct real exponents has at most \(m-1\) real zeros counted with multiplicity. Indeed, dividing out one exponential and differentiating removes one term, and Rolle's theorem gives the induction. Two distinct positive double roots would give at least nine real zeros including their negatives and the origin. Therefore all nonzero active rows with \(w\ne0\) have \(z=\pm t_0v\) for one \(t_0>0\), and \(f_*\) is a scalar multiple of \(\tanh(t_0v)\).

The limiting law of \(h_j\) is supported on \(\operatorname{span}(v)\) and has nonzero second moment. Each \(h_j=\tanh(a_j^\top X)\) has the signs of a linear functional on the three inputs wherever its coordinates are nonzero. By \(Xq=0\), the two open orthants with signs \(\pm\operatorname{sign}(q)\) never occur, including for any limit point in their interiors. Since some nonzero multiple of \(v\) lies in the support, \(f_*\) cannot have the signs of \(q\).

Suppose finally that \(K_*\) has rank two, and take a unit null vector \(v\). Since \(f_*\ne0\), the limiting law gives positive probability to \(w\ne0\). On those rows,
\[
 v^\top z=0,\qquad \rho^\top\tanh z=0,\qquad \rho\odot D(z)=\lambda v,\quad \lambda\ne0.
\tag{1}
\]
The supports of \(\rho\) and \(v\) therefore agree. If \(\rho\) has one nonzero coordinate, its pairing with every top activation forces that fitted coordinate to vanish. For support on two coordinates \(i,j\), (1) implies \(\sum_p v_p z_p=\sum_p v_p\sinh(2z_p)=0\). The latter equality follows from \(\rho_p=\lambda v_p\cosh^2z_p\). Since \(\sinh(2t)/t\) is strictly increasing in \(|t|\) for \(t\ne0\), both nonzero participating coordinates have equal magnitude and a sign relation fixed by \(v\), or both vanish. Summing all active rows gives equal fitted magnitudes on that pair.

It remains to treat full support. Orient \(v\) so \(\tau_i=v_i/\rho_i>0\) and \(\lambda>0\) in (1). If all \(\tau_i\) agree, all \(|z_i|\) agree on each active row. A full-support vector is orthogonal to at most one antipodal pair of cube signs in three dimensions. Indeed, two distinct lines of cube signs would give, after taking their sum or difference, a nonzero vector supported on one coordinate and orthogonal to \(v\). Thus all active outputs are scalar multiples of one cube sign, contradicting distinct fitted magnitudes. If precisely two \(\tau_i\) coincide, the corresponding two \(|z_i|\) coincide. Grouping the equal magnitudes in the two moment identities \(\sum v_i z_i=\sum v_i\sinh(2z_i)=0\) forces the singleton coordinate to be zero on every active row, again impossible.

For three distinct \(\tau_i\), all three coordinates of every active \(z\) are nonzero. A zero would leave two unequal magnitudes in the two moment equations. Those equations require the signs of \(v_i z_i\) at the two outer magnitudes to coincide, with the middle magnitude carrying their opposite sign. This follows by eliminating the middle term using \(\sinh(2|z_i|)/|z_i|\), which is strictly ordered. The ordering of \(|z_i|\) is fixed by that of \(\tau_i\). Thus up to global sign the coordinate signs \(\epsilon_i\) of \(z_i\) are fixed. Write
\[
 x_i(t)=\epsilon_i\operatorname{artanh}\sqrt{1-t\tau_i},\quad
 F(t)=\sum_i \rho_i\tanh x_i(t),\quad J(t)=\sum_i v_i x_i(t),\qquad 0<t<1/\max_i\tau_i.
\]
Active \(z\) have \(z=\pm x(t)\) at a common zero of \(F,J\), with \(t=\lambda\). Direct differentiation gives \(J'(t)=F'(t)/t\). Orient \(\epsilon\) so the outer signs of \(\rho_i\epsilon_i\) are positive. Let \(m\) denote the middle index. Dividing \(F(t)\) by \(\sqrt{1-t\tau_m}\) gives a sum of two positive multiples of \(\sqrt{1+(\tau_m-\tau_i)p}\), minus a constant, where \(p=t/(1-t\tau_m)\). This is strictly concave in \(p\). If \(F,J\) vanished at two points \(a<b\), then \(F>0\) on their interior, while integration by parts would give
\[
 0=J(b)-J(a)=[F(t)/t]_a^b+\int_a^b F(t)/t^2\,dt>0.
\]
There is therefore one active vector \(z_0\) up to sign and one positive \(\lambda_0\). In particular \(f_*=c\tanh z_0\) for \(c\ne0\). From \(v^\top z_0=0\) and \(\operatorname{sign}(f_*)=\operatorname{sign}(q)\), the signs of \(v\) differ from both global orientations of \(q\).

To use the first-layer gradient, set \(\beta_j=v^\top u_j\) and \(b=W^\top(w\odot\beta)\). Its empirical second moment is bounded by the assumptions. The two positive eigenvalues of \(K_*\) yield
\[
 \mathbb E_n w_j^2\|u_j-\beta_jv\|_2^2\to0.
\]
Multiplication of this error by \(W^\top\) preserves its convergence to zero in normalized Frobenius norm. Thus \(G_A\to0\) implies \(\mathbb E_n\|b_jX(v\odot(1-h_j^2))\|_2^2\to0\). In a limiting law of \((h_j,b_j)\), we have \(v^\top h=0\) and \(bX(v\odot(1-h^2))=0\) almost surely. On \(b\ne0\), the vector \(v\odot(1-h^2)\) is proportional to \(q\). If all \(|h_i|<1\), its signs would be those of \(v\), which is impossible. If any \(|h_i|=1\), the proportionality factor vanishes, and full support of \(v\) forces all \(|h_i|=1\). Hence \(\mathbb E[bh]\) belongs to the span of the cube signs orthogonal to \(v\), a space of dimension at most one.

The exact cross-layer identity is \(H^\top b/n=Z^\top(w\odot\beta)/n\). Its left side converges to \(\mathbb E[bh]\) by the second moment bound on \(b\). For each coordinate \(i\), the right side differs from \(\mathbb E_n[w_j \rho_{n,i}D(z_{j,i})z_{j,i}/v_i]\) by a quantity tending to zero by Cauchy–Schwarz and the bounded second moment of \(z\). Since \(tD(t)\) is bounded and continuous, uniform integrability of \(|w_j|\) passes this last average to the limit. On the active limiting rows it equals \(\lambda_0c z_{0,i}\) after summation. Thus \(\mathbb E[bh]=\lambda_0 c z_0\ne0\). The vector \(z_0\) must be a multiple of a cube sign, contradicting the three distinct magnitudes of \(f_*\). This completes the proof.

## What saturation and concentration can realize

Both bounds in the proposition matter for a width-uniform statement over arbitrary configurations. For the first two examples choose \(H\) by repeating equal populations of the first-layer rows produced by \(A\)-rows \((B,0),(0,B),(B,B)\) with \(B>0\) fixed and large. As \(B\to\infty\) these feature rows tend to \((1,0,1),(0,1,1),(1,1,1)\), which are independent. Fix a finite \(B\) for which \(K\) is positive definite. Every desired second preactivation matrix \(Z\) is realized by \(W=Z(H^\top H)^{-1}H^\top\).

* **Sharp endpoint at bounded readout and diverging middle weights.** Give half the second rows preactivation \(t(1,1,1)\) and half \(t(1,1,-1)\). Set their readouts to \(-3s/(2\tanh t)\) and \(17s/(2\tanh t)\), respectively. Then \(f=s(7/2,7/2,-5)\) exactly and \(\|r\|_2=s/\sqrt2\). Here \(G_w=0\), \(G_W=O(e^{-4t})\), and \(G_A=O(t^2 e^{-4t})\) as \(t\to\infty\), using \(\|W\|_{\rm op}=O(t)\). This realizes the endpoint with full first-feature rank.
* **Concentration at bounded middle weights.** Fix \(0<\delta<1\). The three signs \(\sigma_1=(1,1,-1), \sigma_2=(1,-1,-1), \sigma_3=(-1,1,-1)\) satisfy \(q=\sum_i c_i\sigma_i\) with \(c=(7/2,1/2,1)\). Give each sign a fraction \(p\) of rows with \(z=t\sigma_i\), \(w=s(1-\delta)c_i/(p\tanh t)\), and set \(z=w=0\) on the remaining rows. Take \(p\downarrow0\) along rational proportions and \(t=\log(1/p)\). The prediction is \(f=(1-\delta)y\) exactly. The first Gram is fixed, \(\|W\|_{\rm op}=O(\sqrt p\,t)\), and \(\mathbb E_n|w|\) is bounded. Yet \(G_w=O(p)\), \(G_W=O(p^{-1}e^{-4t})\), and \(G_A=O(t^2 e^{-4t})\), while \(\mathbb E_n w^2\) is of order \(1/p\). These states have any prescribed sufficiently small positive residual and \(f^\top r>0\). Their construction concerns the ambient parameter space. It gives no Gaussian-Euler trajectory approaching them.

* **Concentration in the first layer at bounded readout.** Fix any \(0<d<s/\sqrt2\). Choose a unit vector \(u\) with \(y^\top u=d\), and put \(r=du,\ f=y-r\), so \(r^\top f=0\). Give three groups of first rows, each of fraction \(p\), preactivations from positive multiples of \((1,1),(2,-1),(1,-2)\), respectively. Their sign rows are \((1,1,1),(1,-1,1),(1,-1,-1)\), which are independent. Scale each direction so every preactivation has magnitude at least \(t=\log(1/p)\), leaving all other first rows zero. Then \(K/p\) converges to a positive definite matrix and \(\|A\|_F/\sqrt n=O(\sqrt p\,t)\). Choose \(M>\|f\|_\infty\), put \(z_j=\operatorname{artanh}(f/M)\), \(w_j=M\) for every top row, and take \(W=Z(H^\top H)^{-1}H^\top\). The columns of \(W\) corresponding to zero first rows vanish. Moreover, \(\|W\|_{\rm op}=O(p^{-1/2})\), and it diverges at this rate since \(\|Z\|_{\rm op}\asymp\sqrt n\) and \(\|H\|_{\rm op}=O(\sqrt{np})\). The readout gradient is zero, \(G_W=O(p)\), and \(G_A=O(e^{-4t}/p)\) since \(D(U)\le4e^{-2t}\) on the active columns of the backward map. Thus bounded readout, arbitrarily small RMS first weights, and positive residual of any prescribed norm \(d\) coexist with vanishing gradients.

The first construction establishes sharpness of the residual floor for the first-Gram estimate below when middle weights can diverge. The second and third constructions show that dropping either norm bound in the compactness proposition permits approximate stationary residuals strictly inside its forbidden interval.

## A trajectory estimate allowing unbounded readout and middle weights

For fixed positive step \(\eta\), the Euler readout update from zero is \(w_{k+1}=w_k+\eta T_k r_k\) in the present loss normalization. If \(\sup_k\|r_k\|_2<\infty\), then \(\|w_k\|_\infty\le Ck\), independently of width. Suppose the total squared gradients \(G_k\) have finite sum and \(K_k\succeq cI/(1+k)\) for some \(c>0\). This also applies to a width-first limit with the same row averages and estimates. Every limiting loss along a subsequence with \(kG_k\to0\) has residual norm zero or at least \(s/\sqrt2\). Such a subsequence always exists, since the harmonic series diverges. In particular, a convergent loss strictly below \(s^2/4\) must converge to zero under these hypotheses.

To see this, pass along the chosen subsequence to \(r_k\to r_*\ne0\), and denote its support by \(S\). The middle gradient gives \(\mathbb E_n w_j^2 D(z_{j,i})^2\to0\) on \(S\) because \(G_W/\lambda_{\min}(K)\to0\). Fix a small constant \(\gamma>0\). The rows with \(\min_{i\in S}|\tanh z_{j,i}|<1-\gamma\) carry \(o(1)\) total mean absolute readout, by this bound and Cauchy–Schwarz. On all other rows round their activations on \(S\) to the cube sign \(\sigma\). The mean error weighted by \(|w_j|\) is \(o(1)\) since \(1-|\tanh z|\le D(z)\). Choose \(\gamma\) so small that whenever \(r_{*,S}^\top\sigma\ne0\), rounding changes its pairing by less than one quarter of the smallest nonzero pairing with a sign. Convergence of \(r_k\) then bounds \(|r_k^\top\tanh z_j|\) away from zero on every such row. Their fraction is \(O(G_w)\) and their mean absolute readout is \(O(kG_w)=o(1)\). Thus
\[
 f_{*,S}\in\operatorname{span}\{\sigma\in\{-1,1\}^{S}:r_{*,S}^\top\sigma=0\}.
\]
Coefficients of the sign combinations need not converge because the span is closed. For \(|S|=1\) this yields a zero fitted coordinate. For \(|S|=2\) the span is zero or a single sign line. For \(|S|=3\) full support again allows at most one sign line. A nonzero such fit on two or more support coordinates equates two absolute fitted values, costing residual at least \(s/\sqrt2\). These implications prove the assertion.

The argument does not establish the first-Gram lower bound, summability of the Euler squared gradients, entry into the low-loss interval, or bounded trained norms for the canonical Gaussian trajectory. The compactness proposition applies even with complete loss of the smallest Gram eigenvalue. Together the two results identify which simultaneous escapes a positive low-loss limit would have to exploit.

A second necessary collapse concerns the matrix \(Z^\top Z/n\) of second preactivations. Indeed \(ZV^\top/n=W(HV^\top/n)\), and hence
\[
 \mathbb E_n w_j^2 u_j^\top (Z^\top Z/n)u_j
 =\|ZV^\top/n\|_F^2\le \|W\|_{\rm op}^2G_W .
\]
If the initial operator norm is bounded and \(\sum_kG_k<\infty\), the Euler updates give \(\|W_k\|_{\rm op}=o(\sqrt k)\). To see this, split the sum of increments at a fixed index \(m\) and use Cauchy–Schwarz on the tail to get \(\limsup_k\|W_k\|_{\rm op}/\sqrt k\le\eta(\sum_{j\ge m}G_{W,j})^{1/2}\). Thus the right side tends to zero along \(kG_k\to0\). A lower bound on \(\lambda_{\min}(Z^\top Z/n)\) along those times again suffices for the rounding proof. If the loss converges inside \((0,s^2/4)\), then both \(k\lambda_{\min}(K_k)\) and \(\lambda_{\min}(Z_k^\top Z_k/n)\) must tend to zero along every subsequence with \(kG_k\to0\). Otherwise a further subsequence has one of the two lower bounds and a convergent residual vector, contradicting the rounding conclusion.

## Simultaneous Euler steps and concentration of derivatives

Here is a sufficient regularity condition for turning the tangent bound into actual Euler descent. The example following it identifies an obstruction to using second moments alone.

Fix \(d<s/\sqrt2\), and suppose an Euler trajectory after some step has initial residual norm at most \(d\). On the states subsequently encountered in this ball assume the bounds \(B\) in the proposition and a common modulus of uniform integrability for the empirical squares of \(w_j\) and all three columns
\[
 b_{:,i}=W^\top(w\odot D(Z_{:,i})),\qquad i=1,2,3 .
\]
That is, the supremum of the empirical squared mass on \(\{|\xi|>R\}\) tends to zero as \(R\to\infty\) for each coefficient \(\xi\). There exists a step threshold depending only on these bounds, \(d,s\), and this modulus such that every smaller positive fixed step gives geometric convergence from the specified step onward. Width-uniform \(2+\epsilon\) moment bounds on these four columns suffice. The hypothesis refers to the particular trained path.

To prove this, set \(h=\eta\|r\|_2\), and denote increments by \(\Delta\). From the three gradient formulas and \(\|H\|_F/\sqrt n\le\sqrt3\), each of \(\|\Delta A\|_F/\sqrt n,\|\Delta W\|_F,\|\Delta w\|_2/\sqrt n\) is \(O_B(h)\). The same estimate in normalized Frobenius norm applies to \(\Delta U,\Delta H\), and \(\Delta Z=W\Delta H+\Delta W H+\Delta W\Delta H\), using bounded \(\|W\|_{\rm op}\) and the unit Lipschitz bound for tanh. Its last term has normalized norm \(O_B(h^2)\).

For any column perturbation \(v\) with empirical RMS \(O(h)\) and coefficient \(\xi\) with the stated integrability, one has uniformly
\[
 \mathbb E_n |\xi|\min(|v|^2,|v|)=o(h).
\]
On \(|v|\le\sqrt h\) this follows by Cauchy–Schwarz and the factor \(\sqrt h\). The complementary set has fraction \(O(h)\), and Cauchy–Schwarz there uses the vanishing mass of \(\xi^2\) on sets of vanishing fraction. The scalar tanh Taylor remainder is bounded by a fixed multiple of \(\min(|v|^2,|v|)\). Linearize the top tanh using \(\xi=w\), then move \(W\) to its transpose and linearize the first tanh using \(\xi=b_{:,i}\). The products \(\Delta w^\top\Delta T/n\) and the contribution of \(\Delta W\Delta H\) are \(O_B(h^2)\). This gives
\[
 f^+-f=\eta JMJ^\top r+e,\qquad \|e\|_2=o(h)
\]
uniformly in the stated family. The Gram has uniformly bounded operator norm from the three gradient formulas and smallest eigenvalue at least \(c(s,d,B)>0\). Expanding \(\|r-(f^+-f)\|_2^2\) and taking \(\eta\) small gives \(\|r^+\|_2^2\le(1-c\eta)\|r\|_2^2\). Induction keeps the trajectory in the ball. This proof passes to a width-first Euler limit whenever the normalized updates and the bounds are inherited from the finite systems.

**Failure of uniform Euler descent under the two norm bounds alone.** Fix \(s>0\) and \(0<\kappa<s/\sqrt{10}\). We construct bounded-norm states with residual \(r=\kappa(2,-1,0)\) and loss increasing at steps \(\eta\downarrow0\). Choose finitely many fixed first-layer row types of fixed positive proportions so \(K\) is positive definite and arbitrarily close to the all-ones matrix. This is possible by putting most rows at a large positive multiple of \((1,1)\) and a small fraction at each of the other two first-layer directions used in the preceding sign construction. Set \(z=(1,-2,0)\). We have \(r^\top\tanh z>\kappa=r^\top(1,1,1)\), whereas \(\sum_i r_iD(z_i)=\kappa(2D(1)-D(2))>0\). Choose \(K\) close enough that every coordinate of \(K(r\odot D(z))\) is positive. Fix a large \(a>0\) so that
\[
 r^\top\big[\tanh(z+aK(r\odot D(z)))-\tanh z\big]<-\epsilon
\]
for some \(\epsilon>0\).

Take a top fraction \(p=b\eta^2\) with feature \(z\) and readout \(a/\eta\), where \(b\) will be a fixed positive integer. Set all remaining top rows to one common feature \(z_{\rm reg}\) and readout \(M\), with \(M>2\|y-r\|_\infty+2\) fixed. The equation
\[
 \tanh z_{\rm reg}=\frac{y-r-p(a/\eta)\tanh z}{(1-p)M}
\]
sets the residual exactly for all sufficiently small \(\eta\). As \(\eta\to0\), this regular feature converges to a fixed vector independent of \(b\). Take \(W=Z(H^\top H)^{-1}H^\top\), let \(\eta\) tend to zero through reciprocals of integers, and choose widths realizing all proportions. Initial row fractions used in constructing \(K\) can be chosen rational. The quantities \(\|W\|_{\rm op}\) and \(\|w\|_2/\sqrt n\) are bounded uniformly in \(\eta\) for each fixed \(b\).

For completeness, the simultaneous update has the claimed adverse effect even when the first layer trains. Each entry of every current row of \(W\) is bounded by \(C/n\), since it has the form \(z_j^\top K^{-1} h_\ell/n\). The constant can be taken independent of \(b\) once \(\eta\) is small enough for \(z_{\rm reg}\) to approach its fixed limit. The empirical mean of \(|w|\) tends to \(M\) for each fixed \(b\). The update of \(A\) therefore changes each first activation by \(O(\eta)\) with a constant independent of \(b\) for sufficiently small \(\eta\). Each row of \(W^+\) has bounded absolute row sum, because \(\eta|w_j|\le a+\eta M\). Substitution into \(Z^+=W^+H^+\) gives
\[
 z_j^+=z_j+\eta w_j K(r\odot D(z_j))+O(\eta)
\]
uniformly by row, with a constant independent of \(b\). The regular rows consequently contribute at most \(C_0\eta\) to \(r^\top(f^+-f)\), counting their readout updates, with \(C_0\) independent of \(b\) for sufficiently small \(\eta\). On the rare rows the displayed drop is at least \(\epsilon/2\) in magnitude. Their leading contribution is at most \(-ba\epsilon\eta/2\) and their readout increments contribute \(O(p\eta)\). Choose \(b>2(C_0+1)/(a\epsilon)\) and then \(\eta\) sufficiently small. We obtain \(r^\top(f^+-f)<0\), which strictly increases squared loss. This family satisfies the tangent coercivity proposition at the starting points for fixed \(s,d,B\) with \(d=\sqrt5\kappa\) and sufficiently large \(B\). Its readout squares concentrate on a vanishing fraction. Establishing occurrence or exclusion of such concentration on the prescribed Gaussian trajectory requires a separate argument.

**Local Euler basin from data at one entry state.** Fix \(s>0\), an entry bound \(B\) on readout RMS and middle operator norm, and a common modulus of square uniform integrability for the four columns \(w,b_{:,i}\) at entry only. There exist positive \(\delta,\eta_0\), depending only on this information and \(s\), such that any such entry state with \(\|r_{\rm entry}\|_2\le\delta\) converges geometrically under the actual simultaneous Euler map at every fixed \(0<\eta<\eta_0\). The constants are uniform in width. The target \(s q\) is fixed throughout this assertion.

Use the parameter distance with squared norm \(\|\Delta A\|_F^2/n+\|\Delta W\|_F^2+\|\Delta w\|_2^2/n\). Within distance \(R\le1\) of entry the bounds on the two trained norms rise by at most one. The normalized Frobenius difference of \(Z\) is \(O_B(R)\), by boundedness and the Lipschitz property of \(H\). Superscript \(0\) now denotes entry. For each sample,
\[
 \|b_{:,i}-b^0_{:,i}\|_2/\sqrt n
 \le O_B(R)+B\|w^0\odot[D(Z_{:,i})-D(Z^0_{:,i})]\|_2/\sqrt n =o(1)
\]
uniformly as \(R\to0\). Indeed, truncate \(w^0\) at a fixed level, use Lipschitz continuity of \(D\) on the bounded part, and use square uniform integrability and boundedness of \(D\) for the tail. The readout differs from \(w^0\) by at most \(R\) in RMS. Thus, given any target tolerance for the RMS mass on small row sets, first choose \(R>0\) sufficiently small, then a small row fraction, so all four columns meet that tolerance on such sets everywhere in the ball. This gives the Taylor bound in the preceding proof with an arbitrarily small *fixed* coefficient multiplying \(\eta\|r\|_2\) whenever the step is sufficiently small.

Apply the tangent proposition with \(d=s/(2\sqrt2)\) and norm bound \(B+1\). Choose the preceding tolerance and then \(\eta_0\) small enough that the one-step inequality \(\|r^+\|_2^2\le(1-c\eta)\|r\|_2^2\) holds whenever the state is inside the parameter ball and \(\|r\|_2\le d\), for some \(c>0\) independent of width. The update length there is at most \(C_B\eta\|r\|_2\). Summing the geometric bound gives total length at most \(2C_B\|r_{\rm entry}\|_2/c\), since \(1-\sqrt{1-c\eta}\ge c\eta/2\). Choose \(\delta<\min(d,Rc/(2C_B))\). Induction then keeps every iterate inside the parameter ball and establishes geometric convergence. This corollary leaves open whether and when a Gaussian-trained original-scale trajectory reaches such a basin with suitable entry data.
