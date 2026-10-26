# Architecture-specific sufficient conditions for interpolation

This is a bounded continuation of the positive proof direction in §19 of
`STRUCTURAL_ROUTE.md`. It uses only that report and the assigned canonical
model. No experiment or external scientific source is used. The results
below are sufficient theorems, not a refutation of the existential failure
conjecture. In particular, derivative lower bounds and Gram persistence
are additional assumptions where explicitly stated.

## 1. Model and the exact rotation equation

Let the three input columns of \(X\in\mathbb R^{3\times3}\) be unit
vectors. For width \(n\), write

\[
 S=AX,\quad U=g(S),\quad Z=WU,\quad H=h(Z),\quad
 f=H^\top w/n,\quad r=f-y,\quad L=\|r\|^2/3.
\]

The scalar activations act entrywise. Put
\(\kappa=2/3\), \(P_1=g'(S)\), \(P_2=h'(Z)\), and
\(B=W^\top\operatorname{diag}(w)P_2\). The canonical mobilities
\((n,1,n)\) give

\[
 \dot A=-\kappa(P_1\odot B)\operatorname{diag}(r)X^\top,
\]
\[
 \dot W=-\frac\kappa n\operatorname{diag}(w)P_2
                    \operatorname{diag}(r)U^\top,
 \qquad \dot w=-\kappa Hr.
\tag{1.1}
\]

Define the three positive semidefinite matrices

\[
 Q_1=U^\top U/n,\qquad Q_2=H^\top H/n,
\]
\[
 K_W=Q_1\odot\frac{P_2^\top\operatorname{diag}(w^2)P_2}{n},
 \qquad
 K_A=(X^\top X)\odot
       \frac{(P_1\odot B)^\top(P_1\odot B)}n.
\]

Then \(K=Q_2+K_W+K_A\) satisfies
\(\dot r=-\kappa Kr\). Before interpolation set
\(\rho=\|r\|\), \(v=-r/\rho\),
\(\mu=v^\top Kv\), and
\(\tau=\kappa\int_0^t\rho(s)\,ds\). Direct differentiation gives

\[
 \dot\rho=-\kappa\rho\mu,\qquad
 \dot v=-\kappa(I-vv^\top)Kv,\qquad
 v_\tau=-\frac{(I-vv^\top)Kv}{\rho}.
\tag{1.2}
\]

Consequently the sign-indefinite term in §19 is exactly

\[
 y\cdot v_\tau
 =-\frac{[(I-vv^\top)y]^\top Kv}{\rho}.
\tag{1.3}
\]

Positive semidefiniteness of the three summands of \(K\) supplies no sign
for (1.3). The sufficient results below therefore force infinite
directional dissipation directly, without claiming that the rotation
term itself is pointwise controlled by the positive terms.

All trajectories used below exist globally. Indeed the exact identity

\[
 \dot L=-\frac{\|\dot A\|_F^2}{n}
         -\|\dot W\|_F^2-\frac{\|\dot w\|^2}{n}
\tag{1.4}
\]

keeps the parameter displacement finite on every finite time interval.
Local smoothness of the vector field then gives continuation. This does
not assume a bound uniform over infinite time.

## 2. Strict improvement forces nonintegrable readout size in two cases

Put \(q=\|w\|/\sqrt n\), \(Y=\|y\|>0\), and assume \(w(0)=0\).
If \(L(T)<L(0)=Y^2/3\) at one finite time \(T\), loss monotonicity and
the triangle inequality imply

\[
 \|f(t)\|\ge Y-\sqrt{3L(T)}=:\delta>0
 \qquad(t\ge T).
\tag{2.1}
\]

Initial \(y^\top Q_2(0)y>0\) is enough to supply this strict
improvement, because
\(\dot L(0)=-\kappa^2y^\top Q_2(0)y<0\).

### 2.1 Bounded outer activation

If \(|h(z)|\le M\) for real \(z\), then

\[
 \|f\|\le q\frac{\|H\|_F}{\sqrt n}\le\sqrt3 Mq.
\]

Thus \(q(t)\ge\delta/(\sqrt3M)\) for \(t\ge T\), and in
particular

\[
 \int_0^\infty q(t)^2\,dt=\infty.
\tag{2.2}
\]

This conclusion needs no assumption on the first activation or input
geometry beyond existence of the canonical flow.

### 2.2 Monotone first activation and bounded outer homogeneity defect

Here assume \(X=I_3\), or equivalently orthonormal inputs after a fixed
rotation of the input coordinates, and

\[
 g(0)=0,\qquad 0<m_1\le g'(a)\le M_1<\infty,
 \qquad |h'(z)|\le M_2,
\]
\[
 |\chi_2(z)|\le C_\chi,
 \qquad \chi_2(z):=zh'(z)-h(z).
\tag{2.3}
\]

Under (2.3), strict loss improvement again implies (2.2), even when
\(h\) is unbounded. This is a deterministic statement for each fixed
width and does not assume parameter boundedness.

Define

\[
 \Psi(a)=2\int_0^a\frac{g(s)}{g'(s)}\,ds.
\]

The assumptions on \(g\) give, for both signs of \(a\),

\[
 \frac{m_1}{M_1}a^2\le\Psi(a)
 \le\frac{M_1}{m_1}a^2.
\tag{2.4}
\]

Using (1.1), for each first-layer row \(j\),

\[
 \frac d{dt}\sum_a\Psi(A_{ja})
 =-2\kappa\sum_a U_{ja}B_{ja}r_a
 =\frac d{dt}\left(n\|W_{:j}\|^2\right).
\tag{2.5}
\]

These are exact invariants of the trained two-hidden-layer architecture.
Let

\[
 E=\|W\|_F^2,\qquad
 D=\frac1n\sum_{j,a}\Psi(A_{ja}),\qquad
 S_q(t)=\int_0^tq(s)\,ds.
\]

Equation (2.5) gives \(D-E=D(0)-E(0)\). The outer norm balance is

\[
 \frac d{dt}(E-q^2)
 =-\frac{2\kappa}{n}\sum_{i,a}r_aw_i\chi_2(Z_{ia}).
\tag{2.6}
\]

Since \(\|r\|\le Y\), its right side has absolute value at most
\(Cq\), with \(C=2\kappa\sqrt3C_\chi Y\). Therefore

\[
 E(t)\le E(0)+q(t)^2+CS_q(t),\qquad
 D(t)\le D(0)+q(t)^2+CS_q(t).
\tag{2.7}
\]

Suppose, for contradiction, that \(q\in L^2(0,\infty)\).
By (1.4), \(q'\in L^2\): the norm is absolutely continuous and
\(|q'|\le\|\dot w\|/\sqrt n\) almost everywhere. Hence
\((q^2)'\in L^1\), \(q\) is bounded, and \(q(t)\to0\).
The first inequality of (2.4) gives

\[
 \frac{\|U\|_F}{\sqrt n}
 \le M_1\sqrt{\frac{M_1}{m_1}}\sqrt D.
\]

It follows that

\[
 \frac{\|H\|_F}{\sqrt n}
 \le\sqrt3|h(0)|+
 M_2M_1\sqrt{\frac{M_1}{m_1}}\sqrt{ED}
 \le C_n(1+S_q).
\tag{2.8}
\]

Here \(C_n<\infty\) is constant along the trajectory. It can depend
on width: under canonical initialization \(E(0)\) is of order \(n\).
The cancellation of \(E(0)\) in the bound for \(D(t)\) is exact, but
does not remove \(E(0)\) from the bound for \(E(t)\). No claim of a
width-uniform constant in (2.8) is made.

Combining (2.1) and (2.8) gives
\(q(t)(1+S_q(t))\ge c>0\) for \(t\ge T\). If
\(S_q(\infty)<\infty\), this contradicts \(q\in L^2\).
If \(S_q(\infty)=\infty\), then

\[
 q(t)^2\ge c\frac{q(t)}{1+S_q(t)}
 =c\frac d{dt}\log(1+S_q(t)),
\]

and integration again contradicts \(q\in L^2\). This proves (2.2).

For example, (2.3) holds for the nonlinear activations
\(g(a)=a+\varepsilon\tanh a\) and
\(h(z)=z+\delta\tanh z\), with positive fixed
\(\varepsilon,\delta\). Their derivatives have positive lower
bounds, and their homogeneity defects are bounded. The theorem is not
restricted to that example.

## 3. Two architectural mechanisms converting (2.2) into interpolation

Suppose first that \(h'(Z_{ia}(t))\ge m_2>0\) for every sampled
preactivation and every time. A global lower bound for \(h'\) is a
sufficient way to ensure this. If

\[
 Q_1(t)\succeq\lambda_1 I_3\quad\hbox{for all }t\ge0,
 \qquad \lambda_1>0,
\tag{3.1}
\]

then the Schur product theorem gives

\[
 K_W\succeq\lambda_1
 \operatorname{diag}\left(
    \frac{P_2^\top\operatorname{diag}(w^2)P_2}{n}\right)
 \succeq\lambda_1m_2^2q^2 I_3.
\tag{3.2}
\]

Here \(\operatorname{diag}(C)\) means the diagonal matrix with
the diagonal entries of \(C\). Thus (2.2) implies
\(\int_0^\infty\mu(t)\,dt=\infty\), and

\[
 L(t)=L(0)\exp\left(-\frac43\int_0^t\mu(s)\,ds\right)
 \longrightarrow0.
\tag{3.3}
\]

A second sufficient mechanism does not require (3.1). Suppose

\[
 X^\top X\succeq\gamma I_3,\quad
 g'(S_{ja})\ge m_1>0,\quad
 \sigma_{\min}(W(t))\ge s_0>0,
\tag{3.4}
\]

as well as the same lower bound \(m_2\) for \(h'\). Each diagonal
entry of the second factor defining \(K_A\) is at least

\[
 \frac{m_1^2}{n}
 \left\|W^\top\bigl(w\odot P_{2,:a}\bigr)\right\|^2
 \ge m_1^2s_0^2m_2^2q^2.
\]

Another Schur product inequality therefore gives

\[
 K_A\succeq\gamma m_1^2s_0^2m_2^2q^2I_3.
\tag{3.5}
\]

Equations (2.2) and (3.5) also imply (3.3). The head-size conclusion
in §2.1 applies to arbitrary input geometry; the unbounded-activation
conclusion in §2.2 was proved only for orthonormal inputs.

These statements do not simply assume a lower bound for \(K\): they
derive it from identifiable trained-layer quantities, and establish the
required nonintegrability of the readout independently. However, neither
uniform persistence condition (3.1) nor (3.4) has been proved from general
Gaussian initialization. That is the remaining hypothesis in this route.

## 4. A bootstrap that proves persistence from initialization for small labels

There is a separate result for arbitrary globally bounded first
derivatives. It permits all three input geometries, makes no derivative
lower-bound assumption, and proves boundedness rather than assuming it.

Let

\[
 \eta=(A/\sqrt n,W),\quad u=w/\sqrt n,\quad
 F(\eta)=H(\eta)/\sqrt n,
\]

with Euclidean/Frobenius norms on the parameter coordinates. Suppose
\(|g'|\le M_1\), \(|h'|\le M_2\), and

\[
 \lambda_0=\lambda_{\min}(F(\eta(0))^\top F(\eta(0)))>0.
\]

Write \(a_0=\|A(0)\|_F/\sqrt n\),
\(b_0=\|W(0)\|_{\rm op}\). For a radius \(R>0\), define

\[
 U_R=\sqrt3|g(0)|+M_1\|X\|_{\rm op}(a_0+R),
\]
\[
 C_R=M_2\sqrt{U_R^2+
     [M_1\|X\|_{\rm op}(b_0+R)]^2}.
\tag{4.1}
\]

On the ball \(\|\eta-\eta(0)\|\le R\), direct differentiation
of \(F=h(Wg(AX))/\sqrt n\) gives

\[
 \|D_\eta F[\Delta\eta]\|_F
 \le C_R\|\Delta\eta\|.
\tag{4.2}
\]

Indeed the two contributions are bounded by

\[
 M_2U_R\|\Delta W\|_F,
 \qquad
 M_2(b_0+R)M_1\|X\|_{\rm op}
       \|\Delta A/\sqrt n\|_F,
\]

and Cauchy--Schwarz combines them into (4.2). In particular \(F\) is
\(C_R\)-Lipschitz on this ball.

**Small-label theorem.** If

\[
 C_RR\le\frac{\sqrt{\lambda_0}}2,
 \qquad
 Y^2\le\frac{R\lambda_0^{3/2}}{16C_R},
\tag{4.3}
\]

then the canonical zero-head trajectory stays in that hidden-parameter
ball, converges in parameter space, and interpolates. More precisely,

\[
 \rho(t)\le Y e^{-\lambda_0t/6},\qquad
 L(t)\le L(0)e^{-\lambda_0t/3}.
\tag{4.4}
\]

To prove this, work up to the first exit from the ball. By (4.2), the
smallest singular value of \(F\) is at least
\(\sqrt{\lambda_0}/2\), so
\(Q_2\succeq\lambda I\), where \(\lambda=\lambda_0/4\).
The full Euclidean parameter coordinate is \(\theta=(u,\eta)\).
Its exact speed and residual decay satisfy

\[
 \|\dot\theta\|=\kappa\rho\sqrt\mu
 =-\frac{\dot\rho}{\sqrt\mu}
 \le-\frac{\dot\rho}{\sqrt\lambda}.
\tag{4.5}
\]

Consequently

\[
 q(t)=\|u(t)\|\le\frac Y{\sqrt\lambda},\qquad
 \int_0^t\rho(s)\,ds\le\frac Y{\kappa\lambda}.
\]

Since \(f=F^\top u\), equation (4.2) also gives
\(\|\dot\eta\|\le\kappa C_Rq\rho\). Hence the total
hidden-parameter travel before this possible exit is at most

\[
 \int_0^t\|\dot\eta\|\,ds
 \le\frac{C_RY^2}{\lambda^{3/2}}
 =\frac{8C_RY^2}{\lambda_0^{3/2}}\le R/2.
\tag{4.6}
\]

Continuity rules out the first exit. Equations (4.4) now hold for all
time. Finally (4.5) bounds the full parameter path length by
\(2Y/\sqrt{\lambda_0}\), proving parameter convergence.

The quadratic dependence on \(Y\) in (4.6) uses \(w(0)=0\) and
the actual trained-layer factorization. A generic bound using only total
parameter travel would give a weaker hidden-motion estimate linear in
\(Y\).

### Consequence under canonical Gaussian initialization

Assume the deterministic Gaussian limiting \(Q_2\) in the problem is
positive definite. Then, for the fixed activations and inputs, there is
a constant \(Y_0>0\), independent of width, such that every fixed
label vector with \(0<\|y\|<Y_0\) is fitted with probability
tending to one as \(n\to\infty\).

Here is the initialization argument. The law of large numbers gives
\(a_0\to\sqrt3\) in probability and convergence of
\(U(0)^\top U(0)/n\). Conditional on \(A(0)\), the rows of
\(W(0)U(0)\) are independent centered Gaussian vectors with this
empirical covariance. Lipschitz activations have uniformly controlled
fourth moments on bounded covariance sets, so a conditional variance
bound and continuity of Gaussian expectations give convergence of
\(Q_2(0)\) to its stipulated positive definite limit. Also \(b_0\)
is bounded by a fixed constant with probability tending to one. For this
last fact, cover each unit sphere by a fixed-radius net, apply the
Gaussian tail bound to \(v^\top W(0)u\), and take the union bound;
choosing a sufficiently large constant beats the exponential net sizes.

Thus, with probability tending to one, \(a_0,b_0\) have fixed upper
bounds and \(\lambda_0\) has a fixed positive lower bound.
Choose a fixed small radius \(R\) using the resulting upper bound for
\(C_R\); then choose \(Y_0\) strictly below the second threshold in
(4.3). The deterministic theorem applies on this initialization event.
No infinite-width-before-time limit is taken: each finite-width
trajectory on that event is first proved to interpolate as
\(t\to\infty\).

This result rules out a failure construction using sufficiently small
labels for a fixed activation pair and input triple with positive
definite limiting \(Q_2\). The conjecture permits other label scales
and other activations, so the result does not refute it.

## 5. What the transformed first coordinates do and do not conserve

For the assumptions on \(g\) in §2.2 and \(X=I_3\), define

\[
 V_{ja}=\int_0^{A_{ja}}\frac{ds}{g'(s)},\qquad
 \widetilde g(V_{ja})=g(A_{ja}).
\]

The coordinate change is a global increasing diffeomorphism and
\(\widetilde g'=g'(A)^2\in[m_1^2,M_1^2]\). Put

\[
 C=-\kappa\operatorname{diag}(w)P_2\operatorname{diag}(r).
\]

The exact coupled equations become

\[
 \dot V=W^\top C,\qquad
 \dot W=CU^\top/n,\qquad U=\widetilde g(V).
\tag{5.1}
\]

Thus \(U\) is the gradient of a strictly convex entrywise potential in
\(V\). If \(\mathcal F'=\widetilde g\), then
\(2\mathcal F(V_{ja})=\Psi(A_{ja})\) with zero constants, and
the diagonal invariants in (2.5) follow immediately.

There is an exact obstruction to extending these scalar potentials by
the natural deep-linear matrix balance. Such an extension would seek a
path-independent matrix \(M(V)\) with differential

\[
 dM=dV\,U^\top+U\,dV^\top,
\tag{5.2}
\]

because \(n\,d(W^\top W)\) equals the right side along (5.1).
For distinct rows \(j,k\), (5.2) requires

\[
 \frac{\partial M_{jk}}{\partial V_{ja}}
   =\widetilde g(V_{ka}),\qquad
 \frac{\partial M_{jk}}{\partial V_{ka}}
   =\widetilde g(V_{ja}).
\]

Equality of mixed partials then requires
\(\widetilde g'(V_{ka})=\widetilde g'(V_{ja})\) for arbitrary
values of the two coordinates. Hence \(\widetilde g'\) must be
constant, so \(g'\) is constant and \(g\) is affine. For a nonlinear
\(g\), this particular matrix-valued differential form is not exact.

This calculation excludes the path-independent matrix primitive (5.2).
It does not classify all invariants of the constrained canonical vector
field, and it does not itself prove that \(U\) can lose rank along that
field. It identifies why the convex coordinate transform supplies exact
row balances but does not automatically protect the smallest eigenvalue
of \(Q_1\).

## 6. Claim boundary

The finished positive statements are: (i) two conditions forcing
\(\int q^2=\infty\) without a boundedness assumption; (ii) two
explicit trained-layer persistence mechanisms that then force fitting;
and (iii) a small-label theorem that obtains persistence and convergence
directly from initialization, with success probability tending to one
under the stipulated Gaussian limiting-Gram condition.

For arbitrary label magnitude and arbitrary admissible activations, the
remaining alternatives are not excluded: first-feature rank may
degenerate, derivative factors may decay along unbounded preactivations,
or both trained-layer coercivity mechanisms may fail simultaneously.
No activation-independent theorem preventing those alternatives has
been established here.

## 7. Near-linear activations: a bounded first-layer correction and the remaining outer cross term

This section takes \(X=I_3\) and fixes

\[
 g(a)=a+\varepsilon\tanh a,\qquad
 h(z)=z+\delta\tanh z,\qquad \varepsilon,\delta>0.
\tag{7.1}
\]

It seeks an all-time bound at arbitrary label magnitude. The first-layer
balance can be sharpened to an additive bound. The sign of the outer
homogeneity defect does not supply a corresponding monotonicity law,
even along genuine canonical trajectories starting at zero readout.
These are exact statements; no positive-loss escape trajectory is
constructed.

### A uniformly bounded correction to the first feature norm

Retain the function \(\Psi\) in §2.2 and define

\[
 d_g(a)=g(a)^2-\Psi(a).
\]

This is an even function vanishing at zero. For \(a\ge0\),

\[
 d_g'(a)=2g(a)\left(g'(a)-\frac1{g'(a)}\right)\ge0.
\]

Writing \(v=\varepsilon\operatorname{sech}^2a\), the identity
\[
 (1+v)-\frac1{1+v}=\frac{v(2+v)}{1+v}\le2v
\]
and the bound \(g(a)\le a+\varepsilon\) give

\[
 0\le d_g(a)\le
 4\varepsilon\int_0^\infty
       (s+\varepsilon)\operatorname{sech}^2s\,ds
 =4\varepsilon(\log2+\varepsilon)=:C_g.
\tag{7.2}
\]

Here \(\int_0^\infty s\operatorname{sech}^2s\,ds=\log2\)
follows by integrating
\(s\tanh s-\log\cosh s\) at the two endpoints.
The exact first-layer invariant therefore yields

\[
 \frac{\|U(t)\|_F^2}{n}-E(t)
 =D(0)-E(0)+R_g(t),\qquad
 R_g(t)=\frac1n\sum_{j,a}d_g(A_{ja}(t))
 \in[0,3C_g].
\tag{7.3}
\]

In particular, the change of
\(\|U\|_F^2/n-\|W\|_F^2\) is bounded in absolute value by
\(3C_g\), uniformly in time and width. The constant offset
\(D(0)-E(0)\) itself depends on width and is typically of order
\(-n\) at canonical initialization.

Thus, for each fixed width, along any sequence on which
\(E(t)\to\infty\),

\[
 \frac{\|U(t)\|_F^2}{nE(t)}\longrightarrow1,\qquad
 \frac{\|A(t)\|_F^2}{nE(t)}\longrightarrow1.
\tag{7.4}
\]

The second limit uses
\(\|U-A\|_F/\sqrt n\le\sqrt3\varepsilon\).
Equation (7.4) constrains hidden-parameter escape but does not exclude
it. In particular, it controls feature energy, not the smallest
eigenvalue of the three-dimensional feature Gram matrix.

### The outer defect has a pointwise sign but its training correlation does not

Define

\[
 \beta(z)=\tanh z-z\operatorname{sech}^2z.
\]

Then \(\chi_2(z)=-\delta\beta(z)\), and

\[
 \beta'(z)=2z\operatorname{sech}^2z\tanh z\ge0,\qquad
 \beta(0)=0,\qquad \lim_{z\to\pm\infty}\beta(z)=\pm1.
\]

Thus \(\beta(z)\) has the sign of \(z\), whereas \(\chi_2(z)\)
has the opposite sign. Nevertheless the exact outer balance is

\[
 \frac d{dt}(E-q^2)
 =\frac{2\kappa\delta}{n}
       w^\top\beta(Z)r.
\tag{7.5}
\]

The matrix \(\beta(Z)\) is obtained entrywise. The unresolved quantity
is the correlation \(w^\top\beta(Z)r\), which combines the samples
before it combines the neurons. Pointwise signs of \(z\), \(h(z)\),
and \(\beta(z)\) do not assign a sign to this correlation.
The general estimate remains

\[
 \left|\frac d{dt}(E-q^2)\right|
 \le2\kappa\delta\sqrt3\,q\,\rho.
\tag{7.6}
\]

The exact energy bound controls
\(\int\|Hr\|^2/n\), rather than
\(\int\|\beta(Z)r\|^2/n\). The first quantity does not pointwise
control the second: even one row can satisfy
\(h(z_1)r_1+h(z_2)r_2=0\) while
\(\beta(z_1)r_1+\beta(z_2)r_2\ne0\), because the ratio
\(\beta(z)/h(z)\) is not constant. For example, take
\(r_1=h(z_2)\), \(r_2=-h(z_1)\), with positive distinct
\(z_1,z_2\) having different ratios.

This observation concerns the readout contribution to dissipation.
It does not assert that the full \(W\)- and \(A\)-gradient terms
cannot control the correlation by another argument.

### The outer balance can increase immediately from zero readout with positive definite initial Gram

There is a sharper obstruction to a monotonicity argument based only
on the defect sign. At \(w(0)=0\), both hidden-layer velocities
vanish and
\(\dot w(0)=\kappa H(0)y\). Differentiating (7.5) therefore gives

\[
 \left.\frac{d^2}{dt^2}(E-q^2)\right|_{t=0}
 =-\frac{2\kappa^2\delta}{n}
       [H(0)y]^\top[\beta(Z(0))y].
\tag{7.7}
\]

The right side can be strictly positive while \(Q_2(0)\) is positive
definite. To verify this, fix \(y=(1,1,1)\) and choose \(b>0\)
large enough that
\[
 b>2\delta+1,\qquad \beta(b)>3/4.
\]
Use three rows of \(Z(0)\) equal to
\[
 (3b,-b,-b),\qquad (\eta,0,0),\qquad(0,\eta,0),
\tag{7.8}
\]
where \(\eta>0\) will be small. Additional rows may initially be
zero. In the first row,
\[
 h(3b)-2h(b)>b-2\delta>1,\qquad
 \beta(3b)-2\beta(b)<-1/2.
\]
The other two rows contribute
\(2h(\eta)\beta(\eta)\to0\) to the inner product in (7.7).
For sufficiently small \(\eta\), that inner product is therefore
negative.

The three corresponding rows of \(H(0)\) are linearly independent:
the last two isolate the first two sample coordinates, and the third
coordinate of the first row is \(-h(b)\ne0\). Thus \(Q_2(0)\)
is positive definite. These preactivations are attainable in the
canonical architecture: choose \(A(0)\) so that \(U(0)\) has full
column rank, and solve \(W(0)U(0)=Z(0)\). Both inequalities are
strict and remain true in a neighborhood of these hidden parameters.
Canonical Gaussian initialization has full support, so this
neighborhood has positive probability for each fixed \(n\ge3\).
No width-uniform probability is claimed or needed for this
monotonicity obstruction.

At these initial conditions \(E-q^2\) has zero first derivative and
strictly positive second derivative. Its value therefore increases for
sufficiently small positive time. Strict initial loss descent still
holds because \(Q_2(0)\) is positive definite.

### What this leaves open

The exact balances now isolate the issue more sharply. The first-layer
feature energy is additively balanced with \(E\), up to a uniformly
bounded correction. Any all-time upper bound obtained through this
route must still control the integral

\[
 \frac{2\kappa\delta}{n}\int_0^t
       w(s)^\top\beta(Z(s))r(s)\,ds
 =E(t)-q(t)^2-E(0).
\tag{7.9}
\]

Neither its sign nor its total size follows from the pointwise defect
sign. The zero-head initialization does not repair that sign problem,
as (7.7)--(7.8) show. A new estimate using the coupled hidden-gradient
dissipation, or a different invariant, is still needed to exclude
positive-loss escape at arbitrary label size. No such estimate or
uniform-in-time parameter bound is established in this section.
