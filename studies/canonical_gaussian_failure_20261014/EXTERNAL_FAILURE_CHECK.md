# External failure-theorem applicability check

Neither assigned source proves the requested counterexample. The 2025 theorem has an activation hypothesis incompatible with the target. The 2020 paper proves a genuine fixed-data, finite-width, all-time obstruction, but its exact function-space restriction does not transfer to the target architecture, initialization, geometry, or training metric.

This is a scoped applicability audit, not a review of either paper's correctness. Inputs were the assignment and the two primary sources: [Do–Jentzen, arXiv:2503.01660v1](https://arxiv.org/html/2503.01660v1), and [Holzmüller–Steinwart, arXiv:2002.04861v3](https://arxiv.org/html/2002.04861) (the assigned unversioned abstract resolves to the June 2022 revision). The inspected proof passages include the first paper's Lemmas 2.2–2.5 and Corollary 4.7, and the second paper's Proposition G.6 and complete proof of Theorem 10. No experiments or other studies were used.

## Target and quantifiers

For width $n$, the target has $A\in\mathbb R^{n\times3}$, $W\in\mathbb R^{n\times n}$, $w\in\mathbb R^n$, with sample features and predictions

\[
h_a^{(1)}=\phi_1(Ax_a),\qquad
h_a^{(2)}=\phi_2(Wh_a^{(1)}),\qquad
f_a=\frac1n w^\top h_a^{(2)},\qquad a=1,2,3.
\]

Here the inputs and realizable labels are fixed independently of width; the inputs are unit vectors with no equal or antipodal pair. Both fixed nonlinear scalar activations extend holomorphically to a common strip and have the required bounded first derivatives. The prescribed initialization is independent Gaussian $A_{ij}(0)\sim N(0,1)$, $W_{ij}(0)\sim N(0,1/n)$, and $w(0)=0$.

Using the harmless loss convention $\mathcal L_n=\frac16\sum_{a=1}^3(f_a-y_a)^2$, the flow is

\[
\dot A=-n\nabla_A\mathcal L_n,\qquad
\dot W=-\nabla_W\mathcal L_n,\qquad
\dot w=-n\nabla_w\mathcal L_n.
\]

The desired event has positive limiting training loss at each finite width, with probability at least one fixed $p>0$ for every sufficiently large $n$. Initial descent, movement of both feature layers, and $Q^{(2)}\succ0$ are additional requirements. A statement only about a width-limit dynamics, finite training horizons, or population risk does not establish this event.

## 2025: the inactive-layer obstruction

**Source result.** Setting 4.1 requires a nonconstant activation whose derivative vanishes on a nonempty open interval. Lemma 2.2 and Corollary 2.3 freeze every parameter upstream of a completely inactive layer; Lemma 2.4 bounds the resulting risk below by the best constant prediction. Corollary 4.7 gives strictly positive probability of an all-iterate gap from the optimal risk when the regression function is nonconstant and first-layer weights **and biases** have independent everywhere-positive densities. It does not require this density condition for the readout. Theorem 4.3 provides an explicit product of neuron-event probabilities. Corollary 4.14 obtains probability tending to one through a sufficiently fast increase in depth. These statements concern discrete optimization procedures preserving coordinates with permanently zero gradient. [Primary source, Sections 2.2–2.4 and 4.1–4.3](https://arxiv.org/html/2503.01660v1).

**Applicability analysis.** Suppose a target activation $\phi$ satisfied the flat-interval hypothesis. Its holomorphic derivative $\phi'$ would vanish on a real interval inside its connected strip. The identity theorem gives $\phi'\equiv0$ on that strip, making $\phi$ constant. This contradicts the target's nonlinearity. Allowing finitely many exceptional real points does not help: the interval still contains an open subinterval free of exceptions. Thus even an arbitrarily smooth flat activation is inadmissible; nonsmoothness itself is not the decisive issue here.

An inactive first hidden layer would make (h^{(1)}) stationary, violating the requested movement of both feature layers. An inactive second layer would freeze both $A$ and $W$. Multiplying their gradients by positive mobilities does not repair either failure. An exactly inactive layer also makes downstream features identical across samples. This produces a rank-at-most-one sample feature Gram matrix on that event, rather than the nondegenerate feature geometry sought here.

There are further independent gaps:

- **Bias distribution.** The target has no bias coordinates. It therefore does not meet Corollary 4.7's first-layer density hypothesis. The zero readout is not independently fatal to that general corollary, although it excludes the introduction's fully Gaussian specialization.
- **Probability.** For identical independent neuron events of probability $q\in(0,1)$, the first-layer construction yields $q^n\to0$. A positive bound for each width therefore does not establish a uniform positive lower bound. This observation does not prove that the actual failure probability tends to zero. Increasing depth, as in the high-probability theorem, is unavailable with two fixed hidden layers.
- **Risk.** Population risk is not a fundamental obstacle for this mechanism: choosing the data law uniformly on three fixed labeled examples makes it exactly empirical risk, up to normalization. Nonconstant realizable labels then give a positive gap between the best constant fit and zero. The activation and dynamical obstructions remain.

Replacing exact inactivity by a small derivative supplies no invariant set. A derivative that remains tiny can accumulate a large parameter displacement over an infinite training horizon. The missing theorem would have to replace flatness by a valid analytic trapping mechanism, preserve movement of both feature layers, and prove its Gaussian probability uniformly in width.

## 2020: the restriction to affine predictions on each half-line

**Source result.** The model is $g(x)=c+\sum_{i=1}^m v_i\varphi(a_i x+b_i)$, with one hidden layer and Leaky ReLU, including ReLU. Initially (b_i=c=0), while $a_i\sim Z_a$ and $v_i\sim m^{-1/2}Z_v$ have independent symmetric bounded densities and all moments. Corollary 12 assumes fixed scalar data separated from zero, two distinct inputs on each side, and zero intercepts for both optimal half-line affine regressions. For a common GD step $0<h\le C/m$, probability is at least $1-C'm^{-\gamma}$, $0<\gamma<1/2$, that predictions remain affine on each data half-line for **every** iterate. Example 15 gives six realizable samples with empirical loss at least one on this event. Proposition G.6 bounds the total update over all iterations; Theorem 10 then prevents kink crossings. Section 8 derives continuous-flow equations. Theorem 24 and Corollaries 26–28 separately concern joint sample-size/width population inconsistency. [Primary source, Sections 2, 4–8, and Appendix G](https://arxiv.org/html/2002.04861).

**Applicability analysis.** Unlike the 2025 construction, this does supply the right *kind* of probability and training-time quantifiers for its own finite datasets. Its mechanism also allows Leaky ReLU with nonzero derivative on both branches, so classifying it simply as a dead-neuron result would be incorrect.

The missing transfer has several precise components:

1. **Analyticity destroys the exact affine pieces.** A holomorphic $\phi$ agreeing with $az+b$ on any real open interval agrees with it throughout the connected strip, by the identity theorem applied to $\phi(z)-az-b$. Thus the target nonlinear activations cannot reproduce the branchwise affine identity that closes the paper's dynamics. A small analytic perturbation changes an exact null direction into a potentially slow learning direction; a finite-time approximation cannot decide its infinite-time loss. For example, $\dot r=-\varepsilon r$ stays near its initial residual on fixed horizons as $\varepsilon\downarrow0$, yet converges to zero for every fixed $\varepsilon>0$.

2. **Three unit inputs cannot use the stated geometric construction.** Two distinct scalar inputs on each side require at least four samples. More basically, a line through the origin meets the unit sphere only at $z$ and $-z$. Hence the source's embedding $x\mapsto xz$ cannot produce three permitted unit inputs. Normalizing the source inputs would collapse each half-line to a single point and remove the interpolation obstruction. An affine-line embedding does not solve this: a line still meets a sphere in at most two points.

3. **The model and metric differ.** The target has two nonlinear hidden layers, no trainable biases, zero readout, an explicit $1/n$ output factor, and mobilities $(n,1,n)$. The source's random readout has nonzero variance and its bias coordinates are trained. These are structural differences, not one global rescaling of time. In general, reparameterizing $\theta=S u$ turns Euclidean gradient flow in $u$ into mobility $SS^\top$ in $\theta$; an algebraic equality between network functions is insufficient to identify their dynamics.

4. **Its obstructed feature geometry does not supply $Q^{(2)}\succ0$.** At zero biases in the scalar source model, every hidden feature vector over samples lies in the span of $ (x_a\mathbf1_{x_a>0})_a$ and $ (x_a\mathbf1_{x_a<0})_a$. Thus its initial feature Gram matrix has rank at most two. This does not furnish a positive definite three-sample last-layer Gram matrix. The target would need to develop a later obstruction despite its initial nondegeneracy.

The discrete-versus-continuous distinction is a smaller issue than these failures. The source proof's good initialization event and parameter bounds are uniform in the small GD step. On that event the strict kink margins and bounded iterates permit the usual finite-horizon Euler-to-flow passage, followed by arbitrary choice of horizon, for the **same source model and metric**. That observation supplies no passage to the target mobilities or analytic architecture. No conclusion here relies on such a transfer.

## Initial descent and feature movement must be checked separately

Let $H\in\mathbb R^{3\times n}$ have rows $h_a^{(2)\top}$, and define the finite-width last-feature Gram matrix $Q_n^{(2)}=HH^\top/n$. Direct differentiation of the target gives

\[
\dot{\mathcal L}_n
=-n\|\nabla_A\mathcal L_n\|_F^2
 -\|\nabla_W\mathcal L_n\|_F^2
 -n\|\nabla_w\mathcal L_n\|^2.
\]

At the specified zero readout, both hidden parameter gradients vanish, while

\[
\dot w(0)=\tfrac13H(0)^\top y,\qquad
\dot{\mathcal L}_n(0)=-\tfrac19y^\top Q_n^{(2)}(0)y.
\]

Consequently, positive definiteness of the finite-width initial Gram matrix and $y\ne0$ give strict initial descent, but $\dot h_a^{(1)}(0)=\dot h_a^{(2)}(0)=0$. The meaningful additional requirement is that both feature layers subsequently move. If (Q^{(2)}) denotes the positive definite large-width limit, one must also justify convergence of (Q_n^{(2)}(0)) to it before using that limit to assert finite-width descent. Neither audited failure mechanism proves the required subsequent feature motion and positive asymptotic loss for this target.

**Conclusion:** the sources provide examples of exact invariant degeneracy and, in the 2020 case, an instructive all-time displacement argument. They provide neither a transferable counterexample nor an impossibility theorem for the prescribed analytic dense Gaussian model. The missing result is a finite-width analytic trapping argument with a width-independent Gaussian probability, starting from the prescribed nondegenerate initial features and zero readout.

## Extension: Chizat–Bach 2018 and finite-width terminal floors

The additional primary source is [Chizat–Bach, arXiv:1805.09545v2](https://arxiv.org/html/1805.09545), the October 2018 version linked from the assigned abstract. The inspected passages are Definitions 2.2–2.4, Theorem 2.6, Assumptions 3.2 and 3.4, Theorems 3.3 and 3.5, Proposition 4.2, Appendix D.3, and the complete proofs in Appendix C.4, especially Lemma C.15. Its result is stronger than convergence with width sent to infinity first, but still does not establish exact fitting at finite width.

### The closest applicable theorem and its assumptions

Write its fixed feature map as $\Phi:\Omega\to\mathcal F$, where $\mathcal F$ is a Hilbert space and $\mu$ is a nonnegative measure on the fixed finite-dimensional parameter domain $\Omega$. Its objective and particle dynamics are

\[
F(\mu)=R\!\left(\int\Phi\,d\mu\right)+\int V\,d\mu,\qquad
\mu_{m,t}=\frac1m\sum_{i=1}^m\delta_{u_i(t)},\qquad
\dot u_i=-m\nabla_{u_i}F(\mu_{m,t})
\]

in the differentiable case. Theorem 3.5 assumes $\Omega=\mathbb R\times\Theta$,
$\Phi(v,\theta)=v\phi(\theta)$, $V(v,\theta)=|v|\widetilde V(\theta)$, bounded differentiable $\phi,\widetilde V$ with Lipschitz differentials, and convex differentiable $R$ whose differential is locally Lipschitz and bounded on sublevel sets. For every $f\in\mathcal F$, $g_f(\theta)=\langle f,\phi(\theta)\rangle+\widetilde V(\theta)$ must satisfy the Sard regularity condition. Boundary assumptions require either uniform radial $C^1$ convergence with Sard regularity on $\Theta=\mathbb R^{d-1}$, or Neumann conditions on a bounded convex domain. Initial support lies in $[-r_0,r_0]\times\Theta$ and separates its two faces. Convergence of the Wasserstein flow in $W_2$ is assumed. For particle initializations converging in $W_2$, the conclusion is global optimality of the limiting measure and an interchangeable width/time loss limit. Theorem C.17 weakens measure convergence to convergence of the signed projection. [Theorem 3.5 and Appendix C.4](https://arxiv.org/html/1805.09545#S3.SS3).

Here separation means that every continuous path joining the faces intersects the initial support. The compact-support, positively two-homogeneous alternative in Theorem 3.3 is not the relevant way to encode the prescribed arbitrary nonlinear analytic activations. Neither theorem supplies convergence of the required limiting measure as a conclusion of analyticity alone.

### What the limit statement actually controls

Let $F^*=\inf_\mu F(\mu)$ and define each particle system's terminal excess objective by

\[
e_m=\lim_{t\to\infty}\bigl(F(\mu_{m,t})-F^*\bigr)\ge0.
\]

This scalar limit exists because gradient flow decreases its bounded-below objective; convergence of the parameters is unnecessary for this definition. Lemma C.15 expressly proves

\[
\lim_{m\to\infty}e_m=0,\qquad
\lim_{t\to\infty}\lim_{m\to\infty}F(\mu_{m,t})
=\lim_{m\to\infty}\lim_{t\to\infty}F(\mu_{m,t})
=F^*.
\]

The precise logical content can be seen without exchanging any limits informally. Given $\varepsilon>0$, choose a finite $T_\varepsilon$ at which the limiting measure's excess loss is below $\varepsilon/2$. Finite-time particle convergence then gives a width $M_\varepsilon$ such that the finite systems have excess loss below $\varepsilon$ at $T_\varepsilon$ for all $m\ge M_\varepsilon$. Monotonicity preserves this upper bound at all later times, including the terminal loss:

\[
\forall\varepsilon>0\quad
\exists M_\varepsilon,T_\varepsilon\quad
\forall m\ge M_\varepsilon,\ t\ge T_\varepsilon:
\quad 0\le F(\mu_{m,t})-F^*<\varepsilon.
\]

The width threshold may depend on $\varepsilon$. This does **not** imply that some fixed $M$ makes $e_m=0$ for every $m\ge M$. For a logical counterexample, fix $L_0>0$ and set

\[
c_m=\frac{L_0}{m+1},\qquad
L_m(t)=c_m+(L_0-c_m)e^{-t}.
\]

These scalar loss curves have the same initial value, strict initial descent, monotonicity, and joint limit zero as $m,t\to\infty$. Nevertheless, $\lim_{t\to\infty}L_m(t)=c_m>0$ at every finite width. This is a counterexample to the proposed inference, not a construction of the requested network.

The probabilistic distinction is equally decisive. Even convergence $e_m\to0$ almost surely, in probability, or in expectation does not force $\mathbb P(e_m>0)\to0$: the deterministic choice $e_m=c_m$ has probability one of positivity. It does force $\mathbb P(e_m\ge\varepsilon)\to0$ for every fixed $\varepsilon>0$ when convergence is in probability. Thus a suitable transferred mean-field theorem could exclude a **width-independent loss gap**, while remaining consistent with the requested width-independent probability of a merely positive terminal loss.

### Why the theorem also fails to apply directly to the target

1. **The trained shared layer cannot be put inside a fixed particle feature map.** Conditional on a frozen $A$, one could try particles $(w_i,W_{i,:})$ and $\Phi_A(w_i,W_{i,:})=(w_i\phi_2(W_{i,:}\phi_1(Ax_a)))_{a=1}^3$. In the target, $A$ evolves and is shared by every outer neuron, so $\Phi_A$ is not fixed. Its row-parameter dimension also grows with $n$. Copying $A$ into every particle produces an ensemble of independently trained subnetworks rather than the prescribed dense network. A deep mean-field construction would require a separate representation and convergence proof; Theorem 3.5 provides neither.

2. **Zero readout is not the support obstruction.** In a genuine one-hidden-layer particle model, a full-support Gaussian law for $\theta$ combined with $v=0$ has support $\{0\}\times\Theta$, which separates the two faces and has finite second moment. It can meet the limiting support requirement. A finite empirical set of such particles does not separate the faces when $\Theta$ has positive dimension: choose a $\theta$ different from all finitely many particle positions and use the vertical path $v\mapsto(v,\theta)$. Hence the topological hypothesis does not directly turn each finite empirical system into a globally convergent one.

3. **Strip analyticity and bounded activation derivatives do not imply the extra boundary hypotheses.** In fact, for the ordinary sigmoid map on a finite empirical dataset, choose $f$ supported on one sample and let $z_a=(x_a,1)$ in the usual biased parameterization. Up to a nonzero constant,

\[
g_f(r\theta)=\sigma(r\,\theta^\top z_a).
\]

Its pointwise radial limit on the unit sphere is $1$ when $\theta^\top z_a>0$, $0$ when $\theta^\top z_a<0$, and $1/2$ on the equator. This limit is discontinuous, so convergence cannot be uniform in $C^0$, much less $C^1$. The unbounded-domain boundary condition in Theorem 3.5 therefore fails in this direct finite-sample sigmoid specialization, despite all data moments being finite. Proposition 4.2 explicitly retains this condition; finite moments alone do not discharge it. This example also shows why invoking “analytic sigmoid” does not complete the theorem check.

4. **The training metric needs its own identification.** The particle theorem uses mobility $m$ in every particle coordinate. The target uses $(n,1,n)$ in $(A,W,w)$. A coordinate rescaling can change apparent mobilities, but it simultaneously changes the feature map and initialization. No matching reparameterization of the shared dense model has been supplied.

5. **The risk type is manageable; the finite-width conclusion is the central gap.** Taking $\mathcal F=\mathbb R^3$ with the empirical inner product and $R(f)=\|f-y\|^2/6$ makes the loss convex and smooth. Setting $V=0$ avoids confusing regularized optimality with interpolation. Even if all other hypotheses and realizability were verified and $F^*=0$, the theorem would still yield terminal losses tending to zero with width, rather than exact fitting at each sufficiently large finite width.

No additional deep mean-field theorem was imported: the concrete conclusion available here, even with its strongest stated limit order granted, already leaves the positive-floor possibility open. Closing that gap would require a result for the target finite networks, such as high-probability exclusion of every positive-loss attractor, or an all-time coercive residual estimate forcing exact fitting. This extension supplies neither a proof nor a disproof of the requested conjecture.

## Smooth-activation local minima and initialization probability

**Scope and conclusion.** This additional bounded check examined the theorem statements and relevant proofs in the three primary papers below, together with a targeted search for a quantitative random-initialization extension. It found no theorem proving a width-uniform positive Gaussian probability of convergence to positive training loss for the prescribed three-sample, two-hidden-layer, zero-readout flow. This is a conclusion about the checked results, not an exhaustive nonexistence claim about the literature.

### What the existence results actually establish

Tian Ding, Dawei Li, and Ruoyu Sun, *Sub-Optimal Local Minima Exist for Neural Networks with Almost All Non-Linear Activations*, [arXiv:1911.01413v3](https://arxiv.org/abs/1911.01413v3), Theorems 1 and 3 and their constructions, later published as *Suboptimal Local Minima Exist for Wide Neural Networks with Smooth Activations*, *Mathematics of Operations Research* 47(4), 2784–2814 (2022), [DOI](https://doi.org/10.1287/moor.2021.1228):

- Theorem 1 assumes $d_0^2/2+3d_0/2<N$ and linear independence of the constant vector, input-coordinate rows, and their quadratic products. Its activation is locally twice differentiable with $\sigma(a),\sigma'(a),\sigma''(a)\ne0$. With last hidden width at least two, it constructs labels giving a suboptimal local minimum.
- The construction uses trainable hidden biases, zero first-layer weights, and a nonzero averaging readout. It does not analyze random initialization or gradient-flow basin mass.
- Theorem 3 gives a positive-measure set of **labels**, for a one-hidden-layer scalar-input scalar-output sigmoid network with width at least $N>5$. This measure is not a measure on initial parameters.

For the target, $d_0=N=3$ makes the numerical hypothesis $9<3$ false. Moreover, writing $X_{ja}=(x_a)_j$, unit inputs give the exact identity

\[
\sum_{j=1}^{3}(X_{j,:}\circ X_{j,:})=\mathbf1_3.
\]

This is precisely the type of dependence excluded by the theorem. Normalizing a generic counterexample's inputs therefore does not preserve its hypothesis. In its residual construction, orthogonality to $\mathbf1_N$ likewise prevents all three coordinate-square residual inner products from having the same strict sign. Neither theorem supplies the requested fixed data, initial distribution, or probability bound. Analyticity of sigmoid alone cannot repair these missing hypotheses.

Henning Petzka and Cristian Sminchisescu, *Non-attracting Regions of Local Minima in Deep and Wide Neural Networks*, *JMLR* 22(143), 1–34 (2021), [paper](https://www.jmlr.org/papers/v22/19-586.html), [full text](https://www.jmlr.org/papers/volume22/19-586/19-586.pdf), Definition 1, Theorems 2 and 4, and the neuron-splitting construction:

Theorem 2 constructs finite-parameter suboptimal sigmoid minima in arbitrarily wide networks. Definition 1's “non-attracting” condition concerns existence of continuous non-increasing escape paths near a region; it is not a theorem that its gradient-flow attraction set has measure zero. The construction enlarges a smaller network by duplicating neurons and splitting weights. The seed and curvature conditions must be established separately; this is not a construction for the prescribed three unit inputs. Theorem 4 also identifies generalized minima at infinity for sigmoid networks with every hidden width at least two and almost every finite dataset. Neither theorem estimates canonical Gaussian initialization probability, treats the zero-head slice with the required mobility, or provides a positive bound uniform in width. The qualitative discussion of initialization does not supply such a theorem.

### A landscape theorem that does transfer

Dawei Li, Tian Ding, and Ruoyu Sun, *On the Benefit of Width for Neural Networks: Disappearance of Bad Basins*, [arXiv:1812.11039v7](https://arxiv.org/abs/1812.11039v7), [full text](https://arxiv.org/html/1812.11039), Theorem 2, Assumption 1, Definitions 3–4, and Section 5. Its hypotheses are nonzero distinct inputs, a convex prediction loss, last hidden width at least the sample count, and continuous layer activations. Its conclusion excludes suboptimal **compact setwise strict local minima**. The proof uses analytic approximation, generic full-rank last-layer features, convex readout optimization, and closure under uniform convergence on compact sets.

For each fixed $n\ge3$, all hypotheses hold here: the three unit inputs are nonzero and distinct; squared loss is convex in the three predictions; the last hidden width is $n$; and both activations are continuous. The paper's bias-free weights correspond to

\[
W_1=A,\qquad W_2=W,\qquad W_3=w^\top/n.
\]

For fixed $n$, this last coordinate change is an invertible linear map. It preserves compactness and the local strict-separation property. Positive loss normalization also preserves them. The mobilities $(n,1,n)$ do not change this landscape statement.

Explicitly, a compact set $K$ is setwise strict if some $\varepsilon>0$ satisfies

\[
L(\theta)<L(\vartheta)
\quad
\text{for every }\theta\in K,\quad
\vartheta\notin K,\quad
\operatorname{dist}(\vartheta,K)\le\varepsilon.
\]

Every such $K$ for the target contains a global minimizer. With realizability, its minimum loss is zero. This excludes a proposed failure mechanism that requires a compact positive-loss set protected by this strict barrier.

**Proof qualification and verification.** The full generality of two intermediate claims should not be imported without qualification: Lemma 1's arbitrary arithmetic derivative orders can give coincident Vandermonde nodes at opposite signed inputs when the step is even; Lemma 3 fails for an even activation and opposite vectors. Neither issue is needed for the following specialization of the paper's proof to this target:

1. For each activation choose $\phi_{i,k}(s)=\phi_i(s)+\epsilon_{i,k}(\sin s+\cos s)$ with $\epsilon_{i,k}\to0$ avoiding the finitely many values that cancel derivatives of orders $0,1,2$ at zero. These analytic approximants converge uniformly on the real line. No approximation theorem for arbitrary continuous functions is needed here.
2. Consecutive derivative orders give the ordinary three-node Vandermonde determinant. Also $\phi_{i,k}'(0)\ne0$ implies that equality of the analytic functions $\phi_{i,k}(a^\top z)$ and $\phi_{i,k}(b^\top z)$ forces $a=b$, by differentiating at $z=0$. Thus the required versions of both intermediate claims hold.
3. Generic projections of distinct nonzero inputs are distinct and nonzero. The Vandermonde argument then supplies three independent neuron evaluation rows. Applying it successively through the two layers constructs a nonzero last-feature minor. Its analyticity makes full-rank last features dense. Arbitrarily small parameter perturbation therefore permits exact fitting by changing only the readout; squared loss decreases along the straight readout interpolation.
4. The approximating losses converge uniformly on every compact parameter set. A hypothetical compact positive-loss strict set for the limit would have a positive boundary gap in a small closed neighborhood and a lower-loss comparison point elsewhere. For sufficiently close approximants, the minimizer set within that neighborhood is interior, compact, strictly separated from its boundary, and still suboptimal. This contradicts the preceding perturb-and-fit property. Here the compact minimizer set is taken for the **approximating** loss, as required by the closure argument.

Thus the stated target specialization is justified independently of the overbroad intermediate formulations. This verification is a landscape argument; none of its parameter perturbations is asserted to follow the specified gradient flow.

### Why this does not exclude an open attracting sector

Absence of compact setwise strict bad minima is compatible with finite-parameter non-strict bad minima and an open set of trajectories approaching them. An explicit analytic illustration is

\[
F(u,v)=(1-uv^2)^2,\qquad
\dot u=2v^2(1-uv^2),\qquad
\dot v=4uv(1-uv^2).
\]

Its global minimum is zero. Every $(u,0)$ with $u<0$ is a non-strict local minimum of value one. Along gradient flow,

\[
\frac{d}{dt}\left(u^2-\frac{v^2}{2}\right)=0.
\]

If $u_0<-|v_0|/\sqrt2$, set $c=u_0^2-v_0^2/2>0$. The solution stays on the negative branch $u=-\sqrt{c+v^2/2}$; $|v|$ decreases at least exponentially, and

\[
(u(t),v(t))\longrightarrow(-\sqrt c,0),
\qquad F(u(t),v(t))\longrightarrow1.
\]

The initial descent is strict when $v_0\ne0$. These initial points form an open sector. Nevertheless, no compact set containing a negative-axis local minimum can strictly separate it from the continuation of the same constant-loss axis. Every compact strict-minimum set would contain an ordinary local minimum; hence no suboptimal compact strict set exists here. This is a logical illustration, not a construction of the requested neural network.

Finally, an existence or open-set result at each width would still require a separate probability argument. The target law lives on the slice $w=0$, with randomness only in $(A,W)$; an open basin elsewhere need not intersect that slice. Even a nonempty relatively open intersection only gives positive probability at that particular width. Its Gaussian mass can tend to zero as dimension, center, covariance, or neighborhood size changes. The missing statement is a quantitative bound for the actual all-block flow,

\[
\inf_{n\ge n_0}
\mathbb P_{A_0,W_0}
\!\left(\lim_{t\to\infty}L_n(A(t),W(t),w(t))>0\right)>0,
\qquad w(0)=0,
\]

together with strict initial descent and subsequent movement of both feature layers. None of the checked local-minimum results supplies this bound. The applicable compact-basin restriction is **not** a Gaussian avoidance theorem and does not resolve the conjecture.
