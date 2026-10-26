# Two-sample global route: exact finite-width obstruction and remaining gap

This is a fresh, prompt-only scoped proof search. It uses only the supervisor's problem statement and the required mathematical skills. It does not establish the requested width-uniform failure probability or its negation.

The precise target is to decide whether one fixed admissible pair of activations, two linearly independent unit inputs, and a fixed nonzero label vector can satisfy
\[
\inf_{n\ge n_0}\Pr\{L_\infty>0,\ L'(0)<0,\ H_1,H_2\text{ both nonconstant along training}\}>0.
\]
The limit defining \(L_\infty\) is taken at each finite width. Here \(H_\ell\in\mathbb R^{n\times2}\) has the two sample feature vectors as columns.

## Exact identities and global existence

Write \(z_{1,a}=Ax_a\), \(h_{1,a}=\phi_1(z_{1,a})\), \(z_{2,a}=Wh_{1,a}\), \(h_{2,a}=\phi_2(z_{2,a})\), and \(r_a=n^{-1}w^\top h_{2,a}-y_a\). Define \(D_a=r_a w\odot\phi_2'(z_{2,a})\). The prescribed flow is
\[
\begin{aligned}
\dot w&=-\sum_a r_a h_{2,a},\\
\dot W&=-\frac1n\sum_a D_a h_{1,a}^\top,\\
\dot A&=-\sum_a\bigl[\phi_1'(z_{1,a})\odot W^\top D_a\bigr]x_a^\top.
\end{aligned}
\]
Consequently,
\[
-\dot L=\frac1n\|\dot A\|_F^2+\|\dot W\|_F^2+\frac1n\|\dot w\|^2.
\]
For each fixed width the vector field is locally Lipschitz. In the norm
\(\|(A,W,w)\|_M^2=n^{-1}\|A\|_F^2+\|W\|_F^2+n^{-1}\|w\|^2\), Cauchy–Schwarz gives
\[
\|\theta(t)-\theta(0)\|_M\le\sqrt{tL(0)}.
\]
Thus no finite-time escape occurs, the solution exists for every finite time, and the decreasing nonnegative loss has a limit. This estimate supplies no compactness as \(t\to\infty\).

For nonconstant real analytic activations and \(n\ge2\), both initial feature matrices have rank two almost surely. Indeed, each first-layer preactivation pair has a nondegenerate Gaussian density because the inputs are linearly independent. Its coordinatewise image under a nonconstant analytic scalar map is not supported on a line. Two independent rows therefore have a nonzero determinant almost surely. Conditional on rank-two \(H_1\), each second-layer preactivation pair is a nondegenerate Gaussian, and the same argument applies. At zero readout this yields
\[
\dot L(0)=-\frac1n\|H_2(0)y\|^2<0
\]
for every nonzero label vector, almost surely.

## An admissible positive-loss attracting minimum

Take
\[
x_1=e_1,\quad x_2=e_2,\quad y=(0,1)^\top,
\qquad \phi_1(s)=\phi_2(s)=2+\cos s.
\]
These activations are nonlinear and entire, and \(|\phi_\ell'(z)|\le\cosh\rho\) on every fixed strip \(|\operatorname{Im}z|<\rho\). Their values on the real axis lie in \([1,3]\).

Choose \(A_*\) so that \(H_{1,*}\) has rank two and all its first-layer derivatives on the two samples are nonzero. For example, use first-layer preactivation rows \((1/2,1)\) and \((1,1/2)\), repeating either row when needed. Their feature rows are independent because \(2+\cos(1/2)\ne2+\cos1\). Choose every row of \(W_*\) to satisfy
\[
(W_*h_{1,1},W_*h_{1,2})_i=(\pi,0).
\]
This is possible because \(H_{1,*}\) has rank two. Then every row of \(H_{2,*}\) equals \((1,3)\).

Set \(w_{*,i}=3/10\). The resulting prediction and residual are
\[
f_*=(3/10,9/10)^\top,\qquad r_*=(3/10,-1/10)^\top,
\qquad L_* =1/20.
\]
For any parameter point whose readouts are all positive,
\[
f_1=\frac1n\sum_iw_i\phi_2(z_{2,i1})\ge\frac1n\sum_iw_i,
\qquad
f_2\le\frac3n\sum_iw_i\le3f_1.
\]
The orthogonal projection of \(y=(0,1)\) onto the halfspace \(f_2\le3f_1\) is exactly \(f_*\). Therefore \(L\ge1/20\) throughout this parameter neighborhood. This proves local minimality in all three weight blocks, not merely with frozen first-layer features.

The minimum has an open attracting neighborhood. Here are sufficient local details to avoid treating local minimality as attraction. Since \(H_{1,*}\) has rank two, the map \((A,W)\mapsto WH_1(A)\) is a submersion: varying each row of \(W\) can vary its two preactivations arbitrarily. Use local coordinates consisting of \(Z_2\), \(w\), and complementary parameters. Put
\[
s=\frac1n\sum_iw_i-\frac3{10},\quad
u_i=z_{2,i1}-\pi,\quad v_i=z_{2,i2}.
\]
Near the minimum, Taylor expansion gives
\[
L-L_* =5s^2+\frac1{2n}\sum_iw_i
\left(\frac3{10}u_i^2+\frac1{10}v_i^2\right)
+O\bigl(|s|(\|u\|^2+\|v\|^2)+(\|u\|^2+\|v\|^2)^2\bigr).
\]
The local critical manifold is \(s=0,u=v=0\), with the positive individual readout weights otherwise free. Restrict complementary coordinates to a small compact neighborhood and keep every \(w_i\) bounded away from zero. The displayed positive quadratic form and its differentiated expansion give constants \(c,C>0\), depending on this finite width and neighborhood, such that
\[
c\|(s,u,v)\|^2\le L-L_*\le C\|(s,u,v)\|^2,
\qquad
\|\nabla L\|\ge c\|(s,u,v)\|,
\qquad
\|\dot\theta\|\le C\|(s,u,v)\|.
\]
The constant positive mobility matrix of the original flow changes these estimates only by finite factors. Hence \(L-L_*\) decays exponentially while the solution stays in the neighborhood, and its total subsequent parameter displacement is at most a constant times \(\sqrt{L(0)-L_*}\). Starting sufficiently close closes the neighborhood bootstrap. The trajectory converges to the local critical manifold and its loss converges to \(L_*\).

The recursive Gaussian \(Q_2\) is positive definite for this setup. For \(x_1=e_1,x_2=e_2\), the first-layer Gaussian coordinates are independent and \(2+\cos G\) has positive variance, so \(Q_1\) is positive definite. A Gaussian pair with covariance \(Q_1\) has a positive density on \(\mathbb R^2\); its coordinatewise cosine feature vector is not supported on any line, implying positive-definite \(Q_2\).

The labels are realizable for every \(n\ge2\). With rank-two \(H_1\), prescribe two second-layer feature rows \((1,3)\) and \((3,1)\), use readouts \(3n/8\) and \(-n/8\), and set the remaining readouts to zero. This gives exactly \(f=(0,1)\).

## Reachability from zero readout at each fixed width

At the same \((A_*,W_*)\), initialize \(w=0\). All second-layer activation derivatives vanish, so the hidden parameters remain fixed. Every readout follows
\[
\dot w_i=3-10w_i,\qquad
w_i(t)=\frac3{10}(1-e^{-10t}),
\qquad
L(t)=\frac1{20}+\frac9{20}e^{-20t}.
\]
This trajectory enters the attracting neighborhood just proved. Continuous dependence up to its finite entry time gives an open neighborhood of \((A_*,W_*)\) in the initial \(w=0\) slice whose trajectories have limit loss \(1/20\). The Gaussian initialization has a strictly positive density on this slice, so its probability is positive at each fixed width.

The nonconstant-hidden-feature requirement does not destroy this finite-width statement. Perturb only one row of \(W_*\) so that its second-layer preactivation pair becomes \((\pi,\varepsilon)\), leaving other rows at \((\pi,0)\). This can be done arbitrarily close to \(W_*\). At zero readout define
\[
B_2=\operatorname{diag}(\phi_1'(Ax_2)^2),\qquad
q=\phi_2(z_{2,2})\odot\phi_2'(z_{2,2}).
\]
Only one entry of \(q\) is nonzero for sufficiently small nonzero \(\varepsilon\). Differentiating the exact flow at time zero gives
\[
\ddot h_{1,2}(0)=B_2W^\top q,
\qquad
\ddot z_{2,2}(0)=
\left(\frac{\|h_{1,2}\|^2}{n}I+WB_2W^\top\right)q.
\]
The first expression is nonzero because all diagonal entries of \(B_2\) are positive and the perturbed row of \(W\) is nonzero. In the second expression the parenthesized matrix is positive definite. Multiplying its distinguished component by \(\phi_2'(\varepsilon)\) shows
\(\ddot h_{2,i2}(0)=\phi_2(\varepsilon)\phi_2'(\varepsilon)^2K_{ii}>0\).
Thus both hidden feature matrices vary along this perturbed trajectory. These two nonzero derivatives persist on an open neighborhood contained in the attracting initial neighborhood. This proves, for every fixed \(n\ge2\), a positive-probability event satisfying all three requested event conditions.

This is not a width-uniform lower bound. The neighborhoods and their Gaussian probabilities depend on \(n\), and requiring all second-layer rows to lie near one prescribed feature corner can have probability decaying exponentially with width. No lower bound independent of \(n\) has been obtained.

## Why a shallow sentinel argument does not yet transfer

For the orthogonal inputs above, the exact preactivation dynamics are
\[
\dot z_{2,a}
=-\frac1n\sum_bD_b(h_{1,b}^\top h_{1,a})
-WB_aW^\top D_a,
\qquad B_a=\operatorname{diag}(\phi_1'(Ax_a)^2).
\]
In a model with independent sample preactivations for every top neuron, an exact activation-extremum corner can remain fixed for every residual history. A corner whose features pair positively with a hypothetical nonzero limiting residual then forces its readout to decrease and eventually change sign. Full-support initialization can supply nearby particles for any fixed time interval.

Here the dense term \(-WB_aW^\top D_a\) moves a row even when that row's own activation derivative vanishes. Thus the exact fixed-corner premise is false. Approximate first-layer extremum coordinates can remain nearly fixed for prescribed finite times, but that gives no invariant for infinite time at each finite width. A dense initial sample in two-dimensional preactivation space does not provide dense coverage of all the row-dependent responses to the evolving first layer.

Likewise, proving \(L_\infty^{(n)}\to0\) in probability would not answer the question: strictly positive random losses can converge to zero while their positivity events have probability one. A finite-width fitting certificate, with a uniform-probability route into its domain, is still required.

## Route status

Proved: global finite-time existence; generic strict initial loss decrease; an admissible positive-loss attracting minimum; and positive-probability bad convergence with moving hidden features at every fixed width.

Refuted: a route asserting that two samples and rank-two first-layer features exclude positive-loss local minima.

Open: whether the prescribed Gaussian initialization reaches some admissible bad attractor with probability bounded below uniformly in width, or whether every admissible setup has a subsequence of widths on which its failure probability tends to zero. Neither the local construction nor finite-time full-support arguments establish either alternative.

## A fixed admissible activation can have positive attracting critical values tending to zero

The missing strict-positivity bridge cannot be supplied by a general assertion that these activations have a positive gap between zero and their positive attracting critical values. The following fixed setup refutes that assertion.

Keep \(x_1=e_1,x_2=e_2\) and \(\phi_1(s)=2+\cos s\), but now take
\[
\phi_2(s)=2+a(s)\cos s,\qquad
a(s)=\frac1{1+e^{-s}},\qquad y=(1,3)^\top.
\]
This activation is holomorphic on \(|\operatorname{Im}z|<\pi\). On the smaller common strip \(|\operatorname{Im}z|<\rho=\pi/4\), put \(r=e^{-\operatorname{Re}z}\). Since
\[
|1+re^{-i\operatorname{Im}z}|^2
=1+r^2+2r\cos(\operatorname{Im}z)\ge1+r^2,
\]
we have \(|a(z)|\le1\), \(|a'(z)|\le r/(1+r^2)\le1/2\), and therefore
\[
|\phi_2'(z)|\le\tfrac32\cosh\rho.
\]
On the real line \(0<a(s)<1\), so \(1<\phi_2(s)<3\).

For every sufficiently large integer \(k\), there is a unique local maximum point \(b_k\in(2k\pi,2k\pi+\pi/4)\) and a unique following local minimum point \(c_k\in((2k+1)\pi,(2k+1)\pi+\pi/4)\). To verify this, write
\[
\phi_2'(s)=a(s)\cos s\,[1-a(s)-\tan s].
\]
On each indicated interval the bracket changes from positive to negative and has derivative \(-a'(s)-\sec^2s<0\). Its zero is unique; the sign of \(\cos s\) makes the even interval's critical point a strict maximum and the odd interval's critical point a strict minimum. The second derivative is nonzero at both points. Define their values by
\[
M_k=\phi_2(b_k),\qquad m_k=\phi_2(c_k).
\]
Because \(a(s)\to1\) and the critical-point offsets tend to zero,
\[
M_k\longrightarrow3,\qquad m_k\longrightarrow1,
\qquad 1<m_k<2<M_k<3.
\]

At any width \(n\ge2\), choose rank-two first-layer features and prescribe every second-layer preactivation row to be \((c_k,b_k)\). Set all readouts to
\[
\gamma_k=\frac{m_k+3M_k}{m_k^2+M_k^2}>0.
\]
Then the output is \(\gamma_k(m_k,M_k)\), the projection of \(y\) onto the line spanned by \((m_k,M_k)\). The residual components satisfy
\[
r_{k,1}=\frac{M_k(3m_k-M_k)}{m_k^2+M_k^2}>0,
\qquad
r_{k,2}=-\frac{m_k(3m_k-M_k)}{m_k^2+M_k^2}<0.
\]
In a sufficiently small parameter neighborhood every readout remains positive, each first-sample feature is at least \(m_k\), and each second-sample feature is at most \(M_k\). Hence every nearby output satisfies \(f_2\le(M_k/m_k)f_1\). Since \(M_k/m_k<3\), the displayed output is the projection of \(y\) onto this halfspace and is a positive-loss local minimum. The strict local extrema and the two strict residual signs make the Hessian positive in the same normal coordinates as above, so the minimum has an open attracting neighborhood.

Its critical value is
\[
L_k=\frac{(3m_k-M_k)^2}{2(m_k^2+M_k^2)}>0,
\qquad L_k\longrightarrow0.
\]
Starting instead with zero readout and these exact hidden extrema keeps the hidden parameters fixed and gives
\[
w_i(t)=\gamma_k\bigl(1-e^{-(m_k^2+M_k^2)t}\bigr).
\]
Thus each such minimum also has a positive-probability initial basin in the zero-readout Gaussian slice at every fixed width. Small perturbations give moving hidden features as in the preceding construction. The setup is realizable by using two distinct feature rows and signed readouts, and \(Q_2\) is positive definite by the same full-density argument.

This establishes absence of a uniform positive gap among bad attracting loss values even within one fixed admissible setup and one fixed width. It does not establish that the union of these basins has probability bounded below as width increases. The Gaussian tails of the increasingly distant extrema are an additional quantitative obstacle, not a resolved probability mechanism.

## A valid deterministic certificate from a finite-time state

A conditioning-dependent certificate does not require a positive gap among all bad critical values. Use the mobility coordinates
\[
u=(A/\sqrt n,\,W,\,w/\sqrt n),
\]
with their ordinary product Euclidean/Frobenius norm, so that the prescribed dynamics become \(\dot u=-\nabla_u L\). Let \(F(u)=(f_1(u),f_2(u))^\top\), \(r(u)=F(u)-y\), and let \(J(u)=DF(u)\) be its two-row Jacobian.

At a finite-time state \(u_*\), suppose \(J(u_*)\) has smallest singular value \(\sigma>0\). Choose \(R>0\) and a verified bound \(\beta\) such that
\[
\|J(u)-J(v)\|_{\mathrm{op}}\le\beta\|u-v\|
\quad (u,v\in\overline B(u_*,R)),
\qquad \beta R\le\sigma/2.
\]
If
\[
\|r(u_*)\|<\sigma R/2,
\]
then the subsequent trajectory stays in this ball, converges in parameter space, and fits exactly. In particular, when an available Lipschitz bound is valid on the corresponding ball, one may take \(R=\sigma/(2\beta)\) and use the sufficient inequality
\[
\|r(u_*)\|<\frac{\sigma^2}{4\beta}.
\]
This last statement is not permission to choose a radius without checking that the same \(\beta\) is valid on that radius.

To prove the certificate, as long as the solution is in the ball, singular-value perturbation gives \(s_{\min}J(u)\ge\sigma/2\). Put \(s(t)=\|r(u(t))\|\). Before it reaches zero,
\[
\dot s=-\frac{\|J^\top r\|^2}{s},\qquad
\|\dot u\|=\|J^\top r\|\ge\frac\sigma2s.
\]
Consequently,
\[
\dot s\le-\frac{\sigma^2}{4}s,
\qquad
\|\dot u\|\le-\frac2\sigma\dot s.
\]
Integrating the second inequality bounds every subsequent path length by
\(2\|r(u_*)\|/\sigma<R\). This prevents a first exit from the ball. The first inequality now holds for all subsequent time and gives exponential residual decay. The finite total path length makes \(u(t)\) Cauchy, and continuity gives zero residual at its limit. If the residual reaches zero in finite time the vector field vanishes there, which gives the same conclusion.

The Jacobian's three parameter blocks, with rows indexed by sample \(a\), are
\[
J_{a,A}=\frac1{\sqrt n}\operatorname{vec}\!\left(
[\phi_1'(z_{1,a})\odot W^\top(w\odot\phi_2'(z_{2,a}))]x_a^\top\right)^\top,
\]
\[
J_{a,W}=\frac1n\operatorname{vec}\!\left(
(w\odot\phi_2'(z_{2,a}))h_{1,a}^\top\right)^\top,
\qquad
J_{a,w}=h_{2,a}^\top/\sqrt n.
\]
Thus \(JJ^\top\succeq H_2^\top H_2/n\), and the smallest eigenvalue of the current readout feature Gram matrix supplies a computable lower bound for \(\sigma^2\). A valid local \(\beta\) exists on every finite ball: the strip derivative bound implies a uniform real-axis second-derivative bound by Cauchy's formula, and the finite network map has a continuous Hessian on the compact ball. Its numerical size, and especially its width dependence, still require control.

This yields a precise bridge that a population convergence argument would have to establish with high probability at a finite time. Population loss tending to zero alone does not establish that it eventually satisfies the state-dependent inequality: the smallest singular value can shrink, and the needed local Lipschitz bound can grow.

The accumulating-minimum construction also refutes a weaker proposed certificate consisting only of sufficiently small loss and full-rank \(H_2\). Fix any \(n\ge2\) and any \(\varepsilon>0\). Choose \(k\) so that \(L_k<\varepsilon/2\), and perturb one row's second-sample preactivation slightly off its strict maximum inside the attracting neighborhood. Leave another row at the corner. Then the two feature rows \((m_k,\phi_2(b_k+\delta))\) and \((m_k,M_k)\) are linearly independent, so \(H_2\) has rank two; the loss remains below \(\varepsilon\) for small enough nonzero \(\delta\). Nevertheless the trajectory converges to positive loss \(L_k\). Quantitative conditioning and neighborhood control are therefore essential to this local route.

## Exact fitting under an exact scalar output symmetry

There is a stronger unconditional statement on every trajectory whose outputs stay in the label direction. It applies at finite width whenever that symmetry holds exactly. It also applies to a population flow represented on a probability space, provided that flow has the same readout, residual, and dissipation identities; no compactness or boundedness assumption is needed in the proof. Establishing existence and these identities for a particular population construction is a separate prerequisite.

Let \(Y=\|y\|>0\), \(e=y/Y\), and suppose the exact trajectory satisfies
\[
f(t)=\alpha(t)y,\qquad w(0)=0,\qquad
\kappa_0=e^\top Q_2(0)e>0,
\quad Q_2=H_2^\top H_2/n.
\]
Let \(K=JJ^\top\) be the full tangent matrix in mobility coordinates and define
\[
\kappa(t)=e^\top K(t)e,\qquad
u(t)=\|w(t)\|^2/n.
\]
Before exact fitting, the residual dynamics and readout equation give
\[
\dot\alpha=(1-\alpha)\kappa,
\qquad
\dot u=2\alpha(1-\alpha)Y^2.
\]
Starting at \(\alpha(0)=0\), the first equation preserves \(0\le\alpha<1\), unless fitting occurs in finite time and the flow stops. Since \(K(0)=Q_2(0)\), \(\dot\alpha(0)=\kappa_0>0\).

Readout linearity and Cauchy–Schwarz give the decisive inequality
\[
\alpha^2Y^2=\left(\frac1n w^\top H_2e\right)^2
\le u\,e^\top Q_2e\le u\kappa.
\]
For \(t>0\) with \(\alpha(t)>0\), therefore,
\[
\frac{d}{dt}\frac{u}{\alpha^2}
=\frac{2(1-\alpha)}{\alpha^3}
\left(\alpha^2Y^2-u\kappa\right)\le0.
\]
At initialization \(\dot w(0)=H_2(0)y\), whence
\[
u(t)=Y^2\kappa_0t^2+o(t^2),\qquad
\alpha(t)=\kappa_0t+o(t),
\qquad
\lim_{t\downarrow0}\frac{u(t)}{\alpha(t)^2}=\frac{Y^2}{\kappa_0}.
\]
Combining these formulas yields
\[
u(t)\le\frac{Y^2}{\kappa_0}\alpha(t)^2,
\qquad
\kappa(t)\ge\frac{\alpha(t)^2Y^2}{u(t)}\ge\kappa_0.
\]
Thus the tangent eigenvalue in the active label direction cannot degenerate, and
\[
\|r(t)\|\le Ye^{-\kappa_0t},\qquad
L(t)\le\tfrac12Y^2e^{-2\kappa_0t}.
\]
The full mobility-coordinate parameter path has finite length:
\[
\int_0^\infty\|\dot u_{\rm par}(t)\|\,dt
=Y\int_0^1\frac{d\alpha}{\sqrt{\kappa}}
\le\frac{Y}{\sqrt{\kappa_0}},
\]
where \(u_{\rm par}=(A/\sqrt n,W,w/\sqrt n)\); this distinct subscript avoids confusing the parameter vector with the scalar readout norm \(u\). Also the internal time
\[
\tau(t)=\int_0^t(1-\alpha(s))\,ds
\]
has \(\tau(\infty)\le1/\kappa_0\). Hence neither infinite scalar-mode training time nor scalar-mode parameter escape can explain a failure of a finite-width bridge.

For equal labels, exchange symmetry enforces \(f_1=f_2\) in a deterministic exchange-invariant population flow. For opposite equal-amplitude labels, exchanging samples and negating the readout preserves the labeled problem and enforces \(f_1=-f_2\). In both cases the lemma gives exponential fitting once that population flow and its symmetry are justified. Gaussian finite-width initializations have the symmetry in distribution, not trajectory by trajectory, so the lemma does not assert exact scalar alignment for them.

The transverse eigenvalue of \(K\) is not bounded by this argument. To obtain a typical finite-width theorem, one still needs either positive transverse conditioning at the limiting population endpoint or a uniform stability argument for its possible degeneracy. Finite internal time alone does not establish either property for the dense coupled network.

## Equal labels also admit accumulating asymmetric bad minima

The finite-width symmetry issue is substantive. Take \(x_1=e_1,x_2=e_2\), \(y=(1,1)\), \(\phi_1=2+\cos\), and
\[
\phi_2(s)=1+\frac{s+\tfrac14\cos(8s)}{1+s^2}.
\]
This activation is positive on the real line, since \(|s|/(1+s^2)\le1/2\) and \((1/4)/(1+s^2)\le1/4\). It is holomorphic on \(|\operatorname{Im}z|<1\) and has bounded derivative on every strictly narrower strip: its rational factors are uniformly bounded there and decay at horizontal infinity, while the trigonometric factors are bounded on each fixed strip.

Its derivative satisfies, with a remainder tending to zero together with its derivative on fixed-size intervals as \(|s|\to\infty\),
\[
s^2\phi_2'(s)=-1-2\sin(8s)+O(1/|s|).
\]
The simple zeros of the leading periodic expression therefore give strict local maxima in the negative tail and strict local minima in the positive tail. More explicitly, use small fixed neighborhoods of phases \(8s=-\pi/6+2\pi m\) for maxima and \(8s=7\pi/6+2\pi m\) for minima; the leading derivative is bounded away from zero there with the required sign, and the displayed remainder preserves the crossing for large \(|m|\).

Let \(a_k\) be a negative-tail local maximum value and \(b_k\) a positive-tail local minimum value, with the corresponding arguments tending to opposite infinities. Then
\[
0<a_k<1<b_k,\qquad a_k\to1,\quad b_k\to1.
\]
Prescribe every top feature row to \((a_k,b_k)\), using rank-two first-layer features, and set every readout to \(\gamma_k=(a_k+b_k)/(a_k^2+b_k^2)>0\). In a small neighborhood, positive readouts and the local extrema force \(f_2\ge(b_k/a_k)f_1\). The resulting prediction is the projection of \((1,1)\) onto this halfspace. It is an attracting positive-loss minimum by the same normal-Hessian argument as before, with
\[
L_k=\frac{(b_k-a_k)^2}{2(a_k^2+b_k^2)}>0,\qquad L_k\to0.
\]
The residual has components
\[
r_1=-\frac{b_k(b_k-a_k)}{a_k^2+b_k^2},\qquad
r_2=\frac{a_k(b_k-a_k)}{a_k^2+b_k^2}.
\]
Its component orthogonal to the equal-label direction is of first order in \(b_k-a_k\), while its component along that direction is of second order. This is the precise local geometry by which small symmetry breaking can produce strictly positive small loss while leaving the scalar population fit intact.

Each bad minimum is reachable from an open set in the zero-readout initialization slice, by starting at the exact hidden extrema and then perturbing the finite-time trajectory into its attracting neighborhood. The Gaussian probability is positive for every fixed width; no width-uniform lower bound follows. These particular centers move into Gaussian tails, so the construction does not establish instability near the typical population endpoint.

## Opposite labels admit the same finite-width obstruction

For completeness, use \(y=(1,-1)\), keep \(\phi_1=2+\cos\), and take
\[
\phi_2(s)=\tanh s-\frac1{\sqrt{1+s^2}}
+\frac{\sin(8s)}{4(1+s^2)}.
\]
The square root is the analytic branch positive on the real axis; it exists on \(|\operatorname{Im}z|<1\) because \(\operatorname{Re}(1+z^2)>0\) there. This activation and its derivative are bounded on any smaller strip. As \(s\to+\infty\) and \(s\to-\infty\), respectively,
\[
s^2\phi_2'(s)=1+2\cos(8s)+o(1),\qquad
s^2\phi_2'(s)=-1+2\cos(8s)+o(1),
\]
with the corresponding local derivative control. Hence strict local maxima exist in both tails. Positive-tail maximum values \(a_k\) satisfy \(0<a_k<1\) and tend to \(1\); negative-tail maximum values can be written \(-b_k\), with \(b_k>1\) tending to \(1\).

Set every top feature row to \((a_k,-b_k)\) and every readout to \((a_k+b_k)/(a_k^2+b_k^2)>0\). Locally both features can only decrease from their maxima, so
\[
b_k f_1+a_k f_2\le0.
\]
The target \((1,-1)\) lies strictly outside this halfspace. The prescribed prediction is its orthogonal projection, with loss
\[
L_k=\frac{(b_k-a_k)^2}{2(a_k^2+b_k^2)}>0,
\qquad L_k\to0.
\]
Both residual components are negative, and both activation curvatures are negative, so the normal Hessian is positive and the minimum is attracting. The same zero-readout exact-corner trajectory and continuity argument give positive-probability bad basins at each finite width. Realizability and positive-definite recursive Gaussian \(Q_2\) follow as in the earlier constructions.

These equal- and opposite-label examples refute a universal finite-width fitting claim based solely on population symmetry. They leave the original width-uniform probability question open.

## Partial finite-clock support result and its two uniformity gaps

For this paragraph only, assume both activations themselves are bounded on the real line, in addition to their bounded derivatives. This is true of all the explicit examples above but is stronger than the original admissible-class assumptions.

At an exact scalar-mode trajectory, the internal clock removes the scalar residual factor. The resulting intrinsic equation is
\[
\frac{d\theta}{d\tau}=M\nabla_\theta(y\cdot f),
\]
where \(M\) is the original block mobility. Consider this intrinsic equation for arbitrary hidden initialization and zero initial readout, without imposing subsequent scalar alignment. Fix a finite internal horizon \(T\). If \(B_\ell=\sup|\phi_\ell|\), \(D_\ell=\sup|\phi_\ell'|\), and \(Y_1=|y_1|+|y_2|\), direct integration gives
\[
|w_i(\tau)|\le Y_1B_2T,
\qquad
\|W(\tau)-W(0)\|_F\le C_T,
\]
and
\[
\|A(\tau)-A(0)\|_F
\le C'_T\sqrt n\,(1+\|W(0)\|_{\rm op}),
\qquad 0\le\tau\le T.
\]
Here \(C_T,C'_T\) depend on the activation bounds, labels, and horizon, but not on the initial hidden parameters or width. For the second bound, each row of \(dW/d\tau\) has norm at most \(Y_1D_2B_1|w_i|/\sqrt n\). For the third bound, use
\[
\left\|\frac{dA}{d\tau}\right\|_F
\le Y_1D_1D_2\|W\|_{\rm op}\|w\|,
\qquad
\|W\|_{\rm op}\le\|W(0)\|_{\rm op}+C_T.
\]
These bounds also prove global existence of this intrinsic equation on every finite internal horizon.

At each fixed width and fixed finite \(\tau\), the map from initial hidden parameters to current hidden parameters is surjective. To see this, write
\[
(A_\tau,W_\tau)=(A_0+\Delta A(A_0,W_0),\,
W_0+\Delta W(A_0,W_0)).
\]
Given arbitrary desired hidden parameters \((A_f,W_f)\), define
\[
\Psi(A_0,W_0)=
(A_f-\Delta A(A_0,W_0),\,
W_f-\Delta W(A_0,W_0)).
\]
Choose the Frobenius-radius bounds
\[
R_W=\|W_f\|_F+C_T,
\qquad
R_A=\|A_f\|_F+C'_T\sqrt n(1+R_W).
\]
The preceding inequalities show that \(\Psi\) maps the product of the closed balls of radii \(R_A,R_W\) into itself. This product is a nonempty compact convex subset of a finite-dimensional real vector space, and continuous dependence of the ODE makes \(\Psi\) continuous. Brouwer's fixed-point theorem therefore gives a fixed point, which is an initial hidden state mapping to \((A_f,W_f)\).

The intrinsic flow depends real analytically on its initial parameters: local analytic ODE dependence follows by the locally convergent holomorphic Picard construction, and finitely many local flow maps cover any one finite trajectory segment. Consequently the sum of squares of all two-by-two minors of \(H_2(\tau)\) is a real analytic function of \((A_0,W_0)\). Surjectivity and the existence of hidden configurations with rank-two \(H_2\) show that this analytic function is not identically zero. Its zero set has Lebesgue measure zero. The Gaussian initialization has a positive density, so
\[
Q_2^{(n)}(\tau)\succ0\quad\text{almost surely}
\]
for every fixed finite width and every fixed finite intrinsic time.

This is a partial result, not the requested finite-width-to-population bridge. Two distinct gaps remain:

1. **Quantitative support at the endpoint.** Surjectivity and almost-sure positive definiteness do not give a lower bound on \(\lambda_{\min}Q_2^{(n)}(\tau)\) uniform in width. The Gaussian probability of the constructed preimage neighborhoods may tend to zero. Positive-definite matrices at every finite width can converge to a singular population matrix. These bounds therefore do not establish transverse positive definiteness at the scalar population endpoint.
2. **Stability of the actual finite-width dynamics.** Even if the scalar intrinsic trajectory is well controlled until its finite endpoint, an actual finite-width Gaussian trajectory generally has a transverse residual. Its original dynamics therefore are not a scalar time change of the intrinsic equation just analyzed. A uniform neighborhood of attraction to exact fitting, or a separate quantitative control of this transverse perturbation through the endpoint, remains unproved.

The original activation class also permits unbounded activations with bounded derivatives, for which the bounded-activation properness argument above does not apply as stated. The scalar-mode fitting theorem itself did not require bounded activations.

Final route status: the scalar-mode theorem, the finite-width positive-probability bad basins, the accumulating bad critical values, and the bounded-activation finite-clock support statement are proved as stated. The original width-uniform existence question remains unresolved.
