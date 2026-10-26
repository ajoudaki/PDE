# Universal fitting direction: exact target and dissipation criterion

The user explicitly redirected the main proof effort toward disproving the
existential failure conjecture. This is a continuation of the same two-sided
question. No universal fitting theorem is claimed here.

## Quantifiers

Fix any admissible activation pair, input triple, and nonzero label vector
from the conjecture. Let `E_n` be its stipulated failure event. The exact
negation of a width-uniform eventual lower bound is

\[
\liminf_{n\to\infty}\mathbb P(E_n)=0.
\]

This must hold for every admissible fixed choice. The stronger, natural
target is that the probability of positive terminal loss tends to zero.
Neither one successful activation pair nor convergence of the numerical
values of terminal losses to zero establishes this target. In particular,
positive terminal losses of size `1/n` would still count as failures.

## Exact residual equation

Let the three inputs be the columns of the matrix \(X\). Write

\[
U=\phi_1(AX),\quad Z=WU,\quad H=\phi_2(Z),\quad
f=H^\top w/n,\quad r=f-y,\quad \mathcal L=\|r\|^2/3.
\]

For sample \(a\), define diagonal matrices

\[
E_a=\operatorname{diag}\phi_1'(Ax_a),\qquad
D_a=\operatorname{diag}\phi_2'(Z_{:,a}),
\]

and vectors \(v_a=E_aW^\top D_aw\). The canonical equations give

\[
\dot r=-\frac23 K r,
\]

where the symmetric positive semidefinite training kernel is the sum of
the contributions of the three trained blocks:

\[
\begin{aligned}
K_{ab}^{w}&=H_{:,a}^\top H_{:,b}/n,\\
K_{ab}^{W}&=(U_{:,a}^\top U_{:,b}/n)
                 (w^\top D_aD_bw/n),\\
K_{ab}^{A}&=(x_a^\top x_b)(v_a^\top v_b/n),\\
K&=K^w+K^W+K^A.
\end{aligned}
\]

These formulas follow by differentiating the output through each weight
block and substituting its stated mobility. Positivity follows directly
from the weighted Jacobian Gram representation; no limiting-width
approximation is used.

If \(r(t)\ne0\), define its directional dissipation rate

\[
\lambda_r(t)=\frac{r(t)^\top K(t)r(t)}{\|r(t)\|^2}\ge0.
\]

Then

\[
\mathcal L(t)=\mathcal L(0)
 \exp\left(-\frac43\int_0^t\lambda_r(s)\,ds\right).
\]

Thus fitting is equivalent to divergence of this integral. Proving
\(\int_0^\infty\lambda_{\min}(K(t))\,dt=\infty\) would suffice,
but is stronger than necessary. The proof search should exploit the
actual residual direction rather than demand a uniform lower bound in
every sample direction.

For completeness, a nonzero residual cannot first reach zero at finite
time: along any finite parameter trajectory the matrix \(K(t)\) is
continuous, and the linear residual equation has an invertible fundamental
matrix. Global finite-time existence follows from the exact energy identity
in the metric of the prescribed mobilities; finite dissipation bounds
parameter displacement on each bounded time interval. Consequently the
displayed exponential identity applies at every finite time for nonzero
labels and zero initial readout.

## What finite-time rank supplies

The scoped report `CELL_EMBEDDING.md` develops the initial rank and motion
lemmas, and the analyticity argument for rank outside a discrete set of
finite times. Such rank gives positive directional dissipation at those
times. It does not prove that its time integral diverges. The elementary
scalar equation `r'=-exp(-t)r` illustrates this logical distinction; it is
not asserted to be a network trajectory.

The main remaining proof obligation is therefore a probability estimate
for finite accumulated directional dissipation under the unconditioned
Gaussian initialization. It must allow unbounded parameter trajectories
and positive floors shrinking with width. No assumption of boundedness,
convergence of all parameters, or uniform approximation over infinite
time has been inserted.

## External results screened for applicability

The main theorem and convergence corollary of Chen, Yang, Zhao and Gu,
*Global Convergence and Rich Feature Learning in L-Layer Infinite-Width
Neural Networks under muP Parametrization*, arXiv:2503.09565v2,
were inspected at their primary source:
https://arxiv.org/html/2503.09565v2 . Theorem 4.5 states nondegeneracy
at each finite discrete training time under additional activation and
input hypotheses. Corollary 4.6 assumes a finite time after which weights
stop changing. These stated results do not provide the accumulated-rate
bound above or the finite-width infinite-time conclusion. No external
theorem from that paper is imported here.

The setup and main convergence statements of *On Feature Learning in
Neural Networks with Global Convergence Guarantees*, arXiv:2204.10782,
were also screened at https://arxiv.org/html/2204.10782 . Their fixed
embedding and fixed nonzero readout setup does not coincide with the
present all-block flow and zero readout. No result from it is used as a
proof step.

Theorem 1.1 and the initialization discussion of Cheridito, Jentzen and
Rossmannek, *Gradient descent provably escapes saddle points in the
training of shallow ReLU networks*, were screened at the
[primary preprint](https://arxiv.org/html/2208.02083v2).
Their avoidance conclusion concerns a set of ambient Lebesgue measure
zero; the network application explicitly uses initialization absolutely
continuous with respect to that measure. This does not establish
avoidance on the lower-dimensional zero-readout initialization slice
here. No theorem from that paper is used in the current proof.

Status: exact algebraic reduction; universal all-time probability estimate
open. The external screening concerns the stated hypotheses and conclusions,
not a complete independent audit of those papers.
