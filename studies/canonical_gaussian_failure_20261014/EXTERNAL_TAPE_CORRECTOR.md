# A bounded-probe obstruction for an external dense feature tape

This conditional deterministic lemma extends the fixed-dictionary corrector argument to
\[
 h_t(\theta)=\Phi(F(t)^\top\theta),\qquad
 \Phi(z)=(\phi_2(z_1),\ldots,\phi_2(z_m))^\top,
 \qquad F(t)\in\mathbb R^{n\times m},\quad m=3.
\]
Its constants are independent of the ambient dimension \(n\). It proves that a residual with a fixed positive norm cannot coexist with uniformly bounded readouts for *all bounded-norm zero-head probes*, provided the residual and feature tapes have bounded total squared-derivative action.

The conclusion is not yet a statement about sampled Gaussian rows. Nor does prescribing the actual dense feature tape make these probes independent of the sampled rows that generated it. Support, adaptation, and the row's response through the first layer remain separate obligations.

The scientific inputs are the present assignment and the author's complete BOUNDED_CORRECTOR_PROBABILITY.md. The proof below is self-contained and uses no experiments or other reports.

## External tapes and canonical probe clock

Let \(\phi_2:\mathbb R\to\mathbb R\) be nonconstant, bounded, and \(C^2\), with
\[
 P_j=\sup_{s\in\mathbb R}|\phi_2^{(j)}(s)|<\infty
 \quad(j=0,1,2).
\]
Let \(F:[0,T]\to\mathbb R^{n\times m}\) and \(r:[0,T]\to\mathbb R^m\) be absolutely continuous tapes satisfying
\[
 \|F(t)\|_{\mathrm{op}}\le C,\qquad
 F(t)^\top F(t)\succeq\lambda I_m,\qquad
 \|r(t)\|_2\le R,
                                                                    \tag{1}
\]
where \(0<\lambda\le C^2\) and \(R>0\).
Assume the action bounds
\[
 \int_0^T\|\dot r(t)\|_2^2\,dt\le E_r,\qquad
 \int_0^T\|\dot F(t)\|_F^2\,dt\le E_F.                              \tag{2}
\]
The horizon \(T\) will be chosen from \(E_r,E_F\) and the other constants, so these are bounds required on that chosen horizon. Bounds on the corresponding infinite-time integrals are sufficient.

For each initial parameter \(\theta_0\in\mathbb R^n\), the zero-head probe is
\[
 \begin{aligned}
 \dot w&=-c\,r^\top\Phi(F^\top\theta),\\
 \dot\theta&=-c\,wF\bigl(r\odot\phi_2'(F^\top\theta)\bigr),\\
 w(0)&=0,\qquad \theta(0)=\theta_0,
 \end{aligned}                                                     \tag{3}
\]
where \(c=2/m=2/3\). This is the canonical mean-square clock. In the dense model it is the row equation after writing the stored row as
\(\theta_i=\sqrt n\,W_{i,:}^\top\) and the first-feature matrix as
\(F=U/\sqrt n\). In (3), however, both \(F\) and \(r\) are prescribed external tapes.

The feature maps have the uniform bounds
\[
 H_0=\sqrt m\,P_0,\qquad H_1=CP_1,\qquad H_2=C^2P_2,                \tag{4}
\]
for \(\|h_t\|_2\), \(\|Dh_t\|_{\mathrm{op}}\), and the norm of its vector-valued second derivative. For the last inequality, use
\(\|u\odot v\|_2\le\|u\|_2\|v\|_2\).

Fix a candidate residual floor \(0<r_{\min}\le R\) and a probe head bound \(M\ge0\).
For the canonical loss \(\mathcal L=\|r\|_2^2/m\), a floor
\(\mathcal L\ge\delta>0\) corresponds to \(r_{\min}=\sqrt{m\delta}\).

## Uniform expressivity and bounded frozen correctors

There is a positive constant \(\kappa\), depending only on
\(\phi_2,\lambda,C,m\), such that
\[
 \mathbb E[\Phi(Z)\Phi(Z)^\top]\succeq\kappa I_m
 \quad\text{for every }Z\sim N(0,\Sigma),\
       \lambda I_m\preceq\Sigma\preceq C^2I_m.                    \tag{5}
\]
To prove this, fix a positive definite \(\Sigma\).
If \(v^\top\Phi(Z)=0\) almost surely, continuity and Gaussian full support make
\(\sum_a v_a\phi_2(z_a)=0\) for every \(z\in\mathbb R^m\).
Varying one coordinate at a time and using nonconstancy of \(\phi_2\) gives \(v=0\).
Thus its Gram is positive definite.
The Gram depends continuously on \(\Sigma\): the Gaussian densities converge pointwise and are dominated on the displayed compact covariance set by
\[
 (2\pi\lambda)^{-m/2}
              \exp[-\|z\|^2/(2C^2)].
\]
Since \(\Phi\) is bounded, dominated convergence applies.
Continuity of the minimum eigenvalue on that compact set now gives a strictly positive minimum, which defines \(\kappa\).

Put
\[
 a=r_{\min}\sqrt{\kappa/2},\qquad
 Z_0=CH_0\sqrt{2m/\kappa},\qquad S_0=Z_0/\sqrt\lambda.              \tag{6}
\]
For every frozen \(F_*\) satisfying (1) and frozen residual
\(r_*\) with \(r_{\min}\le\|r_*\|\le R\), there are a sign
\(\sigma\in\{-1,1\}\) and a vector
\(\theta^{(0)}\in\operatorname{range}F_*\) such that
\[
 \|\theta^{(0)}\|\le S_0,\qquad
 \sigma r_*^\top\Phi(F_*^\top\theta^{(0)})\le-a.                    \tag{7}
\]
Indeed, if \(Z\sim N(0,F_*^\top F_*)\), then
\(\mathbb E\|Z\|^2\le mC^2\). Truncating its Gram to
\(\|Z\|\le Z_0\) loses operator norm at most
\(H_0^2mC^2/Z_0^2=\kappa/2\). The truncated squared correlation is therefore at least
\(\kappa\|r_*\|^2/2\ge a^2\).
A preactivation \(z_0\) in that ball and a sign give correlation at most \(-a\).
The minimum-norm lift
\[
 \theta^{(0)}
 =F_*(F_*^\top F_*)^{-1}z_0
\]
has norm at most \(\|z_0\|/\sqrt\lambda\), proving (7).
The truncation took place in \(\mathbb R^m\), never in the ambient \(\mathbb R^n\).

We will also need the frozen force gradient to be small.
For any prescribed \(\gamma>0\), let
\[
 B=RH_2.
\]
If \(B>0\), set
\[
 J=1+\left\lfloor\frac{2BRH_0}{\gamma^2}\right\rfloor,\qquad
 S_{\mathrm{corr}}=S_0+\frac{JRH_1}{B}.                            \tag{8}
\]
If \(B=0\), set \(S_{\mathrm{corr}}=S_0\).
For each \(F_*,r_*\) there is then a corrector
\(\theta_*\in\operatorname{range}F_*\) with
\[
 \|\theta_*\|\le S_{\mathrm{corr}},\qquad
 g_*(\theta_*):=\sigma r_*^\top\Phi(F_*^\top\theta_*)\le-a,\qquad
 \|\nabla g_*(\theta_*)\|\le\gamma.                                \tag{9}
\]
For \(B>0\), apply gradient descent of step \(1/B\) to \(g_*\), starting at (7).
The scalar function has absolute value at most \(RH_0\), gradient norm at most \(RH_1\), and Hessian norm at most \(B\).
Each step decreases its value by at least the squared gradient divided by \(2B\).
If the first \(J\) gradients exceeded \(\gamma\), the decrease would exceed \(RH_0\), contradicting the global lower bound \(-RH_0\) and the nonpositive initial value.
Each step has length at most \(RH_1/B\), proving (8)--(9).
Every gradient belongs to \(\operatorname{range}F_*\), so the whole construction stays in that at-most-three-dimensional subspace.
For \(B=0\), the frozen force is bounded and affine, hence constant.

## The exact time-dependent product that must be controlled

For a fixed test vector \(\theta\), compare the scalar force at \(t\) with the one frozen at \(s\):
\[
 g_t(\theta)=\sigma r(t)^\top\Phi(F(t)^\top\theta).
\]
Write \(\Delta r=r(t)-r(s)\) and \(\Delta F=F(t)-F(s)\).
The value and gradient differences satisfy
\[
 \begin{aligned}
 |g_t(\theta)-g_s(\theta)|
 &\le H_0\|\Delta r\|
       +RP_1\|\Delta F\|_{\mathrm{op}}\|\theta\|,\\
 \|\nabla g_t(\theta)-\nabla g_s(\theta)\|
 &\le H_1\|\Delta r\|
       +R\bigl(P_1+CP_2\|\theta\|\bigr)
                         \|\Delta F\|_{\mathrm{op}}.
 \end{aligned}                                                     \tag{10}
\]
For the second inequality, split the gradient difference into the change of the leading \(F\), the change of \(r\), and the change of
\(\phi_2'(F^\top\theta)\).
The latter term uses
\(\|\phi_2'(F(t)^\top\theta)-\phi_2'(F(s)^\top\theta)\|
 \le P_2\|\Delta F\|_{\mathrm{op}}\|\theta\|\).

The product \(\|\Delta F\|_{\mathrm{op}}\|\theta\|\) is the relevant issue.
Small normalized feature variation gives no dimension-independent control by this estimate for an arbitrary Gaussian vector of norm of order \(\sqrt n\).
The proof below applies (10) to a bounded-norm virtual probe.
Any transfer to a sampled Gaussian row must separately compare its feature and head trajectories to that probe; a bound on their ambient Euclidean distance is not being assumed.

## A finite two-action horizon

The following constants are ordered to avoid a circular dependence of the block tolerance on the final horizon.
Set
\[
 \overline M=M+1,\qquad
 \tau=\frac{4(2\overline M+1)}{ca},\qquad
 b=\min\left\{1,\frac{a}{16R(H_1+1)}\right\},
\]
and choose
\[
 \gamma=\frac{b}{4c\overline M\tau}
                       e^{-c\overline M B\tau}.                  \tag{11}
\]
Use this \(\gamma\) in (8) to fix \(S_{\mathrm{corr}}\).
Define the block-local probe norm bound
\[
 S_{\mathrm{block}}
   =S_{\mathrm{corr}}+c\overline M RH_1\tau.                       \tag{12}
\]
It depends on the block duration, not on its starting time or on the final horizon.
Set
\[
 \begin{aligned}
 \varepsilon_r
  &=\min\left\{\frac{a}{32(H_0+1)},
                   \frac{\gamma}{2(H_1+1)}\right\},\\
 \varepsilon_F
  &=\min\left\{
       \frac{a}{32(RP_1S_{\mathrm{block}}+1)},
       \frac{\gamma}
        {2[R(P_1+CP_2S_{\mathrm{block}})+1]}
          \right\}.
 \end{aligned}                                                     \tag{13}
\]
Finally put
\[
 \begin{aligned}
 N&=1+\left\lfloor\tau
       \left(\frac{E_r}{\varepsilon_r^2}
                    +\frac{E_F}{\varepsilon_F^2}\right)\right\rfloor,
 &T&=N\tau,\\
 S_{\mathrm{pre}}
   &=S_{\mathrm{corr}}+\tfrac12c^2R^2H_0H_1T^2.
 \end{aligned}                                                     \tag{14}
\]
Every displayed constant is finite and independent of \(n\).

**Deterministic probe theorem.** Suppose the tapes satisfy (1)--(2) on the horizon in (14). The following two conditions cannot both hold:
\[
 \|r(t)\|\ge r_{\min}\quad(0\le t\le T),                            \tag{15}
\]
and
\[
 |w(t;\theta_0)|\le M
 \quad\text{for every }0\le t\le T
       \text{ and every }\|\theta_0\|\le S_{\mathrm{pre}},
                                                                    \tag{16}
\]
where \(w(t;\theta_0)\) is the zero-head probe (3).
Thus a fixed residual floor forces at least one bounded-norm zero-head probe to exceed \(M\) before this deterministic finite time.

**Proof.**
For arbitrary initial readout, (3) has a unique global flow on each finite interval:
\[
 |\dot w|\le cRH_0,\qquad
 \|\dot\theta\|\le cRH_1|w|.
\]
These bounds also give backward existence, so the finite-time flow is a homeomorphism of \(\mathbb R\times\mathbb R^n\).
For any \(t_0\le T\) and target parameter \(\theta_*\), pull back the vertical segment
\[
 \{(w,\theta_*):-A\le w\le A\},\qquad A=cRH_0t_0+1.
\]
The two preimage readouts have opposite signs.
An intermediate point therefore has initial readout zero.
Its initial parameter obeys
\[
 \|\theta_0-\theta_*\|
 \le\tfrac12c^2R^2H_0H_1t_0^2,                                   \tag{17}
\]
because every zero-head probe has
\(|w(t)|\le cRH_0t\).
Every corrector target from (9) at any \(t_0\le T\) consequently has a preimage in the ball in (16).

Partition \([0,T]\) into \(N\) blocks of length \(\tau\).
The sum of their weighted actions is at most
\[
 \tau\left(E_r/\varepsilon_r^2+E_F/\varepsilon_F^2\right)<N.
\]
At least one block \([t_0,t_0+\tau]\) therefore satisfies
\[
 \frac{\tau}{\varepsilon_r^2}
       \int_{t_0}^{t_0+\tau}\|\dot r\|^2
 +\frac{\tau}{\varepsilon_F^2}
       \int_{t_0}^{t_0+\tau}\|\dot F\|_F^2<1.
\]
Cauchy--Schwarz gives, throughout that block,
\[
 \|r(t)-r(t_0)\|<\varepsilon_r,\qquad
 \|F(t)-F(t_0)\|_{\mathrm{op}}
 \le\|F(t)-F(t_0)\|_F<\varepsilon_F.                              \tag{18}
\]

Freeze \(F_*=F(t_0)\) and \(r_*=r(t_0)\).
Condition (15) permits using (9).
Take the probe over the resulting \(\theta_*\) at time \(t_0\), supplied by (17).
Assumption (16) bounds its readout by \(M<\overline M\) throughout the horizon.
On this particular block it therefore has the dimension-independent norm bound
\[
 \|\theta(t)\|
 \le\|\theta_*\|+c\overline M RH_1\tau
 \le S_{\mathrm{block}}.
\]
Using (10), (13), and (18), the frozen-force errors along that probe satisfy
\[
 |g_t(\theta(t))-g_*(\theta(t))|\le a/16,\qquad
 \|\nabla g_t(\theta(t))-\nabla g_*(\theta(t))\|\le\gamma.
                                                                    \tag{19}
\]
For \(\widetilde w=\sigma w\), the probe equations become
\(\dot{\widetilde w}=-cg_t(\theta)\) and
\(\dot\theta=-c\widetilde w\nabla g_t(\theta)\).
Thus \(q(t)=\|\theta(t)-\theta_*\|\) satisfies
\[
 \dot q\le c\overline M(2\gamma+Bq),\qquad q(t_0)=0,
\]
almost everywhere. Equation (11) gives
\[
 q(t)\le2c\overline M\gamma\tau
                    e^{c\overline M B\tau}=b/2.
\]
The frozen force is \(RH_1\)-Lipschitz, so (9) and (19) imply
\[
 g_t(\theta(t))
 \le-a+a/16+RH_1b/2
 \le-a+a/16+a/32\le-a/4.
\]
Consequently \(\dot{\widetilde w}\ge ca/4\) throughout the block, and
\[
 \widetilde w(t_0+\tau)
 \ge-\overline M+(ca/4)\tau=\overline M+1.
\]
This contradicts (16), proving the theorem. \(\square\)

The use of \(S_{\mathrm{block}}\), rather than the much larger
\(S_{\mathrm{pre}}\), in (13) matters. The latter contains \(T^2\) and would make this particular definition of the horizon circular. The block-local motion estimate gives all force tolerances before \(T\) is chosen.

## The action assumptions and the unproved dense transfer

The theorem needs action of the residual derivative, not merely a bound on the residual or convergence of the loss.
For canonical gradient flow, if its full output kernel satisfies
\(0\preceq K(t)\preceq\Lambda I_m\), then
\[
 \dot r=-cKr,\qquad
 -\dot{\mathcal L}=c^2r^\top Kr,\qquad
 \|\dot r\|^2\le\Lambda[-\dot{\mathcal L}],
 \qquad c=2/m.
\]
Hence \(E_r\le\Lambda\mathcal L(0)\) is valid under that kernel upper bound.
The upper bound must concern the full kernel, including the first-layer contribution.

The feature-tape action has a direct canonical energy bound.
With \(X=[x_1\ \cdots\ x_m]\), \(U=\phi_1(AX)\),
\(F=U/\sqrt n\), and \(\sup|\phi_1'|\le L_1\),
\[
 \|\dot F\|_F
 \le L_1\|X\|_{\mathrm{op}}\frac{\|\dot A\|_F}{\sqrt n}.
\]
The mobility-\((n,1,n)\) loss identity therefore gives
\[
 \int_0^\infty\|\dot F\|_F^2\,dt
 \le L_1^2\|X\|_{\mathrm{op}}^2\mathcal L(0).                       \tag{20}
\]
This verifies one action estimate; it does not verify the uniform rank bound in (1), the full-kernel upper bound, or the sampled-to-probe transfer.

In particular, (16) is a statement about every bounded-norm virtual probe. To infer its approximate version from bounded sampled Gaussian heads, one would need a sampling and stability theorem ensuring that the selected probe is represented by a sampled row closely enough in its entire head trajectory. The corrector's initial norm is at most \(S_{\mathrm{pre}}\), independent of \(n\), which is the bounded Gaussian-shift requirement. The remaining Gaussian component may have ambient norm of order \(\sqrt n\); it must be controlled through its projections on the tape and the relevant response equation, rather than inserted into the factor \(\|\theta\|\) in (10).

For a deterministic external tape, a path-support estimate and an appropriate projected-trajectory stability estimate could supply that representation. For the actual dense network, the tape is generated by the same rows being sampled. Moreover, a row changes \(F\) through first-layer training. Deleting that row or declaring its feature tape external requires control of this response. Small normalized Frobenius change of \(F\) alone does not control its projection onto the correlated row. No independence, cavity comparison, or response-aware probe theorem is proved here.

The completed result is the dimension-independent deterministic implication (15)--(16) under the stated external-tape hypotheses. It supplies the force, norm, and two-action block estimates that such a further sampling and response theorem would need.
