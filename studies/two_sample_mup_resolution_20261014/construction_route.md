# Independent two-sample construction route

This is a prompt-only scoped construction attempt. Its scientific inputs are the supervisor's frozen prompt; no other study, source history, experiment, or previous discussion was read. The canonical-notation, rigorous-proof, and conjecture-investigation skills were applied. The requested uniform-probability witness is **not proved** here.

The target is one fixed admissible choice of two noncollinear unit inputs, two nonaffine real strip-holomorphic activations with bounded derivatives on a common strip, and nonzero realizable labels. For the canonical Gaussian initialization and all sufficiently large widths, it asks for a fixed positive lower bound on the probability of positive limiting loss, strict initial descent, and motion of both hidden feature layers. Time tends to infinity before width. In particular, there is no uniform positive lower bound required on the limiting loss.

Write

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=\phi_1(z_a^{(1)}),\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=\phi_2(z_a^{(2)}),\quad
f_a=n^{-1}w^\top h_a^{(2)},\quad r_a=f_a-y_a.
\]

Here \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), \(w\in\mathbb R^n\), and \(a=1,2\). With loss \(\mathcal L=\frac12\sum_a r_a^2\) and mobilities \((n,1,n)\), the exact equations are

\[
\begin{aligned}
\dot w&=-\sum_a r_a h_a^{(2)},\\
\dot W&=-\frac1n\sum_a r_a
 (w\odot\phi_2'(z_a^{(2)}))h_a^{(1)\top},\\
\dot A&=-\sum_a r_a\left[
 \phi_1'(z_a^{(1)})\odot
 W^\top(w\odot\phi_2'(z_a^{(2)}))\right]x_a^\top.
\end{aligned}
\]

## An explicit bad stationary family and its exact limitation

Take \(x_1=e_1\), \(x_2=e_2\), \(\phi_1(z)=2+\sin^3z\), \(\phi_2(z)=2+\sin z\), and \(y=(4,1)^\top\). Both activations are nonaffine and entire, and their first derivatives are bounded on each fixed horizontal strip. The first Gaussian feature Gram is positive definite: its diagonal entry exceeds its off-diagonal entry by the strictly positive variance of \(\phi_1(G)\), where \(G\) is standard normal. The second Gaussian feature Gram is positive definite because the input Gaussian pair has a strictly positive density and no nontrivial linear combination of \(\phi_2(u)\) and \(\phi_2(v)\) vanishes identically on \(\mathbb R^2\).

For any first-layer feature matrix with two independent columns, each row of \(W\) can realize an arbitrary pair of second-layer preactivations. Hence the labels are realizable for every \(n\geq2\): use top feature rows \((3,1)\) and \((1,3)\), set their readouts to \(11n/8\) and \(-n/8\), and set the other readouts to zero.

Since \(1\leq\phi_2\leq3\), consider parameters with every second-layer neuron at

\[
z_{i1}^{(2)}=\pi/2,
\qquad z_{i2}^{(2)}=-\pi/2,
\qquad w_i=13/10.
\]

Their outputs are \(f=(39/10,13/10)^\top\), their residual is \(r=(-1/10,3/10)^\top\), and their loss is \(1/20\). Both activation derivatives vanish, and \(r^\top(3,1)=0\), so all three parameter velocities vanish.

These are local minima, not merely critical points. In a neighborhood where all \(w_i>0\), every attainable output satisfies

\[
f_1\leq3f_2.
\]

Indeed, \(\phi_2(z_{i1})\leq3\) and \(\phi_2(z_{i2})\geq1\), and positive weighted sums preserve the inequality. The stated output is the Euclidean projection of \(y\) onto this halfspace, so every parameter point in that neighborhood has loss at least \(1/20\).

At the same preactivations, but with the required initialization \(w(0)=0\), the hidden parameters remain fixed and all readout coordinates equal

\[
w_i(t)=\frac{13}{10}(1-e^{-10t}).
\]

Consequently this deterministic trajectory has strict initial descent, \(\dot{\mathcal L}(0)=-169\), and limiting loss \(1/20\). It does **not** meet the requested hidden-motion condition, and this exact preactivation initialization has Gaussian probability zero. Small-neighborhood robustness alone cannot supply the requested width-uniform probability.

The omitted width quantifier is substantive. Conditional on \(A\), the initial pairs \((z_{i1}^{(2)},z_{i2}^{(2)})\) are independent centered Gaussians with covariance

\[
Q_{1,n}=\frac1n
\begin{pmatrix}
\|h_1^{(1)}\|^2&h_1^{(1)\top}h_2^{(1)}\\
h_2^{(1)\top}h_1^{(1)}&\|h_2^{(1)}\|^2
\end{pmatrix}.
\]

If a rowwise proposed basin excludes a fixed nonempty open set and \(Q_{1,n}\) lies in a compact set of positive-definite covariances, its Gaussian probability is at most \(1-q\) for some \(q>0\). Conditional independence bounds the all-row event by \((1-q)^n\). This applies to unions of periodic intervals just as it applies to a single box. A union of repeated wells does not by itself resolve the probability problem.

A wrong-corner row is potentially useful for fitting, rather than harmless: \((\phi_2(z_{i1}),\phi_2(z_{i2}))=(1,3)\) is linearly independent of \((3,1)\). If all hidden preactivations are critical corners and at least one row of each type occurs, the hidden parameters are frozen and the readout flow interpolates, because its two-feature Gram matrix is positive definite. At the intended bad residual, the wrong-corner readout velocity is

\[
-r^\top(1,3)=-4/5<0.
\]

Thus an argument that every neuron retains a positive readout must explicitly control such rows. This calculation is an exact obstruction to treating those rows as automatically inactive. It is not a no-go theorem for a coupled collective construction.

## First-layer barriers and a possible degenerate route

For orthogonal inputs, choose input coordinates so \(x_1=e_1\) and \(x_2=e_2\). Each first-layer sample coordinate obeys

\[
\dot z_{ia}^{(1)}=-r_a\phi_1'(z_{ia}^{(1)})
 \big[W^\top(w\odot\phi_2'(z_a^{(2)}))\big]_i.
\]

Every zero of \(\phi_1'\) is an invariant coordinate hyperplane. Local uniqueness prevents a finite-time crossing. This is an exact property of the full trainable system.

Stationary inflections are more flexible than ordinary maxima and minima. For example, \(\phi_1(z)=c+\sin^3z\) has barriers at level \(c\), and every interval between consecutive critical points has such a level as one endpoint. Thus all initial first-layer coordinates can in principle approach the same activation value from their separately prescribed sides. Such a limit could be a degenerate saddle with attracting sectors; excluding ordinary local minima would not exclude it.

There is nevertheless a concrete obstruction to the simplest collapse argument. Suppose one reduces near a common barrier to \(\phi_1(z)=c+z^3\), a shared backpropagated coefficient \(g_i(t)\), and exactly opposite residuals \(r_2=-r_1\). The reduced equations give

\[
\dot z_{i1}=-3r_1g_i z_{i1}^2,
\qquad
\dot z_{i2}=3r_1g_i z_{i2}^2,
\qquad
\frac{d}{dt}\left(\frac1{z_{i1}}+\frac1{z_{i2}}\right)=0.
\]

Two same-sign coordinates cannot both converge to zero under these equations. The reciprocal identity belongs to this stated reduction, not to the full network or to the exact sine activation. It identifies the missing mechanism: a proof using collapse must quantify unequal sample backpropagation or the common residual component well enough to overcome this obstruction. Same-side Gaussian initial pairs have a fixed positive frequency, so conditioning them all away again loses the width quantifier.

## Remaining logical gap

No argument here constructs measurable Gaussian events \(E_n\), with \(\inf_{n\geq N}\mathbb P(E_n)>0\), on which the **full** flow has \(\mathcal L(\infty)>0\) and both layers move. Nor does any argument rule those events out.

An infinite hierarchy of bad attractors with losses tending to zero remains a genuine possibility. Compact-time convergence to a fitting population limit, or even convergence in probability of \(\mathcal L(\infty)\) to zero, would not rule out a width-uniform probability of strictly positive losses. A resolution of this route requires either a collective capture theorem valid under the unconditioned initialization, including all exceptional neurons, or an explicit hierarchy with its full finite-width attraction and Gaussian-probability estimates. None has been supplied by this construction attempt.

## Follow-up: an explicit hierarchy and the actual advection term

The supervisor requested a further test of a hierarchy whose limiting positive-readout cone boundary contains the labels. There is a simple fixed activation producing the required hierarchy of critical points:

\[
\phi_2(z)=2+(1-e^{-z^2})\sin z,
\qquad y=(1,3)^\top.
\]

It is entire, its first derivative is bounded on every fixed horizontal strip, and \(1<\phi_2(z)<3\) on the real axis. Put \(p_k=\pi/2+2\pi k\). For all sufficiently large integers \(k\), there is a unique local maximum at \(t_k\in(p_k,p_k+\pi/4)\). To verify this, the derivative is positive at \(p_k\), negative at \(p_k+\pi/4\), and the second derivative is uniformly negative on that interval for large \(k\): the function and its first two derivatives there converge, after translation by \(2\pi k\), to those of \(2+\sin z\). Set

\[
M_k=\phi_2(t_k),\qquad m_k=\phi_2(-t_k)=4-M_k.
\]

Then \(M_k\uparrow3\) and \(m_k\downarrow1\). Strict increase of the maxima follows because translating a positive sine half-wave by \(2\pi\) strictly increases the factor \(1-e^{-z^2}\). Thus the feature rays \(v_k=(m_k,M_k)^\top\) approach the target ray while remaining distinct from it.

For every \(k\) and every width with a first feature matrix of rank two, choose all top preactivation pairs to be \((-t_k,t_k)\), and all readouts to be

\[
s_k=\frac{m_k+3M_k}{m_k^2+M_k^2}.
\]

These are positive-loss local minima. Define

\[
D_k=m_k^2+M_k^2,
\qquad \Delta_k=3m_k-M_k>0.
\]

Their residual and loss are

\[
r_k=\frac{\Delta_k}{D_k}(M_k,-m_k)^\top,
\qquad
\mathcal L_k=\frac{\Delta_k^2}{2D_k}\longrightarrow0.
\]

The local-minimum statement follows from the local extrema and positive readouts: nearby outputs satisfy \(f_2\leq(M_k/m_k)f_1\), and \(s_kv_k\) is the projection of \(y\) onto that halfspace. Starting the same hidden state at \(w(0)=0\) again gives an exact frozen-hidden trajectory, now \(w_i(t)=s_k(1-e^{-D_kt})\). This verifies the hierarchy algebra, but does not establish a Gaussian capture event.

For disjoint rowwise neighborhoods \(B_k\) of these pairs, write \(q_k\) for their conditional Gaussian probabilities. Even taking the union over all hierarchy levels leaves

\[
\Pr\{\text{all rows lie in one common }B_k\mid A\}
=\sum_k q_k^n
\leq (\sup_k q_k)^{n-1}\sum_k q_k
\leq (\sup_k q_k)^{n-1}.
\]

For a nondegenerate Gaussian the supremum is strictly less than one. Thus the hierarchy does not repair the rowwise event by itself.

The exact collective term can be isolated without a reduction. For orthogonal inputs define \(v_a=w\odot\phi_2'(z_a^{(2)})\). Direct differentiation of \(z_a^{(2)}=Wh_a^{(1)}\) gives

\[
\dot z_a^{(2)}
=-\sum_{b=1}^2 r_b Q_{1,n;ab}v_b
-r_a W\operatorname{diag}\bigl(\phi_1'(z_a^{(1)})^2\bigr)W^\top v_a.
\]

An individual row whose two top activation derivatives vanish has no contribution from the first sum. It can still move through off-diagonal entries of the matrix in the second term, driven by other rows. That matrix is positive semidefinite, but its off-diagonal entries have no fixed sign under the Gaussian initialization. Positive semidefiniteness therefore supplies no common direction of motion for all rows.

There is also a time-scale obstruction to one proposed hierarchy argument. At the residual \(r_k\), a reversed-corner row with feature \((M_k,m_k)\) has readout velocity

\[
\dot w_i=-\frac{\Delta_k}{D_k}(M_k^2-m_k^2).
\]

Its readout reversal time can therefore grow as \(1/\Delta_k\). However, every term in the full parameter vector field is linear in the residual. Writing \(r=\Delta_k\rho\) multiplies both this readout velocity and the first-layer collective advection by the same factor \(\Delta_k\). The clock change \(d\tau=\Delta_k\,dt\) removes this apparent advantage. More generally the same cancellation holds along a trajectory on which \(r(t)=\alpha(t)\rho(t)\), with \(\alpha(t)>0\), after the clock change \(d\tau=\alpha(t)dt\).

Consequently, shrinking the residual gap alone does not show that collective capture outruns readout reversal. Such a proof needs an actual improvement in the ratio of feature motion to negative readout drift, or a distinct residual component that drives the capture. The displayed full-network advection formula is the appropriate starting point, but no sign estimate or Gaussian capture theorem has been obtained here.
