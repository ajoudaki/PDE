# Mathematical checks on the formulation

Use the setup and normalization in CONJECTURE.md. Three checks distinguish the proposed quantifiers from simpler statements. All are theoretical.

## Compatibility for this activation class

Let \(G\) be a standard normal vector in \(\mathbb R^d\). For pairwise nonaligned unit inputs and a nonaffine activation \(\phi_1\) in the stated class, the random features \(\phi_1(G^\top x_a)\) are linearly independent in \(L^2\). Indeed, suppose a linear combination with coefficients \(c_a\) vanishes almost surely. Gaussian full support and continuity give the identity at every \(G=g\). Set \(g=t x_b\) and differentiate \(j\) times at \(t=0\). For every \(j\) with \(\phi_1^{(j)}(0)\ne0\),
\[
\sum_a c_a(x_b^\top x_a)^j=0\qquad(1\le b\le m).
\]
Such orders are unbounded. Otherwise analyticity and the identity theorem would make \(\phi_1\) a polynomial everywhere on the real axis. Its bounded derivative there would force it to be affine. Choose an order \(j\) with \((m-1)(1-\delta)^j<1\). The matrix of the displayed system has diagonal one and absolute off-diagonal row sum strictly less than one. In a row indexed by a largest \(|c_b|\), its equation forces \(c_b=0\). Thus the only linear relation is the zero relation.

Consequently the first population feature Gram is positive definite. At each later layer a Gaussian vector with positive definite covariance has full support in \(\mathbb R^m\). A relation \(\sum_a c_a\phi_j(z_a)=0\) on that support forces each \(c_a=0\) by varying one coordinate. This proves inductively that the last population feature Gram \(Q\) is positive definite. Its entries depend continuously on the inputs. One can couple Gaussian vectors by their positive semidefinite square roots applied to one standard Gaussian vector, and use the Lipschitz bound for convergence in \(L^2\). The compact separated input family therefore has a positive minimum initial eigenvalue when nonempty.

Every label vector on these data is also realized by sufficiently wide finite networks. The first-layer response vectors as the row weight varies span \(\mathbb R^m\) by the preceding linear-independence argument, so choose \(m\) rows giving rank \(m\). Whenever previous features have column rank \(m\), a row of the next weight matrix can assign arbitrary preactivations on the \(m\) samples. Its possible response vectors contain a product of nonempty open intervals because its activation is continuous and nonconstant. These vectors again span \(\mathbb R^m\). At the final layer choose the linear readout by solving the full-rank system. This is a realizability construction only. In the conjecture training starts at the prescribed random weights.

## What a single update can do

Let \(H_k\) be the matrix of top-layer sample features, \(r_k=f_k-y\) the residual vector, and \(\alpha=2h/m\). At the first step only the readout moves since the initial readout is zero. The finite-width first prediction is exactly \(\alpha H_0^\top H_0 y/n\). Thus its population limit is \(f_1=\alpha Qy\). For an eigenvector label \(Qy=\lambda y\), choosing \(h=m/(2\lambda)\) gives exact first-step population fitting. This works at arbitrary label magnitude for that direction. It shows directly why existence of a single successful step and iteration can reward a coincidence.

At general \(k\) there is still an exact identity,
\[
r_{k+1}=(I-\alpha H_k^\top H_k/n)r_k+(H_{k+1}-H_k)^\top w_{k+1}/n.
\]
It follows by inserting \(w_{k+1}=w_k-\alpha H_k r_k\) into the new predictions. The second term uses the same trained hidden layers as the old predictions. Equivalently, since \(w_0=0\), the prediction vector is \(-\alpha\sum_{j<k}(H_k^\top H_j/n)r_j\). Each hidden mixer, in turn, is its original Gaussian matrix plus all of its residual-weighted rank-one writes. All these identities pass to each fixed finite population computation with its genuine history of matrix and transpose calls. A lower bound on the initial Gram alone controls only the first update. At arbitrary label size a sign or accumulated bound for the full feature-change contribution is missing.

## Necessity of a quantitative separation for a common time

It already arises for two inputs, labels \(1,-1\), and the allowed choice \(\phi_j=\tanh\) in all layers. At any fixed step \(h>0\) and any fixed finite \(k\), the trained finite-width predictor has an input Lipschitz bound \(C_{h,k}\) with probability tending to one, uniformly over these two inputs. Here is a direct bound. Set \(R\) equal to the maximum of \(1,\|W^{(1)}\|_{\mathrm{op}}/\sqrt n,\max_{2\le j\le L}\|W^{(j)}\|_{\mathrm{op}},\|w\|_2/\sqrt n\). Initially \(R\) is bounded by a deterministic constant with probability tending to one. For the hidden Gaussian matrices this follows by a union bound on two \(1/4\)-nets of the unit sphere of size at most \(9^n\) each, since each fixed bilinear contraction has law \(N(0,1/n)\) and the net maximum bounds at least half the operator norm. The first matrix bound follows from its Frobenius norm and fixed \(d\).

At a state with bound \(R\), all activation vectors have norm at most \(\sqrt n\), and \(|r_a|\le R+1\). Each residual-free backpropagated vector in layer \(j\) has norm at most \(\sqrt n\,R^{L-j+1}\), by \(|\tanh'|\le1\). The explicit gradient update and the operator norm of a rank-one matrix therefore give \(R^+\le R+2h(R+1)R^L\). Iterating this scalar map gives a finite deterministic bound for every fixed \(h,k\), independent of \(n\) and the data. The input Lipschitz constant is bounded by \(R^{L+1}\) because of the normalized readout, first-layer scaling, and the real Lipschitz constant one of \(\tanh\).

For two inputs a distance \(s\) apart this implies
\[
\tfrac12\big[(f_1-1)^2+(f_2+1)^2\big]\ \ge\ (1-C_{h,k}s/2)_+^2 .
\]
Take the population limit at fixed \(s,h,k\). For any proposed common finite \(T,h_*\) over the entire nonaligned class, fix \(h=h_*\) and \(k=\lceil T/h\rceil\), then choose \(s>0\) sufficiently small. The bound exceeds \(1/2\), although the two labeled inputs are exactly realizable. Thus the counterexample concerns uniformity over geometries approaching collision. Every individual nonaligned finite dataset belongs to a separated family for some \(\delta>0\).

## Reading the quantifiers

For a given accuracy the claim requires every finite \(k\ge\lceil T/h\rceil\), so an isolated crossing is insufficient. A lower step need only have its own finite population program. There is no exchange of a width limit with a growing program length. The step threshold can shrink as the requested accuracy improves. Even common constants at each accuracy do not assert exact convergence for one preassigned positive step across all accuracies.

The exact negation for a fixed nonempty separated family is an \(\varepsilon_0>0\) and, for every integer \(j\ge1\), instances \((X_j,y_j)\) from that family and \(0<h_j\le1/j\), finite \(k_j\) with \(k_jh_j\ge j\), for which \(\ell_{k_j}(h_j;X_j,y_j)>\varepsilon_0\). A single fixed failing instance suffices, but varying instances can also refute the uniform assertion. This diagonal statement uses admissible instances fixed before each individual width limit.
