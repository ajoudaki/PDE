# Saddle avoidance from an exactly zero readout: a partial theorem

This scoped report uses the complete same-study
`UNIVERSAL_CRITICAL_ROUTE.md`, including its strict-saddle extension,
and the assigned canonical model. A separate prompt-only calculation
checked the two-head invariant-sheet obstruction below. No experiment
or other study is used.

The completed result is an avoidance theorem for critical points with
at least as many unstable directions as readout coordinates. It applies
to singular zero-readout initialization and permits nonisolated critical
points. The currently proved index bounds in the dense architecture do
not reach this threshold in every case. No general zero-readout
avoidance theorem, and no analytic readout-linear counterexample with
an open zero-readout basin of a strict saddle, was obtained.

## 1. A loss-level argument that does not require transversality

Let \(x\in\mathbb R^d\) be hidden parameters,
\(w\in\mathbb R^k\) the readout, and
\(H:\mathbb R^d\to\mathbb R^{k\times m}\) a \(C^3\) feature
map. Define
\[
 f(x,w)=H(x)^\top w,\qquad
 L(x,w)=\tfrac12\|f(x,w)-y\|^2.
 \tag{1}
\]
Fixed normalizations can be absorbed into \(H\) and the positive
clock. Train by \(\dot\theta=-P\nabla L(\theta)\), where
\(\theta=(x,w)\) and \(P\) is a fixed positive-definite mobility
matrix preserving the hidden/readout splitting. The canonical diagonal
mobilities satisfy this assumption. The invertible linear change
\(\theta=P^{1/2}\xi\) converts the flow to Euclidean gradient
flow and leaves the zero-readout slice a linear \(d\)-plane.

Write
\[
 S_0=\{(x,0):x\in\mathbb R^d\},\qquad
 L_0=\tfrac12\|y\|^2.
\]
The loss is identically \(L_0\) on \(S_0\). At a nonstationary
point of this slice, the velocity is nonzero and points in a readout
direction, since \(\nabla_xL(x,0)=0\). More intrinsically,
\[
 \frac{d}{dt}L=-\nabla L^\top P\nabla L<0
 \tag{2}
\]
at every nonstationary point. This strict inequality removes one
dimension when a flow-invariant manifold is intersected with the
initial loss level.

**Theorem.** The subset of \(S_0\) consisting of nonstationary
initial points whose forward trajectories converge to finite critical
points having at least \(k\) negative Hessian eigenvalues has
\(d\)-dimensional Lebesgue measure zero. Critical points need not
be isolated, and the Hessian may have zero eigenvalues. No analyticity
of a stable or center-stable manifold is assumed.

The proof uses the following local graph construction. At a critical
point, pass to Euclidean mobility and split the linearized vector field
into unstable coordinates \(u\in\mathbb R^\nu\), with
eigenvalues at least \(\alpha>0\), and remaining coordinates
\(v\in\mathbb R^{d+k-\nu}\), with eigenvalues at most zero:
\[
 \dot u=A_u u+R_u(u,v),\qquad
 \dot v=A_v v+R_v(u,v).
\]
The matrices are symmetric. A smooth cutoff inside a sufficiently
small ball makes \(R\) globally Lipschitz with arbitrarily small
constant \(\varepsilon\), while preserving the original field
on a smaller ball. It also makes its second derivative bounded.
Choose \(0<2\beta<\alpha\). For each prescribed \(v(0)=v_0\),
the integral equations
\[
 \begin{aligned}
 u(t)&=-\int_t^\infty e^{A_u(t-s)}R_u(u(s),v(s))\,ds,\\
 v(t)&=e^{A_vt}v_0+
             \int_0^t e^{A_v(t-s)}R_v(u(s),v(s))\,ds
 \end{aligned}
 \tag{3}
\]
are a contraction in the norm
\(\sup_{t\ge0}e^{-\beta t}\|(u(t),v(t))\|\), after taking
\(\varepsilon[1/(\alpha-\beta)+1/\beta]<1\).
The same choice can make them a contraction with weight \(2\beta\).
Their initial value \(u(0)=\psi(v_0)\) defines an invariant graph.

Here is the regularity needed below. Differences of the fixed points
are bounded by a constant times \(\|\Delta v_0\|\) in the
\(\beta\)-weighted norm. Differentiating (3) gives a linear
contraction with coefficient \(DR\). The Taylor error is bounded
by \(C\|\Delta v_0\|^2e^{2\beta t}\), because \(D^2R\)
is bounded. The contraction with weight \(2\beta\) therefore
bounds the error in \(u(0)\) by
\(C\|\Delta v_0\|^2\). Comparing the differentiated equations
also gives continuity of this derivative. Thus \(\psi\) is
\(C^1\). Finally, every trajectory remaining forever in the
smaller ball is bounded and satisfies (3): integrate its unstable
equation to time \(T\), then let \(T\to\infty\).
Consequently it lies in this graph, whose dimension is
\(d+k-\nu\).

For each critical point covered by the theorem, choose an inner ball
and an outer ball on which this local graph has the stated property.
A countable collection of inner balls covers the critical points in
question, since Euclidean space is second countable. If a trajectory
converges to one of these points, then for some ball in this collection
and some integer \(j\), its entire future after time \(j\) stays
in the associated outer ball. Its time-\(j\) value therefore belongs
to the local invariant graph.

Pull that graph back by the time-\(j\) flow map, on its open domain
of existence. This gives a \(C^1\) manifold \(S\) of dimension
\(d+k-\nu\). Flow uniqueness and differentiability make the time
map a local diffeomorphism; no globally defined backward flow is
required. The original vector field is tangent to \(S\), since
it is tangent to the local graph where the original and cutoff fields
agree. At each nonstationary point of \(S\), equation (2) says
that \(L|_S\) has a nonzero differential. Hence
\[
 S\cap\{L=L_0\}
 \quad\text{has local dimension}\quad
 d+k-\nu-1\le d-1.
 \tag{4}
\]
The initial points under consideration belong to this intersection,
because they are in \(S_0\). A \(C^1\) manifold of dimension at
most \(d-1\) has zero \(d\)-dimensional Hausdorff measure,
including when measured on the plane \(S_0\). A countable union
over balls, integer times, and manifold charts completes the proof.

This is stronger than merely observing that an open patch cannot be
contained in the stable set: it excludes positive-measure intersections
without assuming that such intersections contain an open patch.

## 2. Application to the dense architecture

Use the canonical notation
\[
 U=\phi_1(AX),\qquad V=WU,\qquad H=\phi_2(V),\qquad
 f=H^\top w/n,\qquad r=f-y,\qquad L=\|r\|^2/3.
\]
Here \(A\in\mathbb R^{n\times3}\),
\(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\).
Assume \(X\) is invertible and both activation derivatives are
nowhere zero on the real axis. The hidden dimension is
\(d=n^2+3n\), and the readout dimension is \(k=n\).

For \(n\ge3\), the initial strict descent required in the theorem
holds almost surely for every fixed nonzero \(y\). Indeed,
\(AX\) has a nonsingular Gaussian density row by row. The
componentwise first activation is a local diffeomorphism onto its open
range, so \(U(0)\) has a density on an open product set and rank
three almost surely. Conditional on such \(U(0)\), each row of
\(W(0)U(0)\) is a nonsingular three-dimensional Gaussian. The
second activation is another componentwise local diffeomorphism, so
\(H(0)\) also has rank three almost surely. Consequently
\[
 \dot L(0)=-\frac49 y^\top
                  [H(0)^\top H(0)/n]y<0.
 \tag{5}
\]
The hidden Gaussian law has a positive density on its entire
\(d\)-dimensional parameter space, exactly the measure to which
the theorem applies.

At a positive-loss critical point with a nonzero head, define
\[
 B=\operatorname{diag}(w)\phi_2'(V)\operatorname{diag}(r).
\]
The assigned report proves
\[
 BU^\top=0,\qquad W^\top B=0,\qquad B\ne0,
 \qquad
 \operatorname{index}_-(D^2L)
       \ge(n-\operatorname{rank}U)\operatorname{rank}B.
 \tag{6}
\]
It also proves that every such point is a strict saddle, even where
this numerical lower bound is weak. Hessian inertia is unchanged by
the valid local \(A\leftrightarrow U\) change of coordinates and
by the fixed positive mobilities.

The theorem therefore excludes, with probability one, convergence to
every bad critical point satisfying
\[
 (n-\operatorname{rank}U)\operatorname{rank}B\ge n.
 \tag{7}
\]
Examples include \(\operatorname{rank}U=0\), and
\(\operatorname{rank}U=1\), \(\operatorname{rank}B\ge2\)
for \(n\ge2\). Any stronger independently verified inertia bound
of at least \(n\) can be substituted in (7).

The unresolved cases include
\(\operatorname{rank}U=2\), \(\operatorname{rank}B=1\), where
the basic bound is \(n-2\), and
\(\operatorname{rank}U=1\), \(\operatorname{rank}B=1\), where
it is \(n-1\). Some additional head-variation calculations improve
particular cases, but the assigned report does not establish an index
of \(n\) in every remaining case.

All-zero-head critical points have the initial loss and are excluded
by (5) and loss monotonicity. Energy does not exclude active-head
saddles at smaller loss: the explicit zero-hidden-weight trajectory
in the assigned report converges to one. That trajectory has Gaussian
measure zero and does not contradict the partial avoidance theorem.

## 3. Why a simple invariant-sheet counterexample does not work

The following calculation is about a general analytic readout-linear
map, not a reduction of the dense network. It rules out a natural
attempt to construct an open zero-head saddle basin, but not every
possible construction.

Take one hidden coordinate \(x\) and two heads. Every squared loss
of the form (1) can be written
\[
 L(x,w)=c+\tfrac12w^\top G(x)w-b(x)^\top w,
 \qquad G(x)\succeq0,\qquad b(x)=H(x)y,
 \tag{8}
\]
where \(c=\|y\|^2/2\). Suppose the sheet
\(w_2=s(x)w_1\) is invariant under Euclidean gradient flow on an
open interval, and \(s'\ne0\) there. Expanding the derivative
of \(w_2-s(x)w_1\) in powers of \(w_1\) gives
\[
 \begin{aligned}
 b_2&=s b_1,\\
 G_{12}+sG_{22}&=s(G_{11}+sG_{12}),\\
 b_1'+s b_2'&=0,\\
 G_{11}'+2sG_{12}'+s^2G_{22}'&=0.
 \end{aligned}
 \tag{9}
\]
Define the unit vector \(e=(1,s)/\sqrt{1+s^2}\), and its
orthogonal unit vector \(e_\perp\). The first two identities say
\(b=B(x)e\) and \(G e=a(x)e\). Since
\(e^\top e'=0\), the last two identities give \(B'=a'=0\).
Thus \(B,a\) are constants on the interval. In coordinates
\(w=u e(x)+v e_\perp(x)\), the loss is exactly
\[
 L=c+\tfrac12a u^2-Bu+\tfrac12d(x)v^2,
 \qquad d(x)\ge0.
 \tag{10}
\]
The hidden velocity is zero on the invariant sheet. If \(a>0\),
every limiting equilibrium on it satisfies
\[
 L=c-\frac{B^2}{2a}
       +\frac a2(u-B/a)^2+\frac{d(x)}2v^2,
 \tag{11}
\]
and is a local minimum, not a strict saddle. If \(a=0\), Gram
realizability gives \(H(x)^\top e=0\), hence
\(B=e^\top H(x)y=0\); the zero-head state does not launch along
this sheet.

For one readout, the theorem in Section 1 already excludes convergence
from a positive-measure zero-head set to any strict saddle, assuming
finite convergence. For two or more readouts, a counterexample would
need a different mechanism, such as a stable sheet nonlinear in the
readout coordinates. No such counterexample is asserted here.

## 4. Exact unresolved point

A bad critical point with fewer than \(n\) unstable directions can
have a center-stable manifold whose intersection with \(L=L(0)\)
has dimension at least that of the zero-head slice. Dimension counting
then gives no measure-zero conclusion. Analyticity of the loss does
not justify calling an arbitrary center-stable manifold analytic, nor
does it justify globally continuing a local intersection through
different stable sets. No such continuation is used above.

The theorem concerns trajectories converging to a finite critical
point. Upgrading an assertion about arbitrary bounded trajectories
also requires a verified convergence theorem, or a separate treatment
of their accumulation sets. Even after that step, the low-index cases
in (6) remain. Thus this report supplies a valid partial slice-avoidance
theorem and identifies which dense critical strata it covers; it does
not prove almost-sure fitting of every bounded canonical trajectory in
the nowhere-zero-derivative subclass.
