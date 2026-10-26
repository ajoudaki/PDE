# Scope of the partially homogeneous population obstruction

**Conclusion.** Zero readouts and full parameter support can rule out a convergent suboptimal population limit, but boundedness, smoothness, and nonpolynomiality alone do not imply zero terminal loss. One must distinguish optimality in the fixed feature dictionary from realizability, verify the boundary and convergence hypotheses of the cited theorem, and distinguish a bounded limiting measure from uniformly bounded trajectories. A converging shared parameter admits a conditional extension described below. None of these statements rules out a positive finite-width loss floor that tends to zero with width.

The only scientific inputs used here are the assignment and [Chizat–Bach, arXiv:1805.09545v2](https://arxiv.org/pdf/1805.09545v2), dated 29 October 2018. The relevant assumptions, Theorem 3.5, the partially homogeneous escape and support arguments in Appendices C.2–C.4, the convergence discussion in C.5, and the sigmoid qualification in D.3 were read. The canonical-notation and rigorous-proof skills were applied. No other study reports or experiments were used. The extensions proved below are derivations for the unregularized model, not claims that the paper states those extensions.

## Model and the precise fixed-dictionary conclusion

For a finite training set, let \(\varphi:\Theta\to\mathbb R^m\) be the vector of feature values, where \(\theta\in\Theta\subseteq\mathbb R^p\) is a trainable particle parameter. A population is a probability measure \(\mu_t\) on \(\mathbb R\times\Theta\), with scalar readout \(w\). Define
\[
f_t=\int w\varphi(\theta)\,d\mu_t(w,\theta),\qquad
r_t=f_t-y,\qquad
\mathcal L(\mu_t)=\tfrac12\|r_t\|^2.
\tag{1}
\]
The fixed dictionary means that the map \(\varphi\) does not change with time; both \(w\) and \(\theta\) still train. With unit particle mobilities, the exact characteristic equations are
\[
g_t(\theta)=r_t^\top\varphi(\theta),\qquad
\dot w=-g_t(\theta),\qquad
\dot\theta=-w\nabla g_t(\theta).
\tag{2}
\]
A common positive time factor changes neither the conclusion nor its proof. Different fixed positive mobilities require the corresponding factors in the characteristic equations; they must not be silently identified with a different neural-network scaling.

The paper applies to the lift \(\Phi(w,\theta)=w\varphi(\theta)\). Its optional regularizer can be set to zero, as required for (1). The initial measure of interest is
\[
\mu_0=\delta_0\otimes\rho,\qquad
\operatorname{supp}\rho=\Theta,\qquad \mu_0\in\mathcal P_2.
\tag{3}
\]
Its support is the entire zero-readout sheet. Every continuous path from \(w=-r_0\) to \(w=r_0\) crosses that sheet. Thus (3) verifies the theorem's separating-support condition, even though every initial readout vanishes.

The source theorem is conditional: bounded differentiable dictionary and Lipschitz differential; smooth convex loss; dense regular values of the relevant scalar correlations; Neumann conditions on a bounded convex parameter domain, or uniform \(C^1\) radial limits with the analogous regularity at infinity on \(\mathbb R^p\); separating initial support; and convergence in \(W_2\). Under these hypotheses the population limit is globally optimal. The appendix supplies a projected-measure version, but convergence is still assumed. The sigmoid example explicitly retains its boundary hypothesis. See [Assumptions 3.4, Theorem 3.5, Theorem C.17, and Proposition 4.2](https://arxiv.org/pdf/1805.09545v2).

In the unregularized specialization, the correlations in this list are \(q_v(\theta)=v^\top\varphi(\theta)\), for \(v\in\mathbb R^m\). The unbounded-domain condition means
\[
q_v(r\,\cdot)\longrightarrow q_{v,\infty}
\quad\text{in }C^1(\mathbb S^{p-1})\text{ as }r\to\infty,
\]
with the regular-value property also imposed on \(q_{v,\infty}\). The bounded-domain alternative is \(\partial_nq_v=0\) on the parameter boundary for every \(v\). These are additional conditions on the dictionary, not consequences of its boundedness.

Here is what global optimality means for the present finite-dimensional prediction problem. Put
\[
S=\operatorname{span}\{\varphi(\theta):\theta\in\Theta\}
\subseteq\mathbb R^m.
\tag{4}
\]
Arbitrary signed coefficients are available because \(w\) has both signs. Finite linear combinations can be represented by probability measures by absorbing their coefficients into the readouts. Conversely, every integrable population prediction belongs to the closed finite-dimensional subspace \(S\). Therefore
\[
\inf_\mu\mathcal L(\mu)
=\tfrac12\operatorname{dist}(y,S)^2.
\tag{5}
\]
At an optimal prediction \(f_\infty\),
\[
r_\infty^\top\varphi(\theta)=0
\quad\text{for every }\theta,
\qquad f_\infty=\operatorname{proj}_S y.
\tag{6}
\]
Consequently the cited obstruction excludes a positive-loss limit only if \(y\in S\). The stronger condition \(S=\mathbb R^m\) guarantees this for every label vector. Nonpolynomiality alone is not this condition.

For example, take \(\Theta=[0,1]\), \(\varphi(\theta)=(\cos(2\pi\theta),0)\), \(y=(0,1)\), and let \(\rho\) have full support. The dictionary is bounded, smooth, nonpolynomial, and has zero normal derivative at both endpoints. Yet (3) is already stationary: \(g_0\equiv0\), both velocities vanish, and \(\mathcal L=1/2\). This is a compactly supported positive-loss limit, and it is globally optimal for this dictionary. It illustrates the realizability condition rather than a failure of global optimization.

If “fixed features” instead means that \(\theta\) itself is frozen, the problem is simpler and does not use partial-homogeneity topology. Then
\[
\dot r_t=-K r_t,\qquad
K=\int\varphi(\theta)\varphi(\theta)^\top\,d\rho(\theta).
\]
Continuity of \(\varphi\) and full support of \(\rho\) imply \(\ker K=S^\perp\). The same projection limit follows directly from this linear equation.

## What the hypotheses do, and what boundedness does not give

The support assumption concerns all parameters \(\theta\), not a large finite sample. A finite empirical initialization in dimension \(p\ge1\) does not contain a separating zero-readout sheet. At finite times the population sheet is transported by the characteristic flow; the limiting support need not retain the same separation property.

The regular-value condition permits choosing a negative sublevel set with a boundary across which the limiting angular force is uniformly transverse. In the unregularized argument below, it suffices to impose this condition on the actual limiting correlation \(g_\infty\), with a constant negative function handled separately. Smoothness of order \(C^p\) suffices for the usual finite-dimensional Sard conclusion. Merely having a Lipschitz first derivative does not supply every higher-dimensional regular-value assertion automatically.

Boundary control is separate. On a bounded domain, the condition is tangency of the characteristic flow at the parameter boundary; a feature map defined on a compact box does not automatically satisfy it. On \(\mathbb R^p\), the paper's hypothesis concerns the behavior of correlations on spheres as the radius tends to infinity. A bounded smooth function can fail it: \(\sin\theta\) has bounded derivatives but no radial limit. Boundedness of a function alone does not even bound its derivatives. These observations invalidate a blanket application of Theorem 3.5 to every bounded smooth nonpolynomial map; they do not prove that each map failing that theorem's hypotheses has a bad population limit.

Convergence is also a hypothesis, not a consequence of bounded loss. Precompactness gives subsequences, while the escape argument needs the relevant force to remain close to its limiting force for all sufficiently late times. A stationary measure existing somewhere in parameter space is not evidence that a full-support population can converge to it.

Finally, a bounded limiting support is weaker than a uniform bound on all earlier supports. For example,
\[
\nu_j=(1-j^{-3})\delta_0+j^{-3}\delta_j
\]
converges to \(\delta_0\) in \(W_2\), since its squared transport distance is \(j^{-1}\), although its supports are unbounded as \(j\to\infty\). This is a logical example about convergence hypotheses, not an asserted training trajectory. The theorem below explicitly states when a uniform bound on readouts is being assumed.

## A direct bounded-readout obstruction on all of \(\mathbb R^p\)

This stronger-boundedness result avoids Sard and radial boundary assumptions. It is useful when “bounded population training” means a uniform bound on every readout, rather than only a bounded limiting measure.

**Proposition.** Let \(\Theta=\mathbb R^p\), and suppose (2) has a characteristic representation from (3). Assume that the functions \(g_t\) and their first derivatives are bounded on each finite time interval, their gradients are globally Lipschitz uniformly on such intervals, and
\[
g_t\longrightarrow g_\infty\quad\text{in global }C^1,
\qquad g_\infty\text{ has globally Lipschitz gradient}.
\tag{7}
\]
If for some finite \(M\),
\[
\operatorname{supp}\mu_t\subseteq[-M,M]\times\mathbb R^p
\quad\text{for every }t\ge0,
\tag{8}
\]
then \(g_\infty\equiv0\).

**Proof.** The boundedness of \(g_t\) gives a bound on \(|w(t)-w(0)|\) uniform in the initial point on every finite time interval. The bounded gradient then controls \(\theta\)-motion for each bounded readout interval. Local Lipschitzness and these bounds make the nonautonomous flow a globally defined homeomorphism at each finite time, with a backwards flow on that interval.

Fix a time and a parameter value \(\theta\). Pull back the vertical segment \((w,\theta)\), \(-A\le w\le A\), by that homeomorphism. For sufficiently large \(A\), the initial readouts at its two endpoints have opposite signs, because the change in readout is uniformly bounded. Continuity gives a point on the segment whose preimage has initial readout zero. Full support in (3) makes this an actual support point. Thus every vertical fiber intersects \(\operatorname{supp}\mu_t\); under (8), it does so at a readout in \([-M,M]\).

Suppose \(g_\infty\ne0\). Replacing \((w,g_t)\) by \((-w,-g_t)\) if needed, assume \(\inf g_\infty<0\). A bounded-below function with globally Lipschitz gradient has approximate minimizers with arbitrarily small gradient. Indeed, if the gradient Lipschitz constant is \(B>0\), the descent inequality gives
\[
\|\nabla g_\infty(\theta)\|^2
\le2B\bigl(g_\infty(\theta)-\inf g_\infty\bigr)
\]
at an approximate minimizer, by testing the point \(\theta-B^{-1}\nabla g_\infty(\theta)\). The case \(B=0\) is constant because the function is bounded.

Choose \(\eta>0\) and a point \(\theta_*\) with \(g_\infty(\theta_*)\le-3\eta\) and gradient as small as needed below. Choose a fixed time length \(T>(2M+1)/\eta\) and a fixed small radius \(r>0\) such that variation of \(g_\infty\) over that radius is at most \(\eta\). At a sufficiently late time \(t_0\), (7) makes both the value and gradient errors uniformly small for all \(t\ge t_0\).

Take the support point over \(\theta_*\) at time \(t_0\). While its distance from \(\theta_*\) is \(q(t)\), (8) gives
\[
\dot q\le M\bigl(\|\nabla g_\infty(\theta_*)\|
+\|g_t-g_\infty\|_{C^1}+Bq\bigr).
\]
Gronwall's inequality keeps this distance below \(r\) throughout the fixed interval of length \(T\), by taking the approximate-minimum gradient and the late-time force error sufficiently small. Then \(g_t(\theta(t))\le-\eta\), so
\[
w(t_0+T)\ge-M+\eta T>M.
\]
This contradicts (8). Hence \(g_\infty=0\). \(\square\)

For a fixed dictionary with bounded Lipschitz differential, prediction convergence supplies (7). Thus the proposition yields (6) whenever its uniform readout hypothesis is available. It does not infer that hypothesis from convergence to a bounded measure.

## A compact-domain extension allowing a moving shared parameter

The following unregularized statement isolates the robust part of the escape argument. It needs only a moment bound, rather than a uniform readout bound.

**Proposition.** Suppose \(\Theta\) is compact, the nonautonomous characteristic flow (2) is a homeomorphism on \(\mathbb R\times\Theta\) at each finite time, and it preserves the parameter boundary. Assume (3), finite-time boundedness of the readout support, convergence \(g_t\to g_\infty\) in \(C^1(\Theta)\), and dense regular values of \(g_\infty\) wherever a nonconstant negative sublevel must be chosen. If
\[
\sup_{t\ge0}\int |w|\,d\mu_t<\infty,
\tag{9}
\]
then \(g_\infty\equiv0\). The same statement holds on a compact parameter manifold without boundary. Neumann conditions and the stated smoothness provide the required boundary-preserving flow on a smooth bounded domain.

**Proof.** The vertical-segment argument in the preceding proof again shows that every parameter fiber intersects the transported support. Suppose, after the same sign change if necessary, that \(g_\infty\) is negative somewhere. Choose a closed sublevel set
\[
K=\{\theta:g_\infty(\theta)\le-2\eta\}
\]
with nonempty relative interior and regular boundary. If the whole domain is uniformly negative, take \(K=\Theta\) and omit its internal boundary. Compactness and \(C^1\) convergence give a time \(t_0\) after which
\[
g_t\le-\eta\text{ on }K,
\qquad \nabla g_t\cdot n>0\text{ on its internal boundary},
\tag{10}
\]
where \(n\) points out of the sublevel set.

For \(w>0\), the parameter velocity \(-w\nabla g_t\) points into \(K\), and \(\dot w\ge\eta\). Thus \((0,\infty)\times K\) traps particles and grows their readouts. For \(w<0\), the parameter velocity points out of \(K\); at \(w=0\), the readout velocity points towards positive readouts. Therefore no characteristic enters \((-\infty,0]\times K\) after \(t_0\).

Let \([-M_0,M_0]\) bound the support's readouts at time \(t_0\). Any characteristic still in the nonpositive part of \(K\) at time \(t\) must have remained there since \(t_0\), and hence has
\(w(t)\ge-M_0+\eta(t-t_0)\). For \(t>t_0+M_0/\eta\), no such support point exists. The fiber-intersection property now supplies a support point with \(w>0\) over any \(\theta\) in the interior of \(K\). An open neighborhood of that point has positive population mass. All its particles remain in the positive sector and their readouts grow at least linearly. Their contribution to \(\int|w|\,d\mu_t\) diverges, contradicting (9). \(\square\)

This argument is specialized to zero regularization. With a nonconstant \(|w|\widetilde V(\theta)\) penalty, the two readout signs have different angular potentials; the same no-entry calculation must not be reused without checking those extra terms.

Now let the dictionary be \(\varphi(\theta;\beta(t))\), where \(\beta(t)\in\mathbb R^q\) is shared by all particles and converges to \(\beta_\infty\). Define the predictions and forces using that current dictionary:
\[
f_t=\int w\varphi(\theta;\beta(t))\,d\mu_t,
\qquad
g_t(\theta)=(f_t-y)^\top\varphi(\theta;\beta(t)).
\tag{11}
\]
Assume the dictionary and its \(\theta\)-derivative depend uniformly continuously on \(\beta\) in the relevant \(C^1\) norm, with the local Lipschitz bounds needed for characteristics. Assume boundary tangency for the entire \(\beta\)-path, and the regular-value condition for the limiting correlation. If \(\mu_t\to\mu_\infty\) in \(W_2\), the uniformly bounded dictionary and derivative imply
\[
f_t\to f_\infty:=\int w\varphi(\theta;\beta_\infty)\,d\mu_\infty,
\qquad
g_t\to g_\infty:=(f_\infty-y)^\top\varphi(\cdot;\beta_\infty)
\text{ in }C^1.
\]
The first moments in (9) are also uniformly bounded. The compact-domain proposition therefore applies. On \(\mathbb R^p\), the preceding bounded-readout proposition gives an alternative extension when its stronger support bound holds.

These are conditional extensions of the argument; the paper's theorem itself has a fixed dictionary. Integrable total variation \(\int_0^\infty\|\dot\beta(t)\|dt<\infty\) is not required once the force convergence and the other hypotheses above have been verified. Conversely, that variation bound alone does not give convergence of \(f_t\), a uniform \(C^1\) dictionary limit on an unbounded parameter domain, boundary control, or realizability of the limiting dictionary. It therefore does not by itself justify the extension in full generality.

The conclusion is exactly
\[
(f_\infty-y)^\top\varphi(\theta;\beta_\infty)=0
\quad\text{for every }\theta.
\tag{12}
\]
This is optimality with \(\beta\) frozen at its limiting value. It does not assert joint optimality over alternative \(\beta\)'s. For example, with one sample, \(y=1\), \(\varphi(\theta;\beta)=\beta^2\cos(2\pi\theta)\), and \(\beta(0)=0\), all readouts zero, both particle motion and shared-parameter gradient vanish. The loss remains \(1/2\), and \(\beta\) has zero total variation. Another value of \(\beta\) can fit the sample. The limiting dictionary here is zero, so (12) holds without zero loss. To exclude this outcome one must verify expressivity of the limiting dictionary.

## What follows, and does not follow, at finite width

For the fixed-dictionary model under the source's many-particle assumptions, convergence of empirical initializations to (3) gives population approximation on each fixed time interval. Suppose the population loss tends to zero and the finite-width losses are nonincreasing. Then for any fixed \(T\),
\[
0\le\mathcal L_n(\infty)\le\mathcal L_n(T).
\]
First choose \(T\) with small population loss, then choose \(n\) large enough for its finite-time approximation. This proves \(\mathcal L_n(\infty)\to0\), in the same probabilistic or almost-sure sense supplied by the initialization and finite-time approximation. It is the loss argument behind the interchange of limits; no finite-width parameter convergence is needed for the terminal loss, since monotonicity defines its infimum.

The inference
\[
\mathcal L_n(\infty)\to0
\quad\Longrightarrow\quad
\mathbb P\{\mathcal L_n(\infty)>0\}\to0
\]
is false. The deterministic sequence \(1/n\) is a logical counterexample: its positive-value probability is always one. Vanishing floors are fully compatible with persistent exact-failure probability. What convergence in probability does exclude is a fixed loss gap:
\[
\mathbb P\{\mathcal L_n(\infty)\ge c\}\to0
\qquad\text{for every fixed }c>0.
\]
For a coupled shared-parameter network, the relevant finite-time many-particle approximation and loss monotonicity must be verified for that coupled system before using this argument. Neither a fixed-dictionary theorem nor the conditional limiting-dictionary obstruction above supplies those checks automatically.

The cited particle limit also holds the dictionary and the dimension of \(\Theta\) fixed while the number of particles grows. If the first feature vector has dimension \(n\), and that same \(n\) also counts second-layer particles, the resulting sequence has a changing dictionary and parameter domain. Applying a fixed-dictionary population theorem to each frozen first layer does not establish the required approximation along that diagonal sequence. A uniform argument for that sequence is a separate obligation. The same qualification applies if the dimension of the shared parameter \(\beta\) grows with width.
