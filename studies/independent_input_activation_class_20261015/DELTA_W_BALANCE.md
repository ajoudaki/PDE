# Delta-W balance and a polynomial residual-clock bound

**Status.** The identities and conditional lemma below are proved here. They do not by themselves prove a persistent first-layer Gram bound. They do show that a separately proved Gram bound gives an all-time fitting and boundedness theorem with a polynomial, rather than exponential, residual-clock budget. The final section states precisely what is still needed for a general bounded first activation.

**Input scope.** Fresh prompt-only attempt, followed by the supervisor's proposed Delta-W identity and requested audit. The derivation below was completed without scientific retrieval, another study, a peer report, or a maintained scientific chapter. Required mathematical/process skills and shared workflow instructions were read. After this derivation was saved, the supervisor requested the complete main-proof check recorded in the final section. This file is an author derivation and collaborative check, not an independent promotion review.

## Setup and assumptions

Let $X\in\mathbb R^{d\times m}$ have fixed linearly independent unit columns, let $y\in\mathbb R^m$, and let both hidden widths be $n$. The network and loss are

\[
B=AX,\qquad U=\phi_1(B),\qquad Z=WU,\qquad H=\phi_2(Z),
\qquad f=H^\top w/n,\qquad r=f-y,
\qquad \mathcal L=\|r\|^2/m.
\]

Here $A\in\mathbb R^{n\times d}$, $W\in\mathbb R^{n\times n}$, and $w\in\mathbb R^n$; scalar activations act entrywise. The gradient-flow mobilities are $(n,1,n)$, and $w(0)=0$. Write $W_0=W(0)$ and $Y=\|y\|$. The case $Y=0$ is stationary and already fits, so assume $Y>0$.

Assume

\[
|\phi_1(z)|\le B_1,\qquad |\phi_1'(z)|\le L_1,
\qquad 0<\mu\le\phi_2'(z)\le L_2,
\qquad |E(z)|\le E_0,
\quad E(z):=\phi_2(z)-z\phi_2'(z).
\]

The activations are smooth, and all constants are finite and fixed independently of width. Denote $a_0=|\phi_2(0)|$, $G=X^\top X$, and assume $\|W_0\|_{\mathrm{op}}\le B_0$. The outer hypotheses include $\phi_2(z)=z+\varepsilon\tanh z$ for every fixed $\varepsilon>0$, and the convex examples $\phi_2(z)=z+\varepsilon\log\cosh z$, $0<\varepsilon<1$.

Before the first exact fit, define the residual clock, residual norm, and normalized residual by

\[
s(t)=\frac2m\int_0^t\|r(\tau)\|\,d\tau,
\qquad R=\|r\|,
\qquad q=r/R.
\]

A prime below means $d/ds$, not physical time. Put

\[
b=\|w\|/\sqrt n,\qquad \Delta W=W-W_0,\qquad M=\|W\|_{\mathrm{op}}.
\]

The exact equations in this clock are

\[
\begin{aligned}
w'&=-Hq,\\
W'&=-\frac1n(wq^\top\odot\phi_2'(Z))U^\top,\\
A'&=-[W^\top(wq^\top\odot\phi_2'(Z))\odot\phi_1'(B)]X^\top.
\end{aligned}
\]

All proofs below apply up to any stopping time at which their stated hypotheses remain valid. At an exact fit the physical flow stops.

## Exact energy and Delta-W identities

The residual-clock flow is gradient flow of $R$ in the constant metric with squared norm

\[
\|(\dot A,\dot W,\dot w)\|_g^2
=\|\dot A\|_F^2/n+\|\dot W\|_F^2+\|\dot w\|^2/n.
\]

Indeed, $\nabla R=J^\top q$, where $J$ is the output Jacobian, and the displayed flow is minus this gradient with mobilities $(n,1,n)$. Consequently

\[
R'=-\bigl(\|A'\|_F^2/n+\|W'\|_F^2+\|w'\|^2/n\bigr),
\qquad
\int_0^S\|(A',W',w')\|_g^2\,ds\le Y.
\tag{1}
\]

Cauchy--Schwarz gives, for every $s$ in the clock domain,

\[
b(s)\le\sqrt{Ys},\qquad
\|\Delta W(s)\|_F\le\sqrt{Ys},\qquad
\|A(s)-A(0)\|_F/\sqrt n\le\sqrt{Ys},
\qquad M(s)\le B_0+\sqrt{Ys}.
\tag{2}
\]

The useful additional identity is

\[
\bigl(\|\Delta W\|_F^2-b^2\bigr)'
=\frac2n\sum_{a=1}^m q_a w^\top
\left[E(Z_a)+\phi_2'(Z_a)\odot W_0U_a\right].
\tag{3}
\]

To verify the sign and the initialization term, differentiate both norms and use

\[
\begin{aligned}
(\|\Delta W\|_F^2)'&=-\frac2n\sum_a q_a
w^\top[\phi_2'(Z_a)\odot\Delta WU_a],\\
(b^2)'&=-\frac2n\sum_a q_a w^\top\phi_2(Z_a).
\end{aligned}
\]

Since $\Delta WU_a=Z_a-W_0U_a$, subtraction gives (3). This is a centered norm identity; replacing $\Delta W$ by $W$ loses the bounded initialization term that is useful here.

The bounds on $U$, $E$, and the outer derivative imply

\[
\left|\bigl(\|\Delta W\|_F^2-b^2\bigr)'\right|
\le C_E b,
\qquad C_E=2\sqrt m(E_0+L_2B_0B_1).
\]

For example, each bracket in (3) has Euclidean norm at most

\[
\sqrt n E_0+L_2\|W_0\|_{\mathrm{op}}\|U_a\|
\le\sqrt n(E_0+L_2B_0B_1),
\]

and $\sum_a|q_a|\le\sqrt m$. Both norms in the left side of (3) initially vanish. Therefore, with $I(s)=\int_0^s b(u)\,du$,

\[
\|\Delta W(s)\|_F^2\le b(s)^2+C_E I(s),
\qquad
M(s)^2\le2B_0^2+2b(s)^2+2C_E I(s).
\tag{4}
\]

No lower singular-value estimate for $W$ has been used or obtained. These estimates also justify global existence in physical time: $R\le Y$ implies $s(t)\le2Yt/m$, so (2) prevents finite-time parameter blowup, and the smooth vector field extends the solution.

## A persistent Gram bound gives a polynomial clock budget

Suppose that, throughout a clock interval $[0,S]$,

\[
Q(s):=U(s)^\top U(s)/n\succeq\kappa I_m,
\qquad \kappa>0.
\tag{5}
\]

Set $\Gamma=\kappa\mu^2$. The contribution of $W$-training to the output tangent kernel is

\[
K_W=\frac1n\sum_{i=1}^n w_i^2
\operatorname{diag}(\phi_2'(Z_{i,:}))\,Q\,
\operatorname{diag}(\phi_2'(Z_{i,:}))
\succeq\Gamma b^2 I_m.
\]

Thus (1), equivalently $R'=-q^\top Kq$, gives

\[
\int_0^S b(s)^2\,ds\le Y/\Gamma,
\qquad I(s)\le\sqrt{Ys/\Gamma}.
\tag{6}
\]

Assume that some $s_0>0$, independent of $\kappa$, supplies the strict initial decrease

\[
R(s_0)\le Y-\eta,
\qquad \eta>0.
\tag{7}
\]

The next section proves such a decrease from an initial readout-kernel bound, also independently of $\kappa$. Monotonicity of $R$ and the triangle inequality then give

\[
\|f(s)\|\ge Y-R(s)\ge\eta\qquad(s\ge s_0).
\tag{8}
\]

On the other hand, global Lipschitzness of $\phi_2$ gives

\[
\|f\|\le b\,\|H\|_F/\sqrt n
\le b\sqrt m(a_0+L_2B_1M).
\]

Let $C_f=2m(a_0^2+L_2^2B_1^2)>0$. Combining this estimate with (4) and (6) yields

\[
\eta^2\le C_f b(s)^2
\left[1+2B_0^2+2b(s)^2+2C_E\sqrt{Ys/\Gamma}\right].
\tag{9}
\]

Put

\[
A_1=3+2B_0^2+2C_E\sqrt Y,
\qquad d_0=\min\{1,\eta^2/(C_f A_1)\}>0.
\]

If $b(s)^2<1$, inequality (9) gives the following bound; if $b(s)^2\ge1$, it holds directly by the definition of $d_0$:

\[
b(s)^2\ge\frac{d_0}{1+\sqrt{s/\Gamma}}
\qquad(s\ge s_0).
\tag{10}
\]

For $S\ge2s_0$, integration over $[S/2,S]$, followed by (6), gives

\[
\frac Y\Gamma\ge
\frac{d_0S}{2(1+\sqrt{S/\Gamma})}.
\]

Writing $u=\sqrt S$, this implies

\[
u^2\le \frac{2Y}{d_0\Gamma}
+\frac{2Y}{d_0\Gamma^{3/2}}u,
\]

and hence $u\le\sqrt{2Y/(d_0\Gamma)}+2Y/(d_0\Gamma^{3/2})$. In particular every such interval satisfies

\[
S\le S_*:=2s_0+\frac{4Y}{d_0\Gamma}
+\frac{8Y^2}{d_0^2\Gamma^3}.
\tag{11}
\]

For $0<\kappa\le1$, this is $S_*\le C\kappa^{-3}$, where $C$ depends on the fixed activation, data, label, initialization bounds and the initial kernel lower bound, but not on $n$ or $\kappa$. No label-smallness condition occurs; constants depend on the fixed $Y$.

**Conditional all-time conclusion.** If (5) has been established for the entire physical trajectory, (11) bounds its total residual clock. Equation (2) then proves uniform-in-time bounds on every parameter block, in the stated scaled norms. Since $R(t)$ is nonincreasing and $s(\infty)<\infty$, it follows that $R(t)\to0$: a positive limiting residual would make $s(t)$ grow linearly. The same clock energy gives finite parameter length,

\[
\int_0^{s(\infty)}\|(A',W',w')\|_g\,ds
\le\sqrt{Y s(\infty)},
\]

so all three parameter blocks converge. The output lower bound (8), bounded $H$, and (5) subsequently give $b\ge b_*>0$ and $K\succeq\kappa\mu^2b_*^2I$; thus residual convergence is exponential in physical time after the initial decrease. These conclusions assume only the persistent Gram bound in addition to the displayed, checkable hypotheses; the Gram bound must still be proved for the actual trajectory.

## The initial decrease is uniform in the protection parameter

Assume

\[
H(0)^\top H(0)/n\succeq\lambda_0 I_m,
\qquad \lambda_0>0,
\tag{12}
\]

with $\lambda_0$ fixed independently of the reserve/protection parameter $\kappa$. The energy bound (2), boundedness of $U$, and Lipschitzness give

\[
\frac{\|H(s)-H(0)\|_F}{\sqrt n}
\le C_H\sqrt{Ys},
\qquad
C_H=L_2(B_1\sqrt m+B_0L_1\|X\|_{\mathrm{op}}).
\tag{13}
\]

Indeed, expand $WU-W_0U_0=\Delta WU+W_0(U-U_0)$, and use

\[
\|U\|_F/\sqrt n\le B_1\sqrt m,
\qquad
\|U-U_0\|_F/\sqrt n
\le L_1\|X\|_{\mathrm{op}}\|A-A_0\|_F/\sqrt n.
\]

Also $\|H(0)\|_{\mathrm{op}}/\sqrt n\le B_H:=\sqrt m(a_0+L_2B_0B_1)$. Therefore

\[
\left\|H(s)^\top H(s)/n-H(0)^\top H(0)/n\right\|_{\mathrm{op}}
\le(2B_H+C_H\sqrt{Ys})C_H\sqrt{Ys}.
\]

Choose $s_0\in(0,1]$ sufficiently small that this last bound is at most $\lambda_0/2$ for $s\le s_0$, and also $\lambda_0s_0/2\le Y/2$. The readout contribution then yields $R'\le-\lambda_0/2$, so (7) holds with $\eta=\lambda_0s_0/2$. Both constants are independent of $\kappa$. If the total clock ends before $s_0$, the desired finite-clock conclusion already holds.

For the stated Gaussian initialization, (12) holds with probability tending to one for every fixed bounded continuous nonconstant $\phi_1$ and the stated outer activation. Here is a self-contained route to that fact. The rows of $A_0X$ are independent nondegenerate Gaussians with covariance $G$. The population second-moment matrix

\[
Q_*=\mathbb E[\phi_1(g)\phi_1(g)^\top],\qquad g\sim N(0,G),
\]

is positive definite: if a nonzero $v$ gave zero quadratic form, continuity and Gaussian full support would make $\sum_a v_a\phi_1(g_a)$ identically zero on $\mathbb R^m$; varying a coordinate with $v_a\ne0$ would force $\phi_1$ to be constant. Boundedness gives $Q(0)\to Q_*$ entrywise in probability, and hence a fixed positive lower bound for its least eigenvalue with high probability.

Conditionally on $U_0$, the rows of $Z_0=W_0U_0$ are independent $N(0,Q(0))$. If $Q(0)\succeq k_0 I$, represent one such row as $v+\sqrt{k_0}\,\xi$, where $\xi\sim N(0,I_m)$ is independent of a Gaussian $v$. Conditional on $v$, its transformed coordinates are independent, and

\[
\operatorname{Var}(\phi_2(v_a+\sqrt{k_0}\xi_a)\mid v)
\ge\mu^2 k_0.
\]

To verify this variance inequality, use two independent copies $T,T'$ of the scalar Gaussian and $\operatorname{Var}(\phi_2(T))=\tfrac12\mathbb E[(\phi_2(T)-\phi_2(T'))^2]\ge\mu^2\operatorname{Var}(T)$. Thus the conditional row second-moment matrix is at least $\mu^2k_0I$. Its empirical counterpart converges entrywise in probability: the entries have uniformly bounded variances because $Q(0)_{aa}\le B_1^2$ and $\phi_2$ has at most linear growth. This proves (12) with a fixed $\lambda_0>0$. Finally $\|W_0\|_{\mathrm{op}}\le8$ with probability tending to one: a $1/4$-net of the unit sphere has size at most $9^n$, the bilinear net estimate costs a factor at most two, and each fixed $v^\top W_0u$ has Gaussian variance $1/n$, giving the bound $2\cdot9^{2n}e^{-8n}\to0$.

## Protection estimates supplied by the polynomial bound

The general clock energy gives the previously proposed estimate directly:

\[
\int_0^S M(s)b(s)\,ds
\le\frac23 B_0\sqrt Y S^{3/2}+\frac Y2 S^2.
\tag{14}
\]

Consequently a displacement bound of the form $\delta\int Mb\lesssim\sqrt p$ permits a protection clock of order $p^{1/4}\delta^{-1/2}$ for large clocks, with fixed constants suppressed.

There is also a sharper estimate while (5) holds. Integrating (4), using (6), and applying Cauchy--Schwarz gives

\[
\begin{aligned}
\int_0^S M b\,ds
&\le\left\{\frac Y\Gamma
\left[2B_0^2S+\frac{2Y}\Gamma
+\frac43 C_E\sqrt{\frac Y\Gamma}\,S^{3/2}\right]\right\}^{1/2}.\tag{15}
\end{aligned}
\]

At $S\le C\kappa^{-3}$, $0<\kappa\le1$, the right side is at most $C'\kappa^{-3}$. This estimate improves (14) at the maximal polynomial clock.

To state exactly what this controls, suppose a designated set of first-layer rows starts at least a distance $\rho>0$ from the boundary of a preactivation region on which every relevant coordinate satisfies $|\phi_1'|\le\delta$. Stop each row's monitored preactivation at its first exit. Since

\[
B'=-[W^\top(wq^\top\odot\phi_2'(Z))\odot\phi_1'(B)]G,
\]

the Frobenius norm of the vector of monitored displacements, divided by $\sqrt n$, is at most

\[
\delta L_2\|G\|_{\mathrm{op}}\int_0^S M b\,ds.
\tag{16}
\]

This remains valid when different rows stop at different times: at each time the monitored derivative consists of a subset of the still-unexited rows, and the same Frobenius bound applies. Every exited row contributes at least $\rho^2$ to the squared monitored displacement. Thus the fraction of exited rows is at most

\[
\left(\frac{\delta L_2\|G\|_{\mathrm{op}}}{\rho}
\int_0^S M b\,ds\right)^2.
\tag{17}
\]

If a separate feature-pattern argument yields $\kappa\asymp p$, then (15)--(17), at the maximal clock, require only

\[
\delta\lesssim p^{7/2}
\]

with a sufficiently small constant, to retain a prescribed positive fraction of an initially $p$-dense protected set. This statement controls exits; converting retained rows into a Gram lower bound still requires the actual feature-pattern geometry and its error bounds. It is not a replacement for that step.

## What this resolves, and what it does not

The centered identity resolves the exponential-growth obstruction for a bounded inner activation and a bi-Lipschitz outer activation with bounded Euler defect. A persistent Gram bound now yields an explicit polynomial residual budget, arbitrary fixed labels, parameter boundedness, and fitting.

It does not make the persistent Gram hypothesis automatic for every bounded smooth inner activation. In a Gaussian rare-pattern proof with $p(R)\gtrsim e^{-D R^2}$, the improved sufficient flatness condition has the form $\delta(R)\lesssim e^{-(7/2)D R^2}$, up to fixed constants. Super-Gaussian derivative decay can satisfy this for every fixed data-dependent $D$. Boundedness and smoothness alone impose no such rate; the tail derivative of tanh, for example, decays only exponentially in $R$, so this particular protection mechanism does not close for tanh. This is a limitation of the protection proof, not a counterexample to tanh training.

A separate, simple structural subclass is available if strip analyticity is dropped: a bounded smooth $\phi_1$ with two open constant intervals taking distinct values has permanently fixed Gaussian feature rows with positive probability. Full support of $A_0X$ supplies every binary interval pattern; those pattern vectors span $\mathbb R^m$, so their empirical Gram has a fixed positive lower bound with high probability and remains unchanged forever. The rest of the network continues to obey the full training equations. This gives (5) without tail estimates, but relies on exact plateaus and therefore cannot provide the requested strip-holomorphic example.

No claim that all smooth Lipschitz activations fit is made here. The full strip-analytic theorem still requires the supervisor's separately completed and checked feature-protection construction.

## Requested check of the completed main proof

After the derivation above was saved, the supervisor supplied
STRUCTURAL_STRIP_FITTING.md for a complete mathematical check. I read the
entire file at SHA-256
cd2b0ebfa913f82ca5bace159ac6460902a22247bc0553dddc98aa46d45a4f79.
The checked version contains the full structural theorem, all six proof
steps, the fixed strip-holomorphic example, and realizability.

**Outcome:** no mathematical correction identified in the all-time fitting
proof. In particular:

- The initial-kernel argument gives an exponentially small failure probability:
  the Gaussian integration-by-parts projection is correct, and truncating
  positive outer products before applying Hoeffding preserves a lower Gram
  bound when the omitted expectation is controlled.
- Its singular-value burn-in bound gives the stated \(\lambda_0/4\) readout
  kernel lower bound independently of the later saturation radius.
- The centered identity, \(\kappa^{-3}\) clock bound, and the unconditional
  \(S^2\) stopped-row bound have the correct normalizations.
- The pattern inequality has factor \(m+1\); the perturbation threshold and
  retained count give exactly
  \(\kappa_R=\Delta^2p_R/[16(m+1)]\).
- The limsup tail assumption suffices to select a single finite deterministic
  radius: along its sequence, the positive half-log inverse derivative term
  dominates the Gaussian cost \((13/4)|\log p_R|\).
- Protection is obtained before using the conditional clock bound, so the
  closing argument is not circular. The resulting uniform kernel lower bound
  proves exponential fitting from time zero; finite residual clock and
  its energy identity prove finite total parameter travel.
- For \(\phi_1'(z)=e^{-z^4}\), the strip estimate
  \(|e^{-z^4}|\le e^{8\rho^4}\) is correct. The outer Euler-defect bound
  \(1/2\) and derivative bound \(1+\tfrac12\sec^2\rho\) are also correct.

I did not read the linked STRIP_EXAMPLE_CHECK.md. Its feature-motion claim
can be checked directly from the displayed model, as follows. At initialization
let \(D_\ell\) be the entrywise activation derivatives at the corresponding
layer, and set
\[
V=((H_0y)y^\top)\odot D_2.
\]
For \(y\ne0\), \(H_0\) of full column rank, and positive outer derivatives,
\(V\ne0\). The physical second derivatives are
\[
\ddot U(0)=\frac4{m^2}D_1\odot[(D_1\odot W_0^\top V)G],
\qquad
\ddot Z(0)=\frac4{m^2}VQ+W_0\ddot U(0),
\quad Q=U_0^\top U_0/n.
\]
Invertibility of \(W_0,G\) and positive \(D_1\) give \(\ddot U(0)\ne0\).
Moreover, writing \(T=D_1\odot W_0^\top V\),
\[
\langle V,\ddot Z(0)\rangle_F
=\frac4{m^2}\left[
\operatorname{tr}(V^\top VQ)+\operatorname{tr}(T^\top TG)\right]>0
\]
when \(Q\succ0\). Thus \(\ddot Z(0)\ne0\), and
\(\ddot H(0)=D_2\odot\ddot Z(0)\ne0\), since initial feature velocities
vanish. All needed rank and derivative conditions hold almost surely for
the stated example when \(n\ge m\). This verifies motion of both hidden
feature arrays without assuming a nonlazy approximation.

This was a collaborative mathematical check after participating in the
centered-balance derivation. It is not an isolated review and cannot satisfy
the repository's promotion-review requirement. Historical comparisons to
earlier reports and claims about applying separate compression theorems were
outside this check.
