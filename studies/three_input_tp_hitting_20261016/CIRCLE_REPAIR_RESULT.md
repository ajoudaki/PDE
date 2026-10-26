# Population-integrator repair

## Current result

The old three-update numerical boundary is not intrinsic to the population
recursion. The repaired implementation has a validated fourth update on the
mixed-label stress and a validated fifth update on the nearly antipodal
stress. A uniformly reliable six-update integrator and a full-grid hitting
count beyond three are **not yet established**. This is an internal numerical
validation, not an interval certificate or a fitting theorem.

The research-audit workflow separates algebraic correctness, numerical
reproduction and fitting claims. The full-history recurrence and canonical
model are unchanged; no finite-width network is simulated.

## Model and scope

Inputs are unit-circle points at angles \((0,\alpha,\beta)\), with labels
in \(\{-1,+1\}^3\). Both hidden activations are \(z^2/\sqrt3\).
Initialization and Euler mobilities are the canonical ones in
[the source audit](CIRCLE_REPAIR_ALGEBRA_CHECK.md). Physical step size is
\(h=0.1\); the scalar update coefficient is \(2h/3\). The reported loss is

\[
\mathcal L_k=\frac13\sum_{a=1}^3(f_{a,k}-y_a)^2,\qquad \mathcal L_0=1.
\]

The target is first hitting \(1/2\) (also record \(1/5\)), not remaining
below it forever. Gaussian integration nodes are not neurons. All previous
forward/backward responses and formal-source derivatives are retained.

## Small implementation repairs

[CIRCLE_POPULATION_WEIGHTED.py](CIRCLE_POPULATION_WEIGHTED.py) preserves the
old integrator as a separate baseline and makes four changes:

1. **Allow singular Gaussian innovations.** A conditional covariance need
   not have rank three. Factor its rectangular weighted producer with SVD,
   retaining all computed singular values, instead of rejecting a small
   eigenvalue. Material covariance or factorization failures still stop the
   calculation. The historical-input rank check remains separate.
2. **Use exact early information consistently.** Carry the existing Wick
   formulas through forward update two, including source covariances,
   response coefficients and residuals, not just the displayed predictions.
   An agreement check against that same prefix is only an anchor-consistency
   check. The independently implemented third update is the accuracy control.
3. **Improve Gaussian integration.** Positive importance weights broaden
   the initial Gaussian block without changing its target law. Weights are
   the Gaussian density divided by proposal density and node count; they
   are not self-normalized. Every expectation uses its correct population's
   weights. Radial quadrature was also tested and its failed runs retained.
4. **Average the newest upper innovation exactly for prediction.** Given
   the older upper sources, write the current preactivation as \(z=\mu+\eta\),
   with independent centered Gaussian innovation covariance \(Q\). The
   current readout \(w\) depends only on the older sources, so
   \(\mathbb E[wz_a^2\mid\text{older sources}]
   =w(\mu_a^2+Q_{aa})\). This removes integration noise without freezing
   features or discarding history. It applies starting at update two.

Gaussian conditioning preserves the covariance already used to generate
historical sources. For historical covariance \(K\), weighted regression
coefficients \(A\), and weighted residual Gram \(Q\), it extends that
covariance by

\[
\begin{pmatrix}K&KA\\A^\top K&A^\top KA+Q\end{pmatrix}.
\]

After exact anchoring this is a control-variate moment estimator, not the raw
finite-quadrature Gram. Its numerical agreement with the intended moments
must be checked; positivity alone does not establish accuracy.

## Reproduced prefix results

Validation uses independent exact update-three calculations and unchanged
\(10^{-4}\) absolute **and** relative prediction tolerances. Later updates
must agree across two integration resolutions and independent scrambles.
Threshold classification additionally needs a \(10^{-4}\) loss margin.

| Angles, radians | Labels | Last validated update | Loss there | First hit of 1/2 |
|---|---|---:|---:|---:|
| \((0,2,4.2)\) | \((1,-1,1)\) | 4 | 0.368453–0.368459 | 4 |
| \((0,3.2,6.2)\) | \((1,-1,1)\) | 5 | 0.86453207–0.86453219 | Not by 5 |

The mixed-label validation uses \(2^{18}\) nodes with scramble 20261019
and \(2^{19}\) nodes with scrambles 20261018 and 20261019 in each Gaussian
population. The other \(2^{18}\) scramble is retained as a failed calibration:
its independent third-step relative error is \(1.07484\times10^{-4}\), just
outside the fixed tolerance. It is not silently counted as passing.
The near-antipodal validation uses \(2^{18}\) nodes with scramble 20261018
and the same two \(2^{19}\) reproductions. The proposal scales are \((1,2)\).

The equal-label control already hits \(1/2\) at update two and \(1/5\)
at update three, from the pre-existing degree-exact calculation. Its later
fourth-update weighted estimates did not meet the replication tolerance.
No full-grid extension was launched after these six-step validity failures.

Machine-readable accepted comparisons:

- [Mixed-label prefix](../../data/generated/three_input_tp_hitting_20261016/repair_validation_mixed.json).
- [Near-antipodal prefix](../../data/generated/three_input_tp_hitting_20261016/repair_validation_near.json).

[CIRCLE_REPAIR_VALIDATE.py](CIRCLE_REPAIR_VALIDATE.py) regenerates the exact
third-update reference and all pairwise comparisons. Its deterministic
weighted-projection, singular-innovation and radial-moment tests pass, with
maximum errors respectively \(4.89\times10^{-15}\),
\(4.45\times10^{-15}\), and \(2.23\times10^{-14}\).

## Final refinement: condition every newest-block moment

[CIRCLE_POPULATION_CONDITIONAL.py](CIRCLE_POPULATION_CONDITIONAL.py) also
averages the newest Gaussian block in the source Grams, historical pairings
and formal-response expectations, not just the prediction. This removes
another avoidable source of integration noise but does not integrate older
Gaussian blocks exactly. Raw sampled fields remain in every history.

For an updated lower preactivation \(Z=\mu+\eta\), conditionally Gaussian
with covariance \(V\), the implemented identities are

\[
\mathbb E[\phi(Z_a)]=\frac{\mu_a^2+V_{aa}}{\sqrt3},\qquad
\operatorname{Cov}(\phi(Z_a),\phi(Z_b))
=\frac{4\mu_a\mu_bV_{ab}+2V_{ab}^2}{3}.
\]

The formal derivative expectation also includes the covariance between
the preactivation and its formal derivative. It does not differentiate
the Gaussian conditional sampler or its covariance. The upper backward
response is affine in its newest innovation, so its analogous conditional
moments require only Gaussian second moments. The source innovation is
factored from a stacked producer for the residual-mean Gram and averaged
conditional covariance; positive-weight covariance structure is preserved.

[CIRCLE_CONDITIONAL_TEST.py](CIRCLE_CONDITIONAL_TEST.py) compares these
identities, including the formal-derivative correction, with degree-exact
Gaussian quadrature. The maximum moment error is \(2.23\times10^{-16}\);
the conditional-source covariance check has error \(3.56\times10^{-15}\).
See [the test record](../../data/generated/three_input_tp_hitting_20261016/repair_conditional_unit_tests.json).

The prescribed stress pilots and independent near-antipodal reproductions
were rerun with this variant. Its fifth update again passes, with loss
0.86453206–0.86453217, but its sixth update fails: prediction differences
reach 0.08534, far above the unchanged \(10^{-4}\) tolerance. The complete
[conditional-variant validation](../../data/generated/three_input_tp_hitting_20261016/repair_validation_conditional_near.json)
records this failure explicitly. Thus the extra analytical averaging does
not justify a six-step grid sweep.

## What is not resolved

At later updates, repeated squaring creates high-degree Gaussian
polynomials. Rare coordinates can dominate their moments. Mixture and
radial rules yield dramatically different sixth-update values, and some
fifth-update values too. These failed estimates are retained as integration
diagnostics, not interpreted as network divergence, positive limiting loss,
or failure of the fitting conjecture.

Accordingly, the full-grid count at \(h=0.1\) remains the previously checked
829 of 1860 representatives hitting \(1/2\) by update three. The new
mixed-label example does not supply a new complete grid count. The
near-antipodal example does show, at the stated numerical validation level,
that four or five updates at this step size do **not** suffice for every
grid configuration. No conclusion about a common larger count follows.

The bounded repair stops here after the last prescribed implementation
refinement fails six-step validation. This is not a claim that a better
integrator is impossible; the remaining older-source moment-integration
problem has not been solved by these quick repairs.

## Provenance and checks

[CIRCLE_REPAIR_PLAN.md](CIRCLE_REPAIR_PLAN.md) gives the bounded campaign,
unchanged acceptance criteria and implementation clarifications. The
[static algebra audit](CIRCLE_REPAIR_ALGEBRA_CHECK.md) is by a reused-context
non-author, not a blind review. Its reporting caveats were corrected in
the current implementation; they did not change numerical calculations.

The baseline and exact three-update sources remain unchanged. Generated
run directories `repair_*` retain failed attempts, commands, environment,
seeds, source hashes, per-update diagnostics and resource use. Later run
directories also contain their exact source snapshot. The earliest weighted
version is recoverable from [CIRCLE_WEIGHTED_V1.patch](CIRCLE_WEIGHTED_V1.patch)
and the unchanged baseline. Neither the maintained book nor the integrated
compression results were edited; no commit or Git-index change was made.

The campaign has 24 stored trajectory evaluations totaling 287.84 seconds
of measured execution time, plus the short oracle and unit checks. The
largest measured process RSS is 4725712 KiB (about 4.51 GiB). The largest
single recorded trajectory runtime is 26.31 seconds. These are measured
implementation costs on the test machine, not asymptotic bounds.
