# A discrete scalar-mode potential for full raw Euler training

This note proves a conditional discrete convergence theorem. It does not claim
that the square-square network satisfies the required uniform curvature and
gradient bounds. The theorem keeps all parameter blocks active and isolates
the precise estimate that a network-specific argument must provide.

## Scalar-mode setup and normalization

Consider two examples with labels \((y,sy)\), where \(y>0\) and
\(s\in\{-1,1\}\). Assume the actual population-width dynamics preserves
the symmetry for which its two outputs are \((f,sf)\). If the corresponding
second-hidden-layer features are \(H_1,H_2\), define

\[
q=\frac{H_1+sH_2}{2},\qquad
F(\theta)=f=\mathbb E[wq],\qquad
S=\mathbb E[w^2],\qquad Q=\mathbb E[q^2].
\]

The expectation denotes the population average over head neurons. Both
hidden-layer blocks remain part of the full state \(\theta\), and their
updates change \(q\).

The requested mean squared error is

\[
\mathcal L=\frac12[(f-y)^2+(sf-sy)^2]=(f-y)^2.
\]

Let \(g=\operatorname{grad}F\) be the gradient for the metric implementing
the prescribed mobilities, and let \(B=\|g\|^2\). For finite-width
mobilities \((n,1,n)\), that metric is

\[
\|\Delta\theta\|^2
=\frac1n\|\Delta A\|_F^2+\|\Delta W\|_F^2
 +\frac1n\|\Delta w\|^2.
\]

Consequently the head component of \(g\) is \(q\), so \(B\ge Q\).
The assumed scalar symmetry makes the full raw Euler step exactly

\[
\theta^+=\theta+\alpha g,\qquad
\alpha=2h(y-f),\qquad
w^+=w+\alpha q.
\]

This follows directly from the full two-example MSE gradient:
\(\nabla\mathcal L=(f-y)(\nabla f_1+s\nabla f_2)
=2(f-y)\nabla F\). Symmetry, population-limit existence, and this
identification with the canonical dynamics are inputs to the present theorem.
The theorem does not independently establish them.

At initialization \(w_0=0\), assume
\(Q_0=\mathbb E[q_0^2]>0\). Every hidden-layer derivative of \(F\)
then vanishes. The first simultaneous Euler step therefore satisfies exactly

\[
f_1=2hyQ_0,\qquad
S_1=4h^2y^2Q_0=\frac{f_1^2}{Q_0}.
\]

For half-MSE the same theorem applies after replacing \(h\) everywhere by
\(h/2\). No continuous-time approximation is made below.

## Uniform bounds required by the theorem

Assume constants \(h_0>0\), \(0<U<\infty\), and \(0\le L<\infty\) exist,
independent of the iteration number and of \(h\in(0,h_0]\), such that the
following statements hold at every state reached by a finite underfitting
Euler prefix, meaning a prefix whose outputs satisfy \(0\le f_k\le y\).

First, the next full Euler step and its output are well defined, and

\[
B\le U.
\]

Second, for the actual simultaneous update \(\alpha=2h(y-f)\),

\[
\left|F(\theta+\alpha g)-f-\alpha B\right|
\le\frac L2\alpha^2 B.
\tag{1}
\]

These hypotheses may instead be established on a larger admissible state set
that contains every such prefix. They must include the full updates of both
hidden blocks. A sufficient, stronger version of (1) is the directional
Hessian estimate

\[
\left|D^2F(\theta+t\alpha g)[g,g]\right|
\le LB,\qquad 0\le t\le1.
\tag{2}
\]

Taylor's integral formula gives (1) from (2). Notice that (2) only controls
the actual update direction, with \(g\) fixed at the beginning of the step;
it does not require an operator-norm bound for the full Hessian.

## Fixed-step theorem

Fix \(h\in(0,h_0]\) satisfying

\[
0<2hQ_0<1,\qquad
c=1-Lhy>0,\qquad
2h(1+Lhy)U\le1.
\tag{3}
\]

Define

\[
p=\frac2c,\qquad
\kappa_h=Q_0(2hQ_0)^{p-2}>0.
\]

Then every iterate is well defined, \(0<f_k\le y\) for \(k\ge1\), and
the explicit potential

\[
\frac{S_k}{f_k^p}
\]

is nonincreasing for \(k\ge1\). Moreover,

\[
\begin{aligned}
S_k&\le\frac{y^2}{Q_0}(2hQ_0)^{-(p-2)},\\
B_k&\ge Q_k\ge\kappa_h,\\
0\le y-f_k
&\le(1-2hc\kappa_h)^{k-1}(y-f_1).
\end{aligned}
\tag{4}
\]

In particular, the actual scalar-mode MSE tends geometrically to zero for
this fixed positive Euler step size.

### Proof

Suppose the prefix is underfitting. Since \(0\le\alpha\le2hy\), (1)
implies

\[
c\alpha B\le f^+-f\le(1+Lhy)\alpha B.
\tag{5}
\]

The upper bound in (5), (3), and \(B\le U\) give

\[
f^+-f\le2h(1+Lhy)U(y-f)\le y-f.
\]

The lower bound in (5) is nonnegative. Thus an underfitting prefix extends
to another underfitting iterate. Starting from \(f_0=0\), the stated
well-definedness assumption and induction give all iterates, with
\(f_k\ge f_1>0\) for \(k\ge1\).

The exact head update gives

\[
S^+=S+2\alpha f+\alpha^2 Q.
\tag{6}
\]

Cauchy--Schwarz gives \(f^2\le SQ\), while \(Q\le B\). For
\(f>0\), set \(t=\alpha B/f\ge0\). Equation (6) therefore yields

\[
\frac{S^+}{S}
\le1+\frac{2\alpha Q}{f}+\frac{\alpha^2Q^2}{f^2}
\le(1+t)^2.
\]

By (5), \(f^+/f\ge1+ct\). Concavity of the logarithm, applied to
\(1+ct=(1-c)\cdot1+c(1+t)\), gives
\(\log(1+ct)\ge c\log(1+t)\). Consequently

\[
\frac{S^+}{S}\le(1+t)^2
\le(1+ct)^{2/c}\le\left(\frac{f^+}{f}\right)^p.
\]

This proves monotonicity of \(S/f^p\). Starting at the exact first step,

\[
S_k\le\frac{f_1^{2-p}}{Q_0}f_k^p.
\]

Using \(f_k\le y\) gives the bound on \(S_k\) in (4). The same
inequality and \(Q_k\ge f_k^2/S_k\) give

\[
Q_k\ge Q_0\left(\frac{f_1}{f_k}\right)^{p-2}
\ge Q_0\left(\frac{f_1}{y}\right)^{p-2}
=\kappa_h.
\]

Finally (5) yields
\(f_{k+1}-f_k\ge2hc\kappa_h(y-f_k)\), proving (4).
If a step reaches \(f=y\), every subsequent step is zero and the same
conclusions hold.

## A common small-step range and common time bounds

The hypotheses are uniform in \(h\). Therefore there exists
\(h_*>0\) such that every \(h\in(0,h_*]\) satisfies (3) and

\[
c\ge\frac12,\qquad
\kappa_h\ge\frac{Q_0}{2},\qquad
S_k\le\frac{2y^2}{Q_0}.
\tag{7}
\]

Here is an explicit criterion for choosing that range. First choose
\(h_*\le h_0\) so that, for every \(0<h\le h_*\),

\[
2hQ_0\le\frac12,\qquad
Lhy\le\frac12,\qquad
3hU\le1,
\]

and, when \(L>0\),

\[
4Lhy\log\frac1{2hQ_0}\le\log2.
\tag{8}
\]

Such a positive range exists because \(h\log(1/h)\to0\). When
\(L=0\), (8) is unnecessary. Since

\[
p-2=\frac{2Lhy}{1-Lhy}\le4Lhy,
\]

condition (8) implies both bounds on \(\kappa_h\) and \(S_k\) in
(7). It follows that, simultaneously for all these step sizes,

\[
0\le y-f_k
\le y\exp\!\left[-\frac{Q_0}2 h(k-1)\right],
\qquad
\mathcal L_k\le y^2e^{-Q_0h(k-1)}.
\tag{9}
\]

For every \(\varepsilon>0\), the common physical-time bound

\[
T_\varepsilon
=h_*+\frac1{Q_0}\max\!\left\{0,\log\frac{y^2}{\varepsilon}\right\}
\]

ensures \(\mathcal L_k\le\varepsilon\) whenever \(kh\ge T_\varepsilon\).
In particular, \(T_{1/2}\) is a common finite horizon for the requested
MSE milestone \(1/2\), independent of the sufficiently small step size.
If \(y^2\le1/2\), that milestone already holds initially.

There is a second useful uniform time bound: the total accumulated ascent
clock is finite. Since \(B_0=Q_0\ge\kappa_h\), summing (5), including
the first step, gives

\[
\sum_{k=0}^{\infty}2h(y-f_k)
\le\frac{y}{c\kappa_h}\le\frac{4y}{Q_0}.
\tag{10}
\]

This bounds total parameter motion when the relevant gradients are bounded,
even though physical training time tends to infinity.

## What a bounded-activation argument would still need

The scalar potential is activation independent. To identify a useful missing
estimate, suppose both activations \(\phi_1,\phi_2\) and their first two
derivatives are bounded. Write

\[
M_\ell=\|\phi_\ell\|_\infty,
\qquad D_\ell=\|\phi_\ell'\|_\infty,
\qquad E_\ell=\|\phi_\ell''\|_\infty.
\]

At a finite-width state, use the normalized neuron averages corresponding to
the population expectation. Let \(M=\|W\|_{\mathrm{op}}\). Direct
differentiation of the full network gives

\[
B\le M_2^2+(M_1D_2)^2S+(D_1D_2M)^2S.
\tag{11}
\]

Indeed the head contribution is \(Q\le M_2^2\); the middle-weight
gradient has Frobenius norm at most \(M_1D_2\sqrt S\); and the
first-weight gradient has normalized Frobenius norm at most
\(D_1D_2M\sqrt S\). The coefficients \((1/2,s/2)\) in \(F\) have
absolute sum one, so these bounds apply to the two-example mode directly.

On a prefix for which (7) and (10) have been justified, the exact head and
middle-weight updates also give

\[
\begin{aligned}
\|w_k\|_\infty&\le M_2\frac{4y}{Q_0},\\
\|W_k\|_{\mathrm{op}}
&\le\|W_0\|_{\mathrm{op}}
 +M_1D_2\sqrt{\frac{2y^2}{Q_0}}\frac{4y}{Q_0}.
\end{aligned}
\tag{12}
\]

These are useful bounds in a bootstrap proof, but they cannot be invoked to
assume (1) without closing that bootstrap.

The remaining first-layer curvature term is especially concrete. At the
beginning of a step define

\[
b_a=W^\top\bigl(w\odot\phi_2'(z_a^{(2)})\bigr),
\qquad
u_a=g_Ax_a,
\]

where \(g_A\) is the first-weight component of the full mobility gradient
of \(F\). Along the straight parameter segment
\(\theta(t)=\theta+t\alpha g\), the directional second derivative
contains the average

\[
\mathbb E\!\left[
b_a(t)\,\phi_1''(z_a^{(1)}(t))\,u_a^2
\right].
\tag{13}
\]

The expectation in (13) is over first-layer neurons, and
\(b_a(t)=W(t)^\top[w(t)\odot\phi_2'(z_a^{(2)}(t))]\).
The sample-mode coefficients are applied when these contributions are summed.
The vector \(u_a\) is fixed at the beginning of the segment.

To see this term, differentiate
\(z_a^{(2)}(t)=W(t)\phi_1(A(t)x_a)\) twice along the fixed direction
\(g\). Its second derivative contains
\(W(t)[\phi_1''(z_a^{(1)}(t))\odot u_a^{\odot2}]\); pairing with
\(w(t)\odot\phi_2'(z_a^{(2)}(t))\) gives (13), up to the common
factor \(\alpha^2\) when differentiating with respect to \(t\).

A uniform \(L^3\) bound on the backpropagated fields \(b_a(t)\),
together with (12), controls (13) by Hölder's inequality. The same bound
controls \(u_a\), because

\[
u_a=\sum_{b=1}^2 c_b\langle x_a,x_b\rangle
 \phi_1'(z_b^{(1)})\odot b_b,
\qquad(c_1,c_2)=(1/2,s/2).
\]

Specifically,

\[
\left|\mathbb E[b_a(t)\phi_1''u_a^2]\right|
\le E_1\|b_a(t)\|_3\|u_a\|_3^2.
\]

The remaining second-derivative terms are controlled by the bounded
activation derivatives, \(S\), \(\|w\|_\infty\), and
\(\|W\|_{\mathrm{op}}\): the curvature of \(\phi_2\) is paired with
bounded \(w\), and the mixed middle/first-weight terms use normalized
\(L^2\) estimates. A uniform absolute directional Hessian bound obtained
this way converts to (2) on a bootstrap region with \(B\ge Q_0/2\).

Bounded smooth activations alone do not establish this \(L^3\) bound.
An operator bound for \(W\) controls normalized \(L^2\) backpropagation,
but it does not uniformly control normalized \(L^3\) of
\(W^\top v\) for dependent bounded vectors \(v\). A population
distribution or moment argument for the actual coupled trajectory is still
required. Square activations require additional higher-moment control because
their activations and derivatives are unbounded. Neither observation is a
proof that the dynamics fails.

Thus (1), with uniform constants on underfitting full-Euler prefixes, is the
minimal missing source estimate for this route. Establishing it would turn
the explicit discrete potential into the requested all-sufficiently-small-step
convergence theorem for the chosen activation and canonical population limit.
