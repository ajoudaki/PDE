# Check of the positive continuation and angular criteria

Date: 2026-10-13. Checker: scoped agent persistent_gaussian_positive.
This is a same-study mathematical cross-check, not an independent promotion
review. Only the two assigned reports were read for this audit; the required
research, proof and canonical-notation instructions were reused. No numerical
experiment was run, and no source report was edited.

The complete audited inputs were:

- POSITIVE_SUPPORT_THEOREM.md, SHA-256
  bb664697a0f9f17585fc1b86b28ca6571671e0c0b7bc8d45a6754e9a01ab639d.
- RESIDUAL_INTEGRATION_POSITIVE.md, SHA-256
  6ec8cb6028937ed13a3f8c1a3559212741dc8f27ca40962f0c7833ea92cefc42.

**Verdict:** the deterministic continuation theorem, its singular-value
improvement, energy envelopes, conditional finite-width transfer, residual
angular criterion and Gaussian large-width initial-slope argument pass this
check for their stated scopes. There is one minor distinction in the wording
of the initial-slope section, explained and completed below. None of these
results establishes unconditional arbitrary-label fitting.

## Model and continuation constants

Both reports use unit inputs, three samples, width $n$, the forward pass
$U=\tanh(AX)$, $H=\tanh(WU)$, $f=H^\top w/n$, residual $r=f-y$,
loss $\mathcal L=\|r\|_2^2/3$, and parameter mobilities $(n,1,n)$.
Let $R=\|r\|_2$. At a switching time $T$, write
$q=\|w(T)\|_2/\sqrt n$, $B=\|W(T)\|_{\mathrm{op}}$, and assume
$H(T)^\top H(T)/n\succeq\lambda I_3$ with $\lambda>0$.
The condition itself forces $n\ge3$ and $\lambda\le1$.

Translate the switching time to zero and set $c=2/\sqrt3$,
$S(t)=\int_0^t R(\tau)\,d\tau$, and
$D(S)=cqS+c^2S^2/2$. Direct reconstruction from the three block equations gives

\[
\begin{aligned}
\|\dot w\|_2/\sqrt n&\le cR,\\
\|\dot W\|_F&\le cR\,\|w\|_2/\sqrt n,\\
\|\dot A\|_F/\sqrt n&\le
 cR\,\|W\|_{\mathrm{op}}\,\|w\|_2/\sqrt n.
\end{aligned}
\]

Their successive integrals are $q+cS$, $D(S)$, and
$BD(S)+D(S)^2/2$, respectively. In the last step,
$dD=c(q+cS)\,dS$ and $\|W\|_{\mathrm{op}}\le B+D$.
The two activation Lipschitz bounds consequently give

\[
\frac{\|H_a(t)-H_a(0)\|_2}{\sqrt n}
\le E(D):=(1+B^2)D+\frac B2D^2.
\]

The resulting operator perturbation is at most $\sqrt3 E(D)$ for $H/\sqrt n$.
Put

\[
C=1+B^2+B/2,\qquad
d_*=\frac{\sqrt\lambda}{6C},\qquad
S_*=\frac{\sqrt{q^2+2d_*}-q}{c}.
\]

Then $D(S_*)=d_*\le1/6$. Whenever $S\le S_*$,
$E(D)\le Cd_*=\sqrt\lambda/6$, so the triangle inequality for
$H(t)v/\sqrt n$, uniformly over unit $v\in\mathbb R^3$, gives

\[
\lambda_{\min}(H(t)^\top H(t)/n)
\ge\lambda\left(1-\frac1{2\sqrt3}\right)^2
=\lambda\left(\frac{13}{12}-\frac1{\sqrt3}\right)
>\frac\lambda2.
\]

This verifies the improved square-root dependence of the allowed feature
movement. The final strict comparison reduces to $49/144>48/144$.
With the exact residual equation $\dot r=-(2/3)Kr$ and
$K\succeq H^\top H/n$, this implies $\dot R\le-\lambda R/3$.
Consequently $R(0)<\lambda S_*/3$ gives
$S(t)\le3R(0)/\lambda<S_*$ before any hypothetical first exit, excluding
that exit. The theorem's rates
$R(t)\le R(0)e^{-\lambda t/3}$ and
$\mathcal L(t)\le\mathcal L(0)e^{-2\lambda t/3}$ are correct.

The derived finite $S(\infty)$ makes all three parameter velocities integrable
in their ordinary finite-width norms, hence gives finite parameter limits.
This is derived boundedness, not an assumed bounded trajectory.
The $R=0$ case is stationary; the expression for $S_*$ is regular at $q=0$.
The reported threshold is algebraically correct:

\[
\frac{\lambda S_*}{3}
=\frac{\lambda^{3/2}}
 {9cC\{\sqrt{q^2+\sqrt\lambda/(3C)}+q\}}.
\]

Its small-gap asymptotic for fixed $q>0$ is
$\lambda^{3/2}/(18cCq)$; at $q=0$ it equals
$\lambda^{5/4}/(3c\sqrt{3C})$.

## Energy bounds and fixed-time transfer

The mobility-normalized energy identity is

\[
\dot{\mathcal L}
=-\|\dot A\|_F^2/n-\|\dot W\|_F^2-\|\dot w\|_2^2/n.
\]

From $w(0)=0$ and $R_0=\|y\|_2$, Cauchy--Schwarz therefore gives
$\|w(T)\|_2/\sqrt n\le R_0\sqrt{T/3}$ and
$\|W(T)-W(0)\|_F\le R_0\sqrt{T/3}$.
The advertised bounds
$\bar q_T=R_0\sqrt{T/3}$ and
$\bar B_T=8+R_0\sqrt{T/3}$ are valid on
$\|W(0)\|_{\mathrm{op}}\le8$.
The short-time alternatives also check:
$\|w(T)\|_2/\sqrt n\le cR_0T$ and
$\|W(T)-W(0)\|_F\le c^2R_0^2T^2/2$.

For a $1/4$-net, each scalar $u^\top W(0)v$ has variance $1/n$,
the two net sizes contribute $9^{2n}$, and the norm threshold eight
corresponds to scalar threshold four. The probability bound
$2\exp[-(8-2\log9)n]$ follows, with the stated constants.

For the transfer, convergence in probability of the loss and feature Gram at
one deterministic time $T$ is sufficient. Taking
$\lambda=\lambda_T/2$, the strict population inequality gives an event of
probability tending to one on which the finite network satisfies the
deterministic basin condition. Increasing either $q$ or $B$ decreases $S_*$,
as is seen directly from $cqS_*+c^2S_*^2/2=d_*$. Thus the envelope-based
$\bar S_T$ is a valid lower bound. The transferred loss exponent is
$2\lambda/3=\lambda_T/3$, exactly as reported.

There is no width/time exchange: the width limit establishes entry at fixed
$T$, and the deterministic theorem applies for all later times at that same
finite width. The report correctly retains the population entry inequality
as an additional hypothesis. Qualitative population fitting and a positive
gap at every finite time alone do not verify it.

## Residual acceleration and angular budget

Write $Y=\|y\|_2>0$, $u=r/R$, and
$s=(2/3)\int_0^tR(\tau)\,d\tau$. The exact identities
$r_s=-Ku$, $R_s=-u^\top Ku$, and
$u_s=-[Ku-(u^\top Ku)u]/R$ have the correct normalization.

Let $S_a=\operatorname{diag}(\operatorname{sech}^2 Z_a)$,
$T_a=\operatorname{diag}(\operatorname{sech}^2(Ax_a))$, and define

\[
C_uq=\sum_a u_aT_aW^\top S_aq\,x_a^\top,\qquad
(M_u^{(W)})_{ii}
=\frac1n\left\|\sum_a u_a(S_a)_{ii}U_a\right\|_2^2,\qquad
M_u=M_u^{(W)}+C_u^*C_u.
\]

Using ordinary Euclidean and Frobenius adjoints, the hidden-parameter
contribution is $H_su=-M_uw$. The varying direction then gives

\[
w_{ss}=M_uw-Hu_s,\qquad
u^\top Ku=\frac{\|w_s\|_2^2+w^\top M_uw}{n}.
\]

Both include the first-layer contribution with the correct $1/n$ in the
second identity. The physical-time version
$\ddot w=(4/9)M_rw+(4/9)HKr$ also checks.

Set $v=\|w\|_2/\sqrt n$,
$a_0=\|H(0)u(0)\|_2/\sqrt n$, and
$\mathcal A(s)=\int_0^s\|Hu_s\|_2/\sqrt n\,d\sigma$.
For $v>0$, norm differentiation and $M_u\succeq0$ give
$v_{ss}\ge-\|Hu_s\|_2/\sqrt n$.
The right initial slope is $v_s(0+)=a_0$.
The supplied first-zero argument justifies integration while
$\mathcal A<a_0$, producing

\[
v_s\ge a_0-\mathcal A,\qquad
R_s\le-v_s^2\le-(a_0-\mathcal A)^2.
\]

If loss has a positive limit, residual time is infinite, so
$\mathcal A(\infty)\ge a_0$ is necessary. Since
$\|H\|_{\mathrm{op}}/\sqrt n\le\sqrt3$, the unweighted total direction
variation must be at least $a_0/\sqrt3$.
Under the stated stronger hypothesis
$\int_0^s\|u_s\|_2\,d\sigma\le a_0/(2\sqrt3)$ throughout the domain,
one gets $R_s\le-a_0^2/4$, hence
$\dot R\le-a_0^2R/6$,
$\mathcal L(t)\le\mathcal L(0)e^{-a_0^2t/3}$, and
$s(\infty)\le4Y/a_0^2$. All constants agree.
The hypothesis concerns the actual trajectory and is not established by
the energy identity.

The additional limits under positive loss and convergent residual direction
also check. Integrability of $\|w_s\|_2^2/n$ implies
$\|w(s)\|_2^2/(ns)\to0$. Applying Cesàro averaging to
$(\|w\|_2^2/(2n))_s=-R-y^\top u$ gives
$y^\top u_\infty=-R_\infty$ and
$f_\infty^\top r_\infty=0$.
These compatible necessary conditions do not exclude positive loss.
The fixed-readout comparator calculation retains its feature-transport term
with the correct sign; dropping that term would be invalid.

## Gaussian initial slope and the one wording distinction

The Vandermonde proof of strict positivity of
$Q_{ab}=\mathbb E[\tanh(g^\top x_a)\tanh(g^\top x_b)]$ is valid even
when the three inputs have linear rank two. Pairwise nonparallel and
nonantiparallel inputs make all the hyperplanes to be avoided proper.
The powers $t,t^3,t^5$ give the nonzero determinant
$q_1q_2q_3\prod_{a<b}(q_b^2-q_a^2)$.

Conditioning on $U(0)$ makes the top Gaussian rows independent with
covariance $U(0)^\top U(0)/n$. The summands defining $a_0^2$ are in
$[0,3]$, so variance at most $9/n$ is valid. Continuity in the covariance
and full support of $N(0,Q)$ prove
$a_0^2\to\alpha^2>0$ in probability.
This establishes the stated high-probability lower scale for the angular
budget without any trained Gaussian independence assumption.

The opening wording “verifies that $a_0>0$” is slightly stronger than the
finite-width conclusion proved in that section: convergence in probability
alone does not prove $a_0>0$ almost surely at every fixed width.
This does not affect the conditional angular theorem or its large-width
consequence. It can be narrowed to the proved high-probability statement,
or completed directly as follows.

For any nonzero fixed $u_0$, positivity of $Q$ supplies some $g$ for which
$\sum_a u_{0,a}\tanh(g^\top x_a)\ne0$. Choose the first row of $A$ to be
$g^\top$, all other rows zero, and only $W_{11}=\varepsilon$ nonzero.
The first coordinate of $Hu_0$ is

\[
\sum_a u_{0,a}\tanh\{\varepsilon\tanh(g^\top x_a)\}
=\varepsilon\sum_a u_{0,a}\tanh(g^\top x_a)+O(\varepsilon^3),
\]

which is nonzero for small nonzero $\varepsilon$.
Thus $\|Hu_0\|_2^2$ is a nonzero real analytic function of the initial
matrices. Its zero set is Lebesgue-null, while the initialized matrices have
a joint density. This supplies $a_0>0$ almost surely for every fixed
$n\ge1$ if the author wants that separate assertion.

## Boundaries of this check

The external shallow-network theorem and bibliographic claims in Section 5
of POSITIVE_SUPPORT_THEOREM.md were read as part of the complete input but
were not independently checked against the external source; they are not
dependencies of the direct continuation or transfer proofs.

The deterministic and conditional claims checked here pass. The unresolved
obligations remain the actual basin-entry inequality or a sufficiently small
angular budget for arbitrary fixed labels. No claim of unconditional fitting,
population construction, all-time population approximation, or promotion
approval follows from this check.
