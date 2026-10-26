# Finite critical points with full-rank first features

This scoped report classifies finite positive-loss critical points whose first feature matrix has sample rank three. It gives an exact Hessian criterion, an exact local-minimum criterion, a conditional fitting theorem for activations with nowhere-vanishing derivative, and an admissible family of bad local minima whose basin intersects the zero-readout Gaussian initialization slice in an open set at every fixed width. The last result does not provide a probability lower bound uniform in width.

Inputs were the supervisor's assignment and clarifications, the author's own CELL_EMBEDDING.md, the maintained notation contract, and the required proof, research, and notation instructions. No other study, external source, or experiment was used. These are internally derived arguments, not an independently reviewed or promoted result.

## Model and a valid local coordinate reduction

There are three unit inputs \(x_a\in\mathbb R^3\), with no two equal or antipodal, and labels \(y_a\in\mathbb R\). For width \(n\), let

\[
U_{ja}=\phi_1(A_jx_a),\qquad V=WU,\qquad
H_{ka}=\phi_2(V_{ka}),\qquad
f=\frac1nH^\top w,\qquad r=f-y,\qquad
\mathcal L=\frac13\|r\|_2^2.
\]

The shapes are \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), \(w\in\mathbb R^n\), and \(U,V,H\in\mathbb R^{n\times3}\). The actual gradient-flow mobilities are \((n,1,n)\), with independent Gaussian entries \(A_{ji}(0)\sim N(0,1)\), \(W_{kj}(0)\sim N(0,1/n)\), and exactly \(w(0)=0\). Both activations are real on the real axis and holomorphic on a common strip with the required bounded derivatives. The first activation is nonaffine and the second nonconstant.

Suppose \(\operatorname{rank}U=3\) at the point under study. Choose three rows \(I\) for which the square matrix \(U_I\) is invertible, and let \(J\) be the other rows. In a neighborhood where this remains true,

\[
W_I=(V-W_JU_J)U_I^{-1}.
\]

Thus \((A,W_J,V,w)\) are genuine local coordinates for the full network. The loss in these coordinates depends only on \((V,w)\), through the displayed forward pass. This proves that criticality, local minimality, and Hessian inertia can be studied using free \(V\) and \(w\). It does not replace the actual dynamics by Euclidean gradient flow in these coordinates: their induced mobility is a smooth positive-definite matrix, including the other coordinates. At a critical point, the Hessians in two coordinate systems are related by congruence, so their signs agree.

## Exact criticality and Hessian classification

Write \(\phi=\phi_2\) in this section. A point with \(\operatorname{rank}U=3\) is critical if and only if

\[
Hr=0,\qquad
w_kr_a\phi'(V_{ka})=0\quad\text{for every }k,a.
\]

Indeed these are precisely the derivatives with respect to \(w\) and \(V\), and the remaining local coordinates do not enter the loss. In particular, any positive-loss critical point has \(\operatorname{rank}H\le2\). For each active head \(w_k\ne0\), every sample with \(r_a\ne0\) must sit at a scalar critical point of \(\phi\).

For perturbations \(\alpha=\delta w\) and \(B=\delta V\), define

\[
g_a=\sum_k\left[\alpha_k\phi(V_{ka})+
w_k\phi'(V_{ka})B_{ka}\right].
\]

The exact Hessian quadratic form at a critical point is

\[
\begin{aligned}
D^2\mathcal L[(\alpha,B),(\alpha,B)]
={}&\frac{2}{3n^2}\|g\|_2^2
+\frac{4}{3n}\sum_{k,a}r_a\alpha_k\phi'(V_{ka})B_{ka}\\
&+\frac{2}{3n}\sum_{k,a}r_aw_k\phi''(V_{ka})B_{ka}^2.
\end{aligned}
\]

This follows by differentiating \(f_a=n^{-1}\sum_kw_k\phi(V_{ka})\) twice: its first derivative is \(g_a/n\), and its second derivative is
\(n^{-1}\sum_k[2\alpha_k\phi'(V_{ka})B_{ka}+w_k\phi''(V_{ka})B_{ka}^2]\).

**Sharp Hessian criterion.** At a critical point of positive loss, the Hessian is positive semidefinite if and only if both conditions hold:

1. Every inactive head \(w_k=0\) satisfies \(r_a\phi'(V_{ka})=0\) for every sample.
2. Every active head satisfies \(w_kr_a\phi''(V_{ka})\ge0\) for every sample.

If either condition fails, the point is a strict saddle.

To prove necessity of the first condition, fix an inactive head with \(q=(r_a\phi'(V_{ka}))_a\ne0\). Set \(\alpha_k=1\), all other \(\alpha_l=0\), and \(B_k=-tq\), with other rows zero. The first term of the Hessian is independent of \(t\), the last is zero, and the cross term is \(-4t\|q\|_2^2/(3n)\), which is negative enough for large finite \(t\). If the second condition fails, perturb only that entry \(B_{ka}\). Criticality and \(w_kr_a\ne0\) imply \(\phi'(V_{ka})=0\), so the first term vanishes and the negative last term remains. Conversely, under both conditions every cross term vanishes, and the remaining two terms are nonnegative.

A positive-semidefinite Hessian does not distinguish a local minimum from a higher-order saddle.

## Exact local-minimum classification

**Claim.** A positive-loss critical point with \(\operatorname{rank}U=3\) is a local minimum if and only if:

- Every head is active: \(w_k\ne0\) for every \(k\).
- For every \(k,a\) with \(r_a\ne0\), the value \(V_{ka}\) is a scalar local minimum of \(\phi\) when \(w_kr_a>0\), and a scalar local maximum when \(w_kr_a<0\).

There is no scalar-extremum requirement at samples where \(r_a=0\). The statement includes degenerate analytic extrema.

First, an inactive head always gives a descent perturbation, even if the Hessian detects none. Choose a sample \(a\) with \(r_a\ne0\), and perturb only \(V_{ka}\) by a small amount giving a nonzero activation change \(\Delta\). Such changes exist arbitrarily close to zero because a nonconstant analytic function cannot be locally constant. The row-feature inner product with \(r\), initially zero by \(Hr=0\), becomes \(r_a\Delta\). Give this head the small readout

\[
\alpha=-r_a\Delta|\Delta|.
\]

If \(h_{\rm new}\) is the perturbed row-feature vector, the exact loss change is

\[
\frac{2}{3n}\alpha r_a\Delta+
\frac{\alpha^2}{3n^2}\|h_{\rm new}\|_2^2.
\]

The first term is \(-2r_a^2|\Delta|^3/(3n)\), whereas the second is \(O(|\Delta|^4)\). It is negative for sufficiently small nonzero \(\Delta\). Both parameter perturbations tend to zero. Thus no inactive head is permitted at a positive-loss local minimum.

For an active head, changing only \(V_{ka}\) gives

\[
\mathcal L_{\rm new}-\mathcal L
=\frac{2}{3n}r_aw_k\Delta+
\frac{w_k^2}{3n^2}\Delta^2.
\]

Any arbitrarily small \(\Delta\) with sign opposite to \(r_aw_k\) decreases the loss. This proves necessity of the indicated scalar extremum.

For sufficiency, take a neighborhood in which every head keeps its sign and every scalar extremum satisfies its one-sided value inequality. Denote perturbed values by \(\widetilde w,\widetilde V,\widetilde f\). Head stationarity gives

\[
\begin{aligned}
r^\top(\widetilde f-f)
&=\frac1n\sum_{k,a}r_a\widetilde w_k
\bigl[\phi(\widetilde V_{ka})-\phi(V_{ka})\bigr]\\
&\ge0.
\end{aligned}
\]

The term involving \(\widetilde w_k-w_k\) and the old features vanished because \(Hr=0\). Each remaining summand is nonnegative by the scalar-extremum condition, or zero because \(r_a=0\). Finally,

\[
\mathcal L_{\rm new}-\mathcal L
=\frac23r^\top(\widetilde f-f)+\frac13\|\widetilde f-f\|_2^2\ge0.
\]

This completes the classification in the full dense network's local coordinates.

For example, if every local extremum of \(\phi\) is a global extremum, with global minimum \(\alpha<0\) and maximum \(\beta>0\), there are no positive-loss local minima with full-rank \(U\). For a positive head, its required feature row would give
\(\sum_ar_aH_{ka}=\alpha\sum_{r_a>0}r_a+\beta\sum_{r_a<0}r_a<0\); for a negative head the opposite extrema give a strictly positive inner product. Either contradicts head stationarity. This is a landscape statement, not a theorem of flow convergence or saddle avoidance.

## What the zero-head slice excludes without transversality

At any critical point, \(Hr=0\) implies \(r^\top f=0\). Since \(r=f-y\),

\[
\mathcal L=\frac{\|y\|_2^2-\|f\|_2^2}{3}.
\]

In particular, every critical point with all heads zero has \(f=0\) and loss exactly
\(\mathcal L(0)=\|y\|_2^2/3\).

For nonzero labels and Gaussian zero-head initialization, \(H(0)\) has rank three almost surely, as proved in CELL_EMBEDDING.md. With
\(Q_2(0)=H(0)^\top H(0)/n\), the initial loss derivative is

\[
\dot{\mathcal L}(0)=-\frac49y^\top Q_2(0)y<0.
\]

The loss is nonincreasing thereafter, so it is strictly below \(\mathcal L(0)\) at every positive time. No finite all-zero-head critical point can therefore be an accumulation point of this trajectory. This is a deterministic energy exclusion following the initial rank event; it needs no full-dimensional random initialization or stable-manifold theorem.

If \(\phi'\) is nowhere zero, the full-rank-\(U\) criticality conditions imply that every positive-loss critical point has all heads zero. Such points are strict saddles by the exact Hessian test, but the stronger conclusion relevant here is the preceding energy exclusion.

Consequently, if the trajectory is bounded and every accumulation point has \(\operatorname{rank}U=3\), then \(\mathcal L(t)\to0\) for a nowhere-zero-derivative second activation. For completeness, bounded gradient trajectories have gradient tending to zero: the exact energy identity makes the squared gradient integrable, and its derivative is bounded on the compact parameter range, so the squared gradient is uniformly continuous and must tend to zero. Every accumulation point is therefore critical. Positive limiting loss would give a forbidden finite critical accumulation point.

There is a quantitative version. Suppose, along the trajectory after some \(t_0>0\),

\[
\frac1nU^\top U\succeq qI_3,\qquad
|\phi'(V_{ka})|\ge d>0,\qquad
|\phi(V_{ka})|\le B
\]

with fixed positive \(q,d,B\). Let
\(c_0=\|y\|_2-\sqrt{3\mathcal L(t_0)}>0\).
Loss monotonicity and the triangle inequality give \(\|f(t)\|_2\ge c_0\), whereas Cauchy--Schwarz gives
\(\|f(t)\|_2\le\sqrt3B\,\|w(t)\|_2/\sqrt n\).
The second-weight contribution to the actual tangent matrix is

\[
K_W=\frac1n\sum_kw_k^2D_kQ_1D_k,\qquad
D_k=\operatorname{diag}(\phi'(V_{ka}))_{a=1}^3,\qquad
Q_1=\frac1nU^\top U.
\]

Therefore

\[
K\succeq K_W\succeq
\frac{qd^2c_0^2}{3B^2}I_3,
\]

and the residual equation \(\dot r=-(2/3)Kr\) yields exponential loss decay. Boundedness, full rank at every accumulation point, and a nowhere-vanishing \(\phi'\) supply these three constants by compactness. Their values can depend on width. This result does not cover unbounded trajectories or collapse of \(U\).

## Strict monotonicity is weaker than a nonvanishing derivative

A strictly monotone analytic activation may have stationary inflections. It then has no local extrema, so the local-minimum classification excludes positive-loss local minima with full-rank \(U\), but neither criticality nor the Hessian need exclude higher-order saddles.

Here is an admissible explicit example. Define

\[
c=\left(\int_0^1(s^2-1)^2e^{-s^2}\,ds\right)^{-1},\qquad
\phi(z)=2+c\int_0^z(s^2-1)^2e^{-s^2}\,ds.
\]

The integrand is entire, so the primitive is path independent and entire. On the real axis \(\phi'\ge0\), with zeros only at \(\pm1\), and every nontrivial interval contains points where the derivative is positive; hence \(\phi\) is strictly increasing. The even integrand gives \(\phi(-1)=1\), \(\phi(0)=2\), and \(\phi(1)=3\). Its derivative has double zeros at \(\pm1\), so these are stationary inflections and \(\phi''(\pm1)=0\). All derivatives are bounded on any fixed horizontal strip: derivatives of the integrand are polynomials times \(e^{-z^2}\), bounded there, while the primitive is bounded by integrating along a real segment and then a bounded vertical segment.

For any full-rank \(U\), choose \(W\) so that every row of \(V\) is \((-1,1,-1)\), choose all heads equal to \(4\), and set

\[
y=(2,13,3),\qquad h=(1,3,1).
\]

Then \(f=4h=(4,12,4)\), \(r=(2,-1,1)\), and \(r^\top h=0\). All residual-weighted activation derivatives vanish, so the point is critical with loss \(2\). Its Hessian is positive semidefinite because \(\phi''(\pm1)=0\). It is nevertheless a higher-order saddle, since moving a residual-positive coordinate slightly downward decreases its activation and decreases the loss. Thus the assertion “strict monotonicity forces every active head to fit” requires the additional hypothesis that the derivative never vanishes.

No conclusion about attraction probability follows merely from calling this a higher-order saddle. For a general analytic gradient field, a nonminimum stationary point can attract from an open one-sided region; a strict-saddle argument would not cover that situation.

## Bad local minima whose basin meets the Gaussian zero-head slice

The nonmonotone case has a stronger obstruction to universal avoidance. Take

\[
\phi_1(z)=\tanh z,\qquad \phi_2(z)=2+\cos z,\qquad y=(2,13,3).
\]

Both activations are nonaffine and holomorphic with bounded derivatives on any common closed strip of half-width less than \(\pi/2\). The inputs can be the three coordinate unit vectors; more generally the construction works for any allowed inputs once a rank-three first-feature matrix is selected.

Fix any \(n\ge3\). There exist finite first weights with \(\operatorname{rank}U=3\); for coordinate inputs, take the first three rows of \(A\) to be \(ae_1^\top,ae_2^\top,ae_3^\top\) with \(a\ne0\), and the remaining rows zero. Then the first three feature rows are \(\tanh(a)I_3\). Since \(U\) has rank three, choose \(W\) with every row satisfying

\[
V_k=W_kU=(\pi,0,\pi).
\]

Set every head to \(4\). Every feature row is \(h=(1,3,1)\), giving

\[
f=(4,12,4),\qquad r=(2,-1,1),\qquad \mathcal L=2.
\]

Head stationarity holds because \(r^\top h=2-3+1=0\), and all hidden gradients vanish because \(\phi_2'(V_{ka})=0\). The scalar-extremum conditions hold: samples one and three sit at the minimum \(1\), matching their positive residuals, and sample two sits at the maximum \(3\), matching its negative residual.

These points form a smooth local manifold of minima:

\[
V_k=(\pi,0,\pi)\ \text{for every }k,\qquad
\sum_kw_k=4n,\qquad w_k>0,
\]

with \(A,W_J\) freely varying in the local rank-three coordinate chart. At the point with all \(w_k=4\), the Hessian is

\[
\frac{22}{3n^2}\left(\sum_k\alpha_k\right)^2
+\frac{8}{3n}\sum_k
\left(2B_{k1}^2+B_{k2}^2+B_{k3}^2\right).
\]

Its kernel is exactly the tangent space of that manifold. It is positive definite in every normal direction.

This gives an open attracting neighborhood for the actual full-network gradient flow, including both trained hidden layers. Here is a local proof rather than an appeal to a saddle-avoidance theorem. Flatten the smooth minimum manifold locally using tangential coordinates \(s\) and normal coordinates \(z\). Taylor expansion and the positive normal Hessian give, uniformly in a sufficiently small patch,

\[
c_1|z|^2\le\mathcal L-\mathcal L_*\le c_2|z|^2,\qquad
c_3|z|\le\|\nabla\mathcal L\|\le c_4|z|.
\]

The actual mobility is positive definite; its eigenvalues and the coordinate-change bounds have positive finite bounds on this patch. Hence the energy difference decays exponentially, and the total remaining parameter displacement is bounded by a constant times the initial normal distance. Choosing an initial neighborhood sufficiently small keeps the solution inside the patch by this displacement bound. Its velocity is integrable, so it converges to a point on the minimum manifold. All nearby limiting points have loss exactly \(2\), positive heads, and rank-three \(U\).

Now keep the same \(A,W\), but start with the required zero readout. This is an exact trajectory of the unrestricted dense model. All hidden velocities remain zero because every \(\phi_2'(V_{ka})=0\). All heads are equal to a scalar \(\omega(t)\), and

\[
\dot\omega=\frac23(44-11\omega),\qquad
\omega(0)=0,\qquad
\omega(t)=4\left(1-e^{-22t/3}\right).
\]

Thus this zero-head trajectory converges to the displayed bad minimum and enters its open attracting neighborhood at some finite time \(T\).

The time-\(T\) flow map is continuous in the initial hidden weights. Its inverse image of the attracting neighborhood, restricted to the slice \(w=0\), is an open set containing the constructed initial \((A,W)\). The Gaussian law of \((A(0),W(0))\) has a strictly positive density everywhere in that slice for every fixed finite \(n\). Therefore this open set has strictly positive probability:

\[
\mathbb P\!\left\{\lim_{t\to\infty}\mathcal L_n(t)=2\right\}>0
\qquad\text{for every fixed }n\ge3.
\]

No weights are tied or frozen in this probabilistic conclusion. The symmetric trajectory is used only to exhibit a point of the zero-head slice inside the basin; its open neighborhood contains independently perturbed dense matrices. Within that Gaussian neighborhood, the initial feature matrices have rank three almost surely and both hidden feature matrices move immediately at quadratic order, by the earlier rank and motion lemmas. Thus those additional finite-width qualifications do not remove this event.

The data are realizable in the same architecture. Keep a rank-three \(U\), select three second-feature rows

\[
(3,1,1),\quad(1,3,1),\quad(1,1,3),
\]

using preactivations \(0\) and \(\pi\). The resulting \(3\times3\) feature matrix is invertible, with eigenvalues \(5,2,2\). Choose the first three readouts to solve \(H^\top w/n=y\), and set all remaining readouts to zero. The Gaussian population second-feature Gram is positive definite by the initial rank argument for nonaffine \(\phi_1\), nonconstant \(\phi_2\), and pairwise nonparallel inputs.

## Probability limit and exact research outcome

The construction proves a nonempty open bad basin on the correct zero-head initialization slice for every fixed width. It refutes an almost-sure fitting theorem asserted separately at every width for all admissible activations.

It does not establish the stronger event required in the original failure conjecture:

\[
\inf_{n\ge n_0}
\mathbb P\!\left\{\mathcal L_n(\infty)>0\right\}>0.
\]

The local neighborhoods and their Gaussian masses can depend on \(n\). An event that puts every initial row near prescribed corner values can have exponentially small probability. Proving positive mass at each width does not prevent those masses from tending to zero, and no exchange of these quantifiers is justified here.

Consequently, the universal fitting route cannot be completed by proving that all full-rank-first-feature bad critical points are unstable or inaccessible from zero heads: both assertions are false for admissible nonmonotone activations. The narrower nowhere-vanishing-derivative theorem is complete under boundedness and preservation of first-feature rank. For the width-asymptotic conjecture, the remaining issue is whether the explicit bad basins, or other bad basins, retain nonvanishing Gaussian probability as width grows; the present finite-dimensional local analysis does not settle it.

## Further subclass: invertible inputs and both derivatives nowhere zero

This section responds to a subsequent scoped assignment. Assume that the input matrix \(X=(x_1,x_2,x_3)\in\mathbb R^{3\times3}\) is invertible and that both \(\phi_1'\) and \(\phi_2'\) are nowhere zero on the real axis. Retain the same loss, Gaussian initialization, mobilities, and fully trained dense architecture. The first-feature matrix \(U\) is now allowed to have any rank.

Because \(A\mapsto AX\) is invertible and componentwise \(\phi_1\) has nonzero derivative, \(A\mapsto U=\phi_1(AX)\) is a local diffeomorphism at every finite state. Thus \((U,W,w)\) are legitimate local coordinates. The scalar range of \(\phi_1\) is an open interval; every sufficiently small perturbation of any finite \(U\) remains in that coordinate domain.

Write

\[
D_{ka}=r_a\phi_2'(V_{ka}),\qquad
B=\operatorname{diag}(w)D,\qquad V=WU.
\]

The exact criticality conditions in these coordinates are

\[
Hr=0,\qquad BU^\top=0,\qquad W^\top B=0.
\]

The last two equations are the derivatives with respect to \(W\) and \(U\); their common scalar factor is \(2/(3n)\). If \(r\ne0\) and at least one head is nonzero, then \(B\ne0\): select such a head and any sample with nonzero residual, and use the nonvanishing derivative. Consequently \(W\) is singular, and \(U\) has rank at most two. This identifies precisely the rank-deficient case left by the earlier full-rank argument.

### Every finite bad critical point with a nonzero head is a strict saddle

Define \(g(V,w)=\|n^{-1}\phi_2(V)^\top w-y\|_2^2/3\), so the full loss is \(g(WU,w)\). At a critical point its derivative with respect to \(V\) is \(2B/(3n)\), which is nonzero in the present case.

Choose any nonzero \(z\in\ker W\), and choose vectors \(a\in\mathbb R^n\), \(b\in\mathbb R^3\) with \(a^\top B b\ne0\). Consider the parameter direction

\[
\delta W=\frac{az^\top}{\|z\|_2^2},\qquad
\delta U=t\,zb^\top,\qquad \delta w=0,
\]

where \(t\) is an arbitrary finite real number. Along a straight perturbation in these local coordinates,

\[
\delta V=\delta WU+W\delta U
=\frac{az^\top U}{\|z\|_2^2},\qquad
\delta^2V=2\delta W\delta U=2t\,ab^\top.
\]

The first variation is independent of \(t\). Therefore the Hessian in this direction is exactly

\[
D^2_{VV}g[\delta V,\delta V]
+\frac{4t}{3n}a^\top B b.
\]

The first term is fixed and finite. Choosing \(t\) with the opposite sign and sufficiently large magnitude makes the expression negative. This proves strict negative curvature. Since the full gradient vanishes at the point, the local-coordinate Hessian is congruent to the original parameter Hessian, so the same strict saddle exists for the actual parameterization and positive mobilities.

No condition such as \(\ker W\not\subset\operatorname{col}U\) is needed. That condition would allow both first variations to vanish, but it is unnecessary: it suffices that one first variation is independent of an adjustable coefficient while the residual second variation changes linearly with it.

Combining this result with the earlier energy argument gives the exact finite-point classification in this subclass:

- Every positive-loss finite critical point with at least one nonzero head is a strict saddle.
- Every positive-loss finite critical point with all heads zero has loss equal to the initial loss and cannot be an accumulation point after the almost-sure initial strict descent.

In particular, there are no positive-loss local minima at finite parameters in this subclass, at any rank of \(U\).

### A sharper lower bound on the number of unstable directions

Let \(r_U=\operatorname{rank}U\le2\), let \(b_B=\operatorname{rank}B\ge1\), and choose an orthonormal matrix \(Z_0\in\mathbb R^{n\times(n-r_U)}\) spanning \(\ker U^\top\). Restrict perturbations to

\[
\delta W=RZ_0^\top,\qquad
\delta U=Z_0T,\qquad \delta w=0,
\]

with \(R\in\mathbb R^{n\times(n-r_U)}\) and \(T\in\mathbb R^{(n-r_U)\times3}\). Then

\[
\delta V=WZ_0T,\qquad
\delta^2V=2RT.
\]

The Hessian restricted to these variables has a term depending only quadratically on \(T\), a zero \(R\)-\(R\) block, and cross term

\[
\frac{4}{3n}\operatorname{tr}(B^\top RT).
\]

Restrict every column of \(R\) to \(\operatorname{col}B\), and every row of \(T\) to \(\operatorname{row}B\). The displayed cross pairing is then nondegenerate between two spaces of dimension
\(q=(n-r_U)b_B\). A block quadratic form with one zero diagonal block and an invertible cross block has \(q\) positive and \(q\) negative eigenvalues: changing the variables in the zero-block space removes the other diagonal block, leaving a nondegenerate cross form. Hence the full Hessian has at least

\[
(n-r_U)\operatorname{rank}B
\]

negative eigenvalues. The actual gradient-flow linearization has the same number of unstable eigenvalues, because multiplication by its positive-definite mobility is similar to congruence by the square root of that mobility.

For rank-two \(U\), the equation \(BU^\top=0\) forces \(\operatorname{rank}B=1\), so this gives at least \(n-2\) unstable directions. For rank-one \(U\) and rank-two \(B\), it gives at least \(2n-2\). These are lower bounds, not exact inertia classifications.

### What head variations can add

There is a useful further exact rank test. Allow the zero-Hessian perturbation subspace

\[
\delta W=RZ_0^\top,\qquad
\delta w=s\in\ker H^\top,\qquad
\delta U=0.
\]

Its first prediction variation vanishes, and its entire internal Hessian block is zero. Pairing it with an arbitrary \(\delta U\) gives, up to the common positive Hessian factor, the linear map

\[
\mathcal M(R,s)
=Z_0R^\top B+W^\top\operatorname{diag}(s)D
\quad\in\mathbb R^{n\times3}.
\]

The rank of this linear map is another lower bound on the number of negative eigenvalues, by the same zero-block cross-pairing argument.

In the rank-two-\(U\), rank-one-\(B\) case, suppose additionally that every head is active. If \(c\) spans \(\ker U\), criticality gives \(D=\lambda c^\top\) for some vector \(\lambda\) with no zero entry. Thus the image of the mixed map is

\[
\bigl(\ker U^\top+
W^\top\operatorname{diag}(\lambda)\ker H^\top\bigr)
\otimes\operatorname{span}\{c\}.
\]

Its dimension equals

\[
n-2+\operatorname{rank}
\bigl[\,H,\operatorname{diag}(\lambda)V\,\bigr]
-\operatorname{rank}H.
\]

To verify the formula, quotient the first-vector space by \(\ker U^\top\). Multiplication by \(U^\top\) identifies this quotient with its two-dimensional image. The remaining rank is the rank of
\(V^\top\operatorname{diag}(\lambda)\) restricted to \(\ker H^\top\), equivalently the dimension gained by adjoining the columns of \(\operatorname{diag}(\lambda)V\) to those of \(H\).

For any finite critical point with loss strictly below the initial loss, \(f\ne0\). At such a point,

\[
w^\top\operatorname{diag}(\lambda)V=0,\qquad
w^\top H=n f^\top\ne0.
\]

The first identity follows from \(W^\top\operatorname{diag}(\lambda)w=0\). Thus \(\operatorname{col}H\) is not contained in
\(\operatorname{col}(\operatorname{diag}(\lambda)V)\). If both \(H\) and \(V\) have rank two, the displayed inertia bound is at least \(n-1\). If \(H\) has rank one and \(V\) rank two, it is at least \(n\). A uniform bound of \(n\) does not follow in every case from this calculation; rank loss or intersection of these column spaces can leave fewer additional directions.

These index estimates do not themselves prove avoidance from the zero-head slice. They are algebraic data for a possible future transversality argument.

### Energy does not exclude every active-head saddle

An explicit example distinguishes the all-zero-head energy exclusion from a stronger, false deterministic assertion about all initial points of the zero-head slice. Take coordinate inputs, \(\phi_1=\tanh\), \(\phi_2=2+\tanh\), and \(y=(1,2,3)\). Both derivatives are nowhere zero on the real axis.

Set \(A=0\), \(W=0\), and \(w=\boldsymbol1\). Then \(U=V=0\), every feature row is \(2\boldsymbol1^\top\), and

\[
f=(2,2,2),\qquad r=(1,0,-1),\qquad
\mathcal L=\frac23<\frac{14}{3}=\mathcal L(0).
\]

The three criticality conditions hold, and this point is a strict saddle by the preceding theorem.

Starting instead at these same zero hidden weights and \(w=0\) gives an exact trajectory of the full dense flow: both hidden gradients remain zero because \(U=W=0\), and every readout equals

\[
w_k(t)=1-e^{-8t}.
\]

This trajectory converges to the bad active-head saddle. Its initial hidden state has Gaussian probability zero and lacks the generic initial-rank and hidden-motion properties. It therefore does not contradict almost-sure avoidance, but it proves that energy and the zero-head condition alone cannot exclude convergence to active-head saddles.

### Exact remaining positive-route gap

After the almost-sure initial-rank event, every positive-loss finite critical accumulation point in this subclass must be a strict saddle with nonzero heads. The rank-deficient-\(U\) exception in the earlier criticality analysis is therefore closed at the level of local geometry.

The Gaussian initialization law nevertheless has a density only in the hidden variables, with \(w=0\) fixed. An avoidance theorem requiring a density in all parameter coordinates cannot be substituted. The inertia lower bounds above, and the extra dimension generated by flowing the zero-head slice in time, do not automatically establish the needed measure-zero intersection for all possible stable sets. No analytic-continuation assertion about those stable sets is used here.

A complete fitting theorem still needs two additional ingredients: a valid avoidance argument for the actual zero-head Gaussian slice, and control of unbounded trajectories. If only bounded trajectories are considered, one must still justify their limiting behavior and exclusion of strict-saddle accumulation using this singular initialization. None of these probabilistic or all-time steps follows merely from the strict-saddle classification.
