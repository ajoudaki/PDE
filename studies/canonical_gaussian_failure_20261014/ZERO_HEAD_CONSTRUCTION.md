# Fresh zero-readout construction attempt

No complete failure witness was obtained. This note gives exact identities and a
specific obstruction to the proposed square-Gaussian soft-mode route. In
particular, a small singular value of the full square second-layer matrix does
not by itself supply a small singular value on the three training features.
The required probability, bounded below independently of width, remains open.

This is a fresh scoped construction attempt using only the assignment and
required mathematical skills. No other reports, studies, history, experiments,
or external scientific sources were used.

## Contract and exact flow

The target is one fixed pair of nonlinear real activations, holomorphic with
bounded derivatives on a fixed complex strip; three fixed unit vectors in
\(\mathbb R^3\) without parallel or antiparallel pairs; and fixed realizable
\(y\in\mathbb R^3\setminus\{0\}\), with positive definite recursive Gaussian
feature Gram matrix. At every sufficiently large width \(n\), the requested
event has probability at least one fixed \(p>0\) under the unconditioned
initialization below and has strictly positive infinite-time training loss.
The loss floor may tend to zero with \(n\). Neither hidden layer may be frozen,
and initial loss descent must be strict.

Write \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\). For sample \(a\in\{1,2,3\}\), set

\[
h_a^{(1)}=\phi_1(Ax_a),\qquad
z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=\phi_2(z_a^{(2)}),\qquad
f_a=\frac1n w^\top h_a^{(2)}.
\]

Activations act componentwise. Define \(r=f-y\) and
\(\mathcal L=\|r\|^2/3\). The stipulated mobilities \((n,1,n)\) give

\[
\begin{aligned}
\dot w&=-\frac23\sum_a r_a h_a^{(2)},\\
\dot W&=-\frac{2}{3n}\sum_a r_a
   (w\odot\phi_2'(z_a^{(2)}))h_a^{(1)\top},\\
\dot A&=-\frac23\sum_a r_a
 \bigl[\phi_1'(Ax_a)\odot
 W^\top(w\odot\phi_2'(z_a^{(2)}))\bigr]x_a^\top.
\end{aligned}
\]

Initially the entries of \(A_0\) are independent \(N(0,1)\), the entries of
\(W_0\) are independent \(N(0,1/n)\), the two matrices are independent, and
\(w_0=0\). Consequently \(\dot A_0=\dot W_0=0\), but this does not freeze the
hidden layers. If \(H^{(2)}=[h_1^{(2)},h_2^{(2)},h_3^{(2)}]\), then

\[
\dot w_0=\frac23 H_0^{(2)}y,
\qquad
\dot{\mathcal L}(0)=-\frac{4}{9n}\|H_0^{(2)}y\|^2.
\]

These are exact finite-width identities.

## The square-matrix balance does not survive a nonlinear outer activation

Let \(H=[h_1^{(1)},h_2^{(1)},h_3^{(1)}]\), \(Z=WH\), and denote the entries of
\(Z\) by \(z_{ia}\). Define

\[
C=WW^\top-\frac1n ww^\top.
\]

Differentiating both terms using the exact flow gives

\[
\dot C_{ij}=-\frac{2}{3n}\sum_a r_a
\left\{
w_i\bigl[\phi_2'(z_{ia})z_{ja}-\phi_2(z_{ja})\bigr]
+w_j\bigl[\phi_2'(z_{ja})z_{ia}-\phi_2(z_{ia})\bigr]
\right\}.
\]

The matrix \(H\) may evolve arbitrarily: its derivative does not enter this
identity. For \(\phi_2(z)=z\), every bracket vanishes, so \(C\) is conserved.
For \(\phi_2(z)=z+\varepsilon\psi(z)\), the exact defect is

\[
\dot C_{ij}=-\frac{2\varepsilon}{3n}\sum_a r_a
\left\{
w_i\bigl[\psi'(z_{ia})z_{ja}-\psi(z_{ja})\bigr]
+w_j\bigl[\psi'(z_{ja})z_{ia}-\psi(z_{ia})\bigr]
\right\}.
\]

The defect starts at zero because \(w_0=0\), but that is only an instantaneous
statement. It is not an invariant on the subsequent trajectory.

There is also an algebraic obstruction to repairing this by using a constant
multiple of the same neuronwise radial balance. Suppose

\[
\|W_{i,:}\|^2-\frac{\kappa}{n}w_i^2
\]

is to be conserved by cancellation separately for every residual contribution
and every preactivation value. Its derivative is

\[
-\frac{4w_i}{3n}\sum_a r_a
\bigl[z_{ia}\phi_2'(z_{ia})-\kappa\phi_2(z_{ia})\bigr].
\]

Thus the cancellation requires \(z\phi_2'(z)=\kappa\phi_2(z)\) for every real
\(z\). Expanding the analytic function at zero shows that every nonzero Taylor
coefficient must have degree \(\kappa\). A nonzero analytic solution is therefore
one monomial \(c z^k\), with \(k\) a nonnegative integer and \(\kappa=k\).
Bounded first derivative on the real line excludes \(k\ge2\); \(k=0\) is
constant and \(k=1\) is linear. Hence this particular exact radial-balance
mechanism cannot use an admissible nonconstant nonlinear activation.

This statement excludes only a specified algebraic invariant. It does not
exclude other invariants, dynamical estimates, or nonlinear failure examples.

## The active three-dimensional input space is well conditioned

Condition on a rank-three matrix \(H_0\) independent of \(W_0\), and set

\[
U=H_0(H_0^\top H_0)^{-1/2}\in\mathbb R^{n\times3}.
\]

Then \(U^\top U=I_3\). Each row of \(W_0U\) is an independent Gaussian vector
with covariance \(I_3/n\), so its entries are independent \(N(0,1/n)\). In
particular, the Gaussian covariance computation gives

\[
\mathbb E\bigl[\|(W_0U)^\top(W_0U)-I_3\|_F^2\mid H_0\bigr]
=\frac{12}{n}.
\]

Indeed, the three diagonal Gram entries each have variance \(2/n\); the six
off-diagonal entries each have variance \(1/n\). Since the operator norm is at
most the Frobenius norm, Markov's inequality yields, for \(0<\eta<1\),

\[
\mathbb P\left(
\sigma_{\min}(W_0U)\ge\sqrt{1-\eta}\mid H_0
\right)\ge1-\frac{12}{n\eta^2}.
\]

Thus the map from the initial three-dimensional feature subspace through
\(W_0\) has its singular values bounded away from zero with probability tending
to one. Small singular values of the full square \(W_0\) alone do not prove a
soft direction in the three initial training outputs.

For a nonlinear \(\phi_2\), the derivative-weighted backpropagation vectors
need not remain in \(\operatorname{range}(W_0U)\). Consequently this calculation
does not rule out a later alignment with soft directions. Such alignment,
together with an attracting bad branch, would have to be established separately.

## An admissible baseline verifies the easy conditions but gives no failure

The choices \(x_a=e_a\) and \(\phi_1=\phi_2=\tanh\) satisfy the geometric and
activation regularity conditions. For every fixed strip
\(|\operatorname{Im}z|<\rho<\pi/2\), \(\tanh\) is holomorphic and all its
fixed-order derivatives are bounded there. The first recursive Gaussian Gram
matrix is \(Q_1=qI_3\), where
\(q=\mathbb E[\tanh(G)^2]>0\) for \(G\sim N(0,1)\). The second is
\(Q_2=\widetilde q I_3\), where
\(\widetilde q=\mathbb E[\tanh(\sqrt q G)^2]>0\).

For \(n\ge3\), \(H_0^{(1)}\) has rank three almost surely. To see this without a
genericity assumption, each row has three independent continuously distributed
coordinates. Conditional on any two independent rows, the next row has zero
probability to lie in their span. Conditional on \(H_0^{(1)}\), each row of
\(Z_0=W_0H_0^{(1)}\) has a nondegenerate Gaussian distribution; applying the
coordinatewise diffeomorphism \(\tanh\) again gives a density on an open cube.
The same argument proves that \(H_0^{(2)}\) has rank three almost surely.
Consequently initial loss descent is strict for every fixed \(y\ne0\).

Full feature rank also implies realizability: with these hidden parameters,
the readout

\[
w=nH_0^{(2)}\bigl(H_0^{(2)\top}H_0^{(2)}\bigr)^{-1}y
\]

fits all three labels. This is a realizability argument, not a permitted change
to the stipulated zero-head initialization.

Both hidden feature matrices begin moving at second order almost surely.
Here is a direct verification. Their second derivatives at zero are real
analytic functions of \((A_0,W_0)\). Choose an index \(k\) with \(y_k\ne0\),
and evaluate these functions at a deterministic point with the only nonzero
entries \(A_{1k}=t>0\) and \(W_{11}=s>0\). Set
\(b=\tanh t\) and \(c=\tanh(sb)\). The exact flow gives

\[
\begin{aligned}
\ddot W_{11}(0)&=\frac{4}{9n}y_k^2 c\,\operatorname{sech}^2(sb)b>0,\\
\ddot A_{1k}(0)&=\frac49y_k^2 c\,\operatorname{sech}^2(sb)s
                    \operatorname{sech}^2(t)>0.
\end{aligned}
\]

Therefore \(\ddot h_{1k}^{(1)}(0)>0\), and

\[
\ddot z_{1k}^{(2)}(0)
=\ddot W_{11}(0)b+s\ddot h_{1k}^{(1)}(0)>0,
\]

which implies \(\ddot h_{1k}^{(2)}(0)>0\). Neither analytic second-derivative
function is identically zero. The zero set of a nonzero real analytic function
has Lebesgue measure zero, so Gaussian initialization makes both feature
matrices move with probability one. This establishes only regularity,
realizability, strict initial descent, and genuine hidden-layer motion. No
positive limiting loss has been proved for this baseline.

## Remaining construction gap

A complete soft-mode construction would need an exact nonlinear mechanism
which (i) couples the three training residuals to an initially soft full-matrix
direction, (ii) produces an attracting positive-loss branch under the actual
flow, and (iii) captures unconditioned Gaussian starts with probability bounded
below independently of \(n\). The balance defect and the Gaussian singular
value observation establish none of these three assertions. In particular,
neither a finite-width bad local minimum nor an arbitrarily small nonlinear
perturbation supplies the required probability or infinite-time conclusion.
