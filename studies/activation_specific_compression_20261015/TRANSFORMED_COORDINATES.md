# Exact coordinates and analytic source bounds for the superflat network

This is a same-study derivation by the root. Scientific inputs are the
specified activation formulas, the canonical orthogonal-input network, and
the real trajectory bounds proved in `SUPERFLAT_DYNAMICS.md`. No other
study, numerical experiment, or external theorem supplies a proof step.
The real trajectory bounds are hypotheses in the intermediate lemmas below;
the cited same-study proof supplies them with exponentially high probability.

## A uniformly analytic activation in exact training coordinates

Write
\[
 g(z)=\phi_1'(z)=c\exp(-\exp(z^4)),\qquad
 F(a)=\int_0^a g(u)^{-1}\,du\quad(a\in\mathbb R).
\]
Here \(c>0\) is the normalization in the specified first activation.
The function \(F\) is odd, strictly increasing, and maps the real line
onto itself. Define
\[
 \chi=F^{-1},\qquad \psi(p)=\phi_1(\chi(p))\quad(p\in\mathbb R).
\tag{1}
\]
Unlike \(\phi_1\), the function \(\psi\) has a holomorphic extension to
a horizontal strip of fixed positive width, with bounded values and bounded
first derivative. The inverse \(\chi\) is holomorphic on the same strip
with bounded first derivative, although its values are unbounded.

Here is a uniform inverse construction. Fix \(\varepsilon=1/128\) and
\(r_a=\varepsilon(1+|a|)^{-3}\) for real \(a\). On
\(|z-a|\le4r_a\),
\[
 |z^4-a^4|\le4(|a|+4r_a)^3(4r_a)\le16\varepsilon=1/8.
\]
Consequently, with \(c_0=e^{-1/8}\cos(1/8)>0\),
\[
 |g(z)|\le v_a:=c\exp(-c_0 e^{a^4}).
\tag{2}
\]
The continuous positive function \(r_a/v_a\) tends to infinity at both
ends of the real line. Hence
\[
 \tau=\min\{1,\inf_{a\in\mathbb R}r_a/(16v_a)\}>0.
\tag{3}
\]
On the disk \(|\zeta|<\tau\), solve
\[
 \alpha_a(\zeta)=a+\int_0^\zeta g(\alpha_a(u))\,du.
\]
Picard iteration on the ball \(\sup|\alpha_a-a|\le r_a\) is a
contraction: (2) bounds its image displacement by \(\tau v_a\le r_a/16\),
and Cauchy's derivative estimate on the larger disk gives a Lipschitz
constant at most \(v_a/r_a\) for the integrand on this ball. The iterates
are holomorphic and converge uniformly; the limit satisfies
\(\alpha_a'=g(\alpha_a)\). The entire primitive of \(1/g\) obeys
\[
 F(\alpha_a(\zeta))=F(a)+\zeta.
\]
Thus \(\alpha_a\) is the local inverse at \(F(a)\). These inverse
branches agree on overlapping disks by agreement on the intervening real
interval and the holomorphic identity principle. Their union defines
\(\chi\) on \(|\operatorname{Im}p|<\tau\).

In every such disk, \(|\chi'|=|g(\chi)|\le\sup_a v_a<\infty\).
Also \(|\phi_1(a)|\le1\) and the segment from \(a\) to
\(\alpha_a(\zeta)\) remains in the disk of (2), so
\(|\psi|\le1+\sup_a r_av_a<\infty\). Finally
\[
 \psi'(p)=g(\chi(p))^2.
\tag{4}
\]
This is uniformly bounded on the strip. On any smaller strip, all fixed
higher derivatives of \(\chi\) and \(\psi\) have uniform bounds by
Cauchy's formula. On the real line \(\chi'=g(\chi)>0\) and
\(\psi'=g(\chi)^2>0\). These conclusions do not assert a uniform strip
bound for the original \(\phi_1\).

## The coordinate change leaves the dense optimizer unchanged

Use \(m\) orthogonal unit training inputs and rotate their span to the
first \(m\) coordinate axes. Write \(A\in\mathbb R^{n\times m}\) for
the active first-layer coordinates; any orthogonal-complement coordinates
remain at initialization. Let
\[
 P_0=F(A(0)),\quad D=F(A)-P_0,\quad
 U=\psi(P_0+D),\quad Z=WU,\quad H=\phi_2(Z),\quad
 f=H^\top w/n,\quad r=f-y,\quad \gamma=2/m.
\]
All scalar maps act entrywise. With
\(\delta_a=w\odot\phi_2'(Z_{:a})\) and \(B_a=W^\top\delta_a\),
the original canonical flow is exactly
\[
 \dot D_{:a}=-\gamma r_a B_a,\qquad
 \dot W=-\frac\gamma n\sum_a r_a\delta_a U_{:a}^\top,\qquad
 \dot w=-\gamma\sum_a r_aH_{:a}.
\tag{5}
\]
Indeed \(\dot D=\dot A/g(A)\), which cancels precisely the first
activation derivative in the canonical first-layer equation. Conversely,
recovering \(A=\chi(P_0+D)\) from (5) gives that original equation.
No learning rate, initialization, activation, or trained block has changed.
Only the coordinates used by the analysis and approximation change.

The offset \(D(0)=0\) is used so that the possibly enormous entries of
\(P_0\) are fixed offsets rather than part of any state-norm estimate.
The holomorphic bounds above are invariant under real translations of
their argument. A selected-coordinate runtime retains only its selected
entries of \(P_0\), and charges those entries as fixed storage.

## Bounds requiring no Gaussian carrier estimate

Assume the real dense path has, for fixed constants independent of width,
\[
 \sup_t\|W(t)\|_{\rm op}\le C_0,\qquad
 \sup_t\|w(t)\|_2/\sqrt n\le C_0,\qquad
 \int_0^\infty\|r(t)\|_2\,dt\le S_0,
 \qquad \|r(t)\|_2\le C_0e^{-kt},\quad k>0.
\tag{6}
\]
These are supplied by `SUPERFLAT_DYNAMICS.md`; they are not inferred
from initialization alone.

Because \(|U_{ja}|\le1\),
\(|Z_{ia}|\le C_0\sqrt n\). The exact outer activation obeys
\(|\phi_2(z)|\le\sqrt{|z|}\) on the real line. From \(w(0)=0\)
and (5),
\[
 \sup_{t,i}|w_i(t)|
 \le\gamma\sqrt m\, S_0\sqrt{C_0}\,n^{1/4}.
\tag{7}
\]
This deterministic estimate suffices for a useful, weaker compression count.
It does not claim a logarithmic maximum or uniformly bounded readouts.

Equip offsets and the remaining parameters with the comparison norm
\[
 \|(\Delta D,\Delta W,\Delta w)\|_*
 =\|\Delta D\|_F/\sqrt n+\|\Delta W\|_F
       +\|\Delta w\|_2/\sqrt n.
\tag{8}
\]
This is a comparison norm, not the physical mobility metric. On a fixed
real operator/readout-RMS bounded region, forward subtraction in these
coordinates gives
\[
 \|\Delta U\|_F/\sqrt n+\|\Delta Z\|_F/\sqrt n
 +\|\Delta H\|_F/\sqrt n+\|\Delta f\|_2\le C\|\Delta\theta\|_*.
\tag{9}
\]
Here and below constants may depend on the fixed problem and the bounds
in (6), but not on width. For example the first term uses the bounded
real derivative of \(\psi\), the second uses
\(\Delta Z=\Delta W\,U+\widetilde W\,\Delta U\), and the output
uses the two readout/feature pairings. All factors other than the
differences have bounded RMS or operator norm.

For backward subtraction, with the untilded path as reference, use
\[
 \widetilde\delta_a-\delta_a
 =\phi_2'(\widetilde Z_{:a})\odot(\widetilde w-w)
  +[\phi_2'(\widetilde Z_{:a})-\phi_2'(Z_{:a})]\odot w.
\]
Since \(\phi_2'\) and \(\phi_2''\) are bounded on the real line,
\[
 \|\widetilde\delta_a-\delta_a\|_2/\sqrt n
 +\|\widetilde B_a-B_a\|_2/\sqrt n
 \le C(1+\|w\|_\infty)\|\Delta\theta\|_*.
\tag{10}
\]
The difference in \(B\) is the sum of a changed matrix applied to a
bounded-RMS response and a bounded operator applied to the response
difference. There is no first-layer activation gate in \(\dot D\),
so (10) needs no bound on \(\|B_a\|_\infty\).

Subtract the vector fields in (5) using the reference residual for the
signal differences and the candidate signals for the residual difference.
The candidate signals have bounded RMS by the real state bounds. Thus,
for an additional defect of norm \(d(t)\), the upper Dini derivative of
the discrepancy satisfies
\[
 D^+\|\Delta\theta\|_*
 \le C\{1+(1+\|w(t)\|_\infty)\|r(t)\|_2\}
                  \|\Delta\theta\|_*+d(t).
\tag{11}
\]
Using (6)--(7), its amplification on \([0,T]\) is at most
\[
 \exp\{C T+C n^{1/4}\}.
\tag{12}
\]
This loses a power in the Taylor rank but avoids an unproved Gaussian
bound for trained backward coordinates.

## A complex-time disk of radius proportional to the inverse square root of width

At any real dense time, take a complex parameter ball in (8) of radius
\(b_n=c_1/\sqrt n\), where \(c_1>0\) is sufficiently small and fixed.
Every coordinate of the imaginary offset is smaller than \(c_1\),
so (1)--(4) apply throughout that ball. Forward subtraction also bounds
every complex change in a second-layer preactivation by
\(C\sqrt n b_n\). Thus the outer activation stays in one fixed strip
strictly inside \(|\operatorname{Im}z|<1\), where its first derivative
is bounded. Complex operator and RMS bounds stay within fixed enlarged
caps, and the complex vector field (5) has norm (8) at most a fixed
constant \(C_1\). Its complex residual is bounded as well, by (9).

Picard iteration on a time disk of radius
\[
 r_n=c_2/\sqrt n
\tag{13}
\]
therefore constructs a holomorphic solution staying in the ball.
For completeness, apply Cauchy's formula along complex parameter lines
in the larger ball: the derivative norm on its inner half is at most
\(4C_1/b_n\). Choosing \(r_n\le b_n/(16C_1)\) makes the integral
map a contraction on the inner half-ball and bounds its displacement
by \(b_n/16\). Uniqueness agrees with the original real flow at the
center. All constants are uniform over real centers by (6).

The source families needed for (5) are the forward features \(U,H\),
the upper responses \(\delta_a\), and their paired initialized images
\(W(0)U\), \(W(0)^\top\delta_a\). Their complex RMS bounds are fixed,
and hence each coordinate is bounded by \(C\sqrt n\) on these disks.
No nonlinear inverse primitive with a growing complex derivative is used.

Partition \([0,T]\) into at most \(C\sqrt n T+1\) intervals of
length at most \(r_n/2\). Taylor truncation at each left endpoint,
through degree \(K\), then has coordinate error at most
\(C\sqrt n\,2^{-K}\). Each finite collection of source curves therefore
admits coordinate approximations of error \(\eta\) in spaces of dimension
\[
 q\le C(\sqrt n T+1)\log(C\sqrt n/\eta).
\tag{14}
\]
Choose base Taylor polynomials first and apply the initialized matrix to
their coefficients for the paired image polynomials; their equality is
then exact, including every coefficient. Increasing the truncation
degree by \(O(\log n)\) absorbs the possible extra \(\sqrt n\)
coordinate factor in the image remainder.

In particular, \(T=C\log(en)\) and
\(\log(1/\eta)=O(n^{1/4}+\log(en))\) give
\[
 q=O(n^{3/4}\log(en)).
\tag{15}
\]
This is a source-space estimate. The separate selected-runtime argument
must still prove autonomous comparison and account for all retained
coefficients before its square can be called a storage bound.

## Optional passive inputs

For a fixed finite passive panel, let \(v\) be a unit query and let
\(a_{j,\perp}(0)\) be the frozen orthogonal-complement coordinates.
The first feature is exactly
\[
 \phi_1\!\left(\sum_{a=1}^m v_a\chi(P_{0,ja}+D_{ja})
                 +a_{j,\perp}(0)^\top v_\perp\right).
\tag{16}
\]
The first-coordinate maximum in `SUPERFLAT_DYNAMICS.md`, together with
the Gaussian bound for the frozen complement, puts every real argument
in (16) inside \([-C\sqrt{\log(en)},C\sqrt{\log(en)}]\), outside
an additional event of probability tending to zero. Formula (2), with
its proof applied to the real argument in (16), bounds \(\phi_1'\)
on a complex neighborhood of width at least \(c[\log(en)]^{-3/2}\).
Since \(\chi'\) is bounded, the preceding complex-ball proof now uses
\[
 r_n=c n^{-1/2}[\log(en)]^{-3/2}.
\]
The corresponding source dimension in (15) becomes
\(O(n^{3/4}[\log(en)]^{5/2})\). Real forward-output subtraction for
(16) still has width-independent constants: its finitely many coordinate
partial derivatives use only the bounded real derivatives of \(\chi\)
and \(\phi_1\). Training dynamics and backward sources are unchanged.

These are finite-panel claims, not whole-sphere source approximation or
the paper's original cubic-logarithmic count.
