# An open running family in the exact planar tilted flow

For every \(0<\varepsilon<1\), the planar flow in the assignment has a nonempty open set of unbounded running trajectories. In particular, almost-everywhere capture at lattice stationary points is false for \(0.6<\varepsilon<1\). In that range, the running set coexists with the stated local capture sectors.

This is a prompt-only derivation for the autonomous planar system. It uses no neural coupling claim, external study material, or experiments. The canonical-notation and rigorous-proof skills were applied. The argument is to prove one regular transit across half a spatial period, then use the exact reversal symmetry to obtain an identity return map and an open family of running trajectories.

## Coordinates and the exact reversal symmetry

Write \(A=(x,y)\in\mathbb R^2\), and set
\[
d=\sqrt3\,y,\qquad
a=(x+d)/2,\qquad b=(x-d)/2.
\]
The assigned potential and its derivative are
\[
V(x,y)=\tfrac12\phi(a)+\tfrac12\phi(b)+\phi(x),
\qquad
p(z)=\phi'(z)=2\sin^2(\pi z)(1-\varepsilon\cos(\pi z)).
\]
Thus \(p\ge0\), its zero set is \(\mathbb Z\), and it is even and has period \(2\). The exact Euclidean gradient flow is
\[
\dot x=-\tfrac14[p(a)+p(b)]-p(x),\qquad
\dot d=-\tfrac34[p(a)-p(b)].
\tag{1}
\]
The stationary points satisfy \(a,b\in\mathbb Z\), equivalently \(x,d\in\mathbb Z\) with the same parity. Away from these points, \(\dot x<0\).

The lines \(d=0\) and \(d=2\) are invariant, since \(p(a)=p(b)\) there. We work in the open strip \(0<d<2\). Its only interior stationary points have \(d=1\) and odd \(x\). On the lower boundary the odd/odd vertices occur at \(x=2\pmod4\); on the upper boundary they occur at \(x=0\pmod4\).

On regular trajectories we may use \(x\) as the independent variable. The slope equation is
\[
\frac{dd}{dx}=h(x,d):=
\frac{3[p((x+d)/2)-p((x-d)/2)]}
{p((x+d)/2)+p((x-d)/2)+4p(x)}.
\tag{2}
\]
Evenness and periodicity of \(p\) imply
\[
h(-x,d)=-h(x,d),\qquad h(x+4,d)=h(x,d),
\]
and hence
\[
h(2+t,d)=-h(2-t,d).
\tag{3}
\]
Consequently any regular solution passing from \(x=0\) to \(x=2\) retraces its \(d\)-profile from \(x=2\) to \(x=4\): explicitly, if its first segment is \(d_0(x)\), the next segment is \(d_0(4-x)\). Its full-period return is exactly the identity. This conclusion requires regular passage; the following argument proves such passage and does not assume it.

## A regular transit starting at \((x,d)=(0,1)\)

Let \(d(x)\) solve (2) with \(d(0)=1\), initially using increasing \(x\). This parametrizes the same orbits as (1), in the reverse physical-time direction.

On the line \(d=1\),
\[
p((x+1)/2)-p((x-1)/2)
=4\varepsilon\sin(\pi x/2)\cos^2(\pi x/2)>0
\]
for \(0<x<2\), except at the stationary location \(x=1\). At the initial point, \(h(0,1)=0\) and
\[
\partial_xh(0,1)=\tfrac32\pi\varepsilon>0.
\]
Thus \(d(x)>1\) for small positive \(x\), and the positive slope on the boundary \(d=1\) prevents a subsequent downward crossing at any regular point of \(0<x<2\). Invariance and uniqueness prevent crossing \(d=2\).

The only possible obstructions to reaching \(x=2\) regularly are therefore convergence to the mixed-parity vertex \((1,1)\), or to the even/even vertex \((2,2)\). Every other point of the closed passage region has a regular slope equation. We exclude the two vertices separately.

### The mixed-parity vertex cannot be approached from the upper left

Near \((1,1)\), put \(\xi=x-1<0\), \(\eta=d-1>0\), and \(\rho^2=\xi^2+\eta^2\). At any integer \(m\),
\[
p(m+z)=2\pi^2[1-\varepsilon(-1)^m]z^2+O(z^4).
\tag{4}
\]
Substitution into (2) gives
\[
h(x,d)=
\frac{3[\varepsilon(\xi^2+\eta^2)+2\xi\eta]}
{(9+8\varepsilon)\xi^2+2\varepsilon\xi\eta+\eta^2}
+O(\rho^2).
\tag{5}
\]
The error is uniform in direction because the displayed denominator is positive definite.

Set \(v=\eta/(-\xi)>0\), and define
\[
H(v)=\frac{3[\varepsilon(1+v^2)-2v]}
{9+8\varepsilon-2\varepsilon v+v^2}.
\]
The crucial sign is
\[
H(v)+v=
\frac{v^3+\varepsilon v^2+(3+8\varepsilon)v+3\varepsilon}
{9+8\varepsilon-2\varepsilon v+v^2}>0
\qquad(v\ge0).
\tag{6}
\]
Choose a fixed large \(B\) so that \(H(v)>\varepsilon\) for \(v\ge B\). On the compact interval \([0,B]\), \(H(v)+v\) has a positive minimum. Thus, in a sufficiently small neighborhood of the vertex, the exact slope has both properties:

- \(h+v\ge c>0\) when \(0\le v\le B\);
- \(h>\varepsilon/2>0\) when \(v\ge B\).

If the trajectory approached this vertex, then
\[
\frac{dv}{dx}=\frac{h+v}{1-x}.
\]
It could not remain below \(B\), because integrating \(c/(1-x)\) diverges as \(x\uparrow1\). Once it reaches \(B\), its ratio continues increasing and \(\eta'=h>0\). The latter contradicts \(\eta\to0\). This excludes approach to \((1,1)\), including approaches with an unbounded slope ratio.

The trajectory therefore passes \(x=1\) with \(1<d(1)<2\).

### The even/even vertex cannot be approached from the lower left

Near \((2,2)\), put \(\xi=x-2<0\), \(\eta=d-2<0\), and again \(\rho^2=\xi^2+\eta^2\). Here all three activation arguments are near even integers. Their common quadratic coefficient in (4) is positive. Moreover, the numerator in (2) is divisible by \(\xi\eta\), because the local derivative is even. Consequently
\[
h(x,d)=
\frac{6\xi\eta+O(|\xi\eta|\rho^2)}
{9\xi^2+\eta^2+O(\rho^4)}.
\tag{7}
\]
There is a neighborhood and a constant \(C>0\) in which, for \(\xi,\eta<0\),
\[
0\le \frac{h}{\eta/\xi}\le\frac34,
\qquad
h\le C\frac{|\xi\eta|}{\xi^2+\eta^2}.
\tag{8}
\]
The first estimate uses the limiting upper bound \(6/9=2/3\), leaving strict slack.

Suppose the trajectory approached this vertex. Define positive quantities
\(\tau=2-x\), \(r=2-d\), and \(v=r/\tau\). Then (8) gives
\[
\frac{dv}{dx}=\frac{v-h}{\tau}\ge\frac{v}{4\tau},
\]
so \(v\to\infty\) as \(x\uparrow2\). But the second estimate in (8) also gives
\[
\frac{d}{dx}(r^2-C\tau^2)
=-2rh+2C\tau\ge0.
\tag{9}
\]
Once \(v^2>C\), the expression in (9) is strictly positive and remains so. It follows that \(r\) cannot tend to zero. This contradiction excludes approach to \((2,2)\).

The solution therefore reaches \(x=2\) at a regular interior point of the strip. Its entire segment from \(0\) to \(2\) is compact and avoids every stationary point.

## Open running set and its dynamical meaning

By continuous dependence of the regular slope equation on initial data, an open interval \(I\) containing \(1\) has the same regular passage property: every initial condition \(d(0)\in I\) reaches \(x=2\) inside the strip. The exact reflection (3) then extends each trajectory to \(x=4\) and returns it to its original \(d(0)\). Repeating gives a regular \(4\)-periodic profile \(d(x)\).

For each of these profiles, the positive continuous function
\[
\tfrac14[p((x+d(x))/2)+p((x-d(x))/2)]+p(x)
\]
has a strictly positive minimum on one compact period. Equation (1) therefore makes \(x(t)\to-\infty\), with speed bounded away from zero along that orbit, while \(d(t)\) and \(y(t)=d(t)/\sqrt3\) remain bounded. The vector field is globally bounded, so these trajectories exist for every forward time.

The profiles for \(d(0)\in I\), together with their regular flow images, form an open subset of the plane. This can also be seen directly from the positive scalar variational derivative
\[
\frac{\partial d(x;d_0)}{\partial d_0}
=\exp\!\left(\int_0^x\partial_dh(s,d(s;d_0))\,ds\right)>0
\]
on each regular period. The running set consequently has positive two-dimensional Lebesgue measure.

Thus the original proposed potential cannot provide almost-everywhere planar pinning. The obstruction is an open family of regular running orbits with exactly identity spatial return, rather than a single exceptional separatrix. The proof does not quantify the total basin fraction and does not address modifications that destroy the evenness of \(\phi'\).

## Additional perturbation: exact first variation and a half-map caveat

The subsequent prompt proposes
\[
\phi_\delta(z)=\phi(z)+\frac{\delta}{\pi}\sin^4(\pi z),
\qquad \varepsilon+|\delta|<1.
\]
Writing
\[
q(z)=4\sin^3(\pi z)\cos(\pi z),\qquad
p_\delta(z)=p(z)+\delta q(z),
\]
the derivative remains nonnegative with precisely the integer zero set. The perturbation preserves the quadratic jets of \(p\), the invariant strip boundaries, and the glide symmetry
\[
h_\delta(x+2,2-d)=-h_\delta(x,d).
\tag{10}
\]
It breaks the original reversal symmetry at fixed \(\delta\); the surviving relation is \(h_\delta(-x,d)=-h_{-\delta}(x,d)\).

Here is an exact first-variation formula on any compact interval of regular unperturbed running initial data. Let \(d(x;d_0)\) be the original periodic profile, let
\[
J(x;d_0)=\frac{\partial d(x;d_0)}{\partial d_0}>0,
\qquad J(0;d_0)=J(4;d_0)=1,
\]
and, along that profile, put
\[
N=p(a)-p(b),\qquad D=p(a)+p(b)+4p(x).
\]
Differentiating the slope equation with respect to \(\delta\) gives
\[
h_1(x,d):=\left.\partial_\delta h_\delta(x,d)\right|_{\delta=0}
=\frac{3\{[q(a)-q(b)]D-N[q(a)+q(b)+4q(x)]\}}{D^2}.
\tag{11}
\]
The return map \(P_\delta\) defined using increasing \(x\), from \(0\) to \(4\), consequently satisfies
\[
P_\delta(d_0)=d_0+\delta M(d_0)+O(\delta^2),
\qquad
M(d_0)=\int_0^4\frac{h_1(x,d(x;d_0))}{J(x;d_0)}\,dx.
\tag{12}
\]
This follows from the scalar inhomogeneous variational equation and is uniform on compact intervals avoiding the critical trajectories. The original reversal implies that both \(h_1\) along the profile and \(J\) are symmetric about \(x=2\), so equivalently
\[
M(d_0)=2\int_0^2\frac{h_1(x,d(x;d_0))}{J(x;d_0)}\,dx.
\tag{13}
\]
The physical forward-time return uses decreasing \(x\), so it is \(P_\delta^{-1}\), with first displacement \(-\delta M\). If \(M\) has a simple zero \(d_*\), the nearby periodic orbit is physically attracting when \(\delta M'(d_*)>0\), and repelling when \(\delta M'(d_*)<0\). Neither the existence nor the sign of such a zero has been proved here.

The glide symmetry does not by itself supply a periodic orbit that can be continued from \(\delta=0\). To see this, let \(T_\delta\) denote a regular half-passage from \(x=0\) to \(x=2\), and let \(R(d)=2-d\). Where both passages are defined,
\[
P_\delta=(R\circ T_\delta)^2.
\tag{14}
\]
Although \(R\circ T_\delta\) is decreasing, its domain can have disconnected components.

In fact \(K_0=R\circ T_0\) has **no regular fixed point**. The original symmetries give
\[
h(2-x,2-d)=h(x,d).
\]
If a regular orbit had \(T_0(d_0)=2-d_0\), then both \(d(x)\) and \(2-d(2-x)\) would solve the same regular initial-value problem at \(x=0\). Uniqueness would force
\(d(x)=2-d(2-x)\), and hence \(d(1)=1\). But \((1,1)\) is a stationary point, contradicting regular passage. Thus every connected component of the original running domain is exchanged with a distinct component by the decreasing involution \(K_0\); it is not a decreasing self-map of a single running interval.

An implicit-function argument starting from a regular fixed point of \(K_0\) is therefore unavailable. Breaking the identity return may produce drift toward absorbing boundaries, persistent running cycles, or other behavior determined by the actual return displacement. Equations (11)–(13) identify the first variation that must be controlled; this bounded derivation proves no global sign for it and no almost-everywhere pinning theorem for the perturbed potential.
