# Exact stationary geometry for three inputs

This is an independent, prompt-only theoretical route. Its scientific inputs are the model in the assignment; `docs/notation.qmd` was read only for conventions. The results below concern arbitrary current parameters, not reachability from a prescribed initialization. No simulations or external results are used. Results are internally derived and have not been independently reviewed for promotion.

## Model and scope

Let \(x_a\in\mathbb R^3\), \(a=1,2,3\), be unit vectors with no parallel or antiparallel pair, and let \(y\in\mathbb R^3\). For width \(n\ge3\), the parameters are \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). The assignment's normalization is

\[
z_a^{(1)}=Ax_a,\qquad h_a^{(1)}=(z_a^{(1)})^{\odot2}/\sqrt3,
\qquad z_a^{(2)}=Wh_a^{(1)},\qquad h_a^{(2)}=(z_a^{(2)})^{\odot2}/\sqrt3,
\]
\[
f_a=w^\top h_a^{(2)}/n,\qquad r_a=f_a-y_a,
\qquad \mathcal L=\frac13\sum_{a=1}^3r_a^2.
\]

Here \(u^{\odot2}\) denotes componentwise squaring. Put

\[
H=[h_1^{(1)},h_2^{(1)},h_3^{(1)}]\in\mathbb R^{n\times3},
\qquad Z=WH\in\mathbb R^{n\times3},\qquad c=\frac1{n\sqrt3}.
\]

Thus \(Z_{ia}=z_{a,i}^{(2)}\) and \(f_a=c\sum_iw_iZ_{ia}^2\). Local extrema are with respect to all parameters in their ordinary finite-dimensional topology. A saddle means that every neighborhood contains both smaller and larger loss values; a negative Hessian eigenvalue is stated separately, because a local maximum can also have negative Hessian eigenvalues.

The conclusions separate three claims: complete classification when \(H\) has rank three; explicit obstructions to extending that classification to rank-deficient \(H\); and conditional population statements with the topology specified.

## Fixed points and the rank-three reduction

For a nonzero Euler step, the supplied updates have a fixed point exactly when

\[
\sum_a r_a h_a^{(2)}=0,\qquad
\sum_a r_a\delta_a^{(2)}h_a^{(1)\top}=0,\qquad
\sum_a r_a\delta_a^{(1)}x_a^\top=0,
\]

where

\[
\delta_a^{(2)}=2w\odot z_a^{(2)}/\sqrt3,
\qquad
\delta_a^{(1)}=2z_a^{(1)}\odot W^\top\delta_a^{(2)}/\sqrt3.
\]

These are exactly the stationary points of the loss: the block mobilities in the update are strictly positive scalars and therefore do not change the zero set of the gradient. In particular, fixed-point existence and classification are independent of the positive step size. A zero step fixes every parameter state and is excluded from this equivalence.

At every stationary point, including rank-deficient ones, the readout equation gives

\[
r^\top f=0,\qquad
\|f\|_2^2=f^\top y,\qquad
\mathcal L=\frac{\|y\|_2^2-\|f\|_2^2}{3}.
\]

Consequently, \(y=0\) admits no positive-loss stationary point. Conversely, \(W=0\), or \(A=0\), is a fixed point for every \(w\) and every label vector; its loss is \(\|y\|_2^2/3\).

Suppose now that \(\operatorname{rank}H=3\). The \(3\times n\) matrix

\[
H^\dagger=(H^\top H)^{-1}H^\top
\]

satisfies \(H^\dagger H=I_3\). Every change \(V\in\mathbb R^{n\times3}\) of \(Z\) can therefore be realized at fixed \(A\) by the change \(VH^\dagger\) of \(W\). Rank three persists for all sufficiently nearby \(A\), and the map \((w,Z)\mapsto\mathcal L\) is the same at every such \(A\). Thus the full parameter problem has exactly the local minima, local maxima, and saddles of

\[
F(w,Z)=\frac13\sum_a\left(c\sum_iw_iZ_{ia}^2-y_a\right)^2.
\]

More explicitly, nearby full parameters give nearby \((w,Z)\), and every nearby \((w,Z)\) is attained with \(A\) fixed and \(W\) nearby. These two implications establish the equivalence of the local classifications, without assuming an invertible \(W\).

Differentiating \(F\) gives the following exact stationary criterion:

\[
r_aw_iZ_{ia}=0\quad\text{for every }i,a,
\qquad \sum_a r_aZ_{ia}^2=0\quad\text{for every }i.
\tag{1}
\]

Under (1), the residual-weighted second backward signal vanishes separately for every sample, so the first-layer stationary equation is automatic. If \(r_a\ne0\), every nonzero readout coordinate has \(Z_{ia}=0\); hence \(f_a=0\) and \(r_a=-y_a\). Each sample at a stationary point is therefore either fitted exactly or has zero prediction. This last conclusion uses rank three.

## Complete classification when the lower features are independent

**Theorem.** Assume \(\operatorname{rank}H=3\) and \(\mathcal L>0\). A stationary point has exactly one of the following types.

1. **Local minimum.** There is a sign \(s\in\{-1,1\}\) such that every \(sw_i>0\) and
   \[
   f_a=s\max\{sy_a,0\}\qquad(a=1,2,3).
   \tag{2}
   \]
   Its loss is \(\frac13\sum_{a:sy_a<0}y_a^2\).
2. **Local maximum.** There is a sign \(s\in\{-1,1\}\) such that every \(sw_i>0\), every \(sy_a>0\), and \(Z=0\).
3. **Saddle.** Every remaining positive-loss stationary point is a saddle.

None of these local extrema is strict. In particular, an exact positive-loss fixed point need not be a saddle: both local minima and local maxima exist.

The theorem does not assert that the minima are globally optimal. Arbitrary labels can be fitted with rank-three \(H\) by using readout weights of both signs and choosing the columns of \(Z\) independently.

### Proof of the minimum criterion

At a point satisfying (2), all nearby readout weights still have sign \(s\). All nearby predictions therefore satisfy \(sf_a'\ge0\). The scalar minimizer of \((u-y_a)^2\) under \(su\ge0\) is exactly \(u=s\max\{sy_a,0\}\). Applying this observation separately to the three samples proves local minimality. This sufficiency argument actually holds for arbitrary rank of \(H\).

For necessity, take any positive-loss stationary point. If \(r_aw_i<0\) for some \(i,a\), (1) gives \(Z_{ia}=0\). Changing only that coordinate to \(t\) changes the loss by

\[
F(w,Z+te_ie_a^\top)-F(w,Z)
=\frac{2c}{3}r_aw_it^2+\frac{c^2}{3}w_i^2t^4<0
\]

for sufficiently small nonzero \(t\). Thus every local minimum must satisfy \(r_aw_i\ge0\) for every pair.

If \(r_aZ_{ia}\ne0\) for some pair, (1) requires \(w_i=0\). Consider a direction whose only nonzero readout coordinate is \(u_i\) and whose only nonzero preactivation coordinate is \(V_{ia}\). The residual part of the second variation contains \((8c/3)r_aZ_{ia}u_iV_{ia}\), while the remaining term is a nonnegative multiple of \(u_i^2\) independent of \(V_{ia}\). Choosing the sign and magnitude of \(V_{ia}\) makes the second variation negative. A local minimum must therefore also satisfy \(r_aZ_{ia}=0\) for every pair.

Suppose these two necessary inequalities hold but \(w_i=0\) for some row \(i\). Choose a sample \(b\) with \(r_b\ne0\), put \(s=\operatorname{sign}r_b\), and make the simultaneous changes

\[
w_i'=-s t^3,\qquad Z_{ib}'=t,
\]

leaving everything else unchanged. The original \(Z_{ia}\) vanishes on every sample with nonzero residual. Consequently

\[
F(w',Z')-F(w,Z)
=-\frac{2c}{3}|r_b|t^5
+\frac{c^2}{3}\left(t^{10}+t^6\sum_{a:r_a=0}Z_{ia}^4\right)<0
\]

for sufficiently small \(t>0\). Hence every readout coordinate is nonzero at a local minimum.

Since some residual is nonzero, \(r_aw_i\ge0\) now forces all \(w_i\) to have one strict sign \(s\), and every nonzero residual has that same sign. For such a sample, \(f_a=0\) and \(r_a=-y_a\), so \(sy_a<0\). Every other sample is fitted. This is precisely (2).

### Proof of the maximum and saddle criteria

If \(Z\ne0\), choose a row \(i\) whose squared entries are not all zero. Changing only \(w_i\) by \(t\), the stationary readout equation cancels the term linear in \(t\), leaving

\[
F(w+te_i,Z)-F(w,Z)=\frac{c^2t^2}{3}\sum_aZ_{ia}^4>0.
\]

Such a point cannot be a local maximum, and it has an explicit increasing perturbation.

It remains to consider \(Z=0\), where \(f=0\). If any readout coordinate is zero, an arbitrarily small signed readout perturbation followed by activation on a sample with nonzero label gives an increasing perturbation. If the nonzero readout weights have both signs, activating a row with sign opposite to a nonzero label also increases the loss. Thus a local maximum requires all readout weights to have one strict sign \(s\). If \(sy_a<0\) for some sample, a small activation on that sample increases its squared error; if \(y_a=0\), it increases that squared error from zero. Therefore a maximum also requires every \(sy_a>0\).

Conversely, suppose \(Z=0\), every \(sw_i>0\), and every \(sy_a>0\). In a sufficiently small neighborhood the predictions obey \(0\le sf_a'<2sy_a\). Hence \((f_a'-y_a)^2\le y_a^2\) for each sample, proving local maximality.

The minimum proof supplied a decreasing perturbation for every stationary point not satisfying its criterion. The preceding argument supplies an increasing perturbation at every point not satisfying the maximum criterion. Every remaining stationary point is therefore a saddle.

Extrema are not strict because the nearby transformation \(w\mapsto\lambda w\), \(W\mapsto W/\sqrt\lambda\), for \(\lambda>0\), leaves all predictions unchanged. At a positive-loss extremum the readout is nonzero, so these are distinct parameter points.

### Hessian classification and flat saddles

For a direction \((u,V)\) in \((w,Z)\), differentiation along a straight line gives

\[
D f_a=c\sum_i\left(u_iZ_{ia}^2+2w_iZ_{ia}V_{ia}\right),
\]
\[
D^2F[(u,V),(u,V)]
=\frac23\sum_a(Df_a)^2
+\frac{2c}{3}\sum_{i,a}r_a\left(4u_iZ_{ia}V_{ia}+2w_iV_{ia}^2\right).
\tag{3}
\]

At a stationary point the Hessian is positive semidefinite if and only if

\[
r_aw_i\ge0\quad\text{and}\quad r_aZ_{ia}=0
\qquad\text{for every }i,a.
\tag{4}
\]

Sufficiency follows term by term in (3). For necessity, the one-coordinate direction used above gives a negative value when \(r_aw_i<0\); the mixed direction used above gives a negative value when \(r_aZ_{ia}\ne0\). These arguments do not infer a sign from a vanishing coefficient.

Under (4), the point is a minimum exactly when there are no zero readout coordinates. If a zero readout coordinate exists, the \(t^5\) construction above gives descent despite the positive semidefinite Hessian. Such points are higher-order saddles. All remaining stationary points have a negative Hessian eigenvalue; this statement includes the local maxima and must not be confused with the two-sided saddle classification.

The full parameter Hessian has the same distinction between positive semidefiniteness and existence of a negative direction. At a stationary point the chain-rule terms involving the first derivative of \(F\) vanish, and the derivative of \((A,W,w)\mapsto(w,WH)\) is surjective when \(H\) has rank three.

## Rank three is possible and dense, but rank deficiency cannot be ignored

The input condition ensures that \(x_ax_a^\top\), \(a=1,2,3\), are linearly independent. To verify this, suppose a nontrivial linear combination vanishes. Terms cannot all have the same sign, since taking traces would contradict positivity. If two nonzero terms lie on one side and one on the other, the former side has rank two because the two input vectors are not parallel, whereas the latter has rank one. A two-term relation would itself imply parallel input vectors. These alternatives exhaust three terms.

The vectors \(((u^\top x_a)^2)_{a=1}^3\), with \(u\in\mathbb R^3\), therefore span \(\mathbb R^3\). Indeed, an annihilating vector would give \(u^\top(\sum_a c_ax_ax_a^\top)u=0\) for every \(u\), and the symmetric matrix would vanish. Choose three such vectors as the first three rows of a feature matrix to obtain some \(A_0\) with rank-three \(H(A_0)\). For arbitrary \(A\), the determinant of these three rows of \(H(A+tA_0)\) is a polynomial in \(t\) with nonzero coefficient of \(t^6\). It has finitely many roots. Hence rank-three feature matrices occur arbitrarily near every \(A\).

Density does not extend the preceding minimum classification to rank-deficient points. The following counterexamples show why.

### A zero-feature minimum can miss a compatible label

Take

\[
x_1=e_1,\qquad x_2=e_2,\qquad x_3=(e_1+e_2)/\sqrt2,
\qquad y=(-1,-1,\varepsilon),\quad 0<\varepsilon<\tfrac12.
\]

For every \(A\), the nonnegative first-layer features satisfy

\[
\|h_3^{(1)}\|_2^2
\le2\left(\|h_1^{(1)}\|_2^2+\|h_2^{(1)}\|_2^2\right).
\tag{5}
\]

For each row of \(A\), this is the scalar inequality \((u+v)^4\le8(u^4+v^4)\), obtained from \((u+v)^2\le2(u^2+v^2)\) and \((u^2+v^2)^2\le2(u^4+v^4)\).

Define the symmetric matrix

\[
B=W^\top\operatorname{diag}(w)W,
\qquad f_a=c\,h_a^{(1)\top}Bh_a^{(1)}.
\]

If \(B\) is positive definite and \(2\varepsilon\lambda_{\max}(B)<\lambda_{\min}(B)\), (5) gives

\[
y^\top f
\le c\left[-\lambda_{\min}(B)+2\varepsilon\lambda_{\max}(B)\right]
\left(\|h_1^{(1)}\|_2^2+\|h_2^{(1)}\|_2^2\right)\le0.
\]

At \(A=0\), the prediction is zero. For all sufficiently nearby \(W,w\), the displayed strict matrix inequality remains valid. For every \(A\),

\[
\mathcal L(A,W,w)-\frac{\|y\|_2^2}{3}
=\frac{-2y^\top f+\|f\|_2^2}{3}\ge0.
\]

Thus \(A=0,W=I,w=\mathbf1\), for example with \(\varepsilon=1/4\), is a positive-loss local minimum. It fails to fit the positive label \(y_3\), even though every readout weight is positive. Here \(H=0\). Its Hessian is zero: every prediction has degree four in \(A\), so the loss has no nonconstant term of total degree below four around \(A=0\).

### Rank-deficient minima can have mixed or zero readout weights

The preceding construction also works if \(B\) has all entries at least \(b>0\) and \(2\varepsilon\|B\|_{\mathrm{op}}<b\), without positive definiteness. For any nonnegative vector \(h\),

\[
h^\top Bh\ge b\left(\sum_i h_i\right)^2\ge b\|h\|_2^2,
\]

and \(h_3^{(1)\top}Bh_3^{(1)}\le\|B\|_{\mathrm{op}}\|h_3^{(1)}\|_2^2\). The same proof yields \(y^\top f\le0\), with a strict margin stable under all small changes of \(W,w\).

For an explicit mixed-sign example, take \(n=3\), \(\varepsilon=1/100\), and \(B=\mathbf1\mathbf1^\top-I/10\). Its least entry is \(9/10\), and its operator norm is \(29/10\). Let \(q=\mathbf1/\sqrt3\), and complete \(q\) to an orthonormal basis \(q,q_2,q_3\). Choose

\[
w=(1,-1,-1),\qquad
W=\begin{pmatrix}
\sqrt{29/10}\,q^\top\\
\sqrt{1/10}\,q_2^\top\\
\sqrt{1/10}\,q_3^\top
\end{pmatrix}.
\]

Then \(W^\top\operatorname{diag}(w)W=B\), and \(2\varepsilon\|B\|_{\mathrm{op}}<9/10\). At \(A=0\) this is a positive-loss local minimum with mixed readout signs.

For a zero-readout-coordinate example, take \(w=(1,0,0)\), let the first row of \(W\) be \((1,1,1)\), and let its other rows vanish. Then \(B=\mathbf1\mathbf1^\top\), so \(b=1\), \(\|B\|_{\mathrm{op}}=3\), and the same \(\varepsilon=1/100\) works. At \(A=0\), this too is a positive-loss local minimum. Small signed changes of the zero readout coordinates leave the entrywise positivity of \(B\) intact.

These examples disprove a universal extension of either the common-sign condition or the no-zero-readout condition to rank-deficient states. A complete classification of the rank-one and rank-two feature strata is not established here.

## What survives for a population: the topology is decisive

The following statements are conditional on a concrete admissible population state space. They do not identify an infinite-width limit of the finite dynamics.

Let the first population be a Hilbert space \(L^2(\Omega_1)\), with three linearly independent first-layer features \(H_a^{(1)}\). Let the second population be a probability space \(\Omega_2\). Suppose the current readout \(w\) and second preactivations \(Z_a\) are bounded functions on \(\Omega_2\), and the operator \(W\) admits every bounded finite-rank perturbation needed below. Use

\[
Z_a=WH_a^{(1)},\qquad
f_a=\frac1{\sqrt3}\mathbb E_2[wZ_a^2],\qquad
\mathcal L=\frac13\sum_a(f_a-y_a)^2.
\]

The Gram matrix \(K_{ab}=\mathbb E_1[H_a^{(1)}H_b^{(1)}]\) is positive definite. The dual features \(\widetilde H_a=\sum_b(K^{-1})_{ab}H_b^{(1)}\) satisfy \(\mathbb E_1[\widetilde H_aH_b^{(1)}]=\delta_{ab}\). Any bounded changes \(V_a\) of \(Z_a\) are realized by

\[
\delta W g=\sum_a V_a\,\mathbb E_1[\widetilde H_a g].
\tag{6}
\]

This gives the population counterpart of the rank-three reduction. Stationarity with respect to all bounded readout and preactivation variations implies

\[
\sum_a r_aZ_a^2=0\quad\text{almost everywhere},\qquad
r_awZ_a=0\quad\text{almost everywhere for each }a.
\tag{7}
\]

### Uniform topology

Equip the reduced coordinates with the \(L^\infty\) topology and \(W\) with the compatible operator norm from \(L^2(\Omega_1)\) to \(L^\infty(\Omega_2)\). A positive-loss stationary point is a local minimum if and only if, for some sign \(s\),

\[
\operatorname*{ess\,inf}_{\Omega_2}sw>0,
\qquad f_a=s\max\{sy_a,0\}\quad\text{for every }a.
\tag{8}
\]

Sufficiency is the same pointwise sign-cone argument as at finite width. For necessity, localized second variations as in (3) first require \(r_aw\ge0\) and \(r_aZ_a=0\) almost everywhere; otherwise a bounded perturbation supported where the offending expression has a fixed strict sign yields descent. If \(w\) is nonzero on a set of positive measure, all nonzero residuals then have one sign \(s\), and \(sw\ge0\) almost everywhere. If \(w=0\) almost everywhere, choose \(s\) as the sign of any nonzero residual.

Suppose the uniform margin fails. For arbitrarily small \(\epsilon>0\), the set \(E_\epsilon=\{0\le sw<\epsilon/2\}\) has positive measure. On this set, replace \(w\) by \(w-s\epsilon\), and set \(Z_b=\epsilon^{1/4}\) for a sample \(b\) with \(sr_b>0\). Originally \(Z_b=0\) almost everywhere. The residual pairing of the output change is at most

\[
r^\top(f'-f)\le-\frac{|r_b|}{2\sqrt3}\epsilon^{3/2}\mathbb P_2(E_\epsilon).
\]

All fitted-sample output changes are bounded by a constant times \(\epsilon\mathbb P_2(E_\epsilon)\); all other residual-sample outputs remain zero. Hence the squared output change is \(O(\epsilon^2\mathbb P_2(E_\epsilon)^2)\), which is smaller than the strictly negative term above for small \(\epsilon\). The perturbations tend to zero in \(L^\infty\), and (6) lifts them to small operator perturbations. This contradicts local minimality and proves the uniform margin in (8).

If the first-layer features are also varied in a topology in which their evaluation and the resulting preactivations are continuous, sufficiency remains valid for the full parameter space. Necessity already follows from holding those features fixed.

### Finite-\(L^p\) topology on a nonatomic population

Suppose \(\Omega_2\) is nonatomic and localization as in (6) is admissible with perturbations measured in \(L^p\), \(1\le p<\infty\), and the operator norm from \(L^2(\Omega_1)\) to \(L^p(\Omega_2)\). Bounded current states suffice for the following construction. Then there is **no positive-loss local minimum with independent lower features**.

To prove this, any local minimum must obey (7), since bounded directional variations are admissible. Choose \(b\) with \(r_b\ne0\), and a measurable set \(E\) of small positive measure. On \(E\), replace the readout and all three preactivations by

\[
w'=-\operatorname{sign}(r_b),\qquad Z_b'=1,\qquad Z_a'=0\ (a\ne b).
\]

Outside \(E\), leave them unchanged. By the first identity in (7), the original contribution on \(E\) has zero residual pairing:

\[
\mathbb E_2\!\left[\mathbf1_Ew\sum_a r_aZ_a^2\right]=0.
\]

The replacement therefore gives the exact residual pairing

\[
r^\top(f'-f)=-\frac{|r_b|}{\sqrt3}\mathbb P_2(E).
\]

Boundedness of the original state gives \(\|f'-f\|_2=O(\mathbb P_2(E))\). Consequently

\[
\mathcal L'-\mathcal L
=-\frac{2|r_b|}{3\sqrt3}\mathbb P_2(E)+O(\mathbb P_2(E)^2)<0
\]

when the set is sufficiently small. Meanwhile all coordinate changes have \(L^p\) norms \(O(\mathbb P_2(E)^{1/p})\), and (6) has an operator norm of the same order. Nonatomicity supplies sets of arbitrarily small positive measure. Thus descending states lie in every such neighborhood.

This result is about local geometry in the specified topology. It does not show that Euler training finds the localized perturbation, that a prescribed Gaussian initialization reaches or avoids a trap, or that any long-time or finite-width limit may be interchanged. Atomic populations, restricted operator tangent spaces, rank-deficient lower features, and limits with a different topology require separate analysis.

## Exact conclusions and remaining scope

For independent lower feature columns, the stationary criterion, the local-minimum/local-maximum/saddle trichotomy, and the Hessian test are exact necessary-and-sufficient statements. Positive-loss stationary states and positive-loss local minima exist for legitimate three-input data. Rank-deficient states admit additional local minima, including mixed and zero readout weights, so independent-feature claims cannot be extended by density. In a population formulation, the sign trap persists with a uniform sign margin in a uniform topology, while nonatomic localization destroys every independent-feature positive-loss minimum in the finite-\(L^p\) topology described above.

The full geometry of rank-deficient feature strata, attraction basins under Euler dynamics, reachability from any initialization law, and identification with a particular infinite-width training limit remain outside the proved scope of this route.
