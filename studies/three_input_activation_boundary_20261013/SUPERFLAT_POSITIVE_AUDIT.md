# Audit of the superflat positive route

**Verdict: PASS for the stated finite-width theorem.** The complete frozen
candidate supplies a valid all-time fitting proof for its activation class,
arbitrary fixed labels, and any fixed finite dataset of pairwise nonparallel
unit inputs. I found no correction required for its theorem. It does not
establish tanh/tanh fitting or membership in the original bounded-strip class.

Reviewed file: SUPERFLAT_POSITIVE_ROUTE.md, SHA-256
7f6bcf1026dc06031f2e6bff6b347aaa40d37b83973b372513214c5c18567972.
Repository HEAD: 99f81da53ffd64ad8d27ce89a45e3232b4eceb90.

This is an independent mathematical check within the study, not an isolated
promotion review. The reviewer previously authored the related
PROTECTED_MASS_EXTENSION.md. The supervisor supplied the proposed stopped-row
mechanism as the review assignment. The reviewer derived its critical
estimates before receiving, and then read completely, the frozen candidate.
No other review or study was used. No numerical experiments were performed
and no maintained book or code file was changed.

## Claim checked

The exact network is

\[
U_a=\sigma(Ax_a),\qquad H_a=\psi(WU_a),\qquad
f_a=w^\top H_a/n,\qquad \mathcal L=\|f-y\|^2/m,
\]

with mobilities \((n,1,n)\), independent Gaussian initialization
\(A_{jk}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and \(w(0)=0\).
All three parameter blocks follow their actual gradient equations.
The inputs are unit vectors, no pair is parallel or antiparallel, and their
Gram may be singular.

The first activation is an odd, strictly increasing smooth sigmoid with
limits \(\pm1\), bounded derivative, and

\[
\delta_R=\sup_{|z|\ge R}\sigma'(z),\qquad
\frac{\log\log(1/\delta_R)}{R^2}\longrightarrow\infty.
\]

The second activation is odd and smooth, has positive even derivative
nonincreasing on the positive half-line, and satisfies
\(\psi(R)/\psi'(R)\le C_\psi(1+R)\).

For each fixed label vector, with probability at least \(1-Ce^{-cn}\), the
theorem gives a width-independent exponential loss bound, finite total
mobility-metric arclength bounded independently of width, and a finite
zero-loss parameter endpoint at each width. Constants may depend on the
fixed labels, data and activations. The event may depend on the labels:
the radius is chosen after fixing them and before width grows. The proof
does not give one finite-width event for all unbounded label vectors.

## Exact-flow and initialization checks

The factors \(2/m\), \(1/n\), and the exact energy identity

\[
\|\dot A\|_F^2/n+\|\dot W\|_F^2+\|\dot w\|^2/n=-\dot{\mathcal L}
\]

are correct. Finite-time arclength is at most \(\sqrt{t\mathcal L_0}\),
so all parameters remain bounded on every finite interval at fixed width.
Smooth local existence therefore extends globally without an assumed
infinite-time weight bound.

The general finite-\(m\) sign geometry is valid. A point of \(x_a^\perp\)
outside the other input hyperplanes exists because their intersections
are finitely many proper subspaces. The two adjacent sign vectors differ
only in coordinate \(a\), by \(2e_a\). Thus the sign vectors span
\(\mathbb R^m\), without a full-rank input Gram.

The initial lower feature Gram is positive definite: along a ray in any
open sign cell, the sigmoid features approach that sign vector. A nonzero
coefficient vector has nonzero pairing with at least one such vector,
hence with features on a positive-Gaussian-measure neighborhood.

The exponential concentration lemma (11) has a valid supplied
moment-generating-function proof. Its applications meet the hypotheses.
Lower features are bounded. Conditional upper preactivation rows are
independent Gaussians with covariance \(Q=U(0)^\top U(0)/n\). On (13),
the covariance eigenvalues lie between \(\lambda_U/2\) and \(m\), and
the diagonal entries are at most one. The bound

\[
|\psi(Z_a)\psi(Z_b)|
\le M_2^2(Z_a^2+Z_b^2)/2
\]

gives the stated uniform exponential moment by Cauchy–Schwarz and the
Gaussian-square formula, even for correlated coordinates.
Integrating over \([-1,1]^m\) is a valid positive-semidefinite lower bound;
oddness cancels its cross terms. The Gaussian operator-norm net bound
also has the correct normalization. The events need not be independent.

These initialization estimates use the full initial Gram and are independent
of the later rare-row radius \(R\). Equations (16)–(17) correctly preserve
the readout Gram on a fixed initial interval using energy and Lipschitz
bounds. The resulting actual loss drop yields

\[
\|f(t)\|\ge\beta
=\|y\|(1-e^{-\kappa_HT/m})>0,\qquad t\ge T,
\]

where \(T,\beta\) are independent of \(R,n\). No later-time lower Gram is
assumed for this step. Zero labels are correctly separated beforehand.

## Coercivity and arclength checks

Under the temporary bound \(U^\top U/n\succeq\gamma I\), the exact middle
kernel gives

\[
K\succeq\gamma\operatorname{diag}_a
\left(\frac1n\sum_iw_i^2\psi'(z_{ia}^{(2)})^2\right).
\]

Derivative monotonicity and the ratio assumption imply, for every \(a,b\),

\[
\frac1n\sum_i
\left[\frac{\psi(z_{ib}^{(2)})}{\psi'(z_{ia}^{(2)})}\right]^2
\le4C_\psi^2(1+\|W\|_{\rm op}^2).
\]

Cauchy–Schwarz in the exact prediction formula therefore supplies

\[
K\succeq
\frac{\gamma\beta^2}{4mC_\psi^2(1+\|W\|_{\rm op}^2)}I_m.
\]

No maximum over Gaussian coordinates and no width factor is hidden here.
The length-to-loss calculation has the correct constant:

\[
-\frac{d\sqrt{\mathcal L}}{ds}
\ge\frac{\beta\sqrt\gamma}{2mC_\psi(1+B_0+s)}.
\]

It gives \(S_\gamma\le C e^{C'/\sqrt\gamma}\). The ensuing exponential
loss bound gives

\[
J(t):=\int_0^t\|W(u)\|_{\rm op}
\frac{\|w(u)\|}{\sqrt n}\|r(u)\|\,du
\le J_\gamma\le C(1+S_\gamma)^4/\gamma.
\]

These estimates hold on every truncated interval where the temporary Gram
bound holds. The finite-prefix bounds also cover intervals ending before
\(T\). Thus there is no assumed global Gram gap or circular use of eventual
convergence in these estimates.

## Stopping and bootstrap checks

The independent sign cells contain disjoint unit balls about \(Rv_k\),
all with input projections of absolute value at least \(2R\).
Their Gaussian probabilities have a fixed lower bound
\(p_R=c_pe^{-C_pR^2}\). For fixed \(R\), exponential concentration
gives at least \(np_R/2\) rows per ball.

Stopping each selected row at
\(\tau_j=\inf\{t:\min_a|A_{j,:}(t)x_a|\le R\}\) defines the continuous
quantity

\[
D(t)^2=\frac1n\sum_{\text{selected }j}
\|A_{j,:}(t\wedge\tau_j)-A_{j,:}(0)\|^2.
\]

Every exited row contributes at least \(R^2/n\), so the stopped count is
at most \(nD^2/R^2\). On \(D\le R\sqrt{p_R}/2\), every cell retains
at least \(np_R/4\) rows. These count inequalities need no floor or
ceiling corrections.

Equation (36) is correctly normalized. Giving each retained row the
additional weight \(n(p_R/4)/N_k\le1\) produces its prefactor
\((p_R/4)/N_k\). The retained features differ from their original sign
vector by at most \(\sqrt m(1-\sigma(R))\). The inequality
\((a+b)^2\ge a^2/2-b^2\) then gives

\[
U^\top U/n\succeq\gamma_R I,\qquad
\gamma_R=\lambda_{\rm sign}p_R/16,
\]

once \((1-\sigma(R))^2\le\lambda_{\rm sign}/(4m^2)\).
The required sigmoid accuracy does not have to shrink in proportion to
the small Gaussian mass.

For a stopped row its derivative is the actual derivative times
\(\mathbf1_{t<\tau_j}\) almost everywhere. Different stopping times add no
derivative terms. Masking the first gates, which are all at most
\(\delta_R\) before exit, and applying Minkowski gives exactly

\[
D(t)\le\frac{2M_2\delta_R}{\sqrt m}J(t).
\]

The temporary estimates imply \(\log J_{\gamma_R}\le C_4e^{C_5R^2}\).
The first-tail assumption makes \(\log(1/\delta_R)\) dominate this and
\(R^2\), hence

\[
\frac{\delta_RJ_{\gamma_R}}{R\sqrt{p_R}}\longrightarrow0.
\]

Choose a finite radius making the displacement estimate smaller than
half the continuous barrier. At a hypothetical first barrier hit the
Gram bound remains valid, including at that endpoint, so the same strict
bound contradicts the hit. This closes the bootstrap, including the
case of a hit before \(T\).

The radius is fixed before \(n\) grows. The persistent Gram, finite length,
exponential loss and finite endpoint consequently hold for all time.
There is no interchange with a population limit.

## Explicit example and scope

For

\[
\sigma(z)=c_\sigma\int_0^z e^{-e^{u^4}}\,du,\qquad
\psi(z)=z/(1+z^2)^{\alpha/2},\quad0<\alpha<1,
\]

all real-axis assumptions are verified correctly. The formula for
\(\psi''\), the ratio bound \(\psi(R)/\psi'(R)\le R/(1-\alpha)\),
and the first-tail asymptotic
\(\log\log(1/\delta_R)/R^2\sim R^2\) check directly.

The bounded-strip exclusion is proved: at
\(\zeta_R=(\log R+i\pi)^{1/4}\), the imaginary part tends to zero but
\(|\sigma'(\zeta_R)|=c_\sigma e^R\). A bounded holomorphic function on
a strip would have bounded derivative on a smaller strip by Cauchy's
formula, contradicting this sequence.

The theorem concerns the original full training flow. It does not prove
a population limit, raw GD convergence, or positive feature velocity at
every layer. Positive derivatives exclude plateau-induced freezing but
are not themselves a motion theorem. None of these additional claims is
needed for the stated fitting conclusion.

## Additional checked corollary: analytic approximation to tanh/tanh

The theorem also applies to the following analytic approximating family.
This is an assumption check added by the reviewer, not a claim that the
frozen candidate already contained the formulas.

Fix \(0<\alpha<1\) and \(\varepsilon>0\), and define

\[
\begin{aligned}
\sigma_\varepsilon(z)
 &=c_\varepsilon\int_0^z
   \operatorname{sech}^2u\,e^{-\varepsilon e^{u^4}}\,du,\\
c_\varepsilon^{-1}
 &=\int_0^\infty
   \operatorname{sech}^2u\,e^{-\varepsilon e^{u^4}}\,du,\\
\psi_\varepsilon(z)
 &=\tanh z+\varepsilon\frac{z}{(1+z^2)^{\alpha/2}}.
\end{aligned}
\]

Both are odd, real analytic and strictly increasing. The first is bounded
with limits \(\pm1\), has bounded derivative, and satisfies

\[
\sup_{|z|\ge R}\sigma_\varepsilon'(z)
=c_\varepsilon\operatorname{sech}^2R\,e^{-\varepsilon e^{R^4}}.
\]

The normalizing integral is positive and finite. Its tail satisfies
the superflat condition for every fixed \(\varepsilon>0\).
All fixed-order real derivatives are bounded.

The second derivative of \(\psi_\varepsilon\) is negative for positive
arguments, and its first derivative is even, positive and bounded.
Writing \(p(z)=z/(1+z^2)^{\alpha/2}\), one has

\[
p'(R)\ge(1-\alpha)(1+R^2)^{-\alpha/2},\qquad
\frac{p(R)}{p'(R)}\le\frac{R}{1-\alpha}.
\]

Since \(\tanh R\le1\), these imply

\[
\frac{\psi_\varepsilon(R)}{\psi_\varepsilon'(R)}
\le\frac1{\varepsilon p'(R)}+\frac{p(R)}{p'(R)}
\le\frac{1+\varepsilon^{-1}}{1-\alpha}(1+R).
\]

Every fixed member therefore fits arbitrary fixed labels with the theorem's
high probability. As \(\varepsilon\downarrow0\), dominated convergence
gives \(c_\varepsilon\to1\); differentiation of the explicit integrand on
each real compact interval gives

\[
\sigma_\varepsilon\longrightarrow\tanh,\qquad
\psi_\varepsilon\longrightarrow\tanh
\quad\text{in }C^k([-M,M])
\]

for every fixed \(k\ge0\) and \(M<\infty\). The first convergence for
\(k=0\) follows by integrating its derivative. No constants are uniform
in \(\varepsilon\), so this does not prove the limiting tanh/tanh theorem.

The supervisor's alternative exact-match construction also works in the
\(C^\infty\) class: retain \(\operatorname{sech}^2\) on the prescribed
interval, use a sufficiently short transition and sufficiently small
superflat tail amplitude so the remaining first-derivative integral is
below \(1-\tanh M\), then fill the positive deficit with a nonnegative
compactly supported smooth bump outside the interval. A positive decreasing
upper derivative can similarly transition to a multiple of
\((1+z)^{-\alpha}\). Exact local matching with different tails cannot
preserve real analyticity, by the identity theorem.

## Disposition

No required mathematical correction was identified in the frozen candidate.
Its complete finite-width theorem may be treated as internally checked
together with this report, subject to supervisor reconciliation. This is
not promotion approval, and the tanh/tanh target remains open.
