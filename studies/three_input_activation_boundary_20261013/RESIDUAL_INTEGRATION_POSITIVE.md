# Residual integration and angular escape for the three-input tanh flow

Status: independent theoretical route; exact identities and the stated deterministic escape criterion are derived below. The arbitrary-label, sufficiently-wide, all-time fitting target remains open. This report does not assert a population convergence theorem or an interchange of width and infinite training time.

Input scope: the supervisor's mathematical assignment, `docs/index.qmd`, and `docs/notation.qmd`; required research, proof, and canonical-notation skills and the neural-network reference were also read. No other study, route report, archived book, external scientific source, or numerical experiment was used. This file is the only output. The assignment's notation $A,W,w,U,Z,H,L$, unit inputs, and exact-zero readout override the book's alternate layer notation and small-random-readout convention.

The positive mechanism found here is a quantitative escape criterion in terms of the actual residual direction. It includes both trained hidden layers and requires no lower bound on a time-dependent feature Gram matrix. It is not sufficient to close the requested theorem: the equations below do not establish the required bound on residual-direction rotation. Finite total rotation, without a smallness bound, is insufficient for this argument.

## Model and exact residual clock

Let $x_1,x_2,x_3\in\mathbb R^d$ have unit length, with no pair parallel or antiparallel. Put $X=[x_1,x_2,x_3]\in\mathbb R^{d\times3}$, and fix $y\in\mathbb R^3$. The width is $n$, $A\in\mathbb R^{n\times d}$, $W\in\mathbb R^{n\times n}$, and $w\in\mathbb R^n$. Define

\[
U=\tanh(AX),\qquad Z=WU,\qquad H=\tanh Z,\qquad
f=\frac{H^\top w}{n},\qquad r=f-y,\qquad L=\frac{\|r\|_2^2}{3}.
\]

The activation and its derivative act entrywise. The initial entries of $A$ are independent $N(0,1)$, those of $W$ are independent $N(0,1/n)$, these matrices are independent, and $w(0)=0$ exactly. For sample $a$, write

\[
D_a=w\odot\operatorname{sech}^2 Z_a,\qquad
B_a=\operatorname{sech}^2(Ax_a)\odot W^\top D_a.
\]

With physical time $t$ and block mobilities $(n,1,n)$, the equations are

\[
\dot w=-\frac23 Hr,\qquad
\dot W=-\frac{2}{3n}\sum_{a=1}^3r_aD_aU_a^\top,\qquad
\dot A=-\frac23\sum_{a=1}^3r_aB_ax_a^\top.
\tag{1}
\]

The residual equation is $\dot r=-(2/3)Kr$, where the symmetric nonnegative matrix $K\in\mathbb R^{3\times3}$ has entries

\[
K_{ab}=\frac{H_a^\top H_b}{n}
+\frac{(U_a^\top U_b)(D_a^\top D_b)}{n^2}
+\frac{(x_a^\top x_b)(B_a^\top B_b)}{n}.
\tag{2}
\]

Consequently

\[
\dot L=-\frac49r^\top Kr
=-\frac{\|\dot w\|_2^2}{n}-\|\dot W\|_F^2
-\frac{\|\dot A\|_F^2}{n}.
\tag{3}
\]

There is no finite-time explosion. Indeed, $\|r(t)\|_2\le\|y\|_2$, bounded activations give $\|\dot w\|_2/\sqrt n\le(2/3)\sqrt3\|y\|_2$, and then

\[
\|\dot W\|_F\le\frac23\sqrt3\|y\|_2\frac{\|w\|_2}{\sqrt n},\qquad
\frac{\|\dot A\|_F}{\sqrt n}
\le\frac23\sqrt3\|y\|_2\|W\|_{\mathrm{op}}
\frac{\|w\|_2}{\sqrt n}.
\]

These bounds successively control $w,W,A$ on every finite interval, so the smooth local solution extends globally.

If $y=0$, the initial state already fits and the flow is stationary. Henceforth set $Y=\|y\|_2>0$. Whenever $R(t):=\|r(t)\|_2>0$, define the unit residual direction $u(t)=r(t)/R(t)\in\mathbb S^2$ and the residual clock

\[
s(t)=\frac23\int_0^tR(\tau)\,d\tau.
\tag{4}
\]

Subscripts $s$ denote derivatives in this clock. In particular,

\[
w_s=-Hu,\qquad
W_s=-\frac1n\sum_a u_aD_aU_a^\top,\qquad
A_s=-\sum_a u_aB_ax_a^\top,
\tag{5}
\]

and

\[
r_s=-Ku,\qquad R_s=-u^\top Ku,\qquad
u_s=-\frac{Ku-(u^\top Ku)u}{R}.
\tag{6}
\]

If $L(t)\to L_\infty>0$, then $R(t)\to R_\infty=\sqrt{3L_\infty}>0$, so $s(t)\to\infty$. Thus all claims excluding positive limiting loss may legitimately use an infinite residual-clock horizon; the same assertion is not assumed when the loss tends to zero.

## The exact variable-direction acceleration

For sample $a$, let $S_a$ and $T_a$ be the diagonal $n\times n$ matrices

\[
S_a=\operatorname{diag}(\operatorname{sech}^2Z_a),\qquad
T_a=\operatorname{diag}(\operatorname{sech}^2(Ax_a)).
\]

Let $Q_U=U^\top U/n$. For any $\xi\in\mathbb R^3$, define the diagonal matrix $M_\xi^{(W)}\in\mathbb R^{n\times n}$ by

\[
(M_\xi^{(W)})_{ii}
=\left\|\frac1{\sqrt n}\sum_a \xi_a(S_a)_{ii}U_a\right\|_2^2
=\sum_{a,b}\xi_a\xi_b(S_a)_{ii}(S_b)_{ii}(Q_U)_{ab}.
\tag{7}
\]

Define the linear map $C_\xi:\mathbb R^n\to\mathbb R^{n\times d}$ by

\[
C_\xi q=\sum_a \xi_aT_aW^\top S_aq\,x_a^\top,
\qquad
M_\xi=M_\xi^{(W)}+C_\xi^*C_\xi.
\tag{8}
\]

Here $C_\xi^*$ is the adjoint for the ordinary Euclidean and Frobenius pairings. Therefore $M_\xi$ is symmetric nonnegative without assumptions on $X$, $U$, or their ranks. The diagonal term comes from training $W$, and $C_\xi^*C_\xi$ comes from training $A$.

To verify the chain rule, the $W$ contribution to $\sum_a u_a(H_a)_s$ is

\[
\sum_a u_aS_aW_sU_a
=-\frac1n\sum_{a,b}u_au_bS_aS_bw\,(U_b^\top U_a)
=-M_u^{(W)}w.
\]

The derivative in an $A$-direction $E\in\mathbb R^{n\times d}$ of $Hu$ is $\sum_a u_a S_aWT_aEx_a=C_u^*E$. Since $A_s=-C_uw$, its contribution is $-C_u^*C_uw$. Thus

\[
H_su=-M_uw,\qquad
w_{ss}=M_uw-Hu_s.
\tag{9}
\]

The first identity differentiates $H$ while holding the displayed $u$ fixed in that product; the second includes its actual derivative. In physical time the corresponding exact identity is

\[
\ddot w=\frac49M_rw-\frac23H\dot r
=\frac49M_rw+\frac49HKr.
\tag{10}
\]

No sign has been assigned to the last term in (10). Equation (9) exposes its angular component more usefully: radial residual decay is absorbed into the clock, while the entire potentially adverse forcing is $-Hu_s$.

The same definitions give the identity

\[
u^\top Ku
=\frac{\|Hu\|_2^2+w^\top M_uw}{n}
=\frac{\|w_s\|_2^2+w^\top M_uw}{n}.
\tag{11}
\]

In particular, hidden learning adds nonnegative dissipation. Its contribution to readout acceleration is also nonnegative after pairing with $w$. Neither fact controls the angular forcing automatically.

## A quantitative angular budget for fitting

Define the readout RMS $v(s)=\|w(s)\|_2/\sqrt n$, and let

\[
a_0=\frac{\|H(0)u(0)\|_2}{\sqrt n},\qquad
\mathcal A(s)=\int_0^s\frac{\|H(\sigma)u_s(\sigma)\|_2}{\sqrt n}\,d\sigma,
\qquad
\mathcal V(s)=\int_0^s\|u_s(\sigma)\|_2\,d\sigma.
\tag{12}
\]

The quantity $\mathcal A$ weights direction changes by their actual action through the current feature matrix. Since $\|H\|_{\mathrm{op}}/\sqrt n\le\sqrt3$, one has $\mathcal A(s)\le\sqrt3\mathcal V(s)$. The variation $\mathcal V$ is unchanged by passing between physical and residual time.

Assume $a_0>0$. The exact zero-head initialization implies $v_s(0+)=a_0$. At a time with $v>0$, differentiating the norm and using (9) gives

\[
v_{ss}
=\frac{\|w_s\|_2^2-(w^\top w_s)^2/\|w\|_2^2
+w^\top M_uw-w^\top Hu_s}{\sqrt n\,\|w\|_2}
\ge-\frac{\|Hu_s\|_2}{\sqrt n}.
\tag{13}
\]

Therefore, on every interval where $\mathcal A(s)<a_0$,

\[
v_s(s)\ge a_0-\mathcal A(s)>0,
\qquad
R_s(s)\le-v_s(s)^2\le-[a_0-\mathcal A(s)]^2.
\tag{14}
\]

The norm causes no hidden differentiability assumption: initially $v(s)>0$ for small positive $s$. If it had a first later zero before $\mathcal A=a_0$, integration of (13) would make $v$ strictly increasing up to that zero, a contradiction. Thus all differentiations used in (14) remain valid on the asserted interval.

Integrating yields the concrete criterion

\[
R(s)\le Y-\int_0^s[a_0-\mathcal A(\sigma)]^2\,d\sigma
\quad\text{whenever }\mathcal A(s)<a_0.
\tag{15}
\]

This has two consequences for the actual finite-width flow:

1. If the loss has a positive limit, then necessarily
   \[
   \mathcal A(\infty)\ge a_0,
   \qquad \mathcal V(\infty)\ge a_0/\sqrt3.
   \tag{16}
   \]
   Indeed, if $\mathcal A(\infty)<a_0$, the right side of (15) becomes negative at finite $s$, whereas positive limiting loss ensures $s\to\infty$.
2. If the actual trajectory satisfies $\mathcal V(s)\le a_0/(2\sqrt3)$ throughout its residual-clock domain, then its loss decays exponentially in physical time as specified in (18), and
   \[
   R(s)\le Y-\frac{a_0^2}{4}s,
   \qquad s(\infty)\le\frac{4Y}{a_0^2}.
   \tag{17}
   \]
   Here $s(\infty)$ denotes the total residual-clock length. The statement does not claim exact fitting at finite physical time. In physical time, the differential form of (17) gives
   \[
   \dot R\le-\frac{a_0^2}{6}R,
   \qquad L(t)\le L(0)e^{-a_0^2t/3}.
   \tag{18}
   \]

These are not uniform-Gram arguments: individual eigenvalues of $K$, $Q_U$, or $H^\top H/n$ may approach zero. The small angular budget controls the acceleration of the readout norm instead. Nevertheless, the angular budget is an unproved hypothesis for the requested arbitrary-label flow. Equations (16)–(18) must not be cited as an unconditional fitting theorem for that flow.

## Gaussian initialization supplies a nonvanishing initial slope

This section verifies a strictly positive large-width limit for $a_0$, and hence a high-probability nonvanishing initial slope, even when $X$ has rank two. The deterministic angular criterion above separately assumes $a_0>0$.

Let $g\sim N(0,I_d)$ and define

\[
Q_{ab}=\mathbb E[\tanh(g^\top x_a)\tanh(g^\top x_b)].
\tag{19}
\]

Then $Q$ is strictly positive definite. To prove this, suppose $c^\top Qc=0$. The continuous function $\sum_a c_a\tanh(g^\top x_a)$ vanishes for all $g$, because a nonzero value would persist on an open set of positive Gaussian probability. Choose $p\in\mathbb R^d$ such that all $q_a=p^\top x_a$ are nonzero and the squares $q_a^2$ are pairwise distinct. Such $p$ exists outside the finite union of proper hyperplanes orthogonal to $x_a$ and $x_a\pm x_b$. Along $g=tp$, the coefficients of $t,t^3,t^5$ in the identity are zero. The expansion

\[
\tanh z=z-\frac{z^3}{3}+\frac{2z^5}{15}+O(z^7)
\]

then gives $\sum_a c_aq_a^{2k+1}=0$ for $k=0,1,2$. The determinant of this system is, up to sign, $q_1q_2q_3\prod_{a<b}(q_b^2-q_a^2)\ne0$, so $c=0$.

At initialization, $U(0)^\top U(0)/n\to Q$ in probability: each entry is the average of bounded independent identically distributed variables, and Chebyshev's inequality applies entrywise. Conditional on $U(0)$, the rows $Z_i(0)$ are independent centered Gaussian vectors with covariance $U(0)^\top U(0)/n$. Thus, with $u_0=-y/Y$,

\[
a_0^2\longrightarrow
\alpha^2:=\mathbb E[(u_0^\top\tanh G)^2]>0,
\qquad G\sim N(0,Q),
\tag{20}
\]

in probability as $n\to\infty$. For completeness, conditional on $U(0)$, the summands defining $a_0^2$ lie in $[0,3]$, so their empirical mean differs from its conditional mean by a quantity with variance at most $9/n$. That conditional mean is continuous in the covariance near $Q>0$: couple the Gaussians as $Q_n^{1/2}\xi$, where $\xi\sim N(0,I_3)$, use continuity of the finite-dimensional positive square root, and apply bounded convergence. Finally, a nondegenerate Gaussian $G$ has full support, so the nonzero linear functional $u_0^\top h$ cannot vanish almost surely on $h=\tanh G\in(-1,1)^3$.

Consequently, with probability tending to one, any positive-loss asymptote must accumulate residual angular variation at least $(\alpha-o(1))/\sqrt3$. This is a necessary-motion statement at large width, not a proof that the motion cannot occur. It involves no population training equation and no infinite-time width exchange.

## Why finite angular variation does not close the argument

Suppose hypothetically that $R_\infty>0$. Equations (6) and (11) give

\[
\int_0^\infty\frac{\|w_s\|_2^2}{n}\,ds\le Y-R_\infty<\infty.
\tag{21}
\]

It follows that $\|w(s)\|_2/\sqrt{ns}\to0$. Indeed, for any fixed $S$, Cauchy–Schwarz bounds the increment from $S$ to $s$, and division by $\sqrt s$ gives a limiting upper bound $(\int_S^\infty\|w_\sigma\|_2^2/n\,d\sigma)^{1/2}$, which tends to zero as $S\to\infty$.

The squared readout norm has the further exact identity

\[
\left(\frac{\|w\|_2^2}{2n}\right)_s
=-u^\top f=-R-y^\top u.
\tag{22}
\]

If $u(s)\to u_\infty$—in particular if $\mathcal V(\infty)<\infty$—then (21), (22), and Cesàro averaging imply

\[
y^\top u_\infty=-R_\infty,
\qquad f_\infty=y+R_\infty u_\infty,
\qquad f_\infty^\top r_\infty=0.
\tag{23}
\]

The angle between $u_0=-y/Y$ and $u_\infty$ is therefore $\arccos(R_\infty/Y)$. This condition is compatible with a positive $R_\infty<Y$. Likewise, a finite angular path can have length exceeding $a_0/\sqrt3$, satisfying (16). Consequently, neither convergence of the residual direction nor finite total angular variation, by itself, contradicts the exact identities. This is a limitation of the route, not a constructed bad trajectory or a negative example for the network.

The flow only provides directly

\[
\|u_s\|_2^2
=\frac{u^\top K^2u-(u^\top Ku)^2}{R^2}
\le\frac{\|K\|_{\mathrm{op}}\,u^\top Ku}{R^2}.
\tag{24}
\]

Dissipation controls the integral of $u^\top Ku$; it does not control the integral of its square root over an infinite horizon. Even a uniform upper bound on $\|K\|_{\mathrm{op}}$ would therefore supply, under $R_\infty>0$, only an $L^2$ bound on angular speed. No $L^1$ bound, much less the small bound in (17), follows from (24).

## The convex-readout comparator and its exact missing term

Let $b\in\mathbb R^n$ be any fixed readout comparator and define its prediction on the current hidden features by $f_b(s)=H(s)^\top b/n$. Set $E_b(s)=\|w(s)-b\|_2^2/(2n)$. From (5),

\[
(E_b)_s=-R+u^\top(f_b-y),
\qquad
\int_0^S R(s)\,ds
\le\frac{\|b\|_2^2}{2n}
+\int_0^S u(s)^\top(f_b(s)-y)\,ds.
\tag{25}
\]

If $Q_H(0)=H(0)^\top H(0)/n$ is invertible, the concrete initialization-based choice

\[
b=H(0)Q_H(0)^{-1}y,
\qquad f_b(0)=y,
\qquad \frac{\|b\|_2^2}{n}=y^\top Q_H(0)^{-1}y
\tag{26}
\]

makes the initial comparator exact. It does not make $f_b(s)=y$ later. In (25) the unclosed quantity is precisely

\[
\int_0^S u(s)^\top\frac{[H(s)-H(0)]^\top b}{n}\,ds.
\tag{27}
\]

Its sign is not controlled by the positivity of $M_u$: the corresponding differentiated pairing involves $b^\top M_uw$, which need not be nonnegative. Bounds from $|H_{ia}|\le1$ allow (27) to grow linearly with $S$, exactly the scale needed to offset the left side of (25) when $R_\infty>0$.

A moving interpolant $b(s)=H(s)Q_H(s)^{-1}y$, whenever defined, replaces (27) by a transport term involving $(w-b)^\top b_s/n$. Controlling that derivative would require estimates on the current inverse feature Gram and its variation, or another substantive transport estimate. It cannot be omitted on the ground that the loss is convex in the readout at each fixed hidden state.

## Remaining proof obligation

The requested unconditional conclusion is not established by this route. What is established here is the exact all-layer acceleration (9), the residual-aligned decomposition (11), and the quantitative rotation requirement (16), with its nonvanishing Gaussian scale (20). These apply to the stated deep scaling and exact-zero readout, including rank-two three-input geometry.

To convert this mechanism into an arbitrary-label fitting proof, one must still derive from the actual flow a restriction that rules out spending the angular budget in (16), or prove a renewed escape estimate after that budget is spent. The alternative comparator route needs a sublinear upper bound on (27) under a positive-loss hypothesis. Positive initial Gaussian feature rank, nonnegative hidden-layer dissipation, and finite energy do not supply either estimate.

No assertion is made that these missing estimates are false, that positive-loss trajectories exist, or that a finite-width counterexample disproves a large-width theorem. No population support argument has been silently substituted for finite-width dynamics. A population theorem, if subsequently obtained, would still need its own compact-time approximation and limit-order statement before being transferred to sufficiently wide finite networks.
