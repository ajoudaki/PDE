# Positive outer activations: cone and collapse audit

This is a fresh prompt-only attempt. No book, code, other study, or peer research artifact was read. The results below are exact route-specific obstructions. They do **not** establish a width-uniform positive probability of failed training, or a general convergence theorem.

The strongest result is that even deterministic alignment of every initial readout gradient does not imply preservation of positive readouts. This fails for both a positive periodic outer activation and a positive monotone sigmoid, under the full stated gradient flow. A separate calculation shows why ordinary finite common-feature collapse is usually a saddle when the three inputs are linearly independent. Simultaneous rank collapse or collapse at infinity remains unresolved.

## Setup and exact flow

Let (X=[x_1,x_2,x_3]\in\mathbb R^{d\times3}) have linearly independent unit columns, and let (y\in\mathbb R^3\setminus\{0\}). At width (n\ge3), the parameters are (A\in\mathbb R^{n\times d}), (W\in\mathbb R^{n\times n}), and (w\in\mathbb R^n). Define

\[
V=AX,\qquad U=\phi_1(V),\qquad Z=WU,\qquad
H=\phi_2(Z),\qquad f=H^\top w/n,\qquad r=f-y,
\qquad L=\|r\|^2/3.
\]

Activations and derivatives act entrywise. Put (D_1=\phi_1'(V)), (D_2=\phi_2'(Z)), and (S=(wr^\top)\odot D_2). The mobilities ((n,1,n)) give

\[
\dot w=-\frac23Hr,\qquad
\dot W=-\frac{2}{3n}SU^\top,\qquad
\dot A=-\frac23\bigl[(W^\top S)\odot D_1\bigr]X^\top.
\tag{1}
\]

In particular,

\[
\frac{dL}{dt}
=-\frac{\|\dot A\|_F^2}{n}-\|\dot W\|_F^2
-\frac{\|\dot w\|^2}{n}.
\tag{2}
\]

Equation (2) proves global existence at every fixed finite width without assuming bounded parameters for infinite time. On a finite interval of length (T), Cauchy–Schwarz bounds the displacements of (A,W,w) by (sqrt{nTL(0)},\sqrt{TL(0)},\sqrt{nTL(0)}), respectively. If a maximal solution had a finite endpoint, the same estimate on shrinking terminal intervals would give a finite parameter limit. The smooth vector field in (1) would then extend the solution.

For completeness, (Q_2(0)=H(0)^\top H(0)/n) is positive definite almost surely under the stated Gaussian law whenever both real analytic activations are nonconstant. Indeed, each row of (AX) has a nonsingular Gaussian density. A nonconstant real analytic scalar function has isolated derivative zeros, and its coordinatewise application preserves absolute continuity by partitioning the real line into intervals on which it is a diffeomorphism. Thus the first three rows of (U) form a nonsingular matrix almost surely. Conditional on (U) having rank three, each row of (WU) is a nonsingular Gaussian vector, so the same argument applies to (H).

## Initial alignment does not give an invariant cone

Suppose (0<a\le\phi_2(s)\le b<\infty) for real (s). For (y=(M,-1,-1)) with (aM>2b), equation (1) gives

\[
\dot w_i(0)=\frac23\sum_{a=1}^3H_{ia}(0)y_a
\ge\frac23(aM-2b)>0
\tag{3}
\]

for every initialization. This is stronger than a high-probability statement.

At a later state with (w_i=0) and all other readouts nonnegative, however,

\[
\dot w_i
=\frac23 h_i^\top\left(y-\frac1n\sum_{j\ne i}w_jh_j\right),
\qquad h_i=H_{i,:}^\top.
\tag{4}
\]

The right side need not be nonnegative. Because all feature entries are positive, sufficiently large positive (w_j) make it negative. Thus the full nonnegative orthant is not invariant merely because the activation is positive. A trajectory-specific invariant subset would need a further argument.

The following examples show that this is not only a boundary-state objection: readouts can cross zero starting from (w(0)=0), despite (3).

### Exact periodic example at every finite width

Fix (b>1), and take

\[
\phi_1(s)=2+\sin s,\qquad \phi_2(s)=b+\sin s,
\qquad y=(M,-1,-1),\qquad
M>\frac{2(b+1)}{b-1}.
\tag{5}
\]

Both activations are fixed, nonlinear, entire, and have bounded first derivatives on each fixed horizontal strip. Choose (U_0\in\mathbb R^{n\times3}) of rank three with entries in ((1,3)). Such a matrix can be produced by repeating the three rows of (2\mathbf1\mathbf1^\top+\varepsilon I_3), for (0<\varepsilon<1), with every row type present. Choose (V_0) entrywise so that (2+\sin V_0=U_0), and set

\[
A_0=V_0(X^\top X)^{-1}X^\top.
\]

Choose the rows of (Z_0) from

\[
(\pi/2,-\pi/2,-\pi/2),\quad
(-\pi/2,\pi/2,-\pi/2),\quad
(-\pi/2,-\pi/2,\pi/2),
\]

with every row type present. Since (U_0) has full column rank, choose (W_0=Z_0U_0^+), where (U_0^+=(U_0^\top U_0)^{-1}U_0^\top). Then (W_0U_0=Z_0).

Every entry of (D_2(0)) is zero. Equations (1) therefore keep (A,W,U,Z,H) fixed for all time. The three distinct feature rows are

\[
(b+1,b-1,b-1),\quad
(b-1,b+1,b-1),\quad
(b-1,b-1,b+1).
\]

They form the invertible matrix ((b-1)\mathbf1\mathbf1^\top+2I_3), so (H) has rank three and (Q_2\succ0). The predictions obey the exact linear equation

\[
\dot f=\frac23Q_2(y-f),\qquad
f(t)=\bigl(I-e^{-2Q_2t/3}\bigr)y\longrightarrow y.
\tag{6}
\]

Every initial readout derivative is strictly positive by (3). But eventually (f_2(t)<0), and a positive feature matrix cannot produce a negative prediction from nonnegative readouts. Hence at least one readout becomes strictly negative at a finite time.

The labels are realizable even with these fixed features. This is a successful-training example that invalidates the proposed sign-invariance inference; it is not a failed-training example.

### The same phenomenon for a positive sigmoid

Keep (phi_1(s)=2+\sin s), and now fix

\[
\phi_2(s)=b+\tanh s,
\qquad b>1,
\]

with the same labels and (U_0). Both activations have bounded first derivatives on any common strip (|\operatorname{Im}z|<\delta<\pi/2). Let (C\in\{-1,1\}^{n\times3}) have the same three corner sign patterns as above, set (Z_0=RC), and set (W_0=RCU_0^+).

Fix a finite time (T) for which the frozen corner solution (6) has (f_2(T)<-1/2). For this fixed (n,T), the actual sigmoid trajectory converges uniformly on ([0,T]), as (R\to\infty), to that frozen feature/readout trajectory in its (H,w,f) coordinates.

Here is a direct bootstrap justification. The loss bound gives (|r(t)|\le\|y\|); the outer activation bound gives (|w(t)|\le C_T). Also (U) and (D_1) are bounded globally because (phi_1=2+\sin). While every preactivation keeps its initial sign and satisfies (|Z_{ia}|\ge R/2),

\[
|D_{2,ia}|=\operatorname{sech}^2 Z_{ia}\le4e^{-R}.
\]

Equation (1), together with (W_0=O(R)), then gives on ([0,T])

\[
\dot W=O(e^{-R}),\qquad
\dot A=O(Re^{-R}),\qquad
\dot Z=\dot WU+W\dot U=O(R^2e^{-R}).
\]

All constants here may depend on (n,T,X,U_0,b,y), but not on (R). For large (R), the integrated last bound is less than (R/2), closing the bootstrap. Consequently (H) stays uniformly (O(e^{-R})) from the corner matrix. The linear readout equation with this time-dependent (H), or its elementary Grönwall estimate, then makes (w) and (f) converge uniformly to their frozen counterparts. Thus (f_2(T)<0) for sufficiently large (R), forcing a negative readout by time (T), although all initial readout derivatives are positive.

For every fixed (n\ge3), both constructions persist on an open neighborhood of ((A_0,W_0)), because the sign crossing is strict and finite-time solutions depend continuously on initial parameters. The Gaussian initialization has positive density everywhere, so these neighborhoods have positive Gaussian probability. **There is no width-uniform lower bound on those probabilities in this argument.**

## Finite common-feature collapse is usually a saddle

Write (ar y=(y_1+y_2+y_3)/3). Suppose the labels are not constant, so the residual (r=\bar y\mathbf1-y) has at least one positive and one negative component.

First consider a common first-layer critical point: (V_{ja}=c) for all (j,a), with (phi_1'(c)=0) and (phi_1''(c)\ne0). Then every column of (U), and hence of (Z,H), is the same. Write (z\in\mathbb R^n) for the common column of (Z), and suppose the readout predicts (ar y\mathbf1). All parameter gradients vanish: the readout and (W) gradients contain (sum_a r_a=0), and the (A) gradient contains (phi_1'(c)=0).

Define

\[
c_j=\left[W^\top\bigl(w\odot\phi_2'(z)\bigr)\right]_j.
\]

For a perturbation (Delta A) whose (j)-th row is (Delta a_j^\top), the first variation of (f) is zero, and the second variation of the loss is

\[
\left.\frac{d^2}{d\varepsilon^2}
L(A+\varepsilon\Delta A,W,w)\right|_{\varepsilon=0}
=\frac{2\phi_1''(c)}{3n}
\sum_j c_j\sum_a r_a(\Delta a_j^\top x_a)^2.
\tag{7}
\]

Because (X) has full column rank, the three values (Delta a_j^\top x_a) can be prescribed independently. If any (c_j\ne0), choosing a perturbation supported on a sample with the appropriate residual sign makes (7) negative. Choosing the opposite sign makes it positive. Thus this stationary point is a strict saddle. For the bounded bump (phi_1(s)=e^{-s^2}), the finite collapse at (c=0) falls directly under this calculation. The case (c_j=0) for all (j) is more degenerate and is not settled by (7).

Second, consider (W=0), (phi_2'(0)=0), and (phi_2''(0)\ne0), again with constant prediction (ar y\mathbf1). This is stationary. For a (W)-perturbation,

\[
\left.\frac{d^2}{d\varepsilon^2}
L(A,\varepsilon\Delta W,w)\right|_{\varepsilon=0}
=\frac{2\phi_2''(0)}{3n}
\sum_i w_i\sum_a r_a(\Delta W_{i,:}U_{:,a})^2.
\tag{8}
\]

If (U) has rank three and some (w_i\ne0), its three sample responses can again be prescribed independently, so (8) takes both signs. Thus collapsing (W) to zero does not by itself provide a finite stable bad state. Simultaneous loss of feature rank is a substantive additional requirement.

These are Hessian statements, not a proof that every Gaussian initialization avoids every such saddle. They also do not apply to (U\to0) through (|AX|\to\infty).

## What a monotone sigmoid does rule out

Suppose (phi_2'(s)\ne0) for every finite real (s). At a stationary point with (operatorname{rank}U=3), the (W) equation gives (SU^\top=0), hence (S=0). If (r\ne0), at least one residual coordinate is nonzero, so every (w_i=0). Consequently (f=0) and (L=\|y\|^2/3=L(0)).

But with (Q_2(0)\succ0), (y\ne0), and (w(0)=0),

\[
\dot w(0)=\tfrac23H(0)y\ne0,
\]

so the loss decreases strictly immediately and can never return to (L(0)). Therefore a trajectory from the stated initialization cannot converge to a nonfitting finite stationary point whose first-layer feature matrix retains rank three.

This leaves two concrete possibilities: feature rank can degenerate in a finite limiting state, or parameters can escape to infinity. Initial positive definiteness of (Q_2) excludes neither possibility.

## Remaining obstruction

A uniform bad-training probability has not been proved. The proposed positive-readout argument needs an invariant set that survives the full feature adaptation and the entire Gaussian support. Initial alignment, positivity of the activation, and saturation alone do not supply it.

For sigmoid tails, neurons initially far into the wrong tail can need arbitrarily long to reorient. For periodic extrema, the corresponding delay is unbounded as an initial preactivation approaches a wrong stationary phase. A fixed buffer in (w_i) does not by itself control these delays. Discarding every such neuron is incompatible with a width-uniform all-neuron event: any fixed exceptional region of positive per-neuron probability is populated at large width. This observation is a warning about the proof obligation, not a theorem that the actual coupled network must escape every proposed trap.

The first-layer-collapse alternative could in principle affect those neurons collectively. Equations (7)–(8) eliminate the simplest finite, nondegenerate common-collapse candidates. A proof for collapse at infinity would still have to establish its basin under unconditioned Gaussian initialization, control simultaneous degeneration of (U,W,w), and prove a positive limiting loss at each finite width. None of those three steps is supplied here.
