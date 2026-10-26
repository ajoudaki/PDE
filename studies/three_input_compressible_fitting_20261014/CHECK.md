# Internal check of the output-gain corollary and its scope

Date: 2026-10-14. This check records a partial result. The user's fixed-pair
universal fitting/compression target remains unresolved.

## Frozen inputs and method

- Maintained source: `docs/08b-trajectory-compression.qmd`, SHA-256
  `4b18d60c47f760e91d0077182b56c97484697753937c814d64264d52df2d03aa`.
- Candidate: `OUTPUT_GAIN_COROLLARY.md`, SHA-256
  `ce1b30336797fe1de9ddc732dd693d4a0ef97483e5ce0e55aaf8469e83c5bf84`.
- Contract audit: `CONTRACT_CHECK.md`, SHA-256
  `b3b218d2ee7f2730500883be1cc63a9d1dde9aa673d6398eb2431f3b5fe3e296`.

The root read the complete candidate and the completed contract audit, checked
the maintained model, theorem statement, full dense-fitting proof, selected
readout/optimizer definitions, and initialized-Gram argument. A scoped reader
separately checked the algebraic gain transfer, including the selected
optimizer's extra deficit state. That reader was not a blind promotion reviewer.
No numerical experiment, symbolic-computation oracle, or external theorem was
used. SHA-256 values were obtained with `sha256sum`.

## Checks and outcome

1. **Regularity and initial gap.** On the strip of width one, tanh and
   `1+tanh` have bounded first derivative. On the half strip their first two
   derivative bounds and values at zero admit the stated base constant 16.
   The differential isolation argument proves first-Gram positivity for
   three nonparallel tanh ridges. For `1+tanh`, evaluation and differentiation
   at zero reduce a null combination to an affine dependence of three
   distinct unit-sphere points, which cannot occur. Full Gaussian support
   gives second-Gram positivity. The diagonal bounds verify `gamma<3`.

2. **Canonical dense flow.** At identical raw weights, the top activation
   gain gives `f_G=G f_base` and
   `L_G(theta;y)=G^2 L_base(theta;y/G)`. The mobility operator is unchanged,
   so every raw weight equation has the same common factor `G^2`. This proves
   exact time conjugacy, with identical initialized hidden matrices and zero
   readout. No stored-readout reparameterization is used. The base residual
   decay and path-length bound give the candidate's displayed rate and
   finite endpoint, with the time limit taken first at each finite width.

3. **Selected-runtime covariance.** The selected optimizer is a prescribed
   system, not gradient flow of its corrected prediction. The check therefore
   substitutes directly: selected weights remain the base weights at time
   `G^2 t`, deficits multiply by G, top-feature operator V multiplies by G,
   and Q by `G^2`. The corrected-readout formula then leaves its weight vector
   unchanged. Both backward responses multiply by G and the selected sample
   matrix by `G^2`. Weight equations gain `G^2`; the deficit equation gains
   `G^3`, exactly as differentiation of the transformed state requires.
   The added argument is included in candidate equations (12a)--(12c).

4. **Compression and initialization.** The time substitution is a bijection
   of `[0,infinity]`. Both approximation error and independent-reference
   variability multiply by G, so the relative ratio is identical. Absolute
   error is `G (Y/G)/n=Y/n`. The same source spaces, initialized-image pairing,
   metrics, and mixers suffice under constant amplitude/time rescaling.
   Storing the gain adds one scalar. Initialization uses only the permitted
   base construction, known labels divided by G, and the unchanged Gaussian
   arrays; it needs no future trained state as an extra input.

5. **Scope and edge cases.** G depends on the fixed triple and finite label
   bound and is fixed before width grows. No uniform event over a label ball
   or all datasets is claimed. Zero labels are stationary and excluded from
   the relative ratio. Coincident inputs are excluded even if labels agree.
   The optional antipodal extension inherits fitting/compression but not the
   source's stronger nonparallel-input nonlinear-motion certificate. The
   original nonparallel version does inherit that certificate, with constants
   depending on G. No raw-GD or finite-precision result is inferred.

Outcome: the per-problem gain corollary passes this internal algebraic and
hypothesis check. The universal fixed-pair claim is not proved by it. The
compression-contract audit concerns direct use of the original theorem;
the corollary instead uses an exact reduction to a different small-label
problem, so the two findings are consistent. The entire maintained
compression proof was not independently re-audited in this check.
