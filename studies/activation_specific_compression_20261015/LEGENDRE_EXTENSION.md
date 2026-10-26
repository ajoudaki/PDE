# Conditional Legendre compression without a small-label hypothesis

Status: complete conditional argument, checked by its author; the required
activation-specific carrier estimate is **not proved here**. This is a new
physical-time Legendre construction with a predetermined terminal fitting phase.
It does not establish that the paper's unchanged residual-clock closure fits
arbitrary labels at every order.

Scope: a fresh scoped attempt using only `paper/compact_legendre.tex`,
`paper/compact_fitting.tex`, the model setup in `paper/main.tex`, the projection
and signed-comparison portions of `docs/08b-trajectory-compression.qmd`, and
`docs/notation.qmd`. No other study or agent result was read. This note uses
the rigorous-proof and canonical-notation skills, including the neural-network
reference, and Part 1 of the research workflow.

The mechanism is to compare on a deterministic interval of length $O(\log n)$,
where an integrated defect suffices, and then fit with a frozen feature model.
Signed gradient stability depends on integrated residual, not interval length.
Consequently a carrier cap $M_n=o(\log n)$ gives an amplification $n^{o(1)}$
and a moving-state count $n^{5/4+o(1)}$. Arbitrary fixed labels affect constants
but do not need to satisfy a smallness condition.

## Model and explicit assumptions

There are $m$ fixed samples $v_a=x_a/\sqrt d\in\mathbb R^d$,
$\|v_a\|_2=1$, with labels $y_a\in\mathbb R$. Width is $n$, there are two
hidden layers, and

\[
 z_a^{(1)}=W^{(1)}v_a,\quad h_a^{(1)}=\phi_1(z_a^{(1)}),\quad
 z_a^{(2)}=W^{(2)}h_a^{(1)},\quad h_a^{(2)}=\phi_2(z_a^{(2)}),\quad
 f_a=n^{-1}w^\top h_a^{(2)}.
\]

Set $r_a=f_a-y_a$, $\rho=\|r\|_2/\sqrt m$, and

\[
 \delta_a^{(2)}=\phi_2'(z_a^{(2)})\odot w,\qquad
 \delta_a^{(1)}=\phi_1'(z_a^{(1)})\odot W^{(2)\top}\delta_a^{(2)}.
\]

The dense physical-time flow is

\[
\begin{aligned}
 \dot W^{(1)}&=-\frac2m\sum_a r_a\delta_a^{(1)}v_a^\top,\\
 \dot W^{(2)}&=-\frac2{mn}\sum_a r_a\delta_a^{(2)}h_a^{(1)\top},\\
 \dot w&=-\frac2m\sum_a r_a h_a^{(2)}.
\end{aligned}
\tag{1}
\]

The loss is $m^{-1}\sum_a r_a^2$; the block mobilities are (n,1,n).
The initialized readout is exactly zero. Gaussian first/middle weights have
the distributions in the paper, but the following result is deterministic
conditional on a realized dense path.

Suppose $\phi_1,\phi_2\in C^2(\mathbb R)$ and, for fixed finite numbers
$b,s,t_2$,

\[
 |\phi_\ell(0)|\le b,\quad |\phi_\ell'|\le s,\quad
 |\phi_\ell''|\le t_2\quad(\ell=1,2).
\tag{2}
\]

Let $Y=\|y\|_2/\sqrt m>0$. Assume the dense path is global and satisfies,
for all $t\ge0$,

\[
 \frac{\|W^{(1)}(t)\|_{\rm op}}{\sqrt n},\quad
 \|W^{(2)}(t)\|_{\rm op},\quad
 \frac{\|w(t)\|_2}{\sqrt n}\le B,
 \qquad \rho_D(t)\le Ye^{-\kappa t},
\tag{3}
\]

where $B,\kappa>0$ are independent of width. Here and below the subscript
$D$ denotes dense training. For a chosen deterministic horizon $T\ge0$,
assume the **dense training-carrier** bound

\[
 \max_{0\le t\le T,\,a,i}
 \left\{|w_i(t)|,
 |(W^{(2)}(t)^\top\delta_{D,a}^{(2)}(t))_i|\right\}\le M.
\tag{4}
\]

No closure carrier or passive-query carrier is assumed bounded coordinatewise.
The number $M$ used to choose the model order must be a prescribed
deterministic upper envelope, not the maximum measured after observing a future
dense trajectory.

For the fitting phase assume at time $T$ either:

* the top-feature Gram 
  $H_D^\top H_D/(mn)\succeq\lambda I_m$, where
  $H_D=[h_{D,1}^{(2)},\ldots,h_{D,m}^{(2)}]$; or
* the full mobility tangent Gram $\Gamma_D\succeq\lambda I_m$.

Here $\lambda>0$ is independent of width. To define the latter precisely,
use Euclidean mobility coordinates

\[
 \theta=(W^{(1)}/\sqrt n,\ W^{(2)},\ w/\sqrt n),
 \quad F(\theta)=(f_1,\ldots,f_m),\quad
 \langle u,v\rangle_m=m^{-1}u^\top v.
\]

The Jacobian $J=DF$ maps parameter space to this sample Hilbert space, and
$\Gamma=JJ^*$ is represented in ordinary sample coordinates by the matrix
$m^{-1}(\langle\nabla_\theta f_a,\nabla_\theta f_b\rangle)_{ab}$.

All constants denoted $C$ below depend only on
$b,s,t_2,B,Y,\kappa$, and, in the fitting conclusion, $\lambda$.
They do not depend on (n,T,q,M). The explicit factors carrying the latter
dependencies are retained. (m,d) are fixed; no orthogonality is needed for this
conditional theorem.

## Autonomous approximation up to the predetermined switch

Fix an integer $q\ge1$. Store 
$\widehat W^{(1)},\widehat w\$, a clock $\tau\$, and
$\bar h_{a,j}^{(1)},\bar\delta_{a,j}^{(2)}\in\mathbb R^n$ for
$a=1,\ldots,m$, $j=0,\ldots,q-1$. The initialized middle mixer
$W_0^{(2)}$ is fixed. Reconstruct

\[
 \widehat W^{(2)}=W_0^{(2)}-
 \frac2{mn\tau}\sum_{a,j<q}(2j+1)
 \bar\delta_{a,j}^{(2)}\bar h_{a,j}^{(1)\top}.
\tag{5}
\]

Compute all hatted forward features, backward responses and residuals from
these parameters. Before the timer reaches $\tau=1+T$, evolve

\[
\begin{aligned}
 \dot{\widehat W}^{(1)}&=-\frac2m\sum_a
       \widehat r_a\widehat\delta_a^{(1)}v_a^\top,
 &\dot{\widehat w}&=-\frac2m\sum_a\widehat r_a\widehat h_a^{(2)},
 &\dot\tau&=1,\\
 \dot{\bar h}_{a,j}^{(1)}
 &=\widehat h_a^{(1)}-\frac1\tau
 \left(j\bar h_{a,j}^{(1)}+\sum_{i<j}(2i+1)\bar h_{a,i}^{(1)}\right),\\
 \dot{\bar\delta}_{a,j}^{(2)}
 &=\widehat r_a\widehat\delta_a^{(2)}-\frac1\tau
 \left(j\bar\delta_{a,j}^{(2)}+\sum_{i<j}(2i+1)\bar\delta_{a,i}^{(2)}\right).
\end{aligned}
\tag{6}
\]

Initialization is

\[
 \tau=1,\quad \widehat W^{(1)}=W_0^{(1)},\quad\widehat w=0,
 \quad\bar h_{a,0}^{(1)}=h_{0,a}^{(1)},
\]

with all other moments zero. This uses only initial weights and initial
training features. It is a physical-time Legendre system: unlike the paper's
residual clock, the clock speed is one and the backward history includes the
unscaled residual. The equations divide by neither a residual nor its norm.

For any $T<\infty$ the system is a finite locally Lipschitz ODE on
$\tau>0$ until possible state escape. The estimates below exclude escape
under the stated order conditions.

## Finite-time comparison theorem

There are constants $C_0,C_1,C_2>0$, with the dependence specified above,
such that, with

\[
 A=1+T,\qquad \mathcal A=\exp\{C_0(1+M)\},
 \qquad E_q=\frac{C_1\mathcal A A^2(1+M)}{q^2},
\tag{7}
\]

the conditions

\[
 q\ge C_2\mathcal A A\sqrt T(1+M),\qquad
 E_q<\frac1{2(1+J_*T)}
\tag{8}
\]

imply that (5)--(6) exists through $T$ and

\[
 \sup_{0\le t\le T}\|\widehat\theta(t)-\theta_D(t)\|_2\le E_q,
 \qquad
 \sup_{0\le t\le T,\,\|v\|=1}
 |\widehat f(t,v)-f_D(t,v)|\le J_*E_q.
\tag{9}
\]

Here $J_*$ is the explicit width-independent prediction-Jacobian bound
defined next. In particular no fitting or exponential residual assumption is
made for the closure during this comparison.

### Tube estimates and the signed coefficient

Write $e=\|\widehat\theta-\theta_D\|_2$. On the tube $e\le1$, put

\[
 B_+=B+1,\quad H_1=b+sB_+,\quad H_2=b+sB_+H_1,
 \quad D_2=sB_+,\quad D_1=sB_+D_2,
 \quad J_*=(D_1^2+D_2^2H_1^2+H_2^2)^{1/2}.
\tag{10}
\]

All segments between dense and closure parameters satisfy these same caps:
operator/readout balls are convex and the feature bounds follow by forward
recursion. At every unit-norm query the gradient blocks are

\[
 \frac{\delta^{(1)}v^\top}{\sqrt n},\qquad
 \frac{\delta^{(2)}h^{(1)\top}}n,\qquad
 \frac{h^{(2)}}{\sqrt n}.
\tag{11}
\]

Their squared Frobenius/Euclidean norms sum to at most $J_*^2$.
Therefore forward outputs are $J_*$-Lipschitz on such segments, uniformly
over the sphere, and $\|J\|\le J_*$.

Forward subtraction gives, in neuron RMS,

\[
 \|\widehat z^{(1)}-z_D^{(1)}\|/\sqrt n\le e,\qquad
 \|\widehat h^{(1)}-h_D^{(1)}\|/\sqrt n\le se,
\]
\[
 \|\widehat z^{(2)}-z_D^{(2)}\|/\sqrt n\le Z_2e,
 \qquad Z_2=H_1+B_+s.
\tag{12}
\]

At a training input, anchor gate differences at the dense carriers:

\[
 \widehat\delta^{(2)}-\delta_D^{(2)}
 =\phi_2'(\widehat z^{(2)})\odot(\widehat w-w_D)
  +[\phi_2'(\widehat z^{(2)})-\phi_2'(z_D^{(2)})]\odot w_D.
\]

Its RMS is at most $(s+t_2MZ_2)e$. For the first response, first subtract
$W^{(2)\top}\delta^{(2)}$; its RMS discrepancy is at most
$[B_+(s+t_2MZ_2)+D_2]e$. Multiplication by the first gate and subtraction
of that gate against the dense first carrier give

\[
 \|\widehat\delta^{(1)}-\delta_D^{(1)}\|/\sqrt n
 \le\{s[B_+(s+t_2MZ_2)+D_2]+t_2M\}e.
\tag{13}
\]

Subtract the three blocks in (11), writing the middle difference as

\[
 (\widehat\delta^{(2)}-\delta_D^{(2)})\widehat h^{(1)\top}/n
 +\delta_D^{(2)}(\widehat h^{(1)}-h_D^{(1)})^\top/n.
\]

Equations (12)--(13) imply

\[
 \|\nabla f_a(\theta_D+\eta d)-\nabla f_a(\theta_D)\|_2
 \le K\eta\|d\|_2,\qquad K\le C(1+M),\quad0\le\eta\le1.
\tag{14}
\]

Only the dense carriers in (4) were used. Segment integration gives the two
hypotheses of the signed-comparison lemma:

\[
 \|F(\widehat\theta)-F(\theta_D)-J_Dd\|_m\le Ke^2/2,
 \qquad \|(\widehat J-J_D)d\|_m\le Ke^2.
\tag{15}
\]

### The exact defect and its integrated estimate

Let $p_j^A(\xi)=P_j(2\xi/A-1)$ and let $\Pi_q^A$ be the $L^2([0,A])$
projection onto polynomials of degree less than $q$. Define the proof-only
histories by $h_a(1+t)=\widehat h_a^{(1)}(t)$ and
$b_a(1+t)=\widehat r_a(t)\widehat\delta_a^{(2)}(t)$; on ([0,1]) use
$h_a=h_{0,a}^{(1)}$, $b_a=0$. The histories are continuous at the join
because $w(0)=0$. Their Legendre moments solve (6). Differentiating the
projected bilinear pairing in (5) gives exactly

\[
 \dot{\widehat W}^{(2)}
 =-\frac2{mn}\sum_a\widehat r_a\widehat\delta_a^{(2)}
                      \widehat h_a^{(1)\top}+\mathcal E,
 \quad
 \mathcal E=\frac2{mn}\sum_a e_{b,a}e_{h,a}^\top,
\tag{16}
\]

where $e_g=g(1+t)-(\Pi_q^{1+t}g)(1+t)$. Indeed differentiation of the
pairing of two projected histories equals the full endpoint product minus
the product of endpoint errors: the remaining interior terms cancel by
orthogonality. There is no residual factor outside the endpoint errors in
(16), because the clock is physical time.

For vector histories indexed by training sample, write their aggregate
$L^2$ norm as

\[
 \|g\|_{L^2,\mathrm{agg}}^2
 =\frac1{mn}\sum_a\int_0^A\|g_a(\xi)\|_2^2\,d\xi.
\]

The projection facts needed here, with their normalizations, are

\[
 \|(I-\Pi_q^A)g\|_{L^2,\mathrm{agg}}
 \le\frac A{2q}\|g'\|_{L^2,\mathrm{agg}},\qquad
 \frac d{dA}\|(I-\Pi_q^A)g\|_{L^2,\mathrm{agg}}^2
 =\frac1{mn}\sum_a\|e_{g,a}\|_2^2.
\tag{17}
\]

The first follows by expanding in shifted Legendre modes and using
$-[\xi(A-\xi)p_j']'=j(j+1)p_j$, weighted Bessel inequality, and
$\xi(A-\xi)\le A^2/4$. The second follows by differentiating the squared
projection error; the interior term vanishes because the derivative of the
projected polynomial still has degree less than $q$. These arguments apply
componentwise, and finite sums give the displayed aggregate version.

Stop the comparison at $e=\eta_T\$, where
$\eta_T=(1+J_*T)^{-1}\$. On any stopped interval,

\[
 \int\widehat\rho\,dt\le Y/\kappa+J_*T\eta_T\le Y/\kappa+1,
 \quad \widehat\rho\le Y+J_*.
\tag{18}
\]

The first-layer update has no defect. Thus

\[
 \|\partial_t\widehat h_a^{(1)}\|_2/\sqrt n
 \le2sD_1\widehat\rho,
\]

and its squared derivative integral is bounded by
$4s^2D_1^2(Y+J_*)(Y/\kappa+1)$. Consequently its projection tail at
any stopped horizon is at most $C_h A/q$, with $C_h$ width-independent.

For the dense backward history use $b_{D,a}=r_{D,a}\delta_{D,a}^{(2)}$
and the same zero prefix. The dense residual equation is
$\dot r_D=-2\Gamma_Dr_D$, so
$\|\dot r_D\|_m\le2J_*^2\rho_D$. Directly from (1),

\[
 \|\dot w_D\|_2/\sqrt n\le2H_2\rho_D,
 \qquad
 \|\dot z_{D,a}^{(2)}\|_2/\sqrt n
 \le V_z\rho_D,
 \quad V_z=2(D_2H_1^2+B_+sD_1).
\]

Differentiating $\delta_D^{(2)}=\phi_2'(z_D^{(2)})\odot w_D$ therefore gives

\[
 \|\dot\delta_{D,a}^{(2)}\|_2/\sqrt n
 \le(2sH_2+t_2MV_z)\rho_D.
\]

The product rule and $\rho_D\le Y$ yield

\[
 \|\dot b_D\|_{\mathrm{agg}}
 \le[2D_2J_*^2+Y(2sH_2+t_2MV_z)]\rho_D
 \le C(1+M)\rho_D.
\tag{19}
\]

Since $\int_0^\infty\rho_D^2\,dt\le Y^2/(2\kappa)$, its tail is
at most $C_bA(1+M)/q$. Finally, subtracting
$\widehat r_a\widehat\delta_a^{(2)}-r_{D,a}\delta_{D,a}^{(2)}$ and using
(12)--(14) gives

\[
 \|b-b_D\|_{L^2,\mathrm{agg}}
 \le C(1+M)\sqrt T\,\sup_{u\le T}e(u).
\tag{20}
\]

Projection contraction and the triangle inequality bound the closure backward
tail by the sum of (19)'s tail and (20). Both history tails vanish at $A=1$.
Cauchy--Schwarz in samples and then physical time, together with the second
identity in (17), now gives, on each stopped horizon,

\[
\begin{aligned}
 \mathcal D_T:=\int_0^T\|\mathcal E(t)\|_F\,dt
 &\le2\|(I-\Pi_q^A)h\|_{L^2,\mathrm{agg}}
          \|(I-\Pi_q^A)b\|_{L^2,\mathrm{agg}}\\
 &\le \frac{C A^2(1+M)}{q^2}
       +\frac{C A\sqrt T(1+M)}q\sup_{t\le T}e(t).
\end{aligned}
\tag{21}
\]

The crucial two-layer fact is that the forward history in (21) is the first
hidden feature; its time derivative receives no compression defect.

### Closing the comparison

In mobility coordinates, the hatted parameters satisfy
$\dot{\widehat\theta}=-2\widehat J^*\widehat r+(0,\mathcal E,0)$.
For $d=\widehat\theta-\theta_D$, direct subtraction using (15) gives

\[
 \frac12\partial_t\|d\|_2^2
 \le K(\rho_D+3\widehat\rho)\|d\|_2^2
       +\|d\|_2\|\mathcal E\|_F.
\]

Apply an integrating factor to $(\|d\|_2^2+\epsilon^2)^{1/2}$ and send
$\epsilon\downarrow0$. Since $d(0)=0$, (18) implies

\[
 \sup_{t\le T}e(t)
 \le\mathcal D_T\exp\{K(4Y/\kappa+3)\}
 \le\mathcal A\mathcal D_T.
\tag{22}
\]

Choose $C_0,C_2$ so the second term of (21), after multiplication by
$\mathcal A$, has coefficient at most (1/2). Then (22) yields (7)--(9).
The strict second condition in (8) excludes the stopping boundary. On the
stopped tube the moment integral formulas bound every moment by a finite
number at fixed (n,q,T), and 
$1\le\tau\le1+T$; hence local ODE continuation excludes a prior finite-time
escape. This completes the finite-time proof.

## Terminal fitting and the all-time bound

The timer threshold is fixed at initialization. When it is reached, freeze
the first-layer weights, Legendre moments, and reconstructed middle mixer.
The construction is an autonomous hybrid system: the phase is part of its
state; the switch rule and equations are fixed initially; all switch data are
computed from the current compressed state. No dense trajectory value is
read at the switch.

### If the top-feature Gram is bounded below

Keep the ordinary network output and continue only

\[
 \dot{\widehat w}=-\frac2m\sum_a\widehat r_a\widehat h_a^{(2)}(T).
\tag{23}
\]

By (12), the operator norm of the difference between the normalized top-feature
matrices is at most $sZ_2E_q$. If
$sZ_2E_q\le\sqrt\lambda/2$, the smallest singular value of
$\widehat H/\sqrt{mn}$ is at least $\sqrt\lambda/2$. Thus its Gram is at
least $\lambda I_m/4$, and

\[
 \widehat\rho(t)\le\widehat\rho(T)e^{-\lambda(t-T)/2},\quad t\ge T.
\]

The readout increment satisfies

\[
 \sup_{t\ge T}\|\widehat w(t)-\widehat w(T)\|_2/\sqrt n
 \le\frac{4H_2}{\lambda}\widehat\rho(T).
\tag{24}
\]

Hence the prediction moves by at most
$4H_2^2\widehat\rho(T)/\lambda$, uniformly over the sphere. This version
continues to output an ordinary two-hidden-layer network and fits exactly.

### If only the full tangent Gram is bounded below

Freeze also the readout at the switch and call the resulting prediction
$f_T(v)$. Define its fixed tangent kernel

\[
 k_T(v,u)=\langle\nabla_\theta f_T(v),\nabla_\theta f_T(u)\rangle,
 \qquad K_T=(k_T(v_a,v_b))_{ab}.
\]

Retain $\alpha\in\mathbb R^m$, initially zero, and after the switch evolve

\[
 \dot\alpha=-\frac2m[r_T+K_T\alpha],\qquad
 f_{\rm app}(t,v)=f_T(v)+\sum_a\alpha_a(t)k_T(v,v_a).
\tag{25}
\]

This terminal predictor is a linear combination of network tangent features;
it is not asserted to be a forward pass of the original nonlinear network.
Its definition is explicit and autonomous. Before the switch set
$\alpha=0$ and use the Legendre output.

By (14), $\|\widehat J-J_D\|\le KE_q$. If
$KE_q\le\sqrt\lambda/2$, singular-value perturbation gives
$K_T/m\succeq\lambda I_m/4$. Its residual is
$r(t)=e^{-2K_T(t-T)/m}r_T$, so it fits and has a limit. Moreover

\[
 \|\alpha(t)\|_2
 \le\frac4{m\lambda}\|r_T\|_2,
 \qquad
 \sup_{t\ge T,\,\|v\|=1}|f_{\rm app}(t,v)-f_T(v)|
 \le\frac{4J_*^2}{\lambda}\widehat\rho(T).
\tag{26}
\]

The first inequality follows from
$\alpha=-K_T^{-1}(I-e^{-2K_T(t-T)/m})r_T$; the multiplier has operator
norm at most $\|K_T^{-1}\|\$. For the second, each
$|k_T(v,v_a)|\le J_*^2$, so the Euclidean norm of the vector of kernel
values is at most $\sqrt mJ_*^2$.

The kernel does not require storing $n^2$ tangent-feature entries. Formula
(11) gives the explicit contraction

\[
 k_T(v,u)=
 \frac{\delta^{(1)}(v)^\top\delta^{(1)}(u)}n(v^\top u)
 +\frac{\delta^{(2)}(v)^\top\delta^{(2)}(u)}n
       \frac{h^{(1)}(v)^\top h^{(1)}(u)}n
 +\frac{h^{(2)}(v)^\top h^{(2)}(u)}n.
\tag{27}
\]

All quantities are evaluated in the frozen compressed network. Training
features can be recomputed or retained in (O(mn)) additional coordinates;
$K_T$ takes $m^2$ entries if retained.

### Uniform comparison, including the fitted endpoint

Dense gradient flow has speed at most $2J_*\rho_D$ in mobility norm.
Integrating this and using the sphere Jacobian bound shows that dense
parameters have limits and

\[
 \sup_{t\ge T,\,\|v\|=1}|f_D(t,v)-f_D(T,v)|
 \le\frac{2J_*^2Y}{\kappa}e^{-\kappa T}.
\tag{28}
\]

Also $\widehat\rho(T)\le Ye^{-\kappa T}+J_*E_q$.
Combining (9), (24) or (26), and (28), gives for either terminal phase

\[
 \sup_{t\in[0,\infty],\,\|v\|=1}
 |f_{\rm app}(t,v)-f_D(t,v)|
 \le C\left(E_q+e^{-\kappa T}\right).
\tag{29}
\]

Every endpoint exists; both predictors fit the training labels. Constants
include $Y$ and are finite for arbitrary fixed labels. The case $Y=0$
has the stationary zero predictor and needs no construction.

## Width, storage, and the remaining scientific gap

Suppose (2)--(4) and the required terminal Gram bound hold, on events of the
desired confidence, with fixed $B,Y,\kappa,\lambda$ and a prescribed envelope
$M_n=o(\log n)$. Choose

\[
 T_n=\kappa^{-1}\log n,\qquad
 q_n=\left\lceil
 C n^{1/4}e^{C(1+M_n)}(1+M_n)[\log(en)]^4
 \right\rceil.
\tag{30}
\]

Increasing $C$ if necessary, all absorption, stopping and Gram conditions
hold for sufficiently large width. Indeed $\mathcal A=n^{o(1)}$, so the
absorption threshold in (8) is $n^{o(1)}$, whereas $q_n=n^{1/4+o(1)}$.
The error in (7) is at most $C/[\sqrt n\log(en)^3]$ eventually; the dense
tail $n^{-1}$ is smaller. Thus

\[
 \sup_{t\in[0,\infty],\,\|x\|=\sqrt d}
 |f_{\rm app}(t,x)-f_D(t,x)|
 \le\frac{C}{\sqrt n[\log(en)]^3}.
\tag{31}
\]

The moving state before the switch has

\[
 nd+n+1+2mnq
\]

real coordinates, plus one phase flag and $m$ coordinates if terminal
tangent fitting is used. It is $n^{5/4+o(1)}=o(n^2)$ for fixed (m,d).
The initialized middle mixer costs **$n^2$ additional fixed coordinates**;
the construction does not claim subquadratic total storage. Initial data cost
(md+m), optional terminal arrays cost $O(mn+m^2)$, and the Legendre mode
coefficients are explicit integers, computable from (O(q)) storage. The
reconstructed middle matrix can be applied as the initialized mixer plus
rank-one moment factors, so it need not be retained as a second dense matrix.
Frozen moments after the switch remain counted in retained storage; freezing
does not erase their cost. Neither arithmetic complexity nor finite precision
is certified by this coordinate count.

For the pair

\[
 \phi_1(z)=c\int_0^z e^{-e^{u^4}}\,du,\qquad
 \phi_2(z)=\frac z{(1+z^2)^{1/4}},
\]

the real regularity assumption (2) is directly valid for fixed $c>0$.
For example

\[
 \phi_1'(z)=ce^{-e^{z^4}},\qquad
 \phi_1''(z)=-4cz^3e^{z^4}e^{-e^{z^4}},
\]

are bounded by continuity and their vanishing limits at infinity; and

\[
 \phi_2'(z)=(1+z^2/2)(1+z^2)^{-5/4},\qquad
 \phi_2''(z)=-\frac{z(6+z^2)}4(1+z^2)^{-9/4}
\]

are bounded. No bounded holomorphic strip is used in this construction.
In particular the superflat activation's failure to meet that paper hypothesis
does not itself obstruct this real-time argument.

What remains external to this note is proving (3), the terminal feature/full
tangent gap, and, most decisively for the stated rate, the carrier envelope
(4) with $M_n=o(\log n)$ for the original Gaussian flow and arbitrary fixed
labels. A coordinate estimate $M_n\lesssim\sqrt{\log n}\$ would suffice.
A merely RMS estimate gives at best $M_n\lesssim\sqrt n$; substituting it
into (30) destroys the compression conclusion. This note does not identify
that unproved carrier estimate with a theorem.

For the unchanged residual-clock closure, dense coercivity alone does not
repair the paper's proof: its pointwise defect is bounded by
$C(Y)\widehat\rho$, and a large (C(Y)) need not preserve residual decay.
Small integrated forcing is enough for the finite-time comparison above,
but does not by itself prove the same closure's exponential decay for every
physical time. This is the reason for the explicit predetermined terminal
phase. Failure of that unchanged proof is not a no-go result for compression.

## Check record

Author check: derived all normalization factors in (5)--(6), (11), (16),
(21), and (27) from the canonical mobility coordinates; checked the zero
readout prefix, local ODE continuation, absorption margin, singular-value
conditions, fitted limits, coefficient provenance, and retained mixer count.
No numerical experiment was run. This is not a fresh independent review or
promotion approval.

Source hashes at reading:

* `paper/compact_legendre.tex`:
  `862aa37139ad9af67ac04b52949f838031e91077021b2da9060244d36ab4e0f9`.
* `paper/compact_fitting.tex`:
  `6efe077759c846c4b3d79f999c37d2d1478bae549d49fc9666837efbf9f1a01f`.
* `paper/main.tex` (model setup used):
  `a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6`.
* `docs/08b-trajectory-compression.qmd` (projection/signed comparison used):
  `4b18d60c47f760e91d0077182b56c97484697753937c814d64264d52df2d03aa`.
* `docs/notation.qmd`:
  `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023`.
