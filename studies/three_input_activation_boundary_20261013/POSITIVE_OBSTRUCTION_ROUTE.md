# Positive convergence obstructions and finite-width bad basins

This independent route used only its assignment, docs/notation.qmd, and required mathematical skills. It performed no experiments or literature search. The requested nonvanishing-width-probability alternative remains unresolved. The negative result below gives moving-feature, positive-loss Gaussian basins at every fixed width, without a uniform probability bound.

## Exact model

Let \(X=[x_1,x_2,x_3]\in\mathbb R^{d\times3}\), with unit vectors no two parallel or antiparallel. Define

\[
z=AX,\quad U=\phi_1(z),\quad q=WU,\quad H=\phi_2(q),\qquad
f=H^\top w/n,\quad r=f-y,\quad \mathcal L=\|r\|_2^2/3,
\]

where \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Put \(D_1=\phi_1'(z)\), \(D_2=\phi_2'(q)\), and \(B=D_1\odot[W^\top\operatorname{diag}(w)D_2]\). Mobilities \((n,1,n)\) give

\[
\dot w=-\frac23Hr,\qquad
\dot W=-\frac{2}{3n}\operatorname{diag}(w)D_2\operatorname{diag}(r)U^\top,\qquad
\dot A=-\frac23B\operatorname{diag}(r)X^\top.
\]

The exact residual equation is \(\dot r=-2Kr/3\), and \(\dot{\mathcal L}=-4r^\top Kr/9\), where

\[
K=\frac{H^\top H}{n}
+\frac{U^\top U}{n}\odot\frac{D_2^\top\operatorname{diag}(w)^2D_2}{n}
+(X^\top X)\odot\frac{B^\top B}{n}\succeq0.
\]

At \(w(0)=0\), \(\dot{\mathcal L}(0)=-4\|H(0)y\|_2^2/(9n)\). Initial strict descent gives no all-time kernel lower bound.

## Initial first-layer population rank is automatic

For \(g\sim\mathcal N(0,I_d)\), any nonaffine \(C^2\) activation with finite Gaussian second moments gives
\[
C_{ab}=\mathbb E[\phi_1(g^\top x_a)\phi_1(g^\top x_b)]\succ0.
\]
Indeed, \(c^\top Cc=0\) makes the continuous function \(F(v)=\sum_ac_a\phi_1(v^\top x_a)\) vanish everywhere, since it vanishes Gaussian almost surely. Choose \(u\perp x_2\) and \(v\perp x_3\), neither perpendicular to \(x_1\). Taking these two directional derivatives yields
\[
c_1(u^\top x_1)(v^\top x_1)\phi_1''(b^\top x_1)=0
\quad\text{for every }b\in\mathbb R^d.
\]
Nonaffinity forces \(c_1=0\); repeating gives \(c=0\). The law of large numbers gives \(U(0)^\top U(0)/n\to C\succ0\), without establishing rank persistence.

## Finite endpoints and a conditional exponential theorem

At a stationary point the \(W\)-gradient condition is
\[
w_iU[\phi_2'(q_{i,:})\odot r]=0.
\]
If \(U\) has rank three and \(\phi_2'\) has no zero, \(r\ne0\) forces every \(w_i=0\). Such an endpoint has its initial loss \(\|y\|_2^2/3\), incompatible with strict initial descent. More generally, every nonzero \(w_i\) at a positive-loss stationary point with rank-three \(U\) requires \(\phi_2'(q_{ia})=0\) on each sample with \(r_a\ne0\). A convergent finite-parameter trajectory has a stationary limit: otherwise a limiting velocity component retains one strict sign and magnitude, contradicting convergence.

Suppose for \(t\ge t_0>0\),
\[
U^\top U/n\succeq\kappa I_3,\qquad
|\phi_2'(q_{ia})|\ge d_0>0,\qquad |H_{ia}|\le M,
\]
and \(\mathcal L(t_0)<\mathcal L(0)\). Set \(\delta=\|y\|_2-\sqrt{3\mathcal L(t_0)}>0\). Loss monotonicity gives \(\|f(t)\|_2\ge\delta\), and \(\|H\|_{\rm op}\le M\sqrt{3n}\) gives \(\|w\|_2^2/n\ge\delta^2/(3M^2)\). For \(v\in\mathbb R^3\),
\[
\begin{aligned}
v^\top K_Wv
&=\frac1n\sum_iw_i^2
(\phi_2'(q_{i,:})\odot v)^\top(U^\top U/n)
(\phi_2'(q_{i,:})\odot v)\\
&\ge\frac{\kappa d_0^2\delta^2}{3M^2}\|v\|_2^2.
\end{aligned}
\]
Thus
\[
\mathcal L(t)\le\mathcal L(t_0)
\exp\!\left[-\frac{4\kappa d_0^2\delta^2}{9M^2}(t-t_0)\right].
\]
The constants are width independent only if every displayed hypothesis and the strict-descent margin are. For bounded activations, positive limiting loss or genuinely subexponential decay must defeat at least one of this uniform first-layer conditioning and derivative lower bound. Derivatives can vanish at a finite critical point or tend to zero along escaping preactivations. No bounded-parameter assumption is used in the stated theorem.

## Analytic positive-loss minima

Take \(\phi_1(z)=\tanh z\), \(\phi_2(z)=c+\cos z\), \(c>1\), \(X=I_3\), and \(y=(0,M_0,0)^\top\), \(M_0>0\). Both activations are bounded, nonlinear, strip analytic, and have bounded real derivatives of each fixed order. Write
\[
a=c-1>0,\quad b=c+1,\quad h=(a,b,a)^\top,\quad
s_*=\frac{bM_0}{2a^2+b^2},\quad f_*=s_*h,\quad r_*=f_*-y.
\]
Then \(r_*^\top h=0\), residual signs are \(+,-,+\), and
\[
\mathcal L_*=\frac{2a^2M_0^2}{3(2a^2+b^2)}>0.
\]
For any \(n\ge3\), choose rank-three \(U=\tanh A\), and choose \(W\) so that every row of \(q=WU\) equals \(q_*=(\pi,0,\pi)\). For example, let the first three rows of \(A\) be \(\operatorname{arctanh}(1/2)e_j^\top\) and the others zero. Choose all \(w_i>0\) with \(n^{-1}\sum_iw_i=s_*\).

This is a local minimum of the complete network. In its neighborhood where readouts stay positive, every feature row \(\tilde h_i\) lies in \([a,b]^3\), so \(r_*^\top\tilde h_i\ge r_*^\top h=0\). Every prediction \(\tilde f\) therefore satisfies \(r_*^\top\tilde f\ge0\). Expanding gives
\[
\mathcal L(\tilde f)-\mathcal L_*
=\frac23r_*^\top(\tilde f-f_*)+\frac13\|\tilde f-f_*\|_2^2\ge0.
\]
Nevertheless the three allowable feature rows \((b,a,a),(a,b,a),(a,a,b)\) form the invertible matrix \((b-a)I_3+a\mathbf1\mathbf1^\top\); signed readouts represent any target. Initial population first-feature rank follows from the previous lemma. Initial top preactivations have nonsingular Gaussian covariance. A linear combination of their three features vanishing almost surely vanishes everywhere by continuity; differentiating in each coordinate forces all coefficients to vanish. The initial top-feature population Gram is also positive definite.

## Moving-feature Gaussian basins at every fixed width

Initialize the preceding \(A,W\), with \(w(0)=0\). All second-layer activation derivatives vanish, so hidden matrices stay fixed, and every readout coordinate is
\[
s(t)=s_*\left(1-e^{-\frac23\|h\|_2^2t}\right).
\]
Loss decreases strictly to \(\mathcal L_*\). This exact frozen-feature trajectory alone is not the requested negative witness.

There is an open nearby basin containing moving-feature trajectories. Since \(U\) has rank three, \((A,W)\mapsto q\) is a submersion. In local coordinates the minimum manifold is \(q_i=q_*\), \(n^{-1}\sum_iw_i=s_*\), with \(w_i>0\). Its Hessian is
\[
\delta^2\mathcal L
=\frac23\|h\|_2^2(\delta s)^2
+\frac{2}{3n}\sum_{i,a}w_i r_{*,a}\phi_2''(q_{*,a})(\delta q_{ia})^2,
\qquad \delta s=n^{-1}\sum_i\delta w_i.
\]
All coefficients in the sum are positive, because residual and activation second-derivative signs are both \(+,-,+\). The Hessian is positive on normal directions; its kernel is exactly the tangent space of the minimum manifold.

Taylor expansion in local coordinates makes the loss gap comparable to squared normal distance, the gradient norm at most a constant times the square root of the gap, and its squared norm at least a positive constant times the gap. Positive finite-dimensional mobilities preserve these inequalities up to constants. Loss gaps decay exponentially, and total remaining parameter displacement is bounded by a constant times the square root of the initial gap. In a sufficiently small neighborhood this prevents exit and proves convergence to the manifold. Constants here are for fixed \(n\).

The exact zero-readout trajectory enters this neighborhood in finite time. Continuous dependence on initial \(A,W\), holding \(w(0)=0\), supplies an open zero-readout basin. This basin contains moving-feature trajectories: set \(S(A,W)=\|H(A,W)y\|_2^2\), \(\theta=(A,W)\), and \(\mathsf M=\operatorname{diag}(nI_A,I_W)\). At zero readout,
\[
\ddot\theta(0)=\frac{2}{9n}\mathsf M\nabla S,\qquad
\ddot S(0)=\frac{2}{9n}\nabla S^\top\mathsf M\nabla S.
\]
Perturbing a sample-two preactivation away from its critical point makes \(\nabla S\ne0\), hence features move. Initial loss descent is strict because \(\phi_2>0\) and \(y=M_0e_2\).

The specified Gaussian initialization has positive density everywhere in \((A,W)\) at each fixed width, so this basin has probability \(p_n>0\). This does not prove \(\liminf_n p_n>0\). Requiring all top rows in prescribed small regions naturally gives a factor of the form \(p^n\). Full support is not a width-uniform probability bound.

## Positive readout signs are not invariant

For the same shifted-cosine activation, an exact counterexample to sign preservation uses two critical feature patterns
\[
h_+=(a,b,a)^\top,\qquad h_-=(b,a,b)^\top.
\]
Assign \(k_+>0\) neurons the first pattern and \(k_->0\) the second, with \(k_++k_-=n\). Both patterns have zero activation derivative, so the hidden state stays fixed. From zero readout, all readouts initially increase: their derivatives are \(2M_0b/3\) and \(2M_0a/3\), respectively. Nevertheless the resulting linear readout flow fits the target exactly. Its limiting total coefficients solve
\[
\alpha h_++\beta h_-=M_0e_2,\qquad
\alpha=\frac{bM_0}{b^2-a^2}>0,\quad
\beta=-\frac{aM_0}{b^2-a^2}<0.
\]
Indeed \(h_+,h_-\) are independent, their span contains the target, and the constant positive kernel on this two-dimensional span makes the residual decay exponentially to zero. Within each group readouts stay equal, so their limits are \(n\alpha/k_+\) and \(n\beta/k_-\). Every readout in the second group must therefore cross zero after initially being positive. A finite-time crossing persists under small initialization perturbations by continuous dependence. Positivity of the activation and of the initial readout velocity does not justify an invariant positive-readout cone.

If the second pattern has a small fixed population fraction \(p>0\), its eventual negative readout has size proportional to \(1/p\), and it can still repair the fit at arbitrarily late time. Consequently, an arbitrarily small but width-independent mass of opposite patterns cannot be discarded when taking time to infinity first. This exact frozen-feature example demonstrates the sign mechanism; it is not a proof that the corresponding moving Gaussian population retains these patterns.

## Full support and the missing all-time step

There is a positive mechanism requiring neither bounded parameters nor nonvanishing activation derivatives. For any continuous nonconstant \(\phi_2\), choose \(u,v\) such that \(a_0=\phi_2(u)\ne0\) and \(b_0=\phi_2(v)\ne a_0\). The patterns
\[
(u,u,u),\qquad(v,u,u),\qquad(u,v,u)
\]
have linearly independent feature vectors, with determinant \(a_0(b_0-a_0)^2\). Choose small disjoint neighborhoods of these patterns. Continuity gives \(\lambda>0\) such that any three feature vectors, one from each neighborhood, have summed outer products at least \(\lambda I_3\).

If at every time at least a fraction \(p>0\) of neurons occupy each neighborhood, group \(\lfloor pn\rfloor\) disjoint triples. Then
\[
H^\top H/n\succeq\lambda\lfloor pn\rfloor I_3/n.
\]
For \(n\ge2/p\) this is at least \(p\lambda I_3/2\), and
\[
\mathcal L(t)\le\mathcal L(0)e^{-(2p\lambda/3)t}.
\]
Gaussian nonsingular initial top preactivations provide such masses initially, not for all time. A smooth flow invertible at every finite time can still collapse full support at infinity: \(q(t)=e^{-t}q(0)\) is an elementary counterexample to that inference.

An endpoint constraint also avoids bounded parameters. For the empirical top-preactivation law \(\mu_t=n^{-1}\sum_i\delta_{q_i(t)}\), or for a population law satisfying the same dissipation identity,
\[
\int_0^\infty\int[r(t)^\top\phi_2(q)]^2\,d\mu_t(q)\,dt<\infty.
\]
If \(\phi_2\) is bounded, \(r(t)\to r_*\ne0\), and \(\mu_t\) converges weakly to a probability measure \(\mu_*\), bounded continuity gives convergence of the integrand. Its finite integral forces
\[
\int[r_*^\top\phi_2(q)]^2\,d\mu_*(q)=0.
\]
Thus \(\mu_*\) is supported on \(\{q:r_*^\top\phi_2(q)=0\}\). It cannot have full support: otherwise continuity makes the identity hold for every \(q\), and varying one coordinate at a time forces \(r_*=0\). For analytic nonconstant \(\phi_2\), that zero set has empty interior. Otherwise an open box would make \(\phi_2\) constant on an interval in a coordinate with nonzero residual coefficient, and analyticity makes it constant everywhere.

This identifies the positive mechanism and its missing step precisely: persistent feature coverage would prove exponential fitting, but no argument here propagates Gaussian coverage for all time or excludes its collapse. Weak convergence and residual convergence in the endpoint statement are explicit additional hypotheses.

## Status

Proved: dissipation; automatic initial rank for three nonparallel directions; finite-endpoint obstruction; conditional exponential convergence; analytic representable bad minima with moving-feature Gaussian basins of positive probability at every fixed width; and quantitative feature coverage implying exponential fitting without bounded parameters.

Open: a bad-basin probability bounded below independently of width, or an all-time Gaussian feature-coverage theorem. Near-opposite-critical Gaussian patterns can lose positive readout sign before aligning with the cosine trap. Their mass may be tiny but is fixed for fixed activations; discarding them would reverse the required limit order.

The bad basin defeats deterministic convergence for every Gaussian realization. It does not defeat convergence with probability tending to one. Initial full support, full support at each finite time, and compact-time width limits do not supply the missing all-time statement.

## Second round: exact balances for escape to infinity

This round examines a different mechanism: bottom preactivations escaping to infinity while their features vanish. The input choice is now explicitly \(X=I_3\), an admissible subclass of the three-input geometry. The following separable balance is not asserted for nonorthogonal inputs.

Write
\[
b_{ja}=[W^\top\operatorname{diag}(w)D_2]_{ja}.
\]
Since \(A_{ja}\) is itself the first preactivation for \(X=I_3\), the exact dynamics give
\[
\dot A_{ja}=-\frac23\phi_1'(A_{ja})r_ab_{ja},\qquad
\frac d{dt}\frac{\|W_{:,j}\|_2^2}{2}
=-\frac{2}{3n}\sum_a\phi_1(A_{ja})r_ab_{ja}.
\]
Let \(F\) satisfy \(F'(z)=\phi_1(z)/\phi_1'(z)\) on a component where the denominator is nonzero. Then every bottom neuron has the conserved quantity
\[
C_j=\frac{\|W_{:,j}(t)\|_2^2}{2}
-\frac1n\sum_{a=1}^3F(A_{ja}(t)).
\]
This is an exact invariant of the full two-hidden-layer dynamics, with arbitrary \(\phi_2\), targets, and readout signs. The factor \(1/n\) is forced by the canonical block mobilities.

For the two even activations below, the only real zero of \(\phi_1'\) is zero. Each coordinate \(A_{ja}=0\) is invariant under the flow. Local uniqueness therefore prevents a nonzero coordinate from crossing zero at any finite existence time. The invariant applies to Gaussian initialization almost surely. With bounded activations and bounded first derivatives in both layers, the full flow exists on every finite time interval: the readout velocity is bounded by a constant times the residual bound, the \(W\)-velocity grows at most linearly in the readout norm, and the \(A\)-velocity grows at most as the product of the finite \(W\) and readout norms. This excludes finite-time blowup in the examples considered here.

### Gaussian decay prohibits complete row extinction

For \(\phi_1(z)=e^{-z^2}\), take \(F(z)=-\tfrac12\log|z|\). Conservation becomes
\[
n\|W_{:,j}(t)\|_2^2+\sum_{a=1}^3\log|A_{ja}(t)|
=n\|W_{:,j}(0)\|_2^2+\sum_{a=1}^3\log|A_{ja}(0)|.
\]
Consequently
\[
\prod_{a=1}^3|A_{ja}(t)|
\le
\left(\prod_{a=1}^3|A_{ja}(0)|\right)
e^{n\|W_{:,j}(0)\|_2^2}.
\]
No bottom neuron can have all three \(|A_{ja}(t)|\to\infty\). Thus no feature row can converge to zero, and complete \(U(t)\to0\) is impossible at every fixed width.

This obstruction is weaker than uniform conditioning. One or two entries of a row can escape if another tends to zero, and different rows can approach the same sample direction. Moreover the displayed bound is exponentially large in \(n\) under the canonical initialization. It supplies no width-uniform lower bound on a feature Gram.

### Quartic decay weakens the protection to a vanishing fraction

For \(\phi_1(z)=e^{-z^4}\), take \(F(z)=1/(8z^2)\). Now
\[
C_j=\frac{\|W_{:,j}(0)\|_2^2}{2}
-\frac1{8n}\sum_{a=1}^3A_{ja}(0)^{-2}.
\]
If all three coordinates of this row escape to infinity, conservation would require
\[
\lim_{t\to\infty}\frac{\|W_{:,j}(t)\|_2^2}{2}=C_j.
\]
Thus \(C_j<0\) excludes row extinction, whereas \(C_j\ge0\) is compatible with that extinction at the level of this invariant. Compatibility is not a dynamical existence result.

The Gaussian initialization makes the protected fraction explicit. Let \(V_j=\|W_{:,j}(0)\|_2^2\), so \(\mathbb EV_j=1\) and \(\operatorname{Var}(V_j)=2/n\). It is independent of the three standard Gaussian coordinates in \(A_{j,:}(0)\). On \(V_j\le2\), the event
\[
|A_{j1}(0)|<(8n)^{-1/2}
\]
implies \(C_j<0\). Its probability is bounded below by a positive constant times \(n^{-1/2}\); Chebyshev's inequality gives \(\mathbb P(V_j\le2)\ge1-2/n\). Conversely, on \(V_j\ge1/2\), the event \(C_j<0\) requires at least one coordinate to satisfy
\[
|A_{ja}(0)|<\sqrt{\frac{3}{2n}},
\]
since otherwise the sum of inverse squares is at most \(2n\). Gaussian small-interval probabilities and \(\mathbb P(V_j<1/2)\le8/n\) give the upper bound. Therefore
\[
\mathbb P(C_j<0)=\Theta(n^{-1/2}).
\]
The indicators are independent across bottom neurons, because each uses a separate row of \(A(0)\) and a separate column of \(W(0)\). Their count has expectation \(\Theta(\sqrt n)\) and variance at most that expectation. Another application of Chebyshev shows that the protected count is \(\Theta(\sqrt n)\) with probability tending to one, while its fraction tends to zero.

The activation \(e^{-z^4}\) meets the preferred regularity: it is entire; on every fixed horizontal strip its modulus is bounded because
\[
\operatorname{Re}(x+iy)^4=x^4-6x^2y^2+y^4
\]
tends to positive infinity uniformly for bounded \(y\). Every fixed real derivative is a polynomial times \(e^{-x^4}\), hence bounded. This escape-compatible balance therefore occurs inside the bounded strip-analytic class, not only for nonsmooth or nonanalytic activations.

More generally, \(\phi_1(z)=e^{-z^p}\) for even \(p>2\) gives
\[
F(z)=\frac1{p(p-2)z^{p-2}},
\]
and the same argument yields a protected fraction of order \(n^{-1/(p-2)}\). In contrast, the logarithmic primitive for \(p=2\) diverges at infinity and protects every row against complete extinction.

### Exact remaining obstruction

The new invariant proves a real boundary between decay profiles, but it does not establish a negative trajectory. For quartic decay, a nonvanishing-probability failure still requires showing that the canonical dynamics send the unprotected bulk toward a common rank-deficient feature state and that the protected neurons cannot eventually repair the fit.

The latter point is especially important for the required order \(t\to\infty\) before \(n\to\infty\). A sublinear group of surviving neurons can have growing readout weights and can, in principle, fit all three samples at each finite width. A vanishing empirical fraction, or a small normalized feature Gram, does not establish persistent positive loss. It also does not prove a vanishing training rate, since the other kernel contributions contain readout weights that may grow and compensate.

This round therefore rules out complete row extinction for Gaussian decay and exposes an exact width-dependent loss of that protection for faster analytic decay. It leaves both terminal alternatives open: no nonvanishing-width-probability bad trajectory and no universal positive theorem has been obtained.

## Squared-activation follow-up: balances and a conditional asymptotic rate

For \(X=I_3\) and \(\phi_1(z)=\tanh^p z\), with any fixed even integer \(p\ge2\), the same exact column invariant uses
\[
F(z)=\frac{\sinh^2z}{2p},\qquad
C_j=\frac{\|W_{:,j}\|_2^2}{2}
-\frac1{2pn}\sum_a\sinh^2A_{ja}.
\]
Indeed \(\phi_1/\phi_1'=\sinh z\cosh z/p=F'(z)\), with a continuous extension of the ratio at zero. At Gaussian initialization the expected total first-layer term in the invariant summed over \(j\) is \(3(e^2-1)/(4p)\). Increasing the fixed even power reduces this term as \(1/p\). This controls a change in the squared norm of \(W\), not its displacement: it does not itself bound \(\|W(t)-W(0)\|_{\rm op}\), since directions can change.

For the top activation \(\phi_2(z)=\tanh^2z\), direct differentiation gives the exact row identity
\[
\frac d{dt}\left(\frac n2\|W_{i,:}\|_2^2-w_i^2\right)
=-\frac23w_i\sum_a r_a
\left[q_{ia}\phi_2'(q_{ia})-2\phi_2(q_{ia})\right].
\]
The bracket vanishes for a literal square activation but not for squared tanh. Although
\[
\frac{q\phi_2'(q)}{\phi_2(q)}
=\frac{4q}{\sinh(2q)}\in(0,2]
\]
with the value at zero defined by continuity, mixed residual signs give no monotonicity of the displayed row quantity.

There is a rigorous conditional polynomial rate at a finite zero-loss endpoint. Take \(y=(0,0,Y)^\top\), \(\phi_1=\tanh^p\), \(\phi_2=\tanh^2\), and suppose a finite-width trajectory converges to finite parameters with
\[
A_{:,1}\to0,\qquad A_{:,2}\to0,\qquad
Q_*=W_*^\top\operatorname{diag}(w_*)W_*
\]
strictly copositive. Strict copositivity means \(u^\top Q_*u>0\) for every nonzero entrywise nonnegative \(u\); compactness of its intersection with the unit sphere gives a uniform positive lower bound there.

Fix either zero-label sample \(a\in\{1,2\}\), and let \(R(t)=\|A_{:,a}(t)\|_2\). For fixed width, Taylor expansion and convergence of the other parameters give
\[
f_a=\frac1n u^\top Q(t)u+O(R^{2p+2}),\qquad
u_j=A_{ja}^{p}\ge0,\qquad
Q(t)=W(t)^\top\operatorname{diag}(w(t))W(t).
\]
The error bounds and their first derivatives are uniform for sufficiently late time. Strict copositivity and finite-dimensional norm equivalence imply \(cR^{2p}\le f_a\le CR^{2p}\). The same expansion gives
\[
A_{:,a}^\top\nabla_{A_{:,a}}f_a
=2p\,f_a+O(R^{2p+2}),
\]
which is bounded above and below by positive constants times \(R^{2p}\).

Orthogonal inputs matter here: the column \(A_{:,a}\) enters only the output on sample \(a\). Its exact flow is therefore
\[
\dot A_{:,a}=-\frac{2n}{3}f_a\nabla_{A_{:,a}}f_a.
\]
Writing \(V=R^2\), the preceding estimates yield
\[
-CV^{2p}\le\dot V\le-cV^{2p}
\]
for all sufficiently late times. A nonzero initial column cannot reach zero at finite time, by uniqueness of the smooth flow and invariance of that zero column. Integrating the two differential inequalities gives
\[
V(t)=\Theta\!\left(t^{-1/(2p-1)}\right),\qquad
f_a(t)^2=\Theta\!\left(t^{-2p/(2p-1)}\right).
\]
In particular, the total loss has a polynomial lower bound and cannot have exponential decay. For \(p=2\) the zero-sample squared residual is of order \(t^{-4/3}\). These are genuine asymptotic statements conditional on the specified endpoint; they are not transient estimates. Their constants can depend on the fixed width and limiting parameters.

The unresolved implication is Gaussian access to this endpoint class with probability bounded below as width grows. The balance identities neither ensure copositivity of \(Q_*\) nor preserve readout signs. The larger fixed even power supplies an exact \(1/p\) balance parameter that might aid such a basin argument, but no such argument is proved here.

## Third round: high-frequency first features and integrated zero-sample energy

Take \(X=I_3\), \(\phi_1(z)=\sin^2(kz)\) with fixed \(k\ge1\), and \(\phi_2(q)=\sqrt{1+q^2}-1\). Both activations are smooth and nonlinear, have at most linear growth, and extend analytically to a nonzero strip with bounded real derivatives of each positive order. The first activation is bounded; the second has linear growth.

The exact primitive is
\[
F(z)=-\frac{\log|\cos(kz)|}{2k^2},\qquad
F'(z)=\frac{\tan(kz)}{2k}=\frac{\phi_1(z)}{\phi_1'(z)}.
\]
The apparent singularities are the activation maxima. Every such preactivation value is invariant in its own coordinate, because \(\phi_1'\) vanishes there; finite-time uniqueness prevents crossing. Gaussian initialization hits none of these values almost surely. The column invariant from the second round remains valid on each visited component.

Define a separate sample energy
\[
E_a(t)=\frac1n\sum_jF(A_{ja}(t)).
\]
Direct differentiation, with \(q_a=WU_a\), gives
\[
\dot E_a=-\frac23r_a\,\frac1n\sum_iw_iq_{ia}\phi_2'(q_{ia}).
\]
For this second activation,
\[
q\phi_2'(q)
=\phi_2(q)\left(1+\frac1{\sqrt{1+q^2}}\right),
\qquad \phi_2(q)\le q\phi_2'(q)\le2\phi_2(q).
\]
Consequently, on any time interval where every \(w_i\ge0\), a zero-label sample has \(r_a=f_a\ge0\) and
\[
-\frac43f_a^2\le\dot E_a\le-\frac23f_a^2.
\]
In particular,
\[
\int_0^T f_a(t)^2\,dt\le\frac32E_a(0)
\]
for any interval \([0,T]\) on which that readout sign condition holds.

The Gaussian initial energy is of order \(k^{-2}\), uniformly in width. One direct argument is to wrap \(kG\), \(G\sim N(0,1)\), modulo \(\pi\). For \(k\ge1\) its periodized Gaussian density is uniformly bounded: the sum of Gaussian density values on a grid of spacing \(\pi/k\), divided by \(k\), is bounded by its integral plus a constant multiple of its maximum. The functions \(-\log|\cos\theta|\) and its square are integrable over one period, because their only singularities are logarithmic. Thus the first two moments of \(k^2F(G)\) are bounded uniformly in \(k\ge1\). Independence across rows and Chebyshev's inequality give
\[
E_a(0)\le C/k^2
\]
with probability \(1-O(n^{-1})\), for a fixed sufficiently large constant \(C\). This does not discard neurons close to an activation maximum; their logarithmic contribution is included.

The feature variables also satisfy the exact equation
\[
\dot U_{ja}
=-\frac{8k^2}{3}U_{ja}(1-U_{ja})r_ab_{ja}.
\]
This exposes the fast first-feature mobility \(k^2\). It is a transformed equation for the actual trained activation values, not a replacement optimizer.

### What this can control about the middle matrix

The zero-sample part of the \(W\)-velocity is
\[
\dot W_a=-\frac{2}{3n}f_a
(w\odot\phi_2'(q_a))U_a^\top.
\]
Suppose on an interval that, in addition to bounds \(\|W\|_{\rm op}\le R_W\) and \(\|w\|_\infty\le R_w\), there are width-independent constants \(\gamma,\eta>0\) with
\[
f_a\ge\gamma\|U_a\|_2^2/n,\qquad
\frac1n\sum_iw_iq_{ia}\phi_2'(q_{ia})\ge\eta f_a.
\]
These are explicit bootstrap assumptions; they are not consequences established here. Since \(|\phi_2'(q)|\le|q|\),
\[
\|\dot W_a\|_F
\le\frac23R_wR_Wf_a\|U_a\|_2^2/n
\le\frac{2R_wR_W}{3\gamma}f_a^2.
\]
Combining with \(-\dot E_a\ge2\eta f_a^2/3\) gives
\[
\int_0^T\|\dot W_a\|_F\,dt
\le\frac{R_wR_W}{\gamma\eta}E_a(0).
\]
Thus the zero-sample contribution to middle-matrix displacement is \(O(k^{-2})\) under these assumptions. This does not control the contribution from the positive-label sample, and it does not prove the assumed readout bound or coercivity.

### Why an aggregate negative-head bound is insufficient

Even vanishing normalized negative-head energy does not preserve copositivity. Let one row \(v^\top=W_{i,:}\) satisfy \(\|v_+\|_2^2\ge s>0\), and suppose \(\|W\|_{\rm op}\le R\). Set every readout to \(1\), except \(w_i=-M\). For the nonnegative unit vector \(u=v_+/\|v_+\|_2\),
\[
u^\top W^\top\operatorname{diag}(w)Wu
=\|Wu\|_2^2-(M+1)(v^\top u)^2
\le R^2-(M+1)s.
\]
Choosing \(M>R^2/s-1\) defeats copositivity although \(\|w_-\|_2^2/n=M^2/n\to0\).

The matrix conditions themselves hold with high probability for canonical Gaussian \(W\), with fixed sufficiently generous \(R\) and \(s\). For example, a \(1/4\)-net of the unit sphere has at most \(9^n\) elements, and applying the scalar Gaussian tail bound to all two-net bilinear forms proves \(\|W\|_{\rm op}\le10\) with failure probability exponentially small in \(n\). For a fixed row, \(\|v_+\|_2^2\) has mean \(1/2\) and variance at most \(3/n\), so it exceeds \(1/4\) with probability tending to one. Taking \(M=500\) therefore gives an explicit Gaussian-matrix example of the defect in an RMS-only argument. These readouts are a diagnostic construction, not a claimed trained state.

There is an exact early-time warning for the actual initialization as well. With target \(y=Ye_3\), \(w(0)=0\), and \(K_0=H(0)^\top H(0)/n\), the hidden velocities and hence \(\dot H(0)\) vanish, giving
\[
\dot w_i(0)=\frac{2Y}{3}H_{i3}(0),\qquad
\ddot w_i(0)=-\frac{4Y}{9}
\sum_{a=1}^3H_{ia}(0)(K_0)_{a3}.
\]
For this nonnegative head, every nonzero term in the second formula has negative sign. Rows with a very large zero-sample feature and a very small positive-sample feature can therefore have a large adverse second derivative compared with their initial positive velocity. Proving a useful width-uniform Taylor remainder or an eventual sign statement requires further work; these derivatives alone do not prove a crossing or disprove the proposed basin.

The third-round conclusion is an exact, width-uniform initial \(O(k^{-2})\) energy reservoir and a conditional middle-matrix displacement bound. The remaining gap is row-sensitive control of the negative readouts together with control of the positive-sample update. Fixed large \(k\), small negative mass, and small normalized negative-head energy do not by themselves close that gap.

## Fourth round: sparse smooth bumps and a tall active middle matrix

This round uses the explicitly permitted smooth-only extension. A nonconstant activation with an exact open zero region cannot be real analytic, so the candidate below lies outside the original strip-analytic subclass.

Let
\[
b(s)=
\begin{cases}
\exp(1-(1-s^2)^{-1}),& |s|<1,\\
0,& |s|\ge1.
\end{cases}
\]
Place copies \(b((z-m\ell)/h)\) at all integer multiples of a spacing \(\ell\), with \(0<h<\ell/2\); their supports are disjoint. Their sum is a nonnegative bounded \(C^\infty\) periodic activation \(\phi_1\). The active duty fraction is \(2h/\ell\), which can be arbitrarily small while \(h,\ell\) remain fixed independently of width. Take \(\phi_2=\tanh^2\) and \(X=I_3\).

For each input coordinate, an initial value in an open zero region remains there forever: its exact velocity contains the zero factor \(\phi_1'(A_{ja})\). Let \(S\) be the bottom rows having at least one initially active coordinate among the three samples. Only columns \(W_{:,S}\) affect any prediction or receive updates; all first-layer features outside \(S\) stay zero. Conditional on \(S\), the initial restricted middle matrix is an independent Gaussian \(n\times |S|\) matrix with variance \(1/n\). For a sufficiently small fixed duty fraction, \(|S|/n\) is smaller than any prescribed small positive constant with probability tending to one. This reduction is exact, not an approximate sparsity assumption.

On either monotone side of a bump, a primitive for \(\phi_1/\phi_1'\) is
\[
F(z)=h^2F_0((z-m\ell)/h),\qquad
F_0(s)=-\frac12\log|s|+\frac12s^2-\frac18s^4-\frac38.
\]
It is nonnegative, tends to zero at the bump boundary, and diverges logarithmically at its maximum. Set it to zero in dead regions. Gaussian initialization hits no bump center or boundary almost surely, and these critical coordinates cannot be crossed at finite time. The preceding column invariants and sample-energy differentiation therefore apply.

The integral \(\int_{-1}^1F_0(s)\,ds=8/15\) is finite. Periodizing the Gaussian density as before shows, for sufficiently small \(\ell\),
\[
\mathbb E F(G)=O(h^3/\ell)
=O\bigl((h/\ell)h^2\bigr).
\]
Its second moment is finite, so the empirical sample energy concentrates at this scale for fixed \(h,\ell\) as width grows. Narrow bumps give a small exact energy reservoir while retaining the logarithmic contribution from points close to maxima.

### A uniform spatial coercivity lemma

The tall active matrix removes one genuine obstacle. Write \(W_S=W_{:,S}\), \(m=|S|\), and suppose for some small fixed \(\delta,\rho>0\),
\[
m/n\le\rho\le\delta/4,\qquad
\sigma_{\min}(W_S)\ge\tfrac12,\qquad
\|W_S\|_{\rm op}\le2,
\]
and every submatrix formed from at most \(2\delta n\) rows of \(W_S\) has operator norm at most \(1/4\). Integer rounding is immaterial after making these inequalities slightly strict.

For any \(u\in[0,1]^m\), let \(q=W_Su\). Since \(\|q\|_2^2\le4m\), at most \(\delta n\) coordinates have \(|q_i|>1\). Suppose at least \((1-\delta)n\) readouts satisfy \(w_i\ge\alpha>0\), and every readout satisfies \(w_i\ge-\varepsilon\). Remove the exceptional head rows and the rows with \(|q_i|>1\). On the remaining rows,
\[
\sum q_i^2\ge
\left(\tfrac14-\tfrac1{16}\right)\|u\|_2^2
=\tfrac3{16}\|u\|_2^2.
\]
For \(|q|\le1\),
\[
\tanh^2q\ge(\tanh^21)q^2,\qquad
q(\tanh^2)'(q)\ge
(2\tanh1\,\operatorname{sech}^21)q^2.
\]
For all real \(q\), the corresponding upper bounds are \(\tanh^2q\le q^2\) and \(q(\tanh^2)'(q)\le2q^2\). Therefore
\[
\begin{aligned}
\frac1n\sum_iw_i\tanh^2q_i
&\ge\left(\frac{3\alpha\tanh^21}{16}-4\varepsilon\right)
\frac{\|u\|_2^2}{n},\\
\frac1n\sum_iw_iq_i(\tanh^2)'(q_i)
&\ge\left(\frac{3\alpha\,2\tanh1\,\operatorname{sech}^21}{16}
-8\varepsilon\right)\frac{\|u\|_2^2}{n}.
\end{aligned}
\]
These conclusions are uniform over every active feature vector, including vectors selected adaptively by training.

For sufficiently small fixed \(\rho,\delta\), the stated initial Gaussian matrix event has probability tending to one exponentially fast. Here is an elementary route. A \(1/8\)-net in the \(m\)-dimensional unit sphere has at most \(17^m\) elements. For each element, \(\|W_Su\|_2^2\) is \(\chi_n^2/n\); exponential Markov bounds using the Gaussian-square moment generating function give exponentially small probabilities of leaving any fixed interval around one. A union bound, with \(\rho\) sufficiently small, gives the displayed upper and lower singular-value bounds. For a fixed row subset of size at most \(2\delta n\), two \(1/4\)-nets reduce an operator norm larger than \(1/4\) to a Gaussian bilinear form larger than \(1/8\). Its tail is at most \(2e^{-n/128}\). Taking the union over nets and subsets costs at most
\[
\exp\!\left[n\left\{H(2\delta)+(\rho+2\delta)\log9+o(1)\right\}\right],
\]
where \(H(s)=-s\log s-(1-s)\log(1-s)\). Choosing the constants so that the exponent in braces is less than \(1/128\) proves the claim. The \(\chi^2\) tail formula follows directly from \(\mathbb E e^{tG^2}=(1-2t)^{-1/2}\), \(t<1/2\), and Markov's inequality.

Small operator-norm perturbations preserve versions of all these matrix inequalities with slightly weaker constants. The unresolved issue is proving that the actual training trajectory has such small perturbations and the required head bounds.

### Finite residual length cannot reach an exact dead boundary

For bounded smooth activations with bounded derivatives, exponential loss decay at a fixed width implies \(\int_0^\infty\|r(t)\|_2\,dt<\infty\), and then all parameters converge to finite limits. Indeed the readout velocity is bounded by a constant times \(\|r\|_2\), the middle-matrix velocity by a constant times \(\|w\|_2\|r\|_2\), and the first-matrix velocity by a constant times \(\|W\|_{\rm op}\|w\|_2\|r\|_2\). Successive integration first bounds and converges \(w\), then \(W\), then \(A\). Constants here can depend on the fixed width.

Let an initially active \(A_{ja}\) lie on one monotone side of a bump, and let \(z_0\) be either endpoint of that interval: its flat boundary or its maximum. Near \(z_0\), smoothness and \(\phi_1'(z_0)=0\) give
\[
|\phi_1'(z)|\le C|z-z_0|.
\]
The other factor \(b_{ja}\) in its velocity is bounded once \(W,w\) converge. Thus
\[
\left|\frac d{dt}(A_{ja}-z_0)\right|
\le C'|r_a(t)|\,|A_{ja}-z_0|.
\]
Integrating the logarithmic differential inequality proves that the distance to either endpoint has a strictly positive lower bound whenever \(\int|r_a|<\infty\). Therefore the limiting activation of every initially active coordinate is strictly positive.

Consequently, if the spatial coercivity bound above holds eventually for a zero-label sample having at least one initially active coordinate, exponential fitting is impossible: the limiting activation vector is nonzero, while
\[
f_a(t)\ge\gamma\|U_a(t)\|_2^2/n
\]
would force its norm to vanish as the zero target is fitted. In fact the same argument excludes any fitting trajectory with integrable residual norm, a stronger conditional conclusion than failure of an exponential bound.

### What remains unresolved

The sparse construction supplies an exact tall Gaussian matrix, a proved uniform spatial coercivity lemma under explicit head bounds, and a rigorous contradiction between eventual coercivity and exponential fitting. It does not supply those head bounds along the canonical trajectory.

Sparsity alone does not close the negative-head issue. A row restricted to \(S\) typically has positive-part squared norm of order \(\rho\), so the previous one-negative-head calculation becomes dangerous at magnitude of order \(1/\rho\). This threshold is large for small fixed duty fraction, but is still finite and independent of width. Vanishing negative mass or RMS still cannot replace a row-sensitive bound.

The positive-label update can also change \(W_S\); the zero-label energy reservoir does not bound that contribution. No actual Gaussian basin with width-nonvanishing probability has been established in this round. The conditional contradiction should not be reported as an unconditional smooth counterexample.

## Large-projection audit of a proposed polynomial endpoint

This round tests the proposed zero-sample asymptotics
\[
U_a(t)=t^{-1/3}u_a+o(t^{-1/3}),\qquad
f_a(t)=c_at^{-2/3}+o(t^{-2/3}),\qquad c_a>0,
\]
with \(\phi_2=\tanh^2\), \(X=I_3\), \(y=(0,0,Y)\), and finite limits of the parameters. The vectors \(u_a\) are limiting first-feature profiles, not assumed independent of the initial middle matrix. For a row of the limiting matrix, write \(R_i=(W_\infty u_a)_i\). All statements connecting different rows or widths below explicitly identify the additional uniformity they require.

### Exact negative-head integral

For every \(T>0\) and \(R\in\mathbb R\), substitution \(s=|R|t^{-1/3}\) gives
\[
\begin{aligned}
I(R,T)
&=\int_T^\infty t^{-2/3}\tanh^2(Rt^{-1/3})\,dt\\
&=3|R|\int_0^{|R|T^{-1/3}}\frac{\tanh^2s}{s^2}\,ds .
\end{aligned}
\]
The value at \(R=0\) is zero. The constant
\[
J=\int_0^\infty\frac{\tanh^2s}{s^2}\,ds
\]
is finite and strictly positive. For example, concavity of \(\tanh\) on the positive axis and \(\tanh s\le\min(s,1)\) give
\[
2\tanh^2(1)\le J\le2.
\]
Since \(\int_L^\infty s^{-2}\,ds=1/L\) and
\(\operatorname{sech}^2s\le4e^{-2s}\), for fixed \(T\) and \(|R|\to\infty\),
\[
I(R,T)=3J|R|-3T^{1/3}
 +O\!\left(\frac{T^{2/3}}{|R|}
 e^{-2|R|T^{-1/3}}\right).
\]
Thus an exact tail \(f_a(t)=c_at^{-2/3}\),
\(q_{ia}(t)=R_it^{-1/3}\), starting at a common time \(T\), contributes
\[
-\frac23\int_T^\infty f_a(t)\tanh^2q_{ia}(t)\,dt
=-2c_aJ|R_i|+2c_aT^{1/3}+o(1)
\]
to the limiting readout. This is a linear large-projection effect despite the bounded top activation.

A lower-bound version is sufficient: if, for every relevant row and every \(t\ge T\),
\[
f_a(t)\ge c_0t^{-2/3},\qquad
|q_{ia}(t)|\ge b|R_i|t^{-1/3},
\]
with common constants \(c_0,b,T>0\), then the magnitude of its negative contribution is at least \((2c_0/3)I(bR_i,T)\). A fixed positive contribution budget cannot compensate for arbitrarily large \(|R_i|\) under these uniform hypotheses.

The common onset is substantive. If the asymptotic formula begins only at a row-dependent time \(T(R)\), the displayed exact identity still applies with that time. The contribution remains of order \(|R|\) when \(T(R)=O(|R|^3)\). When \(T(R)\gg|R|^3\), expansion at zero instead gives
\[
I(R,T(R))
=3R^2T(R)^{-1/3}
 +O(R^4T(R)^{-1}).
\]
In particular \(T(R)=|R|^6\) yields a bounded integral. Row-by-row asymptotics, without control of this onset, do not imply unbounded negative heads. For an explicit illustration of this logical gap, choose a smooth cutoff \(\psi\) equal to zero on \((-\infty,1]\) and one on \([2,\infty)\), and set
\[
q_R(t)=Rt^{-1/3}\psi(t/|R|^6),\qquad |R|\ge1.
\]
Each row has the asserted eventual asymptotic, but its negative integral is at most \(I(R,|R|^6)\), uniformly bounded. This illustrative family is not claimed to solve the training equations.

### The positive-sample residual is integrable at each finite bounded endpoint

At fixed width, suppose all parameters converge to finite limits, \(f_3(t)\to Y>0\), and \(U_a(t)=O(t^{-1/3})\) for the zero-label samples \(a=1,2\). The top activation satisfies
\[
H_a=O(t^{-2/3}),\qquad D_{2,a}=O(t^{-1/3}),\qquad
f_a=O(t^{-2/3}).
\]
Here and below, these finite-dimensional bounds may depend on the width and the realized endpoint.

The readout term gives \(K_{33}\ge\|H_3\|_2^2/n\). Since \(w\) is bounded and \(H_3^\top w/n\to Y\), Cauchy--Schwarz implies \(K_{33}\ge\kappa>0\) eventually. In the formula for \(K_{3a}\), the readout contribution is \(O(t^{-2/3})\). The middle-layer contribution is also \(O(t^{-2/3})\): its two factors contain respectively \(U_a=O(t^{-1/3})\) and \(D_{2,a}=O(t^{-1/3})\). The first-layer cross contribution vanishes exactly because \(x_3^\top x_a=0\). Therefore
\[
K_{3a}=O(t^{-2/3}),\qquad
\dot r_3=-\frac23K_{33}r_3+O(t^{-4/3}).
\]
The integrating-factor formula now gives
\[
r_3(t)=O(t^{-4/3}),\qquad
\int_0^\infty|r_3(t)|\,dt<\infty.
\]
For completeness, after a sufficiently large fixed \(T\), the absolute value is bounded by an exponentially decaying initial term plus
\(\int_T^t e^{-2\kappa(t-s)/3}Cs^{-4/3}\,ds\).
Splitting the integral at \(t/2\) bounds its early part exponentially and its late part by \(C't^{-4/3}\).

Consequently, at every such fixed-width endpoint, the total positive-label contribution to any readout is bounded by
\[
\frac23\int_0^\infty (Y-f_3(t))_+\,dt<\infty,
\]
using \(0\le H_{i3}\le1\). The argument does not show that this bound is uniform in width, in the row-projection tail, or over a population of trajectories. That distinction is necessary for a Gaussian-tail contradiction.

### A precise conditional contradiction to copositivity

The following deterministic criterion separates the tail calculation from its missing probabilistic hypotheses. At an endpoint, let \(W_S\) be the active middle matrix and suppose
\[
\|W_S\|_{\rm op}\le R_W,\qquad w_i\le M_+\quad\hbox{for every }i,
\]
with \(M_+\ge0\). For one row \(v_i=(W_S)_{i,:}\), suppose
\(\|(v_i)_+\|_2^2\ge s>0\), where the positive part is componentwise. Testing
\(Q=W_S^\top\operatorname{diag}(w)W_S\) on the nonnegative unit vector
\(v=(v_i)_+/\|(v_i)_+\|_2\) gives
\[
v^\top Qv
\le M_+R_W^2+(w_i-M_+)s.
\]
Thus sufficiently negative \(w_i\) makes \(Q\) fail copositivity. The proof uses only
\((v_i^\top v)^2=\|(v_i)_+\|_2^2\) and the bound \(w_j\le M_+\) for the other rows.

Combine this with the integral calculation under the following uniform assumptions: the two zero predictions are nonnegative after a common time; the readouts at that time and the positive-label residual budget have a common upper bound; the lower tail bounds for \(f_a,q_{ia}\) above hold; and arbitrarily large \(|R_i|\) occur among rows whose positive-part leverage is at least a common \(s>0\). The head formula then yields \(w_i\le C-c|R_i|\), while all heads have a common upper bound. If \(R_W\) is also uniformly bounded, the endpoint cannot remain copositive.

This rules out a proposed endpoint package, not the endpoint asymptotics by themselves. In a fixed finite network all \(R_i\) are finite. In a growing-width family, each listed constant must be controlled uniformly. In an infinite-dimensional population, a readout tail proportional to a Gaussian projection still has a finite second moment; unbounded negative heads alone do not contradict a finite \(L^2\) endpoint. The row-leverage test is needed for the high-dimensional copositivity conclusion.

### Gaussian tails at initialization do not automatically survive training

For deterministic \(u,v\in\mathbb R^m\) with \(v\ne0\), and an initial row \(g\sim N(0,I_m/n)\),
\[
g^\top u
=\frac{u^\top v}{\|v\|_2^2}\,g^\top v+\sigma_\perp Z,
\qquad
\sigma_\perp^2=\frac1n
\left(\|u\|_2^2-\frac{(u^\top v)^2}{\|v\|_2^2}\right),
\]
where \(Z\sim N(0,1)\) is independent of \(g^\top v\).
If \(\sigma_\perp>0\), conditioning the positive-sample projection \(g^\top v\) to be arbitrarily small leaves an unbounded zero-sample projection. This applies initially after conditioning on first-layer features, because the initial middle matrix is independent of them. For any fixed tail threshold with positive conditional probability, independent initial rows supply such rows with probability tending to one.

It does not apply to \(W_\infty u_a\): both \(W_\infty\) and \(u_a\) depend on the same training process. An endpoint use requires a proved surviving conditionally Gaussian direction, or a different proved tail-preservation statement.

Even an arbitrarily small operator-norm displacement is insufficient to preserve the unbounded projection support. Fix deterministic \(u_n\) with
\(\|u_n\|_2^2/n=\sigma^2>0\), let \(q=W_0u_n\), and define componentwise clipping at a level \(M>0\). The rank-one perturbation
\[
\Delta W=
\frac{(\operatorname{clip}_M(q)-q)u_n^\top}{\|u_n\|_2^2}
\]
satisfies
\[
(W_0+\Delta W)u_n=\operatorname{clip}_M(q),\qquad
\|\Delta W\|_{\rm op}
=\frac{\|\operatorname{clip}_M(q)-q\|_2}{\|u_n\|_2}.
\]
Since the coordinates of \(q\) are independent \(N(0,\sigma^2)\), the law of large numbers gives
\[
\|\Delta W\|_{\rm op}
\longrightarrow
\frac{\bigl(\mathbb E(|Z_\sigma|-M)_+^2\bigr)^{1/2}}{\sigma},
\qquad Z_\sigma\sim N(0,\sigma^2).
\]
The limiting norm can be made arbitrarily small by taking a large fixed \(M\), while every new projection is bounded by \(M\). Moreover, the row displacement is
\(|(|q_i|-M)_+|/\|u_n\|_2\), whose maximum tends to zero in probability: a Gaussian union bound gives
\(\max_i|q_i|=O_{\mathbb P}(\sqrt{\log n})\).
Thus neither small operator-norm movement nor uniformly vanishing row-norm movement excludes removal of the projection tail. This matrix construction is an obstruction to that inference, not a claimed gradient-flow trajectory.

### Audit conclusion

The exact integral validates a real large-projection risk for the proposed polynomial, copositive endpoint. The positive-sample residual is integrable at every finite bounded endpoint with the stated collapse rate. A rigorous Gaussian contradiction nevertheless still needs both a uniform-in-tail asymptotic onset and a tail-preservation mechanism for the trained middle matrix and learned profile. Small norm displacement, initial Gaussian full support, and rowwise asymptotic statements do not supply either missing assertion. No unconditional negative or universal positive result is obtained in this round.
