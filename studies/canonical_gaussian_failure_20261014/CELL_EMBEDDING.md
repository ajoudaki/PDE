# Scalar cell encoding in the dense three-sample model

This scoped theoretical note examines whether the scalar moment-curve cell mechanism in the assignment embeds exactly in the fully trained dense network. The conclusion is an obstruction to that embedding, together with one surviving exact cell geometry. It is not a theorem excluding positive terminal loss, corner collapse, or divergence of the readout in the dense model.

Scientific inputs: the supervisor's self-contained assignment and clarification, and the maintained notation contract `docs/notation.qmd`. No study history, other study, external source, or experiment was used. Required process, proof, conjecture-audit, and notation instructions were read. The arguments below were checked algebraically by the author; they have not received an independent review or promotion review.

## Model and exact flow

Let \(x_1,x_2,x_3\in\mathbb R^3\) have Euclidean norm one, with no two equal or antipodal, and let \(y\in\mathbb R^3\) be the labels. The width is \(n\). The first matrix is \(A\in\mathbb R^{n\times3}\), the second is \(W\in\mathbb R^{n\times n}\), and the stored readout is \(w\in\mathbb R^n\). Define

\[
u_{ja}=A_jx_a,\qquad h_{ja}=\phi_1(u_{ja}),\qquad
v_{ka}=\sum_jW_{kj}h_{ja},\qquad
f_a=\frac1n\sum_kw_k\phi_2(v_{ka}),\qquad r_a=f_a-y_a.
\]

Here \(A_j\) is row \(j\), and \(j,k\) index neurons while \(a,b\) index samples. The loss is exactly

\[
\mathcal L=\frac13\sum_{a=1}^3r_a^2.
\]

The block mobilities are \((n,1,n)\), so physical-time gradient flow is

\[
\begin{aligned}
\dot w_k&=-\frac23\sum_a r_a\phi_2(v_{ka}),\\
\dot W_{kj}&=-\frac{2}{3n}w_k\sum_a r_a\phi_2'(v_{ka})h_{ja},\\
\dot A_j&=-\frac23\sum_a r_a\phi_1'(u_{ja})
 \left(\sum_kW_{kj}w_k\phi_2'(v_{ka})\right)x_a^\top.
\end{aligned}
\]

The initialization is \(A_{ji}(0)\sim\mathcal N(0,1)\), \(W_{kj}(0)\sim\mathcal N(0,1/n)\), independently, and \(w(0)=0\). Had one instead used the half-loss \(\widetilde{\mathcal L}=\|r\|^2/6\), its solution at time \(2t\) would equal this solution at time \(t\). No such rescaling is used below.

## The activation identity is admissible

Write \(d=\log2\), and define

\[
\phi(z)=\sin^2(\pi z/d)e^{-e^z},\qquad
g(z)=\sin^2(\pi z/d),\qquad s(z)=e^{-e^z}.
\]

Periodicity of \(g\) and \(e^{z+d}=2e^z\) give the exact identity

\[
\bigl(\phi(z),\phi(z+d),\phi(z+2d)\bigr)
=g(z)\bigl(s(z),s(z)^2,s(z)^4\bigr).
\]

The function is entire. On any closed strip \(\lvert\operatorname{Im}z\rvert\le\rho<\pi/2\), every derivative is bounded. Indeed, derivatives of the trigonometric factor are bounded on that strip, and each derivative of \(e^{-e^z}\) is a polynomial in \(e^z\) times \(e^{-e^z}\). With \(t=e^{\operatorname{Re}z}>0\), its modulus is bounded by a finite sum of terms \(C t^q e^{-t\cos\rho}\), each uniformly bounded on \(t>0\). On the real axis the zeros are exactly \(q=kd\), \(k\in\mathbb Z\), and

\[
\phi(q+\varepsilon)
=\frac{\pi^2}{d^2}e^{-e^q}\varepsilon^2+O(\varepsilon^3).
\]

Thus the scalar encoding and its double zeros satisfy the requested regularity. The obstruction is geometric and dynamical.

## Gaussian initialization does not lie on the encoding

Set \(G_{ab}=x_a^\top x_b\). A first-layer row \(u_j=(u_{j1},u_{j2},u_{j3})\) is a centered Gaussian on the linear subspace

\[
S=\{(a^\top x_1,a^\top x_2,a^\top x_3):a\in\mathbb R^3\}.
\]

Its dimension \(r=\operatorname{rank}G\) is at least two. Consequently, any fixed affine line has probability zero under this law. In particular, imposing \(u_j=(z,z+d,z+2d)\) is a zero-probability restriction.

There is a stronger first-layer obstruction when \(r=2\). In that case \(\boldsymbol 1=(1,1,1)\notin S\). To prove it, suppose \(a^\top x_b=1\) for all three inputs. Project \(a\) onto their two-dimensional span. Within that plane, the three unit vectors would lie on the intersection of a circle with the line \(a^\top x=1\). A line meets a circle in at most two points, contradicting distinctness. Hence every affine line parallel to \(\boldsymbol1\), including the proposed shifted line, meets \(S\) in at most one point. It cannot even be an invariant one-dimensional first-layer family for these rank-two unit inputs.

At the second layer, nonlinear first features remove the input rank-two restriction altogether.

**Claim.** Suppose \(\phi_1\) is nonaffine and real analytic on \(\mathbb R\). For \(n\ge3\), the \(n\times3\) matrix \(H=(h_{ja}(0))\) has rank three almost surely. Conditional on \(A(0)\), the second-layer rows are independent centered Gaussians with positive-definite covariance

\[
Q_1=\frac1n H^\top H.
\]

**Proof.** The three functions \(a\mapsto\phi_1(a^\top x_b)\) are linearly independent. Otherwise a nonzero vector \(c\in\mathbb R^3\) would satisfy

\[
\sum_b c_b\phi_1(a^\top x_b)=0\quad\text{for every }a\in\mathbb R^3.
\]

Because \(\phi_1\) is analytic and nonaffine, its Taylor series at zero has a nonzero coefficient of some degree \(k\ge2\). Comparing homogeneous terms yields \(\sum_b c_b x_b^{\otimes k}=0\). Fix \(b\). For the other two indices \(b_1,b_2\), choose vectors \(p_1,p_2\) with \(p_i^\top x_{b_i}=0\) and \(p_i^\top x_b\ne0\). This is possible because the inputs are pairwise nonparallel. Contract the tensor identity against \(p_1\otimes p_2\otimes x_b^{\otimes(k-2)}\). Both unwanted terms vanish and the remaining term is

\[
c_b(p_1^\top x_b)(p_2^\top x_b)\|x_b\|^{2(k-2)}=0.
\]

Thus \(c_b=0\), for each \(b\), a contradiction.

The evaluation vectors \((\phi_1(a^\top x_b))_{b=1}^3\) therefore span \(\mathbb R^3\). Three such vectors have nonzero determinant. The determinant formed from the first three Gaussian rows of \(A\) is a nonzero real-analytic function of their nine entries, and hence vanishes on a Lebesgue-null set. For completeness, this analytic zero-set fact follows by induction on dimension: in one dimension zeros are discrete; in higher dimensions choose a fixed coordinate slice on which the function is not identically zero, discard the null set where that slice vanishes, and apply the one-dimensional fact to each remaining coordinate line, followed by Fubini. The Gaussian law has a density, proving the rank assertion. Conditional Gaussianity and the covariance formula follow directly by applying each independent Gaussian row of \(W\) to \(H\). ∎

Thus even with rank-two input data, every second-layer preactivation triple has full three-dimensional support almost surely. A prescribed shifted line, affine plane, or proper real-analytic constraint has conditional probability zero. Applying a componentwise nonconstant analytic \(\phi_2\) also cannot force an exact moment-curve relation on an open set: wherever the three derivatives are nonzero, its coordinatewise Jacobian has rank three.

## Common zero sets cannot form the scalar cell walls

Let \(Z=\{z\in\mathbb R:\phi(z)=0\}\) for a nonzero real-analytic scalar activation. The set \(Z\) is locally finite. The first-layer row has all three features zero precisely on \(S\cap Z^3\), a locally finite set in its \(r\)-dimensional sample-preactivation space. Since \(r\ge2\), these points do not separate that space into intervals or cells. Locally one can pass around any such point; globally a polygonal path between two nonzero points can be perturbed to avoid the finitely many zero points in its compact range. In the first-weight row space the corresponding sets have codimension \(r\), with the irrelevant null directions carried along.

For a second-layer row at a state where \(H\) has rank three, \(W_k\mapsto v_k=W_kH\) is onto \(\mathbb R^3\). Its common-zero preimage therefore has codimension three. It is again not a codimension-one wall.

This defeats the direct scalar argument in which every boundary simultaneously kills the whole feature vector and its derivative, so that a common scalar factor both traps the neuron and enforces a prescribed changing direction. Individual coordinate-zero surfaces can be walls, but they kill only one sample coordinate. A simultaneous corner limit remains possible; it is a distinct dynamical problem.

## Which individual faces are actually invariant?

Differentiating the first preactivations gives

\[
\dot u_{ja}=-\frac23\sum_bG_{ab}r_b\phi_1'(u_{jb})
 \sum_kW_{kj}w_k\phi_2'(v_{kb}).
\]

At \(u_{ja}=q\) with \(\phi_1'(q)=0\), the \(b=a\) term disappears. Terms from correlated samples remain. Hence a zero of \(\phi_1'\) does not, by itself, make a first-layer coordinate face invariant for general correlated inputs.

There is a valid surviving case. If the three inputs are orthogonal, then \(G=I_3\), and each equation has the factor \(\phi_1'(u_{ja})\). Every hyperplane \(u_{ja}=q\) at a zero of \(\phi_1'\) is invariant by uniqueness of the smooth ODE. In particular, using the activation above as \(\phi_1\), every coordinate stays in its initial interval \((kd,(k+1)d)\) for every finite time for which the solution exists. No weights are tied or frozen to obtain this fact. Different neurons may use different cells; the statement holds almost surely at initialization without conditioning all neurons into one chosen bounded cell.

The second-layer preactivations have a different evolution. Define the current first-feature Gram \(Q_{1,ab}=n^{-1}\sum_jh_{ja}h_{jb}\). Direct substitution of both \(\dot W\) and \(\dot A\) gives

\[
\begin{aligned}
\dot v_{ka}=-\frac23\sum_{l,b}
\left[
\mathbf1_{k=l}Q_{1,ab}
+G_{ab}\sum_jW_{kj}W_{lj}\phi_1'(u_{ja})\phi_1'(u_{jb})
\right]
w_l r_b\phi_2'(v_{lb}).
\end{aligned}
\]

The first term is movement of the second-layer row; the second is movement of the first-layer features. At \(v_{ka}=q\) with \(\phi_2'(q)=0\), only the source \(l=k,b=a\) is automatically removed. Other samples and other neurons generally move this coordinate across its face. Even orthogonal original inputs do not remove the cross-sample \(Q_{1,ab}\) term, and do not remove same-sample coupling between different neurons through moving first features.

This is more than absence of an invariance proof for the proposed activation. A coordinate face at \(v_{ka}=0\) is not invariant in general. For example, choose a first-feature matrix of rank three with \(Q_{1,ab}>0\), where \(b\ne a\) and \(y_b\ne0\). Such matrices exist for a nonaffine analytic \(\phi_1\); in particular \(Q_{1,ab}>0\) is automatic away from zeros for the nonnegative activation above. Set all rows of \(W\) except row \(k\) to zero, and choose its remaining row so that \(v_k=\delta e_b\). This row is \(O(\delta)\) because \(H\) has rank three. Set \(w_k=\varepsilon\ne0\), all other heads to zero. For the proposed \(\phi_2\), both \(\phi_2(0)\) and \(\phi_2'(0)\) vanish, while \(\phi_2''(0)>0\). The displayed equation yields

\[
\dot v_{ka}
=\frac23\varepsilon y_b Q_{1,ab}\phi_2''(0)\delta
+O(\varepsilon\delta^2)+O(\varepsilon^2\delta^3),
\]

with fixed nonzero \(\varepsilon\) and \(\delta\to0\). The contribution from moving first features is only \(O(\varepsilon\delta^3)\). Thus the face has nonzero normal velocity for sufficiently small nonzero \(\delta\). This is a counterexample to invariance of that full coordinate face, not a claim that this state lies on a particular zero-head trajectory. At initialization every hidden velocity is zero because \(w(0)=0\); that instantaneous fact does not produce an invariant face once the readout starts moving.

## Corner directions and width-uniform probability

Suppose three independently variable preactivations approach a zero triple \(q_a\in d\mathbb Z\) of the proposed activation. With \(\varepsilon_a=v_a-q_a\),

\[
\bigl(\phi(v_a)\bigr)_{a=1}^3
=\bigl(c_a\varepsilon_a^2+O(\varepsilon_a^3)\bigr)_{a=1}^3,
\qquad c_a=\frac{\pi^2}{d^2}e^{-e^{q_a}}>0.
\]

These local directions fill the positive orthant: for any \(p_a>0\), choose \(\varepsilon_a=t\sqrt{p_a/c_a}\), giving \(t^{-2}(\phi(v_a))_a\to p\). Coordinate-axis and boundary directions follow by letting some distances vanish faster. The same observation applies to first-layer invariant boxes for orthogonal inputs. A corner itself therefore imposes no moment-curve restriction on the limiting feature direction. Any fixed ratios or one-dimensional projective curve would need to be produced by the coupled dynamics.

There is also a width obstruction to imposing a proper direction restriction on every initial second-layer row. Let \(D\subset\mathbb R^3\) be a fixed measurable preactivation region whose complement contains a nonempty open set. Conditional on \(A\), the probability that all \(n\) second-layer rows belong to \(D\) is

\[
q(Q_1)^n,\qquad q(Q)=\mathbb P\{\mathcal N(0,Q)\in D\}.
\]

The entries of \(Q_1\) obey the law of large numbers and converge to the positive-definite population Gram proved above, provided \(\phi_1\) has finite Gaussian second moment (in particular, for bounded \(\phi_1\), or bounded first derivative). Choose a closed ball in the complement of \(D\). Its Gaussian probability has a positive lower bound as \(Q_1\) approaches that limit, by the explicit positive Gaussian density and convergence of its parameters on the compact ball. Thus \(q(Q_1)\le1-c\) eventually, for a fixed \(c>0\), and the unconditional probability tends to zero. One can justify this directly by coupling the first-layer rows as one infinite iid sequence and applying bounded convergence.

The required shifted relation has probability zero already at each width. A fixed positive-width tube or a proper ordering cone need not have zero probability for one row, but requiring every row to satisfy it has probability tending to zero. This does not exclude a successful argument using a fixed positive fraction of rows, attraction from outside the tube, or cells chosen separately for each neuron.

For a further concrete limitation, if \(\phi_2\ge0\), has a real zero, and is nonconstant, its full-support three-coordinate Gaussian image contains feature vectors arbitrarily close to each positive coordinate axis. For mixed-sign labels, both signs of \(y^\top\phi_2(v_k)\) therefore occur with positive probability. The preceding conditional independence argument shows that both signs of the initial readout velocity occur with probability tending to one. A proof that requires every head to start growing with the same sign cannot use only such a global feature-sign restriction for mixed-sign labels.

## Exact outcome and remaining obligation

The scalar activation encoding is valid. Its exact affine-line realization has zero Gaussian probability, and at rank-two unit-input geometry its first-layer line is not an available family at all. Common zeros in the unconstrained dense geometry have codimension at least two and cannot supply the scalar cell walls. Second-layer coordinate faces are generally crossed by the full gradient flow. Orthogonal inputs do permit exact invariant first-layer boxes, but their corner directions span the positive orthant rather than the prescribed scalar curve.

These results reject the direct transfer of the supplied one-parameter mechanism. They do not exclude a full-dimensional invariant basin, asymptotic synchronization, collective rank collapse, or an unbounded trajectory with positive terminal loss. Establishing such a substitute requires a new result for the full coupled system: a region reached with probability bounded below uniformly in width; invariance or a substitute trapping estimate; simultaneous control of all feature directions and diverging readouts; and a positive lower bound on the terminal loss compatible with realizability and the specified positive-definite initial feature covariance. No such result is established in this note.

## Redirected question: can initial rank force eventual fitting?

The supervisor subsequently redirected the main research effort toward disproving the proposed positive-loss conjecture. The following results concern that direction. They apply to arbitrary admissible nonaffine analytic \(\phi_1\) and nonconstant analytic \(\phi_2\), including activations with critical points. They do not assume bounded trajectories, frozen layers, or a prescribed limiting feature direction.

### Exact rank persistence at almost every finite time

Let \(H_2(t)=(\phi_2(v_{ka}(t)))_{k,a}\). For \(n\ge3\), this matrix also has rank three almost surely at initialization. Conditional on the first-layer weights, the triples \(v_k(0)\) have a nonsingular Gaussian density by the preceding rank lemma. The set of vectors

\[
\{(\phi_2(z_1),\phi_2(z_2),\phi_2(z_3)):z\in\mathbb R^3\}
\]

spans \(\mathbb R^3\): choose two distinct values \(c,d\) in the interval \(\phi_2(\mathbb R)\). The three vectors obtained by placing \(c\) in one coordinate and \(d\) in the other two have determinant \((c-d)^2(c+2d)\), which is nonzero for a suitable choice because a nondegenerate interval is not constrained by \(c+2d=0\). The determinant of the first three feature rows is therefore a nonzero analytic function of nine preactivations. Its zero set has probability zero by the analytic zero-set argument already given.

For each fixed width, the gradient flow exists for every finite time. Indeed its exact energy identity is

\[
\int_0^T\left(
\frac{\|\dot A\|_F^2}{n}
+\|\dot W\|_F^2
+\frac{\|\dot w\|_2^2}{n}\right)dt
=\mathcal L(0)-\mathcal L(T)\le\mathcal L(0).
\]

Cauchy--Schwarz bounds displacement in this weighted Euclidean metric by \(\sqrt{T\mathcal L(0)}\). Thus no finite-time parameter blow-up is possible. If a maximal existence time were finite, the same estimate on short terminal intervals would give a finite parameter limit there; local smooth ODE existence would extend the solution, a contradiction.

The solution is real analytic in physical time. One can see this without an additional global hypothesis: near each finite real state the strip-holomorphic activations make the finite-dimensional vector field holomorphic in a complex neighborhood. On a sufficiently small complex-time disk, Picard iteration is a contraction inside that neighborhood; its iterates are holomorphic and converge uniformly, giving a holomorphic solution. These local constructions agree with the real solution by uniqueness.

Fix the minor formed by the first three rows of \(H_2(t)\). It is analytic in time and is nonzero at time zero almost surely. Its zeros are therefore isolated, with only finitely many on each compact time interval. Consequently

\[
\operatorname{rank}H_2(t)=3
\quad\text{outside a discrete subset of finite times, almost surely.}
\]

The same statement holds for \(H(t)\), by its initial rank lemma. Neither assertion gives a positive lower singular-value bound as \(t\to\infty\). The argument also does not assert that the rank actually drops at any of the exceptional times: a different minor could remain nonzero there.

### The precise all-time condition still needed

Let \(\theta=(A,W,w)\) denote all parameters, let \(J\) be the \(3\times\dim(\theta)\) Jacobian of \(f=(f_a)_a\), and let \(M\) be the diagonal block mobility matrix, equal to \(nI,I,nI\) on the three blocks. Define the actual tangent matrix

\[
K(t)=J(t)M J(t)^\top,\qquad
Q_2(t)=\frac1nH_2(t)^\top H_2(t).
\]

Both are positive semidefinite, and the readout block gives \(K(t)\succeq Q_2(t)\). The residual equation and loss identity are exactly

\[
\dot r=-\frac23Kr,\qquad
\dot{\mathcal L}=-\frac49r^\top Kr.
\]

In particular, if

\[
\int_0^\infty\lambda_{\min}(Q_2(t))\,dt=\infty,
\]

then \(\mathcal L(t)\to0\), since

\[
\mathcal L(T)\le\mathcal L(0)
\exp\!\left[-\frac43\int_0^T\lambda_{\min}(Q_2(t))dt\right].
\]

Conversely, positive terminal loss \(\mathcal L_\infty>0\) requires

\[
\int_0^\infty\lambda_{\min}(Q_2(t))dt
\le\frac{3\bigl(\mathcal L(0)-\mathcal L_\infty\bigr)}{4\mathcal L_\infty}<\infty.
\]

It also requires integrability of the stronger, actual residual-direction quantity \(r^\top Kr/\|r\|_2^2\). The first conclusion follows by integrating the loss identity and using \(r^\top Kr\ge3\mathcal L_\infty\lambda_{\min}(Q_2)\); the second follows in the same way. Thus the necessary degeneration is directional as well as spectral.

Initial positive definiteness and analytic finite-time rank do not contradict these integrability conditions. A positive analytic function can have finite integral on \([0,\infty)\). If \(y\ne0\), the full residual cannot become zero in finite time because a fitting state is an equilibrium and local uniqueness forbids reaching it from a different state. Hence the preceding rank statement implies strictly decreasing loss except possibly at a discrete set of finite times, yet still does not exclude a positive limiting loss.

### Critical-point restrictions, without assuming that a limit exists

At any finite critical point with residual \(r\ne0\), readout stationarity requires

\[
H_2r=0.
\]

Thus \(H_2\) has rank at most two. If in addition \(H\) has rank three, second-layer stationarity requires, for every neuron \(k\),

\[
w_k H\bigl(r\odot\phi_2'(v_k)\bigr)=0,
\quad\text{hence}\quad
w_k r_a\phi_2'(v_{ka})=0\quad\text{for every }a.
\]

Every active head \(w_k\ne0\) must therefore place each sample with nonzero residual at a critical point of the scalar activation. This condition permits critical activations; it does not discard them as a genericity exception.

There is an exact strict-saddle test for inactive heads. Suppose \(w_k=0\) and \(q=r\odot\phi_2'(v_k)\ne0\), while \(H\) has rank three. Choose a row perturbation \(\Delta W_k\) so that \(\Delta W_kH=q\), which is possible by full rank. Restrict the Hessian to a readout perturbation \(\Delta w_k=\alpha\) and a row perturbation \(\beta\Delta W_k\), leaving other parameters fixed. The restricted quadratic form is

\[
\frac{2}{3n^2}\|\phi_2(v_k)\|_2^2\alpha^2
+\frac{4}{3n}\|q\|_2^2\alpha\beta.
\]

There is no \(\beta^2\) term because \(w_k=0\). Since the cross coefficient is nonzero, this form takes negative values. Such a critical point is a strict saddle.

For an active head and a sample with \(r_a\ne0\), full rank of \(H\) allows varying only \(v_{ka}\) using \(W_k\). Since \(\phi_2'(v_{ka})=0\), the Hessian in that direction equals

\[
\frac{2}{3n}w_kr_a\phi_2''(v_{ka}).
\]

It is a strict saddle whenever this expression is negative. More generally, if the scalar critical point is degenerate, a local minimum still requires \(\phi_2(v_{ka})\) to be a local minimum of \(\phi_2\) when \(w_kr_a>0\), and a local maximum when \(w_kr_a<0\). To verify the latter assertion, a change \(\Delta\phi\) in that one activation changes the loss by exactly

\[
\frac{2}{3n}r_aw_k\Delta\phi
+\frac{w_k^2}{3n^2}(\Delta\phi)^2.
\]

Any arbitrarily small \(\Delta\phi\) with the opposite sign to \(r_aw_k\) decreases the loss. This necessary condition covers higher-order extrema and excludes a stationary inflection point at an active residual coordinate.

As one conditional simplification, if \(\phi_2'\) has no real zeros and \(H\) has rank three at a critical point, then nonzero residual forces every head to be zero. Such a point has \(f=0\) and loss \(\mathcal L(0)\). It cannot be an accumulation point of a nontrivial zero-head trajectory because that trajectory already has strictly smaller loss at every positive time. This observation applies only when both stated conditions hold; it does not cover arbitrary admissible critical activations or rank collapse of \(H\).

### What the Gaussian slice does and does not exclude

If a trajectory is bounded, its gradient tends to zero. On its compact parameter range the Hessian is bounded, so the gradient along the trajectory is uniformly continuous. The energy identity makes its squared norm integrable, because the mobility matrix is positive definite at each fixed width. A uniformly continuous nonnegative function with finite integral tends to zero: otherwise infinitely many fixed-height disjoint time intervals would give an infinite integral. Every accumulation point is therefore critical. If its terminal loss is positive, all such points obey the rank and criticality restrictions above. Moreover, on a bounded trajectory \(\lambda_{\min}(Q_2(t))\) is uniformly continuous; its finite integral then implies that it tends to zero.

For unbounded trajectories, the energy identity still holds and rules out finite-time blow-up, but supplies no compact limiting point. The integral obstruction remains valid, while a claim that \(\lambda_{\min}(Q_2(t))\to0\) would require further control. It does imply \(\liminf_{t\to\infty}\lambda_{\min}(Q_2(t))=0\).

None of these arguments proves that Gaussian zero-head initialization avoids bad limiting sets. The initial law has a density only on the slice \(w=0\); it is singular in the full parameter space. Even a theorem asserting avoidance of strict saddles under a full-dimensional random initialization would require an additional transversality argument on this particular slice. Here the critical-point tests also leave higher-order saddles, scalar-extremum configurations, rank-deficient first features, and escape to infinity. Analyticity does not turn their possible attraction sets into null sets automatically.

The strongest proved anti-failure statement in this note is therefore: the actual flow is global, starts with both sample-feature matrices full rank almost surely, and retains that rank outside isolated finite times; positive terminal loss can occur only with an integrable corrective tangent strength, and any bounded bad accumulation point must satisfy the explicit degeneracy and scalar-criticality conditions above. A universal theorem that the corrective strength has divergent time integral, or that all these bad sets have vanishing probability as width grows, remains open here.

## Audit of initial hidden-feature motion

The supervisor supplied an additional proposed argument for automatic hidden motion. The following verifies it, including its normalization and its finite-width scope. Assume \(y\ne0\), \(n\ge3\), \(\phi_1\) nonaffine analytic and \(\phi_2\) nonconstant analytic, as above. All initial statements below hold almost surely under the stated Gaussian law.

Set \(\kappa=2/3\), and regard

\[
F(A,W)=\frac12\|H_2(A,W)y\|_2^2
\]

as a scalar function of hidden parameters. Zero readout gives \(\dot A(0)=\dot W(0)=0\). Differentiating the exact flow once more, all terms containing \(w(0)\) disappear and only \(\dot w(0)\) remains. Consequently,

\[
\dot w(0)=\kappa H_2(0)y,\qquad
\ddot A(0)=\kappa^2\nabla_A F(A(0),W(0)),\qquad
\ddot W(0)=\frac{\kappa^2}{n}\nabla_W F(A(0),W(0)).
\]

The factor \(1/n\) belongs only in the last formula. It comes from the stored readout normalization and the second-matrix mobility.

### Nonzero first-layer acceleration

The analytic function \(F\) is not independent of \(A\). To prove this, choose a matrix \(W\) with exactly one potentially nonzero entry, equal to a scalar \(v\), and vary the corresponding first-layer row \(a\). Only one second-layer row then depends on \(a\), through

\[
c_v(a)=\sum_{b=1}^3 y_b\phi_2\bigl(v\phi_1(a^\top x_b)\bigr).
\]

Let \(k\ge1\) be the first nonconstant Taylor degree of \(\phi_2\) at zero. The coefficient of \(v^k\) in \(c_v(a)\) is a nonzero multiple of

\[
\sum_b y_b\psi(a^\top x_b),\qquad \psi(t)=\phi_1(t)^k.
\]

The function \(\psi\) is nonaffine. For \(k=1\) this is assumed. For \(k\ge2\), if \(\psi(t)=\alpha t+\beta\) with \(\alpha\ne0\), its simple real zero would have to be a zero of \(\phi_1^k\), whose analytic multiplicity is divisible by \(k\), a contradiction. If \(\alpha=0\), continuity forces \(\phi_1\) to be constant, also a contradiction.

Ridge independence modulo constants now follows from the same tensor argument as before: if \(\sum_by_b\psi(a^\top x_b)\) were constant, any nonzero Taylor coefficient of \(\psi\) of degree at least two would imply \(\sum_b y_bx_b^{\otimes l}=0\), and the separating contraction would give \(y=0\). Therefore \(c_v(a)\) is nonconstant in \(a\) for some \(v\). More explicitly, select two rows for which that Taylor coefficient differs; their difference is a nonzero analytic function of \(v\), so is nonzero for some sufficiently small \(v\). A continuous nonconstant real function cannot have constant square on the connected space \(\mathbb R^3\). Thus

\[
F=\frac12c_v(a)^2
+\frac{n-1}{2}\phi_2(0)^2\left(\sum_b y_b\right)^2
\]

is nonconstant in \(a\) for that choice of \(W\).

At least one component of \(\nabla_A F\) is consequently a nonzero real-analytic function on the full \((A,W)\) space. Its zero set has Lebesgue measure zero, so \(\nabla_A F\ne0\) almost surely under the full Gaussian density of \((A(0),W(0))\). Moreover, \(\phi_1'(u_{ja}(0))\ne0\) for all finitely many \((j,a)\) almost surely: \(\phi_1'\) is analytic and not identically zero, its real zeros are discrete, and each initial preactivation has a nonsingular one-dimensional Gaussian law.

Each row of \(\ddot A(0)\) lies in \(\operatorname{span}\{x_1,x_2,x_3\}\). A nonzero vector in this span cannot be orthogonal to all the \(x_a\). Hence \(\ddot A(0)\ne0\) implies some \(\ddot u_{ja}(0)\ne0\). Since initial hidden velocities vanish,

\[
\ddot h_{ja}(0)=\phi_1'(u_{ja}(0))\ddot u_{ja}(0),
\]

and the first-layer feature matrix has nonzero second derivative almost surely.

### Nonzero second-layer acceleration

Write \(\zeta=(A,W)\), and let \(D H_2\) be the derivative of the map \(\zeta\mapsto H_2\), using the Frobenius inner product on its matrix-valued range. Define \(B=(H_2y)y^\top\) at initialization. The chain rule gives \(\nabla_\zeta F=(D H_2)^\top B\). Since \(\dot\zeta(0)=0\),

\[
\ddot H_2(0)=\kappa^2 D H_2
\begin{pmatrix}I&0\\0&n^{-1}I\end{pmatrix}
(D H_2)^\top B.
\]

The derivative restricted to \(W\) is onto the space of \(n\times3\) matrices. Indeed,

\[
(D_W H_2[\Delta W])_{ka}
=\phi_2'(v_{ka})(\Delta W H)_{ka}.
\]

The matrix \(H\) has rank three, and all finitely many \(\phi_2'(v_{ka}(0))\) are nonzero almost surely. The latter follows from the conditional nonsingular Gaussian law and the discrete zero set of the nonzero analytic function \(\phi_2'\). Each row \(\Delta W_k H\) can therefore be prescribed arbitrarily, and then the componentwise derivative factors can be divided out.

The positive mobility Gram in the formula for \(\ddot H_2\) is consequently positive definite on that matrix space. Also \(B\ne0\), since \(y\ne0\) and \(H_2\) has rank three. Thus \(\ddot H_2(0)\ne0\). In fact \(\nabla_WF\ne0\) as well: choose any \(k\) with \((H_2y)_k\ne0\), and use injectivity of \(q\mapsto Hq\) on \(q=y\odot\phi_2'(v_k)\ne0\).

Both hidden feature matrices therefore differ from their initial values at every sufficiently small positive time, with a realization-dependent interval, by their nonzero quadratic Taylor terms. This establishes genuine motion for every fixed finite width almost surely. It does **not** establish a width-uniform lower bound on normalized motion at a fixed deterministic time; that stronger interpretation would require a separate quantitative argument. Under the finite-width meaning, initial descent and motion at both hidden layers need not be added as separate probabilistic conditions: only the terminal-loss issue remains unresolved.
