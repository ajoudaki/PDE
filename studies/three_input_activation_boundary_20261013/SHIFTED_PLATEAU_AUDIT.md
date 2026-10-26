# Shifted-activation plateau: an exact mechanism audit

**Conclusion.** A full-rank limiting first-feature Gram does not force a
negative readout or escape from the proposed plateau. An explicit invariant
family of the actual, fully trained network below has that Gram property,
positive readouts, and loss tending to \(Y^2/9\). Its initial parameters have
Gaussian probability zero; it supplies no canonical-Gaussian capture result.
A separate exact inequality identifies a finite-time route to a negative
readout. The missing step is a probability estimate for the actual coupled
row paths, followed by an argument that the negative row prevents recapture.

This theory-only audit used the assigned shifted model, the same-study
`FRESH_SMOOTH_NEGATIVE.md` and `GAUSSIAN_CAPTURE_ROUND.md`, and the prescribed
proof and notation skills. No additional simulation or other-study source
was used. The alternative periodic-first-activation route was not pursued.

## Model and a loss barrier for nonnegative readouts

Let \(X\in\mathbb R^{d\times3}\) have the three unit input columns. Write
\(A=W^{(1)}\), \(W=W^{(2)}\), and \(w=W^{(3)}\), with respective shapes
\(n\times d\), \(n\times n\), and \(n\). Define

\[
U=\tanh^2(AX),\qquad B=WU,\qquad H=1+\tanh^2B,
\qquad f=H^\top w/n,\qquad r=f-Ye_3,
\qquad \mathcal L=\|r\|_2^2/3.
\]

Here \(Y>0\), the activations act entrywise, and the block mobilities are
\((n,1,n)\). Canonical initialization has independent
\(A_{ij}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and \(w=0\).
In particular,

\[
\dot w=-\frac23Hr,\qquad
\dot W=-\frac{2}{3n}\operatorname{diag}(w)
                  \psi'(B)\operatorname{diag}(r)U^\top,
\qquad \psi(z)=1+\tanh^2z.
\tag{1}
\]

The first matrix also trains, by the exact equation

\[
\dot A=-\frac23\sum_a r_a
\left[(\tanh^2)'(AX_{:a})\odot
 W^\top\bigl(w\odot\psi'(B_{:a})\bigr)\right]X_{:a}^\top.
\]

If all readouts are nonnegative, their mean \(\bar w=n^{-1}\sum_iw_i\)
satisfies \(f_1,f_2\ge\bar w\ge f_3/2\). Consequently,

\[
\mathcal L\ge
\frac{f_3^2/2+(f_3-Y)^2}{3}
=\frac{Y^2}{9}+\frac12\left(f_3-\frac{2Y}{3}\right)^2.
\tag{2}
\]

The inequality is strict above \(Y^2/9\) at every finite parameter state:
if some readout is positive, \(H_{i3}<2\) implies
\(f_1,f_2\ge\bar w>f_3/2\); if all vanish, the loss is \(Y^2/3\).
Thus loss below \(Y^2/9\) certifies a negative readout. The converse does
not hold: one negative readout does not itself establish fitting.

If nonnegative-readout trajectories approach the bound in (2), then
\(f\to(Y/3,Y/3,2Y/3)\) and \(\bar w\to Y/3\). Moreover,

\[
\frac1n\sum_iw_i\tanh^2 B_{ia}\longrightarrow0\quad(a=1,2),
\qquad
\frac1n\sum_iw_i\operatorname{sech}^2 B_{i3}\longrightarrow0.
\tag{3}
\]

These are weighted statements. Inferring the corresponding limit for each
row requires a lower bound on its weight, or additional dynamical reasoning.

## An actual full-rank trajectory reaching the plateau

Take \(X=I_3\), \(n=3m\), and partition the first-layer coordinates into
three groups \(I_1,I_2,I_3\) of size \(m\). For fixed \(\alpha_1,\alpha_2>0\),
set the first-layer rows equal to \(\alpha_1e_1^\top\) on \(I_1\),
\(\alpha_2e_2^\top\) on \(I_2\), and \(a(t)e_3^\top\) on \(I_3\).
Let every row of \(W\) equal \(v(t)\mathbf1_{I_3}^\top\), and every readout
equal a scalar \(w(t)\). Initially choose \(a(0),v(0)>0\) and \(w(0)=0\).
One may choose \(v(0)=b_0/[m\tanh^2a(0)]\) for a fixed \(b_0>0\), so
this construction needs no growing initial third preactivation.

This is an invariant family of the full gradient equations. The inactive
first-layer entries stay zero because \((\tanh^2)'(0)=0\). Both zero-label
second preactivations stay zero, so \(\psi'(0)=0\) keeps the corresponding
middle-layer columns and active first-layer parameters fixed. All remaining
equalities are preserved by permutation symmetry within their groups.

Put \(u(t)=\tanh^2a(t)\) and \(b(t)=m v(t)u(t)\). Substitution into the
full trained-block equations, including the first-layer equation, gives

\[
\begin{aligned}
\dot w&=\frac23\{Y\psi(b)-w[2+\psi(b)^2]\},\\
\dot v&=\frac{2}{3n}[Y-w\psi(b)]w\psi'(b)u,\\
\dot a&=\frac{2n}{3}[Y-w\psi(b)]v w\psi'(b)(\tanh^2)'(a).
\end{aligned}
\tag{4}
\]

For positive time, \(w>0\): its derivative at \(w=0\) is positive.
Also \(w\psi(b)<Y\) is invariant. At its boundary, the last two velocities
vanish while \(\dot w=-4w/3<0\), so the vector field points strictly back
inside. Therefore \(a,v,b\) increase, and \(w<Y\). The equations have no
finite-time escape: \(\dot v\) is bounded and \(\dot a\) is bounded by a
constant times \(v\) on every finite interval.

Suppose \(b\) had a finite limit. Then \(\psi(b)\to h\in(1,2)\), and the
first scalar linear equation in (4) gives
\(w\to Yh/(2+h^2)>0\). This follows directly by comparing its coefficients
with arbitrarily small constant upper and lower bounds around their limits.
Since \(u\ge u(0)>0\), the second equation would then have a strictly
positive limiting velocity, contradicting bounded \(b=mvu\).
Hence \(b\to\infty\), \(\psi(b)\to2\), and the same scalar comparison gives

\[
w\longrightarrow Y/3,\qquad
f\longrightarrow(Y/3,Y/3,2Y/3),\qquad
\mathcal L\longrightarrow Y^2/9.
\tag{5}
\]

Throughout this actual trajectory,

\[
\frac{U^\top U}{n}
=\frac13\operatorname{diag}
       \bigl(\tanh^4\alpha_1,\tanh^4\alpha_2,u(t)^2\bigr)
\succeq cI_3,
\qquad
c=\frac13\min\{\tanh^4\alpha_1,\tanh^4\alpha_2,u(0)^2\}>0.
\tag{6}
\]

It also has a full-rank limiting Gram because \(u(t)\) is increasing and
bounded. No layer was frozen as an approximation. Some parameters stay fixed
because their exact gradients vanish on this invariant family.
Its exact zero entries and row equalities have probability zero under the
canonical independent Gaussian initialization. Robustness of this family,
and Gaussian probability of entering any robust basin, remain unproved.

This example also explains the limit of a rank argument: when \(U\) has
full column rank, \(\dot W=0\) in (1) implies
\(w_i\psi'(B_{ia})r_a=0\), by right multiplication with
\(U(U^\top U)^{-1}\). It gives no positive lower bound on these factors.
At the plateau, the zero-sample derivatives vanish at zero and the third
derivatives vanish at saturation at infinity.

## A finite-time criterion forcing a negative readout

This criterion applies to the actual flow for either input geometry. Suppose
all readouts stay nonnegative on \([0,T]\), and initialization has \(w=0\).
Loss descent gives \(\|r(t)\|_2\le Y\), hence \(|r_3(t)|\le Y\). Define
the residual-sum occupation

\[
S(T)=\int_0^T [f_1(t)+f_2(t)+f_3(t)-Y],dt.
\]

For a tagged row \(i\), write \(q_{ia}=\tanh^2B_{ia}\).
Since \(r_1,r_2\ge0\), equation (1) gives

\[
\begin{aligned}
w_i(T)
&=-\frac23\int_0^T
 [r_1+r_2+r_3+q_{i1}r_1+q_{i2}r_2+q_{i3}r_3],dt\\
&\le-\frac23 S(T)+\frac{2Y}{3}\int_0^T\tanh^2B_{i3}(t),dt.
\end{aligned}
\tag{7}
\]

Therefore \(S(T)>Y\varepsilon^2T\) and
\(\sup_{0\le t\le T}|B_{i3}(t)|\le\varepsilon\) contradict nonnegative
readouts, because \(\tanh^2z\le z^2\). A proposed plateau with the residual
limit in (5) has \(S(T)/T\to Y/3\). Thus a sufficiently long **finite**
critical-band occupation would suffice; an all-time protected row is not
required for this sign-change argument.

Quantitatively, if the residual sum is at least \(c_0Y\) throughout
\([T_0,T]\), then its earlier value is at least \(-Y\), so
\(S(T)\ge c_0YT-(1+c_0)YT_0\). For \(\varepsilon^2<c_0\), the condition
in (7) follows when \(T>(1+c_0)T_0/(c_0-\varepsilon^2)\).

The unresolved Gaussian step is to produce such an actual row with a useful
probability, uniformly in width and on a sufficiently long common interval.
Small initial \(B_{i3}(0)\) is insufficient: the shared first-layer term
has an order-one initial kick, as established in `FRESH_SMOOTH_NEGATIVE.md`.
A finite-time cavity argument would need to control both the bulk feature
path with the tagged row removed and the tagged row's self-feedback when
restored. Conditioning on a trained feature path does not leave its own
initial middle-layer rows independent Gaussian.
The moving-projection example in `GAUSSIAN_CAPTURE_ROUND.md` rules out an
all-time inference from kinetic energy; it does not rule out this finite-time
strategy. However, its time must be uniform in width to resolve the requested
large-width probability, or its deteriorating probability must be quantified.
Even a proved sign change would need a further escape argument: it does not
by itself exclude later recapture or establish interpolation.

## What a positive-head capture proof would instead need

Let \(H_i=(H_{i1},H_{i2},H_{i3})^\top\) and
\(\bar H=n^{-1}\sum_iH_i\). The exact centered readout equation is

\[
\frac d{dt}(w_i-\bar w)=-\frac23(H_i-\bar H)^\top r.
\tag{8}
\]

For example, a sufficient condition for positivity after time \(T_0\) is
\(\inf_{t\ge T_0}\bar w(t)\ge m_0>0\) together with

\[
\max_i|w_i(T_0)-\bar w(T_0)|
+\frac23\max_i\int_{T_0}^{\infty}
              |(H_i(t)-\bar H(t))^\top r(t)|,dt<m_0.
\tag{9}
\]

Integrating (8) proves this condition directly. Centering matters: identical
row defects cancel even when their common time integral diverges.
No bound of the form (9), no uniform plateau-entry time for (7), and no
canonical-Gaussian basin probability has been proved here. First-feature
rank, finite kinetic energy, and the observed finite-time plateau supply
none of these missing estimates on their own.
