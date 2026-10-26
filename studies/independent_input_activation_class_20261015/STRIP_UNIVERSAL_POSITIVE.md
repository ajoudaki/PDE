# Universal strip-analytic activation claim: independent positive route

This is a prompt-only independent theoretical attempt. It uses no scientific
inputs from another study, no external scientific sources, and no numerical
experiments. The general claim remains **open in this attempt**. Analyticity
gives global finite-time existence and almost-everywhere-in-time feature rank,
but neither supplies the necessary infinite-time dissipation. A complete
exponential convergence argument is available for one training example.

## Exact target and dynamics

Fix linearly independent unit inputs, the columns of
\(X\in\mathbb R^{d\times m}\), and arbitrary fixed labels
\(y\in\mathbb R^m\). Both activations are fixed, nonconstant real functions
that extend holomorphically to a common horizontal strip, with bounded first
derivatives there. For width \(n\), the parameter matrices are
\(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\). The forward pass and residual are

\[
P=AX,\qquad U=\phi_1(P),\qquad Z=WU,\qquad H=\phi_2(Z),
\qquad f=\frac1nH^\top w,\qquad r=f-y,
\]

with componentwise activations and loss \(L=\|r\|^2/m\). Initialization is
independent \(A_{ij}(0)\sim N(0,1)\),
\(W_{ij}(0)\sim N(0,1/n)\), and \(w(0)=0\). The exact flow is

\[
\dot A=-n\nabla_A L,\qquad
\dot W=-\nabla_W L,\qquad
\dot w=-n\nabla_w L.
\]

The target is

\[
\mathbb P\left(\lim_{t\to\infty}L_n(t)=0\right)\longrightarrow1
\qquad(n\to\infty)
\]

for every admissible fixed pair, dataset, and label vector, while retaining
realizability and positive definiteness of the initial population feature
Gram. Time tends to infinity at each finite width. No parameter bound,
stationarity of a limiting measure, or interchange of limits is assumed.

For later use define the exact mobility-weighted tangent matrix by

\[
K_{ab}
=n\langle\nabla_Af_a,\nabla_Af_b\rangle_F
+\langle\nabla_Wf_a,\nabla_Wf_b\rangle_F
+n\nabla_wf_a\cdot\nabla_wf_b.
\]

It is positive semidefinite and satisfies

\[
\dot r=-\frac2mKr,\qquad
\dot L=-\frac4{m^2}r^\top Kr,
\qquad K\succeq K_w:=\frac1nH^\top H.
\tag{1}
\]

These are exact finite-width identities, not a closed kernel evolution.

## 1. Global existence requires no parameter-bound assumption

Put
\(\theta=(A/\sqrt n,W,w/\sqrt n)\), with the Euclidean product norm.
The prescribed flow becomes ordinary gradient flow in \(\theta\), so

\[
-\dot L
=\|\dot\theta\|^2
=\frac1n\|\dot A\|_F^2+\|\dot W\|_F^2
 +\frac1n\|\dot w\|^2.
\tag{2}
\]

Consequently, for every interval on which the solution exists,

\[
\int_0^t\|\dot\theta(s)\|^2\,ds\le L(0),
\qquad
\|\theta(t)-\theta(0)\|\le\sqrt{tL(0)}.
\tag{3}
\]

For any finite candidate maximal time, (3) confines the trajectory to a
compact set in a finite-dimensional parameter space. The vector field is
locally Lipschitz because the activations are real analytic. Its norm is
bounded on that compact set, so the trajectory has a limit at the candidate
endpoint and the local existence theorem extends it. Thus the solution
exists for every finite time. Also \(L(t)\downarrow L_\infty\ge0\).

This does not establish a bounded trajectory as \(t\to\infty\): the available
displacement estimate grows like \(\sqrt t\). It also does not imply that
\(L_\infty=0\).

## 2. Full initial feature rank and its exact time consequence

For \(n\ge m\), both \(U(0)\) and \(H(0)\) have full column rank almost
surely. Here is the argument rather than an inference from population rank.

The vector \(A_i(0)X\) in a first-layer row has nonsingular Gaussian
covariance \(X^\top X\), hence has a density positive everywhere on
\(\mathbb R^m\). A nonconstant analytic activation has a point at which its
derivative is nonzero, so its image contains an open interval. The determinant
of the first \(m\) rows after applying \(\phi_1\) is a real analytic
function of the \(m^2\) preactivations. This function is not identically
zero: matrices with entries in any nonempty open interval include invertible
matrices. A nonzero real analytic function has a Lebesgue-null zero set.
For completeness, this last fact follows locally by expanding in one
coordinate, choosing a nonzero analytic coefficient in the remaining
coordinates, and applying induction and Fubini; the one-dimensional zeros
are isolated. Thus the chosen minor of \(U(0)\) is nonzero almost surely.

Conditional on this \(U(0)\), every row of \(W(0)U(0)\) is an independent
Gaussian vector with positive-definite covariance
\(U(0)^\top U(0)/n\). Repeating the same determinant argument for
\(\phi_2\) proves the assertion for \(H(0)\).

The real analytic ODE theorem states that a solution of a real analytic
vector field is locally real analytic in time. Its hypothesis holds here
at every real parameter vector, and global existence provides the whole
interval \([0,\infty)\). Fix any minor of \(H\) that is nonzero initially.
Its determinant is analytic in time and cannot be identically zero.
Its zeros are therefore isolated and finite on each compact time interval.
Hence, almost surely,

\[
\operatorname{rank}H(t)=m
\quad\text{except possibly at a discrete set of finite times.}
\tag{4}
\]

In particular, the loss is strictly decreasing on every nontrivial time
interval on which the residual is nonzero. This does **not** control the
size of the smallest eigenvalue as time tends to infinity.

Equation (1) gives the useful but conditional estimate

\[
L(t)\le L(0)\exp\!\left[
-\frac4m\int_0^t\lambda_{\min}(K_w(s))\,ds\right].
\tag{5}
\]

An everywhere-positive analytic scalar function may have a finite integral
on \([0,\infty)\), so (4) cannot justify divergence of the integral in (5).
More generally, wherever \(r(t)\ne0\), define the actual residual-direction
dissipation by

\[
\kappa(t)=\frac{r(t)^\top K(t)r(t)}{\|r(t)\|^2}.
\]

Then the exact formula is

\[
L(t)=L(0)\exp\!\left[-\frac4m\int_0^t\kappa(s)\,ds\right].
\tag{6}
\]

For nonzero labels, finite-time uniqueness prevents the nonzero residual
from reaching zero at a finite time: along the already-defined trajectory,
it solves a linear ODE with continuous coefficients. Thus (6) applies on
every finite interval. The full conjecture is exactly an assertion that the
integral in (6) is infinite with probability tending to one. Replacing
\(\kappa\) by \(\lambda_{\min}(K_w)\) gives a sufficient stronger target,
not an equivalent requirement.

## 3. A complete one-example exponential theorem

For \(m=1\), the original all-block flow fits the label at an exponential
rate for every initialization with \(H(0)\ne0\). No global parameter bounds
are needed, and the activations need only be smooth enough for global
existence as above.

Write \(h=H\in\mathbb R^n\), let \(f,y,K\) now be scalars, and set

\[
s(t)=\frac{\|w(t)\|^2}{n},\qquad
K_0=\frac{\|h(0)\|^2}{n}>0.
\]

The case \(y=0\) is stationary with zero loss. Otherwise (1) implies that
\(f(t)\) stays strictly between \(0\) and \(y\) for \(t>0\), with their
order reversed when \(y<0\). The readout equation and Cauchy–Schwarz give

\[
\dot f=2(y-f)K,\qquad
\dot s=4f(y-f),\qquad
K\ge\frac{\|h\|^2}{n}\ge\frac{f^2}{s}.
\tag{7}
\]

The denominator \(s\) is positive at positive times because \(f\ne0\).
Differentiate the ratio:

\[
\frac{d}{dt}\frac{s}{f^2}
=\frac{4(y-f)}f
 \left(1-\frac{sK}{f^2}\right)\le0.
\tag{8}
\]

The factor \((y-f)/f\) is positive for either sign of \(y\).
At initialization the hidden-layer velocities vanish because \(w(0)=0\),
while \(\dot w(0)=2yh(0)\). Hence

\[
f(t)=2yK_0t+O(t^2),\qquad
s(t)=4y^2K_0t^2+O(t^3),
\qquad \lim_{t\downarrow0}\frac{f(t)^2}{s(t)}=K_0.
\]

Equations (7)–(8) yield \(K(t)\ge K_0\) for all positive times and therefore

\[
L(t)\le y^2e^{-4K_0t}.
\tag{9}
\]

The analytic Gaussian initialization has \(H(0)\ne0\) almost surely, so
this proves almost-sure success at every width for one training example.
Moreover, the random rate is bounded below by a deterministic positive
constant with exponentially high probability as width grows. To see this,
put

\[
q=\mathbb E[\phi_1(G)^2]>0,\qquad
k=\mathbb E[\phi_2(\sqrt q\,G)^2]>0,
\qquad G\sim N(0,1).
\]

The empirical first-layer second moment concentrates exponentially around
\(q\). Conditional on that moment, the second-layer preactivations are iid
centered Gaussians with that variance. The corresponding empirical squared
features concentrate exponentially around their conditional expectation,
which is continuous in the variance. These concentration assertions follow
directly from Chernoff's argument: bounded derivatives give at most linear
activation growth, so squared activations have an exponential moment in a
neighborhood of zero, uniformly for variances in a compact neighborhood of
\(q\). Consequently there are constants \(c,C>0\), depending on the fixed
activations, such that

\[
\mathbb P(K_0\ge k/2)\ge1-Ce^{-cn}
\]

for sufficiently large \(n\). On this event,
\(L(t)\le y^2e^{-2kt}\) simultaneously for all \(t\ge0\).

The scalar proof does not extend by replacing \(f^2\) with \(\|f\|^2\).
For multiple examples,
\(\dot s=-4f\cdot r/m\), and a nonzero residual may be orthogonal to
the prediction. The next construction realizes exactly that obstruction.

## 4. Analyticity and width do not remove positive-loss local minima

Take two unit inputs \(X=[e_1,e_2]\), labels \(y=(1,0)^\top\), and the
fixed pair

\[
\phi_1(z)=\sin z,\qquad \phi_2(z)=2+\sin z.
\tag{10}
\]

Both functions are entire. On every horizontal strip \(|\operatorname{Im}z|<a\),
their derivatives satisfy \(|\cos z|\le\cosh a\). They are nonlinear and
independent of width and labels.

For any \(n\ge2\), choose \(A\) so the first two rows of \(U=\sin(AX)\)
are \((1,0)\) and \((0,1)\), with remaining rows zero. This is obtained
using rows \((\pi/2,0)\), \((0,\pi/2)\), and zero in \(A\), respectively.
In particular, \(U\) has full column rank. Choose each row of \(W\) to
have first two entries \((\pi/2,-\pi/2)\), with other entries zero. Then
every row of \(Z\) is \((\pi/2,-\pi/2)\), every row of \(H\) is
\((3,1)\), and setting every \(w_i=3/10\) gives

\[
f_*=(9/10,3/10)^\top,\qquad
r_*=(-1/10,3/10)^\top,\qquad L_* =1/20.
\tag{11}
\]

This is a local minimum in **all** parameter blocks. Indeed, an open
neighborhood preserves \(w_i>0\). Every real feature row lies in
\([1,3]^2\), so every prediction in this neighborhood belongs to the cone

\[
\mathcal C=\{v\in\mathbb R^2:
v_1,v_2\ge0,\ v_1\le3v_2,\ v_2\le3v_1\}.
\]

The vector \(f_*\) is the Euclidean projection of \(y\) onto this cone.
For a direct verification, \(r_*\cdot f_*=0\), while
\(r_*\cdot v=(3v_2-v_1)/10\ge0\) for \(v\in\mathcal C\). Thus

\[
\|v-y\|^2-\|f_*-y\|^2
=\|v-f_*\|^2+2r_*\cdot(v-f_*)\ge0.
\]

The gradient also vanishes directly: \(\phi_2'(Z)=0\), so both hidden
gradients vanish, and each readout gradient contains
\((3,1)\cdot r_*=0\). These are nonisolated positive-loss local minima,
not strict saddles.

The pair nevertheless realizes every pair of labels. Keep the same
full-rank \(U\), use two second-layer rows giving feature vectors
\((3,1)\) and \((1,3)\), and set all other readout weights to zero. The
feature matrix on these two rows has determinant \(8\), so its two
readout coefficients can realize any vector in \(\mathbb R^2\), with the
factor \(n\) absorbed into those coefficients.

The initial population feature Gram is also positive definite. Let

\[
q=\mathbb E\sin^2G=\frac{1-e^{-2}}2>0,
\qquad v=\frac{1-e^{-2q}}2>0.
\]

The first-layer population Gram is \(qI_2\). The second-layer Gaussian
coordinates are independent with variance \(q\), so the feature Gram is

\[
\mathbb E[hh^\top]
=4\mathbf1\mathbf1^\top+vI_2\succ0.
\tag{12}
\]

Thus neither realizability, initial population positivity, full rank of
the first hidden layer, nor arbitrary width removes the local-minimum
obstruction. This construction refutes a proposed universal
no-spurious-minima or strict-saddle proof route.

It is **not** a counterexample to the requested high-probability training
claim. No lower bound uniform in width has been established for the
probability that the specified Gaussian initialization with \(w(0)=0\)
enters these basins. The existence of a bad basin, even at every finite
width, cannot replace that probability calculation.

## 5. Exact critical-point restriction and remaining obligation

The top hidden-layer gradient is

\[
\nabla_WL=\frac2{mn}
\bigl[(wr^\top)\odot\phi_2'(Z)\bigr]U^\top.
\tag{13}
\]

If \(U\) has full column rank at a critical point, multiply (13) on the
right by \(U(U^\top U)^{-1}\). This gives

\[
w_i r_a\phi_2'(Z_{ia})=0
\qquad\text{for every }i,a.
\tag{14}
\]

Thus a nonzero residual forces every neuron with a nonzero readout
coefficient to sit at a critical point of the second activation on each
misfit sample. Analyticity makes the real derivative zeros isolated unless
the activation is constant. It does not forbid those zeros, constrain them
to strict saddles, or prevent simultaneous convergence to them. The
construction above satisfies (14) and has \(Hr=0\).

Any successful positive proof must therefore address the probability of
the dynamically reached degeneracy, not only the measure of the degeneracy
set in parameter space. A lower-dimensional set can attract an open set
under gradient flow. In addition, the initialization is supported on the
submanifold \(w=0\), so a statement about Lebesgue-almost-everywhere full
parameter initialization would itself need a separate applicability
argument.

The precise unresolved obligation is to establish, for every admissible
fixed pair and fixed problem,

\[
\mathbb P\left(
\int_0^\infty
\frac{r_n(t)^\top K_n(t)r_n(t)}{\|r_n(t)\|^2}\,dt
=\infty\right)\longrightarrow1,
\tag{15}
\]

or an equivalent exclusion of positive-loss bounded attractors and
positive-loss escape at infinity under the prescribed initialization.
Exponential loss decay would additionally require a suitable linear lower
bound on the accumulated integral. Initial Gram concentration alone only
controls its initial portion.

The valid conclusions are global existence, initial full rank and its
finite-time analytic consequence, and the complete scalar exponential
theorem. For multiple samples, the positive proof is not closed. The
positive-loss local minima invalidate a broad geometry-only argument,
while leaving the required width-dependent basin probability open.

## 6. Continuation: a uniform small-label theorem and the support gap

The same argument gives a genuine all-time theorem for every admissible
activation pair when the label norm is sufficiently small. This is a
restriction of the requested arbitrary-label assertion, not its proof.

There are constants \(\lambda,u,b,h>0\), depending on the fixed activations
and dataset, such that with probability at least \(1-Ce^{-cn}\),

\[
K_w(0)\succeq\lambda I_m,\qquad
\frac{\|U(0)\|_F}{\sqrt n}\le u,\qquad
\|W(0)\|_{\mathrm{op}}\le b,\qquad
\frac{\|H(0)\|_F}{\sqrt n}\le h.
\tag{16}
\]

Here positive definiteness of the population feature Gram is part of the
question. Exponential concentration of its finite-width approximation
follows in two stages: first concentrate \(U(0)^\top U(0)/n\), then
condition on \(U(0)\) and concentrate the independent Gaussian-derived
rows of \(H(0)\). Products of the linearly growing activations have
exponential moments near zero, giving the entrywise bounds by Chernoff's
argument; \(m\) is fixed. The Gaussian covariance-to-feature-Gram map is
continuous near the positive-definite first-layer covariance. The
operator-norm bound for \(W(0)\) follows by a fixed-mesh net on two unit
spheres and the Gaussian tail for each bilinear form, taking \(b\) large
enough. The normalized Frobenius bounds follow from the same moment bounds.

Write \(B_\ell=\sup_{x\in\mathbb R}|\phi_\ell'(x)|\) and
\(c_1=B_1\|X\|_{\mathrm{op}}\). If the mobility-metric displacement
\(\|\theta-\theta(0)\|\) is at most \(\delta\), then

\[
\frac{\|U-U(0)\|_F}{\sqrt n}\le c_1\delta,
\]

\[
\frac{\|H-H(0)\|_F}{\sqrt n}
\le B_2\delta\bigl(u+bc_1+c_1\delta\bigr)=:d(\delta).
\]

Therefore

\[
\|K_w-K_w(0)\|_{\mathrm{op}}
\le[2h+d(\delta)]d(\delta).
\]

Choose a deterministic \(\delta>0\) small enough that this last bound is
at most \(\lambda/2\), and set \(\beta=2\lambda/m\). Until the trajectory
first exits the \(\delta\)-ball, (1) gives \(-\dot L\ge\beta L\). Using
(2), its path length before any such exit satisfies

\[
\int_0^t\|\dot\theta\|\,ds
=\int_0^t\frac{-\dot L}{\sqrt{-\dot L}}\,ds
\le\int_0^t\frac{-\dot L}{\sqrt{\beta L}}\,ds
\le2\sqrt{\frac{L(0)}\beta}.
\tag{17}
\]

If the residual reaches zero, all velocities vanish and the same conclusion
holds by continuity. Consequently, if

\[
\|y\|<\delta\sqrt{\lambda/2},
\tag{18}
\]

the upper bound in (17) is strictly below \(\delta\); a first exit is
impossible. On the event (16),

\[
L(t)\le L(0)e^{-\beta t}\qquad(t\ge0).
\tag{19}
\]

This gives exact finite-width fitting and an exponential rate with
exponentially high probability for sufficiently small fixed labels.
For arbitrary labels, (3) instead keeps the trajectory in this ball at
least until \(T=\delta^2/[2L(0)]\), when \(L(0)>0\). Hence it gives a
strict, width-independent finite-time decrease
\(L(T)\le L(0)e^{-\beta T}\). It does not give an arbitrarily small target
error, because no uniform restart radius has been proved.

Initial full support offers a qualitative way to express the remaining
gap but does not remove it. Suppose a sequence of widths and late times
has residuals tending to \(r_\infty\), empirical feature-row laws

\[
\nu_n=\frac1n\sum_{i=1}^n\delta_{H_i}
\]

converging weakly to \(\nu_\infty\), and readout dissipation
\(\|H_nr_n\|^2/n\to0\). If the support of \(\nu_\infty\) contains a
nonempty open subset of \(\mathbb R^m\), then \(r_\infty=0\): testing on
compact sets and passing to the weak limit gives
\(\int(h\cdot r_\infty)^2\,d\nu_\infty(h)=0\), so the linear function
\(h\mapsto h\cdot r_\infty\) vanishes on an open set.

The initial Gaussian feature law has such open support. Finite-time
invertibility and compactness of trajectories or laws do not establish
the same property at infinite time. The analytic transport
\(\dot x=-x\), for example, maps an initially full-support Gaussian law
to a point mass in the limit while its second moments stay bounded.
The actual network local minima in Section 4 have collapsed feature law
\(\delta_{(3,1)}\), showing that the model admits precisely the terminal
rank deficiency that the argument must exclude probabilistically.

There is also a specific architectural obstruction to borrowing an
independent-neuron transport argument from a model with a fixed first
layer: here
\(\dot Z_i=\dot W_iU+W_i\dot U\). Even when
\(\phi_2'(Z_i)=0\) makes \(\dot W_i=0\), the term \(W_i\dot U\) need
not vanish. Initially rare rows placed near activation critical points
therefore are not automatically frozen feature witnesses.

No arbitrary-label, arbitrary-accuracy result was established in this
continuation. In particular, proving
\(\mathbb P(L_n(\infty)>\varepsilon)\to0\) for each fixed
\(\varepsilon>0\), if achieved, would still be weaker than the requested
\(\mathbb P(L_n(\infty)=0)\to1\): the deterministic sequence
\(L_n(\infty)=1/n\) separates the two statements.

## 7. Helper-neuron continuation: cross-transport already survives at initialization

This continuation tests the proposed mechanism that a row initialized near
an outer activation extremum remains almost frozen until its readout
coefficient changes sign. It produces a specific obstruction to that
argument in the canonical all-block flow. It does not disprove the
existence of a more elaborate helper mechanism.

Assume first that the inputs are orthonormal, so \(X^\top X=I_m\). All
quantities in the next three displays are evaluated at time zero. Define

\[
D_1=\phi_1'(P),\qquad
v=\dot w(0)=\frac2mHy,\qquad
C=(vy^\top)\odot\phi_2'(Z).
\]

Since \(w(0)=0\), the first derivatives of \(A,W,U,Z\) vanish. Direct
differentiation of the prescribed gradient flow gives

\[
\ddot W(0)=\frac2{mn}CU^\top,\qquad
\ddot U(0)=\frac2m D_1^2\odot(W^\top C),
\]

where \(D_1^2\) denotes entrywise squaring. For each sample \(a\),

\[
\ddot Z_{:a}(0)
=\frac2m\left[C\frac{U^\top U}{n}\right]_{:a}
 +\frac2m W\operatorname{diag}(D_{1,:a}^2)W^\top C_{:a}.
\tag{20}
\]

If every outer derivative in row \(i\) vanishes, then \(C_{i:}=0\).
This removes the first term in that row and the row's own contribution
to the second term. It does not remove the off-diagonal contributions
from other rows. These contributions are exactly the acceleration arising
from \(W_i\dot U\).

For the admissible pair (10), the two inputs and labels of Section 4,
let \(z_j=Z_{j:}^\top\in\mathbb R^2\) denote an initial preactivation
row. Define

\[
c(x)=(2+\sin x)\cos x,\qquad
D=\operatorname{diag}\bigl(\cos^2(A_{:1})\bigr).
\]

Here \(C_{:2}=0\) and \(C_{j1}=c(z_{j1})\). Consider a proposed delayed
helper at the opposite corner
\(z_i=(-\pi/2,\pi/2)^\top\), whose feature row is \((1,3)\). Its
outer derivatives vanish exactly. Equation (20) becomes

\[
\ddot Z_{i1}(0)
=\sum_{j\ne i}W_iDW_j^\top c(z_{j1}).
\tag{21}
\]

The scale of (21) can be computed exactly under the Gaussian
initialization. Conditional on \(A\), put

\[
Q=I_n-U(U^\top U)^{-1}U^\top.
\]

The inverse exists almost surely. Conditional also on the preactivation
rows \(z_j\), the independent initial Gaussian rows have the decomposition

\[
W_j^\top=U(U^\top U)^{-1}z_j+\eta_j,
\qquad \eta_j\sim N(0,Q/n).
\tag{22}
\]

Consequently, conditional on \(A,W_i,\{z_j:j\ne i\}\), the scalar in
(21) is Gaussian with mean

\[
W_iDU(U^\top U)^{-1}
 \sum_{j\ne i}z_jc(z_{j1})
\]

and variance

\[
V_n=
\frac1n\|QD W_i^\top\|^2
 \sum_{j\ne i}c(z_{j1})^2.
\tag{23}
\]

The variance stays strictly positive in the large-width limit, including
when the helper is conditioned to be exactly at the critical corner.
To verify this, recall \(q=\mathbb E\sin^2G>0\). The law of large numbers
gives \(U^\top U/n\to qI_2\), while conditional Gaussian concentration
and boundedness of \(c\) give

\[
\frac1n\sum_{j\ne i}c(z_{j1})^2
\longrightarrow
\mathbb E[c(\sqrt q\,G)^2]>0
\]

in probability. For fixed bounded \(z_i\), the conditional mean in (22)
has squared norm \(z_i^\top(U^\top U)^{-1}z_i=O(1/n)\). The centered
part has covariance \(Q/n\). Because \(I-Q\) has rank two and
\(\|D\|_{\mathrm{op}}\le1\), the conditional mean of
\(\|QD\eta_i\|^2\) differs from \(\operatorname{tr}(D^2)/n\) by
\(O(1/n)\), and its conditional variance is \(O(1/n)\). Therefore

\[
\|QD W_i^\top\|^2
\longrightarrow \mathbb E\cos^4G>0.
\]

Combining these statements,

\[
V_n\longrightarrow
\bigl(\mathbb E\cos^4G\bigr)
\bigl(\mathbb E[(2+\sin(\sqrt qG))^2\cos^2(\sqrt qG)]\bigr)>0.
\tag{24}
\]

The two expectations can also be written explicitly as

\[
\mathbb E\cos^4G=\frac{3+4e^{-2}+e^{-8}}8,
\]

\[
\mathbb E[(2+\sin(\sqrt qG))^2\cos^2(\sqrt qG)]
=2(1+e^{-2q})+\frac{1-e^{-8q}}8.
\]

Conditioning on an exact corner is understood through the regular
conditional Gaussian law (22), not as a positive-probability event.
The same variance conclusion is uniform when \(z_i\) lies in a fixed
small box around that corner. Those boxes have positive initialization
probability. Outside the exact corner, the extra terms in (20) merely
add a conditional mean to the Gaussian contribution; its variance is
still (23), up to the displayed fixed normalization.

A Gaussian with variance bounded below has a density bounded above,
regardless of its mean. Thus (24) gives constants \(a,p>0\) such that,
for sufficiently large widths, a row conditioned arbitrarily close to
the critical corner has probability at least \(p\) of
\(|\ddot Z_{i1}(0)|>a\). These constants need not shrink with its outer
derivative. There can therefore be no universal bound making this
cross-acceleration proportional to the helper's own
\(|\phi_2'(Z_i(0))|\).

This is an exact obstruction to treating near-critical rows as frozen
on the basis of their own outer derivatives. At an exact extremum the
feature value itself initially changes only at fourth order in time,
because \(\dot Z_i(0)=0\) and \(\phi_2'(Z_i(0))=0\); the preactivation
acceleration is nevertheless of order one. An order-one initial
acceleration alone does not prove a uniform finite-time displacement:
that stronger conclusion would require control of the Taylor remainder.
It also does not show that every potential helper is transported away.
Rare rows with specially small cross-transport may still exist in
positive proportion at any specified finite horizon.

For comparison, a genuinely persistent row with feature \((1,3)\) would
exclude convergence to the all-positive cone minimum (11): at that limit
its readout velocity would tend to
\(-(1,3)\cdot r_*=-4/5\), so a bounded nonnegative coefficient could not
remain there. This explains the proposed mechanism and locates its missing
step precisely. One must produce enough persistent useful rows under the
full transport \(\dot W_iU+W_i\dot U\), with a quantitative mass and
duration sufficient for fitting. Initial activation-range support and
small initial outer derivatives alone do not provide that estimate.

No width-independent arbitrary-accuracy fitting horizon was proved in
this continuation. The strongest new result is the nonvanishing
conditional cross-transport calculation (20)–(24), a proof-route
obstruction rather than a counterexample to the full convergence claim.
