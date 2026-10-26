# A bounded-strip obstruction to the proposed fast-tail condition

This lemma uses only the explicit candidate tail condition supplied in the scoped assignment and elementary complex analysis proved or justified below. It does not use another study or any external source.

**Conclusion.** A nonconstant activation whose derivative is holomorphic and uniformly bounded on a strip cannot satisfy

\[
\limsup_{R\to\infty}e^{-DR^2}\log\frac1{\delta(R)}=+\infty
\quad\text{for every }D>0,\qquad
\delta(R)=\sup_{|x|\ge R}|\phi'(x)|.
\tag{1}
\]

In fact the expression on the left tends to zero for every \(D>0\). Thus a theorem requiring (1) lies outside the original class of nonconstant activations with a bounded holomorphic derivative on a strip. This is a statement about that sufficient condition, not an impossibility result for all-time fitting in the analytic class.

## Lemma and proof

Let \(g\) be a nonzero holomorphic function on

\[
S_\rho=\{z\in\mathbb C:|\operatorname{Im}z|<\rho\},
\qquad 0<\rho<\infty,
\]

and assume \(|g(z)|\le M\) there for some \(M>0\). Define

\[
\delta(R)=\sup_{|x|\ge R}|g(x)|,\qquad R\ge0.
\]

For every \(h\in(0,\rho)\), there are finite constants \(C_h>0\) and \(R_h\) such that

\[
0\le \log\frac{M}{\delta(R)}
\le C_h e^{\pi R/h}\qquad(R\ge R_h).
\tag{2}
\]

Consequently, for every \(D>0\),

\[
e^{-DR^2}\log\frac1{\delta(R)}\longrightarrow0.
\tag{3}
\]

First, \(\delta(R)>0\) for every finite \(R\). Otherwise \(g\) vanishes on a real interval, and its Taylor expansion at an interior accumulation point, followed by analytic continuation in the connected strip, makes it identically zero.

Fix \(h\in(0,\rho)\). Since \(g\) is nonzero, there is an \(x_0\in\mathbb R\) such that

\[
z_0=x_0+ih/2,\qquad g(z_0)\ne0.
\]

Otherwise the entire horizontal line at height \(h/2\) would consist of zeros, again forcing \(g\equiv0\). Work in the smaller upper strip

\[
D_h=\{x+iy:0<y<h\}.
\]

The harmonic-measure density on its lower boundary, seen from \(z_0\), is

\[
P_h(t)=\frac1{2h\cosh\!\bigl(\pi(t-x_0)/h\bigr)}.
\tag{4}
\]

For completeness, map \(D_h\) conformally to the upper half-plane using \(\zeta=\exp(\pi z/h)\). The lower boundary maps to the positive real axis. The image of \(z_0\) is \(i e^{\pi x_0/h}\). The upper-half-plane Poisson density at \(i a\) is \(a/[\pi(a^2+s^2)]\); under \(s=e^{\pi t/h}\), \(ds=(\pi/h)e^{\pi t/h}dt\), this becomes (4). Its integral over the entire real line is \(1/2\), as appropriate for a point halfway between the two strip boundaries.

Let \(\omega_R\) be the harmonic measure at \(z_0\) of the lower-boundary ray \([R,\infty)\):

\[
\omega_R=\int_R^\infty P_h(t)\,dt.
\]

For \(R\ge x_0\), use \(\cosh u\le e^u\) for \(u\ge0\) and integrate over \([R,R+1]\) to obtain the explicit lower bound

\[
\omega_R
\ge \frac{e^{\pi x_0/h}(1-e^{-\pi/h})}{2\pi}\,
e^{-\pi R/h}
=:c_h e^{-\pi R/h},
\tag{5}
\]

where \(c_h>0\).

On this boundary ray, \(|g|\le\delta(R)\), while on the rest of both boundaries \(|g|\le M\). The two-constants inequality therefore gives

\[
\log|g(z_0)|
\le \omega_R\log\delta(R)+(1-\omega_R)\log M.
\tag{6}
\]

One can justify (6) despite zeros of \(g\) and the unbounded strip as follows. For sufficiently large \(N\), the function

\[
u_N(z)=\max\{\log|g(z)|,-N\}
\]

is a bounded subharmonic function. Its boundary upper bounds are \(\log\delta(R)\) on the selected ray and \(\log M\) elsewhere, provided \(-N\) is below both constants. The Poisson extension of these two boundary constants is a bounded harmonic majorant. The subharmonic maximum principle, first in bounded domains and then by exhaustion, bounds \(u_N\) by this majorant. Equivalently, after the exponential map, apply the upper-half-plane Poisson inequality to the bounded subharmonic function; the boundary points corresponding to the strip ends have harmonic measure zero. At \(z_0\), take \(N\) large enough that \(u_N(z_0)=\log|g(z_0)|\). This proves (6).

Rearranging (6) and using (5) yields

\[
0\le\log\frac{M}{\delta(R)}
\le
\frac{\log(M/|g(z_0)|)}{\omega_R}
\le
c_h^{-1}\log\frac{M}{|g(z_0)|}\,e^{\pi R/h}.
\]

If the last numerator is zero, this bound is stronger than (2); otherwise it supplies \(C_h\). Enlarging \(C_h\) if necessary proves (2) in all cases. Finally,

\[
-\log M\le\log\frac1{\delta(R)}
\le C_h e^{\pi R/h}-\log M.
\]

Multiplication by \(e^{-DR^2}\) makes both bounding expressions tend to zero, proving (3).

## Application and boundary of the conclusion

Apply the lemma with \(g=\phi_1'\). If \(\phi_1\) is nonconstant and its derivative is holomorphic and bounded on a fixed strip, (1) is impossible. No assumption about the two limits of \(\phi_1\) is needed for this obstruction.

The derivative bound must hold in a nonzero complex strip. Boundedness only on the real axis does not imply the lemma's conclusion. Smooth activations with sufficiently rapid real tails, or activations that become exactly constant outside a compact interval, are not ruled out. Exact plateaux are themselves incompatible with nonconstant holomorphic activations by the identity theorem.

Therefore a valid global-fitting theorem under (1) can still be useful for smooth nonlinear networks. Its activation coverage must be stated as a separate class outside the bounded-strip hypothesis, and it cannot establish the original bounded-strip result by claiming that the same assumptions include standard analytic sigmoids.
