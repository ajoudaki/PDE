# Smooth activation counterexample retry

Status: **no counterexample established**. This is a fresh, prompt-only attempt. It uses no study history, book passages, code, or other agents' scientific findings. The results below identify exact requirements and failed constructions; they do not establish a fitting theorem for the broad smooth class.

The target is a fixed pair of nonlinear, globally Lipschitz, at-most-linear-growth, \(C^\infty\) activations for which canonical three-layer training fails with probability bounded away from zero as width grows. The three unit inputs must be linearly independent, the labels fixed and realizable, the initial second-layer feature Gram matrix positive definite, the loss initially decreasing, and both hidden layers genuinely moving. An event requiring all independently initialized neurons to be exceptional is insufficient.

## Exact setup and loss identity

Let \(x_a\in\mathbb R^d\), \(a=1,2,3\), be the inputs. At width \(n\), the parameters have shapes \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Define

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=\phi_1(z_a^{(1)}),\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=\phi_2(z_a^{(2)}),\quad
f_a=\frac1n w^\top h_a^{(2)},\quad r_a=f_a-y_a.
\]

Activations act coordinatewise. The loss is

\[
\mathcal L=\frac13\sum_{a=1}^3r_a^2.
\]

The mobilities \((n,1,n)\) give the exact equations

\[
\begin{aligned}
\dot w&=-\frac23\sum_a r_a h_a^{(2)},\\
\dot W&=-\frac{2}{3n}\sum_a r_a
 \bigl(w\odot\phi_2'(z_a^{(2)})\bigr)h_a^{(1)\top},\\
\dot A&=-\frac23\sum_a r_a
 \left[W^\top\bigl(w\odot\phi_2'(z_a^{(2)})\bigr)
 \odot\phi_1'(z_a^{(1)})\right]x_a^\top.
\end{aligned}
\]

Here all entries of \(A(0)\) are independent \(N(0,1)\), all entries of \(W(0)\) are independent \(N(0,1/n)\), the two matrices are independent, and \(w(0)=0\). In particular, both hidden-layer velocities vanish at time zero for every activation pair. Requiring hidden-layer movement must therefore mean movement at positive times.

Write

\[
Q_2^{(n)}(t)_{ab}=\frac1n h_a^{(2)}(t)^\top h_b^{(2)}(t).
\]

Let \(J_f\) be the Jacobian of the three outputs with respect to all parameters, and let \(D\) multiply the \(A,W,w\) parameter blocks by \(n,1,n\), respectively. The matrix

\[
K^{(n)}=J_fDJ_f^\top
\]

is positive semidefinite and satisfies \(K^{(n)}\succeq Q_2^{(n)}\), since its readout contribution is exactly \(Q_2^{(n)}\). Therefore

\[
\dot r=-\frac23K^{(n)}r,\qquad
\dot{\mathcal L}=-\frac49r^\top K^{(n)}r
\leq-\frac43\lambda_{\min}(Q_2^{(n)})\mathcal L.
\]

At initialization the hidden-parameter Jacobians vanish, so

\[
\dot{\mathcal L}(0)=-\frac49y^\top Q_2^{(n)}(0)y.
\]

Thus positive definite initial features already imply strict initial loss decrease for nonzero labels. They do not control the subsequent time integral of the smallest feature eigenvalue. A necessary condition for a positive limiting loss is

\[
\int_0^\infty\lambda_{\min}(Q_2^{(n)}(t))\,dt<\infty.
\]

Indeed, integration of the preceding differential inequality proves fitting whenever this integral diverges.

Smoothness gives local existence and uniqueness. The dissipation identity also gives

\[
\int_0^T\left(\frac1n\|\dot A\|_F^2+\|\dot W\|_F^2+
\frac1n\|\dot w\|^2\right)dt\leq\mathcal L(0).
\]

For every finite \(T\), Cauchy–Schwarz bounds the path length in this weighted Euclidean norm by \(\sqrt{T\mathcal L(0)}\). Parameters cannot escape to infinity in finite time; the smooth vector field can consequently be continued globally. Finite-time blowup does not provide a counterexample.

## Population initial positive definiteness is automatic here

Let \(X\in\mathbb R^{3\times d}\) have rows \(x_a^\top\). Linear independence means that \(XX^\top\) is positive definite. Consequently \(G\sim N(0,XX^\top)\) has an everywhere positive density on \(\mathbb R^3\).

For a continuous, nonconstant scalar function \(\phi\) of at most linear growth, define

\[
Q_{ab}=\mathbb E[\phi(G_a)\phi(G_b)].
\]

For any \(c\in\mathbb R^3\),

\[
c^\top Qc=\mathbb E\left[\left(\sum_a c_a\phi(G_a)\right)^2\right].
\]

If this is zero, the continuous function \(\sum_a c_a\phi(g_a)\) vanishes everywhere: otherwise it is bounded away from zero on some open ball, which has positive Gaussian probability. Fixing every coordinate except \(g_a\), then comparing two values at which \(\phi\) differs, gives \(c_a=0\). Thus \(Q\) is positive definite.

Applying this argument first to \(\phi_1\) gives a positive definite matrix \(Q_1\). Applying it to \(\phi_2\) and a Gaussian vector with covariance \(Q_1\) gives positive definite \(Q_2\). These are the two population initialization feature Gram matrices.

The empirical first Gram matrix converges to \(Q_1\) by the law of large numbers. Conditional on the first features, the rows of the second preactivation matrix are independent Gaussians with that empirical covariance. At-most-linear growth supplies finite Gaussian moments; conditional averaging and continuity in the covariance then give \(Q_2^{(n)}(0)\to Q_2\) in probability. In particular, empirical positive definiteness has probability tending to one. This argument proves initialization nondegeneracy, not persistent nondegeneracy during training.

## A concrete smooth plateau trap, and why it fails the requested test

Take orthogonal unit inputs \(x_a=e_a\), \(d=3\), and

\[
\phi_1(s)=\tanh s,\qquad
\phi_2(s)=1+\beta(s),\qquad
\beta(s)=
\begin{cases}
\exp\!\left(1-\frac1{1-s^2}\right),&|s|<1,\\
0,&|s|\geq1.
\end{cases}
\]

Both activations are nonlinear, bounded, \(C^\infty\), and globally Lipschitz. The second activation is **outside any class requiring analyticity on a strip containing the real axis**: it is constant on an open real interval and is not globally constant.

Every label vector is realizable when \(n\geq3\). To see this, choose \(0<\kappa<1\) and set the first three rows of \(A\) to \(\operatorname{arctanh}(\kappa)e_i^\top\), with all other rows zero. The first three rows of the first feature matrix are then \(\kappa I_3\). Choose the first three rows of \(W\) so that \(z_{ia}^{(2)}=0\) when \(i=a\), and \(z_{ia}^{(2)}=2\) otherwise. This is possible by prescribing \(W_{ia}=z_{ia}^{(2)}/\kappa\) for the first three columns. Their second feature matrix is \(I_3+\mathbf1\mathbf1^\top\), which is invertible. Setting the remaining readout coordinates to zero and solving this three-dimensional linear system realizes any prescribed \(y\).

Nevertheless, if every second-layer preactivation at every sample starts outside \((-1,1)\), then every second feature is exactly one and every second activation derivative is zero. Both hidden layers remain frozen. For \(y=(1,2,3)\), all readout coordinates follow the same scalar path

\[
w_i(t)=2(1-e^{-2t}),\qquad f_a(t)=2(1-e^{-2t}),
\]

so

\[
\mathcal L(t)=\frac23+4e^{-4t}.
\]

This has strict initial loss decrease and positive limiting loss, with globally realizable labels. But it fails **three** requested conditions:

1. \(Q_2^{(n)}(0)=\mathbf1\mathbf1^\top\) has rank one.
2. Neither hidden layer moves.
3. Its unconditioned initialization probability tends to zero.

For the third point, conditional on \(A\), the rows of the second preactivation matrix are independent with covariance \(Q_1^{(n)}\). If

\[
p(Q)=\mathbb P_{Z\sim N(0,Q)}\{|Z_a|\geq1\text{ for all }a\},
\]

then the all-flat event has conditional probability \(p(Q_1^{(n)})^n\). The limiting covariance \(Q_1\) is positive definite, so \(p(Q_1)<1\). By continuity and covariance concentration, this probability tends to zero; on a fixed sufficiently small covariance neighborhood it is bounded by \(p_0^n\) for some fixed \(p_0<1\).

Replacing the single plateau value by several plateau values does not repair the argument. If the hidden features are frozen and their initial Gram matrix is positive definite, then

\[
r(t)=\exp\!\left(-\frac23Q_2^{(n)}(0)t\right)(-y),
\]

which converges to zero exponentially. A valid counterexample needs a genuinely dynamical deterioration of the features, not merely a collection of initially frozen neurons.

## Why the proposed repairs remain unproved

**Finite-time arrival at a smooth flat boundary.** Suppose a scalar coordinate satisfies

\[
\dot z=\phi'(z)b(t,z)
\]

and the vector field is locally Lipschitz in \(z\). If \(\phi'(b_*)=0\), then \(z(t)=b_*\) is a solution. Uniqueness, applied backward from a proposed finite hitting time, prevents a different solution from hitting that boundary at finite time. A statement that all active neurons simply enter the flat region is therefore invalid for this scalar mechanism.

In the actual network, sample preactivations are coupled. Terms from other samples can carry a coordinate across its own flat boundary, so the scalar argument is not a global impossibility theorem. Conversely, citing sample coupling without controlling every remaining active direction is not a collapse proof.

There is also a stronger invariant-set obstruction that survives the coupling. If a first-layer row \(A_i\) satisfies \(\phi_1'(A_i x_a)=0\) for all three samples, then its velocity is zero for every value of the other parameters. Holding that row fixed and evolving the remaining parameters gives a solution. Local backward uniqueness therefore prevents an initially active row from reaching that fully inactive row state at a finite time.

Similarly, if \(\phi_2'(z_{ia}^{(2)})=0\) for every neuron and sample, then all hidden parameters have zero velocity, for every readout. Holding the hidden parameters fixed and evolving only the readout gives the local solution through that point. A trajectory that was outside this globally flat hidden set cannot enter it in finite time. Cross-sample drift can complete one coordinate's deactivation; it cannot evade uniqueness by completing total hidden deactivation at a finite time. This does not exclude asymptotic approach to the boundary of the flat set, or an active critical set with a rank-deficient feature matrix.

**Positive features and readout signs.** Positivity of \(h_{ia}^{(2)}\) does not by itself preserve \(w_i\geq0\). At a boundary point \(w_i=0\), the required inward-pointing condition is

\[
\dot w_i=\frac23\sum_a (y_a-f_a)h_{ia}^{(2)}\geq0.
\]

An initially positive value of this expression does not prove the condition at later boundary contacts. In particular, the fact that a large positive common component of the labels starts every readout in the same direction does not prove a permanent sign constraint.

**Collapse of a compactly supported first activation.** Taking \(\phi_1\) to vanish outside a compact interval permits a flat critical set with \(h_a^{(1)}=0\) for every sample and hence constant second features \(\phi_2(0)\). If the readout fits the mean label, the residual is orthogonal to the constant sample vector. The construction is a valid nonfitting critical set when labels differ. What is missing is a basin estimate under the unconditioned Gaussian initialization.

When \(\phi_2'(0)\ne0\), the leading first-layer force near that set contains, for row \(i\),

\[
-\frac23\phi_2'(0)(W^\top w)_i
\sum_a r_a\phi_1'(A_i x_a)x_a^\top.
\]

A nonzero residual orthogonal to the constant vector has mixed signs. Therefore a fixed row backpropagation sign cannot, without further geometry, make the separate sample forces all point toward extinction. When \(\phi_2'(0)=0\), this particular linear obstruction disappears, but the stability question becomes one about the coupled higher-order terms. No argument here controls those terms or proves capture of the positive Gaussian mass of potentially escaping feature patterns.

**Common-label saturation.** A large positive common label may initially favor common feature maxima. If the relevant outer features remain uniformly positive, the common prediction can be learned through the readout, so infinite integrated hidden forcing cannot be assumed. In particular, approaching a smooth maximum under a finite amount of forcing does not establish exact feature collapse. A subsequent contrast residual may act on whatever distinction remains.

## Conclusion

The explicit smooth construction above establishes that realizable labels and smooth globally Lipschitz nonlinearities permit nonfitting flat stationary sets. It does **not** establish failure with a nonvanishing Gaussian probability under the required nondegenerate, moving initialization. No counterexample satisfying all requested conditions was obtained in this attempt. The broad smooth fitting claim therefore remains open on the evidence in this report; the analytic-strip question is untouched.

The decisive unresolved obligation for the collapse route is a quantitative invariant basin or attracting-region argument that captures the unconditioned Gaussian ensemble, allows both hidden layers to move from a positive definite initial feature Gram matrix, and leaves a strictly positive limiting loss. A finite-width all-flat event, an informal saturation picture, or readout-sign intuition cannot replace that argument.
