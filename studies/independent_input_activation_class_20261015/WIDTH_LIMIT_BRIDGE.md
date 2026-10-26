# No positive-loss gap for the bounded-strip activation class

**Proved:** a single fixed admissible activation/data/label problem has
positive-loss, locally attracting minima whose losses accumulate at zero,
already at each fixed width \(n\geq3\). Every one of these minima has an
open basin accessible from the prescribed Gaussian initialization with
readout exactly zero. The trajectories used here are bounded.

Thus bounded-strip analyticity, Gaussian initialization, and the exact balance
invariants do not provide a positive-loss exclusion threshold, even one allowed
to depend on width. This does **not** prove a width-uniform lower bound on
failure probability.

This is a scoped continuation. The author had read
`STRIP_UNIVERSAL_NEGATIVE.md` and written `FINITE_BASIN_AUDIT.md`; the
construction below deliberately reuses their local-minimum and zero-readout
accessibility mechanism. It is not a fresh independent proof attempt or a
promotion review. No other scientific source or study artifact was read.

## One fixed problem

For inputs \(x_\alpha=e_\alpha\in\mathbb R^3\), retain the exact model

\[
U=\phi_1(A),\quad Z=WU,\quad H=\phi_2(Z),\quad
f=\frac1nH^\top w,\quad r=f-y,\quad L=\frac13\|r\|^2,
\]

where \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\),
and \(w\in\mathbb R^n\). With
\(D=(wr^\top)\odot\phi_2'(Z)\), the prescribed flow is

\[
\dot w=-\frac23Hr,\qquad
\dot W=-\frac2{3n}DU^\top,\qquad
\dot A=-\frac23(W^\top D)\odot\phi_1'(A).
\]

Initialization is independent \(A_{j\alpha}\sim N(0,1)\),
\(W_{ij}\sim N(0,1/n)\), and \(w=0\). Choose, independently of width,

\[
\phi_1(s)=\sin s,\qquad
\phi_2(s)=2+\left(\frac{\sin s}{s}\right)^2+e^{-s^2},
\qquad y=(4,2,2)^\top,
\]

with \(\sin s/s=1\) at zero. The sinc function is entire, as is
\(\phi_2\). The representation
\(\sin z/z=\int_0^1\cos(tz)\,dt\) bounds every derivative on each
fixed horizontal strip. Every derivative of \(e^{-z^2}\) is a polynomial
times \(e^{-z^2}\), and on \(|\operatorname{Im}z|\leq B\) its
absolute value is bounded by a polynomial in \(|\operatorname{Re}z|+B\)
times \(e^{B^2-(\operatorname{Re}z)^2}\). Products and sums preserve
these strip bounds. Both activations therefore satisfy the stated
bounded-strip requirements. On the real axis,

\[
2<\phi_2(s)\leq4,\qquad
\phi_2(0)=4,\qquad \phi_2'(0)=0,\qquad \phi_2''(0)=-\frac83.
\]

The population matrices are positive definite. The first is
\(G_1=vI_3\), with \(v=(1-e^{-2})/2>0\). If \(z\sim N(0,v)\),
write \(\mu=\mathbb E\phi_2(z)\) and
\(\sigma^2=\operatorname{Var}(\phi_2(z))\). The variance is positive
because \(\phi_2\) is continuous and nonconstant and the Gaussian has
positive density everywhere. Independent coordinates give
\(G_2=\sigma^2I_3+\mu^2\mathbf1\mathbf1^\top\succ0\).

The labels are realizable at every \(n\geq3\). Choose
\(U=(I_3/2;0)\), and make the first three rows of \(H\) equal to

\[
C=(4-d)I_3+d\mathbf1\mathbf1^\top,
\qquad d=\phi_2(\pi)=2+e^{-\pi^2}\in(2,3),
\]

by using preactivations zero on the diagonal and \(\pi\) off the
diagonal. The eigenvalues \(4-d,4-d,4+2d\) are positive. Set the first
three readouts to \(nC^{-1}y\) and all others to zero. This gives
\(f=y\). The same realizable nonzero determinants show that both initial
feature arrays have rank three almost surely: their determinants are
nonzero real analytic functions of variables with Gaussian densities.

## Strict outer minima approaching the limiting feature value

Set

\[
q(s)=\left(\frac{\sin s}{s}\right)^2+e^{-s^2}.
\]

For \(s>0\), differentiation gives

\[
q'(s)=\frac{\sin(2s)}{s^2}
 -\frac{2\sin^2s}{s^3}-2se^{-s^2},
\]

\[
q''(s)=\frac{2\cos(2s)}{s^2}
 -\frac{4\sin(2s)}{s^3}
 +\frac{6\sin^2s}{s^4}+(4s^2-2)e^{-s^2}.
\]

For each integer \(k\geq1\), put \(a_k=k\pi\). On
\([a_k,a_k+1/4]\), one has \(s>3\),
\(\cos(2s)\geq7/8\), and \(0\leq\sin(2s)\leq1/2\). Hence

\[
q''(s)\geq\frac7{4s^2}-\frac2{s^3}
\geq\frac{13}{12s^2}>0.
\]

At the left endpoint, \(q'(a_k)=-2a_ke^{-a_k^2}<0\). At the right
endpoint, the elementary bounds \(\sin(1/2)\geq23/48\) and
\(\sin^2(1/4)\leq1/16\) give

\[
q'(s)\geq\frac1{s^2}
 \left(\frac7{16}-2s^3e^{-s^2}\right)
\geq\frac1{s^2}\left(\frac7{16}-54e^{-9}\right)>0.
\]

Here \(s^3e^{-s^2}\) is decreasing for \(s\geq3\).
Consequently there is a unique \(c_k\in(a_k,a_k+1/4)\) with
\(q'(c_k)=0\), and \(q''(c_k)>0\). Define

\[
b_k=\phi_2(c_k)=2+q(c_k).
\]

Strict decrease between \(a_k\) and \(c_k\), together with positivity
of the exponential term, proves

\[
0<b_k-2<q(a_k)=e^{-k^2\pi^2}.
\]

Thus the outer activation has strict local minima at values \(b_k>2\)
approaching \(2\), while its fixed strict maximum at zero has value \(4\).

## Attracting network minima with positive losses tending to zero

For every \(k\geq1\), let

\[
h_k=(4,b_k,b_k)^\top,\qquad
s_k=\frac{h_k^\top y}{\|h_k\|^2}
 =\frac{16+4b_k}{16+2b_k^2}>0.
\]

Choose \(U_*=(I_3/2;0)\), realized by first-layer diagonal entries
\(\pi/6\) and all other entries zero. Give every row of \(W_*\) the
value \((0,2c_k,2c_k,0,\ldots,0)\), so every preactivation row is
\((0,c_k,c_k)\). Set \(w_i=s_k\). The output, residual and loss are

\[
f_k=s_kh_k,\qquad
r_k=\frac{b_k-2}{b_k^2+8}(-4b_k,8,8)^\top,
\]

\[
L_k=\frac13\|r_k\|^2
 =\frac{16(b_k-2)^2}{3(b_k^2+8)},
\qquad
0<L_k<\frac49e^{-2k^2\pi^2}\longrightarrow0.
\]

These are full-network critical points: \(h_k^\top r_k=0\), and
every outer derivative vanishes. They are actual local minima. Near each
preactivation row, its first feature is at most \(4\), and its other
two features are at least \(b_k\). Since
\(r_{k,1}<0<r_{k,2}=r_{k,3}\), every such nearby feature row \(h\)
satisfies \(r_k^\top h\geq r_k^\top h_k=0\). Keeping readouts
positive and expanding \(\|f-y\|^2\) around \(f_k\) proves
\(L\geq L_k\).

The normal curvature is strictly positive. The quadratic loss increment is

\[
\frac{\|h_k\|^2}{3n^2}\left(\sum_i\delta w_i\right)^2
 +\frac1{3n}\sum_{i,\alpha}
w_i r_{k,\alpha}\phi_2''(Z_{*,i\alpha})
(\delta Z_{i\alpha})^2.
\]

All coefficients in the second term are positive: the first-coordinate
residual and curvature are both negative, and the other residuals and
curvatures are positive. Its kernel is exactly the tangent space to

\[
Z=Z_*,\qquad \sum_iw_i=ns_k,
\]

which is a smooth local manifold because \(U_*\) has column rank three
and \(W\mapsto WU_*\) is onto. In local normal coordinates,
\(L-L_k\) is comparable to squared normal distance and
\(\|\nabla L\|^2\) is bounded above and below by positive multiples
of \(L-L_k\). The flow has constant positive mobility
\(\operatorname{diag}(nI_A,I_W,nI_w)\). Dissipation therefore gives
exponential loss convergence, and the upper gradient bound gives finite
remaining path length. Starting sufficiently close keeps the trajectory
inside the patch and makes it converge to the minimum manifold. In
particular, these attracting trajectories are bounded. Constants may depend
on \(n\) and \(k\).

Each minimum is accessible from exact zero readout. Keep its displayed hidden
parameters and initialize \(w=0\). The outer derivatives vanish, so the
hidden parameters stay fixed and every readout satisfies

\[
\dot s=\frac23(h_k^\top y-\|h_k\|^2s),\qquad
s(t)=s_k\left(1-e^{-\frac23\|h_k\|^2t}\right).
\]

This trajectory enters the attracting neighborhood at finite time. Continuity
of the finite-time flow supplies an open neighborhood of its initial
\((A,W)\), still with \(w=0\), whose trajectories converge to the same
local minimum manifold. The Gaussian density is positive everywhere, so
this neighborhood has positive probability at every fixed \(n\).
Therefore, for this single fixed problem,

\[
\forall n\geq3\ \forall k\geq1:\qquad
\mathbb P\!\left[\lim_{t\to\infty}L_n(t)=L_k\right]>0,
\qquad L_k\downarrow0\ \text{along a subsequence}.
\]

The subsequence qualification avoids asserting monotonicity of the original
sequence; positivity and convergence to zero already give infinitely many
distinct positive critical values.

Initial loss decreases strictly for every initialization, since
\(\dot L(0)=-4\|H(0)y\|^2/(9n)<0\). If feature motion is also
required, perturb a single \(W_{i1}\) from zero to a sufficiently small
\(\rho\ne0\) inside the open basin. Define
\(D_0=((H(0)y)y^\top)\odot\phi_2'(Z(0))\). Its sole nonzero entry
is then \(D_{0,i1}=4(H(0)y)_i\phi_2'(\rho/2)\ne0\), and the exact
flow gives

\[
\ddot U_{11}(0)=\tfrac13\rho D_{0,i1}\ne0,\qquad
\ddot Z_{i1}(0)=\tfrac49D_{0,i1}
\left(\tfrac1{4n}+\tfrac34\rho^2+8c_k^2\right)\ne0.
\]

Also \(\ddot H_{i1}(0)=\phi_2'(\rho/2)\ddot Z_{i1}(0)\ne0\).
These properties persist on an open subset of positive Gaussian probability.

## A common finite time still does not supply the bridge

Along the exact zero-readout reference trajectory,

\[
L(t)=L_k+(8-L_k)e^{-\frac43\|h_k\|^2t}
\leq L_k+8e^{-32t},
\]

because \(L(0)=\|y\|^2/3=8\) and \(\|h_k\|^2>24\). For any
\(0<\varepsilon<1\), choose \(k\) with \(L_k<\varepsilon/4\)
and set

\[
T_\varepsilon=\frac1{32}\log\frac{32}{\varepsilon}.
\]

This time is independent of width, and the reference path has
\(L(T_\varepsilon)<\varepsilon/2\). Intersect its open basin on the
zero-readout slice with the open finite-time condition
\(L(T_\varepsilon)<\varepsilon\). Their intersection contains the
reference initialization and has positive Gaussian probability. Thus

\[
\forall\varepsilon\in(0,1)\ \exists T_\varepsilon<\infty\quad
\forall n\geq3:\quad
\mathbb P\!\left[
L_n(T_\varepsilon)<\varepsilon,
\ \lim_{t\to\infty}L_n(t)=L_k>0
\right]>0.
\]

These events can also require bounded trajectories and motion of both hidden
feature arrays. Their probabilities may depend on \(n\), \(k\), and
\(\varepsilon\); there is no width-uniform lower bound here.

In particular, no positive scalar threshold can make small finite-time loss
an almost-sure certificate of exact terminal fitting under the full stated
hypotheses. The balance invariants cannot forbid these examples: they are
actual solutions of the exact flow, with regular sine coordinates and bounded
parameters in their final attracting neighborhoods. Analyticity likewise
cannot give a global critical-value gap; the centers of this sequence of
minima escape to infinity in parameter space as \(k\to\infty\).

There remains a valid measure-theoretic bridge when the quantifiers are
stronger. Write \(\ell_n=\lim_{t\to\infty}L_n(t)\). If, for a fixed
\(n\), one proves

\[
\mathbb P[L_n(T_\varepsilon)>\varepsilon]\leq\delta_n
\quad\text{for every }\varepsilon>0,
\]

with the same \(\delta_n\) for all tolerances, monotonicity gives
\(\mathbb P[\ell_n>\varepsilon]\leq\delta_n\), and continuity of
probability along \(\varepsilon\downarrow0\) gives
\(\mathbb P[\ell_n>0]\leq\delta_n\). A bound valid only for
\(n\geq N(\varepsilon)\) does not permit this fixed-width passage.
The present construction rules out the general scalar loss-gap shortcut; it
neither rules out a stronger probabilistic estimate nor resolves the requested
width-uniform counterexample.
