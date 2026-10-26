# Internal reconstruction of the population geometry

## Scope, sources, and verdict

This is a scoped internal adversarial check, not an independent promotion review. The reviewer had previously developed the same study's stationary-geometry route. This assignment authorized only RESULT.md, POPULATION_GEOMETRY.md, required instructions, and the reviewer's own derivations. No other studies, source artifacts, scientific retrieval, or simulations were used. The finite-width Euler basin proof was assigned to another reviewer and was not read or audited here.

The final reviewed source hashes are:

| File | SHA256 |
| --- | --- |
| RESULT.md | a991f433aacdb0afe178939aeac0a0198fcaab6afc7e780c99cfedaec804621c |
| POPULATION_GEOMETRY.md | 8c830d4b1a9b7841c9a9681dfecce440887391806fa9d929e0a5f263412c4cd2 |

**Verdict: internal PASS for the audited claims with their stated hypotheses.** No unresolved mathematical defect was found in the Gram fixed-point certificate, full-rank stationary classification, quantitative near-stationary restriction, rare-set descent and operator lift, conditional attraction obstruction, population Hessian test, supremum-topology minimum classification, or the two Gram counterexamples. This verdict does not validate the separately reviewed finite-width basin theorem.

## Issues identified and resolved before the final freeze

1. The earlier RESULT.md attraction paragraph required a continuous evolution but did not explicitly require continuity of the loss in the chosen topology. State convergence alone need not imply convergence of a cubic observable in arbitrary finite-moment topologies. The final text explicitly requires continuous loss and gives readout \(L^2\), upper-preactivation \(L^4\) as a sufficient example.
2. The earlier finite-\(L^p\) wording could be read as asserting smallness of arbitrary backward-response norms. The replacement construction controls readout and upper forward fields, together with the Hilbert–Schmidt middle increment. It does not generally control all backward fields. The final text explicitly limits the norm claim to forward fields and states the backward-domain caveat.
3. The first Gram counterexample in POPULATION_GEOMETRY.md did not explicitly make the half-probability event independent of the two Rademacher signs. That independence is needed for its asserted means and pairings. The final version requires independence from both signs jointly, making the intended product-space construction valid.

The final versions also explicitly require the constructed nearby states to be admissible restart states before applying the dynamical attraction corollary. The dual-feature inverse notation was corrected to \([(Q^{(1)})^{-1}]_{ab}\).

## Reconstruction checks

### The tangent Gram certifies exact stationarity

For the finite model, direct differentiation gives

\[
\nabla_w\mathcal L=\frac{2}{3n}\sum_a r_a h_a^{(2)},\qquad
\nabla_W\mathcal L=\frac{2}{3n}\sum_a r_a\delta_a^{(2)}h_a^{(1)\top},\qquad
\nabla_A\mathcal L=\frac{2}{3n}\sum_a r_a\delta_a^{(1)}x_a^\top.
\]

Multiplying their squared norms by the block mobilities \(n,1,n\), respectively, gives exactly \((4/9)r^\top Kr\) with the source's normalized Gram entries. The middle term has the required \(n^{-2}\) factor; the first-layer input factor is \(x_a^\top x_b\), with no extra input normalization.

Each term is a squared norm of a residual-weighted update field. Thus its vanishing is equivalent to vanishing of all update blocks. The same proof holds for the displayed population tensor-product norms whenever the stated fields and adjoint actions exist. It proves an exact current-state certificate, not convergence to a fixed point.

### Full lower-feature rank and near-stationary quantization

Let \(Q\) be the lower-feature Gram and assume \(Q\succ0\). Its dual features separate each coefficient in the middle update, so stationarity is equivalent to

\[
r_awz_a=0\quad\text{for every sample},\qquad
\sum_a r_a z_a^2=0
\quad\text{almost everywhere}.
\]

The first condition also kills the first-layer update, using the actual adjoint and linearity. If \(r_a\ne0\), it forces \(wz_a^2=0\) and hence \(f_a=0\), so \(r_a=-y_a\). Zero labels therefore cannot be missed at such an equilibrium. The residual-pattern criterion retains the additional pointwise cancellation on zero-readout neurons and is sufficient as well as necessary.

Writing \(\lambda=\lambda_{\min}(Q)\) and \(M=\max_a\mathbb E z_a^2\), the quantitative bound follows from

\[
r^\top Kr\ge\frac{4\lambda}{3}\sum_a r_a^2\mathbb E[w^2z_a^2],
\qquad
3f_a^2\le\mathbb E[w^2z_a^2]\mathbb E z_a^2.
\]

Division is valid only for positive second moments; a zero second moment makes the corresponding prediction zero. Under a uniform positive lower bound on \(\lambda\), a uniform finite upper bound on \(M\), and \(r^\top Kr\to0\), this gives
\(f_a(f_a-y_a)\to0\). Consequently every prediction limit has coordinates in \(\{0,y_a\}\). If the loss converges, residuals and predictions are bounded, so a convergent prediction subsequence exists and identifies the loss limit with the stated finite subset-sum list. The claims do not assert persistence of those bounds under training.

### Rare-set descent and its operator realization

At a stationary point choose a missed sample \(b\) and a set \(E\) on which the existing readout and upper preactivations are bounded. Replacing those fields on \(E\) by

\[
w'=-\operatorname{sign}(r_b),\qquad
z_b'=1,\qquad z_a'=0\ (a\ne b)
\]

removes a contribution with zero residual pairing, since \(\sum_a r_a z_a^2=0\) pointwise. If \(\mu=\mathbb P(E)\), the exact change obeys

\[
r^\top\Delta f=-|r_b|\mu/\sqrt3,\qquad
\|\Delta f\|_2=O(\mu).
\]

Thus the negative term in the loss expansion has order \(\mu\), and its positive square term has order \(\mu^2\). For a nonstationary point the old residual pairing is bounded on the chosen set; a fixed sufficiently large replacement amplitude makes the same argument work. That amplitude is chosen before sending \(\mu\) to zero.

For dual lower features \(v_a=\sum_b(Q^{-1})_{ab}h_b^{(1)}\), the finite-rank increment

\[
\Delta W=\sum_a\Delta z_a\otimes v_a
\]

realizes the changes exactly while keeping the lower features fixed. Its squared Hilbert–Schmidt norm is

\[
\|\Delta W\|_{\mathrm{HS}}^2
=\sum_{a,b}\langle\Delta z_a,\Delta z_b\rangle(Q^{-1})_{ab}
\le\lambda_{\min}(Q)^{-1}\sum_a\|\Delta z_a\|_2^2.
\]

Every replacement difference is bounded and supported on \(E\), so its finite-\(L^p\) norm tends to zero, and the operator increment tends to zero in Hilbert–Schmidt norm. Nonatomicity supplies arbitrarily small positive-measure subsets. The proof does not require that the original middle operator itself be Hilbert–Schmidt.

The construction concerns the ambient forward-loss landscape. It does not automatically preserve the domain of a population backward operator or implement an Euler step. The final sources retain both distinctions.

### Continuity and the conditional attraction obstruction

For \(w\in L^p\), \(z_a\in L^q\), the condition \(1/p+2/q\le1\) makes \(\mathbb E[wz_a^2]\) continuous in these coordinates by Hölder's inequality and continuity of multiplication in the corresponding spaces. The example \(p=2,q=4\) satisfies equality.

If a lower-loss perturbation is an admissible restart in a proposed open basin and all its future losses are nonincreasing, it cannot converge to a higher-loss equilibrium when loss is continuous. For a compact attracting set, choose a perturbation below the minimum loss on that set. Attraction and compactness produce a trajectory subsequence converging to a point of the set, contradicting continuity and the preserved strict loss bound. This reasoning requires neither a claim of reachability from canonical initialization nor an assumption that Euler follows the constructed perturbation.

### Hessian, uniform topology, and Gram counterexamples

For a readout direction \(u=\delta w\) and upper-preactivation directions \(V_a=\delta z_a\), the population second variation has the coefficients

\[
\frac23\sum_a(\delta f_a)^2+
\frac{4}{3\sqrt3}\mathbb E\!\left[
w\sum_a r_a V_a^2+2u\sum_a r_a z_a V_a
\right].
\]

At a full-rank equilibrium the omitted second-order preactivation term has coefficient \(r_a\Delta_a^{(2)}=0\). Localized variations establish the stated necessary-and-sufficient positive-semidefinite condition \(r_aw\ge0\), \(r_az_a=0\) almost everywhere. This is a second-order classification, not a sufficient minimum criterion.

The supremum-topology minimum criterion correctly requires a uniform readout sign margin. If that margin fails, a small readout change and activation on a suitably small set supply descent while staying small in the supremum topology. The proof uses nonatomicity in this version; it does not assert a conclusion for a restricted admissible tangent space.

The repaired first Gram example has equal forward pairings but different \(\mathbb E[w^2z^2]\), hence different middle gradients. In the second example, both readout laws have mean \(-2\) and second moment \(5\). With \(W=0\), every upper and backward field vanishes, so both tangent Grams are zero and both states are fixed. The uniformly negative readout is a supremum-topology minimum; the readout with a positive-measure positive part has a negative-curvature activation direction. Repeating these exact equilibria preserves equality of the listed time-indexed pairwise Grams. The sources correctly exclude any inference about Gaussian-reachable histories.

## Limits of this internal pass

This audit establishes no persistence of full lower-feature rank, no uniform control of moments, no interchange of width and long-time limits, no automatic population Euler restart admissibility, and no canonical-initialization reachability result. It does not rule out thin stable sets, singular-rank limits, noncompact limits, or dynamics without loss monotonicity. The finite-width basin derivation and its current-state-computable neighborhood constants are outside this assignment.
