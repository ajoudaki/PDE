# Counterexample search for simultaneous Euler training

Scientific input was the supervisor's prompt alone. No experiments or external sources were used. Throughout, the loss is \(\mathcal L=m^{-1}\sum_{s=1}^m(f_s-y_s)^2\). The first-layer, internal-layer, and readout mobilities are respectively \(n,1,n\), with the internal mobility applied separately at each layer. All raw parameters use the gradient at the beginning of the step. The physical time at step \(k\) of size \(h>0\) is \(kh\).

## An obstruction when the sample count is allowed to grow

Fix every activation to \(\tanh\), fix the depth \(L\ge2\), and take the orthonormal inputs \(x_s=e_s\in\mathbb R^m\) with \(y_s=1\). These labels are realizable at every width \(n\). Take every first-layer entry equal to one and all internal entries equal to \(1/n\). If \(c_1=\tanh(1)\) and \(c_j=\tanh(c_{j-1})\) for \(2\le j\le L\), every last feature equals \(c_L\). The constant readout \(w_i=1/c_L\) interpolates. The Euclidean norm of a teacher's first-layer row in this construction is \(\sqrt m\).

For this family the population predictions stay uniformly close to zero up to every prescribed finite physical time as \(m\to\infty\). In particular no choice of fitting time depending only on depth, these activations, pair separation, label bound, and the target accuracy works simultaneously for every \(m,d\).

**Proof.** For a hidden-layer vector \(v\in\mathbb R^n\), write \(\|v\|_n=\|v\|_2/\sqrt n\). Let \(a_{j,s}^k\) be the layer-\(j\) activation on sample \(s\) after \(k\) updates, and let

\[
A=\left\|\frac1m\sum_s a_{L,s}^0\right\|_n.
\]

Conditional on the initial internal matrices, the first-layer columns are independent symmetric Gaussian vectors. Each later layer is odd. Consequently the final features are conditionally independent and centered across samples. Since each entry has magnitude at most one, \(\mathbb EA^2\le1/m\).

Work on the event that \(A\le2/\sqrt m\) and each initial internal operator norm is at most ten. This event has probability at least \(3/4-o_n(1)\) at fixed depth. Indeed Markov's inequality gives the first bound. For an internal matrix \(W\), take a maximal \(1/4\)-separated subset of the Euclidean unit sphere. The disjoint radius-\(1/8\) balls around its points fit in a ball of radius \(9/8\), so this set has at most \(9^n\) points and covers the sphere to distance \(1/4\). Approximating each unit vector in a bilinear form by a net point gives \(\|W\|_{\rm op}\le2\max_{u,v}|u^\top Wv|\) on the net. Each fixed form has law \(N(0,1/n)\). A union bound gives \(\Pr(\|W\|_{\rm op}>10)\le2\cdot81^n e^{-25n/2}\).

Let \(D_k\) be the maximum of \(\|w^k\|_n\), the internal differences \(\|W_j^k-W_j^0\|_{\rm op}\) for \(2\le j\le L\), and the first-layer differences \(\|(W_1^k-W_1^0)x_s\|_n\) over the samples. Then \(D_0=0\). Whenever \(D_k\le1\), all internal norms are at most eleven, and \(\max_s|f_s^k|\le\|w^k\|_n\le D_k\). The 1-Lipschitz activation yields

\[
\max_s\|a_{j,s}^k-a_{j,s}^0\|_n\le c'_jD_k,
\qquad c'_1=1,\quad c'_j=11c'_{j-1}+1.
\]

Indeed the preactivation difference is the sum of the current matrix times the preceding feature difference and the matrix difference times the initial feature.

Write \(b_{j,s}\) for the backpropagated derivative of \(n f_s^k\) with respect to the layer-\(j\) preactivation. Backpropagation through transposed current matrices and activation derivatives of magnitude at most one yields \(\|b_{j,s}\|_n\le11^{L-j}D_k\). With \(r_s=f_s^k-1\), the exact internal increment is \(-2h(nm)^{-1}\sum_s r_s b_{j,s}(a_{j-1,s}^k)^\top\). Its operator norm is at most \(4h\,11^{L-j}D_k\). Applying the first-layer increment to \(x_u\) gives \(-2h m^{-1}\sum_s r_s b_{1,s}x_s^\top x_u\), whose normalized vector norm is at most \(4h\,11^{L-1}D_k\). The readout increment is \(2h m^{-1}\sum_s(1-f_s^k)a_{L,s}^k\), with norm at most \(2h[A+(c'_L+1)D_k]\) by adding and subtracting the average initial feature.

Taking \(C=\max\{4\cdot11^{L-1},2(c'_L+1)\}\), these estimates yield

\[
D_{k+1}\le(1+Ch)D_k+2h A,\qquad
D_k\le 2 A\,(e^{Ckh}-1)/C
\]

as long as the previous bounds are at most one. For any finite \(S\) choose \(m\) so large that \(4(e^{CS}-1)/(C\sqrt m)<1\). Induction then proves the bound throughout \(kh\le S\). At each fixed \(m,h,k\), convergence in probability to deterministic finite-step population predictions transfers the bound

\[
\max_s|f_s^k|\le \frac{4(e^{CS}-1)}{C\sqrt m}
\]

to that limit because the event has probability bounded away from zero as \(n\to\infty\). Hence the population loss tends to \(1\) as \(m\to\infty\) for every such finite horizon, uniformly in the finite step pairs on it. Given proposed common constants \(T,h_*\), take \(h=\min(h_*,1)\), \(k=\lceil T/h\rceil\), and \(S=T+1\). Sufficiently large \(m\) violates, for example, the claimed loss bound \(1/8\). The ordering is the fixed-step width limit for each \(m\) followed by the family comparison across \(m\).

## A fixed-instance obstruction to a loss-sublevel curvature bound

Use the same realizable construction at \(m=d=2\) and any even width. Keep the displayed hidden matrices and give half the readout entries value \(c_L^{-1}+M\) and the rest value \(c_L^{-1}-M\), for any \(M>0\). Both predictions remain one. Write \(J\) for the prediction Jacobian, with rows indexed by samples and columns by raw parameters, and \(P\) for the diagonal mobility matrix. At interpolation the Euler map has derivative \(I-2h P J^\top J/m\). Its eigenvalues different from one agree with those of \(I-2h J P J^\top/m\), since \(P\) is positive definite and the two products of \(JP^{1/2}\) with its transpose have the same nonzero eigenvalues.

For either sample, the derivative with respect to \(W_{L,ij}\) equals \(n^{-1} w_i\tanh'(c_{L-1})c_{L-1}\). Thus the last internal layer contributes the constant matrix with every entry

\[
q_M=(c_L^{-2}+M^2)\tanh'(c_{L-1})^2 c_{L-1}^2
\]

to \(JPJ^\top\). All remaining layer contributions are positive semidefinite. Testing against the constant unit vector gives \(\lambda_{\max}(JPJ^\top/m)\ge q_M\). For every positive step, a sufficiently large \(M\) gives a zero-loss fixed point with a linearized Euler eigenvalue below \(-1\). Even perfect fit on this fixed data set imposes no common curvature bound. The canonical initialization has \(w=0\). This construction supplies no trajectory reaching those large-cancellation interpolants.

## Varying the activations

Fix the orthogonal pair, the labels equal to one, and all earlier activations equal to \(\tanh\). Replacing the last activation by \(\delta\tanh\), for \(0<\delta\le1\), preserves a common strip and uniform upper derivative bounds on every fixed strip of half-width smaller than \(\pi/2\). Multiplying the original teacher's readout by \(1/\delta\) realizes the labels. For every width and trajectory, letting \(u_k=\|w^k\|_n\) gives \(\max_s|f_s^k|\le\delta u_k\). The readout update implies

\[
u_{k+1}\le u_k+2h\delta(1+\delta u_k),\qquad
\delta u_k\le (1+2h\delta^2)^k-1\le e^{2kh\delta^2}-1.
\]

Consequently uniform fitting time across these activations also fails under the stipulated upper regularity bounds alone.

## Pointwise status

The fixed-instance, fixed-activation small-step conclusion remains open in this attempt. The family varying the sample count and the family varying the activation both change quantities fixed in the conjecture. A counterexample requires one admissible instance and sequences \(h_j\downarrow0\), \(k_jh_j\to\infty\) whose population losses exceed a common positive tolerance. Instability at one large step, instability of another initialization, and arbitrarily slow fitting across the two families above each leave that requirement unresolved. A local descent proof based on an upper Jacobian bound would need to control that Jacobian on canonical trajectories, including the effect of cancelling readout components.
