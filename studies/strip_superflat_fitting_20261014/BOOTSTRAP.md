# Gaussian saturation reservoir: quantitative bootstrap and unresolved gap

This scoped calculation does **not** prove arbitrary-fixed-label fitting for the
proposed pair. It proves a conditional finite-length mechanism and identifies a
quantitative gap in preserving its first-layer reservoir. The available length
bound is double exponential in the reservoir threshold squared; the proposed
first derivative supplies only double exponential smallness in the threshold.
Increasing the threshold therefore does not close this bootstrap.

Scientific input scope: the supervisor's self-contained assignment, followed by
one supervisor message giving a matching path estimate from another bounded
route. The matching estimate below had already been derived before that message,
but this document is author work, not an isolated independent review. No study
other than the assigned output was read; no maintained scientific text or
external theorem was needed. Required proof, canonical-notation, neural-domain,
and research-process instructions were read. No experiments were run.

## 1. Exact model and metric identities

Let \(X=[x_1,x_2,x_3]\in\mathbb R^{3\times3}\), where the \(x_a\) are unit
vectors and \(x_a\ne\pm x_b\) for \(a\ne b\). Rank two is permitted. Write

\[
 c_1=\int_0^\infty e^{-\cosh u}\,du,\qquad
 \phi_1(z)=c_1^{-1}\int_0^z e^{-\cosh u}\,du,\qquad
 \phi_2(z)=\frac{z}{(1+z^2)^{1/4}}.
\]

For \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\), set

\[
 U=\phi_1(AX),\quad Z=WU,\quad H=\phi_2(Z),\quad
 f=H^\top w/n,\quad r=f-y,\quad \mathcal L=\|r\|^2/3.
\]

Activations act entrywise. Put \(D=\phi_2'(Z)\), also entrywise. The prescribed
physical-time flow with mobilities \((n,1,n)\) is exactly

\[
\begin{aligned}
 \dot w&=-\frac23Hr,\\
 \dot W&=-\frac{2}{3n}(wr^\top\odot D)U^\top,\\
 \dot A&=-\frac23
 \bigl[W^\top(wr^\top\odot D)\odot\phi_1'(AX)\bigr]X^\top.
\end{aligned}
\]

Let \(K\in\mathbb R^{3\times3}\) be the mobility-weighted Gram matrix of the
parameter derivatives of \(f\). Thus \(\dot r=-(2/3)Kr\). Its readout and
second-layer contributions are

\[
 K_w=H^\top H/n,\qquad
 K_W=\frac1n\sum_{i=1}^n w_i^2 D_iG_UD_i,\qquad
 G_U=U^\top U/n,
\]

where \(D_i=\operatorname{diag}(\phi_2'(Z_{i1}),\phi_2'(Z_{i2}),
\phi_2'(Z_{i3}))\). The omitted first-layer contribution is positive
semidefinite, so \(K\succeq K_w+K_W\).

Define the speed and accumulated parameter length by

\[
 v^2=\|\dot A\|_F^2/n+\|\dot W\|_F^2+\|\dot w\|^2/n,
 \qquad \ell(t)=\int_0^t v(s)\,ds.
\]

The gradient-flow identity gives

\[
 v^2=-\dot{\mathcal L}=\frac49r^\top Kr.
\]

Writing \(Y=\|y\|\), monotonicity gives \(|r(t)|\le Y\). Since \(w(0)=0\),

\[
 \frac{\|w(t)\|}{\sqrt n}\le\ell(t),\qquad
 \|W(t)\|_{\rm op}\le\|W(0)\|_{\rm op}+\ell(t),\qquad
 \frac{\|A(t)-A(0)\|_F}{\sqrt n}\le\ell(t).
\]

These are consequences of length, not a priori boundedness assumptions. If
\(Y=0\), the flow is stationary and the target conclusion is immediate; below
\(Y>0\).

## 2. Saturated first features span all three sample directions

The realizable sign vectors

\[
 \bigl(\operatorname{sgn}(a\cdot x_1),
 \operatorname{sgn}(a\cdot x_2),
 \operatorname{sgn}(a\cdot x_3)\bigr)
\]

span \(\mathbb R^3\), including when \(X\) has rank two. To see this, fix an
index \(a\). The plane \(x_a^\perp\) contains a vector lying in neither other
plane: the excluded sets are two proper lines because no two \(x_a\) are
parallel. Two sufficiently close vectors on opposite sides of \(x_a^\perp\)
then have identical other signs and opposite \(a\)-th sign. The difference of
these two sign vectors is a nonzero multiple of the \(a\)-th coordinate vector.
Doing this for all three indices proves the span assertion.

Choose three linearly independent realizable sign vectors \(s^1,s^2,s^3\).
Choose fixed vectors \(b^k\in\mathbb R^3\) in their open sign cells and scale
them so that

\[
 s_a^k b^k\cdot x_a\ge2\quad\text{for every }a,k.
\]

Fix a sufficiently small ball radius \(\eta>0\). For \(R\ge2\), rows of
\(A(0)\) in the disjoint balls \(B(Rb^k,\eta)\) satisfy

\[
 s_a^k A_i(0)\cdot x_a\ge R+1.
\]

The Gaussian density on each ball is at least
\((2\pi)^{-3/2}\exp[-(R\|b^k\|+\eta)^2/2]\). Multiplying by the ball volume
gives constants \(c,C>0\), depending only on the data and chosen cells, such
that each ball has probability at least \(2p_R\), where

\[
 p_R=c e^{-CR^2}.
\]

For independent rows, each count is at least \(p_Rn\) except with probability
at most \(e^{-c'p_Rn}\). One elementary derivation applies Markov's inequality
to \(e^{-N/2}\), where \(N\) is the count, uses
\(\mathbb E e^{-N/2}=(1-q+qe^{-1/2})^n\), and substitutes \(q\ge2p_R\).
A union bound covers the three groups.

For \(u\ge R>0\), convexity gives
\(\cosh u\ge\cosh R+(u-R)\sinh R\). Hence

\[
 0\le1-\phi_1(R)
 \le\frac{e^{-\cosh R}}{c_1\sinh R},\qquad
 \sup_{|z|\ge R}|\phi_1'(z)|
 =\varepsilon_R:=c_1^{-1}e^{-\cosh R}.
\]

Call a selected row surviving at time \(t\) if it has never crossed any of the
three signed thresholds \(s_a^k A_i(t)\cdot x_a=R\). Every surviving row stays
uniformly close to its sign vector. For all sufficiently large \(R\), if fewer
than \(p_Rn/2\) selected rows in total have ceased surviving, then

\[
 G_U(t)\succeq \alpha_R I_3,\qquad \alpha_R=c_Xp_R,
 \tag{1}
\]

with \(c_X>0\) fixed. Here is an explicit justification. Let
\(\sigma=\lambda_{\min}(\sum_k s^k(s^k)^\top)>0\). Each group retains at
least \(p_Rn/2\) rows. Retain equal total row weights \(p_Rn/2\) from each
group, with each row weight at most one. For any \(q\in\mathbb R^3\), use

\[
 (U_iq)^2\ge\tfrac12(s^k\cdot q)^2
 -\|U_i-s^k\|^2\|q\|^2.
\]

Summing gives (1), with \(c_X=\sigma/8\), once the squared distance of each
row from its sign vector is at most \(\sigma/12\).

## 3. A strict initial loss decrease independent of the rare reservoir

With probability \(1-Ce^{-cn}\), there are data-dependent constants
\(B,\kappa>0\), independent of \(R,n,y\), such that

\[
 \|W(0)\|_{\rm op}\le B,\qquad H(0)^\top H(0)/n\succeq\kappa I_3.
 \tag{2}
\]

For completeness, the second assertion can be obtained without using the
large-\(R\) reservoir. Apply Section 2 at one fixed threshold to get
\(G_U(0)\succeq aI\) with exponentially high probability. Always
\(G_U(0)\preceq3I\). Conditional on \(U(0)\), the rows \(Z_i(0)\) are
independent centered Gaussian vectors with covariance \(G_U(0)\). On the
compact covariance interval \(aI\preceq G\preceq3I\), their densities have a
uniform positive lower bound on fixed small balls about the three coordinate
vectors. The images of these three balls under coordinatewise \(\phi_2\)
remain near three linearly independent vectors. The same count argument and
quadratic-form perturbation as in Section 2 give the asserted lower bound.
For the first assertion, a \(1/4\)-net of the unit sphere can be chosen with
at most \(9^n\) points by disjoint-ball volume comparison. The operator norm
is at most twice the maximum of \(|u^\top Wv|\) over two such nets. Each
bilinear form is \(N(0,1/n)\); the scalar Gaussian tail and a union bound give
\(\Pr(\|W\|_{\rm op}>B)\le2\exp[-n(B^2/8-2\log9)]\).

Both activation derivatives are bounded on the real axis. On \(\ell\le1\),
the length inequalities therefore give

\[
 \|U-U(0)\|_F/\sqrt n\le C\ell,\qquad
 \|H-H(0)\|_F/\sqrt n\le C\ell,
\]

where the second bound follows by writing
\(Z-Z(0)=(W-W(0))U+W(0)(U-U(0))\). Consequently some fixed
\(\ell_*\in(0,1)\) ensures \(K_w\succeq\kappa I/4\) while
\(\ell\le\ell_*\). Directly bounding all three parameter Jacobians on
\(\ell\le1\) also gives \(K\preceq CI\). Thus \(v\le CY\), and a time
\(t_*>0\), depending on the data and \(Y\) but independent of \(R,n\), keeps
\(\ell\le\ell_*\) and yields

\[
 \|r(t_*)\|\le e^{-\kappa t_*/6}Y<Y.
\]

Define the deterministic positive number

\[
 d=Y(1-e^{-\kappa t_*/6})>0.
\]

This depends only on the data and labels. For all later times, loss
monotonicity and the triangle inequality give

\[
 \|f(t)\|\ge Y-\|r(t)\|\ge d.
 \tag{3}
\]

## 4. Conditional path estimate from preserved first-feature rank

The second activation satisfies

\[
 \phi_2'(z)=\frac{1+z^2/2}{(1+z^2)^{5/4}}
 \ge\frac{1}{2(1+z^2)^{1/4}},\qquad
 \phi_2(z)^2\le|z|.
\]

Let \(q_i=\max_a|Z_{ia}|\). Under (1), the exact second-layer kernel obeys

\[
 K_W\succeq\frac{\alpha_R}{4n}
 \sum_i\frac{w_i^2}{1+q_i}\,I_3.
\]

Weighted Cauchy--Schwarz applied to \(f=n^{-1}\sum_iw_iH_i^\top\) gives

\[
 \|f\|^2\le
 \left(\frac1n\sum_i\frac{w_i^2}{1+q_i}\right)
 \left(\frac1n\sum_i(1+q_i)\|H_i\|^2\right).
\]

The second factor is at most \(C(1+\|W\|_{\rm op})^2\): use
\(\|H_i\|^2\le3q_i\),
\(n^{-1}\sum_iq_i^2\le\|Z\|_F^2/n\le3\|W\|_{\rm op}^2\), and scalar
Cauchy--Schwarz for \(n^{-1}\sum_iq_i\). Combining this with (3) gives

\[
 K\succeq
 \frac{c\alpha_Rd^2}{(1+B+\ell)^2}I_3,
 \qquad t\ge t_*.
 \tag{4}
\]

At nonzero residual and positive speed, the exact metric identities imply

\[
 -\frac{d\|r\|}{d\ell}
 =\frac{\sqrt{r^\top Kr}}{\|r\|}
 \ge\frac{c\sqrt{\alpha_R}d}{1+B+\ell}.
\]

Integrating while (1) survives proves

\[
 1+B+\ell(t)
 \le(1+B+\ell(t_*))
 \exp\left(\frac{CY}{\sqrt{\alpha_R}d}\right)=:T_R.
 \tag{5}
\]

Zero residual makes the flow stationary, so it causes no division issue.
If (1) could be maintained for all time, (4)--(5) would give a fixed positive
kernel lower bound, exponential loss decay, and finite metric parameter
travel. Local continuation would then be global because all finite-dimensional
parameters remain bounded. No altered training dynamics are used here.

## 5. The quantitative reservoir-survival condition

Stop each selected first-layer row at its first threshold crossing. Let
\(A_i^{\rm stop}(t)\) denote this stopped row, and let

\[
 E(t)^2=\frac1n\sum_{i\text{ selected}}
 \|A_i^{\rm stop}(t)-A_i(0)\|^2.
\]

An escaped row has moved Euclidean distance at least one because the relevant
input vector is unit length and its signed initial projection was at least
\(R+1\). Hence the escaped fraction is at most \(E(t)^2\).

On every selected row before stopping, all three first derivatives are at
most \(\varepsilon_R\). The exact \(A\) equation, masking stopped rows,
\(\|X\|_{\rm op}\le\sqrt3\), and \(\sup|\phi_2'|<\infty\) give

\[
 E(t)\le
 C\varepsilon_R\int_0^t
 (B+\ell(s))\ell(s)\|r(s)\|\,ds.
 \tag{6}
\]

This controls the whole selected set; it does not assume a uniform
individual-row displacement or introduce a factor depending on \(n\).

On \([0,t_*]\), the integral in (6) is bounded by a constant depending only
on the data and \(y\). Afterwards, (4) and
\(d\ell/dt=(2/3)\sqrt{r^\top Kr}\) imply

\[
 \|r\|\,dt\le
 \frac{C(1+B+\ell)}{\sqrt{\alpha_R}d}\,d\ell.
\]

Consequently, while fewer than \(p_Rn/2\) rows have escaped, (5)--(6) yield

\[
 E(t)\le
 C_y\varepsilon_R
 +\frac{C\varepsilon_R T_R^4}{\sqrt{\alpha_R}d}.
 \tag{7}
\]

A sufficient strict bootstrap condition is therefore

\[
 C_y\varepsilon_R
 +\frac{C\varepsilon_R T_R^4}{\sqrt{\alpha_R}d}
 <\sqrt{p_R/2}.
 \tag{8}
\]

Under (8), continuity contradicts the first escape time at which the bad
fraction reaches \(p_R/2\); thus (1) persists forever and Section 4 proves
the requested all-time conclusion. The probability of the initialization
events is at least \(1-C_Re^{-c_Rn}\), with constants allowed to depend on
the data, labels, and fixed chosen \(R\). Small widths can be absorbed into
the prefactor. This is a valid **conditional** theorem.

The gap is that (8) has not been shown for arbitrary fixed labels. In fact,
the displayed estimates do not improve when \(R\to\infty\). Since

\[
 \alpha_R=c_Xc e^{-CR^2},\qquad
 \log T_R\asymp\alpha_R^{-1/2},\qquad
 -\log\varepsilon_R=\cosh R+\log c_1,
\]

the logarithm of the second term in (8), divided by its right-hand side,
has the form

\[
 -\cosh R+C_y'e^{CR^2/2}+O(R^2),
 \tag{9}
\]

with \(C_y'>0\). It tends to \(+\infty\). Thus Gaussian rarity enters
*inside* the exponential path bound; comparing merely
\(e^{-CR^2}\) with \(e^{-e^R/2}\) misses this composition.

Equation (9) is an obstruction to this sufficient estimate, not a proof that
the actual reservoir is destroyed, not a counterexample to fitting, and not
a proof that no moderate threshold works for a particular label vector.

## 6. A special balance identity that does not yet repair the estimate

Let \(V=W-W(0)\), and define

\[
 b(t)=\|w(t)\|^2/n-2\|V(t)\|_F^2,
 \qquad \psi(z)=2z\phi_2'(z)-\phi_2(z)
 =\frac{z}{(1+z^2)^{5/4}}.
\]

Differentiating the exact flow gives

\[
 \dot b=\frac{4}{3n}\sum_{i,a}w_ir_a
 \left[\psi(Z_{ia})-2(W(0)U)_{ia}\phi_2'(Z_{ia})\right].
 \tag{10}
\]

No \(\dot U\) term occurs: the differentiated quantity contains \(V\), not
the preactivations. Since \(psi\), \(\phi_2'\), and \(U\) are bounded and
\(\|W(0)\|_{\rm op}\le B\), Cauchy--Schwarz gives

\[
 |\dot b|\le C\frac{\|w\|}{\sqrt n}\|r\|.
 \tag{11}
\]

There is also a bound in terms of the \(W\)-path. The exact quotient

\[
 \frac{\psi(z)}{\phi_2'(z)}=\frac{2z}{2+z^2}
\]

is uniformly bounded. Under \(G_U\succeq\alpha_RI\), the \(W\) equation
implies

\[
 \|\dot W\|_F\ge
 \frac{2\sqrt{\alpha_R}}{3\sqrt n}
 \|wr^\top\odot D\|_F.
\]

Apply this inequality to (10) after factoring out \(\phi_2'\). It yields

\[
 |b(t)|\le\frac{C}{\sqrt{\alpha_R}}
 \int_0^t\|\dot W(s)\|_F\,ds.
 \tag{12}
\]

The right side still contains accumulated path, rather than endpoint
\(\|V(t)\|_F\). Neither (11) nor (12) supplies a polynomial-in-
\(\alpha_R^{-1}\) total path bound. In particular, replacing the weighted
sum \(sum_iw_i^2/(1+q_i)\) by a constant times
\(\|w\|^2/(1+\|W\|_{\rm op})\) is unjustified: the operator norm controls
the mean squared preactivation, not every \(q_i\), and the weights \(w_i^2\)
may concentrate on exceptional rows.

The unresolved sufficient improvement is a total-path or direct
first-layer-forcing estimate growing at most polynomially in
\(\alpha_R^{-1}\), with fixed data/label constants. Such an estimate would
make the double exponential derivative smallness dominate the Gaussian
rarity and would close (8). The present argument does not provide it.

Status: exact identities and conditional estimates derived and locally
algebra-checked by the scoped author; arbitrary-fixed-label conclusion open;
no independent review or promotion claim. A successful example for this pair,
if eventually proved, would not refute an existential failure conjecture
ranging over other admissible activation pairs.
