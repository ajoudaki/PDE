# Finite-step overshoot and return analysis

Status: exact one-step algebra and exact obstructions to an output-only escape argument. No no-return theorem or counterexample from the prescribed Gaussian initialization is proved.

This is a bounded continuation of the independent prompt-only negative route. The frozen `NEGATIVE_ROUTE.md` was not changed. Scientific inputs remain the self-contained assignment; no other route, audit, study, book, external source, or experiment was used. All claims below concern finite Euler programs. No population-flow limit is invoked or questioned.

## Setup

The inputs are \(x_a=e_a\), \(a=1,2,3\), and all labels equal \(y>0\). The activation is \(\phi(z)=z^2/\sqrt3\). For parameters \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), \(w\in\mathbb R^n\), define

\[
h_a=\phi(Ae_a),\qquad z_a=Wh_a,\qquad
H_i=\frac1{3\sqrt3}\sum_a z_{ia}^2,
\qquad F=\frac1n\sum_iw_iH_i.
\]

Thus \(F\) is the average of the three predictions. At a state where all predictions equal \(F\), the explicit Euler step for loss \((F-y)^2\) and mobilities \((n,1,n)\) is

\[
\theta^+=\theta+s v,\qquad
\theta=(A,W,w),\quad
v=(n\nabla_AF,\nabla_WF,n\nabla_wF),
\quad s=2h(y-F).
\tag{1}
\]

In particular,

\[
v_{w,i}=H_i,\quad
v_{W,ij}=\frac2{3\sqrt3\,n}w_i\sum_a z_{ia}h_{ja},\quad
v_{A,ja}=\frac49 A_{ja}\sum_iw_iW_{ij}z_{ia}.
\tag{2}
\]

The polynomial \(F(\theta+s v)\) has degree at most seven in \(s\). Its coefficient of \(s^7\) is \(F(v)\ge0\), since the readout of \(v\) is \(H\ge0\) and the last activation is a square. This coefficient need not be positive, even when \(F>0\) and every readout coordinate is positive.

## An exact family with a vanishing seventh-degree coefficient

Let \(P=I_3-\frac13\mathbf1\mathbf1^\top\). For any positive integer \(r\), take \(n=3r\), divide neurons into three equal groups, and write \(\alpha(i)\in\{1,2,3\}\) for neuron \(i\)'s group. Define the rank-two orthogonal projection

\[
(P_r)_{ij}=\frac1rP_{\alpha(i),\alpha(j)}.
\]

For scalars \(a,\beta,\omega>0\), choose

\[
A_{ib}=\begin{cases}a,&\alpha(i)=b,\\2a,&\alpha(i)\ne b,\end{cases}
\qquad W=\beta P_r,\qquad w_i=\omega.
\tag{3}
\]

All three predictions are equal. Put \(c_0=2/(3\sqrt3)\). Since the matrix of squared entries of the three row types of \(A/a\) is \(4\mathbf1\mathbf1^\top-3I_3\),

\[
z_{ib}=-\sqrt3\,\beta a^2P_{\alpha(i),b},\qquad
H_i=c_0\beta^2a^4,\qquad
F=c_0\omega\beta^2a^4>0.
\tag{4}
\]

Using \(P^2=P\), equations (2) give

\[
v_w=c_0\beta^2a^4\mathbf1,\qquad
v_W=c_0\omega\beta a^4P_r,
\]

and

\[
v_{A,ib}=\begin{cases}-c,&\alpha(i)=b,\\c,&\alpha(i)\ne b,\end{cases}
\qquad
c=\frac{8\sqrt3}{27}\omega\beta^2a^3.
\tag{5}
\]

Every entry of \(v_A\) has the same square. Thus every column of \(\phi(v_A)\) is a constant multiple of \(\mathbf1\). The matrix \(v_W\), being proportional to \(P_r\), annihilates \(\mathbf1\). Therefore

\[
F(v_A,v_W,v_w)=0.
\tag{6}
\]

This proves that neither a positive readout nor a nonzero prediction supplies a positive lower bound on the degree-seven coefficient. The example is exact at every width \(n=3r\); it is not a finite-width approximation artifact.

## Exact one-step polynomial on this family

After a step with arbitrary real coefficient \(s\), the readout remains constant and \(W\) remains proportional to \(P_r\). The two entries of the first-layer row pattern become

\[
a-sc\quad\text{on the diagonal},\qquad
2a+sc\quad\text{off the diagonal}.
\]

Their squared difference is

\[
(a-sc)^2-(2a+sc)^2=-3a^2-6asc.
\]

The quadratic term in \(s\) cancels exactly. Since \(P_r\) annihilates the constant-column part, the updated second preactivation is

\[
z_{ib}(s)=-\sqrt3\,\beta a^2
\left(1+\frac{sF}{\beta^2}\right)
\left(1+\frac{8sF}{3a^2}\right)P_{\alpha(i),b}.
\]

The updated readout is \(\omega(1+sF/\omega^2)\). It follows that each updated prediction is

\[
F(\theta+s v)=
F\left(1+\frac{sF}{\omega^2}\right)
\left(1+\frac{sF}{\beta^2}\right)^2
\left(1+\frac{8sF}{3a^2}\right)^2.
\tag{7}
\]

Thus the one-step output has degree five, not seven, on this family. Its derivative at zero is

\[
\frac{d}{ds}F(\theta+s v)\bigg|_{s=0}
=F^2\left(\frac1{\omega^2}+\frac2{\beta^2}+\frac{16}{3a^2}\right).
\]

This equals \(n\|\nabla_AF\|_F^2+\|\nabla_WF\|_F^2+n\|\nabla_wF\|_2^2\), providing an independent check on the normalization and mobilities in (7).

## Arbitrarily large predictions can return to perfect fitting in one step

Fix any \(h>0\) and any prescribed initial prediction \(F>y\), with no upper bound on \(F\). Set

\[
Q=2hF(F-y)>0.
\]

The actual Euler coefficient in (1) satisfies \(sF=-Q\), and (7) becomes

\[
F^+=F\left(1-\frac Q{\omega^2}\right)
\left(1-\frac Q{\beta^2}\right)^2
\left(1-\frac{8Q}{3a^2}\right)^2.
\tag{8}
\]

Choose \(\omega=\sqrt{2Q}\), write \(u=a^2>0\), and enforce the prescribed prediction by setting

\[
\beta^2=\frac F{c_0\omega u^2}.
\]

With \(B=c_0\omega Q/F>0\), equation (8) is

\[
F^+(u)=\frac F2(1-Bu^2)^2
\left(1-\frac{8Q}{3u}\right)^2.
\tag{9}
\]

This continuous function is zero at \(u_0=8Q/3\), and tends to \(+\infty\) as \(u\to\infty\). The intermediate value theorem therefore supplies \(u>u_0\) such that \(F^+(u)=y\). All parameters in (3) are finite and positive except for the prescribed signed projection entries of \(W\); all predictions before the step equal the arbitrarily prescribed \(F\), and all predictions after it equal \(y\).

Consequently, for every fixed positive step size there are states with arbitrarily large loss that reach zero loss in the next Euler step. A universal no-return condition based only on a sufficiently large prediction or loss is false for this architecture, even with strictly positive readout. Squared activations do not prevent exact cancellations in a hidden preactivation.

This is **not** a counterexample or positive fitting result for the specified training trajectory: the states (3) have not been shown reachable from iid Gaussian \(A,W\) and \(w_0=0\). Their role is to show why an escape argument must use properties of reachable states beyond their prediction magnitude.

## A rigorous state-dependent one-step domination criterion

There is nevertheless a useful exact large-forcing statement. At a fixed state let

\[
z_a(s)=(W+s v_W)\phi((A+s v_A)e_a)
=\sum_{p=0}^3s^p z_a^{[p]}.
\]

All coefficients are defined by this finite polynomial identity; explicitly,

\[
\begin{aligned}
z_a^{[0]}&=W\phi(Ae_a),\\
z_a^{[1]}&=v_W\phi(Ae_a)
+\frac2{\sqrt3}W((Ae_a)\odot(v_Ae_a)),\\
z_a^{[2]}&=\frac1{\sqrt3}W(v_Ae_a)^{\odot2}
+\frac2{\sqrt3}v_W((Ae_a)\odot(v_Ae_a)),\\
z_a^{[3]}&=\frac1{\sqrt3}v_W(v_Ae_a)^{\odot2}.
\end{aligned}
\]

Here \(\odot\) denotes entrywise multiplication and entrywise powers. Let \(\mathbb E\) mean either the finite-width average over neurons or the fixed finite-program population expectation. Suppose \(H>0\) almost surely for this averaging measure and all displayed moments are finite. Define two symmetric \(4\times4\) matrices by

\[
\Gamma_{pq}=\mathbb E\!\left[H\sum_a z_a^{[p]}z_a^{[q]}\right],
\qquad
\Xi_{pq}=\mathbb E\!\left[w\sum_a z_a^{[p]}z_a^{[q]}\right].
\]

With \(c(s)=(1,s,s^2,s^3)^\top\) and \(a_0=1/(3\sqrt3)\), the exact output is

\[
F(\theta+s v)=a_0c(s)^\top(\Xi+s\Gamma)c(s).
\tag{10}
\]

The matrix \(\Gamma\) is positive semidefinite. Its nullspace is contained in the nullspace of \(\Xi\): if \(b^\top\Gamma b=0\), positivity of \(H\) implies \(\sum_pb_pz_a^{[p]}=0\) almost surely for every sample index \(a\), so all corresponding pairings in \(\Xi\) vanish. It follows from finite dimensionality that

\[
R=\sup_{b:\,b^\top\Gamma b>0}
\frac{|b^\top\Xi b|}{b^\top\Gamma b}<\infty.
\]

Equivalently, restrict both matrices to the range of \(\Gamma\), where \(\Gamma\) is positive definite, and take the operator norm of
\(\Gamma^{-1/2}\Xi\Gamma^{-1/2}\).

Let \(d\) be the largest index with \(\Gamma_{dd}>0\). The output is nontrivial when the current prediction is nonzero, so such an index exists. Define

\[
S=\max\left\{1,
\frac{2\sum_{p<d}\sqrt{\Gamma_{pp}}}{\sqrt{\Gamma_{dd}}}\right\}.
\]

For \(|s|\ge S\), the triangle inequality in the weighted Hilbert norm
\(\|q\|_H^2=\mathbb E[H\sum_a q_a^2]\) gives

\[
\left\|\sum_ps^pz^{[p]}\right\|_H
\ge |s|^d\sqrt{\Gamma_{dd}}
-\sum_{p<d}|s|^p\sqrt{\Gamma_{pp}}
\ge\tfrac12|s|^d\sqrt{\Gamma_{dd}}.
\]

Indices larger than \(d\) contribute zero in this norm, and, since \(H>0\), also contribute zero almost surely. If additionally \(|s|\ge2R\), equation (10) yields

\[
\operatorname{sign}F(\theta+s v)=\operatorname{sign}s,
\qquad
|F(\theta+s v)|\ge
\frac{a_0\Gamma_{dd}}8|s|^{2d+1}.
\tag{11}
\]

This is a quantitative finite-step statement with all constants explicitly determined by the current state. It uses neither a limiting flow nor a uniform-in-step estimate. The original degree-seven coefficient is \(a_0\Gamma_{33}\); when it vanishes, the effective leading odd degree can be smaller, as the exact family above demonstrates with \(d=2\).

## Exact barrier to a no-return proof

Applying (11) to the actual Euler coefficient requires proving

\[
2h|F_k-y|\ge\max\{2R_k,S_k\},
\]

and an appropriate lower bound on \(\Gamma_{d_kd_k}\). A persistent escape region additionally requires propagation of these inequalities to the next state. Neither the output magnitude nor the sign of the readout provides these bounds. In the perfect-return construction, \(w\) and \(H\) are positive constants across neurons, so

\[
R=\frac\omega H=\frac{\omega^2}{F}
=\frac{2Q}{F}=4h(F-y),
\]

whereas the actual coefficient has magnitude \(|s|=2h(F-y)=R/2\). Increasing \(F\) does not repair the necessary domination ratio.

The missing theorem is therefore a **reachable-state** bound on these ratios, its preservation after overshoot, and a sequence of arbitrarily small step sizes whose first crossing skips the whole half-loss band. None is proved here. Gaussian polynomial moment finiteness at every fixed program does not provide such ratios by itself.

The all-fine-step fitting question remains open in this route. The exact new results are (6), (7), (9), and the state-dependent criterion (11). They exclude an output-only universal escape argument, while leaving open an escape region that uses additional properties of the actual Gaussian-initialized trajectory.
