# Audit of the superflat-activation dense fitting proof

Verdict: **the mathematical argument passes this scoped internal check**.
The theorem proves global existence, an all-time positive full tangent-kernel
gap, exponential fitting, finite total parameter travel, and the stated
coordinate/readout bounds for every fixed label vector on any fixed finite
orthogonal dataset. No small-label assumption or post-training independence
assumption enters the proof.

This is a within-study mathematical audit, not an isolated promotion review.
The auditor previously developed the conditional Legendre extension in this
study and received the root's description of the intended use of this theorem.
Two minor presentation issues were reported and corrected during checking.
No experiment, numerical fit, or external-source retrieval was performed.

## Frozen input and coverage

The complete audited input is [SUPERFLAT_DYNAMICS.md](SUPERFLAT_DYNAMICS.md),
SHA256:

759321f00c195dadd883a0d4144ba3c8e9d4865d48b9e843f4d4accd2ba083ad

I read every mathematical line of this complete frozen version, including
the initialization-concentration proof and the new tail, fourth-moment/readout,
and finite-sample-count extensions. Before the freeze, I also checked the
original 665-line version at hash
95379dd3893e637329f6e96e5f8ff521d68fb123428cb1ec05149a06a9ac9aea
and the appended sections at hash
6d771fc98bc80497685cd39a6c90a27f244f1a7cc2f1b3a13fa7aa026e4805bc.
The author explicitly confirmed the final freeze and ceased editing.

Required process inputs were the rigorous-proof and canonical-notation skills,
its neural-network reference, and Part 1 of the research workflow. The model
was checked against the assigned canonical forward pass, squared loss, and
block mobilities. No other studies, prior reviews, archived book material, or
experiments were consulted.

## Normalization and dynamical identities

With $m$ orthogonal normalized inputs and $\gamma=2/m$, differentiation of
$\mathcal L=\|r\|_2^2/m$ gives

\[
 \dot A_{:a}=-\gamma r_a\delta_a^{(1)},\qquad
 \dot W=-\frac{\gamma}{n}\sum_a r_a\delta_a^{(2)}u_a^\top,\qquad
 \dot w=-\gamma\sum_a r_a h_a .
\]

The first-layer columns are independent parameter directions because the
normalized inputs are orthogonal. Consequently their contribution to the
sample kernel is diagonal; the middle-layer contribution is
$G_U\odot G_\delta$, and the readout contribution is $H^\top H/n$.
This reproduces the exact residual equation $\dot r=-\gamma Kr$.

The stated mobility norm satisfies

\[
 \|\dot\theta\|_g^2=\gamma^2r^\top Kr=-\frac{d\mathcal L}{dt}.
\]

At $R=\|r\|_2>0$, $S'=R$, and $v=r/R$, this gives

\[
 \frac{dR}{dS}=-\gamma v^\top Kv,\qquad
 \left\|\frac{d\theta}{dS}\right\|_g^2
 =-\gamma\frac{dR}{dS}.
\]

Thus the factor $\gamma$ in the energy and travel bounds is correct.
Integration gives travel at most $\sqrt{\gamma R_0S}$, before any fitting or
coercivity assumption. Finite-time loss dissipation bounds every parameter on
each finite interval at fixed width, which proves continuation of the smooth
real ODE. A residual zero gives a stationary state, so every division by $R$
is restricted to an interval where it is valid.

## Noncircular coercivity

The initial top-feature Gram gap and the unconditional $\sqrt S$ travel
estimate preserve a top-feature gap until the fixed activity $s_0$. If that
activity is attained, integrating $dR/dS$ gives a fixed residual-norm decrease
$\delta>0$. Hence $\|f\|_2\ge\delta$ at every later time. The definition of
$s_0$ ensures $\delta\le R_0/4$, and all constants are finite and positive
for $R_0>0$.

The main activation estimate is valid even when trained readout and
preactivations are correlated. The identities and inequalities

\[
 \phi_2'(z)=\frac{1+z^2/2}{(1+z^2)^{5/4}}
 \ge\frac1{2(1+z^2)^{1/4}},\qquad
 \phi_2(z)^2\le |z|
\]

imply, for any samples $a,b$,

\[
 f_b^2\le
 \left(\frac1n\sum_iw_i^2\phi_2'(Z_{ia})^2\right)
 \left(\frac1n\sum_i
   \frac{\phi_2(Z_{ib})^2}{\phi_2'(Z_{ia})^2}\right).
\]

The second factor is at most $4(1+\|W\|_{\rm op}^2)$ by ordinary
Cauchy--Schwarz and $\|u_a\|_2/\sqrt n\le1$. Choosing
$b$ with $f_b^2\ge\delta^2/m$ therefore bounds
$\|\delta_a^{(2)}\|_2^2/n$ from below for **every** $a$.

If $G_U\succeq\lambda I_m$, the exact positive-semidefinite decomposition

\[
 G_U\odot G_\delta=\frac1n\sum_iw_i^2D_iG_UD_i
\]

gives

\[
 K(S)\succeq
 \frac{\lambda\delta^2}{4mD(1+S)}I_m .
\]

This needs neither a later top-feature Gram gap nor coordinatewise backward
carrier bounds. Its integrated consequence is the budget $B(\lambda)$ for
residual activity, conditional only on keeping the first-feature Gram
positive until that budget.

The preservation proof does not assume this conclusion. The primitive
$F'=1/\phi_1'$ gives each first-layer coordinate's accumulated forcing exactly.
The normalized Euclidean norm of its rowwise forcing envelope is at most
$J(S)$, using only the unconditional travel bound. Hence at most
$nJ(B)^2/Q^2$ rows can cross the barrier $Q$ by activity $B$.
For $Q\ge4J(B)/\sqrt p$, at most $pn/16$ rows cross, and each initial sign
box retains the required rows.

For $m$ samples, take $k\ge pn/8$ surviving rows in each of the $2^m$ boxes.
Saturation tolerance $1/(4m)$ gives outer-product error at most $1/2$ per
row. The exact identity
$\sum_{\varepsilon\in\{-1,1\}^m}\varepsilon\varepsilon^\top=2^mI_m$
then gives

\[
 G_U\succeq \frac{2^{m-1}k}{n}I_m
 \succeq 2^{m-4}p\,I_m .
\]

For $m=3$ this is the manuscript's $\lambda=p/2$. The rounding assumption
$n\ge8/p$ is sufficient. Choosing surviving rows at each current time is
valid because the forcing envelope controls all earlier crossings.

The choice of the box location $R_*$ is also noncircular. Its Gaussian
probability obeys $p^{-1}\le C_m e^{m(R_*+1)^2/2}$. Therefore
$\log B$ and $\log[J(B)/\sqrt p]$ are at most
$C_{m,y}e^{m(R_*+1)^2/2}$, while

\[
 \log\{F(R_*)-F(R_*/2)\}
 \ge e^{(R_*-1)^4}-\log c.
\]

The latter dominates for each fixed $m,y$. A finite $R_*$ is chosen before
width; its positive box probability is independent of width. This verifies
the first-Gram premise up to $S=B$, after which the residual-budget
contradiction proves $S(t)<B$. The stronger argument for $S(\infty)<B$
is valid as well.

## Probability and limiting claims

The first-layer empirical covariance event follows from bounded independent
rows, oddness, and entrywise concentration at tolerance $q/(2m)$. Converting
entrywise deviation to operator norm costs at most $m$, exactly as used.

Conditional on initial first features, second-preactivation rows are
independent Gaussians with the empirical first covariance $C$. On the first
event $C$ is positive definite. Gaussian integration by parts gives
$\mathbb E[\phi_2(Z)Z^\top]=D_CC$; expanding a positive-semidefinite residual
covariance yields
$\mathbb E[\phi_2(Z)\phi_2(Z)^\top]\succeq D_CCD_C$.
The derivative lower bound and Jensen's inequality give the stated initial
top-feature gap.

The sample-covariance concentration bound is uniform over that conditional
covariance event. In particular
$|\phi_2(Z_a)\phi_2(Z_b)|\le(Z_a^2+Z_b^2)/2$ gives the stated exponential
moment bound; centering and summing moments give the stated moment-generating
function constants. The matrix-net and binomial estimates also have the
claimed exponents. A conditional estimate and union bound suffice; no
independence between the final good events is assumed.

After $S<B$, the kernel gap is uniform in physical time. The residual rate
is $\gamma\kappa_{m,y}$ and the loss rate is $2\gamma\kappa_{m,y}$,
consistent with the loss normalization. Finite total travel proves parameter
convergence at each fixed width, and exponential residual decay proves fitting.
The suffix calculation

\[
 \int_t^\infty\|\dot\theta\|_g\,d\tau
 \le\sqrt{\gamma R(t)\int_t^\infty R(\tau)\,d\tau}
 \le R(t)/\sqrt{\kappa_{m,y}}
\]

follows from the same energy identity and is correct. The stationary $y=0$
case is handled separately; the final theorem correctly allows $T_y=0$.

## Coordinate maxima and fourth moments

The primitive inverse bound uses oddness and monotonicity of $F$ correctly.
The explicit upper bound follows by integrating $F'$ over the last unit
interval. The Gaussian maximum estimate has factor $2mn$, including both tails.

The original prose slightly overstated the threshold implication:
the formula gives $\max\{|A(0)|+1,b_n\}$. The frozen version correctly assumes
$|A(0)|\le b_n-1$ to obtain the literal upper bound $b_n$. This correction did
not alter any displayed inequality or theorem. Broken inline delimiters and
two literal occurrences of “quad” were also repaired.

The readout argument is

\[
 \frac1n\sum_i\|H_{i:}\|_2^4
 \le m\frac{\|Z\|_F^2}{n}
 \le m^2\overline M^2.
\]

Minkowski applied to $\dot w=-\gamma Hr$ in the normalized fourth norm gives

\[
 \sup_t\frac{\|w(t)\|_4}{n^{1/4}}
 \le\gamma\sqrt{m\overline M}\,B_{m,y}.
\]

Then $\|w\|_\infty\le\|w\|_4$ gives the coordinate maximum.
This is $O(n^{1/4})$, not a sublogarithmic maximum. It is insufficient by
itself for the algebraic-error Legendre theorem in
[LEGENDRE_EXTENSION.md](LEGENDRE_EXTENSION.md), whose amplification requires
an $o(\log n)$ carrier envelope. A different analytic compression proof may
use this weaker bound if its analyticity and stability estimates are established.

## Scope of the passing verdict

The proof covers zero-readout Gaussian initialization, the normalized
superflat first activation, the stated sublinear second activation, an
orthogonal fixed finite dataset, arbitrary fixed labels, and continuous
gradient flow. It does not prove the same claim for correlated inputs,
nonzero initial readout, discrete gradient descent, or unrestricted activations.

The result is a **full tangent-kernel gap**. It does not separately establish
an all-time top-feature Gram gap or a sublogarithmic training-carrier maximum.
Those stronger properties must not be imported downstream.

Constants can depend on fixed labels and sample count and can be enormous.
Every required constant is nevertheless finite and width-independent, and the
probability tends to one exponentially in width after choosing them.
No mathematical correctness objection remains in the frozen audited argument.
This internal check does not authorize promotion into maintained book or code.
