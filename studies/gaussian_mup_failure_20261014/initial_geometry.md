# Initial geometry and the remaining probability quantifier

Status: elementary partial results, derived in this study; not a resolution of the conjecture. The tensor-independence argument was independently identified by the construction and trap-geometry routes, then reconstructed here. No external theorem about neural-network optimization is used.

## Initial positive definiteness is automatic here

Let the three unit inputs \(x_a\in\mathbb R^3\) be pairwise nonproportional, let \(\phi_1\) be real analytic and nonaffine, and let \(\phi_2\) be real analytic and nonconstant. Suppose their first derivatives are bounded on the real line, as in the question. Define the uncentered feature second moments by

\[
Q^{(1)}_{ab}=\mathbb E[\phi_1(g^\top x_a)\phi_1(g^\top x_b)],
\qquad g\sim N(0,I_3),
\]

and

\[
Q^{(2)}_{ab}=\mathbb E[\phi_2(Z_a)\phi_2(Z_b)],
\qquad Z\sim N(0,Q^{(1)}).
\]

These are the question's recursive feature Grams, since \(g^\top x_a\) has covariance \(Q^{(0)}_{ab}=x_a^\top x_b\). Bounded first derivatives give at most linear growth, so all these second moments are finite.

For each integer \(k\ge2\), the three symmetric tensors \(x_a^{\otimes k}\) are linearly independent. To prove this, fix \(a\). For each of the other two indices \(b,c\), choose vectors \(u_b,u_c\) with

\[
u_b^\top x_b=0,\quad u_b^\top x_a\ne0,
\qquad u_c^\top x_c=0,\quad u_c^\top x_a\ne0.
\]

Such vectors exist because the corresponding inputs are not proportional. The homogeneous degree-\(k\) polynomial

\[
p_a(x)=(u_b^\top x)(u_c^\top x)(x_a^\top x)^{k-2}
\]

vanishes at \(x_b,x_c\) but not at \(x_a\). Contracting a putative tensor relation with the coefficient tensor of \(p_a\) forces its \(a\)-th coefficient to vanish. Repeating for all \(a\) proves independence.

If a vector \(c\in\mathbb R^3\) obeyed \(c^\top Q^{(1)}c=0\), the continuous nonnegative integrand implies

\[
\sum_a c_a\phi_1(g^\top x_a)=0
\]

for every \(g\in\mathbb R^3\): a nonzero continuous value would have a neighborhood of positive Gaussian probability. Since \(\phi_1\) is analytic and nonaffine, its Taylor series at zero has a nonzero coefficient of some degree \(k\ge2\). Otherwise it would be affine in an interval and hence on the connected real line by analytic continuation. Comparing the homogeneous terms of degree \(k\) gives

\[
\sum_a c_a(g^\top x_a)^k=0 \quad\text{for every }g,
\]

so the preceding tensor independence gives \(c=0\). Thus \(Q^{(1)}\succ0\).

Now \(Z\sim N(0,Q^{(1)})\) has positive density throughout \(\mathbb R^3\). If \(c^\top Q^{(2)}c=0\), the same continuity argument yields

\[
\sum_a c_a\phi_2(z_a)=0\quad\text{for every }z\in\mathbb R^3.
\]

Differentiate with respect to \(z_a\). Since \(\phi_2'\) is not identically zero, \(c_a\phi_2'(z_a)=0\) for every \(z_a\) implies \(c_a=0\). Therefore \(Q^{(2)}\succ0\).

## Empirical rank, realizability, and initial descent

At width \(n\), let \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\), and define

\[
H_1=[\phi_1(Ax_1),\phi_1(Ax_2),\phi_1(Ax_3)],
\qquad H_2=\phi_2(WH_1),\qquad f=\frac1nH_2^\top w.
\]

The activations act entrywise. In this section the parameters are their initial values: all entries of \(A,W\) are independent, with \(A_{ij}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and \(w=0\).

For every \(n\ge3\), \(H_1\) has rank three almost surely. Indeed, positive definiteness of \(Q^{(1)}\) implies that the vectors

\[
(\phi_1(g^\top x_1),\phi_1(g^\top x_2),\phi_1(g^\top x_3))
\]

span \(\mathbb R^3\) as \(g\) varies. Thus the determinant built from three such rows is a nonzero real-analytic function of their nine Gaussian coordinates. Its zero set has Lebesgue measure zero.

For completeness, the last fact follows by induction on dimension. In one dimension, a nonzero analytic function has isolated zeros. On a small product neighborhood in higher dimension, expand in the last coordinate. At least one coefficient is a nonzero analytic function of the other coordinates. Outside that coefficient's null set, the last-coordinate function is not identically zero and its zeros have one-dimensional measure zero. Fubini's theorem gives zero measure in the product neighborhood. A countable cover of the domain completes the proof; if all local coefficients vanished on a neighborhood, the original analytic function would vanish there and hence everywhere in its connected domain.

Conditional on rank-three \(H_1\), the rows of \(WH_1\) are independent nondegenerate Gaussian vectors with covariance \(H_1^\top H_1/n\). The feature vectors \(z\mapsto(\phi_2(z_1),\phi_2(z_2),\phi_2(z_3))\) span \(\mathbb R^3\), by the coordinate-differentiation argument above. Their three-row determinant is again a nonzero analytic function. Hence \(H_2\) has rank three almost surely.

In particular, any fixed labels \(y\in\mathbb R^3\) are realizable at every \(n\ge3\), even with these initially sampled hidden parameters, by choosing

\[
w=nH_2(H_2^\top H_2)^{-1}y.
\]

This statement concerns existence of a readout, not its actual gradient-flow value. For loss \(\mathcal L_n=\|f-y\|^2/3\) and block mobilities \(n,1,n\), at the prescribed actual initialization \(w=0\), the hidden gradients vanish and

\[
\dot w(0)=\frac23H_2y,
\qquad
\dot{\mathcal L}_n(0)=-\frac4{9n}\|H_2y\|_2^2<0
\]

almost surely whenever \(y\ne0\).

## Exact dynamics and a sufficient condition for fitting

At any time, use the same network definitions with the current parameters and set \(r=f-y\in\mathbb R^3\). Flatten all parameters into \(\theta\), let \(J\in\mathbb R^{3\times(n^2+4n)}\) be the Jacobian of \(f\), and let \(M\) be the constant diagonal matrix of mobilities \(n,1,n\) on the \(A,W,w\) blocks. The exact flow is \(\dot\theta=-M\nabla\mathcal L_n\). Define the symmetric training kernel \(K=JMJ^\top\in\mathbb R^{3\times3}\). Direct differentiation gives

\[
\dot r=-\frac23Kr,
\qquad
\dot{\mathcal L}_n=-\frac49r^\top Kr,
\qquad
K\succeq\frac1nH_2^\top H_2.
\]

The last inequality holds because the readout contribution is \(H_2^\top H_2/n\) and the other parameter blocks contribute positive semidefinite matrices. If

\[
\int_0^\infty\lambda_{\min}\!\left(\frac1nH_2(t)^\top H_2(t)\right)dt=\infty,
\]

then the differential inequality

\[
\dot{\mathcal L}_n\le-\frac43\lambda_{\min}\!\left(\frac1nH_2^\top H_2\right)\mathcal L_n
\]

and integration show that \(\mathcal L_n(t)\to0\). Initial positive definiteness does not establish this integral condition.

The flow is globally defined at each finite width. Its analytic vector field is locally Lipschitz, and

\[
\int_0^T\|\dot\theta(t)\|_{M^{-1}}^2dt\le\mathcal L_n(0).
\]

Cauchy–Schwarz bounds the parameter displacement on every finite time interval. At fixed width this is a bounded set in finite dimension, so the smooth vector field permits continuation beyond any purported finite maximal time. Monotonicity and nonnegativity then ensure existence of \(\mathcal L_n(\infty)\in[0,\mathcal L_n(0)]\).

## A logical distinction essential to the question

Even a theorem proving \(\mathcal L_n(\infty)\to0\) in probability would not refute the conjecture. It controls \(\mathbb P(\mathcal L_n(\infty)>\varepsilon)\) for each fixed \(\varepsilon>0\), whereas the question asks about \(\mathbb P(\mathcal L_n(\infty)>0)\). The deterministic sequence \(1/n\) separates these two claims. A disproof needs control of exact asymptotic fitting, not just arbitrarily accurate fitting in the width limit.

Conversely, positive failure probability separately at each fixed width is insufficient to prove the conjecture. The probabilities must have a common positive lower bound for all sufficiently large widths. The fixed-width construction in `fixed_width_traps.md` does not supply that bound.
