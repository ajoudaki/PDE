# Extensions and limits of the protected-feature argument

**Status and scope.** This scoped continuation read the complete
`STRUCTURAL_STRIP_FITTING.md` and `DELTA_W_BALANCE.md`, and the required
mathematical/process skills. No other scientific sources were retrieved.
The results below are author derivations, not independent promotion reviews.
They do not prove the universal multi-sample strip-holomorphic conjecture or
the ordinary tanh/tanh case.

There are three positive results: the bounded outer Euler defect may be
replaced by sublinear power growth; finite high-order critical points can
replace super-Gaussian inner tails; and the single-sample problem fits almost
surely at every width for every pair of nonconstant real strip-holomorphic
activations with bounded derivatives. The first two results can be combined.

## Model and conclusion levels

Fix linearly independent unit columns of \(X\in\mathbb R^{d\times m}\),
write \(G=X^\top X\succ0\), and fix \(y\in\mathbb R^m\). The model is

\[
 P=AX,\quad U=\phi_1(P),\quad Z=WU,\quad H=\phi_2(Z),\quad
 f=H^\top w/n,\quad r=f-y,\quad \mathcal L=\|r\|^2/m.
\]

Here \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\). Initialization has independent entries
\((A_0)_{ij}\sim N(0,1)\), \((W_0)_{ij}\sim N(0,1/n)\), with \(w_0=0\),
and the gradient-flow mobilities are \((n,1,n)\). The functions below are
real-valued on the real line. Training statements assume \(C^2\)
activations; the strip-holomorphic hypotheses used below imply this
regularity.

For \(Y=\|y\|>0\), use the residual clock

\[
 s(t)=\frac2m\int_0^t\|r(\tau)\|\,d\tau,\qquad
 R=\|r\|,\quad q=r/R,\quad b=\|w\|/\sqrt n,\quad
 M=\|W\|_{\mathrm{op}}.
\]

A prime denotes differentiation in \(s\). The clock is used before exact
fitting; the physical flow stops at a fit. The positive-semidefinite tangent
kernel \(K=nJ_AJ_A^\top+J_WJ_W^\top+nJ_wJ_w^\top\), where the \(J\)'s are
output Jacobians, satisfies

\[
 -R'=q^\top Kq
 =\|A'\|_F^2/n+\|W'\|_F^2+\|w'\|^2/n.
 \tag{1}
\]

Consequently

\[
 \int_0^S\bigl(\|A'\|_F^2/n+\|W'\|_F^2+\|w'\|^2/n\bigr)ds\le Y,
 \qquad b\le\sqrt{Ys},\quad M\le B_0+\sqrt{Ys}
 \tag{2}
\]

on the event \(\|W_0\|_{\mathrm{op}}\le B_0\). The physical-time energy
identity proves global existence for every finite width: on a finite interval
of length \(T\), total parameter travel in the constant mobility metric is
at most \(\sqrt{T\mathcal L(0)}\). Thus all coordinates stay bounded on every
finite interval, and the locally Lipschitz vector field extends.

The conclusions

\[
 \forall\varepsilon>0:\quad
 \mathbb P[\mathcal L_n(\infty)>\varepsilon]\longrightarrow0
 \tag{3}
\]

and

\[
 \mathbb P[\mathcal L_n(\infty)>0]\longrightarrow0
 \tag{4}
\]

are different. Equation (3) is convergence of the limiting loss to zero in
probability. Equation (4) requires exactly zero limiting loss on an event
whose probability tends to one. For example the deterministic sequence
\(\mathcal L_n(\infty)=1/n\) satisfies (3) and violates (4).

## Sublinear Euler defect gives a polynomial clock bound

Assume \(\phi_1\) is bounded and Lipschitz, and

\[
 0<\mu\le\phi_2'(u)\le L_2,\qquad
 |\phi_2(u)-u\phi_2'(u)|\le C_E(1+|u|^\alpha),
 \qquad 0\le\alpha<1.
 \tag{5}
\]

All activation and data constants are fixed independently of width. Suppose
on a clock interval that

\[
 Q=U^\top U/n\succeq\kappa I_m,\qquad 0<\kappa\le1.
 \tag{6}
\]

The same middle-weight kernel calculation as in the assigned sources gives

\[
 K\succeq\kappa\mu^2b^2I_m,\qquad
 \int_0^S b^2ds\le Y/(\kappa\mu^2).
 \tag{7}
\]

Let \(E(u)=\phi_2(u)-u\phi_2'(u)\) and \(D=\phi_2'(Z)\), entrywise. The
exact increment identity remains

\[
 \left(\|W-W_0\|_F^2-b^2\right)'
 =\frac2n\sum_aq_aw^\top
 \bigl[E(Z_{:,a})+D_{:,a}\odot W_0U_{:,a}\bigr].
 \tag{8}
\]

Bounded \(U\) gives \(\|Z_{:,a}\|/\sqrt n\le C M\). Concavity of
\(x\mapsto x^\alpha\), applied to the average of \(|Z_{ia}|^2\), gives

\[
 \|E(Z_{:,a})\|/\sqrt n\le C(1+M^\alpha).
\]

Hence (8), (2), (7), and Cauchy--Schwarz imply

\[
 \begin{aligned}
 M(s)^2
 &\le C+2b(s)^2+C\int_0^s b(u)(1+M(u)^\alpha)\,du\\
 &\le C+2b(s)^2+C\kappa^{-1/2}(1+s)^{(1+\alpha)/2}.
 \end{aligned}
 \tag{9}
\]

The last line uses
\(\int_0^s(1+M^\alpha)^2du\le C(1+s)^{1+\alpha}\), which follows directly
from the unconditional estimate (2). Constants denoted by \(C\) may change
but depend only on the fixed activation, data, labels and initialization
bounds, never on \(\kappa,n,s\).

Assume the fixed initial decrease supplied in the assigned sources:

\[
 R(s_0)\le Y-\eta,\qquad s_0,\eta>0,
 \tag{10}
\]

with \(s_0,\eta\) independent of \(\kappa\). If the clock ends before \(s_0\),
it is already finite. Otherwise \(\|f(s)\|\ge\eta\) for \(s\ge s_0\), and
the at-most-linear growth of the outer activation gives

\[
 \eta^2\le C b^2(1+M^2).
\]

Using (9), and separating \(b^2\le1\) from \(b^2\ge1\), yields

\[
 b(s)^2\ge c\kappa^{1/2}(1+s)^{-(1+\alpha)/2},\qquad s\ge s_0.
 \tag{11}
\]

Integration over \([S/2,S]\), for \(S\ge\max\{1,2s_0\}\), and (7) imply

\[
 S\le C\kappa^{-\nu},\qquad \nu=\frac3{1-\alpha}.
 \tag{12}
\]

There is also the protection estimate

\[
 \int_0^S Mb\,ds\le C\kappa^{-\nu}
 \qquad\text{whenever (6) holds and }S\le C_1\kappa^{-\nu},
 \tag{13}
\]

where the constant may depend on the fixed \(C_1\). Indeed, from (7) and (9),

\[
 \left(\int_0^S Mb\,ds\right)^2
 \le C\kappa^{-1}
 \left[S+\kappa^{-1}+\kappa^{-1/2}S(1+S)^{(1+\alpha)/2}\right].
\]

At \(S\le C_1\kappa^{-\nu}\), the largest inverse-\(\kappa\) exponent after
taking the square root is

\[
 \frac34+\frac{\nu(3+\alpha)}4=\nu.
\]

Thus the bounded Euler defect is not necessary for this proof. Sublinear
power growth suffices. The original super-Gaussian tail condition still
closes the saturation-box argument for every fixed finite exponent \(\nu\).
This extension alone does not include an outer tanh, whose derivative has
no positive global lower bound.

## Finite critical points replace fast inner tails

Here is a different sufficient condition on the first activation. Assume it
is bounded, Lipschitz and \(C^2\), and there are finite distinct real points
\(a_-,a_+\), with distinct values
\(\ell_-=\phi_1(a_-)\), \(\ell_+=\phi_1(a_+)\), such that for sufficiently
small fixed \(h_0>0\),

\[
 |\phi_1'(u)|\le C|u-a_-|^k\quad(|u-a_-|\le h_0),\qquad
 |\phi_1'(u)|\le C|u-a_+|^k\quad(|u-a_+|\le h_0).
 \tag{14}
\]

Suppose (5) holds and

\[
 k>1+m\left(\nu+\tfrac12\right),\qquad \nu=\frac3{1-\alpha}.
 \tag{15}
\]

**Theorem under finite critical-point flatness.** There are deterministic
\(C,c,\gamma,T_*>0\), independent of \(n,t\), such that with probability at
least \(1-Ce^{-cn}\), the canonical gradient flow satisfies

\[
 \mathcal L_n(t)\le\mathcal L_n(0)e^{-\gamma t}\quad(t\ge0),
 \qquad
 \int_0^\infty
 \left(\frac{\|\dot A\|_F^2}n+\|\dot W\|_F^2+
                  \frac{\|\dot w\|^2}n\right)^{1/2}dt\le T_*.
 \tag{16}
\]

In particular the parameters converge to a finite exactly fitting limit on
that event. Labels are arbitrary fixed vectors. No claim is made uniformly
over input condition numbers, label magnitudes or the flatness order.

**Proof.** The initialization and burn-in estimates of the assigned proof
use bounded nonconstant \(\phi_1\), bounded outer derivative, the outer
slope floor, and a bound on \(\|W_0\|_{\mathrm{op}}\). They therefore apply
unchanged, and provide (10) with exponentially high probability.

First decrease the fixed \(h_0\), if necessary, so that
\(h_0\le\min\{1,|a_+-a_-|/4\}\). For \(0<h<h_0\), take \(m+1\)
disjoint boxes of side length \(h\): their centers are the all-\(a_-\)
vector and each vector having one \(a_+\) coordinate and the rest \(a_-\).
The rows of \(P_0=A_0X\) are independent \(N(0,G)\) random vectors.
Their coordinates may be correlated. Set

\[
 B_*=\max\{|a_-|,|a_+|\}+h_0,\qquad
 c_0=\min\left\{\frac1{2(m+1)},
 (2\pi)^{-m/2}(\det G)^{-1/2}
 \exp\left[-\frac{mB_*^2}{2\lambda_{\min}(G)}\right]\right\}>0.
\]

Every point in any box has squared norm at most \(mB_*^2\), so its
\(N(0,G)\) density is at least \(c_0\). Thus every box has probability at
least \(p_h=c_0h^m\), with \(c_0\) independent of \(h\). Applying a binomial
lower-tail bound to the independent rows and then a union bound over
boxes proves that, except with probability \((m+1)e^{-np_h/8}\), every
box contains at least \(np_h/2\) initial rows. Independence of coordinates
or independence between the box counts is unnecessary.

Track these rows until their first Euclidean displacement \(h/2\) from their
initial preactivation. Every still tracked coordinate remains within \(h\)
of its corresponding center, so (14) gives derivative bound \(Ch^k\).
The exact first-layer equation is

\[
 P'=-\left[W^\top\operatorname{diag}(w)D\operatorname{diag}(q)
                 \odot\phi_1'(P)\right]G.
\]

Consequently the vector of stopped displacements satisfies

\[
 \left(\frac1n\sum_j
       \|P_j(s\wedge\tau_j)-P_j(0)\|^2\right)^{1/2}
 \le C h^k\int_0^s Mb\,du,
 \tag{17}
\]

where \(\tau_j\) is the first displacement-\(h/2\) time of the monitored
row. Stopping different rows at different times is valid because at each
instant only a subset of the rows contributes to the same Frobenius bound.

Here are continuous weights that make the bootstrap precise. Set

\[
 V(s)=\frac4{nh^2}\sum_j
             \|P_j(s\wedge\tau_j)-P_j(0)\|^2,\qquad
 \chi_j(s)=1-\frac4{h^2}
             \|P_j(s\wedge\tau_j)-P_j(0)\|^2.
\]

Every \(\chi_j\) lies in \([0,1]\); after the row exits, it is zero. If
\(V(s)\le p_h/4\), each box has total weight at least \(np_h/4\), because
the total weight lost across all boxes is \(nV(s)\). These are continuous
weights, so the argument does not require integer rounding of \(np_h/4\).
The weights can increase when a row moves back toward its initial value
before exit; only their continuity and current total are used.

The limiting feature vectors are

\[
 v^0=\ell_-\mathbf1,\qquad
 v^a=v^0+(\ell_+-\ell_-)e_a\quad(1\le a\le m).
\]

Writing \(\Delta=|\ell_+-\ell_-|>0\), their squared scalar products obey

\[
 \sum_{a=0}^m(v^\top v^a)^2\ge\frac{\Delta^2}{m+1}\|v\|^2.
\]

For an explicit perturbation estimate, let \(C_\phi\) be a fixed constant
valid in both bounds in (14). Integration from a center gives

\[
 |\phi_1(u)-\phi_1(a_\pm)|
 \le \frac{C_\phi}{k+1}|u-a_\pm|^{k+1}.
\]

Consequently every positive-weight feature vector \(U_{j,:}^\top\)
differs from its corresponding \(v^a\) by at most
\(e_h=\sqrt m\,C_\phi h^{k+1}/(k+1)\) in Euclidean norm. If
\(e_h\le\Delta/[2(m+1)]\), then
\((x+e)^2\ge x^2/2-e^2\) gives, after taking the normalized weighted
average in each box,

\[
 \sum_{a=0}^m
 \frac{\sum_{j\in\mathcal I_a}\chi_j(U_{j,:}v)^2}
      {\sum_{j\in\mathcal I_a}\chi_j}
 \ge \left[\frac{\Delta^2}{2(m+1)}-(m+1)e_h^2\right]\|v\|^2
 \ge\frac{\Delta^2}{4(m+1)}\|v\|^2.
\]

Here \(\mathcal I_a\) is the set of row indices initially in box \(a\);
each denominator is at least \(np_h/4>0\).
The unweighted Gram dominates the sum of these weighted contributions,
since \(0\le\chi_j\le1\) and each exited row has weight zero. Multiplying
the last display by the minimum box weight divided by \(n\), which is at
least \(p_h/4\), yields

\[
 Q(s)\succeq\kappa_h I_m,\qquad
 \kappa_h=c_1p_h,\qquad c_1=\frac{\Delta^2}{16(m+1)},
 \tag{18}
\]

whenever \(V(s)\le p_h/4\). All constants here are positive and independent
of \(h,n,s\); decrease \(h\) so \(\kappa_h\le1\).

Fix \(S_h=2C_*\kappa_h^{-\nu}\), with \(C_*\) the clock-bound constant in
(12). Before the first available clock time with \(V=p_h/4\), the Gram
bound (18) and (13) apply. Equation (17) then gives

\[
 V(s)\le C h^{2k-2}\kappa_h^{-2\nu}
       =C' h^{2k-2-2m\nu}\quad(s\le S_h).
 \tag{19}
\]

By (15), this is strictly less than \(p_h/8\) for one sufficiently small
fixed \(h>0\). Continuity excludes a first time at \(V=p_h/4\). Thus (18)
holds at every available clock time through \(S_h\). But (12) then excludes
a clock as long as \(S_h\). Its total length is finite and strictly below
\(S_h\).

Finite clock implies \(R(t)\to0\), since a positive limiting residual
would give infinite clock. Equations (7), (11) and the burn-in kernel bound
give a fixed positive lower bound on \(K\) over the entire trajectory.
This proves exponential loss decay. Equation (1), Cauchy--Schwarz, and the
finite clock give finite metric length, hence finite convergent parameters.
The probabilities of the fixed initialization and box-count events give
\(1-Ce^{-cn}\). This completes the proof.

**Bootstrap audit.** All constants used before selecting \(h\), including
\(c_0,c_1,C_\phi,s_0,\eta,C_*\), and the constant in (13) with
\(C_1=2C_*\), are independent of \(h\). They may depend on the fixed
activation, the two critical points, \(m,G,y\), and the fixed initialization
bounds. The exponent condition is exactly

\[
 \frac{h^{2k-2}\kappa_h^{-2\nu}}{p_h}
 =c_1^{-2\nu}c_0^{-(2\nu+1)}
       h^{\,2k-2-m(2\nu+1)}
 \longrightarrow0.
\]

Therefore choosing one sufficiently small deterministic \(h\) is legitimate.
The eventual exponential probability constant may depend on this selected
\(h\), through \(p_h\), as the theorem allows. The argument handles
correlated inputs through the strictly positive Gaussian density and
\(\|G\|_{\mathrm{op}}\) in (17); neither rank nor exit counting assumes
independent coordinates. Gram positivity is established only up to the
first possible threshold crossing, where the continuous weights still give
(18). The conditional estimate (13) then rules out that crossing. This
order prevents an assumption of the all-time Gram conclusion.

### Concrete strip-holomorphic examples outside the old tail class

For an integer \(j\ge1\), set

\[
 \phi_1(z)=\int_0^z(u^2-1)^{2j}e^{-u^2}\,du.
 \tag{20}
\]

Its real derivative is nonnegative, bounded and integrable, so \(\phi_1\)
is bounded and strictly increasing on the real line. Its derivative has
zeros of order \(k=2j\) at \(a_-=-1\) and \(a_+=1\); the two activation
values are distinct because the derivative is positive on the interval
except at its endpoints. The function is entire, and on every fixed
horizontal strip its derivative is bounded: a fixed polynomial in \(z\)
multiplies \(e^{-z^2}\), whose absolute value is \(e^{-x^2+v^2}\) for
\(z=x+iv\). Its real derivative has only Gaussian tail decay,

\[
 \frac{\log(1/\sup_{|u|\ge R}|\phi_1'(u)|)}{R^2}\longrightarrow1.
\]

Thus (20) does not satisfy the old super-Gaussian tail hypothesis. It does
satisfy the new theorem when \(2j>1+m(\nu+1/2)\). In particular, with the
bounded-defect outer activation \(z+\tfrac12\tanh z\), it suffices that
\(2j>1+7m/2\). For a given finite order this covers only the indicated range
of sample counts; it is not a theorem for a fixed activation at every \(m\).

To exhibit an unbounded sublinear Euler defect too, fix \(0<\alpha<1\) and

\[
 \phi_2(z)=z+\varepsilon(1+z^2)^{\alpha/2},\qquad
 0<\varepsilon\alpha\le\tfrac12.
 \tag{21}
\]

Use the analytic branch defined by the principal logarithm on
\(|\operatorname{Im}z|<\rho<1\). There
\(\operatorname{Re}(1+z^2)=1+x^2-v^2>0\), so the branch is holomorphic.
Its derivative is bounded on every such strip, and on the real line

\[
 \tfrac12\le\phi_2'(u)\le\tfrac32,
 \qquad
 E(u)=\varepsilon(1+u^2)^{\alpha/2-1}
                  [1+(1-\alpha)u^2].
\]

The bound on the derivative follows from
\(|u|(1+u^2)^{\alpha/2-1}\le1\). Here \(E(u)\) is unbounded and grows as
\(\varepsilon(1-\alpha)|u|^\alpha\), so it satisfies (5) and violates the
old bounded-defect condition. Both functions in (20)--(21) are nonlinear
and have bounded derivatives on a common nonzero strip. This is a genuine
combined extension, with the substantive flatness and slope-floor
restrictions explicitly retained.

## What can be proved without an outer slope floor

The initial readout Gram does not need a global derivative lower bound.
For any continuous nonconstant \(\phi_1,\phi_2\), bounded \(\phi_1\), and
globally Lipschitz \(\phi_2\), the same exponentially high probability initial
Gram bound holds. Indeed the population inner Gram is positive definite
by Gaussian full support and coordinate variation. On a fixed compact set
of positive-definite covariance matrices \(Q\),

\[
 Q\longmapsto\mathbb E_{g\sim N(0,Q)}
                    [\phi_2(g)\phi_2(g)^\top]
\]

is continuous and everywhere positive definite by the same argument.
Its least eigenvalue therefore has a positive minimum on that compact set.
The set can be chosen to contain the empirical inner Gram with
exponentially high probability. Uniform fourth moments, truncation, and
bounded-variable concentration then give the initial readout Gram bound.
Thus the missing slope floor is an all-time training issue, not an initial
rank issue.

There is also a complete result for \(m=1\) which does not use feature
protection or any derivative sign condition.

**Single-sample theorem.** Suppose \(\phi_1,\phi_2\) are nonconstant,
real-valued on the real line, holomorphic on a common strip, and have bounded
derivatives there. For one unit input and any fixed scalar label, canonical
zero-readout gradient flow at every finite width \(n\ge1\) fits almost surely.
Its parameters have finite total travel and converge to finite limits.

**Proof.** A zero label is stationary and fits. For \(y\ne0\), the scalar
output obeys

\[
 \dot f=-2K(f-y),\qquad K\ge0.
\]

Starting at \(f(0)=0\), it remains between zero and \(y\), moves monotonically
toward \(y\), and cannot cross \(y\). Before fitting, therefore,
\(q=-\operatorname{sign}(y)\). Since \(w'=-qH\),

\[
 (b^2)'=-2qf=2|f|,\qquad b(s)^2\le2Ys.
 \tag{22}
\]

At initialization \(H_0\ne0\) almost surely. To see this, a nonconstant
real analytic function has a discrete real zero set. The Gaussian first
preactivations therefore give \(U_0\ne0\) almost surely. Conditional on this,
each row of \(W_0U_0\) is a nondegenerate scalar Gaussian; applying the same
zero-set observation to \(\phi_2\) gives \(H_0\ne0\). Thus \(K(0)>0\), and
there is a strictly positive output magnitude \(\eta\) after some positive
clock \(s_0\), unless the total clock is already finite.

For all later available \(s\), readout Cauchy--Schwarz gives

\[
 -R'=K\ge\frac{\|H\|^2}{n}
       \ge\frac{f^2}{b^2}
       \ge\frac{\eta^2}{2Ys}.
 \tag{23}
\]

An infinite residual clock contradicts \(R\ge0\), because the last lower
bound has divergent integral. Hence the clock is finite, \(R(t)\to0\), and
(1) gives finite total parameter length and convergence. This proof applies
in particular to tanh/tanh, and even to activations with real critical points
or nonmonotonicity. Its key identity (22) does not have the required sign
for a general vector residual, so it does not resolve \(m\ge2\).

## Why the remaining proposals do not yet prove tanh/tanh

For inner tanh, derivative size on tails is \(\delta(R)\asymp e^{-2R}\),
while Gaussian pattern probability has scale \(p_R=e^{-\Theta(R^2)}\).
Even the improved bound (13) with bounded Euler defect needs, in the
unit-margin tail proof, \(\delta(R)\lesssim p_R^{7/2}\). Taking \(R\to\infty\)
cannot enforce that condition. Allowing a margin of polynomial size in \(R\)
changes only polynomial factors and does not reverse this mismatch.

Moving the protected boxes farther out as time grows does not fix this
specific estimate: the normalized displacement bound includes
\(\delta(R)p_R^{-1/2}\), whose logarithm tends to positive infinity for
tanh. Even if a stronger individual-row estimate removed that factor, a
radius of order \(\log s\) would only give the Gaussian feature-mass lower
bound \(e^{-c(\log s)^2}\). Such a lower bound is integrable at infinity in
the residual clock, and alone does not force the residual to zero. This is
a limitation of these bounds, not a proof against adaptive feature methods.

For outer tanh, a bounded first-layer Gram gives only

\[
 K_W\succeq\kappa\operatorname{diag}\left(
       \frac1n\sum_iw_i^2\operatorname{sech}^4(Z_{ia})
                                  \right)_{a=1}^m.
 \tag{24}
\]

There is no positive constant multiple of \(\kappa b^2 I_m\) here without
control of the locations carrying the readout mass. An unweighted second
moment bound on \(Z\) does not control the \(w_i^2\)-weighted mass at saturated
coordinates. The boundedness of tanh does give a lower bound on \(b\) after
the initial output decrease, but it does not turn that bound into a lower
bound on (24). The tanh Euler defect is bounded; its absent slope floor is
the distinct obstruction at this step.

An integrated-kernel proof would suffice: exactly,

\[
 \mathcal L(t)=\mathcal L(0)
 \exp\left[-\frac4m\int_0^t q(\tau)^\top K(\tau)q(\tau)\,d\tau\right].
 \tag{25}
\]

Thus divergence of the physical-time integral proves fitting. Positivity of
the kernel at every finite time does not imply divergence. In residual
clock, fitting requires accumulated dissipation equal to \(Y\); a finite
lower bound on the integral can leave a positive remainder.

Stopping at any prescribed positive loss does not remove these missing
estimates. If for every \(\varepsilon>0\) one could prove a finite
deterministic time \(T_\varepsilon\) with
\(\mathbb P[\mathcal L_n(T_\varepsilon)>\varepsilon]\to0\), monotonicity would
indeed imply (3). Such times have not been proved here for general
multi-sample tanh/tanh. Moreover, even proving them separately would not
imply (4): the exceptional events and width thresholds may depend on
\(\varepsilon\), and no single common success event has been supplied.

## Current claim state

| Claim | Status |
|---|---|
| Polynomial clock under a persistent Gram and sublinear power Euler defect | Proved here under (5)--(6) |
| Exponential high-probability fitting using two sufficiently flat finite critical points | Proved here under (5), (14)--(15) |
| Bounded-monotone inner examples with Gaussian rather than super-Gaussian tails | Supplied by (20), for the stated sample-count/flatness relation |
| All fixed-width single-sample nonconstant strip-holomorphic activation pairs | Almost-sure fitting proved here |
| Ordinary tanh/tanh with arbitrary fixed \(m\ge2\) independent inputs | Open here |
| Universal multi-sample bounded-strip activation theorem | Open here |

The decisive unresolved step for a multi-sample tanh extension is a
trajectory-dependent, integrated nondegeneracy estimate that can account
for both moving inner features and the readout-weighted outer saturation.
Neither the initial feature Gram nor the two new sufficient subclasses
supplies that estimate.
