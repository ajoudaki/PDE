# Tensor factorization route: exact identities and a small-label theorem

Status: partial proof, not a proof of the arbitrary-label target. This independent
route used only the supervisor's prompt as scientific input and the required
research/proof/notation instructions. It did not read another route, study,
book passage, or external scientific source, and ran no experiments. The
finite-step tensor-program population law is assumed as authorized. No
population-flow limit or frozen-layer training algorithm is used below.

The strongest result here is that for each admissible input geometry, one fixed
positive step and one finite number of steps halve the loss for every sufficiently
small label vector. The actual first-layer and middle-layer updates are retained.
The same argument does not prove the requested statement for arbitrary labels.

## Setup and exact updates

Let the three inputs be unit vectors \(x_a\in\mathbb R^3\), with no pair parallel
or antiparallel. The rows of \(A\in\mathbb R^{n\times3}\) are \(a_j^\top\),
\(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). At each Euler step set
\[
 z_a=Ax_a,\qquad u_a=\frac{z_a^{\odot2}}{\sqrt3},\qquad
 v_a=Wu_a,\qquad
 f_a=\frac{w^\top v_a^{\odot2}}{\sqrt3\,n},\qquad
 r_a=f_a-y_a,\qquad \mathcal L=\frac13\sum_a r_a^2.
\]
The square and products with \(\odot\) are componentwise. Simultaneous Euler
with mobilities \((n,1,n)\) gives
\[
\begin{aligned}
 \Delta w&=-\frac{2h}{3\sqrt3}\sum_a r_a v_a^{\odot2},\\
 \Delta W&=-\frac{4h}{3\sqrt3\,n}
             \sum_a r_a(w\odot v_a)u_a^\top,\\
 \Delta A&=-\frac{8h}{9}\sum_a r_a
       \bigl[W^\top(w\odot v_a)\odot z_a\bigr]x_a^\top.
\end{aligned}                                                    \tag{1}
\]
All right sides use the old state. Initially \(A_{0,ji}\) are independent
standard Gaussians, \(W_{0,ij}\) are independent \(N(0,1/n)\), independently of
\(A_0\), and \(w_0=0\).

## The exact tensor factorization does not close the optimizer

For symmetric matrices use the Frobenius inner product. Define
\[
 X_a=x_ax_a^\top,\qquad U_j=\frac{a_ja_j^\top}{\sqrt3},\qquad
 B_i=\sum_j W_{ij}U_j.
\]
Then \(u_{ja}=\langle U_j,X_a\rangle_F\),
\(v_{ia}=\langle B_i,X_a\rangle_F\), and exactly
\[
 f_a=\frac1{\sqrt3\,n}\sum_iw_i\langle B_i,X_a\rangle_F^2.       \tag{2}
\]
Thus the output is a quartic polynomial in the input, represented by a signed
quadratic factorization on the six-dimensional space of symmetric matrices.

Define two linear operators on that space by
\[
 \mathcal M_A C=\frac1n\sum_j\langle U_j,C\rangle_F U_j,
 \qquad
 \mathcal Q_r C=\sum_a r_a\langle C,X_a\rangle_F X_a.
\]
The readout update and the contribution to \(B_i\) from updating \(W\) alone
are exactly
\[
 \Delta w_i=-\frac{2h}{3\sqrt3}\langle B_i,\mathcal Q_rB_i\rangle_F,
 \qquad
 \sum_j\Delta W_{ij}U_j
     =-\frac{4h}{3\sqrt3}w_i\mathcal M_A\mathcal Q_rB_i.          \tag{3}
\]
However, if \(\Delta a_j\) is the transpose of row \(j\) of \(\Delta A\),
the actual first-layer update gives
\[
 \Delta U_j=\frac{a_j\Delta a_j^\top+\Delta a_j a_j^\top
                          +\Delta a_j\Delta a_j^\top}{\sqrt3},
\]
and the full update is
\[
 B_i^+=B_i+\sum_j\Delta W_{ij}U_j
             +\sum_j W_{ij}\Delta U_j
             +\sum_j\Delta W_{ij}\Delta U_j.                  \tag{4}
\]
Equation (4), including its mixed increment, is necessary for simultaneous
Euler. It is not the update of a fixed-metric signed matrix factorization.

There is a direct algebraic reason that the factors \((B_i,w_i)\) alone do not
determine the optimizer. For any \(c>0\), the transformation
\(A\mapsto cA\), \(W\mapsto c^{-2}W\) preserves every \(B_i\), \(w_i\),
output, and residual, but sends \(\mathcal M_A\) to \(c^4\mathcal M_A\).
In the coefficient of \(h\) in the induced \(B_i\) update, the contribution
from \(W\) therefore scales by \(c^4\). From (1), \(\Delta a_j/h\) scales by
\(c^{-1}\), so the coefficient contributed by the first layer scales by
\(c^{-2}\). These factors are different. This is an obstruction to a closure
based only on the output factorization, not a counterexample involving the
prescribed random initialization.

## A reachable obstruction to exact homogeneous balance

Write \(g_A=\nabla_A\mathcal L\), \(g_W=\nabla_W\mathcal L\), and
\(g_w=\nabla_w\mathcal L\) at the old state. Homogeneity of degrees four,
two, and one in \(A,W,w\), respectively, gives
\[
 \langle A,g_A\rangle_F=\frac83r^\top f,\qquad
 \langle W,g_W\rangle_F=\frac43r^\top f,\qquad
 \langle w,g_w\rangle=\frac23r^\top f.
\]
Expanding the squared norms in the actual Euler update yields
\[
\begin{aligned}
 \left(\frac{\|A^+\|_F^2}{n}-4\frac{\|w^+\|^2}{n}\right)
 -\left(\frac{\|A\|_F^2}{n}-4\frac{\|w\|^2}{n}\right)
 &=h^2n\bigl(\|g_A\|_F^2-4\|g_w\|^2\bigr),\\
 \left(\|W^+\|_F^2-2\frac{\|w^+\|^2}{n}\right)
 -\left(\|W\|_F^2-2\frac{\|w\|^2}{n}\right)
 &=h^2\bigl(\|g_W\|_F^2-2n\|g_w\|^2\bigr).
\end{aligned}                                                   \tag{5}
\]
The defects have no prescribed sign. At the actual initialization,
\(g_A=g_W=0\). Whenever the initial readout gradient is nonzero, both
differences in (5) are strictly negative after the first step. Thus the
continuous-time balance identities already fail on the first reachable Euler
state, for every positive step. A proof using conservation or monotonic
increase of these balances is invalid. This does not preclude an estimate
that controls their accumulated defects.

## Exact initial response

Put \(\rho_{ab}=x_a^\top x_b\). The limiting first-layer feature covariance
and the initial readout response matrix are
\[
 Q_{ab}=\frac{1+2\rho_{ab}^2}{3},\qquad
 H_{ab}=\frac29\bigl(1+2Q_{ab}^2\bigr).                       \tag{6}
\]
To verify (6), a standard Gaussian vector \(g\in\mathbb R^3\) satisfies
\(\mathbb E[(g^\top x_a)^2(g^\top x_b)^2]=1+2\rho_{ab}^2\).
This follows by writing two correlated standard Gaussians as
\(G\) and \(\rho G+\sqrt{1-\rho^2}G'\), expanding, and using
\(\mathbb EG^4=3\) and \(\mathbb EG^2=1\).
Conditional on the first layer, the initial second-layer rows are Gaussian;
their limiting sample covariance is \(Q\). Hence for \(Z\sim N(0,Q)\),
\(\mathbb E[Z_a^2Z_b^2]=1+2Q_{ab}^2\). Substitution into the readout update
in (1) gives the factor \(2/9\).

Both matrices in (6) are positive definite. First the three matrices \(X_a\)
are linearly independent. In a proposed relation \(\sum_a c_aX_a=0\), choose
\(u\perp x_1\) with \(u^\top x_3\ne0\), and \(v\perp x_2\) with
\(v^\top x_3\ne0\). Such vectors exist by the no-parallel-pair assumption.
Multiplication by \(u^\top\) and \(v\) gives \(c_3=0\); permutation gives
the other coefficients. Consequently, for nonzero \(c\), the polynomial
\(\sum_a c_a(g^\top x_a)^2\) is nonzero. Its squared expectation under a
Gaussian with full support is positive, proving \(Q\succ0\). This gives full
support to \(Z\), and
\[
 c^\top Hc=\frac29\mathbb E\left[\left(\sum_a c_aZ_a^2\right)^2\right]>0
\]
because a nonzero diagonal quadratic polynomial is nonzero on an open set.

At the first step the hidden layers remain at initialization because \(w_0=0\),
as dictated by the full optimizer. Thus the exact population output is
\[
 f_1=hHy.                                                       \tag{7}
\]
For \(y\ne0\), the best positive one-step choice is
\[
 h_* = \frac{y^\top Hy}{y^\top H^2y},\qquad
 \frac{\mathcal L_1(h_*)}{\mathcal L_0}
 =1-\frac{(y^\top Hy)^2}{\|y\|^2y^\top H^2y}.                 \tag{8}
\]
Therefore one step halves loss exactly when the fraction in (8) is at least
\(1/2\). In particular, any label vector lying in an eigenspace of \(H\)
is fitted exactly in one step, with arbitrary label amplitude. This condition
does not hold for every label direction when \(H\) is sufficiently ill
conditioned.

## Theorem: uniform finite-step success for sufficiently small labels

For each fixed admissible triple of inputs there exist \(h>0\), an integer
\(K<\infty\), and \(\delta>0\), all independent of width, such that the
population output of the actual simultaneous Euler dynamics satisfies
\[
 \|f_K(y)-y\|\le\frac12\|y\|\qquad (\|y\|\le\delta).
                                                                    \tag{9}
\]
In particular, \(\mathcal L_K\le\mathcal L_0/4\), which is stronger than
the requested halving on this label range. We may take \(\delta\le1\), so
the bound also implies \(\mathcal L_K\le\min(1/2,\mathcal L_0/2)\).

Proof. Fix any finite \(K\) and step \(h\). At finite width every parameter
and output after \(K\) steps is a polynomial in \(y\): (1) consists only of
polynomial operations. Its degree is bounded by a finite number depending on
\(K\), not on width. The assumed finite-step population law consequently
produces a polynomial \(f_K(y)\) with deterministic coefficients. For
completeness, this assertion does not exchange differentiation and a width
limit: evaluate the finite-width output at a fixed finite unisolvent set for
the degree bound. The population law gives simultaneous convergence at those
finitely many labels, and invert the fixed evaluation matrix to obtain
coefficientwise convergence. The limiting polynomial agrees with the
population law at every label.

Under \(y\mapsto-y\), induction in (1) sends \(w_k\mapsto-w_k\),
\(r_k\mapsto-r_k\), and leaves \(A_k,W_k\) unchanged. Therefore \(f_K\)
is odd. At \(y=0\), the readout remains zero and the hidden layers remain at
initialization. Since their updates contain the product of a residual and a
readout, their linear coefficients in \(y\) vanish. The linear coefficient
of the readout consequently evolves with the exact initial response \(H\).
Equivalently, coefficientwise linearization gives
\[
 f_{k+1}^{[1]}=f_k^{[1]}-hH(f_k^{[1]}-y),\qquad f_0^{[1]}=0,
\]
where the superscript denotes the homogeneous linear coefficient, not an
alternate trained model. Hence
\[
 f_K(y)=\bigl[I-(I-hH)^K\bigr]y+R_K(y),                         \tag{10}
\]
and every monomial of the polynomial \(R_K\) has degree at least three.

Choose \(h=1/\lambda_{\max}(H)\). Positive definiteness gives
\(\|I-hH\|=1-\lambda_{\min}(H)/\lambda_{\max}(H)<1\). Choose a finite
\(K\) such that \(\|(I-hH)^K\|\le1/4\). If
\(R_K(y)=\sum_{|\alpha|\ge3}c_\alpha y^\alpha\), define
\(C=\sum_{|\alpha|\ge3}\|c_\alpha\|<\infty\). For \(\|y\|\le1\),
\(\|R_K(y)\|\le C\|y\|^3\). Choose
\(\delta=\min\{1,(4C)^{-1/2}\}\) if \(C>0\), and \(\delta=1\) if
\(C=0\). Equation (10) then gives
\[
 \|f_K(y)-y\|
 \le\frac14\|y\|+C\|y\|^3\le\frac12\|y\|,
\]
proving (9). The hidden-layer corrections are in \(R_K\); they have not been
deleted from the dynamics. There is no time-step limit in this argument.

## Remaining obstruction and claim scope

The fixed finite-step polynomial estimate proves a neighborhood statement,
not a uniform estimate at arbitrary amplitude. The constant \(C\) can grow
with the number of steps, and (10) provides no sign or coercivity control of
its nonlinear terms. Increasing \(K\) to improve the linear response does not
bound those terms at a specified non-small label vector. Neither the quartic
output representation nor the Euler balance identities resolve this issue.

The full arbitrary-label existence claim therefore remains open in this
route. The exact tensor identities, the first-step reachable balance defect,
the one-step criterion, and the small-label theorem are retained as partial
results. No Gaussian-tail divergence theorem for this actual network is
claimed: tail instability was considered as a possible obstacle, but was not
proved here. No conditional kernel-gap premise is being presented as a
solution to the full target.
