# Scoped internal audit of the comparator budget and Euler tails

**Verdict.** The new comparator representer, optimal local repair,
orthogonal-halfspace cost identities, leading-coefficient recursion,
Hermite bounds, fit-or-crossing theorem, and conditional gradient-energy
extension pass this audit within their stated scopes. No unconditional
fitting theorem, nonfitting counterexample, or all-step contraction has
been proved. Two presentation issues found during the audit were
corrected and the changed passages were rechecked.

This is an internal scoped proof audit, not a promotion review. Its
scientific inputs were only the two notes named below and the complete
selected explicit-geometry `RESULT.md`. Required rigorous-math and
canonical-notation instructions were applied. Sibling histories and
verdicts were not consulted for this audit.

The initially read SHA256 values were:

- `UNCONDITIONAL_HISTORY_BUDGET.md`:
  `a2004b26a18272fa4d935cbe5931fae5527d5fcc1cd0e30327ae52896cbbe736`.
- `EULER_TAIL_OBSTRUCTION.md`:
  `a829c2bd7b1cf5b2f70fa498916bfdb6f325c2353b8ba6e2e6fd8e6c205d95e0`.
- `studies/three_input_explicit_tp_geometry_20261016/RESULT.md`:
  `d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc`.

The final two note hashes after the scoped corrections were:

- `UNCONDITIONAL_HISTORY_BUDGET.md`:
  `b021a3e260b704d993705965e4bfe9a6714e5ae1c4b1d6833883a78774bffe71`.
- `EULER_TAIL_OBSTRUCTION.md`:
  `ec6ecbdc35da73d1e7f3e4df2fd3b61e6d086fda5e20f29e4c6f32b35ff80fa0`.

## Comparator representer and the local repair

Preserve the notes' network, loss normalization, and \(\tau=2h/3\).
In the initial upper Gaussian space, \(G\sim N(0,S)\),
\(H_a=G_a^2/\sqrt3\), and \(H_y=\sum_a y_aH_a\). Distinct input
lines imply \(C\odot C\succ0\), including planar triples, by the
rank-one versus rank-two argument. Thus both \(S\) and \(Q\) are
positive definite; the inverses used in the comparator construction
are legitimate.

The initialized upper backward pairing for readouts \(u\) and
\(H_y\) is

\[
\mathbb E[\Delta_a^{(2)}[u]\Delta_b^{(2)}[H_y]]
=\frac43\mathbb E[uH_yG_aG_b].
\]

Its middle-layer multiplier is \(S_{ab}\). Its lower independent
transpose-source multiplier, after the input inner product, is
\(4C_{ab}^2/3\). The remaining lower response-response term is

\[
\frac49\sum_{a,b,c,d}y_ay_bC_{ab}
 \mathbb E[X_aX_bX_c^2X_d^2]
 \alpha_{ac}[u]\alpha_{bd}[H_y].
\]

Gaussian integration by parts gives, with no omitted derivative term,

\[
\alpha_{ac}[u]=\frac2{\sqrt3}
 \mathbb E[uG_a(S^{-1}G)_c].
\]

Substitution independently reproduces every coefficient of the
representer \(\Psi_y\) in budget equation (3), and hence
\(\mathcal C(u;y)=\mathbb E[u\Psi_y]\). The derivation includes
both trained hidden blocks and both parts of the Gaussian transpose
rule. Polynomial integrands make the integration-by-parts boundary
terms zero.

The projection repair is valid. Its degree-four coefficient of
\(G_i^4\) is \(28y_i^3/(9\sqrt3)\), so for \(y\ne0\) the
representer cannot belong to the span of the three degree-two initial
features. Full support of \(N(0,S)\) then proves \(d^2>0\).
Every interpolator decomposes orthogonally as \(u_0+v\), where
\(v\) is orthogonal to those initial features. The additional
halfspace constraint is
\(\langle v,\Psi_y^\perp\rangle\ge\|y\|^4-C_0\).
Cauchy--Schwarz yields exactly the correction, minimum norm, and norm
increment in budget equations (7)--(9), including the inactive
constraint case. The separate handling of \(y=0\) avoids division
by \(d^2=0\).

I independently recomputed the reported arithmetic using sparse
polynomial multiplication, rational Gaussian elimination, and recursive
Wick pairing with Python `fractions.Fraction`; no samples or floating
point arithmetic were used. For \(y=e_1\), the representer reduces to

\[
\sqrt3\,\Psi_y
=\frac{28}{9}G_1^4+
 \frac{16}{9}\sum_c(3+12C_{1c}^2)
                    G_1(S^{-1}G)_c.
\]

For orthogonal inputs this gives the displayed coefficients
\(28/9,144/5,-16/5,-16/5\). The checks returned

\[
C_0=\frac{6500}{147},\qquad
d^2=\frac{1815328}{19845}.
\]

For the stated planar geometry the quadratic coefficients of
\(\sqrt3\Psi_y\) are \(-168,392,-200\), multiplying
\(G_1^2,G_1G_2,G_1G_3\), respectively. The independent results were

\[
\begin{aligned}
C_0&=-\frac{7379299394}{163998759},\qquad
d^2=\frac{254923217058296}{2767479058125},\\
B&=\frac{7848866796875}{8418602962},\qquad
B_*-B=\frac{320070077015924314175625}
              {13935697079282724884888}.
\end{aligned}
\]

All three projection residuals were exactly zero in both cases.
The repaired planar alignment was exactly one. Homogeneity gives
\(u_*[2e_1]=2u_*[e_1]\), \(B_*[2e_1]=4B_*[e_1]\), and
the alignment coefficient sixteen for labels \(2e_1\), as reported.

The local expansion is also correct for the enriched comparator.
The actual first hidden displacement is
\(\tau^2(V[y,H_y],D[y,H_y])+O(\tau^3)\). Differentiating the
output with the comparison readout held fixed gives
\(y^\top\varepsilon_2=\tau^2\mathcal C(u;y)+O(\tau^3)\).
Since \(r_2=-y+O(\tau)\), its contribution to \(M_2\) has the
reported negative sign. Both actual hidden displacements are
\(O(\tau^2)\), and current hidden gradient directions are
\(O(\tau)\), so their contribution is \(O(\tau^3)\).
All statements here fix the data and the stage before shrinking the
step; they supply no uniform-in-stage estimate.

The initial version only named \(M_t\). The final version explicitly
defines it by the comparator prediction error minus the pairing of
each current hidden gradient with its accumulated displacement. I
rechecked both minus signs and both factors \(1/n\): the read-in
factor belongs to the mobility metric, and the middle factor belongs
to the middle gradient itself. Substituting the Euler histories gives
the expected positive past-current hidden-history terms.

## Norm balances and orthogonal halfspace cost

The block homogeneity degrees are \(1,2,4\) in \(w,W,A\).
They reproduce all three exact squared-norm increments in budget
equation (10), their discrete corrections in (11), and the
unconditional readout bound (12). The stated displacement bound
\(3TL_0\) follows from Cauchy--Schwarz in the direct sum mobility
metric, conditional on the separately established descent bound
\(\tau\sum E_s\le3L_0\). The note correctly distinguishes the
signed renormalized middle norm from a nonnegative squared displacement.
These statements do not themselves establish descent or control
higher moments.

The interpolation transport identity (13) is valid under its explicit
consistency hypothesis. The quoted numerical hard-history obstruction
\(5547/4900\), however, is attributed to
`FULL_HISTORY_POTENTIAL.md`, which is not an assigned input for this
audit. The two assigned notes do not supply its derivation. It is
therefore an inherited, unaudited supporting claim here, not a premise
used to validate the new comparator repair, halfspace calculation, or
tail theorem. No additional source was fetched.

For the halfspace correction, \(w_t-u\in\mathcal H\) and
\(v\perp\mathcal H\). Writing
\(V=g-\operatorname{Proj}_{\mathcal H}g\), removal of a defect
\(\delta>0\) requires \(\langle v,V\rangle=-\delta\).
The minimum norm is \(\delta^2/\|V\|^2\), with the direction
shown in (14), when \(V\ne0\). Since
\(w_{t+1}=w_t-\tau g\), the exact distance change is

\[
\|v\|^2-2\langle w_{t+1}-u,v\rangle
=\frac{\delta^2}{\|V\|^2}-2\tau\delta.
\]

This verifies the sign that is easy to lose when comparator and
readout move simultaneously. Completion of the square proves the
maximum improvement \(\tau^2\|V\|^2\), the threshold for an
increase, and the constrained optimum
\(\delta=\max\{d,\tau\|V\|^2\}\). When \(V=0\), a positive
deficit cannot be removed in this orthogonal class, as stated.

## Exact tail recursion and Hermite projections

The tail note specializes to \(C=I_3\). Retaining distinct formal
forward sources is essential: even when their realized Gaussian
values coincide, \(w_t\) does not involve the formal variable
\(G_{b,t}\). Thus
\(\partial_{G_{b,t}}\Delta_a^{(2),t}
=(2/\sqrt3)w_t\mathbf1_{a=b}\), and the source transpose formula
has the exact same-time feature term stated in (3). Substitution
gives the cubic coefficient
\(-4\tau r_{a,t}\mathbb E[w_t]/(3\sqrt3)\).

The degree argument is correct. At stage \(t\), lower preactivation
degree is at most \(d_t=3^{t-1}\). For \(t\ge2\), every old
lower feature has degree at most \(2d_{t-1}<2d_t\), and a fresh
transpose source has degree one. Neither can generate total degree
\(3d_t\) after multiplication by the current preactivation. The
same-time cubic is the unique source of its pure monomial
\(X_a^{3d_t}\). This proves recurrence (6), including vanishing
and sign-changing coefficients. The separate base coefficient (5)
correctly includes the older response from the repeated initial call;
it must not be replaced by the same-time term alone.

For completeness, the required Hermite fact follows directly from
Gaussian integration by parts: the monic probabilists' polynomial
\(\operatorname{He}_m\) satisfies
\(\mathbb E[\operatorname{He}_m(X)P(X)]=\mathbb E[P^{(m)}(X)]\)
for polynomial \(P\), and
\(\mathbb E[\operatorname{He}_m(X)^2]=m!\).
Here \(X_a\) is independent of the other lower roots and all
transpose sources. The total-degree bound ensures that the coefficient
of the largest possible power of \(X_a\) has no additional source
factor. Orthogonal projection therefore gives exactly

\[
S_{aa,t}\ge\frac{(2d_t)!}{3}|c_{a,t}|^4,
\qquad
e_{A,t}\ge\frac{(3d_t)!}{\tau^2}|c_{a,t+1}|^2.
\]

No positivity assumption is needed for these two projections.
Iteration of the cubic coefficient recurrence gives the powers of
\(\gamma\), \(c_{a,2}\), and \(3\) in (9) and (21) exactly.
Under the stated nonzero-coefficient and
\(|r_{a,t}\mathbb E[w_t]|\ge\rho>0\) assumptions, the displayed
factorials dominate the remaining fixed exponential factors.
The eventual version follows with the same reasoning from its stated
later nonzero coefficient. These are conditional divergence results,
not proofs of their hypotheses along every nonfitting trajectory.

The gradient normalization is correct:
\(\lim_n n\|\nabla_A\mathcal L_t\|_F^2=4e_{A,t}/9\).
Because the total mobility-weighted squared gradient is the sum of
nonnegative block contributions, divergence of this one contribution
does exclude a vanishing total gradient under the same assumptions.
It implies neither loss divergence nor loss decrease for Euler updates.

## Fit or cross a label: quantifiers and counting

For positive labels and an initial interval with all residuals
nonpositive, coefficient positivity and entrywise covariance
positivity hold jointly by induction through the exact source
recursion. Formal differentiation, multiplication, the nonnegative
update coefficients \(-\tau r_{a,t}\), and Wick pairings preserve
these properties. This is coefficient positivity, not positivity of
every Gaussian variable or every backward field value.

For steps \(t\ge1\), the retained first readout summand gives
\(\mathbb E[w_t]\ge\tau Y/\sqrt3\). At each selected deficit
\(-r_{a,t}\ge\varepsilon\), it yields the stated cubic lower
coefficient \(\beta=4\tau^2\varepsilon Y/9\). Repetition gives
the tracked monomial (12); nonnegative Wick terms give (13), and the
retained upper source/readout terms give (14).

The original wording did not explicitly exclude \(t=0\) from
the selected steps, although \(w_0=0\) makes its cubic term zero.
The final wording explicitly requires indices at least one. This
fixes the standalone monomial assertion. The theorem already counted
only \(s=1,\ldots,K_*-1\), so its proof and conclusion did not
require a change.

If neither event occurs through \(K_*=3m_*+1\), every one of the
\(3m_*\) counted states has some deficit exceeding \(1/\sqrt2\).
Pigeonhole gives one sample with at least \(m_*\) selected updates,
all completed by state \(K_*\). Its output lower bound is
\(F_{m_*}>y_{\max}\), which contradicts absence of a crossing.
The separate \(m_*=0\) case follows from the first readout update.
Thus the fit-or-crossing alternative is valid for each fixed positive
\(\tau\), without any unproved uniform-in-time moment assumption.

The double-factorial estimate in (16) is valid: its last \(d\)
factors are at least \(2d\). Taking
\(m=\lceil\log_3\beta^{-2}\rceil\), with \(\beta\) proportional
to \(\tau^2\), gives
\(K_*\le12\log_3(1/\tau)+O_y(1)\) and \(hK_*\to0\).
Every width limit still fixes its own finite \(\tau\)-dependent
unrolling first, so this comparison does not interchange width and
time limits or assume an underlying population flow.

Crossing is not a failure to fit, and neither moment divergence nor
gradient-energy divergence controls signed-readout output cancellation
after crossing. The notes preserve these distinctions. The audited
results consequently do not decide the original existential choice
of a common step and a finite successful iterate.
