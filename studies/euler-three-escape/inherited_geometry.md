# Inherited lower-row errors on the scale-one triplet

For the three inputs \(x_1=(1,0)^\top, x_2=(0,1)^\top,
x_3=(\alpha,\beta)^\top\), put \(\alpha=3/5\), \(\beta=4/5\),
\(\phi=\tanh\), and \(g=\phi'\). View a lower row as a column
\(a\in\mathbb R^2\). In the [population equations](overlap_limit.md) its
physical velocity is the gradient of

\[
 P_p(a)=\sum_{i=1}^3p_i\phi(x_i^\top a),\qquad
 p_i=\tfrac23 r_i c_i,
\]

where the residuals \(r_i\) are deterministic and the reverse fields
\(c_i\) are lower-row random variables. The following results concern
the map from the coefficient histories and inherited lower state to
the later features. They identify a sharp limitation of estimates
using only RMS bounds on those coefficients. Whether the gradients of
the full network realize the worst case is open.

## All stationary points for fixed coefficients

For every nonzero \(p\), a finite stationary point requires
\(p_1,p_2\) both to have the opposite sign to \(p_3\). In that case
there are precisely two antipodal stationary points, both strict
saddles, except when \((p_1,p_2)=-p_3(\alpha,\beta)\). In the
exceptional case the origin is the unique stationary point and is a
degenerate saddle. In particular a frozen row potential has no finite
local maximum or minimum for any nonzero coefficients.

Indeed write \(t_i=\tanh(x_i^\top a)\) and \(g_i=1-t_i^2\).
Stationarity is equivalent to \(p_1g_1=-\alpha p_3g_3\) and
\(p_2g_2=-\beta p_3g_3\). Consider the two log ratios

\[
 Q(a)=\big(\log(g_3/g_1),\log(g_3/g_2)\big).
\]

Their Jacobian has determinant \(4D(a)\), where

\[
 D(a)=t_1t_2-t_3(\alpha t_2+\beta t_1).
\]

We have \(D(a)<0\) away from the origin. For \(a_1,a_2>0\),
convexity and monotone decrease of \(\coth\) on the positive half-line
give

\[
 \alpha\coth a_1+\beta\coth a_2
 \ge (\alpha+\beta)\coth\!\left(\frac{\alpha a_1+\beta a_2}{\alpha+\beta}\right)
 >\coth(\alpha a_1+\beta a_2).
\]

Multiplying by \(t_1t_2t_3>0\) proves the sign there, and
\(D(-a)=D(a)\). For \(a_1>0>a_2\) put \(u=t_1>0\), \(v=-t_2>0\).
Then \(D/(uv)=-1+t_3(\alpha/u-\beta/v)\).
If \(t_3\ge0\), its product with the bracket is at most
\(\alpha t_3/u<1\) since \(0\le x_3^\top a<a_1\).
If \(t_3<0\), the product is at most \(\beta|t_3|/v<1\) since
\(a_2<x_3^\top a<0\). The remaining opposite-sign quadrant follows
by reflection. On either open axis the formula for \(D\) gives a
strictly negative product directly.

The map \(Q\) is proper. Indeed
\(\log g(z)=-2|z|+O(1)\) uniformly in \(z\). If \(Q(a)\) were bounded
along a sequence with \(|a|\to\infty\), a subsequential unit direction
\(v\) would satisfy \(|v_1|=|v_2|=|\alpha v_1+\beta v_2|\), which is
impossible since \(\alpha+\beta=7/5\) and
\(|\alpha-\beta|=1/5\). The same absolute-value equalities show
\(Q^{-1}(0)=\{0\}\), using strict decrease of \(g\) in \(|z|\).
Over each nonzero value the number of preimages is locally constant.
In fact they are isolated by the inverse function theorem and finite
by properness. Disjoint inverse neighborhoods account for all nearby
preimages, since any others would have a subsequence converging to
another preimage of the original value. This argument covers values
with empty preimage as well. The punctured target plane is connected.
Evaluate the count at \((0,v)\) for one \(v>0\). The first equation
forces \(a_2=a_1/2\) or \(a_2=-2a_1\). Only the second yields positive
second log ratio. There it equals
\(2\log\cosh(2a_1)-2\log\cosh(a_1)\), strictly increasing from zero
to infinity for \(a_1>0\) and even. Thus the count is two, and the
two preimages are antipodal since \(Q\) is even.

At a stationary point the Hessian is

\[
 \nabla^2 P_p(a)=2p_3g_3\left[
  \operatorname{diag}(\alpha t_1,\beta t_2)-t_3x_3x_3^\top
 \right].
\]

Its determinant is \((2p_3g_3)^2\alpha\beta D(a)\). At the exceptional
origin the potential along the first axis is
\(p_3[\phi(\alpha a_1)-\alpha\phi(a_1)]\), whose leading term is
\(p_3\alpha(1-\alpha^2)a_1^3/3\). This proves the classification.

## A sharp transfer bound for bounded lower observations

On a fixed interval \([0,T]\), compare two lower trajectories with
coefficients \(p,\bar p\) on the same probability space. Both can be
continuous flows or simultaneous Euler steps on the same mesh. Let
\(\varepsilon\) bound the initial RMS parameter error plus
\(\int_0^T\sum_i\|p_i-\bar p_i\|_2\,dt\), with the corresponding
left sum for Euler. Suppose
\(\|\int_0^T\sum_i|\bar p_i|\,dt\|_2\le M\).
For every lower row multiplier \(|q|\le 1\), every input \(i\), every
\(R>0\) and all times (all nodes for Euler),

\[
 \left|\mathbb E\big[q\{\phi(x_i^\top a)-\phi(x_i^\top\bar a)\}\big]\right|
 \le e^R\varepsilon+2M^2/R^2 .                                      \tag{1}
\]

To see this, split the row space according to whether
\(\int_0^T\sum_i|\bar p_i|\,dt\le R\).
On that event \(|g'|\le1\), \(g\le1\) and the unit input lengths give
the rowwise Grönwall estimate \(e^R\) times the initial error plus
the integrated absolute coefficient error, with the factor applying
to the whole sum. In Euler the product of the factors
\(1+h\sum_i|\bar p_i|\) has the same bound. Take expectations and use
Cauchy–Schwarz. On the other event the feature difference has
magnitude at most two and the probability is at most \(M^2/R^2\).
Taking \(R=\frac12\log(1/\varepsilon)\) for small \(\varepsilon>0\)
gives \(O_M(\log(1/\varepsilon)^{-2})\) over the whole interval.

Even for time-independent coefficients with uniformly bounded RMS,
this logarithmic order is attained by a lower snapshot pairing.
More precisely, for any sufficiently large \(R\) there is a pair of
solutions on \([0,1]\) with identical coefficients, an unperturbed
standard Gaussian lower row \(\bar a(0)\), initial RMS difference
\(c e^{-R}/R\), and

\[
 \mathbb E\!\left[\phi(\bar a_1(0))
           \{\phi(a_1(1))-\phi(\bar a_1(1))\}\right]\ge c'/R^2         \tag{2}
\]

for fixed positive \(c,c'\). Each coefficient is fixed on a given
row for the entire evolution. Its RMS is bounded independently of
\(R\).

Here is the construction. For any \(b\) near \((1,0)\) choose the
coefficient vector \(p(b)=(-\alpha g_3/g_1,-\beta g_3/g_2,1)\), with
the gates evaluated at \(b\). The row \(b\) is a stationary saddle.
At \((1,0)\) its Hessian has nonzero off-diagonal entry, so its positive
unit eigenvector has a nonzero first component. Choose its sign to
make that component positive. On a small closed ball \(K\) of positive
Gaussian probability about \((1,0)\), the same choice gives a continuous
positive unit eigenvector \(u(b)\), with first component bounded below
by a positive constant. The two Hessian eigenvalues are uniformly
bounded away from zero with opposite signs.

Write a displacement from \(b\) in this eigenbasis as
\(z=s u(b)+v u_-(b)\), with \(u_-\) a perpendicular unit vector. For
the unscaled velocity \(\nabla P_{p(b)}(b+z)\), Taylor's formula yields
\(\dot s=\lambda_+(b)s+O(|z|^2)\) and
\(\dot v=\lambda_-(b)v+O(|z|^2)\), uniformly on \(K\).
Choose \(\kappa>0\) so small that in the cone \(|v|\le\kappa s\) the
first component of \(z\) is at least a fixed positive multiple of \(s\).
For some fixed small \(d>0\) the cone remains invariant until \(s=d\).
Indeed at \(v=\pm\kappa s\), the outward velocity
\(\pm\dot v-\kappa\dot s\) is at most
\(-\kappa(\lambda_+-\lambda_-)s+C s^2<0\) for \(0<s\le d\).
In that cone \(m s\le\dot s\le M_1 s\) for fixed \(0<m<M_1\).
The row starting with displacement \(d e^{-R}u(b)\) therefore reaches
\(s=d\) at a time \(\tau_R(b)\in[R/M_1,R/m]\). This hitting time
depends continuously on \(b\) by continuous dependence of the smooth
ODE and transverse crossing.

Sample \(b\) from the standard planar Gaussian. Choose a measurable
subset of \(K\) of Gaussian probability \(\mathbb P(b\in K)/R^2\)
by taking a threshold in its first coordinate. On this subset
give both trajectories the same fixed coefficients
\(\tau_R(b)p(b)\) and perturb only the second starting row by
\(d e^{-R}u(b)\). Elsewhere take both starting rows equal to \(b\)
and all coefficients zero. The unperturbed row stays at \(b\).
Rescaling time by \(\tau_R(b)\) moves the perturbed row to the specified
exit at physical time one. There \(a_1-b_1\) is bounded below by a
positive multiple of \(d\). Compactness of the exit region bounds the
derivative of \(\tanh\) below by a positive constant, and
\(\phi(b_1)>0\) is bounded away from zero on \(K\).
This proves (2). The entry RMS error is
\(d\sqrt{\mathbb P(b\in K)}\,e^{-R}/R\), and each coefficient has
bounded RMS since it is \(O(R)\) on a set of probability at most
\(R^{-2}\).

The same discrepancy is visible in an upper snapshot overlap using
the original initialized Gaussian middle action \(W_0\).
Let \(H=\phi(b_1)\), \(\delta H=\phi(a_1(1))-H\), \(Z=W_0 H\), and
\(\delta Z=W_0\delta H\). Both lower operands are functions of the
initial Gaussian row alone. Their first forward images are therefore
jointly centered Gaussian with covariance given by the lower Gram.
In particular \(\sigma^2=\mathbb E Z^2=\mathbb E H^2>0\).
For the bounded upper snapshot multiplier \(w=\phi(Z)\) we have

\[
 \mathbb E[w\{\phi(Z+\delta Z)-\phi(Z)\}]
 = \frac{\mathbb E[Z\phi(Z)g(Z)]}{\sigma^2}
       \mathbb E[H\,\delta H]+O(\mathbb E|\delta H|^2).
\]

Indeed Gaussian regression gives the linear term after Taylor expansion,
and \(\mathbb E|\delta Z|^2=\mathbb E|\delta H|^2\) controls its
remainder. The scalar prefactor is strictly positive. On the selected
rows \(\delta H\) lies between positive constants times \(d\), with
constants uniform for all sufficiently small \(d\), and it vanishes
elsewhere. Thus the leading term is at least \(c_1d/R^2\) and the
absolute remainder at most \(c_2d^2/R^2\). Fixing a sufficiently small
\(d>0\) yields a positive order-\(R^{-2}\) discrepancy in this upper
overlap, equivalently in a prediction evaluated with the same readout
\(w\) at the two lower states.

The example also applies to arbitrarily fine Euler grids. For each fixed
\(R\) its coefficients have a pointwise bound \(C R\), so the row
velocity and its global Lipschitz constant are bounded by \(C' R\).
Along exact rows the one-step Euler defect is therefore at most
\((C'R)^2h^2/2\). Iterating with multiplier \(1+C'Rh\) gives uniform
row convergence through time one on grids \(h=1/N\). The terminal
lower observations converge by Lipschitz continuity. The initialized
Gaussian forward isometry and the two upper Lipschitz activations give
convergence of the stated upper overlap as well. Thus each strict
lower bound, with its constant halved, persists on all sufficiently
fine grids for that \(R\).

The full training equations impose the additional constraints \(p_i=(2/3)r_i W^*b_i\)
with \(b_i=w g(WH_i)\). The example prescribes coefficients directly.
It bounds what can be inferred from the planar geometry, their RMS,
and their time variation alone. Establishing the fitting window still
requires information about the generated coefficient histories or
about the actual errors passed between intervals.
