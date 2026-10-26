# Quartic expressivity and the compatible-data route

Normalization: the requested mean squared error is
\(\mathcal L_{\mathrm{MSE}}=m^{-1}\sum_a(f_a-y_a)^2\).
This note computes with \(\mathcal L=\mathcal L_{\mathrm{MSE}}/2\).
Accordingly, a requested MSE threshold \(\mathcal L_{\mathrm{MSE}}\le b\)
means \(\mathcal L\le b/2\) here, and an Euler step size for the requested
MSE is one half the corresponding step size displayed for \(\mathcal L\).
The separate `RAW_EULER_POTENTIAL.md` uses the requested MSE directly.

This is a scoped theoretical audit from the assigned model and data assumptions.
It does not use other studies. All results below are exact algebraic statements,
or explicitly identified initialization limits. General global convergence of
the fully trained dynamics on compatible data remains open here.

## Model and loss convention

For unit inputs \(x_a\in\mathbb R^d\), \(a=1,\ldots,m\), write

\[
h_a^{(1)}=(Ax_a)^{\odot2},\qquad
z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=(z_a^{(2)})^{\odot2},\qquad
f_a=\frac1n w^\top h_a^{(2)}.
\]

Here \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\),
\(w\in\mathbb R^n\), and powers act coordinatewise. Use half mean squared
loss

\[
\mathcal L=\frac1{2m}\sum_a r_a^2,\qquad r_a=f_a-y_a.
\]

The simultaneous raw Euler update has mobilities \((n,1,n)\):

\[
A^+=A-\eta n\nabla_A\mathcal L,\qquad
W^+=W-\eta\nabla_W\mathcal L,\qquad
w^+=w-\eta n\nabla_w\mathcal L.
\]

The initialization calculations below use independent rows
\(A_i\sim N(0,I_d)\), entries \(W_{ij}\sim N(0,1/n)\), and \(w=0\).
If "MSE" means \(m^{-1}\sum r_a^2\), all losses below double and the
displayed successful step sizes halve. Other Gaussian variance conventions
rescale the initialization kernel; the expressivity statements do not change.

## 1. Exact output space and compatibility

Let \(\mathcal H_4\) be the vector space of real homogeneous quartic
polynomials on \(\mathbb R^d\). Define its evaluation space

\[
S_4=\{(p(x_1),\ldots,p(x_m)):p\in\mathcal H_4\}\subseteq\mathbb R^m.
\]

Every network output belongs to \(\mathcal H_4\), since its first hidden
activations are quadratic, its second preactivations are quadratic, and its
second activations are quartic. Conversely, fourth powers of linear forms
span \(\mathcal H_4\). One explicit identity proving the spanning claim is

\[
\ell_1(x)\ell_2(x)\ell_3(x)\ell_4(x)
=\frac1{2^4\,4!}
\sum_{\epsilon\in\{-1,1\}^4}
\left(\prod_{j=1}^4\epsilon_j\right)
\left(\sum_{j=1}^4\epsilon_j\ell_j(x)\right)^4.
\]

On expansion, summation over signs kills every monomial except the one with
each \(\ell_j\) occurring once, whose coefficient is \(2^4 4!\).
Taking the \(\ell_j\) to be coordinate functions covers all quartic monomials.

Thus every homogeneous quartic is realizable once
\(n\ge\dim\mathcal H_4=\binom{d+3}{4}\): choose a basis of fourth powers,
put the corresponding linear forms into rows of \(A\), take \(W=I\), and
put \(n\) times the desired coefficients into \(w\). Zero padding permits
larger widths.

For the fixed dataset an even sharper statement holds. Define

\[
(G_4)_{ab}=\langle x_a,x_b\rangle^4,
\qquad r=\operatorname{rank}G_4.
\]

The matrix \(G_4\) is the Gram matrix of the symmetric fourth-order tensors
\(x_a^{\otimes4}\), so \(\operatorname{range}G_4=S_4\). A basis of \(r\)
fourth-power evaluation vectors yields every vector in \(S_4\) at every
width \(n\ge r\), by the same diagonal-\(W\) construction.

Consequently arbitrary labels on these inputs are representable if and only
if \(G_4\) is positive definite. For specified labels, the exact condition is
\(y\in S_4\), equivalently

\[
\sum_a c_a x_a^{\otimes4}=0
\quad\Longrightarrow\quad
\sum_a c_a y_a=0.
\]

This compatibility condition is weaker than full rank of \(G_4\).

There is also an exact dynamical reduction. Write
\(y=y_\parallel+y_\perp\), with \(y_\parallel\in S_4\) and
\(y_\perp\perp S_4\). Every parameter derivative of the output is another
quartic evaluation vector. Therefore

\[
\mathcal L
=\frac1{2m}\|f-y_\parallel\|^2
 +\frac1{2m}\|y_\perp\|^2,
\qquad
\nabla_\theta\mathcal L(y)
=\nabla_\theta\mathcal L(y_\parallel)
\]

for every parameter state \(\theta=(A,W,w)\). Full gradient flow and raw
Euler updates with labels \(y\) are exactly those with labels
\(y_\parallel\). The orthogonal component only adds irreducible loss.

## 2. A separated, equal-magnitude sign example

Take \(d=2\), \(m=6\), and index samples by \(j=0,\ldots,5\):

\[
x_j=(\cos(j\pi/6),\sin(j\pi/6)),\qquad
y_j=c(-1)^j,\qquad c>0.
\]

For distinct samples,
\(|\langle x_j,x_k\rangle|\le\sqrt3/2\), so the requested separation
holds with \(\delta=1-\sqrt3/2>0\).
The restriction of a homogeneous quartic to the unit circle belongs to

\[
\operatorname{span}\{1,\cos(2\theta),\sin(2\theta),
\cos(4\theta),\sin(4\theta)\}.
\]

Indeed these are exactly the frequencies arising in a product of four
linear combinations of \(e^{i\theta}\) and \(e^{-i\theta}\). At
\(\theta_j=j\pi/6\), the alternating vector is orthogonal to all five
features: for \(k=0,\pm1,\pm2\),

\[
\sum_{j=0}^5(-1)^j e^{ikj\pi/3}
=\sum_{j=0}^5 e^{i(3+k)j\pi/3}=0.
\]

The last sum is a geometric series with ratio a nontrivial sixth root of
unity. Hence \(y\perp S_4\), and every network at every width satisfies

\[
\mathcal L
=\frac1{12}\sum_j f_j^2+\frac{c^2}{2}
\ge\frac{c^2}{2}.
\]

Choosing \(c=2\) makes the minimum half-MSE equal to \(2>1/2\).
With \(c=1\), the milestone \(\mathcal L\le1/2\) already holds at zero
output, but every target \(\varepsilon<1/2\) remains impossible.

At zero head this example is stationary for every initialization and every
width: the hidden-layer gradients vanish because \(w=0\), and every head
feature is a quartic evaluation vector orthogonal to \(y\). This is an
expressivity incompatibility, not a nontrivial failure to optimize compatible
data. It disproves a universal arbitrary-label claim based only on pairwise
separation, but does not resolve the intended compatible-data training problem.

## 3. The initialization kernel has exactly the correct range

Let \(H^{(2)}\in\mathbb R^{n\times m}\) have columns
\(h_a^{(2)}\). At zero head, both hidden-layer contributions to the mobility
weighted tangent kernel vanish, leaving

\[
K_{n,0}=\frac1n H^{(2)\top}H^{(2)}.
\]

Put \(\rho_{ab}=\langle x_a,x_b\rangle\). The first-layer empirical
second moment converges to

\[
C_{ab}=\mathbb E[(A_i x_a)^2(A_i x_b)^2]=1+2\rho_{ab}^2.
\]

Conditioned on \(A\), second-layer preactivation rows are independent
centered Gaussian vectors with covariance
\(C_n=n^{-1}H^{(1)\top}H^{(1)}\). Since \(C_n\to C\), conditional
Gaussian fourth moments and the law of large numbers give entrywise, and
therefore operator-norm, convergence in probability

\[
K_{n,0}\longrightarrow K_0,
\qquad
(K_0)_{ab}=C_{aa}C_{bb}+2C_{ab}^2
=11+8\rho_{ab}^2+8\rho_{ab}^4.
\]

The convergence requires no interchange with training time: it concerns
initialization only. Conditional variances of the empirical fourth moments
are \(O(n^{-1})\) with bounded expected coefficients, which justifies the
conditional law of large numbers for this triangular construction.

For \(c\in\mathbb R^m\),

\[
c^\top K_0c
=11\left(\sum_a c_a\right)^2
 +8\left\|\sum_a c_a x_a^{\otimes2}\right\|_F^2
 +8\left\|\sum_a c_a x_a^{\otimes4}\right\|_F^2.
\]

If the fourth-order tensor sum vanishes, contracting two indices gives
\(\sum_a c_a x_a^{\otimes2}=0\), since \(\|x_a\|=1\); contracting
again gives \(\sum_a c_a=0\). The converse follows from the nonnegative
last term above. Thus

\[
\ker K_0=\ker G_4,
\qquad \operatorname{range}K_0=S_4,
\qquad K_0\succeq8G_4.
\]

In particular, \(K_0\) is strictly positive on \(S_4\), even when it is
singular on all of \(\mathbb R^m\). A compatible-data proof should seek
coercivity on this fixed subspace; requiring positivity on every sample
direction unnecessarily excludes compatible rank-deficient data.

The pairwise separation assumption gives a sufficient quantitative condition
when it is strong enough. Writing \(s=1-\delta\), the estimate
\(\sum_{a\ne b}|c_a c_b|\le(m-1)\|c\|^2\) gives

\[
G_4\succeq[1-(m-1)s^4]I.
\]

Hence \((m-1)(1-\delta)^4<1\) guarantees full rank and an explicit
initialization lower bound. Pairwise separation without this additional
restriction does not guarantee full rank.

There is also an exact finite-width rank statement. If \(n\ge r\), then
\(\operatorname{range}K_{n,0}=S_4\) almost surely. To prove it, define
\(S_2\) as the evaluation space of homogeneous quadratics and let
\(r_2=\dim S_2\). Unit norms imply \(S_2\subseteq S_4\), because
\(q(x_a)=q(x_a)\|x_a\|^2\), so \(r_2\le r\). Squares of linear forms
span all quadratics; consequently the first \(r_2\) generic Gaussian
rows of \(A\) yield a spanning set of \(S_2\) almost surely. More
explicitly, some \(r_2\)-row minor is a nonzero polynomial in these rows,
and a nonzero polynomial has zero set of Gaussian measure zero.

Conditional on that full span, each second-layer preactivation row has a
nondegenerate Gaussian distribution on \(S_2\). The vectors
\(u^{\odot2}\), \(u\in S_2\), span \(S_4\): products of quadratics
span quartics, and
\(u\odot v=[(u+v)^{\odot2}-(u-v)^{\odot2}]/4\).
Another nonzero-minor polynomial argument gives rank \(r\) for \(n\ge r\)
independent second-layer activation rows. This proves the claim.

## 4. A genuine full-Euler positive result on compatible data

At initialization, all hidden-layer gradients are zero. Thus the first raw
Euler step changes only the head, and exactly

\[
w_1=\frac\eta m H^{(2)}y,
\qquad
f_1=\frac\eta m K_{n,0}y.
\]

This is the first step of fully trained Euler dynamics, not a replacement
optimizer. Therefore, in the population width limit,

\[
f_1=\frac\eta m K_0y.
\]

Whenever \(y\) belongs to an eigenspace of \(K_0\) with eigenvalue
\(\lambda>0\), choosing \(\eta=m/\lambda\) gives \(f_1=y\), hence
zero loss after one step. For any fixed \(\varepsilon>0\), finite-width
one-step loss tends to zero in probability. This proves arbitrary accuracy
in the requested width-first order for this explicit class. It does not
claim stability under a different preassigned step size.

For example, for \(m\) orthonormal inputs,

\[
K_0=16I+11\mathbf1\mathbf1^\top.
\]

Every label vector with \(\sum_a y_a=0\) fits after one step with
\(\eta=m/16\). In particular, any even \(m\), any balanced assignment
of labels \(\pm c\), and any fixed \(c>0\) satisfy this conclusion.
Constant labels fit with \(\eta=m/(16+11m)\).

More generally, if all off-diagonal absolute inner products have the same
value \(s<1\), put

\[
k=11+8s^2+8s^4,\qquad
\lambda=27-k=8(1-s^2)(2+s^2)>0.
\]

Then \(K_0=\lambda I+k\mathbf1\mathbf1^\top\), and every zero-sum
label vector fits after one step with \(\eta=m/\lambda\). Constant
labels use \(\eta=m/(\lambda+mk)\). These datasets include regular
simplex vertices as well as orthogonal inputs.

## 5. What the lifted-input route still has to prove

At an arbitrary state define the full mobility weighted kernel by

\[
K_{ab}
=n\langle\nabla_A f_a,\nabla_A f_b\rangle_F
 +\langle\nabla_W f_a,\nabla_W f_b\rangle_F
 +n\langle\nabla_w f_a,\nabla_w f_b\rangle.
\]

For gradient flow, the exact residual equation is
\(\dot r=-Kr/m\). On compatible data \(r\in S_4\) for all times.
A uniform bound \(K|_{S_4}\succeq\kappa I\), \(\kappa>0\), would give
\(\dot{\mathcal L}\le-2\kappa\mathcal L/m\). Initialization provides
this bound at time zero, but does not preserve it automatically. Full Euler
training additionally needs control of the nonlinear output remainder in
each simultaneous parameter step; the first step above avoids that remainder
only because the hidden weights do not move at zero head.

The remaining substantive target is therefore compatible labels
\(y\in S_4\), with persistence of coercivity on \(S_4\) or a different
global descent argument for the actual fully trained raw Euler trajectory.
Frozen-feature convergence, initialization positivity, and incompatibility
examples do not establish or refute that target.
