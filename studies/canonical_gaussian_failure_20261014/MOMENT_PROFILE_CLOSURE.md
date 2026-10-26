# Moment profiles and the finite-exponent fitting criterion

The finite-exponent exclusion does not by itself turn a width-uniform,
all-time bound for each fixed readout moment into fitting. The missing
comparison is between the growth of those bounds with the exponent and
the quantitative mass of the finite-time reservoir. There is a useful
canonical strengthening: every fixed-time readout moment concentrates.
Consequently, even a single nontrivial all-time probability bound for
each exponent produces a deterministic cap at every fixed time. The
remaining comparison can then be stated without confidence parameters.

This report proves that strengthening and gives sufficient moment-profile
and tail conditions. It also explains why compactness or a diagonal
choice of exponents does not supply the missing comparison. These are
conditional consequences of the same-study finite-time results, not a
proof of all-time moment bounds or unconditional fitting.

The scientific inputs were the assignment and the complete reports
`FINITE_P_RESULT.md`, `FINITE_P_SAMPLING_ROUTE.md`,
`RESERVOIR_CONCENTRATION_PROOF.md`, and `HEAD_ENERGY_BRIDGE.md`.
No other scientific sources, other studies, experiments, or Git history
were used. The mathematical argument below was checked by its author
and the supervising root, as recorded at the end. It has not received
an independent promotion review or been promoted.

## 1. Canonical setup and the available reservoir statement

There are three orthogonal unit inputs, rotated to the coordinate
vectors. At width $n$, write

\[
 U=\phi_1(A),\qquad Z=WU,\qquad H=\phi_2(Z),\qquad
 f=H^\top w/n,\qquad r=f-y,\qquad
 \mathcal L_n=\|r\|^2/3.
\]

Here $A\in\mathbb R^{n\times3}$, $W\in\mathbb R^{n\times n}$,
$w\in\mathbb R^n$, and both activations act entrywise. They are
bounded, nonconstant, and holomorphic on a common strip, with bounded
first derivatives there. Initialization is independent Gaussian,

\[
 A_{ja}(0)\sim N(0,1),\qquad W_{ij}(0)\sim N(0,1/n),
 \qquad w(0)=0,
\]

and the canonical block mobilities are $(n,1,n)$. Put

\[
 \kappa=2/3,\qquad Y=\|y\|,\qquad L_0=Y^2/3,
 \qquad \Delta=\sup\phi_2-\inf\phi_2>0.
\]

We consider $Y>0$ and $0<\delta\le L_0$; the other cases are
immediate. The readout equation and loss monotonicity give

\[
 \dot w=-\kappa Hr,\qquad
 \sup_{t\le T}\|w(t)\|_\infty\le C_wT,
 \qquad C_w=\kappa\sqrt3\|\phi_2\|_\infty Y.
 \tag{1}
\]

For $p\ge1$, define

\[
 N_{n,p}(t)=\|w(t)\|_{p,n}
 =\left(\frac1n\sum_i|w_i(t)|^p\right)^{1/p},\qquad
 X_{n,p}=\sup_{t\ge0}N_{n,p}(t).
 \tag{2}
\]

The terminal loss $\mathcal L_n(\infty)=\inf_{t\ge0}\mathcal L_n(t)$
exists even if the parameters have no terminal limit.

The sampling proof gives more information than its final exclusion
statement. For every fixed $T>0$, there is a deterministic
$q_\delta(T)\in(0,1]$, independent of width, such that, with

\[
 c_\delta=\frac{\delta\Delta}{16Y},\qquad
 Q_n(T)=\frac1n\#\{i:|w_i(T)|\ge c_\delta T\},
\]

\[
 \mathbb P\{\mathcal L_n(T)\ge\delta,
                  \ Q_n(T)<q_\delta(T)\}\longrightarrow0.
 \tag{3}
\]

In the notation of `FINITE_P_SAMPLING_ROUTE.md`,
$c_\delta=\kappa a_\delta/4$ and $q_\delta(T)=\pi(T)/2$.
Its proof fixes all endpoint tolerances and reservoir constants before
taking the width limit. No favorable rate for $q_\delta(T)$ as
$T\to\infty$ is known.

For any fixed $p,T$, (3) implies

\[
 \mathbb P\left\{\mathcal L_n(\infty)\ge\delta,
       \ N_{n,p}(T)<c_\delta Tq_\delta(T)^{1/p}\right\}
       \longrightarrow0.
 \tag{4}
\]

Indeed, terminal loss at least $\delta$ implies loss at least
$\delta$ at time $T$, and the complement of the exceptional event
in (3) gives $N_{n,p}(T)^p\ge(c_\delta T)^pq_\delta(T)$.

## 2. The precise quantifier issue

The established finite-exponent statement has the order

\[
 \forall M<\infty\ \forall\delta>0\quad
 \exists p(M,\delta)<\infty,\ T(M,\delta)<\infty:
 \quad
 \mathbb P\{X_{n,p(M,\delta)}\le M,
                   \mathcal L_n(\infty)\ge\delta\}\to0.
 \tag{5}
\]

By contrast, tightness of all fixed moments says

\[
 \forall p<\infty\ \forall\varepsilon>0\quad
 \exists M_{p,\varepsilon}<\infty:
 \quad
 \limsup_n\mathbb P\{X_{n,p}>M_{p,\varepsilon}\}
       \le\varepsilon.
 \tag{6}
\]

To use (5) directly, one needs a cap at the *selected* exponent, for
example $M_{p(M,\delta),\varepsilon}\le M$. Neither finiteness of
every $M_{p,\varepsilon}$ nor monotonicity of normalized norms gives
such an inequality. Choosing $M$, then $p$, then a larger cap for
that $p$ changes the input to (5) and can require a still larger
exponent. There is no proved fixed point for this procedure.

A sufficient condition directly at this level would be

\[
 \forall\varepsilon>0\quad\exists M_\varepsilon<\infty:
 \quad\sup_{p\ge1}\limsup_n
         \mathbb P\{X_{n,p}>M_\varepsilon\}\le\varepsilon.
 \tag{7}
\]

For fixed $\delta,\varepsilon$, use (5) with $M=M_\varepsilon$
and bound the remaining event by (7); then send
$\varepsilon\downarrow0$. This is stronger than (6). It does not
require exchanging the supremum over $p$ with the width limit and
therefore need not amount to a width-uniform bound on the actual
maximum readout.

The canonical concentration estimate below gives a more useful
criterion allowing caps that diverge with $p$.

## 3. Fixed-time canonical readout moments concentrate

**Proposition.** For every fixed $T<\infty$ and $p\ge1$,

\[
 \operatorname{Var}\left(\frac1n\sum_i|w_i(T)|^p\right)
       \le C_{T,p}n^{-1/2}+C_{T,p}e^{-c n}.
 \tag{8}
\]

In particular,

\[
 N_{n,p}(T)-\mathbb E N_{n,p}(T)\longrightarrow0
       \quad\text{in probability}.
 \tag{9}
\]

The constants depend on the fixed problem, $T,p$; no uniformity in
$T$ or $p$ is claimed.

*Proof.* Set $G=\sqrt nW(0)$. Fix a sufficiently large constant
$M_0$ and initially restrict to $\|G\|_{\rm op}\le M_0\sqrt n$.
The regular-increment comparison in
`RESERVOIR_CONCENTRATION_PROOF.md` uses the scaled state
$(v,\sqrt nW,w)$. Replacing $k$ rows of $A(0)$, with $G$
fixed, changes the readout by at most $C_T\sqrt k$ in Euclidean
norm. Holding $A(0)$ fixed and replacing $G$ by $G'$, with both
matrices in the operator ball, changes it by at most
$C_T\|G-G'\|_F$. The latter follows from its width-independent
Lipschitz field and Gronwall in that same scaled state.

Let

\[
 V_{n,p}(A(0),G)=\frac1n\sum_i|w_i(T)|^p.
\]

The scalar function $x\mapsto|x|^p$ is
$p(C_wT)^{p-1}$-Lipschitz on $[-C_wT,C_wT]$. By (1) and
Cauchy--Schwarz,

\[
 |V_{n,p}-V'_{n,p}|
 \le p(C_wT)^{p-1}\frac{\|w(T)-w'(T)\|_2}{\sqrt n}.
 \tag{10}
\]

Thus replacing $k$ first-layer rows changes $V_{n,p}$ by at most
$C_{T,p}\sqrt{k/n}$, and replacing the Gaussian matrix changes it
by at most $C_{T,p}\|G-G'\|_F/\sqrt n$.

Apply the Hamming-distance concentration argument proved in the
concentration report, after dividing $V_{n,p}$ by its deterministic
bound $(C_wT)^p$. Conditional on $G$ in the operator ball, its
variance over the independent first-layer rows is at most
$C_{T,p}n^{-1/2}$. Its conditional mean is
$C_{T,p}/\sqrt n$-Lipschitz on that ball; the same bounded
Lipschitz extension and Gaussian Poincare argument in that report
bound the variance of the conditional mean by $C_{T,p}/n$.
The operator-ball failure probability is $Ce^{-cn}$. The global
bound $0\le V_{n,p}\le(C_wT)^p$ controls its contribution. The
conditional variance identity proves (8).

For nonnegative $a,b$ and $p\ge1$,
$|a^{1/p}-b^{1/p}|\le|a-b|^{1/p}$. Consequently

\[
 \mathbb E\left|N_{n,p}(T)-(\mathbb EV_{n,p})^{1/p}\right|^2
       \le\operatorname{Var}(V_{n,p})^{1/p}\longrightarrow0.
\]

Its mean differs from the same deterministic center by a quantity
tending to zero. This proves (9). No joint independence of trained
heads was used. $\square$

**One-quantile consequence.** Suppose, for a fixed $p$, a finite
$C_p$ satisfies

\[
 \limsup_n\mathbb P\{X_{n,p}>C_p\}\le\eta_p<1.
 \tag{11}
\]

Then, for every fixed $T$ and every $a>0$,

\[
 \limsup_n\mathbb EN_{n,p}(T)\le C_p,
 \qquad
 \mathbb P\{N_{n,p}(T)>C_p+a\}\longrightarrow0.
 \tag{12}
\]

For if the mean exceeded $C_p+a$ along a subsequence, (9) would
give $\mathbb P\{N_{n,p}(T)>C_p\}\to1$ along it, contradicting
$N_{n,p}(T)\le X_{n,p}$ and (11). Applying (9) again proves the
second assertion. In particular, fixed-$p$ all-time tightness lets
one select $C_p$ using only, say, a probability bound $1/2$; it
then gives (12) for every fixed horizon. An all-time expectation
bound $\limsup_n\mathbb EX_{n,p}\le C_p$ also gives (12)
directly from (9).

This conclusion is a fixed-horizon cap. It asserts no concentration
of $X_{n,p}$, and takes no uniform-in-time width limit.

## 4. A sufficient and quantitatively explicit profile condition

Define the reservoir's lower moment profile by

\[
 R_\delta(p)=\sup_{0<T<\infty}
                  c_\delta Tq_\delta(T)^{1/p}
       \quad\text{in }(0,\infty].
 \tag{13}
\]

It is nondecreasing in $p$, and

\[
 \lim_{p\to\infty}R_\delta(p)=\infty.
 \tag{14}
\]

Indeed, choose any fixed $T$. Positivity of $q_\delta(T)$ gives
$q_\delta(T)^{1/p}\to1$. Hence the limiting profile is at least
$c_\delta T$, and $T$ can be arbitrarily large.

**Profile closure theorem.** Suppose deterministic finite numbers
$C_p$ satisfy (11) for the exponents under consideration. If for
a given $\delta>0$ there is one finite exponent $p$ with

\[
 C_p<R_\delta(p),
 \tag{15}
\]

then

\[
 \mathbb P\{\mathcal L_n(\infty)\ge\delta\}\longrightarrow0.
 \tag{16}
\]

If (15) holds for every $\delta\in(0,L_0]$, then
$\mathcal L_n(\infty)\to0$ in probability.

*Proof.* The strict supremum inequality supplies a finite $T$ with
$C_p<c_\delta Tq_\delta(T)^{1/p}$. Choose $a>0$ smaller than
this gap. On the terminal-loss event, (4) requires a readout norm
above $C_p+a$, except with probability tending to zero. Equation
(12) makes that upper-tail event vanish. $\square$

Thus, if a positive terminal floor survives with nonvanishing
probability and (11) holds, necessarily

\[
 C_p\ge R_\delta(p)\qquad\text{for every available }p.
 \tag{17}
\]

This is an explicit consequence for the actual canonical model.
It is stronger than saying that some moment becomes large. It is
still compatible with every individual $C_p$ being finite: (14)
concerns the limit of the exponent, not any one exponent.

For computation of a sufficient target, put

\[
 I_\delta(T)=\log(1/q_\delta(T)),\qquad
 p_\delta(T)=2\left\lceil\frac{\max\{2,I_\delta(T)\}}2\right\rceil.
\]

Then $p_\delta(T)\ge I_\delta(T)$ and

\[
 c_\delta Tq_\delta(T)^{1/p_\delta(T)}
             \ge c_\delta T/e.
 \tag{18}
\]

Consequently it is sufficient to prove

\[
 C_{p_\delta(T)}<c_\delta T/e
       \quad\text{for some finite }T.
 \tag{19}
\]

The stronger asymptotic condition $C_{p_\delta(T)}=o(T)$ makes
the comparison automatic for large $T$. These conditions isolate
the quantitative requirement on the moment growth and reservoir
cost. No simultaneous growing-$p$ or growing-$T$ width theorem is
needed: after finding one strict comparison, both are fixed.

For example, if an improved reservoir construction proved

\[
 q_\delta(T)\ge a\exp(-bT^\alpha)
       \quad(T\ge T_0),\qquad a,b,\alpha>0,
 \tag{20}
\]

then taking $T=(p/(b\alpha))^{1/\alpha}\ge T_0$ gives

\[
 R_\delta(p)\ge
 c_\delta a^{1/p}\left(\frac{p}{b\alpha e}\right)^{1/\alpha}.
 \tag{21}
\]

Thus $C_p=o(p^{1/\alpha})$ would suffice. A bound of the same
order would require comparison of the constants. Neither (20) nor
the required moment growth is established by the assigned reports.

There is also a precise sense in which a maximum-head bound is
unnecessary. The positivity in (3) permits construction of an
unbounded deterministic profile $K_p$ that grows slowly enough
to imply fitting. Let $\delta_j=L_0/j$. For each integer $k\ge1$
and $j\le k$, choose $T_{j,k}=k^2/c_{\delta_j}$. Choose strictly
increasing even integers $p_k$ with

\[
 p_k\ge\max_{j\le k}\log(1/q_{\delta_j}(T_{j,k})).
\]

Define $K_p=k$ for $p_k\le p<p_{k+1}$, and $K_p=1$ below
$p_1$. Then $K_p\to\infty$, while

\[
 R_{\delta_j}(p_k)\ge k^2/e\qquad(k\ge j).
 \tag{22}
\]

Therefore caps $C_p\le C K_p$, with one finite constant $C$,
satisfy (15) at $p=p_k$ for all sufficiently large $k\ge j$.
All thresholds $\delta_j$, hence all positive thresholds, are
excluded. This is a valid sufficient hierarchy of diverging moment
bounds. Its growth is tailored to the actual reservoir certificate;
mere finiteness of each moment does not guarantee such a hierarchy.

## 5. Tail and Orlicz formulations

The same criterion can be stated without choosing a power first.
Let $\Psi:[0,\infty)\to[0,\infty)$ be nondecreasing and locally
Lipschitz. Define

\[
 V_{n,\Psi}(t)=\frac1n\sum_i\Psi(|w_i(t)|).
\]

At a fixed $T$, the proof of (8) applies using the Lipschitz
constant of $\Psi$ on $[0,C_wT]$. Thus $V_{n,\Psi}(T)$
concentrates around its mean. If, for some $K<\infty$,

\[
 \limsup_n\mathbb P\{\sup_t V_{n,\Psi}(t)>K\}<1,
 \tag{23}
\]

then it has the fixed-time cap $K+o_{\mathbb P}(1)$. On the
loss-floor event, (3) instead gives

\[
 V_{n,\Psi}(T)\ge q_\delta(T)\Psi(c_\delta T)
       \quad\text{outside a vanishing-probability event}.
\]

Hence a sufficient condition is

\[
 q_\delta(T)\Psi(c_\delta T)>K
       \quad\text{for some finite }T.
 \tag{24}
\]

For an exponential tail function $\Psi(x)=\exp(\lambda x^\beta)-1$
with $\lambda>0$ and $\beta\ge1$,
this compares the proven reservoir cost $I_\delta(T)$ against
$\lambda(c_\delta T)^\beta$. Exponential integrability by itself
does not remove that comparison. The assigned proof gives positivity
of the reservoir mass, not an upper bound on its cost that would make
(24) automatic.

## 6. Why neither diagonalization nor moment compactness repairs it

A countable family of tight moment coordinates can be enclosed, with
high probability, in a product of bounded intervals: choose the
$p$-th cap with failure probability at most
$\varepsilon2^{-p}$ and sum the errors. Such an enclosure allows
the cap to diverge with $p$. The reservoir requirement (17) also
allows a finite coordinate at every $p$. Compactness in the product
topology therefore yields no contradiction. In particular,
convergence of all fixed moments permits an unbounded-support limit
having every finite moment.

A diagonal $p_n\to\infty$ can inherit bounds at increasingly many
fixed exponents only by accepting corresponding caps $C_{p_n}$.
The theorem (5) does not control an arbitrary simultaneous pair
$(p_n,C_{p_n})$. A slow diagonal cannot turn diverging caps into a
common cap or force (15). Even exact finite-time concentration does
not change this fact.

Here is an explicit obstruction with Gaussian-sized moment growth.
It is an abstract process, not a canonical-network counterexample.
Let $G_i$ be iid standard normal, $\Lambda_i=|G_i|$, and choose
$0<E_*<L_0$. Set

\[
 \bar\Lambda_n=\frac1n\sum_i\Lambda_i,\qquad
 d_n=\sqrt{\frac{E_*}{\max\{1,\bar\Lambda_n\}}},\qquad
 w_i(t)=d_n\min\{t,\Lambda_i\}.
 \tag{25}
\]

Since $\mathbb E|G|=\sqrt{2/\pi}<1$, the law of large numbers
gives $d_n\to\sqrt{E_*}$. These exchangeable heads satisfy

\[
 \frac1n\sum_i\int_0^\infty\dot w_i(t)^2\,dt
       =d_n^2\bar\Lambda_n\le E_*,\qquad
 \sup_t\frac1n\sum_i|w_i(t)|^p
       \le E_*^{p/2}\frac1n\sum_i|G_i|^p.
 \tag{26}
\]

For even $p=2k$, Gaussian integration by parts gives
$\mathbb E|G|^{2k}=(2k-1)!!\le(2k)^k$. Therefore

\[
 \sup_n\mathbb E X_{n,p}^p\le (\sqrt{E_*p})^p
       \qquad(p\text{ even}).
 \tag{27}
\]

Every fixed moment is all-time and width-uniformly bounded, with a
Gaussian moment-growth profile. At every fixed $T$, the empirical
moment converges to the deterministic moment of
$\sqrt{E_*}\min(T,|G|)$. Nevertheless a positive fraction of heads
has magnitude at least $\sqrt{E_*}T/2$ at that time: its limiting
fraction is at least $\mathbb P\{|G|\ge T\}>0$. For any fixed
$M$, choose $T$ so this amplitude exceeds $2M+1$, then choose
a sufficiently large finite $p$. The finite-exponent exclusion
holds exactly as in (3)--(5).

Define an auxiliary decreasing loss by

\[
 L_n(t)=L_0-d_n^2\frac1n\sum_i\min\{t,\Lambda_i\}.
 \tag{28}
\]

It satisfies, for almost every $t$,

\[
 -\dot L_n(t)=\frac1n\sum_i\dot w_i(t)^2,
 \qquad L_n(\infty)\ge L_0-E_*>0.
 \tag{29}
\]

Thus the finite-exponent exclusion, all fixed moment bounds,
finite-time empirical concentration, zero initial heads, bounded
head speeds, a deterministic energy budget, and monotone positive
terminal loss are jointly consistent. The loss in (28) is not
claimed to equal the canonical network's squared residual, and the
hidden-layer equations are not realized. This example disproves the
inference from the listed estimates, not fitting of the actual model.

Even deterministic moment caps do not repair that abstract inference.
For this observation only, replace the iid lifetimes by the equally
weighted Gaussian absolute-value quantiles
$F^{-1}((i-1)/n)$, $i=1,\ldots,n$, and randomly permute their
indices; $F$ is the distribution function of $|G|$. Since
$u\mapsto F^{-1}(u)^p$ is increasing, its left Riemann sum is at
most its integral. Every empirical lifetime $p$-moment is therefore
at most $\mathbb E|G|^p$, for every $n,p$. With constant speed
$\sqrt{E_*}$, all the caps are deterministic, the energy remains
below $E_*$, and the empirical distribution has the same limiting
positive tail at every finite threshold. The same exclusion and
positive auxiliary terminal floor coexist.

## 7. What the strengthened result resolves

The canonical comparisons resolve the probability part of the
moment-bound proposal: fixed-$p$ all-time tightness yields
deterministic caps at every fixed horizon. They do not resolve the
growth part. The complete sufficient target is a strict comparison
$C_p<R_\delta(p)$ for each positive loss threshold, with sufficient
finite-witness tests in (19) and (24).

Proving only that every $C_p$ is finite would be useful dynamical
information, but it would leave this route to fitting incomplete.
A proof can close it by controlling the growth of $C_p$ against
the reservoir cost, improving the reservoir probability enough for
that comparison, or using additional canonical dynamics to exclude
a persistent floor directly. No such additional bridge is proved
in the assigned inputs or in this report.

## Internal check and input versions

On 2026-10-14, the supervising root read the complete candidate and
checked the fixed-time variance estimate, the one-quantile cap
argument, the profile comparison, and the Gaussian stopped-head
calculation. The root reported these arguments sound. The complete
mathematical candidate it read had SHA-256
`54aaf7775f03935742c4d58237c877e80bbfde54ce322f5b7036e12278bca425`.
Inline mathematics delimiters were subsequently repaired. The author
also corrected two minor points identified in the final check: (19)
and (24) are sufficient tests, and the displayed exponential example
uses positive lambda and beta at least one to ensure local Lipschitz
regularity. The main arguments were unchanged. This was a same-study
internal check with declared sources, not an independent promotion review.

The complete scientific source versions read and checked were:

| Source | SHA-256 |
| --- | --- |
| `FINITE_P_RESULT.md` | `0ef784a6791b8ff3638acc825a7712c46e8d1619fec28033b7fb6486c39e4047` |
| `FINITE_P_SAMPLING_ROUTE.md` | `2e8c7028c4bcca889f14c21dfa199033485cac8aa2259dea24001e0dd47fbcdd` |
| `RESERVOIR_CONCENTRATION_PROOF.md` | `8ec14f3130b82ec3a55d0b99532781f24208d70547329e590c2fa0ba480b3b8c` |
| `HEAD_ENERGY_BRIDGE.md` | `59b01957304f11d5f98d68bf4339947f20b86241689dde7a0888faed7301210e` |
