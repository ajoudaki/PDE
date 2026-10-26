# Audit: protected first-feature mass and vanishing top derivatives

Date: 2026-10-14. Auditor: scoped agent residual_integration_positive. Initial input scope: the supervisor's displayed inequalities and activation example, together with already-read required mathematical skills and the canonical model convention. The supervisor subsequently authorized the complete same-study candidate identified in the expanded audit below. No other-study input, external scientific source, or numerical experiment was used. This file is the only output of this audit.

Verdict: the coercivity estimate and the finite-length argument are correct. Explicit constants and the complete implication are proved below. Two qualifications matter: the derived kernel gap starts at the strict loss-drop time, and width-independent constants require a uniform bound on that time or on the preceding path length. A strict loss-drop amount alone does not supply the latter bound. The subsequently audited extension supplies both a protected Gaussian first-feature Gram and a uniform initial loss-drop time for its exact-plateau/fractional-power class; that complete extension audit appears at the end.

## Model and hypotheses

Let $X=[x_1,x_2,x_3]\in\mathbb R^{d\times3}$, with scalar labels $y\in\mathbb R^3$, and let

$$
U=\phi_1(AX),\qquad Z=WU,\qquad H=\phi_2(Z),\qquad
f=\frac{H^\top w}{n},\qquad r=f-y,\qquad
L=\frac{\|r\|_2^2}{3}.
\tag{1}
$$

The matrices $U,Z,H$ have shape $n\times3$, $A$ has shape $n\times d$, $W$ has shape $n\times n$, and $w\in\mathbb R^n$. The activations act entrywise. The block mobilities for $(A,W,w)$ are $(n,1,n)$, and $w(0)=0$. Write

$$
Y=\|y\|_2,\qquad L_0=Y^2/3.
$$

Assume the usual smoothness ensuring a classical gradient flow with a locally Lipschitz vector field. All estimates below are pathwise; the Gaussian law is not used after the stated hypotheses hold.

The hypotheses are:

1. Along the actual flow, for every time under consideration,
   $U^\top U/n\succeq\gamma I_3$ with $\gamma>0$, and $|U_{ja}|\le B_1$.
2. The top activation $\phi_2$ is odd, increasing, and has an everywhere positive, even derivative that is nonincreasing on $[0,\infty)$.
3. A constant $C>0$ satisfies
   $$
   \frac{\phi_2(R)}{\phi_2'(R)}\le C(1+R)
   \qquad (R\ge0).
   \tag{2}
   $$
4. At some finite time $T$, a strict loss drop has occurred:
   $L_T:=L(T)<L_0$.

The case $y=0$ is already fitted at initialization. If $L_T=0$, the flow is already at a zero-loss stationary state. Hence the nontrivial proof may assume $Y>0$ and $0<L_T<L_0$.

The fourth hypothesis gives the permanent prediction lower bound

$$
\|f(t)\|_2
\ge \|y\|_2-\|r(t)\|_2
\ge Y-\sqrt{3L_T}
=:b>0
\qquad (t\ge T).
\tag{3}
$$

This uses only loss monotonicity and the reverse triangle inequality; it does not assume a favorable prediction direction.

## Kernel normalization and the weighted Cauchy–Schwarz bound

Define $D_a=w\odot\phi_2'(Z_a)$. The hidden-matrix update is

$$
\dot W=-\frac{2}{3n}\sum_{a=1}^3 r_aD_aU_a^\top.
$$

Let $K$ be the mobility-weighted tangent kernel, normalized so that

$$
\dot r=-\frac23 Kr,\qquad
\dot L=-\frac49r^\top Kr.
\tag{4}
$$

Its hidden-matrix contribution has entries

$$
(K_W)_{ab}
=\frac{(U_a^\top U_b)(D_a^\top D_b)}{n^2}.
\tag{5}
$$

All other parameter-block contributions are nonnegative matrices. Put
$Q_U=U^\top U/n$, let
$P_i=\operatorname{diag}(\phi_2'(Z_{i1}),\phi_2'(Z_{i2}),\phi_2'(Z_{i3}))$,
and define

$$
d_i=\min_a\phi_2'(Z_{ia})>0,\qquad
m_w=\frac1n\sum_{i=1}^n w_i^2d_i^2.
$$

Then (5) gives exactly

$$
K\succeq K_W
=\frac1n\sum_iw_i^2P_iQ_UP_i
\succeq\gamma m_w I_3.
\tag{6}
$$

There is no extra factor of $n$: one factor in (5) is absorbed by $Q_U$, and the other forms the average in (6).

For the vector-valued row $H_i\in\mathbb R^3$, write
$f=n^{-1}\sum_i(w_id_i)(H_i/d_i)$. The triangle inequality followed by scalar Cauchy–Schwarz, or Cauchy–Schwarz in $\mathbb R^3$ tested against a unit vector, yields

$$
\|f\|_2^2\le m_w D_H,\qquad
D_H:=\frac1n\sum_i\frac{\|H_i\|_2^2}{d_i^2}.
\tag{7}
$$

Set $R_i=\max_a|Z_{ia}|$. By evenness and radial monotonicity of the derivative, $d_i=\phi_2'(R_i)$. By oddness and monotonicity of the activation, $|H_{ia}|\le\phi_2(R_i)$. Thus (2) implies

$$
\begin{aligned}
D_H
&\le \frac{3C^2}{n}\sum_i(1+R_i)^2\\
&\le 6C^2\left(1+\frac1n\sum_iR_i^2\right)\\
&\le 6C^2\left(1+\frac{\|Z\|_F^2}{n}\right)\\
&\le 6C^2\left(1+3B_1^2\|W\|_{\mathrm{op}}^2\right).
\end{aligned}
\tag{8}
$$

The last line uses $\|WU\|_F\le\|W\|_{\mathrm{op}}\|U\|_F$ and $\|U\|_F^2/n\le3B_1^2$.

For a convenient single constant, define

$$
C_0=6C^2\max\{1,3B_1^2\},\qquad
\kappa=\frac{\gamma b^2}{C_0}>0.
\tag{9}
$$

Combining (3), (6), (7), and (8) gives

$$
K(t)\succeq
\frac{\kappa}{1+\|W(t)\|_{\mathrm{op}}^2}\,I_3
\qquad (t\ge T).
\tag{10}
$$

No lower bound on the individual $d_i$ was assumed. The denominator estimate compensates for their possible smallness using the growth of the activation itself.

## Mobility length closes the norm estimate

Write $D(t)=-\dot L(t)\ge0$. The mobility convention gives the exact identity

$$
D(t)=
\frac{\|\dot A(t)\|_F^2}{n}
+\|\dot W(t)\|_F^2
+\frac{\|\dot w(t)\|_2^2}{n}.
\tag{11}
$$

In particular, if

$$
s(t)=\int_0^t\sqrt{D(\tau)}\,d\tau,\qquad
a=\|W(0)\|_{\mathrm{op}},
$$

then

$$
\|W(t)\|_{\mathrm{op}}
\le a+\int_0^t\|\dot W(\tau)\|_F\,d\tau
\le a+s(t).
\tag{12}
$$

Combining (4), (10), and $\|r\|_2^2=3L$ yields, for $t\ge T$,

$$
D(t)\ge
\frac{4\kappa}{3[1+(a+s(t))^2]}\,L(t).
\tag{13}
$$

While $L>0$, put $\ell=\sqrt L$ and

$$
c=\sqrt{\kappa/3}.
$$

Since $ds/dt=\sqrt D$, (13) implies

$$
-\frac{d\ell}{ds}
=\frac{\sqrt D}{2\sqrt L}
\ge \frac{c}{\sqrt{1+(a+s)^2}}
\ge \frac{c}{1+a+s}.
\tag{14}
$$

The signs and the factor $1/3$ are fixed by (4): the loss derivative carries $4/9$, and the residual norm squared is $3L$.

There is no circular assumption of finite path length. First apply (14) only up to any finite time $t\ge T$. Writing $s_T=s(T)$ and $\ell_T=\sqrt{L_T}$ gives

$$
\ell_T-\ell(t)
\ge c\log\frac{1+a+s(t)}{1+a+s_T}.
\tag{15}
$$

One can equivalently obtain (15) by multiplying (14) by $ds/dt$ and integrating in physical time, so no problematic inversion of a clock with zero speed is needed. On this tail, $D>0$ whenever $L>0$ by (13). If zero loss is reached, gradient flow is stationary thereafter.

Because $\ell(t)\ge0$, (15) gives, for every $t\ge T$,

$$
s(t)\le
S_*:=(1+a+s_T)e^{\ell_T/c}-(1+a)<\infty.
\tag{16}
$$

Since $S_*\ge s_T$, the same bound holds before $T$. Consequently the total mobility length is finite:

$$
s(\infty)\le S_*.
$$

This conclusion is derived from a lower bound whose denominator was allowed to grow with the unknown length. The logarithmic divergence closes the estimate rather than presupposing the desired bound on $W$.

## Exponential fitting and finite parameter endpoints

Set

$$
M_*:=a+S_*=(1+a+s_T)e^{\ell_T/c}-1,\qquad
k_*:=\frac{\kappa}{1+M_*^2}>0.
\tag{17}
$$

Equations (10), (12), and (16) imply

$$
K(t)\succeq k_*I_3
\quad(t\ge T),\qquad
L(t)\le L_T\exp\left[-\frac43k_*(t-T)\right].
\tag{18}
$$

Thus fitting is an actual all-time finite-width conclusion under the hypotheses, with no interchange of width and infinite training time. It follows from the same argument that the full parameter trajectory has a finite endpoint at each fixed width. Indeed, (11) makes $s$ exactly the Euclidean arc length of the scaled parameter vector $(A/\sqrt n,W,w/\sqrt n)$. Finite length makes that vector Cauchy as $t\to\infty$. By continuity of the forward pass and (18), its limiting parameters fit the labels.

The derived Gram bound (18) starts at $T$. In particular, (6) gives only a zero bound at initialization because the exact readout is zero. A positive kernel gap on the preceding interval, if desired as a separate statement, requires another estimate. An exponential loss estimate valid for every $t\ge0$ nevertheless follows without that estimate:

$$
L(t)\le L_0e^{\rho T}e^{-\rho t},
\qquad \rho=\frac43k_*.
\tag{19}
$$

For $t\le T$, the right side is at least $L_0$; for $t\ge T$, use (18). The prefactor in (19) is material.

For completeness, smooth finite-dimensional gradient flow cannot develop a finite-time parameter explosion here. On any finite time interval, (11), energy dissipation, and Cauchy–Schwarz bound the displacement of the scaled parameter vector by $\sqrt{tL_0}$. A finite maximal existence time would therefore have a finite parameter limit, from which the locally Lipschitz vector field extends the solution. The finite-length conclusion above strengthens this finite-horizon continuation argument to an infinite-time endpoint.

## What uniformity in width requires

The constants in (16)–(18) depend on $\gamma,B_1,C,b,a,s_T,L_T$. Hence width-independent $\gamma,B_1,C,b$ and $\|W(0)\|_{\mathrm{op}}$ are not alone sufficient for the displayed uniform bound: $s_T$ must also be bounded uniformly.

A uniform drop time supplies that bound without an additional trajectory estimate:

$$
s_T
\le\sqrt{T\int_0^TD(t)\,dt}
=\sqrt{T(L_0-L_T)}
\le\sqrt{TL_0}.
\tag{20}
$$

For example, if fixed constants $T_*,\delta,A_0$ satisfy

$$
T\le T_*,
\qquad L_T\le L_0-\delta,
\qquad \|W(0)\|_{\mathrm{op}}\le A_0,
\qquad 0<\delta<L_0,
$$

and the other hypothesis constants are uniform in width, then

$$
b\ge Y-\sqrt{Y^2-3\delta}>0,\qquad
s_T\le\sqrt{T_*L_0},
$$

so (16)–(19) provide a width-independent positive tail gap and exponential rate. A direct uniform bound on $s_T$ can replace the uniform bound on $T$.

These are pathwise implications. If the protected-Gram, initial-norm, and finite-time loss-drop hypotheses hold together on a Gaussian event of a specified probability, the conclusions hold on that same event. This audit does not construct that event or prove the activation-class hypothesis that keeps $U^\top U/n$ protected for all time.

## The proposed activation satisfies the assumptions

For $0<\alpha<1$, let

$$
\phi_2(z)=\frac{z}{(1+z^2)^{\alpha/2}}.
$$

It is smooth and odd, with

$$
\phi_2'(z)
=\frac{1+(1-\alpha)z^2}{(1+z^2)^{1+\alpha/2}}>0,
$$

and

$$
\phi_2''(z)
=-\frac{\alpha z[3+(1-\alpha)z^2]}
{(1+z^2)^{2+\alpha/2}}.
$$

Thus its derivative is even and strictly decreasing for positive arguments. It tends to zero as $|z|\to\infty$, asymptotically like $(1-\alpha)|z|^{-\alpha}$. Nevertheless,

$$
\frac{\phi_2(R)}{\phi_2'(R)}
=\frac{R(1+R^2)}{1+(1-\alpha)R^2}
\le\frac{R}{1-\alpha}
\le\frac{1+R}{1-\alpha}
\qquad (R\ge0).
\tag{21}
$$

Hence (2) holds with $C=(1-\alpha)^{-1}$. This is a valid example with no uniform positive lower bound on the top derivative.

The ratio assumption is substantive. In particular, for $\phi_2=\tanh$ the ratio is $\sinh R\cosh R$, which grows exponentially and does not satisfy (2). The audited argument therefore establishes the stated protected-feature, sublinear-growth activation implication; it does not close the arbitrary-label tanh/tanh problem.

## Expanded audit of the complete protected-mass extension

The supervisor next explicitly authorized reading the complete same-study candidate `PROTECTED_MASS_EXTENSION.md`, including its protected geometry, Gaussian probability estimates, and uniform initial margin. All 709 lines were read. The checked source hash is

`665fafd050c8ebd31d074885d833dd1494e1f1ceb63af2acf5c2648e7cbf60e6`.

The hash was checked again after completing the mathematical audit and was unchanged. The candidate was not edited. No other new scientific input or numerical experiment was used.

Verdict for this source version: valid for its stated activation class and quantifiers. No mathematical correction is required. In particular, the earlier qualifications concerning a uniform loss-drop time and the early kernel gap are addressed by the candidate's final fractional-power section. The following records the substantive checks.

### Exact plateau geometry and all-time protection

The first activation is assumed $C^2$, bounded, and constant with distinct values $c_-$ and $c_+$ on the two tails outside $[-R_*,R_*]$. These hypotheses imply bounded first derivative: it is continuous on a compact interval and zero outside it.

For each sample $a$, the proposed vector $v$ exists in the input span and is perpendicular to $x_a$ while having nonzero projections on the other two inputs. Indeed, each forbidden orthogonality condition restricts that subspace to a proper hyperplane; otherwise the corresponding input would be parallel to $x_a$. This remains valid when the input span has dimension two, in which case the subspace has dimension one.

The centers $Mv\pm sx_a$, with $s>R_*+1$ and then sufficiently large $M$, have opposite plateau signs only in coordinate $a$. Small disjoint balls around this pair lie entirely in the protected set. These may be taken as ordinary balls in $\mathbb R^d$; equivalently one may use balls for the projected Gaussian on the input span and take their inverse images. Either interpretation gives strictly positive Gaussian probability. Their constant feature vectors differ by $(c_+-c_-)e_a$.

This proves positive definiteness of the protected population Gram for all allowed input triples. It does not assume that the input Gram is nonsingular. The argument also does not require the plateau values to be symmetric, the first activation to be odd, or its transition to be monotone.

Every protected first-weight row remains fixed under the actual coupled flow. All its three activation derivatives are zero. On a compact time interval, use the realized remaining factors as continuous time-dependent coefficients in that row's ODE. The constant row and the actual row solve the same locally Lipschitz nonautonomous ODE with the same initial condition, so they coincide. Dependence of those realized coefficients on the original coupled solution does not invalidate this uniqueness argument.

Therefore the empirical protected Gram is a lower bound for $U(t)^\top U(t)/n$ at every time, on an event determined only by the initial first matrix. This is exact dynamical protection, not a finite-time approximation.

### Protected-cell counts and their constant

For $N\sim\operatorname{Bin}(n,p)$ and $t=\log2$,

$$
\mathbb P\{N\le np/2\}
\le\exp\{np(t/2+e^{-t}-1)\}
\le e^{-np/8}.
$$

The exponential-moment sign and the numerical constant are correct: $(\log2)/2-1/2<-1/8$. If $p_*$ is the smallest of the six positive cell probabilities, a union bound yields the stated failure probability $6e^{-np_*/8}$ for the six lower counts.

For any vector $b\in\mathbb R^3$, select $a$ with $|b_a|\ge\|b\|/\sqrt3$. Only that pair of disjoint cells is used in the Gram estimate. Thus possible overlaps among cells chosen for different indices never produce double counting. On the count event,

$$
\begin{aligned}
b^\top Q_{\mathrm{fr},n}b
&\ge\frac{p_*}{2}\left[(b^\top h_a^+)^2+(b^\top h_a^-)^2\right]\\
&\ge\frac{p_*}{4}\left[b^\top(h_a^+-h_a^-)\right]^2\\
&\ge\frac{p_*|c_+-c_-|^2}{12}\|b\|^2.
\end{aligned}
$$

Hence the candidate's $\gamma=p_*|c_+-c_-|^2/12$ is valid. This event is independent of labels.

### The general finite-width theorem

Conditional on the protected first-matrix event, the upper preactivation rows are independent Gaussian vectors with covariance $Q(0)=U(0)^\top U(0)/n\succ0$. A $C^2$ scalar activation with positive derivative is a $C^1$ diffeomorphism onto its open image interval. Applied coordinatewise, it gives an absolutely continuous law on $\mathbb R^3$, supported on a product of open intervals. Therefore three independent feature rows are linearly independent almost surely. This proves a single initialization event on which $H(0)$ has rank three and $\dot L(0)<0$ for every nonzero label vector.

The event's universal label quantifier is justified deterministically by full rank. No uncountable union of label-dependent probability-one events is used.

The candidate's broader envelope condition is

$$
\int_1^\infty \frac{d(R)}{B(R)}\,dR=\infty,
$$

where $B(R)\ge1$ is the maximal activation magnitude on $[-R,R]$ and $d(R)>0$ is the minimum derivative there. For fixed width, its bound $R(s)=R_0+B_1\sqrt n\,s$ controls every upper preactivation. The coercivity estimate is

$$
\lambda_{\min}K\ge
\frac{\gamma m^2}{3}\left[\frac{d(R(s))}{B(R(s))}\right]^2.
$$

The exact mobility identity consequently gives

$$
-\frac{d\sqrt L}{ds}
\ge\frac{\sqrt\gamma\,m}{3}\frac{d(R(s))}{B(R(s))}.
$$

The factor $1/3$ and the change-of-variable factor $(B_1\sqrt n)^{-1}$ in the integrated inequality are correct. Divergence of the envelope integral forces finite remaining length. Since $d$ is positive on every bounded interval and $B$ is finite there, the resulting finite preactivation bound yields a positive tail kernel gap, exponential decay, and a finite fitting parameter endpoint.

This proves the candidate's all-time, finite-width claim on an event with probability at least $1-Ce^{-cn}$, common to all labels. The general envelope proof does depend on width in its constants, as the candidate states. The examples $\operatorname{asinh}$ and the fractional-power family satisfy all its assumptions: for an odd, increasing, unbounded activation concave on the positive half-line, the eventual envelope ratio is $\phi_2'/\phi_2$, whose integral is $\log\phi_2(R)$.

### Uniform Gaussian initial conditioning

For the fractional-power family, the conditional covariance is bounded by

$$
\gamma I_3\preceq Q(0)\preceq3B_1^2I_3.
$$

Let $a=\phi_2(1)>0$ and $0<\varepsilon\le\min\{1,a/(2\sqrt3)\}$. The derivative bound $\phi_2'\le1$ maps a preactivation $\varepsilon$-ball around $e_k$ into a feature $\varepsilon$-ball around $ae_k$. The conditional Gaussian density throughout each preactivation ball is at least

$$
(6\pi B_1^2)^{-3/2}
\exp[-(1+\varepsilon)^2/(2\gamma)].
$$

The determinant and inverse-covariance inequalities have the required directions. Multiplication by $4\pi\varepsilon^3/3$ gives precisely the candidate's positive constant $p_H$.

Applying the same binomial bound conditionally on the first matrix gives at least $np_H/2$ rows in each ball, except with conditional probability at most $3e^{-np_H/8}$. For a unit coefficient vector, the selected coordinate ball gives a feature inner product of magnitude at least $a/(2\sqrt3)$. Consequently

$$
\frac{H(0)^\top H(0)}n\succeq\eta I_3,\qquad
\eta=\frac{p_Ha^2}{24}.
$$

The middle-matrix norm estimate is also correct. Two $1/4$-nets of size at most $9^n$ detect a bilinear form of magnitude at least half the operator norm. For normalized Gaussian entries, each fixed bilinear form has variance $1/n$. Thus

$$
\mathbb P\{\|W(0)\|_{\mathrm{op}}>8\}
\le2e^{(2\log9-8)n}\le2e^{-3n}.
$$

No independence between this event and the feature-count event is needed. Their failures may be combined by a union bound. For example, the total exceptional probability is bounded by

$$
6e^{-np_*/8}+3e^{-np_H/8}+2e^{-3n}.
$$

All three events are independent of the labels.

### The uniform loss-drop time is proved, not assumed

Let $D_1=\|\phi_1'\|_\infty$, $B_0=8$, and $C_H=\sqrt3(B_1+B_0D_1)$. Energy gives metric displacement at most $\sqrt{tL_0}$. The exact difference formula

$$
Z(t)-Z(0)=[W(t)-W(0)]U(t)+W(0)[U(t)-U(0)]
$$

and $\|X\|_{\mathrm{op}}\le\sqrt3$ imply

$$
\frac{\|H(t)-H(0)\|_F}{\sqrt n}
\le C_H\sqrt{tL_0}.
$$

This uses only bounded first activations, the two activation Lipschitz constants, and the initial middle operator norm. No width-dependent parameter Hessian bound or bound on the largest preactivation is hidden in this step.

For nonzero labels, the choice

$$
T=\frac{\eta}{4C_H^2L_0}
$$

makes the normalized feature perturbation at most $\sqrt\eta/2$ throughout $[0,T]$. The smallest singular value inequality therefore gives $H(t)^\top H(t)/n\succeq(\eta/4)I_3$ on that interval. It follows that

$$
L(T)\le L_0e^{-\eta T/3},\qquad
\|f(t)\|\ge m:=\|y\|(1-e^{-\eta T/6})>0
\quad(t\ge T).
$$

All factors in these two exponents are correct for the mean-square loss. Also,

$$
\|W(T)\|_{\mathrm{op}}
\le B_0+\sqrt{TL_0}
=B_0+\frac{\sqrt\eta}{2C_H}=:B_*.
$$

The time $T$, positive margin $m$, and norm $B_*$ are deterministic once the fixed labels, inputs, and activations are specified; they do not depend on width or on the realized initialization inside the event. This supplies the additional hypothesis required by the initial core audit.

### Uniform tail length, learning statement, and remaining scope

The candidate uses the stronger fractional-power ratio $\phi_2(R)/\phi_2'(R)\le R/(1-\alpha_0)$, obtaining

$$
K\succeq
\frac{\gamma(1-\alpha_0)^2m^2}{9B_1^2\|W\|_{\mathrm{op}}^2}I_3
\quad(t\ge T).
$$

Division by $\|W\|_{\mathrm{op}}$ is legitimate here: if $W=0$, oddness gives $H=0$ and $f=0$, contradicting the permanent positive prediction margin. Its arc-length calculation then gives exactly

$$
C_*=\frac{3\sqrt3B_1}{(1-\alpha_0)\sqrt\gamma},
\qquad
s(t)\le B_*\left[\exp\!\left(\frac{C_*\sqrt{L_0}}m\right)-1\right]=S_*.
$$

Substituting $B_*+S_*$ back into the kernel estimate yields the stated width-independent tail gap and exponential rate. Together with the initial readout gap $\eta/4$, this also supplies a width-independent kernel gap on the entire physical-time half-line for each fixed nonzero label vector.

The claimed middle-layer motion certificate checks as well:

$$
\ddot W_{i,:}(0)=
\frac{4}{9n}(H_{i,:}(0)y)
\sum_a y_a\phi_2'(Z_{ia}(0))U_{:,a}(0)^\top.
$$

The protected feature Gram makes the displayed linear combination nonzero for every nonzero $y$, and full rank of $H(0)$ makes its prefactor nonzero for at least one row. Thus the middle matrix really moves at finite width. The candidate correctly does not infer a width-uniform feature-motion lower bound or universal first-layer motion from this fact.

Finally, the scope exclusions are accurate. Bounded increasing upper activations cannot satisfy the envelope integral condition, and nonconstant analytic first activations cannot have exact plateau intervals. The artificial frozen-$Q=I_3$ conservation identity stated in the closing discussion has the right normalization, and the candidate correctly retains both the actual correlated $Q$ term and $W\dot U$ when returning to the trained model. No Gaussian tanh/tanh theorem or approximation-by-plateaus argument is being smuggled into the proved class.
