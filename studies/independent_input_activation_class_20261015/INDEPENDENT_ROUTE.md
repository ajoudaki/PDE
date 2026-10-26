# Independent route: input independence, landscape, and an exact one-sample theorem

This is a fresh prompt-only analysis. The only scientific input is the supplied network and target; no book, study history, experiments, external results, or other agents' research were consulted. The canonical-notation and conjecture-investigation skills were applied. All mathematical claims below are proved here.

**Outcome.** For one training sample, both activations may be arbitrary nonlinear \(C^2\) functions: whenever the initialized last hidden feature is nonzero, the exact training flow fits every label exponentially, at a rate bounded below by its initial readout kernel. Bounded derivatives give a width-independent positive rate with probability tending to one. No parameter boundedness assumption is needed; a finite total parameter-path bound follows from the proof. For general linearly independent inputs, everywhere nonzero activation derivatives give a strong landscape statement, but this route does **not** prove all-time fitting. The unresolved steps are stated explicitly below.

## 1. Exact setup and global existence

Let \(X=[x_1,\ldots,x_m]\in\mathbb R^{d\times m}\) have linearly independent unit columns, and let \(y\in\mathbb R^m\). The parameters have shapes \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Define, entrywise,

\[
S=AX,\qquad U=\phi_1(S),\qquad Z=WU,\qquad H=\phi_2(Z),
\qquad f=\frac1n H^\top w,\qquad r=f-y,
\qquad \mathcal L=\frac1m\|r\|^2.
\]

Write \(u_a,z_a,h_a\) for sample columns. Both scalar activations are fixed \(C^2(\mathbb R)\) functions. Initialization is

\[
(A_0)_{ij}\overset{\mathrm{iid}}\sim N(0,1),\qquad
(W_0)_{ij}\overset{\mathrm{iid}}\sim N(0,1/n),\qquad w_0=0,
\]

with \(A_0,W_0\) independent. The specified flow is

\[
\dot A=-n\nabla_A\mathcal L,\qquad
\dot W=-\nabla_W\mathcal L,\qquad
\dot w=-n\nabla_w\mathcal L.
\]

For \(D_1=\phi_1'(S)\) and \(D_2=\phi_2'(Z)\), its exact formulas are

\[
\begin{aligned}
\dot w&=-\frac2m Hr,\\
\dot W&=-\frac{2}{mn}\bigl(wr^\top\odot D_2\bigr)U^\top,\\
\dot A&=-\frac2m\left[W^\top\bigl(wr^\top\odot D_2\bigr)\odot D_1\right]X^\top.
\end{aligned}
\]

The energy identity is

\[
-\dot{\mathcal L}
=\frac1n\|\dot A\|_F^2+\|\dot W\|_F^2+\frac1n\|\dot w\|^2.
\tag{1}
\]

In particular the flow exists for every finite time without assuming bounded activations or bounded parameters. Indeed, on an existence interval ending at finite \(T\), Cauchy–Schwarz and (1) give

\[
\|A(t)-A_0\|_F\le\sqrt{nt\mathcal L(0)},\quad
\|W(t)-W_0\|_F\le\sqrt{t\mathcal L(0)},\quad
\|w(t)\|\le\sqrt{nt\mathcal L(0)}.
\tag{2}
\]

Thus the finite-dimensional state stays in a bounded set up to \(T\). The \(C^1\) vector field is bounded and locally Lipschitz on a slightly larger compact set, so the solution has a limit at \(T\) and the local solution from that limit extends it. Estimate (2) is only a finite-time bound; it is not an all-time boundedness result.

For later use, define

\[
b_a=\phi_1'(Ax_a)\odot W^\top\bigl(w\odot\phi_2'(z_a)\bigr).
\]

The residual obeys

\[
\dot r=-\frac2m Kr,\qquad
K_{ab}=\frac{h_a^\top h_b}{n}
+\frac{(u_a^\top u_b)
\bigl[(w\odot\phi_2'(z_a))^\top(w\odot\phi_2'(z_b))\bigr]}{n^2}
+\frac{(x_a^\top x_b)(b_a^\top b_b)}n.
\tag{3}
\]

Each summand is positive semidefinite, and

\[
\dot{\mathcal L}=-\frac4{m^2}r^\top Kr.
\tag{4}
\]

## 2. Complete theorem for one sample

**Theorem.** Suppose \(m=1\), \(w_0=0\), and

\[
k_0=\frac1n\|h_1(0)\|^2>0.
\]

Then for every \(y\in\mathbb R\), with both hidden layers trained at exactly the prescribed mobilities,

\[
K(t)\ge k_0,\qquad
\mathcal L(t)\le y^2 e^{-4k_0t}\qquad(t\ge0).
\tag{5}
\]

Moreover the full parameter curve has total length at most \(|y|/\sqrt{k_0}\) in the constant metric

\[
\| (\Delta A,\Delta W,\Delta w)\|_*^2
=\frac{\|\Delta A\|_F^2}{n}+\|\Delta W\|_F^2+
\frac{\|\Delta w\|^2}{n}.
\tag{6}
\]

Consequently all parameters converge to finite limits and the limit fits the label. No sign, monotonicity, convexity, analyticity, boundedness, or homogeneity condition on either activation is used beyond \(C^2\) regularity and \(k_0>0\).

**Proof.** The case \(y=0\) is stationary and immediate. Otherwise put \(b=|y|>0\), \(g=\operatorname{sgn}(y)f\), and \(q=\|w\|^2/n\). The scalar form of (3) and the exact readout update give

\[
\dot g=2(b-g)K,\qquad \dot q=4(b-g)g.
\tag{7}
\]

The readout contribution to the kernel and Cauchy–Schwarz give, whenever \(q>0\),

\[
K\ge \frac{\|H\|^2}{n}\ge\frac{f^2}{q}=\frac{g^2}{q}.
\tag{8}
\]

Because \(w_0=0\), the other two kernel summands vanish initially, so \(K(0)=k_0\). Also

\[
w(t)=2yH(0)t+o(t),\quad
g(t)=2bk_0t+o(t),\quad
q(t)=4b^2k_0t^2+o(t^2).
\]

Thus \(g,q>0\) for sufficiently small positive time and

\[
\lim_{t\downarrow0}\frac{g(t)^2}{q(t)}=k_0.
\tag{9}
\]

Equation (7) preserves \(0\le g\le b\). Up to any time when the residual vanishes, \(g,q>0\) and

\[
\frac{d}{dt}\frac{g^2}{q}
=\frac{4(b-g)g}{q}\left(K-\frac{g^2}{q}\right)\ge0.
\tag{10}
\]

Equations (8)–(10) prove \(K\ge k_0\). If the residual reaches zero, the state is stationary, so the conclusion persists. Since \(\mathcal L=(b-g)^2\), (4) now gives (5).

Finally, by (1), the metric speed is \(2(b-g)\sqrt K\). Using (7) and \(K\ge k_0\),

\[
\int_0^\infty\| (\dot A,\dot W,\dot w)\|_*\,dt
=\int_0^\infty\frac{\dot g}{\sqrt K}\,dt
\le\frac{b}{\sqrt{k_0}}.
\]

A finite-length curve in this finite-dimensional complete metric converges. Continuity and (5) imply exact fitting at the limit. This proves every assertion. 

### Width-independent high-probability rate

Assume now that both activations have bounded real derivatives and are not identically zero. Set, for \(G\sim N(0,1)\),

\[
q_1=\mathbb E[\phi_1(G)^2],\qquad
\kappa=\mathbb E[\phi_2(\sqrt{q_1}G)^2].
\tag{11}
\]

Both constants are finite and strictly positive. The unit input makes the entries of \(A_0x_1\) independent standard Gaussians, so

\[
\frac1n\|u_1(0)\|^2\longrightarrow q_1
\]

in probability. Conditional on \(u_1(0)\), the coordinates of \(W_0u_1(0)\) are independent centered Gaussians with this empirical variance. Bounded activation derivatives give linear growth and Gaussian fourth moments. On the event that the empirical variance lies in a fixed compact interval around \(q_1\), the conditional variance of \(n^{-1}\|h_1(0)\|^2\) is \(O(n^{-1})\). Its conditional mean converges to \(\kappa\) by continuity and dominated convergence. Hence

\[
k_0\longrightarrow\kappa\quad\text{in probability}.
\]

With probability tending to one, simultaneously for every \(t\ge0\) and every fixed scalar label,

\[
\mathcal L(t)\le y^2e^{-2\kappa t},\qquad
\int_0^\infty\| (\dot A,\dot W,\dot w)\|_*dt
\le \frac{\sqrt2|y|}{\sqrt\kappa}.
\tag{12}
\]

The activation functions are fixed before width or label is chosen. In particular this covers two genuinely nonlinear activations from the holomorphic-strip/bounded-derivative class, including two copies of \(\tanh\), two copies of \(\sin\), or different choices in the two layers. The probability statement and rate do not require small labels. Analyticity is not needed for this theorem.

## 3. What input independence proves for multiple samples

The next proposition applies to the broad class

\[
\phi_1'(s)\ne0,\qquad\phi_2'(s)\ne0\qquad(s\in\mathbb R).
\tag{13}
\]

For example, \(\phi_j(s)=s+\varepsilon_j\sin s\) with \(0<|\varepsilon_j|<1\) satisfies (13), is genuinely nonlinear, has a derivative bounded above and below on the real line, and is holomorphic with bounded derivative on every fixed horizontal strip. Condition (13) also permits saturating strictly monotone activations such as \(\tanh\); the proof uses no uniform derivative floor.

**Landscape proposition.** Suppose (13) holds. At any critical point with nonzero residual:

1. If \(w\ne0\), the Hessian has a strictly negative direction.
2. If \(w=0\) and \(W\ne0\), the Hessian has a strictly negative direction.
3. If \(w=W=0\) and \(Ur\ne0\), the Hessian has a strictly negative direction.
4. The remaining possibility is \(w=W=0\), \(Ur=0\), and \(\phi_2(0)\mathbf1^\top r=0\). If \(n>m\), these points also admit arbitrarily small loss-decreasing perturbations, although their Hessian is positive semidefinite.

Thus, for \(n>m\), every local minimum fits the data. This is a landscape conclusion, not a convergence theorem.

**Proof.** First, \(X^\top X\) is invertible, so an arbitrary small sample-preactivation perturbation \(\Delta S\) is realized by

\[
\Delta A=\Delta S(X^\top X)^{-1}X^\top.
\]

Condition (13) makes the entrywise map \(S\mapsto U=\phi_1(S)\) locally invertible. Thus \(U\in\mathbb R^{n\times m}\) can be used as local coordinates for the part of \(A\) seen by the data. Criticality, existence of a negative Hessian direction, and existence of nearby descent points transfer back to \(A\). At a critical point the extra second-derivative term in a coordinate change is zero because the first derivative of the loss is zero.

In these coordinates the loss is

\[
\mathcal L(U,W,w)=\frac1m\left\|\frac1n\phi_2(WU)^\top w-y\right\|^2.
\]

If \(r_a\ne0\), stationarity in \(u_a\) gives

\[
W^\top\bigl(w\odot\phi_2'(z_a)\bigr)=0.
\tag{14}
\]

For item 1, the vector \(p=w\odot\phi_2'(z_a)\) is nonzero. Hence (14) makes the square matrix \(W\) singular. Choose \(v\ne0\) with \(Wv=0\), and let \(\Delta U=ve_a^\top\). This direction has zero first-order output change and zero pure \(U\)-second derivative. Choose \(\Delta W\) with \(p^\top\Delta Wv\ne0\). The mixed loss second derivative is

\[
D_U D_W\mathcal L[\Delta U,\Delta W]
=\frac{2r_a}{mn}p^\top\Delta Wv\ne0.
\]

A quadratic form that is zero on one direction and has a nonzero mixed entry with another direction is indefinite: its restriction has matrix \(\bigl(\begin{smallmatrix}0&c\\c&d\end{smallmatrix}\bigr)\), of determinant \(-c^2<0\). This proves item 1.

For item 2, choose a nonzero row \(W_i\), put \(\Delta U=W_i^\top e_a^\top\), and choose \(\Delta w=e_i\). At \(w=0\), the pure \(U\)-second derivative is zero, whereas

\[
D_U D_w\mathcal L[\Delta U,\Delta w]
=\frac{2r_a}{mn}\phi_2'(z_{ia})\|W_i\|^2\ne0.
\]

The same two-direction argument applies.

For item 3, at \(w=W=0\) the mixed derivative is

\[
D_wD_W\mathcal L[\Delta w,\Delta W]
=\frac{2\phi_2'(0)}{mn}\Delta w^\top\Delta WUr.
\]

It can be made nonzero when \(Ur\ne0\), while the pure \(W\)-second derivative is zero.

For item 4, the listed conditions are exactly the remaining criticality and degeneracy conditions. Since \(n>m\), choose \(v\ne0\) with \(v^\top U=0\). Since \(n\ge2\), choose \(b\ne0\) with \(\mathbf1^\top b=0\). Let

\[
w_\varepsilon=\varepsilon b,\qquad
W_\varepsilon=\varepsilon b v^\top,\qquad
U_\varepsilon=U-\varepsilon\phi_2'(0)v r^\top.
\]

Then

\[
W_\varepsilon U_\varepsilon
=-\varepsilon^2\phi_2'(0)\|v\|^2b r^\top,
\]

and Taylor expansion at zero gives

\[
f_\varepsilon
=-\frac{\varepsilon^3\phi_2'(0)^2\|v\|^2\|b\|^2}{n}r
+O(\varepsilon^5).
\]

The old prediction is zero. Therefore

\[
\mathcal L(U_\varepsilon,W_\varepsilon,w_\varepsilon)-\mathcal L(U,0,0)
=-\frac{2\varepsilon^3\phi_2'(0)^2\|v\|^2\|b\|^2}{mn}\|r\|^2
+O(\varepsilon^5)<0
\]

for sufficiently small positive \(\varepsilon\). The Hessian here consists only of the positive semidefinite readout Gram contribution: all mixed terms just identified vanish and all pure hidden-parameter terms vanish. This completes the proof.

## 4. Exact gaps in the proposed general routes

**Scalar radial argument.** For arbitrary \(m\), the readout norm satisfies

\[
\frac{d}{dt}\frac{\|w\|^2}{n}=-\frac4m r^\top f.
\tag{15}
\]

When \(m=1\), the prediction stays on the interval joining zero and the target, enabling (10). For \(m>1\), residual directions rotate and \(r^\top f\) can vanish with both \(r\ne0\) and \(f\ne0\). Thus neither (10) nor its kernel lower bound has been established for multiple samples. Replacing \(f\) by \(\|f\|\) does not repair the missing sign and alignment information.

**Invertible reparameterization.** Input independence and (13) let \(U\) vary freely locally. If \(W\) is invertible, one can also use \(H\) as local coordinates. The Euclidean gradient flow with the specified mobilities, however, becomes a state-dependent-metric flow in these coordinates. It is not the convex Euclidean flow in the predictions. Neither random invertibility of \(W_0\) nor pointwise nonzero activation derivatives proves a uniform lower bound on this metric along the trajectory. \(W\) may become singular, and saturating derivatives can approach zero.

**Bi-Lipschitz activations.** Uniform bounds \(|\phi_j'|\ge c_j>0\) remove derivative saturation, but do not supply a uniform singular-value bound for the trained \(W\). The first-layer contribution in (3) depends on

\[
W^\top\bigl(w\odot\phi_2'(z_a)\bigr),
\]

which can vanish at bad critical points. A global parameter-space Polyak–Łojasiewicz bound is false: the preceding proposition explicitly describes nonfitting critical points, including higher-order saddles. A theorem would need a bound specifically on trajectories from the prescribed initialization.

**Linear balance identities do not automatically extend.** If \(\phi_2(z)=z\), direct substitution gives the exact matrix invariant

\[
nWW^\top-ww^\top=nW_0W_0^\top.
\tag{16}
\]

For a nonlinear \(\phi_2\), the entrywise factors \(\phi_2'(Z)\) in \(\dot W\) do not cancel the values \(\phi_2(Z)\) in \(\dot w\). Thus (16) cannot be used without a new argument. Positive derivative bounds alone do not make its error sign-definite. Invoking the linear invariant for \(z+\varepsilon\sin z\) would leave an unproved accumulated-error estimate over the entire infinite trajectory.

**Landscape versus convergence.** The proposition rules out nonfitting local minima, but it leaves three logically separate obligations:

1. Exclude a positive-loss limit while parameter norms diverge. The finite-time bound (2) does not do this.
2. Exclude convergence to a finite bad critical point from the actual initialization law. In particular, \(w_0=0\) is a lower-dimensional initialization manifold, so an avoidance result for an ambient absolutely continuous law would not automatically apply.
3. Handle the higher-order bad saddles \(w=W=0\), \(Ur=0\), rather than silently assuming every bad critical point is a strict saddle.

Even a proof resolving these three obligations would initially give asymptotic fitting. A width-uniform exponential rate would require an additional quantitative trajectory estimate.

## 5. Claim status and scope

| Claim | Status | Scope |
|---|---|---|
| Global existence of the exact prescribed flow | Proved above | Every finite width, arbitrary \(m\), \(C^2\) activations |
| All-time exponential fitting and finite total parameter length | Proved above | \(m=1\), \(w_0=0\), \(k_0>0\), arbitrary scalar label |
| Positive width-independent exponential rate with high probability | Proved above | \(m=1\), fixed nonzero \(C^2\) activations with bounded derivatives |
| No nonfitting local minima | Proved above | Independent inputs, \(n>m\), nowhere-zero activation derivatives |
| All-time fitting for arbitrary fixed \(m\) under broad bi-Lipschitz activation conditions | Open in this route | No boundedness or convergence assertion is supplied |
| All-time fitting for arbitrary monotone activations | Not established | Monotonicity alone is not used as a substitute for a trajectory estimate |

The one-sample result is a full theorem within the requested activation class and exact dynamics, but it is a strict subset of the requested data class. The multi-sample landscape result is useful structural progress and does not answer the full all-time question.
