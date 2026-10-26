# Almost-sure motion of both hidden feature matrices

This is a finite-width reduction of the user's conjecture, not a resolution of its large-width probability requirement. Scientific inputs are the user's model and this study's initial-geometry derivation. No other study or external theorem beyond elementary properties of real analytic functions is used.

Let \(x_1,x_2,x_3\) be unit vectors in \(\mathbb R^3\), distinct up to sign, and let \(y\in\mathbb R^3\setminus\{0\}\). Both fixed nonaffine activations \(\phi_1,\phi_2\) are real on the real axis and holomorphic on a common strip \(|\operatorname{Im}z|<\rho\), with bounded first derivatives there. At width \(n\), write
\[
H_1=\phi_1(AX),\quad Z=WH_1,\quad H_2=\phi_2(Z),\quad
X=[x_1,x_2,x_3],\quad f=H_2^\top w/n,\quad
L=\|f-y\|^2/3.
\]
All activation operations on matrices are entrywise. Here \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). All entries of \(A(0)\) and \(W(0)\) are independent, with laws \(N(0,1)\) and \(N(0,1/n)\), respectively, and \(w(0)=0\). The exact dynamics are
\[
\dot A=-n\nabla_A L,\qquad \dot W=-\nabla_W L,\qquad
\dot w=-n\nabla_w L.
\]

**Claim.** For every \(n\ge4\), almost surely,
\[
\dot L(0)<0,\qquad \ddot H_1(0)\ne0,\qquad
\ddot H_2(0)\ne0.
\]
Thus both hidden feature trajectories are nonconstant. In particular, at these widths,
\[
\mathbb P\{\dot L(0)<0,\ L(\infty)>0,\
H_1(\cdot)\text{ and }H_2(\cdot)\text{ are nonconstant}\}
=\mathbb P\{L(\infty)>0\}.
\]
The loss limit exists. Indeed, for the full parameter vector \(\theta\) and its constant positive mobility matrix \(M\), the identity
\[
-\dot L=\|\dot\theta\|_{M^{-1}}^2
\]
and Cauchy--Schwarz bound parameter displacement on every finite time interval. A finite maximal endpoint would therefore have a finite parameter limit, where the locally Lipschitz vector field extends the solution. Thus the flow is global, and its nonnegative decreasing loss has a limit.

## Affine independence of the first-layer feature functions

The four scalar functions
\[
1,\quad u\mapsto\phi_1(u^\top x_1),\quad
u\mapsto\phi_1(u^\top x_2),\quad
u\mapsto\phi_1(u^\top x_3)
\]
are linearly independent. Indeed, an affine relation between them, differentiated at \(u=0\) to an order \(k\ge2\) for which \(\phi_1^{(k)}(0)\ne0\), gives
\[
\sum_{a=1}^3 c_a x_a^{\otimes k}=0.
\]
Such a \(k\) exists: otherwise analyticity on the connected real axis would make \(\phi_1\) affine. These three tensors are independent. For each \(a\), choose for each \(b\ne a\) a linear form \(\ell_b\) with \(\ell_b(x_b)=0\) and \(\ell_b(x_a)\ne0\); the homogeneous polynomial
\[
\prod_{b\ne a}\ell_b(u)\,(x_a^\top u)^{k-2}
\]
annihilates the other two tensors but not \(x_a^{\otimes k}\). Therefore every \(c_a=0\), and the constant coefficient vanishes as well.

It follows that there is an \(A_*\in\mathbb R^{n\times3}\), for every \(n\ge4\), such that the \(n\times4\) matrix
\[
[\boldsymbol1,H_1(A_*)]
\]
has rank four: otherwise the span of all possible evaluation rows would be a proper subspace of \(\mathbb R^4\), yielding a nonzero linear relation between the four functions.

## A nonconstant analytic quantity depending on the first layer

Define the scalar function of the hidden parameters
\[
F(A,W)=\|H_2(A,W)y\|^2.
\]
Its derivative with respect to \(A\) is not identically zero. To see this, fix the preceding \(A_*\). For any \(z\in\mathbb R^3\), the rank-four property supplies \(v\in\mathbb R^n\) such that
\[
v^\top\boldsymbol1=0,\qquad v^\top H_1(A_*)=z^\top.
\]
Let the first row of \(W\) be \(v^\top\) and all other rows zero. Then, writing \(Y=\sum_a y_a\),
\[
F(A_*,W)=\left(\sum_a y_a\phi_2(z_a)\right)^2
 +(n-1)\phi_2(0)^2Y^2,
\qquad
F(0,W)=n\phi_2(0)^2Y^2.
\]
Because \(y\ne0\) and \(\phi_2\) is nonconstant, the continuous scalar function \(\sum_a y_a\phi_2(z_a)\) is nonconstant, and so is its square. Choose \(z\) so that the two displayed values differ. This proves the assertion about the \(A\)-derivative.

Consequently \(\|\nabla_A F\|^2\) is a nonzero real analytic function on the connected space of hidden parameters. Its zero set has Lebesgue measure zero. The initial Gaussian law has an everywhere positive density, so
\[
\nabla_A F(A(0),W(0))\ne0
\quad\text{almost surely}. \tag{1}
\]
For completeness, the analytic zero-set fact follows locally by induction on dimension: expand in one coordinate; unless the function vanishes identically, one Taylor coefficient is a nonzero analytic function of the other coordinates. Outside its zero set, the one-variable analytic slices have discrete zero sets. Fubini's theorem applies, and countably many local boxes cover the domain.

## Exact initial accelerations

Let \(\eta=(\operatorname{vec}A,\operatorname{vec}W)\), let
\[
M_\eta=\operatorname{diag}(nI,I),
\]
and let \(J\) be the Jacobian of \(\operatorname{vec}H_2\) with respect to \(\eta\), evaluated at initialization. Put
\[
g=\operatorname{vec}\bigl((H_2y)y^\top\bigr).
\]
Since \(w(0)=0\),
\[
\dot\eta(0)=0,\qquad \dot w(0)=\frac23H_2y.
\]
Differentiating the hidden-weight gradient-flow equations gives exactly
\[
\ddot\eta(0)=\frac{4}{9n}M_\eta J^\top g
=\frac{2}{9n}M_\eta\nabla_\eta F.
\]
In particular,
\[
\ddot A(0)=\frac29\nabla_A F\ne0
\]
almost surely by (1).

Every row of \(\nabla_A F\), and hence of \(\ddot A(0)\), belongs to \(\operatorname{span}\{x_1,x_2,x_3\}\). Also every \(\phi_1'(A_j(0)^\top x_a)\) is nonzero almost surely: the zeros of the nonzero one-variable analytic function \(\phi_1'\) are discrete, and each preactivation has a continuous Gaussian law. Since the initial hidden velocities vanish,
\[
(\ddot H_1(0))_{ja}
=\phi_1'(A_j(0)^\top x_a)\,\ddot A_j(0)^\top x_a.
\]
If this whole matrix vanished, each row of \(\ddot A(0)\) would both belong to the span of the inputs and be orthogonal to it. That would contradict \(\ddot A(0)\ne0\). Thus \(\ddot H_1(0)\ne0\) almost surely, even when the three inputs are linearly dependent.

For the second layer, the chain rule and \(\dot\eta(0)=0\) give
\[
\operatorname{vec}\ddot H_2(0)
=J\ddot\eta(0)
=\frac{4}{9n}JM_\eta J^\top g.
\]
Therefore
\[
g^\top\operatorname{vec}\ddot H_2(0)
=\frac{4}{9n}\|M_\eta^{1/2}J^\top g\|^2>0.
\]
Strict positivity follows from (1), since \(\nabla_\eta F=2J^\top g\) has a nonzero \(A\)-block.

Finally, \(F=0\) would imply \(H_2y=0\), hence \(g=0\) and \(\nabla_A F=0\). Equation (1) therefore implies \(F>0\) almost surely. The exact initial loss derivative is
\[
\dot L(0)=-\frac{4}{9n}\|H_2y\|^2<0.
\]
This proves all three assertions. None of them controls the probability of positive limiting loss; they remove the additional nontriviality conditions from that probability question.
