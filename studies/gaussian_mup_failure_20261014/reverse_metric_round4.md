# Linear top layer: dense readout mobility creates mixed signs

Status: internally derived diagnostic obstruction. This does not settle the original Gaussian failure-probability target. The second activation is exactly linear and therefore violates the original requirement that both activations be nonlinear. No all-time transfer to a nonlinear second activation is claimed.

Scientific inputs were the supervisor's reverse-layer assignment and this route's existing exact-model derivations. No other study, external scientific source, numerical experiment, or Git operation was used.

## Exact diagnostic

Use \(x_a=e_a\in\mathbb R^3\), \(\phi_1(z)=3+\cos z\), \(\phi_2(z)=z\), and \(y=(1,1,5)^\top\). At width \(n\), define

\[
H=\phi_1(A)\in\mathbb R^{n\times3},\qquad
Z=WH,\qquad a=W^\top w\in\mathbb R^n,
\]

\[
f=\frac1nH^\top a,\qquad r=f-y,\qquad L=\frac13\|r\|^2.
\]

The mobilities of \(A,W,w\) are \(n,1,n\). Thus

\[
\dot W=-\frac{2}{3n}w(Hr)^\top,\qquad
\dot w=-\frac23WHr,\qquad
\dot A_{ja}=-\frac23a_jr_a\phi_1'(A_{ja}).
\]

In particular, setting \(s=\|w\|^2/n\),

\[
\dot a=-\frac23(W^\top W+sI_n)Hr. \tag{1}
\]

Differentiation gives the exact invariant

\[
WW^\top-\frac1nww^\top=W(0)W(0)^\top=:C_0. \tag{2}
\]

The prescribed Gaussian \(W(0)\) is invertible with probability one, since its determinant is a nonzero polynomial and the joint law has a density. Hence \(C_0\succ0\), and (2) keeps \(W(t)\) invertible at all times.

The dense metric in (1) is positive definite, but it does not preserve the coordinatewise positive cone. The following calculation quantifies this point under the exact unconditioned initialization.

## A positive fraction of effective readouts immediately become negative

Condition on any initial \(A\), and set

\[
v=H(0)y,\qquad B=W(0)^\top W(0).
\]

Since every feature lies in \([2,4]\),

\[
14\le v_i\le28\quad\text{for every }i.
\]

At \(w(0)=0\), equation (1) gives \(\dot a(0)=\frac23Bv\).

There is an exact distributional representation for this vector. Let \(u=v/\|v\|\), let \(q\) have distribution \(\chi_n^2/n\), and let \(\xi\sim N(0,I_n)\) be independent of \(q\). Conditional on \(v\),

\[
Bv\ \stackrel{d}{=}\ qv+\|v\|\sqrt{\frac qn}\,(I_n-uu^\top)\xi. \tag{3}
\]

To derive (3), decompose \(W(0)=g u^\top+W(0)(I_n-uu^\top)\), where \(g=W(0)u\sim N(0,I_n/n)\). The two terms are independent Gaussian matrices. Conditional on \(g\), the orthogonal part transposed and applied to \(g\) has covariance \(\|g\|^2(I_n-uu^\top)/n\), and \(\|g\|^2\) has the stated distribution of \(q\).

Write \(\sigma=\|v\|/\sqrt n\in[14,28]\). The normalized coordinates of (3) are

\[
\frac{(Bv)_i}{\sigma\sqrt q}
=\sqrt q\,\frac{v_i}{\sigma}+\xi_i-u_i(u^\top\xi).
\]

Uniformly over the conditioned \(A\), \(\max_i|u_i|\le2/\sqrt n\), while \(u^\top\xi\sim N(0,1)\). With probability tending to one, simultaneously \(q\in[0.9,1.1]\) and \(\max_i|u_i(u^\top\xi)|<1/2\). On that event every coordinate with \(\xi_i<-3\) satisfies \((Bv)_i<0\), since

\[
\sqrt{1.1}\,2+\frac12<3.
\]

Let \(p=\mathbb P(N(0,1)<-3)>0\). Independence of the coordinates of \(\xi\), or just their binomial variance, shows that at least \(pn/2\) coordinates satisfy \(\xi_i<-3\) with probability tending to one. All bounds were uniform in \(A\), so they also hold without conditioning. Therefore

\[
\mathbb P\!\left(\#\{i:\dot a_i(0)<0\}\ge pn/2\right)\longrightarrow1. \tag{4}
\]

For each such realized finite-width initialization, those effective readouts remain negative for a sufficiently short positive time by differentiability. No width-independent duration is asserted. Thus a proof based on an invariant all-positive effective-readout cone starting at initialization is impossible in this diagnostic. This is stronger sign mixing than in the corresponding direct shallow readout flow, whose initial derivative would be coordinatewise positive.

Equation (4) does not prohibit later changes of sign or subsequent convergence to an all-positive trap.

## The exact synchronized-extrema trajectory converges to a saddle for typical Gaussian top weights

There is an additional exact test of the proposed capture mechanism. Place every first-layer feature row at

\[
v_*=(2,2,4)^\top,
\]

using preactivations \((\pi,\pi,0)\) modulo \(2\pi\). This diagnostic hidden initialization is not Gaussian; it tests the center trajectory of the proposed trap while retaining Gaussian \(W(0)\) and exact \(w(0)=0\). Since \(\phi_1'\) vanishes at every such coordinate, the first layer remains fixed for the entire trajectory.

Let \(\mathbf1\in\mathbb R^n\) be the vector of ones, and set

\[
p_0=\frac1{\sqrt n}W(0)\mathbf1,\qquad
c=\|p_0\|^2=\frac1n\mathbf1^\top B\mathbf1>0.
\]

Define a scalar clock \(\tau\) by \(\tau(0)=0\) and

\[
\dot\tau=-\frac23v_*^\top r.
\]

The vectors \(p=W\mathbf1/\sqrt n\) and \(w/\sqrt n\) then satisfy

\[
\frac{dp}{d\tau}=\frac w{\sqrt n},\qquad
\frac d{d\tau}\frac w{\sqrt n}=p.
\]

Their solution and the resulting effective readout are

\[
\begin{aligned}
p&=\cosh\tau\,p_0, & w&=\sqrt n\sinh\tau\,p_0,\\
W&=W(0)+(\cosh\tau-1)p_0\mathbf1^\top/\sqrt n,\\
a&=\sinh\tau\,[B\mathbf1+(\cosh\tau-1)c\mathbf1],\\
\bar a&:=\frac1n\mathbf1^\top a=c\sinh\tau\cosh\tau.
\end{aligned} \tag{5}
\]

Since \(\|v_*\|^2=v_*^\top y=24\), the clock satisfies

\[
\dot\tau=16\bigl(1-c\sinh\tau\cosh\tau\bigr).
\]

It increases to the unique \(\tau_c>0\) satisfying \(c\sinh\tau_c\cosh\tau_c=1\). Consequently \(f\to v_*\), \(r\to(1,1,-1)^\top\), and \(L\to1\).

This exact positive-loss trajectory does not generically approach the positive-readout local minimum. Apply (3) to \(v=\mathbf1\). Then

\[
B\mathbf1=c\mathbf1+\sqrt c\,(\xi-\bar\xi\mathbf1),\qquad
\bar\xi=\frac1n\sum_i\xi_i,
\]

with \(c\sim\chi_n^2/n\) independent of \(\xi\). Equation (5) shows that the sign of the limiting \(a_i\) is the sign of

\[
\xi_i-\bar\xi+\sqrt c\cosh\tau_c.
\]

The last threshold satisfies

\[
c\cosh^2\tau_c=\frac{c+\sqrt{c^2+4}}2
\longrightarrow\frac{1+\sqrt5}{2}.
\]

Using the empirical Gaussian distribution and \(\bar\xi\to0\), the fraction of negative limiting effective readouts therefore converges in probability to

\[
\mathbb P\!\left(N(0,1)<-\sqrt{\frac{1+\sqrt5}{2}}\right)>0. \tag{6}
\]

This empirical-distribution step needs only the law of large numbers at two fixed thresholds surrounding the limiting threshold; continuity of the Gaussian distribution then lets those thresholds approach each other. In particular, the probability that every limiting effective readout is positive tends to zero.

The endpoint is a stationary point of the full model. If \(a_i<0\), vary only the first sample preactivation of neuron \(i\), keeping \(W,w\) fixed. At the endpoint its loss Hessian in that direction is

\[
\frac{\partial^2L}{\partial A_{i1}^2}
=\frac{2}{3n}a_i r_1\phi_1''(\pi)
=\frac{2}{3n}a_i<0.
\]

Thus the synchronized-extrema center trajectory approaches a strict saddle with probability tending to one over the Gaussian top weights. Each coordinate negative at the endpoint is negative throughout this trajectory for \(\tau>0\), because the common shift in (5) increases monotonically to its terminal value.

This calculation rules out using that center trajectory with typical Gaussian top weights as the attracting reference path. It does not determine where its generic perturbations go, nor the basin of any other positive-loss minimum.

## The readout metric gains a deterministic positive lower bound after descent

A separate consequence of (2) is that near-null singular values of \(W(0)\) need not make the effective readout dynamics slow after a definite loss decrease. Let \(K=\|C_0\|_{\mathrm{op}}\), and write \(\Delta(t)=L(0)-L(t)\). From (2),

\[
\frac{\|a\|^2}{n}
=\frac1n w^\top C_0w+s^2\le Ks+s^2.
\]

Since \(\|H\|_{\mathrm{op}}\le4\sqrt{3n}\) and \(\|y\|^2=27\),

\[
\|f\|\le4\sqrt3\,\frac{\|a\|}{\sqrt n},\qquad
\Delta=\frac{2y^\top f-\|f\|^2}{3}\le2\sqrt3\,\|f\|.
\]

Combining these gives

\[
s^2+Ks\ge\frac{\Delta^2}{576},\qquad
W^\top W+sI_n\succeq
\frac{\sqrt{K^2+\Delta^2/144}-K}{2}I_n. \tag{7}
\]

After any fixed positive loss decrease, this bound stays positive for all subsequent time by loss monotonicity. It is a deterministic conditional bound; a width-independent loss decrease is not proved here.

## Limits of the route

The exact conclusions are sign mixing at unconditioned initialization, instability of the synchronized-extrema center trajectory with Gaussian top weights, and the metric bound (7). They do not exclude global capture after the first-layer features have evolved and the effective readouts have changed signs.

Replacing the linear top activation by \(\psi(z)=z+\varepsilon\tanh z\) removes the exact effective shallow representation: the output acquires the additional term \(\varepsilon w^\top\tanh(WH)/n\). The invariant (2) also acquires a generally nonzero, sign-indefinite derivative. Even its diagonal entries contain

\[
\frac4{3n}\sum_a r_aw_i\bigl[\psi(Z_{ia})-Z_{ia}\psi'(Z_{ia})\bigr].
\]

No all-time bound for that accumulated defect has been derived. Finite-time perturbation of this diagnostic would not justify the original nonlinear, infinite-time probability claim.
