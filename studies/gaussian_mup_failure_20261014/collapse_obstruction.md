# A zero-first-layer collapse cannot be a positive-loss local minimum

This is an internally derived obstruction for one proposed failure mechanism. It is not a proof of convergence of the training flow or a resolution of the width-uniform failure conjecture. The scientific inputs for this scoped calculation were the assigned model and the derivation below.

Let \(n\geq2\), let \(x_1,x_2,x_3\in\mathbb R^3\) be unit vectors with \(x_a\ne\pm x_b\) for \(a\ne b\), and let \(\phi_1,\phi_2:\mathbb R\to\mathbb R\) be nonconstant real-analytic functions. For \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\), define

\[
h_a^{(1)}=\phi_1(Ax_a),\qquad
h_a^{(2)}=\phi_2(Wh_a^{(1)}),\qquad
f_a=\frac1n w^\top h_a^{(2)},\qquad
\mathcal L=\frac13\sum_{a=1}^3(f_a-y_a)^2,
\]

where activations act componentwise. Put \(\bar y=(y_1+y_2+y_3)/3\), and assume that the labels are not all equal.

**Claim.** Every parameter point \((0,W,w)\) satisfying

\[
\frac1n w^\top\phi_2\bigl(\phi_1(0)W\mathbf1\bigr)=\bar y
\]

fails to be a local minimum of \(\mathcal L\). This includes points with \(W=0\), points with \(w=0\), and exact cancellations among the output neurons. The assertion is independent of the training mobilities.

The proof first finds descent along a rank-one perturbation of \(A\) whenever the fixed upper layers produce a nonconstant scalar slice. It then removes the possibility that every such slice is constant by arbitrarily small upper-layer perturbations preserving the prediction at \(A=0\).

## The sample polynomial changes sign

Define \(r_a=\bar y-y_a\), so \(r\ne0\) and \(\sum_a r_a=0\). For each integer \(k\geq1\), set

\[
P_k(u)=\sum_{a=1}^3r_a(u^\top x_a)^k,
\qquad u\in\mathbb R^3.
\]

We show that \(P_k\) is nonzero and takes both signs on the unit sphere.

For \(k=1\), vanishing of \(P_1\) would give both \(\sum_a r_a=0\) and \(\sum_a r_ax_a=0\). Three distinct points on the unit sphere are affinely independent: if a nontrivial relation with coefficients summing to zero has only two nonzero coefficients, those two points coincide; if all three coefficients are nonzero, one point is a strict convex combination \(t x_b+(1-t)x_c\), \(0<t<1\), of the other two. The latter combination has squared norm

\[
\|t x_b+(1-t)x_c\|^2
=1-t(1-t)\|x_b-x_c\|^2<1,
\]

which contradicts its unit norm. Thus \(P_1\not\equiv0\).

For \(k\geq2\), suppose \(P_k\equiv0\). The coefficients of this polynomial imply

\[
\sum_{a=1}^3r_a p(x_a)=0
\]

for every homogeneous polynomial \(p\) of degree \(k\): for each degree-\(k\) monomial, the corresponding coefficient of \(P_k\) is a positive multinomial factor times its weighted evaluation at the \(x_a\). Fix \(j\), and let \(b,c\) denote the other two indices. Define

\[
\ell_{jb}(u)=\bigl(x_j-(x_j^\top x_b)x_b\bigr)^\top u,
\qquad
p_j(u)=\ell_{jb}(u)\ell_{jc}(u)(x_j^\top u)^{k-2}.
\]

The hypotheses give \(\ell_{jb}(x_j)=1-(x_j^\top x_b)^2>0\), while \(\ell_{jb}(x_b)=0\). Consequently \(p_j(x_b)=p_j(x_c)=0\) and \(p_j(x_j)>0\). Substituting \(p_j\) proves \(r_j=0\). Doing so for all three \(j\) contradicts \(r\ne0\). Hence \(P_k\not\equiv0\).

Let \(\sigma\) be normalized rotation-invariant surface measure on the unit sphere. Because all \(x_a\) have unit norm, the quantity \(\int (u^\top x_a)^k\,d\sigma(u)\) is the same for every \(a\). Therefore

\[
\int P_k(u)\,d\sigma(u)=0.
\]

A continuous, nonzero function on the sphere with zero integral cannot be everywhere nonnegative or everywhere nonpositive: a strict sign at one point persists on an open set of positive surface measure. This proves the sign-change assertion.

## A nonconstant scalar slice supplies descent

For fixed \(W,w\) and \(v\in\mathbb R^n\), define the real-analytic scalar function

\[
g_v(s)=\frac1n w^\top\phi_2\bigl(W\phi_1(sv)\bigr).
\]

Suppose some \(g_v\) is nonconstant. Since \(g_v(0)=\bar y\), analyticity supplies a finite integer \(k\geq1\) and \(\gamma\ne0\) such that

\[
g_v(s)=\bar y+\gamma s^k+O(s^{k+1})
\quad\text{as }s\to0.
\]

For \(A=\varepsilon vu^\top\), the three predictions are \(f_a=g_v(\varepsilon u^\top x_a)\). Substitution into the loss gives

\[
\mathcal L(\varepsilon vu^\top,W,w)-\mathcal L(0,W,w)
=\frac{2\gamma}{3}\varepsilon^kP_k(u)+O(\varepsilon^{k+1}).
\]

The squared prediction increments have order \(\varepsilon^{2k}\), which is included in the displayed remainder because \(2k\geq k+1\). Choose a unit \(u\) for which \(\gamma P_k(u)<0\), using the sign-change result. All sufficiently small positive \(\varepsilon\) then decrease the loss.

## Constant-slice degeneracies do not create a local minimum

First suppose \(w\ne0\), and select \(j\) with \(w_j\ne0\). Since \(n\geq2\), take

\[
t=e_1-e_2,\qquad v=e_1,\qquad
W(\delta)=W+\delta e_jt^\top.
\]

The equality \(t^\top\mathbf1=0\) ensures that the prediction at \(A=0\) remains exactly \(\bar y\) for every \(\delta\). For this \(v\), put

\[
q(s)=t^\top\phi_1(sv)=\phi_1(s)-\phi_1(0),
\qquad z(s)=W\phi_1(sv).
\]

The function \(q\) is nonconstant, \(q(0)=0\), and it is nonzero at some arbitrarily small \(s\). The perturbed scalar slice is

\[
g_{v,\delta}(s)
=\frac1n\left[
w_j\phi_2\bigl(z_j(s)+\delta q(s)\bigr)
+\sum_{i\ne j}w_i\phi_2(z_i(s))
\right].
\]

There are arbitrarily small \(\delta\) for which this is nonconstant. Otherwise all slices would be constant for every \(\delta\) in an open interval about zero, and their values at \(s=0\) would force every one of those constants to equal \(\bar y\). Fix \(s\) with \(q(s)\ne0\). The last display would then make

\[
\delta\longmapsto\phi_2\bigl(z_j(s)+\delta q(s)\bigr)
\]

constant on an open interval. Since \(q(s)\ne0\), \(\phi_2\) would be constant on an open real interval, and hence on \(\mathbb R\) by real analyticity, contrary to the assumption. An arbitrarily small choice of \(\delta\) therefore preserves the loss at \(A=0\) and supplies a nonconstant scalar slice; the preceding rank-one perturbation then decreases that same loss.

Finally suppose \(w=0\). The assumed base prediction gives \(\bar y=0\). Define

\[
v_0=\phi_2\bigl(\phi_1(0)W\mathbf1\bigr)\in\mathbb R^n.
\]

Because \(n\geq2\), the orthogonal complement of \(v_0\) contains a nonzero vector, including when \(v_0=0\). Choose an arbitrarily small nonzero \(\widetilde w\) in that complement. The point \((0,W,\widetilde w)\) still predicts zero and has exactly the original loss. Apply the preceding \(w\ne0\) argument there. All perturbations can be chosen inside any prescribed neighborhood of the original point, producing strictly smaller loss. This completes the proof.

## Scope of the obstruction

The argument excludes a positive-loss local-minimum explanation based on all first-layer weights collapsing to zero and the resulting constant predictor fitting the label mean. It does not exclude convergence to a saddle from the special initialization \(w(0)=0\), divergence of parameters, collapse to a nonzero or nonconstant first-layer configuration, or a sequence of finite-width traps whose positive limiting losses tend to zero as \(n\to\infty\).
