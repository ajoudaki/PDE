# Correlated carrier moments: history control and a causal continuation criterion

Status: partial theoretical result; not promoted. The requested normalized
carrier moment of order strictly above two remains open. This note proves a
stronger all-time second-moment bound for coordinate history envelopes, and
identifies a sufficient integrated trace estimate that permits continuation
through an arbitrary finite residual budget. It also gives an explicit
network-state obstruction to obtaining the needed trace estimate from the
available deterministic state bounds alone.

The scoped assignment allowed the prompt, CORRELATED_DYNAMICS.md,
CORRELATED_ROW_GEOMETRY.md, CORRELATED_ALTERNATIVE.md, and the complete current
paper/compact_foundations.tex. Those are the scientific inputs actually read;
no other study or archived book was read. Required proof, research, and
notation skills were applied. No experiment was run.

## Setup and the remaining target

Fix the unit training inputs $v_1,\ldots,v_m\in\mathbb R^d$, their Gram
matrix $G_{ab}=v_a^\top v_b$, and fixed labels $y\in\mathbb R^m$. Use the
first matrix notation of CORRELATED_ALTERNATIVE.md:

\[
 U_a=\phi_1(Av_a),\qquad Z_a=WU_a,\qquad H_a=\phi_2(Z_a),
 \qquad f_a=w^\top H_a/n,\qquad r=f-y,
\]

where $A\in\mathbb R^{n\times d}$, $W\in\mathbb R^{n\times n}$, and

\[
 g(z)=\phi_1'(z)=c e^{-e^{z^4}},\qquad |\phi_1(z)|\le1,
 \qquad \phi_2(z)=z(1+z^2)^{-1/4}.
\]

The backward vectors and exact flow, with $\gamma=2/m$, are

\[
\begin{aligned}
 \delta_a&=w\odot\phi_2'(Z_a),& k_a&=W^\top\delta_a,\\
 \dot A&=-\gamma\sum_a r_a[g(Av_a)\odot k_a]v_a^\top,&
 \dot W&=-\frac\gamma n\sum_a r_a\delta_a U_a^\top,&
 \dot w&=-\gamma\sum_a r_aH_a.
\end{aligned} \tag{1}
\]

The loss is $\|r\|_2^2/m$, with block mobilities $(n,1,n)$.
Initialization is independent standard Gaussian $A$, independent
$W_{ij}(0)\sim N(0,1/n)$, and $w(0)=0$. The dense results grant, on their
specified event, constants independent of width such that

\[
 \sup_t\|W(t)\|_{\rm op}+\sup_t\|w(t)\|_{2,n}\le C,
 \qquad S(t):=\int_0^t\|r(u)\|_2du\le S_*<\infty,
 \qquad \sup_t\|w(t)\|_{4,n}\le C. \tag{2}
\]

Here $\|x\|_{p,n}=(n^{-1}\sum_i|x_i|^p)^{1/p}$. The same-study inputs
also give an $L^4$ bound on the coordinate history envelope of $\delta$,
and the residual-clock modulus

\[
 \|\delta_a(t)-\delta_a(u)\|_{2,n}
 \le C\bigl(|S(t)-S(u)|+|S(t)-S(u)|^{1/2}\bigr). \tag{3}
\]

Constants below may depend on the fixed problem, the constants in (2), and
$S_*$, but not on $n$. The objective is a uniform normalized $L^p$
bound for $k_a$, with some fixed $p>2$, or a maximum bound
$O(n^\alpha\operatorname{polylog}n)$ with fixed $\alpha<1/2$. Neither is
claimed here.

## A logarithmic bound for the entire carrier history

Define the coordinate envelope

\[
 K_j=\max_{a\le m}\sup_{t\ge0}|k_{ja}(t)|.
\]

**Proposition 1.** Under (1)--(3),

\[
 \|K\|_{2,n}\le C\log(en). \tag{4}
\]

Consequently, for every $M>0$, the number of first-layer coordinates whose
carrier ever exceeds $M$, at any training sample, is at most

\[
 \#\{j:K_j>M\}\le \frac{Cn\log^2(en)}{M^2}. \tag{5}
\]

The previous direct total-variation estimate in CORRELATED_ALTERNATIVE.md
gave $Cn^{3/2}/M^2$. Thus (5) improves the count by essentially $n^{1/2}$.
It is not an $L^p$ estimate for $p>2$.

*Proof.* Use residual activity $s=S(t)$ as the clock, freezing every
parameter after its limiting activity. If $S_*=0$, the conclusion is
immediate. Otherwise the curves are defined on $[0,S_*]$. At positive
residual, the coefficients $h_a=r_a/\|r\|_2$ satisfy
$\sum_a|h_a|\le\sqrt m$. Dividing (1) by $\|r\|_2$, the operator and RMS
bounds give

\[
 \|W_s\|_{\rm op}+\|w_s\|_{2,n}
 +\|(U_a)_s\|_{2,n}+\|(Z_a)_s\|_{2,n}\le C. \tag{6}
\]

For example $\|k_a\|_{2,n}\le\|W\|_{\rm op}\|w\|_{2,n}$, the first
equation bounds $A_s/\sqrt n$ in Frobenius norm, and bounded $g$ bounds
$(U_a)_s$. The product $Z_a=WU_a$ then gives its last bound.
These estimates also show that each curve has a continuous limiting value
in this clock.

Since $\|w\|_\infty\le n^{1/4}\|w\|_{4,n}$, and both derivatives
$\phi_2',\phi_2''$ are bounded on the real axis,

\[
 \|(\delta_a)_s\|_{2,n}
 \le C\|w_s\|_{2,n}+C\|w\|_\infty\|(Z_a)_s\|_{2,n}
 \le C n^{1/4}.
\]

Differentiating $k_a=W^\top\delta_a$ therefore gives

\[
 \|(k_a)_s\|_{2,n}\le Cn^{1/4}. \tag{7}
\]

On the other hand, (3), the Lipschitz estimate for $W$ from (6), and the
RMS bound for $\delta_a$ imply

\[
 \|k_a(s)-k_a(u)\|_{2,n}\le C|s-u|^{1/2}. \tag{8}
\]

The term proportional to $|s-u|$ is absorbed using $s,u\in[0,S_*]$.
Rescale this interval to $[0,1]$. For a dyadic mesh of level $\ell\ge1$,
pair each mesh point with its parent in the preceding mesh, and write

\[
 D_{\ell,j}=\max_{0\le b\le2^\ell}
 \left|k_{ja}(b2^{-\ell})-
 k_{ja}(\lfloor b/2\rfloor2^{-(\ell-1)})\right|.
\]

The square of a maximum is bounded by the sum of squares. The mesh has at
most $2^\ell+1$ increments, each of length at most $2^{-\ell}$. Applying
(7) and (8) separately gives

\[
 \|D_\ell\|_{2,n}
 \le C\min\{1,n^{1/4}2^{-\ell/2}\}. \tag{9}
\]

For each time, telescope along its dyadic approximants. Continuity gives,
coordinatewise, its absolute value bounded by the two initial mesh values
plus $\sum_{\ell\ge1}D_{\ell,j}$. The initial values have normalized
$L^2$ norm bounded by $C$. Minkowski and (9) yield

\[
 \left\|\sup_s|k_{ja}(s)|\right\|_{2,n}
 \le C+C\sum_{\ell\ge1}\min\{1,n^{1/4}2^{-\ell/2}\}
 \le C\log(en). \tag{10}
\]

Indeed there are at most $1+\tfrac12\log_2 n$ terms before the geometric
decay begins, and the remaining sum is bounded. Summing squared envelopes
over the fixed sample set proves (4). Markov's deterministic counting
inequality proves (5). The argument uses neither a Gaussian independence
claim for the evolving signal nor a cavity comparison. ∎

The instantaneous RMS bound still only implies
$\max_j|k_{ja}|\le C\sqrt n$. Thus (4) does not improve the worst-coordinate
power. In particular, (5) by itself does not validate a construction that
retains exceptional neurons: the dynamical coupling errors identified in
CORRELATED_ALTERNATIVE.md remain.

## Partial kernel integrals are sufficient for causal continuation

For a fixed first-layer row $j$, collect its sample coordinates as

\[
 U_j(s)=(U_{j1}(s),\ldots,U_{jm}(s))^\top,
 \qquad k_j(s)=(k_{j1}(s),\ldots,k_{jm}(s))^\top.
\]

The exact first-layer equation in residual activity is

\[
 (U_j)_s=-\gamma\operatorname{diag}(g(Av_a)_j)_{a=1}^m
 G\operatorname{diag}(h_a g(Av_a)_j)_{a=1}^m k_j.
\]

Consequently, for $L_1=\sup g$,

\[
 \|U_j(s)\|_2\le\sqrt m,\qquad
 \|(U_j)_s\|_2\le C_0\|k_j(s)\|_2,
 \qquad C_0=\gamma mL_1^2. \tag{11}
\]

Here $|h_a|\le1$ and $\|G\|_{\rm op}\le m$ were used.

**Proposition 2 (deterministic conditional criterion).** In this proposition
both $t$ and $s$ denote residual activity. Suppose a valid representation of the actual carrier, on $0\le t\le S_*$, is

\[
 k_j(t)=b_j(t)+\int_0^t M_j(t,s)U_j(s)\,ds, \tag{12}
\]

where $M_j(t,s)\in\mathbb R^{m\times m}$ is integrable in $s$, and let

\[
 b_j^*=\sup_{t\le S_*}\|b_j(t)\|_2,\qquad
 P_j(t,u)=\int_0^u M_j(t,s)\,ds\quad(0\le u\le t).
\]

If a deterministic $H\ge0$ obeys

\[
 \sup_{j,\,0\le u\le t\le S_*}\|P_j(t,u)\|_{\rm op}\le H, \tag{13}
\]

then

\[
 \sup_{t\le S_*}\|k_j(t)\|_2
 \le (b_j^*+H\sqrt m)e^{C_0HS_*}. \tag{14}
\]

In particular, there is no smallness condition on $S_*$.

*Proof.* For each fixed terminal time $t$, integration by parts in $s$
is valid because $U_j$ is absolutely continuous and $P_j(t,\cdot)$ is
an absolutely continuous primitive:

\[
 \int_0^t M_j(t,s)U_j(s)ds
 =P_j(t,t)U_j(t)-\int_0^t P_j(t,s)(U_j)_s(s)ds.
\]

Equations (11)--(13) imply

\[
 \|k_j(t)\|_2\le b_j^*+H\sqrt m
              +C_0H\int_0^t\|k_j(s)\|_2ds.
\]

For completeness, put $v(t)=b_j^*+H\sqrt m+C_0H\int_0^t\|k_j(s)\|_2ds$.
Then $\|k_j(t)\|_2\le v(t)$, $v(0)=b_j^*+H\sqrt m$, and
$v'\le C_0Hv$. Multiplying by $e^{-C_0Ht}$ and integrating proves
(14), including $H=0$. ∎

In a cavity application, $b_j$ may include the Gaussian reference,
the uniformly bounded learned-column correction, the direct port trace,
and a comparison remainder, provided those terms have already been bounded.
The memory matrix in (12) contains the residual direction and the trace
$n^{-1}\operatorname{tr}(B_a(t)J(t,s)B_b(s)^\top)$, with
$B_a=D_\Theta\delta_a$ and retained variational propagator $J$.
This paragraph is an application blueprint, not a claim that the required
full-versus-cavity expansion has been proved globally.

If the $b_j^*$ in (12) have the already available subGaussian reference
envelopes plus a bounded correction, (14) gives every fixed normalized
carrier moment for width-independent $H$; for the maximum, a union bound
gives $O_H(\sqrt{\log n})$ at polynomial confidence. Independence between
different rows is unnecessary for that union bound or for expectation bounds
on empirical moments. More generally, replacing $H$ by $H_n$ gives the
explicit maximum estimate

\[
 O\bigl((\sqrt{\log n}+H_n)e^{C_0S_*H_n}\bigr). \tag{15}
\]

Thus an integrated estimate $H_n=o(\log n)$ would give a subpolynomial
maximum in this conditional representation. If $H_n\le c\log n$ with
$C_0S_*c<1/2$, (15) would still give a fixed power below $1/2$, after
slightly increasing that exponent. These consequences concern (12)--(13);
they do not establish the separate nonlinear comparison needed to derive
(12).

This criterion is weaker than a uniform absolute bound on the trace kernel.
It retains cancellations in time. The condition includes **all partial
integrals at a fixed terminal time**, not just $P_j(t,t)$.

## Why protected sign patterns do not yet establish (13)

Nearly frozen row groups with linearly spanning sign patterns can constrain
the complete memory response $P_j(t,t)s_\ell$, when the cavity kernels
are shown to be common up to a controlled error. Their carrier RMS can then
bound this complete response on every spanning pattern. This is a possible
way to control $P_j(t,t)$.

The integration-by-parts proof instead needs $P_j(t,u)$ with $u<t$ and
the same terminal state $t$. Observations of frozen rows at time $u$
constrain $P_j(u,u)$, which contains a different propagator and endpoint.
No identity equating these two matrices is available in the assigned
sources.

The distinction cannot be dropped for a general causal kernel. For example,

\[
 \widetilde M_N(t,s)=N\left(\frac{2s}{t}-1\right),\qquad t>0,
\]

with zero kernel at $t=0$. Its complete integral is zero for every $t$,
but $\int_0^{t/2}\widetilde M_N(t,s)ds=-Nt/4$. Thus a bound for all
$P(t,t)$ alone gives no bound for the partial primitives in (13), even
for a real scalar causal kernel. No claim is made that this example is a
neural variational kernel; excluding such behavior requires its additional
gradient-flow structure.

## Deterministic state bounds do not control frozen trace propagation

The following example lies in the actual two-hidden-layer architecture. Its
role is to test deterministic trace estimates from state caps. It is not
asserted to lie on the zero-readout training trajectory.

Take one sample, $m=d=1$, $v_1=1$, label $y_1=1$, and choose $a>0$.
At the state under consideration let

\[
 A=(-a,0,\ldots,0)^\top,\quad W=W_0,\quad
 q=W_0e_1,\quad w=\sqrt n\,q,\quad u=\phi_1(-a).
 \tag{16}
\]

The initialized matrix $W_0$ has independent $N(0,1/n)$ entries.
With probability tending to one,

\[
 \|W_0\|_{\rm op}\le C,\quad
 \tfrac12\le\|q\|_2^2\le2,\quad
 n\sum_iq_i^4\le C,\quad \max_i|q_i|=o(1).
\]

The column assertions follow by the law of large numbers for standard
Gaussian squares and fourth powers and the Gaussian maximum tail; the
operator assertion is the elementary net bound already supplied in
CORRELATED_DYNAMICS.md. Consequently the operator, readout RMS, readout
normalized fourth moment, and first-row maximum are all bounded independently
of width. At this state $Z=uq$, and

\[
 k_1=\sqrt n\sum_iq_i^2\phi_2'(uq_i)\ge c\sqrt n,
 \qquad |f|\le |u|\|q\|_2^2/\sqrt n. \tag{17}
\]

The first inequality uses $\phi_2'(0)=1$ and $\max_i|q_i|\to0$, and the
second uses $|\phi_2(z)|\le|z|$. Thus $r=f-1\le-1/2$ eventually.
The overall normalized carrier RMS is nevertheless bounded by
$\|W_0\|_{\rm op}\|w\|_{2,n}$.

Use mobility coordinates $\Theta=(A,\sqrt nW,w)$ and $F=nf$. The exact
linearized gradient-flow generator at this fixed state is the real symmetric
matrix

\[
 L=-\gamma\left(\frac{\nabla_\Theta F\nabla_\Theta F^\top}{n}
                         +rD_\Theta^2F\right). \tag{18}
\]

Let $e$ be the unit coordinate changing $A_1$. Direct differentiation
gives

\[
 D_eF=g(-a)k_1,\qquad
 D_e^2F=g'(-a)k_1+
 g(-a)^2\sum_iw_i\phi_2''(uq_i)q_i^2. \tag{19}
\]

Here $g'(-a)>0$. Since $\phi_2''(0)=0$ and its derivative is bounded near
zero, the absolute value of the second term in (19) is at most
$C\sqrt n\sum_iq_i^4=O(n^{-1/2})$. The negative Gram contribution
$(D_eF)^2/n$ is bounded. Equations (17)--(19) therefore imply

\[
 e^\top Le\ge c_1\sqrt n. \tag{20}
\]

Freeze this generator, writing $J_\tau=e^{\tau L}$, and let
$C_U=D_\Theta U$. The first-column contribution to the positive matrix
$C_U^\top C_U$ is $g(-a)^2ee^\top$. By the spectral decomposition of
the symmetric matrix $L$ and scalar Jensen's inequality for the exponential,

\[
 \frac1n\operatorname{tr}(C_UJ_\tau C_U^\top)
 \ge\frac{g(-a)^2}{n}\,e^\top e^{\tau L}e
 \ge\frac{g(-a)^2}{n}\exp(\tau e^\top Le)
 \ge\frac{g(-a)^2}{n}e^{c_1\tau\sqrt n}. \tag{21}
\]

Thus no width-independent bound on such frozen endpoint traces follows
from the listed operator, row, and readout moment caps alone. The example
also shows why replacing the time-dependent trace proof by a deterministic
operator Grönwall estimate from those caps cannot settle the problem.

Equation (21) does **not** refute a bound for the actual training propagator:
the state (16) has an adaptive nonzero readout, the true vector field moves
away from it, and no reachability from $w(0)=0$ was proved. The missing
ingredient must use trajectory information, cancellation, or a stronger
probabilistic invariant.

## Check record and precise conclusion

The author checked all displayed estimates by direct substitution and
inequalities, including zero residual, the frozen activity suffix,
normalization in the dyadic sum, the fixed-terminal-time integration by
parts, and the sign of the residual Hessian in (18)--(20). This is an author
check, not an independent review or promotion check.

The scientific source hashes at this check were:

- CORRELATED_DYNAMICS.md: `21c422f79e6b607f7c661de806178d0e09e3acae1fd67696aff1453b47b0ed41`.
- CORRELATED_ROW_GEOMETRY.md: `95c3b23336c700da0772c7f463ab1a5e85a2d7b301f8238848c9019cdee0653a`.
- CORRELATED_ALTERNATIVE.md: `2f32994943305b1b655853597c0a49c968e159b632a2a0bc744e460de1dfd254`.
- paper/compact_foundations.tex: `44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a`.

The unconditional new estimate is (4)--(5). The new sufficient continuation
criterion is (12)--(14), which replaces pointwise trace control by control of
all partial kernel integrals. Its hypothesis (13), together with the global
nonlinear cavity comparison required to obtain (12), remains unproved.
The frozen-state calculation is a route-specific obstruction to deducing
that hypothesis from the known deterministic state bounds alone. No
$p>2$ carrier theorem or unconditional correlated compression theorem is
claimed.
