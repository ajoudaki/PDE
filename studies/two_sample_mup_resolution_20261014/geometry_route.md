# Two-input geometry route

This is a fresh, prompt-only scoped derivation. No other study, earlier discussion, numerical experiment, or Git history was used. The target is a fixed admissible two-input setup for which the probability of strictly positive finite-width infinite-time loss is bounded below independently of width, while the initial loss decreases strictly and both hidden feature layers move. The conclusion below is **partial**: the geometric identities do not prove existence or impossibility of that event.

## Exact flow and global existence

Let (x_1,x_2\in\mathbb R^3) be unit vectors that are not proportional, and let (y=(y_1,y_2)^\top\ne0). At width (n), write

\[
\begin{aligned}
z_a^{(1)}&=Ax_a,& h_a^{(1)}&=\phi_1(z_a^{(1)}),\\
z_a^{(2)}&=Wh_a^{(1)},& h_a^{(2)}&=\phi_2(z_a^{(2)}),\\
f_a&=n^{-1}w^\top h_a^{(2)},&r_a&=f_a-y_a,
\end{aligned}
\]

where (A\in\mathbb R^{n\times3}), (W\in\mathbb R^{n\times n}), and (w\in\mathbb R^n). Set (H^{(\ell)}=[h_1^{(\ell)},h_2^{(\ell)}]) and \(\mathcal L=\|r\|^2/2\). Componentwise activation derivatives are denoted by

\[
D_a^{(\ell)}=\operatorname{diag}\bigl(\phi_\ell'(z_a^{(\ell)})\bigr).
\]

Mobilities (n,1,n) give exactly

\[
\begin{aligned}
\dot w&=-\sum_a r_a h_a^{(2)},\\
\dot W&=-\frac1n\sum_a r_a(D_a^{(2)}w)h_a^{(1)\top},\\
\dot A&=-\sum_a r_aD_a^{(1)}W^\top D_a^{(2)}w\,x_a^\top.
\end{aligned}
\]

The loss dissipates according to

\[
-\dot{\mathcal L}
=\frac1n\|\dot A\|_F^2+\|\dot W\|_F^2+\frac1n\|\dot w\|^2.
\]

Holomorphic extension implies real analyticity, so the finite-dimensional vector field is locally Lipschitz. There is no finite-time parameter escape: on any finite interval, Cauchy--Schwarz bounds displacement in the weighted parameter norm

\[
\|(A,W,w)\|_*^2=n^{-1}\|A\|_F^2+\|W\|_F^2+n^{-1}\|w\|^2
\]

by \(\sqrt{t\mathcal L(0)}\). A solution approaching a finite maximal time therefore stays in a compact parameter ball, where the vector field is bounded and locally Lipschitz, and extends past that time. Thus every finite-width flow exists for all (t\ge0), and its loss has a limit in \([0,\mathcal L(0)]\). This does **not** establish boundedness as (t\to\infty).

## The initial requirements are generic

For every (n\ge2), the stipulated Gaussian initialization and nonconstant real analytic activations give

\[
\operatorname{rank}H^{(1)}(0)=\operatorname{rank}H^{(2)}(0)=2
\quad\text{almost surely}.
\]

Here is a direct justification. The pair \((A_i x_1,A_i x_2)\) has a nondegenerate Gaussian density because the inputs are not proportional. A nonconstant analytic scalar function has derivative zero only on a discrete set; away from that set it is locally invertible. Its componentwise action on a random pair with a density therefore again has a density. Two independent rows in \(\mathbb R^2\) are almost surely linearly independent. Conditional on a rank-two first-layer feature matrix, each row of \(WH^{(1)}\) is a nondegenerate Gaussian pair, and the same argument applies to \(\phi_2\).

Since (w(0)=0), the hidden velocities initially vanish and

\[
\dot{\mathcal L}(0)
=-\frac1n\|H^{(2)}(0)y\|^2<0
\quad\text{almost surely}.
\]

In fact both hidden feature layers move almost surely, though their first derivatives vanish at time zero. Suppress the time-zero argument and put \(b=H^{(2)}y=\dot w(0)\). Differentiating once more gives

\[
\begin{aligned}
\ddot W(0)&=\frac1n\sum_a y_a(D_a^{(2)}b)h_a^{(1)\top},\\
\ddot A(0)&=\sum_a y_aD_a^{(1)}W^\top D_a^{(2)}b\,x_a^\top,\\
\ddot h_a^{(1)}(0)&=D_a^{(1)}\ddot A(0)x_a,\\
\ddot h_a^{(2)}(0)&=D_a^{(2)}\left[\ddot W(0)h_a^{(1)}+W\ddot h_a^{(1)}(0)\right].
\end{aligned}
\]

The real analytic function \(\ddot A(0)\) of \((A,W)\) is not identically zero. To see this, choose (A) with (H^{(1)}) of rank two and all first-layer derivatives nonzero. This is possible because (A_i\mapsto(A_ix_1,A_ix_2)) is onto and a nonconstant analytic activation has an open interval of regular values. Take (W) with only one nonzero row (v^\top). Surjectivity of (v\mapsto(v^\top h_1^{(1)},v^\top h_2^{(1)})\) lets us choose this pair so that

\[
\sum_a y_a\phi_2(v^\top h_a^{(1)})\ne0
\]

and, for at least one (a) with (y_a\ne0), \(\phi_2'(v^\top h_a^{(1)})\ne0\). Choose (v\ne0). All zero rows of (W) make no contribution to \(\ddot A\), and independence of (x_1,x_2\) now forces \(\ddot A\ne0\). A nonzero real analytic function has a Lebesgue-null zero set, so \(\ddot A\ne0\) almost surely. All first-layer derivatives are also nonzero almost surely. Since every row of \(\ddot A\) lies in \(\operatorname{span}\{x_1,x_2\}\), this implies \(\ddot H^{(1)}\ne0\).

For the second layer, direct contraction gives

\[
b^\top\ddot H^{(2)}(0)y
=\|\ddot A(0)\|_F^2+n\|\ddot W(0)\|_F^2>0.
\]

For example, this identity follows by differentiating \(b^\top H^{(2)}y\) with (b) held fixed: its (A)-gradient is \(\ddot A\), and its (W)-gradient is \(n\ddot W\). Hence \(\ddot H^{(2)}\ne0\) almost surely. These conclusions concern actual finite-width movement; they do not assert a width-independent movement magnitude.

## The exact two-dimensional obstruction

Differentiating predictions yields \(\dot r=-Kr\), where the symmetric positive semidefinite tangent kernel is

\[
\begin{aligned}
K_{ab}={}&\frac1n h_a^{(2)\top}h_b^{(2)}\\
&+\frac1{n^2}\bigl(h_a^{(1)\top}h_b^{(1)}\bigr)
             \bigl((D_a^{(2)}w)^\top D_b^{(2)}w\bigr)\\
&+\frac1n(x_a^\top x_b)
 \bigl(D_a^{(1)}W^\top D_a^{(2)}w\bigr)^\top
 \bigl(D_b^{(1)}W^\top D_b^{(2)}w\bigr).
\end{aligned}
\]

In particular,

\[
K\succeq Q^{(2)},\qquad Q^{(2)}=\frac1nH^{(2)\top}H^{(2)}.
\]

Because (r(0)\ne0), uniqueness of the residual linear equation implies (r(t)\ne0) at every finite time. Let \(e(t)=r(t)/\|r(t)\|\). Then

\[
\mathcal L(t)=\mathcal L(0)
\exp\!\left(-2\int_0^t e(s)^\top K(s)e(s)\,ds\right).
\]

Consequently,

\[
\mathcal L(\infty)>0
\iff \int_0^\infty e(t)^\top K(t)e(t)\,dt<\infty,
\]

and positive limiting loss necessarily implies

\[
\int_0^\infty\lambda_{\min}(Q^{(2)}(t))\,dt<\infty.
\]

For a (2\times2\) positive semidefinite matrix,

\[
\lambda_{\min}(Q^{(2)})\ge
\frac{\det Q^{(2)}}{\operatorname{tr}Q^{(2)}}
\]

whenever its trace is positive; define the quotient as zero when the trace vanishes. Cauchy--Binet gives

\[
\det Q^{(2)}
=\frac1{n^2}\sum_{i<j}
\left(h_{i1}^{(2)}h_{j2}^{(2)}-h_{i2}^{(2)}h_{j1}^{(2)}\right)^2.
\]

Thus the normalized squared wedges must have integrable aggregate coercivity on every positive-loss trajectory. If \(\phi_2\) is bounded, so is \(\operatorname{tr}Q^{(2)}\), and positive loss implies \(\int_0^\infty\det Q^{(2)}(t)\,dt<\infty\). Neither initial full rank nor rank two at every finite time contradicts this condition.

The residual angle provides no missing sign. Writing \(e=(\cos\theta,\sin\theta)\) gives

\[
\dot\theta=-K_{12}\cos(2\theta)
-\frac{K_{22}-K_{11}}2\sin(2\theta).
\]

Positive semidefiniteness does not make this expression monotone or integrable. Indeed, as an abstract kernel example, let \(\theta(t)=\log(1+t)\), let \(e_\perp=(-\sin\theta,\cos\theta)\), and prescribe the kernel in the moving basis \((e,e_\perp)\) by

\[
\begin{pmatrix}(1+t)^{-2}&-(1+t)^{-1}\\-(1+t)^{-1}&1\end{pmatrix}.
\]

This matrix is bounded and positive semidefinite. It yields the prescribed endlessly rotating angle and an integrable radial decay coefficient. This is **not** a neural-network counterexample; it refutes a deduction of angle convergence from boundedness and positive semidefiniteness of the kernel alone.

## Rank deficiency is not a flow barrier

An explicit admissible state shows why a determinant-sign argument fails. Take (n=2), (x_1=e_1,x_2=e_2), both activations equal to \(\tanh\), and (y_1\ne y_2\). Fix (0<c<1) and choose (A) so that

\[
h_1^{(1)}=h_2^{(1)}=h=(c,c)^\top.
\]

Choose (W=\operatorname{diag}(1,2)) and (w=(1,0)^\top). If

\[
v=\bigl((1-c^2)^2\operatorname{sech}^2(c),0\bigr)^\top,
\]

the exact first-layer velocity is \(\dot h_a^{(1)}=-r_av\). Hence, at this rank-one state,

\[
\frac d{dt}\det[h_1^{(1)},h_2^{(1)}]
=(r_2-r_1)\det(v,h)
=(y_1-y_2)\det(v,h)\ne0.
\]

The first-layer rank-deficient set is therefore not invariant. This state has nonzero readout and is not claimed to be reached from the stipulated initialization. Its role is to exclude a structural rank-preservation identity valid for the full flow. The same state also has identical second-layer feature columns; their difference acquires a nonzero derivative because the (W\dot h^{(1)}) term distinguishes the two samples.

At a finite critical point, the (W)-gradient gives for every row (i)

\[
w_iH^{(1)}
\begin{pmatrix}r_1\phi_2'(z_{i1}^{(2)})\\r_2\phi_2'(z_{i2}^{(2)})\end{pmatrix}=0.
\]

If (H^{(1)}) has rank two and (w_i\ne0), then

\[
r_a\phi_2'(z_{ia}^{(2)})=0\qquad(a=1,2).
\]

Thus if both residual coordinates are nonzero, all active readout rows must sit at critical points of \(\phi_2\) for both samples. The admissible analytic class permits such extrema. In particular, collapse of (H^{(1)}) is **not** the only stationary obstruction: (H^{(1)}) can remain rank two while second-layer derivatives vanish and (H^{(2)}) becomes rank one.

For comparison, a useful conditional coercivity estimate follows directly from the (W) term. If \(\sigma_{\min}(H^{(1)})\ge s>0\) and all second-layer derivatives have magnitude at least \(d>0\), then

\[
r^\top K r\ge \frac{s^2d^2\|w\|^2}{n^2}\|r\|^2.
\]

An all-time positive lower bound, or a divergent time integral, for this coefficient would prove fitting. The assumptions in the question supply neither one. Saturation at infinity, finite activation extrema, first-layer degeneration, and small readout norm are distinct ways this estimate can fail.

## Exact unresolved implication

The preceding results remove initial strict descent and qualitative hidden-layer movement as probabilistic bottlenecks: both hold almost surely for every (n\ge2). They establish global finite-width existence and reduce the remaining question to whether an admissible fixed setup can give a width-uniform probability of integrable residual-direction tangent-kernel coercivity.

No argument here turns Gaussian full support into a finite-width all-time lower bound. A rare initial row is not an autonomous sentinel: even when \(\phi_2'(z_{ia}^{(2)})=0\), its preactivation can move through \(W_i\dot h_a^{(1)}\). Conversely, the existence of nonglobal critical configurations does not prove that their basins intersect the zero-readout initialization with probability bounded below uniformly in (n\).

The missing implication is therefore one of the following, and neither is proved:

1. A fixed admissible witness with a basin whose Gaussian probability stays positive for all sufficiently large widths, together with control for all training times.
2. A theorem showing that the probability of positive finite-width limiting loss tends to zero for every admissible activation pair, including nonmonotone activations and unbounded parameter trajectories.

Compact-time large-width convergence cannot supply either statement when the positive terminal losses are allowed to tend to zero with width. The route is **blocked at an all-time coercivity or basin-probability theorem**, not complete and not evidence against the existence claim.

## Follow-up: stationary-inflection barriers

The additional scoped question is whether stationary inflections of \(\phi_1(z)=c+\sin^3z\) can create an attracting sector of a nonglobal stationary set with width-uniform initialization probability. The following identities address that mechanism without freezing any actual network weight.

### Orthogonal inputs give a nonlinear conservation law

Suppose \(x_1^\top x_2=0\). Write \(z_{ia}=z_{ia}^{(1)}\) and

\[
v_{ia}=(W^\top D_a^{(2)}w)_i.
\]

The exact first-layer preactivation equation is

\[
\dot z_{ia}=-r_av_{ia}\phi_1'(z_{ia}).
\]

Every critical point of \(\phi_1\) is therefore a barrier that cannot be crossed at finite time. More explicitly, on a finite time interval all coefficients are bounded and smooth. The equation with its realized continuous coefficient \(-r_av_{ia}\) has a locally Lipschitz scalar vector field, and its constant solution at any critical point is unique both forward and backward in time. A trajectory starting away from a critical point cannot meet it at a finite time. Each coordinate consequently remains in its initial interval between consecutive critical points.

On such an interval choose an antiderivative

\[
G'(z)=\frac{\phi_1(z)}{\phi_1'(z)}.
\]

For every first-layer neuron (i), there is an exact conserved quantity

\[
\frac n2\|W_{:i}(t)\|^2-G(z_{i1}(t))-G(z_{i2}(t))
=\frac n2\|W_{:i}(0)\|^2-G(z_{i1}(0))-G(z_{i2}(0)).
\]

Indeed,

\[
\frac d{dt}\frac n2\|W_{:i}\|^2
=-\sum_a r_av_{ia}\phi_1(z_{ia})
=\frac d{dt}\sum_aG(z_{ia}).
\]

Different additive constants may be used on the two coordinate intervals; they cancel between the two sides of the conservation law.

For \(\phi_1(z)=c+\sin^3z\) with (c>0), the stationary inflections are (z=k\pi), all with activation value (c). If (z=k\pi+u), then

\[
\phi_1(z)=c+(-1)^ku^3+O(u^5),\qquad
\phi_1'(z)=3(-1)^ku^2+O(u^4),
\]

and therefore

\[
G(z)=-\frac{c}{3(-1)^ku}+O(u).
\]

Approaching an inflection with activation above (c) makes (G\to-\infty); approaching from below makes (G\to+\infty). It follows that a row whose two initial activations are above (c) cannot have both activations converge to (c). Otherwise the conserved identity would force the nonnegative number \(n\|W_{:i}\|^2/2\) to tend to \(-\infty\). This contradiction does not require bounded parameters.

At orthogonal Gaussian initialization the two coordinates of each row are independent symmetric standard Gaussians. Since \(\sin^3z\) is odd and its zero set has probability zero, the probability of both activations being above (c) is (1/4), independently across rows. Thus

\[
\mathbb P\left\{h_{ia}^{(1)}(t)\longrightarrow c
\text{ for every }i,a\right\}\le(3/4)^n.
\]

For (c<0), the same argument uses rows whose two activations are below (c), giving the same bound. This rules out width-uniform probability for **complete first-layer collapse to this common nonzero inflection value with orthogonal inputs**. It does not rule out a different rank-one configuration or a different failure mechanism.

For (c=0), the antiderivative becomes

\[
G(z)=-\frac13\log|\cos z|,
\]

which is finite at each stationary inflection. The divergent-barrier argument then supplies no exclusion.

### Correlated inputs destroy this invariant

Let \(\rho=x_1^\top x_2\in(-1,1)\). Then

\[
\dot z_{i1}=-r_1v_{i1}\phi_1'(z_{i1})
-\rho r_2v_{i2}\phi_1'(z_{i2}),
\]

with the analogous equation after exchanging the sample indices. At a critical point of the first coordinate, the second term can be nonzero. The separate critical-point intervals are no longer invariant.

The same obstruction appears when seeking a conserved scalar expression of the preceding form. Put

\[
C=\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix},
\qquad g(z)=\frac{\phi_1(z)}{\phi_1'(z)}.
\]

For a function (F(z_1,z_2)) to satisfy

\[
\frac d{dt}F(z_{i1},z_{i2})
=\frac d{dt}\frac n2\|W_{:i}\|^2
\]

for arbitrary backward coefficients, it must obey

\[
\nabla F=C^{-1}\begin{pmatrix}g(z_1)\\g(z_2)\end{pmatrix}.
\]

Equality of its mixed derivatives requires

\[
\rho\,[g'(z_1)-g'(z_2)]=0.
\]

For \(c+\sin^3z\), (g') is not constant on a critical-point interval, so this scalar potential does not exist when \(\rho\ne0\). This excludes only this proposed conservation-law form, not every possible invariant.

### A local cubic model has genuine attracting sectors

The leading local equations explain why the orthogonal obstruction does not transfer directly to correlated inputs. This calculation is an explicitly identified local model, **not a frozen-weight replacement for the target network**.

Near the inflection at zero, use \(\phi_1(z)=c+z^3+O(z^5)\). Suppose a prospective stationary limit has residual \((R,-R)\), with (R\ne0), and equal backward coefficients (v_{i1}=v_{i2}=v\) for the row under examination. Retaining the quadratic leading term gives

\[
\begin{aligned}
\dot z_1&=-3Rv(z_1^2-\rho z_2^2),\\
\dot z_2&=-3Rv(\rho z_1^2-z_2^2).
\end{aligned}
\]

Let (s=z_1+z_2), (d=z_1-z_2), and assume (Rv>0). Then

\[
\dot s=-3Rv(1+\rho)sd,\qquad
\dot d=-\frac{3Rv}{2}(1-\rho)(s^2+d^2).
\]

When \(\rho>-1/3\), the open cone

\[
d>0,\qquad
\left|\frac sd\right|<\sqrt{\frac{1+3\rho}{1-\rho}}
\]

consists of trajectories converging to the origin. To prove this, put (u=s/d), \(a=3Rv>0\), \(\beta=(1-\rho)/2\), and \(T=(1+3\rho)/(1-\rho)>0\). The equations become

\[
\dot d=-a\beta d^2(1+u^2),\qquad
\dot u=a\beta ud(u^2-T).
\]

Inside the stated cone, \(|u|\) decreases, (d) stays positive at every finite time, and comparison with \(\dot d=-a\beta d^2\) and \(\dot d=-a\beta(1+u(0)^2)d^2\) shows (d\asymp1/t\). Therefore \(\int_0^\infty d(t)\,dt=\infty\), which forces (u\to0\), and hence (s,d\to0\). For \(\rho>0\), the cone includes some pairs with (z_1,z_2\) of the same sign. If (Rv<0\), the analogous attracting cone has (d<0\). At \(\rho=0\), the cone reduces to (z_1>0,z_2<0\) for (Rv>0\), consistent with the orthogonal obstruction.

Increasing the input correlation does not make this local cone capture almost all Gaussian directions. For a centered Gaussian pair with covariance (C), the variables (s,d) are independent with variances (2(1+\rho)) and (2(1-\rho)). The cone has probability

\[
\alpha(\rho)=\frac1\pi\arctan\sqrt{\frac{1+3\rho}{1+\rho}}
<\frac13
\qquad(-1/3<\rho<1).
\]

This follows by rescaling (s,d) to independent standard Gaussians and measuring the cone's angle. Even the union of the cones for both signs of (Rv) has Gaussian probability below (2/3\). These are exact probabilities for the homogeneous local model; they are not bounds on actual network initialization basins. In particular, actual backward coefficients depend on all neurons and change during training.

The follow-up therefore establishes a rigorous exclusion for the orthogonal nonzero-offset candidate and a genuine local attracting-sector mechanism for correlated inputs. It does not establish width-uniform access to those sectors, control the case (v\to0\), or control the zero-offset candidate. Those are the remaining substantive gaps.

## Follow-up: full-matrix conservation and Gaussian energy classes

This follow-up tests whether the full (n\times n) matrix (W), rather than a reduced sector model, supplies a nonlinear version of the linear first-layer matrix balance.

### Why the matrix balance does not integrate

For orthogonal inputs, the exact off-diagonal Gram evolution is

\[
n\frac d{dt}(W^\top W)_{ij}
=-\sum_a r_a\left[v_{ia}\phi_1(z_{ja})
+v_{ja}\phi_1(z_{ia})\right].
\]

A local function (F_{ij}\) of the first-layer preactivations, whose derivative agrees with this expression for arbitrary backward coefficients, would have to satisfy

\[
\frac{\partial F_{ij}}{\partial z_{ia}}
=\frac{\phi_1(z_{ja})}{\phi_1'(z_{ia})},\qquad
\frac{\partial F_{ij}}{\partial z_{ja}}
=\frac{\phi_1(z_{ia})}{\phi_1'(z_{ja})}.
\]

Equality of mixed partial derivatives forces

\[
\frac{\phi_1'(z_{ja})}{\phi_1'(z_{ia})}
=\frac{\phi_1'(z_{ia})}{\phi_1'(z_{ja})},
\]

and hence \(\phi_1'(z_{ia})^2=\phi_1'(z_{ja})^2\) on the open coordinate set. Because the two coordinates vary independently, \(\phi_1'^2\) must be constant on an interval. Real analyticity then makes \(\phi_1\) affine. Thus a genuinely nonlinear activation has no matrix balance of this local-potential form. This is an obstruction to the direct analogue of \(W^\top W-AA^\top/n\), not a classification of all conceivable conserved quantities.

There is a useful common-flow interpretation. On each first-layer critical interval define

\[
q_{ia}=\int^{z_{ia}}\frac{du}{\phi_1'(u)},\qquad
b_a=D_a^{(2)}w.
\]

Then each full column (W_{:i}\in\mathbb R^n) obeys

\[
\dot q_{ia}=-r_ab_a^\top W_{:i},\qquad
\dot W_{:i}=-\frac1n\sum_a r_ab_a\phi_1(z_{ia}).
\]

For a fixed realized forcing \((r_a(t),b_a(t))\), this vector field in \((q_{i1},q_{i2},W_{:i})\) has zero divergence: the (q)-velocities do not depend on (q), and the (W_{:i}\)-velocity does not depend on (W_{:i}\). It preserves the column energy already derived. In the linear-activation case the common flow is linear and also preserves pairwise indefinite inner products, yielding the full matrix balance. In the nonlinear case, volume preservation of this forced particle flow does not imply preservation of Gram matrices or signed volumes of finitely many particle locations. Moreover, the forcing depends on the entire initialized network, and (q) can escape to infinity as an activation approaches a critical point. No Gaussian basin bound follows from the divergence calculation.

### High-probability energy classes admit collapsed full-matrix stationary points

For a concrete limitation of conservation-law arguments, take orthogonal inputs,

\[
\phi_1(z)=\sin^3z,\qquad \phi_2(z)=2+\tanh z,\qquad y=(1,2)^\top.
\]

Both activations satisfy the stated analytic-strip and bounded-derivative conditions. Define the initial conserved column energies by

\[
E_i=\frac n2\|W_{:i}(0)\|^2
-G(z_{i1}(0))-G(z_{i2}(0)),\qquad
G(z)=-\frac13\log|\cos z|.
\]

There are constants (C,c>0), independent of (n), such that

\[
\mathbb P\{E_i>0\text{ for every }i\}\ge1-Cne^{-cn}.
\]

To verify this, let (S_i=n\|W_{:i}(0)\|^2\), which has the \(\chi_n^2\) distribution. For (Z\sim N(0,1)\),

\[
\mathbb E e^{G(Z)}=\mathbb E|\cos Z|^{-1/3}<\infty.
\]

Finiteness follows because each zero of cosine creates an integrable singularity of order (1/3), while Gaussian decay controls the sum over periods. Markov's inequality and independence of the two orthogonal preactivations give

\[
\mathbb P\{G(z_{i1})+G(z_{i2})\ge n/4\}\le C_1e^{-n/4}.
\]

Also,

\[
\mathbb P\{S_i<n/2\}
\le e^{n/4}\mathbb E e^{-S_i/2}
=e^{n/4}2^{-n/2}.
\]

If neither event occurs, (E_i=S_i/2-G(z_{i1})-G(z_{i2})>0\), apart from a null equality event. A union bound over (i) proves the claim.

For every realized positive energy vector, construct a stationary configuration as follows. For each first-layer coordinate, choose the stationary inflection (k\pi\) adjoining its initial critical interval; these prescribed projections are realizable by a row of (A\), because the two inputs are independent. They give (H^{(1)}=0\) and (G=0\). Set

\[
W=\operatorname{diag}\!\left(\sqrt{2E_1/n},\ldots,\sqrt{2E_n/n}\right),
\qquad w_i=\frac34.
\]

Then (W) is nonsingular, (z_a^{(2)}=0\), (h_a^{(2)}=2\mathbf1\), and

\[
f_1=f_2=\frac32,\qquad r=(1/2,-1/2)^\top,
\qquad\mathcal L=\frac14.
\]

The readout gradient vanishes because (r_1+r_2=0\); the (W)-gradient vanishes because (H^{(1)}=0\); and the (A)-gradient vanishes because \(\phi_1'(k\pi)=0\). Every column energy is exactly its initialized value (E_i\). Thus the conserved quantities and nonsingularity of the full matrix (W\) are compatible with positive-loss collapse on energy classes whose initialization probability tends to one.

This construction is **not an initialization-accessible failure witness**. It matches conserved quantities and critical intervals, not an actual trajectory. At the displayed diagonal representative the backward coefficients have the same nonzero sign, and local attraction still requires particular opposite-side first-layer sectors row by row. The construction therefore supplies a precise counterexample to an energy-only exclusion argument, while leaving the basin-probability problem open.
