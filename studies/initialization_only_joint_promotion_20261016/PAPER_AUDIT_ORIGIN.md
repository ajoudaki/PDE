# Independent audit of the initialization-only manuscript integration

Verdict: **SCOPED PASS.** I found no required mathematical or source-faithfulness correction in the frozen addition. This verdict covers the initialization-only proposition, its complete new proof, its use of the inspected in-paper dependencies, and its correspondence with the complete established book section. It is not a whole-paper audit, a new verification of the entire underlying cavity probability proof, a compilation/layout verdict, or an experimental reproduction.

Reviewer: `/root/paper_origin_independent`. Date: 2026-10-16. The author/assembler identities `/root` and `/root/paper_init_proof` did not participate in this review. I used the neutral assignment and frozen inputs only; I did not read study history, original study research, another review, live manuscript/book files, or `old_docs/`. I did not edit manuscript/book files or use Git.

## Input and reading coverage

All scientific inputs were under:

`data/generated/initialization_only_joint_promotion_20261016/paper-integration.04V4lX/review-input/`

The following are the exact reviewed coverage ranges; a whole-file hash below does not imply whole-file reading when a range is stated.

| Frozen input | Read coverage and role |
|---|---|
| `paper/compact_initialization_only.tex` | Complete, lines 1–1214: clock, tube, forced-prefix argument, precision, rational selection/rounding, fitting/comparison, both adapters and cost ledger. |
| `docs/08b-trajectory-compression.qmd` | Complete assigned section, lines 7397–9508, “Stable compilation from initialization.” No other book section was read. |
| `docs/notation.qmd` | Complete, lines 1–98. |
| `paper/main.tex` | Lines 1–615 and 980–1025: abstract/introduction, exact setup and probability convention, headline/result statements, initialization-only and rollout distinctions, experimental-scope qualification, concluding scope and appendix inclusion. |
| `paper/appendix.tex` | Complete, lines 1–87: dependency order and headline assembly. |
| `paper/compact_initialization.tex` | Lines 1–704 and 917–1035: actual dense-field and complex-ball subtraction, scalar-polynomial proof, capped panels, real-node interpolation, positive joint quadrature and explicit harmonic basis arithmetic. The implicit-Gaussian construction was not reviewed. |
| `paper/compact_selected.tex` | Lines 1–650 and 752–980: actual sparse-metric proof, complete selected optimizer/fitting/comparison proof and coefficient ledger, harmonic approximation proof and count. The initialization-jet and Taylor existence constructions outside these ranges were not reviewed. |
| `paper/compact_width.tex` | Lines 1–280, 392–468, 630–710 and 1070–1184: finite source statement and width formula, initialization/Gaussian envelope, quantitative full-domain cap, source-event closure/panel count, and polynomial Taylor accuracy/storage gates. The full cavity probability argument and independent dense lower-bound proof were not re-audited. |
| `paper/compact_foundations.tex` | Lines 1–283 and 1240–1470: source statement, coefficient definitions/power proof, real carrier continuation, and complete residual-adapted finite-panel domain proof, including its negative corner. |
| `paper/compact_fitting.tex` | Complete, lines 1–241: dense initialization/fitting, energy and endpoint proof, plus signed perturbation lemma. |

The initially batched tool output was truncated; the affected proof coverage was reread in bounded chunks before this verdict. I also read the complete `solve-math-rigorously` and `explain-with-canonical-notation` skills and the latter's complete neural-network reference. No new numerical experiment is claimed or used.

## Source correspondence and public claim

The new proposition preserves the established book's assumptions and qualification: Gaussian hidden initialization and zero readout, fixed admissible data and problem parameters, positive feature-Gram gap, small positive label scale, the original unrounded dense reference, the corresponding promised query domain, and exact-real autonomous runtime after finite-precision setup. The notation translation is explicit: the book's stored readout is the paper's `w`, and the established comparison deficit is `c_C=-r_C`. The signs in the new residual equations and cancellation agree with that translation.

The paper retains all principal book distinctions: setup bit work and peak bits are `n^{2+o(1)}`; fixed retained numerical coefficients have logarithmic bit descriptions; arbitrary supplied real data and evaluator work are charged separately; no infinite-time rounded-runtime guarantee or near-linear implicit-Gaussian compiler is asserted. The experiments are explicitly attributed to rollout preparation, not evidence for this initialization-only compiler. The main proposition's relative-discrepancy conclusion follows from the preserved `Y/n` absolute error and the unchanged dense comparison event; it introduces no new lower-bound claim.

The appendix is a condensed reordering of the complete book argument. In particular it moves rational assembly ahead of the adapters, retains the book's separate full-matrix and finite-table first-layer realizations, and reproduces the actual-list probability gate rather than silently replacing it with a fixed-list asymptotic result. Omitted expansion detail is supplied by the specifically inspected earlier in-paper formulas and proof bodies.

## Adversarial checks

1. **Clock containment, including negative real time.** The required domain is the full vertically fibered domain in `cp:src-panel-working`, not merely a union of disks around nonnegative times. The quantitative cap in `compact_width.tex` verifies its propagator premise and negative-corner margin. From `lambda <= K` and `2 K r <= 1`, the stated bounds on the clock exponent hold. The Möbius factor stays in the right half-plane; its principal logarithm and small positive power give an injective holomorphic map. On the larger radius `k(T+2a_c)/k(T+a_c)`, the image has real part between `-a_c` and `T+2a_c` and vertical magnitude at most `h(max(x,0))/4`. The explicit `r/8` margin stays inside the true domain. Nonnegative clock coefficients justify the radial path-length bound used in stability. The inverse-gap formula avoids cancellation of two near-unit numbers. I found no substitution of a disk-cover claim for this stronger domain conclusion.

2. **Finite-prefix induction and analytic continuation.** For each completed prefix, its exact defects define a polynomial forcing. Triangular coefficient comparison identifies the rounded prefix with the corresponding prefix of the forced analytic solution. Radial continuation gives

   `||U_k-theta∘psi|| <= exp(A_*) (epsilon_0 + S_psi zeta_F + P epsilon_r) <= 3 epsilon_theta/8 < b_n/2`.

   The forcing is integrated in the clock variable, so no inverse of a small clock derivative enters. The strict tube margin prevents exit; the parameter-dependent radial Picard construction supplies holomorphy across rays. At the next arithmetic step, bounds come from the already-certified preceding forced solution. Thus the reasoning does not assume the rounded Taylor polynomial itself lies in the tube, does not assume convergence of unverified later prefixes, and does not turn the finite computation into a dense physical-time rollout.

3. **Precision and hidden amplification.** The complex-ball and activation-substitution constants really are defined and proved in the earlier initializer. They provide `L_n=O(sqrt(ell))`, `A_*=O(ell^(3/2))`, activation degree `D=O(ell^2)`, and passive-source Lipschitz factor `C_G=O(n)`, with `ell=log(en)`. The clock gap gives `P=n^{o(1)}`. Crucially, `P log(1/rho_c)=O(ell)`, so Cauchy bounds give a coefficient envelope with logarithm `O(ell)` despite the much larger temporary degree. The circuit calculation pays Horner conditioning separately from completed network intermediates and propagates errors through a fixed number of layer groups. Its logarithmic amplification is `O(D ell)`, yielding `O(ell^3)` source bits. I checked the source tail, coefficient-sum, inverse-clock, Horner and approximate-input allocations; they fit strictly inside the source tolerance. No high activation derivative or exact elementary-function oracle is silently supplied.

4. **Passive sources and exact query identity.** The finite-list source event is applied to the exact deterministic unit-input list. Rounded query coordinates are handled as numerical perturbations afterward. Passive backward sources use the explicit `sqrt(n)` conversion from their RMS carrier bound, giving polynomial additional precision cost; they are not assigned the smaller training coordinate cap and do not alter the training vector field. Harmonic's whole-sphere accuracy comes from its separate joint analytic source theorem, not from a purported whole-sphere origin clock.

5. **Actual growing-list probability gate.** Harmonic enumerates deterministic quadrature nodes before initialization, then imposes `n >= N_src(m+N_x,rho)` with the exact finite-width source formula. The additional event is intersected with the original sphere event by a union bound; independence is unnecessary. Its displayed orders give `N_x=O(ell^(3(d-1)/2))`, and substitution in the actual source gate gives a fixed power of `ell`, eventually below `n`. The `d=1` branch instead uses the two sphere points and the gate for `m+2`. The paper claims eventual Harmonic validity and expressly does not claim its old numerical threshold or polynomial whole-sphere onset. Taylor's changed constants remain within the inspected polynomial source/count/tail gates.

6. **Small singular values and exact-rank decisions.** Exact rank is computed only after rational rounding. The selector's sum gap is at least `1/8`; some row consequently has `L-U >= 1/(8n)`. The stated bounds imply a reciprocal-weight interval of width at least `1/(80000 n r^2)`, so its common dyadic mesh has a guaranteed admissible point. Fraction-free minors bound the bit lengths of rank, inverse and selector operations even with extremely small nonzero source singular values. The final selected metric has minimum eigenvalue at least `1/(4000 n r^2)`. This justifies the subsequent metric and mixer rounding without assuming a source singular-value gap or using an exact-real rank oracle.

7. **Perturbed initialization and all-time transfer.** Rational initialized maps retain their cap through contraction, and their discrepancies from the original dense maps are explicitly paid in the paired-image errors. Rounded metrics retain the gate constant two. The new first-table realization remains valid even when rounding breaks a linear relation among declared inputs: the proof-only first-matrix increment gives the stated column dynamics and energy identity without requiring initial input rank. The changed initial Gram loses less than `sqrt(lambda)/16`; the actual stopped fitting proof supplies movement less than `sqrt(lambda)/8`, leaving the strict `lambda/4` Gram margin. The comparison reference starts from the same rounded arrays, so its parameter error starts at zero. Its reference fields remain restrictions of the original dense fields. The residual-sign translation gives the same dissipative cancellation, source-energy bounds and explicit comparison coefficients. The inspected endpoint proof uses precisely the retained caps, Gram margin and energy bounds, so the fitted limit is covered.

8. **Setup accounting and boundary cases.** The ledger includes dense initialized matrices, all temporary parameter coefficients, repeated-prefix convolution, source evaluation, coefficient accumulation, initialized images, rational selection, geometry, and initial training-feature evaluations. It charges supplied-number and activation evaluation separately. Multiplying the displayed arithmetic ledgers by polynomial word-cost factors preserves `n^{2+o(1)}` because the sole non-polylogarithmic temporary order is `P=n^{o(1)}`. Taylor's assembly precision is `O(ell^(5/2))`; Harmonic's is `O(ell^(3d/2+2))`. For `d>=2` that bounds the additional `O(ell^3 log(e+ell))` geometry precision, while `d=1` has no spatial geometry. Original data are excluded from the finite-description claim, and an exact rational metric inverse is not miscounted as a short fixed coefficient. The constant source covers rank one; zero labels are outside the positive-label setup and are separately identified as stationary; no nonsingularity of the input Gram is assumed.

## Required corrections and limits

Required corrections: none found within the stated scope. No missing scientific input blocked this review.

The verdict relies on the earlier source-event and dense-variability results as established in-paper dependencies. I checked their statements and the domain/width proof interfaces needed here, and read the actual reused deterministic proofs listed above; I did not independently redo every probability estimate in the entire foundations section or the dense lower-bound argument. Typesetting, preservation of unrelated manuscript content and compilation are outside this review. There is no new experimental claim to validate.

## SHA-256 fingerprints

These fingerprints identify the frozen files reviewed, rather than live files.

```text
03cb5fde66659223c8297afef39e3ac6ddda699197a6f736002a402d11764fa3  paper/compact_initialization_only.tex
39a7e5ef07254c2c9038808266b08b631c02216b58b67db9677f196f4dd9f1a2  paper/main.tex
fbdb3450c567b0f61d3917cb43e9f2c3b4ad606430fb58de764f3bc7e624ec8b  paper/appendix.tex
f5e775fffa6ec922373d19f42015660f6c81def9200c69495c7702d62ca8057b  paper/compact_initialization.tex
38cb962602e6b0189269fd4bbcbaf3551794563c62e43ed81617c923259d43df  paper/compact_selected.tex
e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe  paper/compact_width.tex
44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a  paper/compact_foundations.tex
6efe077759c846c4b3d79f999c37d2d1478bae549d49fc9666837efbf9f1a01f  paper/compact_fitting.tex
78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023  docs/notation.qmd
c47b83939a6eced21e93b0feffb78b4fd191bd3bed03733b49d74b19974c4877  docs/08b-trajectory-compression.qmd
aff652e349a332649fc6e3f3f58bd6de4731e87193144db410b1a4c105c6b654  docs/08b-trajectory-compression.qmd lines 7397–9508 (sed output including line endings)
```
