# Mixed well levels and escape to infinity: exact obstructions

Status: internally derived partial result. The Gaussian probability target remains open. This note gives three new restrictions on routes through small positive losses: an exact projection theorem for convergent features and bounded readouts; its consequence that different levels of the supplied hierarchy cannot coexist at a positive-loss limit; and a finite critical-loss spectrum when the activation has only finitely many critical values. None is an impossibility theorem for the original conjecture.

The scientific inputs were the supervisor's assignment and the complete files `vanishing_loss_traps.md` and `fixed_width_traps.md` in this study. Required mathematical and research-process skills were applied. No other study, repository scientific source, external literature, numerical experiment, or Git operation was used.

## Target and notation

The unresolved target is one fixed admissible two-hidden-layer problem whose exact Gaussian initialization has probability bounded below, uniformly for all sufficiently large widths, of strictly positive infinite-time loss, strict initial descent, and motion of both hidden feature layers. The activations, three unit inputs, and realizable labels must be independent of width. The initialization is unconditioned: independent entries of \(A\) have law \(N(0,1)\), independent entries of \(W\) have law \(N(0,1/n)\), and \(w(0)=0\).

Retain the supplied notation. At width \(n\),

\[
H_1=[\phi_1(Ax_a)]_{a=1}^3\in\mathbb R^{n\times3},\qquad
Z=WH_1,\qquad H_2=\phi_2(Z),\qquad
f=\frac1nH_2^\top w,\qquad r=f-y,\qquad
L=\frac13\|r\|^2.
\]

The constant mobilities are \(n,1,n\) for \(A,W,w\), respectively. In particular, the exact readout equation is

\[
\dot w=-\frac23H_2r. \tag{1}
\]

All limits below take training time to infinity at each fixed width before considering different widths. A statement that bounds the probability uniformly in width is not inferred from any fixed-width result.

## 1. Convergent features and bounded readouts force a projection

**Proposition.** Suppose an exact trajectory satisfies

\[
H_2(t)\longrightarrow H_*\in\mathbb R^{n\times3},\qquad
\sup_{t\ge0}\|w(t)\|<\infty.
\]

Let \(S=\operatorname{range}(H_*^\top)\subset\mathbb R^3\), and let \(P_S\) denote Euclidean orthogonal projection onto \(S\). Then

\[
f(t)\longrightarrow P_Sy,\qquad
L(t)\longrightarrow\frac13\|(I-P_S)y\|^2. \tag{2}
\]

This assertion does not require parameter convergence, convergence of individual readouts, or a full-rank first-layer feature matrix.

**Proof.** Define

\[
Q_* =\frac1nH_*^\top H_*,\qquad
v(t)=\frac1nH_*^\top w(t)\in S.
\]

Boundedness of \(w\) and convergence of \(H_2\) give

\[
f(t)-v(t)=\frac1n(H_2(t)-H_*)^\top w(t)\longrightarrow0.
\]

Both \(f\) and \(r\) are bounded. From (1),

\[
\begin{aligned}
\dot v
&=-\frac23\frac1nH_*^\top H_2(t)(f-y)\\
&=-\frac23Q_*(v-y)+\eta(t),\qquad \eta(t)\longrightarrow0.
\end{aligned}
\]

The error \(\eta(t)\) belongs to \(S\), because both \(\dot v\) and the displayed main term do. Also \(Q_*y=Q_*P_Sy\). Thus \(e=v-P_Sy\in S\) satisfies

\[
\dot e=-\frac23Q_*e+\eta(t).
\]

If \(S=\{0\}\), the conclusion follows directly from \(f-v\to0\). Otherwise the smallest eigenvalue \(\lambda\) of \(Q_*\) restricted to \(S\) is strictly positive. The variation-of-constants formula yields, for \(t\ge T\),

\[
\|e(t)\|
\le e^{-2\lambda(t-T)/3}\|e(T)\|
+\frac{3}{2\lambda}\sup_{s\ge T}\|\eta(s)\|.
\]

First take the upper limit as \(t\to\infty\), then let \(T\to\infty\). This gives \(e(t)\to0\), proving (2).

For the supplied hierarchy, \(2<\phi_2(z)<4\) on the real line. If the readouts are eventually nonnegative, boundedness in this proposition is automatic. Indeed loss descent bounds every output coordinate, while

\[
f_a(t)=\frac1n\sum_iw_i(t)\phi_2(Z_{ia}(t))
\ge\frac2n\sum_iw_i(t)
\]

on that eventual nonnegative branch. Consequently the sum of the readouts, and hence every readout at fixed width, is bounded.

Bounded readouts are a real hypothesis. Algebraically, rows \(v+\varepsilon u\) and \(v-\varepsilon u\), with \(\varepsilon\to0\), can retain a contribution along \(u\) if their readouts are \(1/\varepsilon\) and \(-1/\varepsilon\). Their common feature limit is \(v\), but their output need not approach its span. This observation is not presented as a canonical gradient-flow trajectory; it identifies why feature convergence alone does not justify (2).

## 2. Distinct levels of the supplied hierarchy cannot share a bad endpoint

The supplied activation and labels are

\[
\phi_2(z)=3+\alpha(z)\cos z,\qquad
\alpha(z)=1-\frac1{2(1+z^2)},\qquad
y=(1,1,2)^\top.
\]

For sufficiently large integers \(k\), the existing construction supplies a maximum \(a_k\) near \(2k\pi\), a minimum \(b_k\) near \((2k+1)\pi\), and

\[
M_k=\phi_2(a_k),\quad m_k=\phi_2(b_k),\quad
v_k=(m_k,m_k,M_k)^\top,
\]

with \(2<m_k<3<M_k<4\), \(m_k\to2\), and \(M_k\to4\).

Their ratios are strictly ordered:

\[
m_{k+1}<m_k,\qquad M_{k+1}>M_k,\qquad
\frac{M_{k+1}}{m_{k+1}}>\frac{M_k}{m_k},\qquad
\frac{M_k}{m_k}\longrightarrow2. \tag{3}
\]

To verify the strict inequalities, \(\alpha\) is strictly increasing on the positive half-line. Shifting \(a_k\) by \(2\pi\) places it in the next maximum interval and preserves its positive cosine. Thus

\[
\phi_2(a_k+2\pi)>\phi_2(a_k)=M_k,
\]

and the maximum on the next interval is still larger. Shifting \(b_k\) by \(2\pi\) preserves its negative cosine and strictly lowers the value; the minimum on that next interval is no larger. The unique critical points from the supplied derivation are the maximum and minimum on these intervals, respectively. This proves (3).

Define the additional limiting vector

\[
v_\infty=(2,2,4)^\top=2y.
\]

**Corollary.** Suppose the readouts are bounded and every row of \(H_2(t)\) converges to one vector in

\[
\{v_k:k\ge k_0\}\cup\{v_\infty\}.
\]

Then the limiting loss is positive if and only if every row converges to one identical finite-level vector \(v_k\). In that case the loss is exactly the supplied value

\[
L_k=\frac{2(2m_k-M_k)^2}{3(2m_k^2+M_k^2)}.
\]

**Proof.** All the vectors lie in the plane

\[
\{(s,s,t)^\top:s,t\in\mathbb R\},
\]

which contains \(y\). By (3), any two different vectors in the displayed set are linearly independent and span that plane. If both occur as limiting rows, (2) gives zero limiting loss. If every row tends to \(v_\infty\), its span already contains \(y\), again giving zero loss. If all rows tend to one finite \(v_k\), (2) gives the projection onto that one-dimensional span, whose residual is the previously computed \(L_k>0\).

This includes a useful escape-to-infinity case: if all neurons escape through the hierarchy in such a way that their feature rows approach \((2,2,4)\), and the readouts stay nonnegative, their limiting loss is zero. Escape through this hierarchy does not itself create a positive finite-width residual.

At a finite critical point whose feature rows are already selected from \(\{v_k\}\), the same conclusion follows without any dynamical convergence assumption. Equation (1) gives \(H_2r=0\), while \(f\) belongs to the row span of \(H_2\). Thus \(f\) is the orthogonal projection of \(y\) onto that row span. In particular, a mixture of two distinct symmetric levels is not a positive-loss critical point, even if some readouts are zero or negative.

The restriction to the symmetric row patterns \((m_k,m_k,M_k)\) matters. The activation also permits rows such as \((m_j,m_k,M_\ell)\) with unrelated indices. The corollary does not classify those patterns, rank-deficient hidden limits, or trajectories with nonconvergent features or unbounded signed readouts.

## 3. A finite critical-value set gives a finite critical-loss spectrum

This next obstruction concerns other possible activation designs as well as the periodic example. Define the set of real critical values of the second activation by

\[
\mathcal C=\{\phi_2(z):z\in\mathbb R,\ \phi_2'(z)=0\}.
\]

**Proposition.** If \(\mathcal C\) is finite, the loss values at finite critical points with \(\operatorname{rank}H_1=3\), across all widths, belong to one finite set depending only on \(\mathcal C\) and \(y\). In particular, their strictly positive values have a positive lower bound independent of width, whenever any strictly positive value occurs.

**Proof.** At a critical point, define the residual support

\[
I=\{a\in\{1,2,3\}:r_a\ne0\}.
\]

There are only eight possibilities for \(I\). The exact \(W\)-gradient is

\[
\nabla_WL=
\frac{2}{3n}\operatorname{diag}(w)\phi_2'(Z)
\operatorname{diag}(r)H_1^\top.
\]

Since \(H_1\) has rank three, multiplying on the right by \(H_1(H_1^\top H_1)^{-1}\) shows that

\[
w_i\phi_2'(Z_{ia})r_a=0\quad\text{for every }i,a.
\]

For each active row, meaning \(w_i\ne0\), and each \(a\in I\), its feature value therefore belongs to \(\mathcal C\). Let \(S\subset\mathbb R^I\) be the span of these active rows restricted to \(I\). The output restriction \(f_I\) lies in \(S\). Equation (1), applied to every active row, gives \(r_I\perp S\). Consequently

\[
f_I=P_Sy_I,\qquad
L=\frac13\|(I-P_S)y_I\|^2.
\]

Every such \(S\) is the span of a subset of the finite set \(\mathcal C^I\). Only finitely many spans, and hence only finitely many displayed losses, can occur. This includes the empty active set by taking \(S=\{0\}\). If \(I\) is empty the loss is zero. Taking the minimum of the finitely many positive candidate values proves the positive gap.

For \(\phi_2(z)=3+\cos z\), \(\mathcal C=\{2,4\}\), so infinitely many preactivation wells do not create infinitely many critical losses. Distinct critical *values*, first-layer rank degeneration, or escape without a finite critical limit is needed to evade this proposition. The hierarchy with varying \(m_k,M_k\) does evade it and has the proved sequence \(L_k\downarrow0\) along a subsequence.

A corresponding endpoint statement follows directly from (2). If all limiting feature rows belong to one fixed finite set \(\mathcal V\subset\mathbb R^3\), and readouts stay bounded, the possible limiting losses across all widths form a finite set: use the spans of subsets of \(\mathcal V\). Thus a route using only finitely many asymptotic activation values and finitely many limiting feature patterns cannot produce positive limiting losses tending to zero. For example, if \(\phi_2\) has finite real limits at both infinities and every preactivation coordinate diverges to one of those infinities, only eight feature patterns are available. This statement does not cover finite coordinates taking continuously varying values or unbounded readouts.

## 4. Why these endpoint obstructions do not settle Gaussian probability

The mixed-level corollary does not say that initially different wells cannot synchronize to one common finite level. The exact canonical flow couples their preactivations. For the supplied orthogonal inputs \(x_a=e_a\), write

\[
Q_1(t)=\frac1nH_1^\top H_1,\qquad
D_a(t)=\operatorname{diag}\bigl(\phi_1'(A_{:a})^2\bigr).
\]

Differentiating \(Z=WH_1\) with the stated mobilities gives the exact identity

\[
\dot Z_{:a}=-\frac23\left[
\sum_b r_b Q_{1,ba}\bigl(w\odot\phi_2'(Z_{:b})\bigr)
+r_a WD_aW^\top\bigl(w\odot\phi_2'(Z_{:a})\bigr)
\right]. \tag{4}
\]

The first term couples different samples. The second couples different neurons. At a boundary where one coordinate satisfies \(\phi_2'(Z_{ia})=0\), other terms in (4) need not vanish. Hence the scalar wells of \(\phi_2\) are not automatically invariant coordinate intervals of the network flow. Initial well labels cannot be treated as independent terminal labels.

The existing common-box bound therefore remains a bound on its specified initialization event. It is not a probability bound for synchronization under (4). Conversely, the presence of many individually attracting scalar wells supplies no proof that (4) recruits neurons from those wells into a common finite level.

The precise remaining alternatives are:

1. Prove that unconditioned Gaussian initializations synchronize all relevant feature rows to one finite hierarchy level with probability bounded below uniformly in width, while keeping the exact coupled dynamics.
2. Construct a different compatible family of mixed critical-value patterns that can support a nonzero residual and prove a uniform-probability basin for it.
3. Control a genuinely different escape mechanism involving unbounded signed readouts, nonconvergent features, or first-layer rank degeneration.

No alternative is established here. The results narrow the proposed infinite-hierarchy mechanism: merely keeping different neurons in their different hierarchy levels, or sending all of them to the common limiting feature vector, yields zero loss under the stated boundedness hypotheses. The missing ingredient is a global dynamical statement about Gaussian initialization, not the existence or local attraction of additional small-loss minima.
