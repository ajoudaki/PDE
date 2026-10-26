# Correlated sources: residual-adaptive continuation and its precise limitation

Status: scoped theoretical partial result, derived and locally audited by its
author; not independently checked or promoted. The adaptive disk estimate
below improves the existing panel count by one logarithm. It does **not**
establish a subquadratic compression theorem. A separate, completely proved
approximation-class example explains why changing the polynomial basis or
using only the available analytic bounds cannot complete that theorem.

The permitted scientific inputs used here were this study's
`CORRELATED_DYNAMICS.md`, `CORRELATED_ROW_GEOMETRY.md`,
`CORRELATED_TAYLOR_ROUTE.md`, `TAYLOR_EXTENSION.md`, and
`RAW_TAYLOR_FITTING.md`. The finite-origin-jet and panel-source interfaces in
`paper/compact_selected.tex`, and the opening projection identities and
storage statement in `paper/compact_legendre.tex`, were also inspected.
Required proof, conjecture, canonical-notation, and shared process
instructions were read. No other study or archived book was used, and no
experiment was run.

## The actual network and the target

Fix the finite unit training inputs \(v_a\in\mathbb R^d\), \(a\le m\), and
labels \(y_a\). Distinct inputs are neither identical nor antipodal. The
first matrix is \(B\in\mathbb R^{n\times d}\), the middle matrix is
\(W\in\mathbb R^{n\times n}\), and the readout is \(w\in\mathbb R^n\).
For every declared training or passive input define

\[
A_a=Bv_a,\quad U_a=\phi_1(A_a),\quad Z_a=WU_a,
\quad H_a=\phi_2(Z_a),\quad f_a=w^\top H_a/n,
\]

where

\[
g(z)=\phi_1'(z)=c\exp(-\exp(z^4)),\qquad
\phi_1(z)=c\int_0^z\exp(-\exp(u^4))\,du,\qquad
\phi_2(z)=z(1+z^2)^{-1/4}.
\]

The constant \(c\) normalizes the real limits of \(\phi_1\) to \(\pm1\).
For training inputs set

\[
r_a=f_a-y_a,\quad \rho=\|r\|_2/\sqrt m,\quad
\delta_a=\phi_2'(Z_a)\odot w,\quad k_a=W^\top\delta_a,
\quad \gamma=2/m.
\]

The loss is \(m^{-1}\sum_a r_a^2\), the mobilities are \((n,1,n)\), and
the canonical gradient flow is exactly

\[
\dot B=-\gamma\sum_a r_a\{g(A_a)\odot k_a\}v_a^\top,
\qquad
\dot W=-\frac\gamma n\sum_a r_a\delta_aU_a^\top,
\qquad
\dot w=-\gamma\sum_a r_aH_a.
\tag{1}
\]

Initialization has independent standard Gaussian entries in \(B(0)\),
independent \(N(0,1/n)\) entries in \(W(0)\), and \(w(0)=0\). Work on the
dense fitting and row-confinement event established in the cited study
notes. With constants independent of width, its relevant consequences are

\[
\rho(t)\le C e^{-\lambda t},\quad
\int_0^\infty\rho(t)\,dt\le C,\quad
\sup_t\|W(t)\|_{\rm op}\le C,\quad
\sup_{t,j}\|B_{j:}(t)\|_2\le C\sqrt{\log(en)},
\tag{2}
\]

and bounded normalized Euclidean norms of \(U_a,Z_a,H_a,w,\delta_a,k_a\).
In addition, \(\sup_t\|w(t)\|_\infty\le Cn^{1/4}\). Only
\(\sup_{t,a}\|k_a(t)\|_\infty\le C\sqrt n\) is presently available.
The full tangent-kernel gap needed for the final raw-fitting bootstrap is
also supplied by the dense theorem.

The target remains the initialized-data-only, autonomous raw selected
architecture of `CORRELATED_TAYLOR_ROUTE.md`, with inverse-polynomial
prediction error for all physical time, including the fitted endpoint,
and total fixed plus moving exact-real state \(o(n^2)\). No later dense
trajectory, output playback, encoded vector field, or uncharged initialized
dense mixer is permitted. Nothing below changes that target.

## A residual-adaptive disk estimate

Write \(\Theta=(B,W,w)\), with mobility norm

\[
\|\Delta\Theta\|_{\rm mob}^2
=\|\Delta B\|_F^2/n+\|\Delta W\|_F^2
 +\|\Delta w\|_2^2/n.
\tag{3}
\]

For \(\ell_n=\log(en)\), fix a sufficiently small width-independent \(b>0\)
and put

\[
\varepsilon_n=\frac{b}{\sqrt n\,\ell_n^{3/2}}.
\tag{4}
\]

Every real anchor \(\Theta(t)\) has a complex mobility ball of radius
\(4\varepsilon_n\) on which all required forward, backward, and augmented
tangent sources have bounded normalized Euclidean norms. Here and below
the constants in \(b\) absorb the fixed data and row-confinement constants.
The construction of this ball is worth recalling because a real norm bound
alone would not justify analytic continuation.

If \(a\) is a real first preactivation, a disk of radius
\(b_1(1+|a|)^{-3}\) satisfies

\[
|z^4-a^4|\le Cb_1.
\]

For small \(b_1\), the real part of \(e^{z^4}\) is at least
\(c_1e^{a^4}>0\). Thus \(g\) is bounded on that disk, and integrating \(g\)
from its real center bounds \(\phi_1\) there. A mobility perturbation of
size \(4\varepsilon_n\) changes any first preactivation by at most
\(4\sqrt n\varepsilon_n\), which fits inside these disks by (2).
The resulting forward subtraction gives

\[
\|\Delta U_a\|_2\le C\sqrt n\varepsilon_n,\qquad
\|\Delta Z_a\|_2\le C\sqrt n\varepsilon_n.
\tag{5}
\]

The branch of \(\phi_2\) positive on the real axis is holomorphic, with
bounded first derivative, on \( |\operatorname{Im}z|<1/4\). After reducing
\(b\), (5) keeps every second preactivation in this strip. The estimates
can first be applied up to the boundary and give a strict margin there.
They therefore justify the whole complex ball. Operator bounds, bounded
gates, and normalized Euclidean bounds then control all the finite source
formulas, including the correlated augmented sources

\[
q_{ba}=g(A_b)\odot g(A_a)\odot k_a,\qquad
u_{ba}=\phi_2'(Z_b)\odot\delta_a,\qquad
t_{ba}=\phi_2'(Z_b)\odot Wq_{ba},
\tag{6}
\]

and their required initialized images. In particular each source coordinate
is bounded by \(C\sqrt n\) throughout the ball.

There is a further useful bound on that same ball:

\[
\|D f_a(\Theta+\Delta\Theta)\|_{{\rm mob}\to\mathbb C}\le C.
\tag{7}
\]

To see it without a coordinate maximum, differentiate the raw output:

\[
D f_a[\Delta\Theta]
=\frac{\Delta w^\top H_a}{n}
 +\frac{\delta_a^\top\Delta W U_a}{n}
 +\frac{k_a^\top\{g(A_a)\odot\Delta Bv_a\}}{n}.
\tag{8}
\]

The three terms are bounded respectively by
\(C\|\Delta w\|_2/\sqrt n\), \(C\|\Delta W\|_F\), and
\(C\|\Delta B\|_F/\sqrt n\), using only the complex RMS and gate bounds
already proved. Consequently the complex residual on this ball is at most
\(C\{\rho(t)+\varepsilon_n\}\). Each residual-free direction in (1)
also has bounded mobility norm. If \(F(\Theta)\) denotes its holomorphic
vector field, then

\[
\sup_{\|\Delta\Theta\|_{\rm mob}\le4\varepsilon_n}
\|F(\Theta(t)+\Delta\Theta)\|_{\rm mob}
\le C\{\rho(t)+\varepsilon_n\}.
\tag{9}
\]

Cauchy's formula on complex lines bounds \(DF\) on the concentric smaller
ball by \(C\{\rho(t)+\varepsilon_n\}/\varepsilon_n\). The integral map

\[
\Xi(\zeta)=\Theta(t)+\int_0^\zeta F(\Xi(\xi))\,d\xi
\]

is therefore a contraction on holomorphic functions staying in a ball of
radius \(\varepsilon_n\), provided the time radius is a sufficiently small
constant times \(\varepsilon_n/(\rho(t)+\varepsilon_n)\). The displacement
bound and contraction constant both follow directly from (9), with strict
margins after reducing that constant. This proves the local source radius

\[
r_n(t)\ge
\frac{c\varepsilon_n}{\rho(t)+\varepsilon_n}.
\tag{10}
\]

This estimate uses the actual residual factor in the vector field. It does
not replace physical time by a residual clock, divide by a possibly zero
residual, or alter the runtime.

For setup, use the deterministic smaller radius

\[
\widehat r_n(t)
=\frac{c_2}{1+C_2\varepsilon_n^{-1}e^{-\lambda t}},
\tag{11}
\]

where (2) makes (11) valid in (10). Starting at \(t_0=0\), take
\(t_{j+1}-t_j=\widehat r_n(t_j)/4\), truncating the final interval at
\(T=D\log(en)/\lambda\). This choice needs no later dense data. To count
panels, let \(a_n(t)=1+C_2\varepsilon_n^{-1}e^{-\lambda t}\).
On any complete panel its integral is bounded below by a fixed positive
constant: \(a_n(t)\ge e^{-\lambda c_2/4}a_n(t_j)\) there, while the panel
length is \(c_2/(4a_n(t_j))\). Therefore

\[
J\le C\left(1+\int_0^T a_n(t)\,dt\right)
\le C\{\log(en)+\sqrt n[\log(en)]^{3/2}\}.
\tag{12}
\]

The earlier uniform-radius estimate gave
\(J=O(\sqrt n[\log(en)]^{5/2})\). Equation (12) removes one logarithm.
The finitely many disks overlap through the real trajectory, so uniqueness
identifies their local solutions. The finite-origin-jet compiler applies
to this finite disk cover. It recovers the finitely many required panel
coefficients from origin derivatives and preserves exact initialized-image
pairing, with unrestricted finite setup work as before.

## Why this improvement still does not close compression

The established direct-coordinate comparison, using only
\(\|k_a\|_\infty\le C\sqrt n\), has the form

\[
D^+e\le C\{1+(1+n^{1/4}+\sqrt n)\rho\}(e+\eta),\qquad e(0)=0.
\tag{13}
\]

Thus its present sufficient source tolerance is
\(\eta=n^{-D_1}\exp(-C_3\sqrt n)\), with fixed sufficiently large
\(D_1,C_3\). This is a requirement of that proof, not a lower bound on the
precision needed by every possible comparison theorem. A Taylor degree

\[
K\le C\{\sqrt n+\log(en)\}
\tag{14}
\]

suffices on each quarter-radius panel, since the coordinate bound is
\(C\sqrt n\). For the fixed number of base and augmented source families,
(12)--(14) give only

\[
Q_n\le C
 \{\sqrt n[\log(en)]^{3/2}+\log(en)\}
 \{\sqrt n+\log(en)\},
\tag{15}
\]

capped by the ambient width in each layer. The right side does not prove
\(Q_n=o(n)\). The existing selected storage count \(O(Q_n^2+(m+p)d)\)
therefore still gives no subquadratic conclusion. The all-time raw-fitting
argument remains available if a useful finite-horizon source rank is found;
it is not the gap addressed by (15).

## A full-rank example satisfying even the improved analytic estimates

The following proposition concerns a class of source curves, **not** a
realization of the network (1). Its role is to delimit what a proof using
only holomorphy, source magnitude, and temporal norm bounds can establish.

Fix any constant \(\beta>0\), and set

\[
\eta_n=e^{-\beta\sqrt n},\qquad
\alpha_n=e^{-\beta\sqrt n/2},\qquad
F_{n,j}(t)=\alpha_n\sin\{2\pi j(1-e^{-t})\},\quad 1\le j\le n.
\tag{16}
\]

This defines an entire vector-valued curve \(F_n:\mathbb C\to\mathbb C^n\).
For all sufficiently large \(n\), it has the following properties.

1. Every coordinate is bounded by one on every disk

   \[
   |z-t|\le\frac{a\varepsilon_n}{e^{-t}+\varepsilon_n},\qquad t\ge0,
   \tag{17}
   \]

   for any fixed \(0<a\le1\).
2. It vanishes at \(t=0\) and tends to zero at infinity, and

   \[
   \sup_t\|F_n(t)\|_\infty\le\alpha_n,\qquad
   \frac{\|F_n'(t)\|_2}{\sqrt n}\le2\pi n\alpha_n e^{-t},\qquad
   \|F_n(t)\|_\infty\le2\pi n\alpha_n e^{-t}.
   \tag{18}
   \]

   In particular its total normalized Euclidean length tends to zero.
3. If a fixed real linear subspace \(E\subseteq\mathbb R^n\) satisfies

   \[
   \sup_{0\le t\le\log2}\inf_{v\in E}
      \|F_n(t)-v\|_\infty\le\eta_n,
   \tag{19}
   \]

   then \(\dim E=n\).

Here is a complete proof. Write \(z=t+\zeta\), with \(\zeta\) in (17).
Since \( |\zeta|\le a\le1\),

\[
|\operatorname{Im}(1-e^{-z})|
\le e^{-t}e^a|\operatorname{Im}\zeta|
\le a e^a\varepsilon_n.
\]

The elementary bound \( |\sin(x+iy)|\le e^{|y|}\) gives

\[
|F_{n,j}(z)|
\le\exp\{-\beta\sqrt n/2+2\pi a e^a n\varepsilon_n\}\le1
\tag{20}
\]

eventually, because \(n\varepsilon_n=O(\sqrt n/\ell_n^{3/2})\).
Differentiating (16) proves the velocity bound in (18). Its tail bound
uses \(\sin\{2\pi j(1-e^{-t})\}=-\sin(2\pi j e^{-t})\) and
\( |\sin u|\le|u|\) for real \(u\). The remaining assertions in (18)
follow directly. Even every fixed-order real time derivative has a
width-uniform bound: repeated differentiation gives a finite sum bounded
by \(C_p n^p\alpha_n e^{-t}\) at order \(p\ge1\).

For the rank assertion put \(s=1-e^{-t}\), and use the probability measure
\(d\nu(t)=2e^{-t}dt=2ds\) on \(0\le t\le\log2\). The elementary sine
orthogonality integral gives

\[
\int F_n(t)F_n(t)^\top\,d\nu(t)
=2\alpha_n^2\left(\int_0^{1/2}
  \sin(2\pi j s)\sin(2\pi k s)\,ds\right)_{j,k}
=\frac{\alpha_n^2}{2}I_n.
\tag{21}
\]

Let \(P_E\) be Euclidean orthogonal projection onto \(E\), and write
\(q=\dim E\). A coordinate error at most \(\eta_n\) implies Euclidean
distance at most \(\sqrt n\eta_n\). Taking the trace in (21) therefore
yields

\[
\frac{\alpha_n^2}{2}(n-q)
=\int\|(I-P_E)F_n(t)\|_2^2\,d\nu(t)
\le n\eta_n^2.
\tag{22}
\]

It follows that \(n-q\le2n e^{-\beta\sqrt n}<1\) eventually. Since
\(n-q\) is an integer, \(q=n\), proving the proposition.

The proposition permits an arbitrary time-dependent coefficient vector in
\(E\), not just Taylor or Legendre coefficients. It consequently covers
any replacement basis or panel arrangement whose output still lies in one
fixed linear source space. It also includes rational time coefficients
with fixed vector residues. Entire holomorphy alone does not help: its
useful quantitative bound is available only on disks of the stated scale.
The example has tiny variation and exponentially convergent tails, so those
two improvements do not remove the obstruction.

This is **not** an impossibility result for the canonical network, for
nonlinear state representations, or for compression at a weaker tolerance.
The curve (16) is not claimed to satisfy the coupled forward and backward
identities in (1). Its conclusion is narrower: the established analytic
disk bounds, RMS bounds, bounded temporal length, and exponential tails
cannot by themselves imply a useful linear source rank at the tolerance
currently demanded by (13).

## A concrete analytic escape condition and its unresolved step

A possible mechanism is to isolate a fixed subspace containing the rapidly
varying source components, while proving wider holomorphy for the remaining
components. This has a precise sufficient form. For each required base
source \(F\), suppose setup can supply a fixed space \(E_F\subseteq\mathbb R^n\)
and a decomposition

\[
F(t)=F_{\rm fast}(t)+F_{\rm slow}(t),\qquad
F_{\rm fast}(t)\in E_F,
\tag{23}
\]

such that the sum of the dimensions of these finitely many spaces is \(s_n\),
and all slow sources admit a finite disk cover with \(J_n\) half-radius
panels and coordinate bound at most \(n^C\). Assume their basis data and
panel coefficients are available to the permitted finite-origin-jet setup;
no future trajectory values are an extra input.

At the same tolerance \(n^{-D_1}e^{-C_3\sqrt n}\), include the spaces
\(E_F\) exactly and Taylor-approximate only \(F_{\rm slow}\). Include every
required initialized image of each fast basis vector and form the image
coefficients exactly. Each source/image pair adds at most a fixed factor
to the rank. The same geometric-series remainder used above proves

\[
Q_n\le C\{s_n+J_n(\sqrt n+\log(en))+1\}.
\tag{24}
\]

Thus \(s_n=o(n)\) and \(J_n=o(\sqrt n)\) would be sufficient for
\(Q_n=o(n)\), without any improved carrier moment or weakened stability
tolerance. Equation (24) is a conditional source construction, not a
claim that (2) supplies (23) with these orders.

The missing step is substantial. Marking a few first neurons as fast does
not show that the other source coordinates have wider holomorphy. Their
middle-layer mixtures depend on those neurons; applying the nonlinear
second activation and then the transpose mixer can carry the same nearby
complex-time singular behavior into many other coordinates. Likewise,
retaining a fast neuron does not make its evolving value exact: errors in
its neighboring coordinates still enter its current backward carrier.
No such exemption is used in (24); the full precision required by (13)
is retained for every approximated source.

The exact open analytic obligation is therefore a fixed-small-subspace
decomposition of the **coupled source families**, with a quantitative wider
disk cover for the complement. Anisotropic parameter balls would be useful
only if they prove this stronger source statement, or directly give
\(o(\sqrt n)\) useful panels. The dense norm and row-confinement estimates
do not currently prove either assertion. A genuinely improved stability
estimate that lowers the required logarithmic precision below order
\(\sqrt n\) would provide a different escape; that is separate from the
analytic argument here.

The defensible outcome of this route is consequently the proved adaptive
continuation estimate (10)--(12), the proved limitation (16)--(22), and
the explicit unresolved decomposition target (23)--(24). General correlated
subquadratic compression remains open in this note.
