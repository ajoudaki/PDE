# Positive support route and a finite-width continuation theorem

Date: 2026-10-13. Scoped author: `positive_support_theorem`. Scientific inputs:
the supervisor's canonical model and follow-up assignment; maintained
`docs/index.qmd` and `docs/notation.qmd`; the primary external source identified
below. No other studies, sibling route files, archived book material, or numerical
runs were used. Status: complete direct proof supplied for the local continuation
and transfer statements; independent review pending. No promotion is proposed.

The arbitrary-label global convergence theorem for the canonical Gaussian
two-hidden-layer tanh network remains open in this route. The positive result
below gives an explicit sufficient condition at any finite training time that
implies exact asymptotic fitting at that same finite width. It also identifies
precisely what a population fitting theorem would need to supply to enter this
region with high probability. The condition is not an assumed all-time weight
bound, and its use does not reverse the width and training-time limits.

## 1. Canonical model and claim boundary

Let \(x_1,x_2,x_3\in\mathbb R^d\) have Euclidean norm one, let
\(y=(y_1,y_2,y_3)\in\mathbb R^3\), and let the width be \(n\geq1\). With
\(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\), define, componentwise,

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=\tanh z_a^{(1)},\qquad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=\tanh z_a^{(2)},\qquad
f_{n,a}=\frac{w^Th_a^{(2)}}n.
\]

This uses the assignment's unit-input convention. It agrees with the book's
first-layer convention after replacing its input by \(\sqrt d\,x_a\), with the
same stored first matrix. The residual and loss are

\[
r_a=f_{n,a}-y_a,\qquad R=\|r\|_2,\qquad
\mathcal L_n=\frac13\sum_{a=1}^3r_a^2=\frac{R^2}{3}.
\]

All blocks follow gradient flow with mobilities \((n,1,n)\). Writing
\(\delta_a^{(2)}=w\odot\tanh'(z_a^{(2)})\), the exact equations are

\[
\begin{aligned}
\dot w&=-\frac23\sum_a r_a h_a^{(2)},\\
\dot W&=-\frac{2}{3n}\sum_a r_a\delta_a^{(2)}h_a^{(1)T},\\
\dot A&=-\frac23\sum_a r_a
 \bigl[\tanh'(z_a^{(1)})\odot W^T\delta_a^{(2)}\bigr]x_a^T.
\end{aligned}
\]

The canonical initialization is independent
\(A_{ij}(0)\sim N(0,1)\), \(W_{ij}(0)\sim N(0,1/n)\), and exactly
\(w(0)=0\). The deterministic theorem below permits an arbitrary finite state
at a later time. Pairwise nonparallel inputs are relevant to obtaining a positive
Gram gap from initialization; the continuation theorem needs only the gap at
its starting time and is therefore valid for any unit inputs satisfying it.

The requested strong conclusion is

\[
\lim_{n\to\infty}\mathbb P\!\left\{
       \lim_{t\to\infty}\mathcal L_n(t)=0\right\}=1.
\]

A population statement \(\mathcal L(t)\to0\), combined only with convergence
on each fixed finite interval, does not directly establish this assertion.

## 2. Deterministic finite-state criterion

At a finite time \(T\), put

\[
\Gamma_n(T)_{ab}=\frac{h_a^{(2)}(T)^Th_b^{(2)}(T)}n,\qquad
q=\frac{\|w(T)\|_2}{\sqrt n},\qquad B=\|W(T)\|_{\rm op}.
\]

Assume a supplied number \(\lambda>0\) satisfies
\(\Gamma_n(T)\succeq\lambda I_3\). Necessarily \(\lambda\leq1\), because
each diagonal entry of \(\Gamma_n(T)\) is at most one. Define

\[
c=\frac2{\sqrt3},\qquad C=1+B^2+\frac B2,\qquad
d_* =\frac{\sqrt\lambda}{6C},\qquad
S_* =\frac{\sqrt{q^2+2d_*}-q}{c}
     =\frac{2d_*}{c(\sqrt{q^2+2d_*}+q)}.
\]

**Theorem.** If

\[
R(T)<\frac{\lambda S_*}{3},                                      \tag{1}
\]

then the finite-width gradient flow exists for all \(t\geq T\), satisfies

\[
\Gamma_n(t)\succeq\frac\lambda2 I_3,\qquad
R(t)\leq R(T)e^{-\lambda(t-T)/3},\qquad
\mathcal L_n(t)\leq\mathcal L_n(T)e^{-2\lambda(t-T)/3},             \tag{2}
\]

and converges to finite parameter limits that fit all three labels exactly.
All constants in (1) are independent of width. No subsequent bound on weights
or conditioning is assumed.

### Proof

Translate time so that \(T=0\) within this proof, and define the accumulated
residual

\[
S(t)=\int_0^t R(s)\,ds,\qquad
D(S)=cqS+\frac{c^2}{2}S^2.
\]

Because \(|\tanh|\leq1\), \(|\tanh'|\leq1\), and
\(\sum_a|r_a|\leq\sqrt3 R\), the exact equations give

\[
\frac{\|\dot w\|_2}{\sqrt n}\leq cR,\qquad
\|\dot W\|_F\leq cR\frac{\|w\|_2}{\sqrt n},\qquad
\frac{\|\dot A\|_F}{\sqrt n}
 \leq cR\|W\|_{\rm op}\frac{\|w\|_2}{\sqrt n}.                  \tag{3}
\]

For the second inequality, each summand before its loss factor has Frobenius
norm at most \(\|w\|_2\sqrt n\), and its prefactor is \(2/(3n)\).
For the third, the backward vector has norm at most
\(\|W\|_{\rm op}\|w\|_2\), and \(\|x_a\|_2=1\).
Integrating successively yields

\[
\begin{aligned}
\frac{\|w(t)\|_2}{\sqrt n}&\leq q+cS(t),\\
\|W(t)-W(0)\|_F&\leq D(S(t)),\\
\frac{\|A(t)-A(0)\|_F}{\sqrt n}
 &\leq BD(S(t))+\frac12D(S(t))^2.                               \tag{4}
\end{aligned}
\]

Indeed, \(D'(S)=c(q+cS)\), so the last integral is bounded by
\(\int_0^{D(S)}(B+u)\,du\). These inequalities also prove global existence
at each fixed width: loss dissipation gives \(R(t)\leq R(0)\), hence
\(S(t)\leq tR(0)\); (4) bounds every parameter on every finite interval.
The smooth vector field therefore cannot have a finite maximal existence time.

The Lipschitz property of tanh and (4) imply, for each sample,

\[
\frac{\|h_a^{(1)}(t)-h_a^{(1)}(0)\|_2}{\sqrt n}
 \leq BD+\frac12D^2,
\]

where \(D=D(S(t))\). Decomposing the second preactivation as

\[
Wh_a^{(1)}-W(0)h_a^{(1)}(0)
 =(W-W(0))h_a^{(1)}+W(0)(h_a^{(1)}-h_a^{(1)}(0))
\]

therefore gives

\[
\frac{\|h_a^{(2)}(t)-h_a^{(2)}(0)\|_2}{\sqrt n}
 \leq (1+B^2)D+\frac B2D^2=:E(D).                              \tag{5}
\]

Let \(H^{(2)}(t)\in\mathbb R^{n\times3}\) have columns
\(h_1^{(2)}(t),h_2^{(2)}(t),h_3^{(2)}(t)\). Summing the squares of the
three column bounds in (5) gives

\[
\frac{\|H^{(2)}(t)-H^{(2)}(0)\|_{\rm op}}{\sqrt n}
 \leq\frac{\|H^{(2)}(t)-H^{(2)}(0)\|_F}{\sqrt n}
 \leq\sqrt3 E(D).                                             \tag{6}
\]

For every \(v\in\mathbb R^3\) with \(\|v\|_2=1\), the initial Gram
bound and the triangle inequality therefore imply

\[
\frac{\|H^{(2)}(t)v\|_2}{\sqrt n}
 \geq\frac{\|H^{(2)}(0)v\|_2}{\sqrt n}
      -\frac{\|(H^{(2)}(t)-H^{(2)}(0))v\|_2}{\sqrt n}
 \geq\sqrt\lambda-\sqrt3 E(D).
\]

Whenever \(S(t)\leq S_*\), its definition gives \(D(S(t))\leq d_*\).
Since \(d_*\leq1/6<1\),

\[
E(D)\leq(1+B^2+B/2)d_*=\frac{\sqrt\lambda}{6}.
\]

The preceding lower bound is positive. Squaring it and taking the infimum
over unit \(v\) yields

\[
\lambda_{\min}(\Gamma_n(t))
 \geq\lambda\left(1-\frac1{2\sqrt3}\right)^2
 =\lambda\left(\frac{13}{12}-\frac1{\sqrt3}\right)
 >\frac\lambda2.                                               \tag{7}
\]

The final strict inequality follows from \(7/12>1/\sqrt3\), whose squares
are \(49/144>48/144\).

It remains to close this bound without assuming small movement. Define the
full tangent Gram with the actual mobilities by

\[
K_{ab}=n\langle\nabla_A f_{n,a},\nabla_A f_{n,b}\rangle_F
       +\langle\nabla_W f_{n,a},\nabla_W f_{n,b}\rangle_F
       +n\langle\nabla_w f_{n,a},\nabla_w f_{n,b}\rangle.
\]

Every block is positive semidefinite; the readout block equals \(\Gamma_n\).
Consequently

\[
\dot r=-\frac23Kr,\qquad K\succeq\Gamma_n.
\]

On an interval with \(S\leq S_*\), equations (6)–(7) give
\(K\succeq(\lambda/2)I_3\). For \(R>0\), differentiation gives

\[
\dot R=-\frac{2r^TKr}{3R}\leq-\frac\lambda3R.
\]

If \(R=0\), all three parameter velocities vanish and the conclusions hold.
Otherwise integration gives

\[
R(t)\leq R(0)e^{-\lambda t/3},\qquad
S(t)\leq\frac{3R(0)}\lambda<S_*.
\]

A first time at which \(S=S_*\) would contradict this strict inequality.
Thus it never occurs, proving (2). Finally, (3)–(4) and
\(S(\infty)<\infty\) show that the three parameter velocities have integrable
Euclidean/Frobenius norms at this fixed width. Their states are Cauchy and
converge to finite limits. Continuity of the forward pass and \(R(t)\to0\)
give exact interpolation at those limits. \(\square\)

The proof also yields explicit derived bounds

\[
\begin{aligned}
\sup_{t\geq T}\frac{\|w(t)\|_2}{\sqrt n}&\leq q+cS_*,\\
\sup_{t\geq T}\|W(t)\|_{\rm op}&\leq B+d_*,\\
\sup_{t\geq T}\frac{\|A(t)-A(T)\|_F}{\sqrt n}
 &\leq Bd_*+\frac12d_*^2.
\end{aligned}
\]

## 3. Transfer from a finite population time

Let \(R_0=\|y\|_2\), which is the deterministic initial residual norm because
\(w(0)=0\). Fix a deterministic finite time \(T\). It is enough that the
actual finite networks obey, in probability as \(n\to\infty\),

\[
\mathcal L_n(T)\longrightarrow\mathcal L(T),\qquad
\|\Gamma_n(T)-\Gamma(T)\|_{\rm op}\longrightarrow0,              \tag{8}
\]

where \(\Gamma(T)\) is deterministic and
\(\lambda_T=\lambda_{\min}(\Gamma(T))>0\). Neither full parameter convergence
nor a finite-network approximation valid for unbounded times is needed.

The exact energy identity with these mobilities is

\[
\frac{d}{dt}\mathcal L_n(t)
 =-\frac{\|\dot A(t)\|_F^2+\|\dot w(t)\|_2^2}{n}
  -\|\dot W(t)\|_F^2.
\]

Integrate from zero to \(T\) and apply the Cauchy–Schwarz inequality to each
parameter displacement. Since \(w(0)=0\) and
\(\mathcal L_n(0)=R_0^2/3\), on the initial event
\(\|W(0)\|_{\rm op}\leq8\) this gives the deterministic bounds

\[
\bar q_T=R_0\sqrt{T/3},\qquad
\bar B_T=8+R_0\sqrt{T/3},
\qquad
\frac{\|w(T)\|_2}{\sqrt n}\leq\bar q_T,\quad
\|W(T)\|_{\rm op}\leq\bar B_T.                                 \tag{9}
\]

For very short times these bounds can be reduced further using (3)–(4):
\(\bar q_T\) may be replaced by
\(\min\{R_0\sqrt{T/3},cR_0T\}\), and the increment above eight in
\(\bar B_T\) by
\(\min\{R_0\sqrt{T/3},c^2R_0^2T^2/2\}\). The simpler energy bounds (9)
already suffice for the corollary.

This initial event has probability tending to one. For completeness, a
\(1/4\)-net of the unit sphere can be chosen with at most \(9^n\) points:
take a maximal separated set and compare the volumes of disjoint balls of
radius \(1/8\) with the enclosing ball of radius \(9/8\). Approximating both
arguments in the bilinear expression for the operator norm gives
\(\|W(0)\|_{\rm op}\leq2\max_{u,v\text{ in net}}|u^TW(0)v|\).
For each fixed unit pair this bilinear form is Gaussian with variance \(1/n\).
The Gaussian tail estimate and the union bound yield

\[
\mathbb P\{\|W(0)\|_{\rm op}>8\}
 \leq2\exp\{-(8-2\log9)n\}.                                   \tag{10}
\]

Set

\[
\lambda=\lambda_T/2,\qquad
\bar C_T=1+\bar B_T^2+\bar B_T/2,\qquad
\bar d_T=\frac{\sqrt\lambda}{6\bar C_T},\qquad
\bar S_T=\frac{\sqrt{\bar q_T^2+2\bar d_T}-\bar q_T}{c}.
\]

**Corollary.** If, at this one finite time,

\[
\sqrt{3\mathcal L(T)}<\frac{\lambda\bar S_T}{3},                 \tag{11}
\]

then

\[
\mathbb P\left\{\forall t\geq T:\quad
 \mathcal L_n(t)\leq\mathcal L_n(T)e^{-\lambda_T(t-T)/3},\quad
 \lim_{t\to\infty}\mathcal L_n(t)=0\right\}\longrightarrow1.     \tag{12}
\]

To prove this, intersect the event in (10) with the events that
\(\lambda_{\min}(\Gamma_n(T))\geq\lambda_T/2\) and
\(R_n(T)<\lambda\bar S_T/3\). Their intersection has probability tending
to one by (8), continuity of the square root, and the strict margin in (11).
The basin radius \(S_*\) decreases when either \(q\) or \(B\) increases;
this follows directly from the defining equation
\(cqS_*+c^2S_*^2/2=\sqrt\lambda/[6(1+B^2+B/2)]\).
Consequently (9) makes \(\bar S_T\) a valid lower bound for the radius in
the theorem. Apply that theorem separately to each finite network on the event.
The loss exponent in (2) is \(2\lambda/3=\lambda_T/3\), proving (12).

The order is: choose one finite \(T\) satisfying (11), use the width limit
only to enter the deterministic basin at \(T\), then run the same finite
network for all later times. This proves asymptotic fitting at fixed finite
width on a high-probability event. It is stronger than approximating a fixed
positive loss accuracy at a time depending on that accuracy.

The rough envelopes (9) can be replaced by sharper deterministic or
high-probability bounds at \(T\). A population convergence theorem controlling
readout RMS may supply a sharper \(\bar q_T\). The middle operator norm need
not converge to a population operator: any valid width-independent upper
bound suffices.

## 4. What remains needed from a support argument

Strictly positive feature-Gram eigenvalues at every finite time and
\(\mathcal L(T)\to0\) do not by themselves verify (11). The loss must become
small relative to the gap and the finite-state bounds at the same time.
The threshold in (1), without a cancellation-prone square root, is

\[
\frac{\lambda S_*}{3}
 =\frac{\lambda^{3/2}}
 {9cC\bigl(\sqrt{q^2+\sqrt\lambda/(3C)}+q\bigr)}.               \tag{13}
\]

For \(q>0\) fixed and a small gap this scales as
\(\lambda^{3/2}/(18cCq)\). At \(q=0\) it equals
\(\lambda^{5/4}/(3c\sqrt{3C})\). These comparisons describe this
sufficient criterion; failure to enter it does not prove failed fitting.
For example, abstract scalar functions with a decaying loss and a more rapidly
decaying positive gap need never satisfy (11). Such functions are not asserted
to be trajectories of the canonical network.

One concrete sufficient next lemma would give, along the canonical population
trajectory, a sequence of finite times \(T_j\) for which

\[
\frac{\sqrt{3\mathcal L(T_j)}}
 {\lambda(T_j)S_*(T_j)/3}\longrightarrow0,
\]

where \(\lambda(T_j)\), \(q(T_j)\), and \(B(T_j)\) are verified lower/upper
bounds that also transfer to finite networks. A uniform positive gap with
bounded \(q,B\) is sufficient but substantially stronger than needed. The
comparison itself, rather than a qualitative finite-time full-support claim,
is the unresolved bridge in this route.

Even without this bridge, loss monotonicity plus (8) has a useful weaker
consequence. If \(\mathcal L(T)\to0\), then for every \(\varepsilon>0\)
one can choose a finite \(T_\varepsilon\) such that

\[
\mathbb P\{\sup_{t\geq T_\varepsilon}\mathcal L_n(t)
          \leq\varepsilon\}\longrightarrow1.
\]

That gives all-future control for each prescribed positive accuracy, with
width allowed to depend on that accuracy. It does not imply that any one
finite width converges to exact zero loss.

## 5. Audit of the new shallow-network source

[Petit, Poon and Peyré, arXiv:2605.10775v2](https://arxiv.org/html/2605.10775v2)
(10 August 2026), Theorem 2, assumes a convex smooth loss, a feature map linear
in output weights with bounded Lipschitz differential in nonlinear parameters,
full joint initial support, an escape region for each nonglobal measure, and
convergence in \(W_2\). It concludes that the limit is globally minimizing.
Proposition 4's tanh specialization also requires a continuous input density
with specified tails, regular-level assumptions, and the same convergence.
Proposition 6 permits discrete inputs but replaces those conditions with a
nondegenerate local maximizer condition for every nonglobal first variation.
Theorem 1 gives finite-horizon stability under sub-Gaussian initialization.
These results do not establish the target: three empirical atoms fail
Proposition 4's density hypothesis; an exactly zero readout fails full joint
support; the theorem is shallow and convergence-conditional. Theorem 2's proof
uses \(W_2\) convergence both for persistent proximity to a limiting vector
field and for a bounded second moment, contradicted by escaping mass. Neither
property is supplied by monotone training loss. The deterministic theorem
above is proved directly and does not import this source's convergence result.

Two direct checks help identify what cannot be silently transferred. First,
an initial shallow support \(\{0\}\times\mathbb R^k\) remains a proper
closed set under any homeomorphic characteristic flow; a homeomorphism maps
its nonempty open complement to a nonempty open complement. It therefore
does not acquire full joint support at a positive finite time. A separate
support-separation argument would be required.

Second, for empirical data a scalar first variation can contain the term
\(g(\theta)=\tanh(\theta^Tx_1)\). Along large-radius directions its
pointwise limit is \(\operatorname{sign}(\theta^Tx_1)\), taking zero on
the orthogonal hyperplane. In dimension at least two this limit is
discontinuous on the sphere, whereas each finite-radius function is continuous,
so convergence cannot be uniform there. Likewise \(g^2/2\) has no finite
nondegenerate local maximum: it strictly increases with
\(|\theta^Tx_1|\). Thus neither an angular-uniformity condition nor a
nondegenerate-maximizer condition follows merely from using smooth tanh and
finitely many samples.

## 6. Claim status and checks

- **Proved here:** explicit deterministic all-time fitting after entry into
  (1), with derived boundedness and finite parameter limits.
- **Proved here under (8) and (11):** high-probability exact asymptotic fitting
  of the canonical finite networks, with the width limit used only at a fixed
  finite switching time.
- **Not established here:** a canonical population fitting theorem for all
  fixed labels; a support theorem that supplies (11); or the unconditional
  arbitrary-label conclusion.
- **Method:** hand derivation from the exact block gradient flow; checked loss
  normalization, mobility factors, RMS/Frobenius scalings, strict stopping-time
  closure, \(R=0\), \(q=0\), and absence of an all-time a priori weight bound.
  The supervisor proposed the singular-value perturbation improvement in
  (6)–(7); the scoped author independently checked its constants and updated
  the criterion, transfer statement, and asymptotic comparisons consistently.
  No code, numerical experiment, or independent promotion review was run.

This route yields a concrete theorem usable by a future positive population
argument. It does not turn a conditional shallow result or small initial loss
into a resolution of the general two-hidden-layer question.
