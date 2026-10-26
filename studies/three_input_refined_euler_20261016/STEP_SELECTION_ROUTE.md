# Constant-step selection: exact finite-program results and the remaining gap

Status: partial theoretical result; the universal claim for arbitrary finite labels is open in this route. No experiments, external scientific retrieval, other study inputs, flow-existence assumptions, or Git writes were used.

Input scope: the supervisor's self-contained model assignment, its clarification that the loss is the squared average without a factor of one half, and required process/presentation skills. This independent route did not read the study's other approaches or history. The arguments below are internal derivations, not independent review or promotion.

## Model and target

There are three unit inputs \(x_a\in\mathbb R^3\), with no two parallel or antiparallel, and labels \(y\in\mathbb R^3\). At width \(n\), let \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Define

\[
g_a=Ax_a,\qquad h_a^{(1)}=\phi(g_a),\qquad
z_a=Wh_a^{(1)},\qquad h_a^{(2)}=\phi(z_a),\qquad
f_a=\frac1n w^\top h_a^{(2)},\qquad \phi(s)=\frac{s^2}{\sqrt3}.
\]

The residual is \(r=f-y\), and the loss is \(\mathcal L=\|r\|_2^2/3\). Simultaneous Euler training uses a single constant step \(h>0\) and mobilities \((n,1,n)\) for \((A,W,w)\):

\[
\begin{aligned}
w_{k+1}&=w_k-\frac{2h}{3}\sum_a r_{a,k}h_{a,k}^{(2)},\\
W_{k+1}&=W_k-\frac{2h}{3n}\sum_a r_{a,k}
  (w_k\odot\phi'(z_{a,k}))h_{a,k}^{(1)\top},\\
A_{k+1}&=A_k-\frac{2h}{3}\sum_a r_{a,k}
 \bigl[W_k^\top(w_k\odot\phi'(z_{a,k}))\odot\phi'(g_{a,k})\bigr]x_a^\top.
\end{aligned}
\]

Initially \(A_{ij}\) are independent standard Gaussians, \(W_{ij}\) are independent \(N(0,1/n)\), these families are independent, and \(w_0=0\). For each fixed finite \(K\) and \(h\), assume the stated tensor-program law gives a deterministic limiting prediction \(F_K(h;y)\in\mathbb R^3\). Write

\[
\mathcal L_K(h;y)=\frac13\|F_K(h;y)-y\|_2^2,
\qquad \mathcal L_0(y)=\frac13\|y\|_2^2.
\]

The question is whether every admissible dataset has some \(h>0\) and finite \(K\), both independent of width, with \(\mathcal L_K\le\mathcal L_0/2\), preferably also \(\mathcal L_K\le1/2\). The step is constant over all iterations. The case \(y=0\) is immediate.

## Exact initial kernel and optimal first step

Put \(\rho_{ab}=x_a^\top x_b\). Gaussian fourth moments give the first-layer covariance and the initial readout feature Gram matrix

\[
C_{ab}=\frac{1+2\rho_{ab}^2}{3},\qquad
H_{ab}=\frac{1+2C_{ab}^2}{3}.
\]

Both matrices are positive definite under the three-input hypothesis. Here is a direct proof that includes the possible linear dependence of the inputs themselves. The three rank-one matrices \(x_ax_a^\top\) are linearly independent: in any nonzero vanishing linear combination, taking the trace shows that both signs occur. With at most three terms, one side of the resulting equality of positive rank-one sums has only one term. Every vector on the other side must then lie in its one-dimensional range, contradicting the exclusion of parallel pairs. Thus, for every nonzero \(c\in\mathbb R^3\),

\[
c^\top Cc
=\frac13\left(\sum_a c_a\right)^2
 +\frac23\left\|\sum_a c_ax_ax_a^\top\right\|_F^2>0.
\]

If \(Z\) is a centered Gaussian vector with covariance \(C\), it has full support in \(\mathbb R^3\). Consequently

\[
c^\top Hc=\frac13\mathbb E\left[\left(\sum_a c_aZ_a^2\right)^2\right]>0
\]

for nonzero \(c\), because the displayed polynomial is not identically zero.

Since \(w_0=0\), the first hidden-weight updates vanish. Therefore

\[
F_1(h;y)=\frac{2h}{3}Hy.
\]

For \(y\ne0\), the unique minimizing positive step and the resulting loss ratio are

\[
h_* = \frac32\frac{y^\top Hy}{y^\top H^2y},\qquad
\frac{\mathcal L_1(h_*;y)}{\mathcal L_0(y)}
=1-\frac{(y^\top Hy)^2}{\|y\|_2^2\,y^\top H^2y}.
\]

This is an exact witness when the final fraction is at least \(1/2\). In particular, every label vector in a single eigenspace of \(H\), at any amplitude, is fitted exactly in one step.

Let \(\lambda_{\min}\) and \(\lambda_{\max}\) be the extreme eigenvalues of \(H\), and put \(\kappa=\lambda_{\max}/\lambda_{\min}\). The sharp worst-label ratio is

\[
\sup_{y\ne0}\frac{\mathcal L_1(h_*;y)}{\mathcal L_0(y)}
=\left(\frac{\kappa-1}{\kappa+1}\right)^2.
\]

To verify the bound, express a unit label in an eigenbasis and let \(p_i\) be its squared coordinates. For \(\lambda_i\in[m,M]\),
\(\lambda_i^2\le(m+M)\lambda_i-mM\). If \(\mu=\sum_i p_i\lambda_i\), then

\[
\frac{\mu^2}{\sum_i p_i\lambda_i^2}
\ge \frac{\mu^2}{(m+M)\mu-mM}
\ge\frac{4mM}{(m+M)^2}.
\]

The last rational function has its minimum at \(\mu=2mM/(m+M)\). Equality is attained using only extreme eigenspaces, with weights \(p_{\min}=M/(m+M)\) and \(p_{\max}=m/(m+M)\).

Thus \(\kappa\le3+2\sqrt2\) is sufficient for one-step half-loss reduction for every label. For orthogonal inputs, \(H\) has diagonal \(1\), off-diagonal \(11/27\), and eigenvalues \(49/27,16/27,16/27\). The worst-label ratio is then \((33/65)^2<1/2\).

There is no universal one-step theorem. For example, take

\[
x_1=(1,0,0),\qquad x_2=(\cos\varepsilon,\sin\varepsilon,0),\qquad x_3=(0,0,1),
\qquad 0<\varepsilon<\pi/2.
\]

As \(\varepsilon\downarrow0\), the limiting matrix has two identical rows, so \(\lambda_{\min}\to0\), whereas \(\lambda_{\max}\ge1\). Choosing the above mixture of extreme eigenvectors makes the best one-step loss ratio tend to \(1\). This refutes only the one-step witness, not the existence claim over all \(K\).

## Finite iterates are polynomials, without a moment-limit interchange

At finite width every iterate is polynomial jointly in \(h\), \(y\), and the initial Gaussian entries. Its degree in \(h,y\) is bounded independently of width for fixed \(K\).

For completeness, the prediction degree in \(h\) has the useful upper bound

\[
D_K=\frac{19\,13^{K-1}-7}{12},\qquad K\ge1.
\]

Indeed, after the first step the degrees of \((A,W,w)\) are bounded by \((0,0,1)\). If they are bounded by \((s,s,c)\), the prediction degree is bounded by \(d=6s+c\). The next hidden-weight degrees are bounded by \(s'=1+11s+2c\), and the next readout degree by \(c'=1+12s+c\). Hence \(d'=6s'+c'=13d+7\). Starting from \(d=1\) gives the displayed bound. Cancellations can lower the actual degree.

The deterministic tensor-program limit is also polynomial. To see this for fixed labels, choose \(D_K+1\) distinct positive steps. The finite-width coefficient vector is a fixed invertible Vandermonde transform of the evaluations at these steps. Each evaluation converges in probability to its deterministic limit; a finite union bound gives joint convergence, hence convergence of every coefficient. Evaluating the limiting coefficient vector at any other step identifies its value with the assumed pointwise limit there. The same argument on a finite multivariate interpolation grid proves polynomiality jointly in \(h\) and \(y\). This argument does not exchange an expectation with a width limit and does not need uniformity over infinitely many steps.

Two useful exact consequences are

\[
\partial_hF_K(0;y)=\frac{2K}{3}Hy,
\qquad
F_K(h;y)=\left[I-\left(I-\frac{2h}{3}H\right)^K\right]y+O_{K,y}(h^3).
\]

The hidden parameters start changing at order \(h^2\); their contribution to predictions starts at order \(h^3\), because the readout starts at order \(h\). Expanding the squared residual therefore gives

\[
\mathcal L_K(h;y)
=\mathcal L_0(y)
-\frac{4K}{9}y^\top Hy\,h
+\frac{4K(2K-1)}{27}y^\top H^2y\,h^2
+O_{K,y}(h^3).
\]

Every fixed \(K\) consequently admits a positive step giving strict improvement. This is weaker than half-loss reduction.

## A finite-step theorem for a neighborhood of zero labels

For every fixed admissible triple of inputs, there exist \(h_0>0\), \(K_0<\infty\), and \(\delta>0\), all independent of width, such that

\[
\|y\|_2\le\delta
\quad\Longrightarrow\quad
\mathcal L_{K_0}(h_0;y)\le\frac14\mathcal L_0(y).
\]

The proof uses only a fixed finite program; it takes neither a small-step limit nor a flow limit.

Under \(y\mapsto-y\), the exact recursion sends \(w\mapsto-w\) and leaves \(A,W\) unchanged. Thus \(F_K(h;y)\) is an odd polynomial in the labels. Moreover, the hidden parameters have no term linear in the labels. The linear term of the prediction is therefore exactly frozen-feature gradient descent:

\[
F_K(h;sv)
=s\left[I-\left(I-\frac{2h}{3}H\right)^K\right]v
 +s^3R_{K,h}(s^2,v),
\qquad \|v\|_2=1,
\]

where \(R_{K,h}\) is a finite polynomial. This identity follows either coefficientwise from the update or by first deriving it with the finite-width initial feature Gram matrix and then using its limit \(H\).

Set

\[
h_0=\frac{3}{2\lambda_{\max}},\qquad
q=1-\frac{\lambda_{\min}}{\lambda_{\max}}<1,
\]

and choose a finite \(K_0\) with \(q^{K_0}\le1/4\). If \(q=0\), take \(K_0=1\). The symmetric matrix \(I-H/\lambda_{\max}\) has operator norm \(q\). Since \(R_{K_0,h_0}\) is polynomial, the number

\[
B=\max_{0\le s\le1,\ \|v\|_2=1}
\|R_{K_0,h_0}(s^2,v)\|_2
\]

is finite. If \(B=0\), take \(\delta=1\). Otherwise take \(\delta=\min\{1,(4B)^{-1/2}\}\). For \(y=sv\), \(0<s\le\delta\),

\[
\|F_{K_0}(h_0;y)-y\|_2
\le s q^{K_0}+s^3B\le\frac{s}{2}.
\]

Squaring and dividing by three proves the theorem. With this choice \(\delta\le1\), the absolute loss is also at most \(1/12\). The polynomial coefficient bound can be evaluated from the fixed finite program, but this argument gives no useful lower bound on \(\delta\) as the input geometry degenerates or as \(K_0\) grows.

This is a local theorem in label amplitude. Rescaling arbitrary labels into its neighborhood changes the training problem and does not prove the requested arbitrary-label claim.

## What the algebraic/topological route does not yet prove

Polynomiality, strict initial descent, and growth of \(-\partial_h\mathcal L_K(0;y)\) with \(K\) do not imply crossing the half-loss level. Even prescribing the first two loss coefficients is insufficient. If \(a_K<0\), \(b_K\ge0\), and \(L>0\), the polynomials

\[
P_K(h)=L+a_Kh+b_Kh^2+\frac{64a_K^4}{L^3}h^4
\]

satisfy \(P_K(h)\ge3L/4\) for every \(h\ge0\). For \(h\le L/(4|a_K|)\), the negative linear term has magnitude at most \(L/4\). For larger \(h\), the fourth-order term is at least \(|a_K|h\). Taking \(a_K,b_K\) from the exact expansion above therefore gives abstract polynomial families with the same first two coefficients that never reach half. These polynomials are not claimed to be realizable neural trajectories; they show exactly what the jet argument fails to establish.

Likewise, an output curve \(h\mapsto F_K(h;y)\) can start at the origin, move initially toward \(y\), and escape to infinity while missing the ball \(\{f:\|f-y\|_2\le\|y\|_2/\sqrt2\}\). In three dimensions the complement of this ball is connected. A scalar intermediate-value argument therefore needs an additional direction or norm estimate. The first-step near-collision example exhibits this obstruction within the canonical model.

Three proposed bridges remain unproved:

1. **Taking \(h\) proportional to \(1/K\).** The fixed-\(K\) Taylor remainder above is not uniform in \(K\). Replacing it by a controlled finite-time trajectory would require an additional theorem; polynomiality does not provide one.
2. **Optimizing the step separately at each horizon.** There is no established inequality comparing \(\inf_{h>0}\mathcal L_{K+1}(h;y)\) with \(\inf_{h>0}\mathcal L_K(h;y)\). Appending a descent step to one state is not the same as changing the common step in the entire preceding trajectory.
3. **Continuing the small-label theorem to all amplitudes.** Fixed-witness strict success is stable under small label perturbations, but the successful-label set has not been shown closed or exhaustive. Its witnesses can change or escape as the amplitude increases.

No claim about a canonical counterexample for every \(h,K\) follows from these failures. The strongest complete result of this route is the finite-program small-label theorem together with the exact one-step criterion. The decisive unresolved obligation is a model-specific bound or structural argument that forces some constant-step finite iterate into the target ball at arbitrary label amplitude.
