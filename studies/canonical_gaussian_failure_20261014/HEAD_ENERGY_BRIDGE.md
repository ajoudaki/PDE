# Quantitative reservoir mass versus normalized head energy

The normalized-energy argument below removes the maximum-head hypothesis under an additional quantitative condition on endpoint-reservoir success probabilities. A disjoint-time argument gives the sufficient condition:
\[
 \sum_{k=1}^{\infty}(T_k-T_{k-1})p(T_k,\varepsilon)=\infty
\]
along a suitable geometric sequence of horizons, for every fixed reservoir confidence error \(\varepsilon>0\). Under this condition the canonical probability of a fixed positive terminal loss floor tends to zero without any bound on the readout norms.

The available reservoir theorems assert \(p(T,\varepsilon)>0\) at each fixed horizon but do not supply this condition. An explicit finite-energy stopped-head construction shows why positive probability at every finite horizon, even together with tight normalized readout moments of every fixed order, cannot replace it. The report proves this obstruction to an inference from the stated estimates; it does not construct a canonical-network counterexample.

The inputs are the assignment, the author's preceding reports, and the complete same-study reports BOUNDED_HEAD_CANONICAL_EXCLUSION.md and CONSTANT_FEATURE_RESERVOIR.md. No experiments or other studies are used.

## Canonical identities and the exact available energy budget

Retain the scope of the same-study exclusion: three orthogonal unit inputs and bounded nonconstant strip-holomorphic activations with the stated bounded derivatives. Let
\[
 m=3,\qquad \kappa=2/m,\qquad
 f(t)=\frac1n\sum_{i=1}^n w_i(t)h_i(t),\qquad
 h_i(t)=\Phi_2(z_i(t)),\qquad r(t)=f(t)-y,
\]
where \(\Phi_2\) applies \(\phi_2\) coordinatewise. The loss is
\(\mathcal L_n(t)=\|r(t)\|^2/m\), and every head starts at zero.
Write
\[
 Y=\|y\|>0,\qquad L_0=Y^2/m,\qquad
 \Delta=\sup\phi_2-\inf\phi_2>0.
\]
The case \(y=0\) is already fitted.

The canonical head equation and gradient-flow energy identity give
\[
 \dot w_i=-\kappa r^\top h_i,\qquad
 \frac1n\sum_i\int_0^\infty\dot w_i(t)^2\,dt\le L_0.       \tag{1}
\]
Let \(I\) be uniform on \(\{1,\ldots,n\}\), independently of initialization. Conditional on the entire network trajectory,
\[
 \mathbb E_I\int_0^\infty \dot w_I(t)^2\,dt\le L_0.
\]
Exchangeability gives the same unconditional bound for any predetermined row, for example
\[
 \mathbb E\int_0^\infty\dot w_1(t)^2\,dt\le L_0.           \tag{2}
\]
Neither assertion provides a uniform bound on every head.

Define the normalized squared readout norm
\[
 B_n(t)=\frac1n\sum_i w_i(t)^2.
\]
Cauchy--Schwarz and (1) imply
\[
 B_n(t)\le tL_0.                                         \tag{3}
\]
The exact additional balance is
\[
 \dot B_n=-2\kappa[\|r\|^2+y^\top r].
\]
Thus for every \(0\le s<t\),
\[
 y^\top\int_s^t r(u)\,du
   =-\int_s^t\|r(u)\|^2\,du
                 -\frac{B_n(t)-B_n(s)}{2\kappa}.         \tag{4}
\]
All of (1), (3), and (4) also hold for a top-row cavity retaining the denominator \(n\), with the sums over retained heads. Its initial loss is still \(L_0\).

## A quantitative finite-block reservoir certificate

Fix a floor \(0<\delta\le L_0\). For a cavity trajectory, write its residual and normalized squared head norm as \(\bar r,\bar B\).
Suppose its loss is at least \(\delta/2\) on a block \([s,t]\), of length \(\tau=t-s\). If
\[
 \tau\ge\frac{2L_0s}{\kappa m\delta}
            =\frac{L_0s}{\delta},                       \tag{5}
\]
then (3)--(4) give
\[
 \begin{aligned}
 y^\top\int_s^t\bar r(u)\,du
 &\le-\frac{m\delta\tau}{2}
                  +\frac{L_0s}{2\kappa}\\
 &\le-\frac{m\delta\tau}{4}.
 \end{aligned}                                         \tag{6}
\]
For \(s=0\), condition (5) is automatic.

For any prescribed derivative accuracy, the endpoint construction provides eight feature patterns \(h^\varepsilon\) such that
\[
 \max_\varepsilon |(h^\varepsilon)^\top V|
                  \ge(\Delta/4)\|V\|
       \qquad(V\in\mathbb R^3).
\]
Consequently the cavity selects one pattern with
\[
 \left|(h^\varepsilon)^\top\int_s^t\bar r(u)\,du\right|
       \ge a_\delta\tau,\qquad
 a_\delta=\frac{m\delta\Delta}{16Y}.                     \tag{7}
\]
This pattern selection depends only on the cavity.

Here is the precise probabilistic input needed below. For each finite horizon \(t\) and each confidence error \(\varepsilon>0\), the response-aware and constant-path reservoir results provide a deterministic number
\[
 p_\delta(t,\varepsilon)>0.                             \tag{8}
\]
Outside a cavity event of probability at most \(\varepsilon+o_n(1)\), each of the eight constant target paths is approximated by an independent omitted Gaussian row with conditional probability at least (8). The approximation is chosen accurately enough that the corresponding zero-head probe has
\[
 \sup_{0\le u\le t}
       \|\Phi_2(\widehat z(u))-h^\varepsilon\|
                    \le\frac{a_\delta}{2Y}.             \tag{9}
\]
This is the endpoint suppression estimate over the entire interval from initialization. Its constants depend on \(t,\delta,\varepsilon\); no bound on an actual or probe head is assumed. The unconditional finite-horizon estimate
\(|\widehat w(u)|\le\kappa Y\sqrt m\,\|\phi_2\|_\infty u\)
is sufficient.

Integrating the probe head equation over the selected block, (7)--(9) give
\[
 |\widehat w(t)-\widehat w(s)|
                        \ge\frac{\kappa a_\delta\tau}{2}.
\]
The fixed-horizon response comparison transfers this to the actual tagged head, with a vanishing probability error, leaving the margin
\[
 |w_1(t)-w_1(s)|\ge b_\delta\tau,\qquad
 b_\delta=\frac{\kappa a_\delta}{4}
            =\frac{\delta\Delta}{32Y}.                  \tag{10}
\]
In particular, the block energy of this row is then at least
\[
 \int_s^t\dot w_1(u)^2\,du
       \ge\frac{|w_1(t)-w_1(s)|^2}{\tau}
       \ge b_\delta^2\tau.                              \tag{11}
\]
Derivative-level response comparison is not needed: uniform head comparison at the two endpoints and Cauchy--Schwarz suffice.

For clarity, (8) is available from the stated reports because one first fixes \(t,\delta,\varepsilon\), chooses endpoint flatness and forcing accuracy, constructs a bounded-norm constant-path seed on the high-probability reservoir event, and applies the deterministic-tape Gaussian small-ball and translation estimates. The kernel bound is independent of the fixed number of omitted rows, so this one-row use introduces no additional dependence. No quantitative decay rate for (8) is asserted by those reports.

## Disjoint-time theorem without a maximum-head hypothesis

Set \(T_0=0\), choose any fixed \(T_1>0\), and define
\[
 \rho=1+\frac{L_0}{\delta}\ge2,\qquad
 T_k=\rho^{k-1}T_1\quad(k\ge1),\qquad
 \tau_k=T_k-T_{k-1}.
\]
Every block satisfies (5). For a fixed \(\varepsilon>0\), abbreviate
\[
 p_k=p_\delta(T_k,\varepsilon),\qquad
 S_K(\varepsilon)=\sum_{k=1}^K\tau_kp_k.
\]

**Finite-block bound.** For every fixed \(K\),
\[
 \limsup_{n\to\infty}
       \mathbb P\{\mathcal L_n(T_K)\ge\delta\}
       \le\varepsilon+
                \frac{L_0}{b_\delta^2 S_K(\varepsilon)}.           \tag{12}
\]
The same bound holds with the terminal event
\(\{\mathcal L_n(\infty)\ge\delta\}\).

To prove this, put \(A_n=\{\mathcal L_n(T_K)\ge\delta\}\).
The actual loss is decreasing, so on \(A_n\) it is at least \(\delta\) on every preceding block. For each fixed \(k\), finite-horizon bulk comparison implies that its one-row cavity has loss at least \(\delta/2\) throughout the block, except on an event of probability \(o_n(1)\).

Intersect the corresponding cavity floor event with its reservoir event of probability at least \(1-\varepsilon-o_n(1)\). Their intersection therefore has probability at least
\(\mathbb P(A_n)-\varepsilon-o_n(1)\).
Conditional on this cavity, the selected pattern and the entire residual tape are fixed, while the omitted Gaussian row is independent. Equations (8)--(10) and response comparison give
\[
 \mathbb P\{|w_1(T_k)-w_1(T_{k-1})|\ge b_\delta\tau_k\}
       \ge p_k[\mathbb P(A_n)-\varepsilon]-o_n(1).       \tag{13}
\]
All constants and the number of blocks are fixed before the width limit. A strictly positive comparison margin was retained in (10), so no limiting atom at the event boundary is an issue.

By (11),
\[
 \mathbb E\int_{T_{k-1}}^{T_k}\dot w_1(u)^2\,du
 \ge b_\delta^2\tau_kp_k
             [\mathbb P(A_n)-\varepsilon]-o_n(1).
\]
The blocks are disjoint. Summing these inequalities, using (2), and taking the width limit proves (12). Neither independence between block events nor a simultaneous reservoir-good event is needed. The proof uses the expectation of each block energy and adds disjoint time costs. Monotonicity of loss gives the terminal-event version.

**Sufficient probability-decay criterion.** If
\[
 \sum_{k=1}^{\infty}\tau_kp_\delta(T_k,\varepsilon)=\infty
       \quad\hbox{for every fixed }\varepsilon>0,        \tag{14}
\]
then
\[
 \lim_{n\to\infty}
       \mathbb P\{\mathcal L_n(\infty)\ge\delta\}=0.       \tag{15}
\]
Indeed, send \(K\to\infty\) in (12), with \(\varepsilon\) fixed, and then send \(\varepsilon\downarrow0\). Equivalently, for any desired error, choose a finite \(K\) first and only then let width tend to infinity. No uniform-in-time propagation or width-dependent terminal time is assumed.

For a single block \([0,T]\), the same proof gives
\[
 \limsup_{n\to\infty}\mathbb P\{\mathcal L_n(T)\ge\delta\}
 \le\varepsilon+
       \frac{L_0}{b_\delta^2 T p_\delta(T,\varepsilon)}.             \tag{16}
\]
Thus \(T p_\delta(T,\varepsilon)\to\infty\) is sufficient but stronger than (14).

For example, a lower bound of order \(1/T\) does not make the denominator in (16) diverge, but every geometric block contributes a constant to (14). A lower bound of order \(1/[T\log(2+T)]\) also suffices, because the resulting geometric-block series is harmonic. A bound of order \(1/[T\log(2+T)^{1+\eta}]\), with \(\eta>0\), does not by itself satisfy (14). Exponentially small lower bounds do not satisfy it either.

For a nonincreasing function \(p(T)\), divergence of the geometric-block series is equivalent to \(\int_{T_1}^\infty p(t)\,dt=\infty\). To check this, for \(k\ge2\),
\[
 (T_k-T_{k-1})p(T_k)
 \le\int_{T_{k-1}}^{T_k}p(t)\,dt
 \le(T_k-T_{k-1})p(T_{k-1})
       =\rho(T_{k-1}-T_{k-2})p(T_{k-1})
\]
for \(k\ge3\); the finitely many initial terms do not affect divergence.
On the geometric grid, a certified positive sequence may be replaced by the smaller positive nonincreasing sequence \(\min_{j\le k}p_j\). Doing so can destroy divergence; neither monotonicity nor divergence is automatic.

## Why the current quantitative construction does not close the bridge

The constant-path reservoir supplies a norm bound of the form
\[
 D_{\mathrm{seed}}
   \le\frac{R_z}{d_1\sqrt{p_{\mathrm{branch}}}},
\]
where \(R_z\) bounds the target outer preactivations, \(d_1>0\) is a fixed first-activation branch range, and the selected first-layer Gaussian mass \(p_{\mathrm{branch}}>0\) depends on the horizon, target accuracy, and confidence. The Gaussian translation cost is
\(e^{-D_{\mathrm{seed}}^2/2}\).
No lower bound on \(p_{\mathrm{branch}}\) as the horizon grows is available in that report.

The centered path small-ball estimate gives another positive factor, of the form
\[
 \frac12\mathbb P\{\|G_{d_T}\|\le c_1\eta\},
 \qquad d_T=O(1+T/\eta^2),
\]
with constants determined by the bounded tape and its action. Here \(\eta\) is a forcing accuracy. Write \(P_2=\|\phi_2''\|_\infty>0\), which is positive because a bounded nonconstant activation cannot be affine. The endpoint argument currently chooses the accuracy at most of order
\[
 \eta\le c_2e^{-C_TP_2},\qquad
 C_T=\tfrac12\kappa^2K_0(T)Y^2H_0T^2,\qquad
 H_0=\sqrt m\,\|\phi_2\|_\infty.
\]
The derivative accuracy at the endpoints is at least as restrictive.
The constants \(R_z\), \(p_{\mathrm{branch}}\), and \(K_0(T)\) have no useful horizon-growth estimates in the current construction.

For example, with the harmless fixed convention \(K_0(T)\ge1\), the displayed forcing tolerance decays at least as \(e^{-cT^2}\). The displayed centered Gaussian-ball lower-bound expression is then itself at most a constant times \(\eta\), because its event implies that one standard Gaussian coordinate has absolute value at most \(c_1\eta\). Hence this particular certified probability expression has a convergent geometric-block weighted sum, even before the translation penalty is included.

This observation concerns the explicit certificate, not an upper bound on the true reservoir probability. A better support argument, a less costly endpoint stability argument, or additional dynamical structure could yield much larger actual mass. What is unavailable is a proof of the nonintegrable mass required by (14). Positivity at each fixed horizon supplies no substitute for that estimate.

## Exact obstruction from finite-energy shrinking reservoirs

The following construction shows that the inference cannot be based only on positive finite-horizon masses and the normalized energy and moment bounds.

Let \(\Lambda\) be exponentially distributed with mean \(1\), and fix \(c>0\). Define an absolutely continuous scalar head path
\[
 w(t,\Lambda)=c\min\{t,\Lambda\},\qquad
 \dot w(t,\Lambda)=c\,\mathbf1_{\{t<\Lambda\}}
       \quad\hbox{for almost every }t.
\]
Then
\[
 \mathbb P\{w(t,\Lambda)=ct\}=e^{-t}>0
       \quad\hbox{for every finite }t,                  \tag{17}
\]
and every row in this event has grown with constant nonzero head force from time zero. Nevertheless,
\[
 \mathbb E\int_0^\infty\dot w(t,\Lambda)^2\,dt=c^2,
 \qquad
 \mathbb Ew(t,\Lambda)^2\le c^2t,                       \tag{18}
\]
because \(\mathbb E\Lambda=1\). In fact, for every fixed \(q>0\),
\[
 \sup_{t\ge0}\mathbb E|w(t,\Lambda)|^q
       =c^q\mathbb E\Lambda^q<\infty.                   \tag{19}
\]
The maximum of \(n\) iid terminal heads grows without bound with \(n\), while all normalized moments in (19) remain tight.

There is a finite-width version obeying a deterministic total-energy bound. For iid \(\Lambda_1,\ldots,\Lambda_n\), choose \(0<E_*<L_0\), and set
\[
 \bar\Lambda_n=\frac1n\sum_i\Lambda_i,\qquad
 c_n=\sqrt{\frac{E_*}{\max\{1,\bar\Lambda_n\}}},
 \qquad w_i(t)=c_n\min\{t,\Lambda_i\}.
\]
This exchangeable array satisfies, pathwise,
\[
 \frac1n\sum_i\int_0^\infty\dot w_i(t)^2\,dt
        =c_n^2\bar\Lambda_n\le E_*<L_0,\qquad
 \frac1n\sum_iw_i(t)^2\le tE_* .                        \tag{20}
\]
By the law of large numbers, \(c_n\to\sqrt{E_*}\), and at every fixed horizon a fraction tending to \(e^{-t}\) has a head growing linearly until that horizon. Thus all finite-horizon statements of the form “there is a positive limiting reservoir fraction producing a head of order \(t\)” coexist with the deterministic budget (20).

This construction is not asserted to be a gradient flow of a fixed dictionary or of the canonical network. Its role is exact: the estimates (1)--(3) and a positive finite-horizon reservoir mass do not logically imply energy exhaustion. The lifetime law is also compatible with Gaussian randomness: if \(G\) is standard normal and \(\Phi_{\mathrm G}\) its cumulative distribution function, then
\(\Lambda=-\log\Phi_{\mathrm G}(G)\) has this exponential law. Initial full support does not prevent the shrinking-lifetime mechanism at the level of these bounds.

### The exact head balance alone does not repair this inference

One can also arrange a positive loss floor and the exact scalar head balance at the population bookkeeping level. This further separates the missing dynamical input from the available identities.

Choose \(0<c^2<L_0=Y^2/m\), and keep the preceding stopped-head population. Define
\[
 L(t)=L_0-c^2(1-e^{-t}),\qquad
 s(t)=mL(t)=Y^2-mc^2(1-e^{-t}),\qquad
 B(t)=\mathbb Ew(t,\Lambda)^2.
\]
Then
\[
 -\dot L(t)=c^2e^{-t}
       =\mathbb E\dot w(t,\Lambda)^2,\qquad
 \dot B(t)=2c^2te^{-t},\qquad
 L(\infty)=L_0-c^2>0.                                  \tag{21}
\]
Take \(y=Ye_1\), and define a residual in the first two coordinate directions by
\[
 r_1(t)=-\frac{s(t)+c^2te^{-t}/\kappa}{Y},\qquad
 r_2(t)=\sqrt{s(t)-r_1(t)^2},\qquad r_3(t)=0.            \tag{22}
\]
The square root is real. To prove this, let
\(\beta=mc^2/Y^2\in(0,1)\) and \(u=1-\beta(1-e^{-t})\).
Since \(\kappa=2/m\), the required inequality is
\[
 \sqrt u-u-\tfrac12\beta te^{-t}\ge0.
\]
The left side is concave as a function of \(\beta\in[0,1]\).
It vanishes at \(\beta=0\). At \(\beta=1\), it equals
\(e^{-t}(e^{t/2}-1-t/2)\ge0\).
Concavity therefore proves the claim. The residual is continuous, starts at \(-y\), and satisfies \(\|r(t)\|^2=s(t)\).

By construction,
\[
 \dot B(t)=-2\kappa[\|r(t)\|^2+y^\top r(t)],             \tag{23}
\]
while (21) supplies the exact head-energy contribution to loss dissipation and a positive terminal floor. Thus adding the scalar balance (4) to the moment and energy estimates still leaves a shrinking-reservoir possibility.

These residuals and head paths are a consistency construction for the stated identities, not a realization of all canonical hidden-layer equations. No such realization is claimed. A proof excluding them in the actual model must use additional structure beyond those identities and the positivity of each finite-horizon support probability.

## Disjoint initial reservoirs and the remaining quantitative requirement

If one can construct disjoint events \(E_k\) in the initialization of a tagged row, with probabilities \(p_k\), and on \(E_k\) its energy is at least \(c^2T_k\), then a second valid sufficient criterion is
\[
 \sum_k p_kT_k=\infty.
\]
Indeed, disjointness lets one add their energy costs inside a single expectation. This is not supplied by having one successful event at each horizon: those events can be nested, or can reuse the same energy on the same particle.

The stopped-head construction makes the distinction explicit. Its success events \(\{\Lambda\ge T\}\) are nested. Splitting them into disjoint lifetime intervals does not create extra energy: the total available expectation remains
\[
 c^2\mathbb E\Lambda=c^2\int_0^\infty e^{-t}\,dt=c^2.
\]
Its disjoint-time costs also have a finite sum. Neither rearranging these reservoirs nor applying their positive probabilities repeatedly can exceed the actual finite energy.

The quantitative bridge is therefore isolated. Either establish nonintegrable reservoir mass as in (14), construct disjoint initial reservoirs with divergent probability-weighted energy, or obtain a new mechanism forcing sufficiently large row-energy costs on a fixed positive-mass set. The present estimates establish none of these. They exclude bounded maximum heads at a fixed positive floor, but do not remove that hypothesis through normalized head moments alone.
