# Noncompact route: a shrinking readout can sustain positive-loss escape

This is a scoped theoretical diagnostic. It does **not** establish the requested two-hidden-layer Gaussian witness. It proves that an open basin at infinity exists in an exact shallow symmetric restriction, and identifies why a fixed-residual calculation incorrectly excludes it. The unresolved step is a basin theorem for the original two-hidden-layer system with its unconditioned Gaussian initialization.

## Scope and target

The supplied target has three unit inputs in \(\mathbb R^3\), pairwise distinct up to sign, fixed nonaffine strip-holomorphic activations with bounded first derivatives on a common strip, a fixed nonzero realizable label vector, and positive-definite recursive Gaussian covariance \(Q_2\). Its forward pass is

\[
h_a^{(1)}=\phi_1(Ax_a),\qquad
h_a^{(2)}=\phi_2(Wh_a^{(1)}),\qquad
f_a=\frac1n w^\top h_a^{(2)},\qquad
\mathcal L=\frac13\sum_{a=1}^3(f_a-y_a)^2.
\]

The mobilities of \(A,W,w\) are \(n,1,n\), respectively, with independent \(A_{ij}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and \(w(0)=0\). A full witness needs a positive lower bound, uniform for all sufficiently large widths, for the event of positive limiting loss, strict initial decrease, and nonconstant features in both hidden layers. Time tends to infinity before width does.

Only prompt-supplied mathematics and the supervisor's proposed smooth-absolute-value route were used. No training experiments, other study artifacts, or Git operations were used.

## An exact local escape theorem

Let

\[
v=(1,1,\sqrt2),\qquad u=(1,1,-\sqrt2),\qquad
y=cv-du,\qquad c,d>0.
\]

Thus \(u\cdot v=0\) and \(\|u\|^2=\|v\|^2=4\). Consider the two-parameter prediction

\[
f(\beta,s)=\beta h(s),\qquad
h(s)=a(s)v+b(s)u,
\]

where, for all sufficiently large positive \(s\), the smooth functions satisfy

\[
a(s)>0,\quad a(s)\longrightarrow\infty,\quad
b(s)>0,\quad b(s)\longrightarrow0,\quad
\left(\frac{b}{a}\right)'(s)<0.
\]

Assume also that \(a',b'\) are bounded there. Give \(\beta,s\) any fixed positive gradient-flow mobilities \(\mu_\beta,\mu_s\). The exact loss is

\[
\mathcal L(\beta,s)
=\frac43\left[(\beta a(s)-c)^2+(\beta b(s)+d)^2\right].
\]

**Claim.** There is a nonempty open set of initial conditions with \(\beta>0\) and \(s\) sufficiently large such that the exact gradient flow is global and

\[
s(t)\longrightarrow\infty,\qquad
\beta(t)a(s(t))\longrightarrow c,\qquad
\beta(t)\longrightarrow0,\qquad
\mathcal L(t)\longrightarrow\frac43d^2>0.
\]

**Proof.** Write \(q(s)=b(s)/a(s)\). Choose \(S\) so large that \(q(S)<c/d\). Minimizing the loss over the unrestricted scalar \(\beta\) gives

\[
m(s)=\min_{\beta\in\mathbb R}\mathcal L(\beta,s)
=\frac43\frac{(d+cq(s))^2}{1+q(s)^2}.
\]

The derivative of \((d+cq)^2/(1+q^2)\) with respect to \(q\) is

\[
\frac{2(d+cq)(c-dq)}{(1+q^2)^2}>0
\qquad(0<q<c/d).
\]

Consequently \(m(s)\) decreases to \(4d^2/3\) on \([S,\infty)\), and \(m(S)>4d^2/3\). Choose an energy level \(E_0\) strictly between \(4d^2/3\) and

\[
\min\left\{m(S),\frac43(c^2+d^2)\right\}.
\]

The set

\[
\{(\beta,s):\ \beta>0,\ s>S,\ \mathcal L(\beta,s)<E_0\}
\]

is open and nonempty: take \(s\) sufficiently large and \(\beta\) equal to its positive minimizing value. A trajectory starting there cannot reach \(s=S\), where the loss is at least \(m(S)>E_0\), or \(\beta=0\), where the loss equals \(4(c^2+d^2)/3>E_0\). Loss decreases along the gradient flow.

Define the two residual coefficients

\[
E=\beta a-c,\qquad B=\beta b+d.
\]

The flow equations are

\[
\dot\beta=-\frac83\mu_\beta(aE+bB),\qquad
\dot s=-\frac83\mu_s\beta(a'E+b'B).
\]

Within the stated sublevel set, \(E,B\) are bounded, \(\beta a\) is bounded, and \(a\) is bounded away from zero. Therefore \(\beta\) and \(\dot s\) are bounded. This prevents finite-time escape in \(s\), and then the smooth finite-dimensional flow extends for every finite time.

There is no finite critical point in this sublevel set. Indeed, a critical point with \(\beta>0\) would satisfy

\[
\begin{pmatrix}a&b\\a'&b'\end{pmatrix}
\begin{pmatrix}E\\B\end{pmatrix}=0.
\]

Its determinant is \(ab'-a'b=a^2q'<0\), so \(E=B=0\), contrary to \(B=\beta b+d>0\).

On each compact strip \(S\le s\le R\), the closed energy sublevel under consideration is compact and excludes critical points and \(\beta=0\). Hence the weighted squared gradient has a strictly positive minimum there. An eventually bounded \(s(t)\) would therefore force an infinite loss decrease. If \(s(t)\) were unbounded but returned to a bounded strip infinitely often, its globally bounded speed would give infinitely many crossings of a strip of positive width. Each crossing would cause a fixed positive loss decrease, also impossible. Thus \(s(t)\to\infty\).

Finally, differentiating the exact coefficient \(E=\beta a-c\) gives

\[
\dot E=-\frac83D(t)\left[E+\eta(t)\right],
\]

where

\[
D=\mu_\beta a^2+\mu_s\beta^2(a')^2,
\qquad
\eta=\frac{B(\mu_\beta ab+\mu_s\beta^2a'b')}{D}.
\]

Here \(D\ge\mu_\beta a^2\to\infty\), while \(\eta\to0\): its first numerator term divided by \(D\) is bounded by \(|B|b/a\to0\), and its second tends to zero using bounded \(a',b',B\), bounded \(\beta a\), and \(a\to\infty\). For any \(\varepsilon>0\), eventually \(|\eta|<\varepsilon\); the scalar equation drives \(E\) into \([-2\varepsilon,2\varepsilon]\) and keeps it there. Thus \(E\to0\). It follows that \(\beta a\to c\), \(\beta\to0\), \(\beta b=(\beta a)q\to0\), and the claimed loss limit holds. This proves the claim.

## A concrete analytic activation

Take

\[
\phi(s)=\sqrt{1+s^2},\qquad
x_1=e_1,\quad x_2=e_2,\quad x_3=(e_1+e_2)/\sqrt2.
\]

The square root with positive real-axis values is holomorphic on \(|\operatorname{Im}z|<1\); its derivative \(z/\sqrt{1+z^2}\) is bounded on every smaller closed strip. In a shallow one-neuron model with loss as defined above and ambient row mobility \(\mu_A>0\), the symmetry \(A=(s,s,0)\) is invariant because the first two labels and inputs are exchanged together. The two equal row coordinates each have gradient \(\tfrac12\partial_s\mathcal L\), so its exact restricted mobility is

\[
\mu_s=\mu_A/2,
\]

while \(\mu_\beta\) remains the specified readout mobility. In particular, a mobility-one row gives \(\mu_s=1/2\). No mobility is removed by the restriction. Its feature vector is

\[
h(s)=(\phi(s),\phi(s),\phi(\sqrt2s)),
\]

and the preceding decomposition is exact with

\[
a(s)=\frac12\left[\phi(s)+\frac{\phi(\sqrt2s)}{\sqrt2}\right],\qquad
b(s)=\frac12\left[\phi(s)-\frac{\phi(\sqrt2s)}{\sqrt2}\right].
\]

For \(s>0\), \(a'>0\), \(b>0\), and \(b'<0\). The positivity of \(b\) follows from
\(\sqrt{1+s^2}>\sqrt{s^2+1/2}\); its strict decrease follows from
\(s/\sqrt{1+s^2}<s/\sqrt{s^2+1/2}\). Also

\[
a(s)\sim s,\qquad b(s)\sim\frac1{8s},\qquad q'(s)<0.
\]

All hypotheses of the escape theorem hold. The theorem also applies to the supervisor's superGaussian smooth absolute value, defined for \(s\ge0\) by

\[
\phi(s)=s+C\int_s^\infty (u-s)e^{-u^4}\,du,
\qquad C\int_0^\infty e^{-u^4}\,du=1,
\]

and extended evenly. Its corresponding \(a\) increases and \(b\) decreases by strict convexity and its positive asymptotic defect. SuperGaussian decay is not needed for the local escape conclusion.

The target geometry is also compatible with signed realizability in a shallow network: \(h(0)\) is a nonzero multiple of \((1,1,1)\), while \(h(s)\) for any \(s>0\) is not proportional to that vector. These two vectors span all sample vectors whose first two coordinates agree, including \(y=cv-du\). This observation does not verify realizability or recursive covariance for the required two-hidden-layer architecture.

## Entry from exactly zero readout in the same restriction

For this square-root activation, assume \(c>d>0\). Then every symmetric initial condition

\[
\beta(0)=0,\qquad s(0)>0
\]

has the same positive-loss escape limit. This is an exact statement about the symmetric shallow system; the corresponding set of ambient Gaussian rows still has measure zero.

To prove entry, define the readout minimizer and the zero of the \(s\)-velocity by

\[
\beta_*(s)=\frac{ca-db}{a^2+b^2},\qquad
\beta_s(s)=\frac{ca'-db'}{aa'+bb'}.
\]

For the square-root activation,

\[
a^2+b^2=s^2+\frac34,\qquad aa'+bb'=s.
\]

Both denominators are positive for \(s>0\), and \(\beta_*>0\) because \(a>b>0\) and \(c>d\). Furthermore,

\[
\beta_s-\beta_*
=\frac{(cb+da)(ba'-ab')}{(aa'+bb')(a^2+b^2)}>0.
\]

The flow can therefore be written as

\[
\dot\beta=-\frac83\mu_\beta(a^2+b^2)(\beta-\beta_*),\qquad
\dot s=-\frac83\mu_s\beta(aa'+bb')(\beta-\beta_s).
\]

The region \(s\ge s(0)>0\), \(0\le\beta\le\beta_s(s)\) is forward invariant. At \(\beta=0\), the readout velocity is strictly positive. At \(\beta=\beta_s(s)\), one has \(\dot s=0\) and \(\dot\beta<0\), so the vector field points below the moving upper boundary. In the interior, \(\dot s>0\), preventing exit through \(s=s(0)\).

For every positive time the loss is strictly below its initial value \(4(c^2+d^2)/3\), since the initial readout gradient is nonzero. If \(s\) stayed bounded, the trajectory would lie in a compact loss sublevel excluding \(\beta=0\) and excluding every finite critical point, which contradicts finite total energy dissipation as in the earlier proof. Thus \(s\to\infty\). The already proved scalar equation for \(E\) then gives \(\beta a\to c\) and \(\mathcal L\to4d^2/3\). The square-root activation is even, so the identical conclusion holds for \(s(0)<0\) after replacing \(s\) by \(-s\). The exceptional symmetric initialization \(s(0)=0\) remains stationary in the feature coordinate and is not covered.

## Why freezing the residual is misleading

The true residual is

\[
r=Ev+Bu,\qquad E\to0,\quad B\to d.
\]

Replacing it by its limit \(du\) produces the reduced relation

\[
\frac{d(\beta^2)}{ds}
=\frac{2\mu_\beta}{\mu_s}\frac{b}{b'}.
\]

For \(b(s)\sim1/(8s)\), this would make the right side asymptotic to a negative constant times \(s\), apparently preventing \(s\to\infty\) with \(\beta>0\). The exact theorem contradicts that inference because the reduction discards a leading contribution. Although \(E\to0\), the readout equation contains \(aE\), with \(a\to\infty\). The tangential residual adjusts to cancel the relevant part of \(bB\), leaving \(\beta\sim c/a\). Convergence of the residual alone gives no relative error estimate for these vanishing gradient components.

## Exact gap for the requested witness

The proved basin is open only in the two-dimensional invariant shallow restriction. The zero-readout entry result removes that initialization issue within this restriction, but it does not supply a full-dimensional basin for the original network. In a multi-neuron network, one neuron's readout can cross zero because the other neurons contribute to the residual. There is no established invariant enforcing positive effective coefficients through the trainable Gaussian middle matrix \(W\).

A fixed Gaussian box around this escape sector cannot resolve the issue: requiring every neuron to belong to a proper fixed-probability sector gives a probability that tends to zero with width. A valid lift must control every initialized neuron outside such a sector as well, or prove that only an event of width-uniform probability is needed. No such all-time capture or protection result is proved here.

Status: **local noncompact escape proved for an exact shallow restriction; original two-hidden-layer Gaussian witness open**. The decisive remaining obligation is the full-network basin theorem. Further tail tuning does not by itself close that obligation.
