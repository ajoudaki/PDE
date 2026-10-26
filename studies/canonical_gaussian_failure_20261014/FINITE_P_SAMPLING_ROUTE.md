# A finite readout exponent from a positive empirical fraction

A reservoir mass bounded below by a fixed positive constant with probability tending to one strengthens the bounded-maximum-head exclusion to a normalized finite-\(p\) exclusion. For every fixed readout bound \(M\) and loss floor \(\delta>0\), one can choose a finite exponent \(p\), fixed before the width limit, and a finite time \(T\) such that
\[
 \mathbb P\{\|w(T)\|_{p,n}\le M,\ \mathcal L_n(T)\ge\delta\}
       \longrightarrow0,
 \qquad
 \|w\|_{p,n}=\left(\frac1n\sum_{i=1}^n|w_i|^p\right)^{1/p}.
\]
The exponent can depend on \(M,\delta\), the labels, and the activations. This proof does not give \(p=2\), \(p=4\), or one finite exponent valid for every \(M,\delta\).

The proof combines the reservoir concentration theorem in [RESERVOIR_CONCENTRATION_PROOF.md](/home/amir/Codes/PDE/studies/canonical_gaussian_failure_20261014/RESERVOIR_CONCENTRATION_PROOF.md) with the response-aware tagged-row approximation and a sampling argument. The concentration proof has been read completely and its constant uniformity checked for this application. The resulting theorem is internally proved within this study; it has not been promoted to the maintained theory.

The inputs are the author's preceding reports and the complete same-study reports BOUNDED_HEAD_CANONICAL_EXCLUSION.md, CONSTANT_FEATURE_RESERVOIR.md, TAGGED_RESPONSE_ROUTE.md, and RESERVOIR_CONCENTRATION_PROOF.md. No experiments or other studies are used.

## Model, norm, and reservoir lemma

Work in the same bounded-activation and orthogonal-input setting as the canonical exclusion. There are \(m=3\) samples, \(X=I_3\), and
\[
 U=\phi_1(A),\quad Z=WU,\quad H=\phi_2(Z),\quad
 f=H^\top w/n,\quad r=f-y,\quad
 \mathcal L_n=\|r\|^2/m,\quad \kappa=2/m.
\]
The canonical mobilities are \((n,1,n)\), and the initialization is
\[
 A_{ja}(0)\stackrel{\mathrm{iid}}{\sim}N(0,1),\qquad
 W_{ij}(0)\stackrel{\mathrm{iid}}{\sim}N(0,1/n),\qquad w(0)=0.
\]
Both activations are bounded nonconstant strip-holomorphic functions with bounded first derivatives on a strip. The Cauchy estimate then gives the bounded real derivatives through order three used in the tagged response theorem.

Write
\[
 Y=\|y\|,\qquad L_0=Y^2/m,\qquad
 \Delta=\sup\phi_2-\inf\phi_2>0.
\]
The case \(Y=0\) is fitted at initialization. It suffices below to take \(Y>0\), \(M\ge0\), and \(0<\delta\le L_0\).

For a fixed integer \(s\), delete \(s\) predetermined top rows, retaining denominator \(n\). Its cavity feature tape is
\[
 F(t)=\bar U(t)/\sqrt n.
\]
The omitted Gaussian rows \(G_i=\sqrt n\,W_i(0)^\top\), \(1\le i\le s\), are iid standard Gaussian and independent of the entire cavity.

The concentration theorem supplies the following lemma.

**Reservoir lemma with probability tending to one.**
For every fixed \(T<\infty\), target bound \(R_z<\infty\), and accuracy \(\eta>0\), there is a deterministic \(D<\infty\) such that, with probability \(1-o_n(1)\), every \(z_*\in\mathbb R^3\) with \(\|z_*\|\le R_z\) admits a cavity-measurable seed \(\theta_*\) satisfying
\[
 \|\theta_*\|\le D,\qquad
 \sup_{t\le T}\|F(t)^\top\theta_*-z_*\|\le\eta.          \tag{1}
\]
The constant \(D\) is independent of the chosen fixed number \(s\) of deletions. The assertion is required for each fixed \(s\); no uniform approximation for \(s\) growing with width is assumed.

The uniformity in the fixed deletion count follows directly from the concentration proof. Its deterministic field comparisons use only the upper bound of \(n\) retained heads and a fixed initial operator-norm bound. A fixed displacement allowance gives eight fixed Gaussian initial row masses \(p_u>0\), and concentration puts at least \(p_u n/2\) rows in every survivor class with probability tending to one. If \(d_1>0\) is the selected first-activation branch range and \(p_*\) is the smallest of these eight masses, the averaging construction gives \(D=R_z/(d_1\sqrt{p_*})\). None of these constants depends on the chosen fixed number of deleted rows.

The earlier confidence-dependent reservoir replaced \(1-o_n(1)\) by \(1-\varepsilon-o_n(1)\) and allowed \(D\) to depend on \(\varepsilon\). The final section records why the stronger concentration statement is important for one fixed exponent.

## Uniform positive probe mass at a chosen finite horizon

The remaining ingredients are already supplied by the assigned reports. Conditional on a cavity initialization whose initial middle-layer operator norm is at most a sufficiently large fixed constant, TAGGED_RESPONSE_ROUTE.md constructs iid response-aware probes
\[
 \widehat z_i(t)=F(t)^\top G_i
   -\kappa\int_0^t K(t,u)\widehat w_i(u)
      [\phi_2'(\widehat z_i(u))\odot\bar r(u)]\,du,
 \qquad
 \dot{\widehat w}_i=-\kappa\phi_2(\widehat z_i)^\top\bar r,
 \quad \widehat w_i(0)=0.                               \tag{2}
\]
Here \(K=Q+\chi\) is cavity-measurable and bounded on the fixed time triangle by a deterministic constant independent of \(s\). For every fixed \(s,T\),
\[
 \max_{i\le s}\sup_{t\le T}|w_i(t)-\widehat w_i(t)|
                  \longrightarrow0
       \quad\hbox{in probability},                     \tag{3}
\]
and the actual and cavity losses are uniformly close on this interval. The operator-norm initialization event has probability tending to one.

Define the positive constant
\[
 a_\delta=\frac{m\delta\Delta}{8Y}.
\]
If the cavity loss at time \(T\) is at least \(\delta/2\), it is at least that value throughout \([0,T]\). The exact zero-head balance
\[
 y^\top\int_0^T\bar r(t)\,dt
   =-\int_0^T\|\bar r(t)\|^2\,dt
      -\frac{1}{2\kappa n}\sum_{\text{retained }i}\bar w_i(T)^2
\]
then combines with the eight endpoint feature patterns to select one pattern \(h^\varepsilon\) satisfying
\[
 \left|(h^\varepsilon)^\top\int_0^T\bar r(t)\,dt\right|
                        \ge a_\delta T.               \tag{4}
\]
This pattern depends only on the cavity.

For any desired derivative accuracy \(\gamma>0\), boundedness of \(\phi_2''\) gives finite endpoint preactivations \(z_-,z_+\) with
\[
 |\phi_2'(z_\pm)|\le\gamma,\qquad
 \phi_2(z_+)-\phi_2(z_-)\ge\Delta/2.
\]
The eight patterns use all choices of these two preactivations in the three sample coordinates. Their averaged feature Gram is
\(d^2I+c^2\mathbf1\mathbf1^\top\), with \(d\ge\Delta/4\), proving the spanning estimate used in (4).

The endpoint stability estimate from MEMORY_PROBE_CORRECTOR.md allows one to fix \(\gamma>0\) and a forcing accuracy \(\eta>0\), depending on \(T,\delta\) but not on \(s\), so that
\[
 \sup_{t\le T}\|F(t)^\top G_i-z^\varepsilon\|\le\eta
       \quad\Longrightarrow\quad
 |\widehat w_i(T)|\ge\frac{\kappa a_\delta T}{2}.         \tag{5}
\]
It uses the unconditional bound
\(|\widehat w_i(t)|\le\kappa Y\sqrt m\,\|\phi_2\|_\infty t\).
It does not assume bounded actual heads or use a readout moment hypothesis.

Under (1), apply the seed assertion with forcing error \(\eta/2\). The feature tape has deterministic bounds
\[
 \sup_{t\le T}\|F(t)\|_{\mathrm{op}}\le C,
 \qquad
 \int_0^T\|\dot F(t)\|_F^2\,dt\le E_F,
\]
where one can take
\(C=\sqrt m\,\|\phi_1\|_\infty>0\) and
\(E_F=\|\phi_1'\|_\infty^2L_0\).
The Gaussian path small-ball and symmetric translation estimates give the explicit positive lower bound
\[
 \pi=\frac12e^{-D^2/2}
       \mathbb P\left\{\|G_d\|\le\frac{\eta}{4C}\right\}>0,
 \qquad
 d=m\left(1+
       \max\left\{1,\left\lceil\frac{32TE_F}{\eta^2}\right\rceil\right\}
       \right),                                      \tag{6}
\]
for each forcing event in (5). Here \(G_d\sim N(0,I_d)\).
The constant \(\pi\) is deterministic, independent of width and of the chosen fixed \(s\). Crucially, it has no additional confidence parameter. Conditional on the cavity, the \(s\) forcing events for the selected pattern are independent and each has probability at least \(\pi\).

## Transferring independent probes to a positive empirical fraction

The actual heads are not independent. Fixed-\(s\) comparison and exchangeability suffice to prove the needed empirical statement.

Set
\[
 B=\frac{\kappa a_\delta T}{4}>0,\qquad
 Q_n(B)=\frac1n\#\{i:|w_i(T)|\ge B\}.
\]
By the reservoir lemma (1),
\[
 \mathbb P\{\mathcal L_n(T)\ge\delta,
                       Q_n(B)<\pi/2\}\longrightarrow0.            \tag{7}
\]

Here is a complete sampling proof. Fix any integer \(s\) before taking \(n\to\infty\). Choose a size-\(s\) subset of indices uniformly without replacement, independently of the initialization. By exchangeability, the joint law of its tagged neurons and its cavity is the same as for the first \(s\) predetermined rows.

Let \(N_s\) be the number of sampled actual heads with absolute value at least \(B\). Conditional on the entire actual network, this is a hypergeometric sample with
\[
 \mathbb E(N_s/s\mid\text{network})=Q_n(B),\qquad
 \operatorname{Var}(N_s/s\mid\text{network})
      =\frac{Q_n(B)[1-Q_n(B)](n-s)}{s(n-1)}
      \le\frac1{4s}.
\]
Thus, on \(\{Q_n(B)<\pi/2\}\), Chebyshev's inequality gives
\[
 \mathbb P\{N_s/s>3\pi/4\mid\text{network}\}
                         \le\frac4{s\pi^2}.            \tag{8}
\]
Conditioning on the network here is solely a statement about an independently chosen sample of indices. It does not treat the actual network tape as independent of its weights.

For the second estimate condition on the sampled rows' deleted-row cavity. On its loss-floor and reservoir events, the success indicators in (5) are iid Bernoulli with a common mean at least \(\pi\). Their sample average is at most \(3\pi/4\) with conditional probability at most
\[
 \frac4{s\pi^2},                                       \tag{9}
\]
again by Chebyshev. A successful probe has
\(|\widehat w_i(T)|\ge2B\). By (3), every such sampled probe is an actual head with \(|w_i(T)|\ge B\), except on a probability \(o_n(1)\) event for this fixed \(s\).

On the actual event \(\{\mathcal L_n(T)\ge\delta\}\), uniform bulk comparison puts the cavity loss above \(\delta/2\), except on another \(o_n(1)\) event. Its reservoir event has probability \(1-o_n(1)\). Therefore
\[
 \mathbb P\{\mathcal L_n(T)\ge\delta,\ N_s/s\le3\pi/4\}
                   \le\frac4{s\pi^2}+o_n(1).            \tag{10}
\]
Split the event in (7) according to whether \(N_s/s\le3\pi/4\). Combining (8) and (10) gives
\[
 \limsup_{n\to\infty}
 \mathbb P\{\mathcal L_n(T)\ge\delta,\ Q_n(B)<\pi/2\}
                         \le\frac8{s\pi^2}.
\]
This holds for every fixed \(s\). Sending \(s\to\infty\) afterward proves (7).

Thus (7) does not require a theorem for a growing number of tags, concentration of the actual dependent heads, or independence conditional on the actual network tape. The deterministic lower bound \(\pi\), uniform over the chosen fixed \(s\), is what makes this order of limits work.

## Finite-exponent canonical exclusion

**Theorem.** For every \(M\ge0\) and \(\delta>0\), there are a finite time \(T\) and a finite exponent \(p\ge1\), independent of width, such that
\[
 \lim_{n\to\infty}
   \mathbb P\{\|w(T)\|_{p,n}\le M,
                         \mathcal L_n(T)\ge\delta\}=0.             \tag{11}
\]
The exponent may be chosen to be an even integer. The same \(T,p\) give
\[
 \lim_{n\to\infty}
   \mathbb P\{\sup_{t\ge0}\|w(t)\|_{p,n}\le M,
                         \mathcal L_n(\infty)\ge\delta\}=0.        \tag{12}
\]
Both statements are also valid with any larger fixed exponent.

For nonempty cases choose
\[
 B=2M+1,\qquad T=\frac{4B}{\kappa a_\delta}.
\]
Choose the endpoint accuracy, constant-path seed bound, and positive probability \(\pi\) as above. All these choices depend on the problem, \(M,\delta\), and the fixed \(T\), but precede the choice of exponent. If \(M>0\), choose any finite \(p\ge1\) satisfying
\[
 p>\frac{\log(2/\pi)}{\log(B/M)}.                       \tag{13}
\]
For example, choose the next larger even integer. The denominator is positive because \(B>M\). If \(M=0\), any finite \(p\ge1\), including \(p=2\), suffices.

Whenever \(Q_n(B)\ge\pi/2\),
\[
 \|w(T)\|_{p,n}\ge B\,Q_n(B)^{1/p}
                \ge B(\pi/2)^{1/p}>M.                 \tag{14}
\]
Thus the event in (11) is contained in that of (7), proving (11). Monotonicity of loss and the all-time norm bound give the event inclusion needed for (12). Normalized \(L^p\) norms increase with \(p\), so a larger exponent only decreases the excluded event.

There is no circular choice: first choose \(B,T\); then choose the fixed probe tolerances, seed norm, and probability \(\pi\); then choose \(p\); then fix an arbitrary sample size \(s\), take the width limit, and finally send \(s\) to infinity. Neither \(p\) nor \(T\) depends on the confidence in the final probability limit. The possibly extreme smallness of \(\pi\) makes \(p\) large but does not prevent it from being finite.

The terminal event in (12) requires a bound on the normalized norm throughout training. A bound only on a terminal readout vector, when such a vector exists, is not covered: its norm could have exceeded \(M\) at the specified finite time.

## Why the theorem does not select \(p=2\) or \(p=4\)

For a prescribed exponent \(p\), the sufficient quantitative inequality is
\[
 \frac{\pi(T)}2\,B(T)^p>M^p.                            \tag{15}
\]
For \(p=2\) this requires a probability-weighted squared head amplitude exceeding \(M^2\); for \(p=4\) it requires the corresponding fourth-power inequality. Strict positivity of \(\pi(T)\) at every finite \(T\) supplies neither inequality for arbitrary \(M\).

For example, a hypothetical certificate
\(B(T)=cT\), \(\pi(T)=e^{-T}\) has
\[
 \sup_{T>0}B(T)[\pi(T)/2]^{1/p}
       =c\,2^{-1/p}\frac{p}{e}<\infty
\]
for every prescribed \(p\). No horizon makes (15) hold when \(M\) exceeds this value. By contrast, for any fixed \(M\) one can first choose \(T\) with \(B(T)>M\) and then choose a sufficiently large finite \(p\), exactly as in (13).

This distinction is also compatible with the normalized energy estimates. The stopped-head family from HEAD_ENERGY_BRIDGE.md,
\[
 w(t,\Lambda)=c\min\{t,\Lambda\},
       \qquad \mathbb P\{\Lambda>t\}=e^{-t},
\]
has a positive fraction \(e^{-T}\) of heads growing linearly through every finite horizon, while
\[
 \mathbb E\int_0^\infty\dot w^2\,dt=c^2,\qquad
 \sup_t\mathbb E|w(t,\Lambda)|^p=c^p\mathbb E\Lambda^p<\infty
\]
for every fixed finite \(p\). It is a counterexample to a deduction from positive fractions and these moment estimates alone, not a canonical-network construction.

The disjoint-time criterion in HEAD_ENERGY_BRIDGE.md is a different sufficient route: probability-weighted row-energy costs must have a divergent sum. The new finite-exponent theorem does not require that divergence, because it chooses the exponent after obtaining a positive mass at one fixed horizon.

## Historical comparison with the confidence-dependent reservoir

The earlier confidence-dependent reservoir statement in CONSTANT_FEATURE_RESERVOIR.md gave, for each fixed \(\varepsilon>0\), a probability \(\pi(T,\varepsilon)>0\) outside an event of probability \(\varepsilon+o_n(1)\).
The same sampling proof then yields only
\[
 \limsup_{n\to\infty}
 \mathbb P\{\mathcal L_n(T)\ge\delta,
          Q_n(B)<\pi(T,\varepsilon)/2\}\le\varepsilon.             \tag{16}
\]
Choosing \(p\) from (13) with \(\pi(T,\varepsilon)\) proves
\[
 \forall\varepsilon>0\quad\exists p_\varepsilon<\infty:
 \quad
 \limsup_{n\to\infty}
 \mathbb P\{\|w(T)\|_{p_\varepsilon,n}\le M,
                         \mathcal L_n(T)\ge\delta\}\le\varepsilon.
                                                                  \tag{17}
\]
Here \(B,T\) can remain fixed as \(\varepsilon\) varies. The exponent need not remain bounded.

Consequently the original confidence-dependent statements already imply
\[
 \lim_{p\to\infty}\limsup_{n\to\infty}
 \mathbb P\{\|w(T)\|_{p,n}\le M,\ \mathcal L_n(T)\ge\delta\}=0,
                                                                  \tag{18}
\]
and, for every deterministic sequence \(p_n\to\infty\), however slowly,
\[
 \mathbb P\{\|w(T)\|_{p_n,n}\le M,
                         \mathcal L_n(T)\ge\delta\}\longrightarrow0.
                                                                  \tag{19}
\]
To verify (19), fix \(\varepsilon\), use the finite \(p_\varepsilon\) from (17), and then use monotonicity of normalized norms once \(p_n\ge p_\varepsilon\). Finally send \(\varepsilon\) to zero. No growing-exponent moment comparison is used.

The order in (17) cannot by itself be changed to “there exists one finite \(p\) for every \(\varepsilon\).” For an abstract illustration, let a common random variable \(A\ge1\) have unbounded support. Conditional on \(A\), let the particle lifetimes be iid exponential with rate \(A\), and set \(w(t,\Lambda)=c\min(t,\Lambda)\). At every finite horizon the conditional successful fraction is \(e^{-AT}>0\). On a common event of probability \(1-\varepsilon\), it is bounded below by \(e^{-a_\varepsilon T}\), where \(a_\varepsilon\) is an upper quantile of \(A\). Yet for every finite \(p\), the conditional terminal normalized \(p\)-norm is
\[
 \frac{c(\mathbb E E^p)^{1/p}}A,\qquad
 E\ \hbox{exponential with rate }1.
\]
For every \(M>0\), this norm is at most \(M\) with positive probability, because \(A\) has unbounded support. Meanwhile the conditional mean total head energy is \(c^2/A\le c^2\), and the conditional maximum head diverges with the particle count. This construction is only an obstruction to exchanging the probability and exponent quantifiers; it is not a model of the canonical flow.

The reservoir concentration theorem supplies one deterministic positive mass on an event whose probability tends to one, removing this quantifier obstruction. Equations (11)--(14) therefore give the fixed finite-exponent canonical exclusion. The exponent may depend on \(M,\delta\), and the model. The shrinking-terminal-loss issue and prescribed exponents \(2\) or \(4\) remain unresolved.
