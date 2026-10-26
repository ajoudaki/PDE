# Stein solver: scoped numerical design and code audit

Status on 2026-10-18: numerical design and the assigned final implementation
reviewed. The reported core-output, mixture, coverage, provenance, and cost
recording issues were repaired and the changes inspected. No unresolved
blocking correctness defect was found within this static-audit scope.
This report is an internal implementation audit,
not an independent promotion review and not trajectory validation. The auditor
has run no population experiment.

The initial scientific inputs for this pass are `GEOMETRY_FAST_RESULT.md`,
`GEOMETRY_FAST_CAUSAL.md`, `STEIN_IMPLEMENTATION_PLAN.md`, and the supplied
`Pasted text.txt` attachment. No other study or unassigned scientific source
was read. The canonical-notation skill and its neural-response reference govern
the formulas below; the research audit workflow keeps algebra, numerical
consistency, and empirical accuracy separate.

## 1. Exact law and discrete producer metric

For producer fields \(F_1,\ldots,F_p\), the corresponding centered Gaussian
sources have covariance \(\mathbb E[F_iF_j]\), an **uncentered** producer
Gram. If \(e_k\) is an orthonormal basis of their span and
\(R_{ik}=\mathbb E[F_ie_k]\), then \(g_i=\sum_kR_{ik}\xi_k\), with
independent standard Gaussian \(\xi_k\), gives the correct source law. The
Stein contraction is

\[
\sum_iF_i\mathbb E[\partial_{g_i}P]
=\sum_ke_k\mathbb E[\xi_kP].
\]

This equality includes singular producer Grams. It does not reconstruct
individual formal derivatives in null directions, which do not affect the
physical contraction.

With positive weights \(\omega_n\), weighted QR instead uses the discrete
inner product \(\langle F,H\rangle_N=\sum_n\omega_nF(z_n)H(z_n)\).
It preserves this discrete Gram and its already constructed old block. That
is an algebraic consistency property, not proof that the true Gaussian Gram
is accurate. In particular, an exactly known initial covariance must not be
inserted only into the source factor while its paired producer basis is
orthonormalized using a different numerical Gram.

If a deliberately hybrid scheme does make that substitution, the resulting
source-versus-producer Gram mismatch is an additional numerical error. It need
not be a persistent model error if it vanishes under refinement, but it must
be measured and budgeted; exact discrete covariance preservation can no longer
be claimed.

The simplest coherent exact initialization is a fixed positive rule exact on
the required initial anchor products. For circle inputs the lower root has
two independent Gaussian coordinates; a three-node tensor Gauss–Hermite rule
per coordinate integrates the initial feature Gram exactly. Four nodes in
each of the three upper root coordinates integrate the cubic first upper
backward-response Gram exactly. Four nodes also suffice for the initial
lower-root products through degree six. Any QMC innovation coordinates can
then be paired with these root nodes by a true product rule. The cost
multiplier must be reported. Exact initialization does not make later
nonlinear integrals exact.

An alternative is a completely discrete source law with its initialization
error reported. A hybrid corrected metric requires its own consistent
factorization and positivity argument; positivity of one corrected block
alone is insufficient.

## 2. Cheap exact variance reductions

Let a current upper preactivation, conditional on older coordinates, be
\(Z_a=\mu_a+\sum_jL_{aj}\eta_j\), where \(\eta\) is a fresh standard
Gaussian block and the current readout \(w\) depends only on older
coordinates. Put \(Q=LL^\top\) and
\(\Delta_a=2wZ_a/\sqrt3\). Exact conditional integration gives

\[
\begin{aligned}
\mathbb E_\eta[wZ_a^2]&=w(\mu_a^2+Q_{aa}),\\
\mathbb E_\eta[\eta_j\Delta_a]&=2wL_{aj}/\sqrt3,\\
\mathbb E_\eta[\Delta_a\Delta_b]
&=\tfrac43w^2(\mu_a\mu_b+Q_{ab}).
\end{aligned}
\]

Likewise, if a new lower preactivation is affine in its newest reverse-source
innovation, \(Z_a^{(1)}=\mu_a+\sum_jL_{aj}\eta_j\), then

\[
\mathbb E_\eta[\eta_jH_a^{(1)}]
=2\mu_aL_{aj}/\sqrt3,
\qquad H_a^{(1)}=(Z_a^{(1)})^2/\sqrt3.
\]

These identities remove noisy newest-coordinate score products. They retain
all reuse terms, and do not resolve dependence on older root coordinates.
Using conditional expectations for source Grams while retaining merely
sampled newest coordinates can make the old producer basis nonorthonormal
under the next stage's empirical metric. Such a construction must explicitly
account for this defect; it must not assume ordinary weighted-QR invariants
continue to hold after changing the metric.

For a scalar response \(F\), the exact control-variate identity

\[
\mathbb E[\xi_jF]
=\mathbb E[\xi_j(F-P)]+\mathbb E[\xi_jP]
\]

allows a low-degree polynomial \(P\) with analytically known Gaussian score
moments. A frozen analytic initial-response anchor is admissible. A same-cloud
fit does not inherit independent-sample unbiasedness; using a separately
discarded pilot or explicit cross-fitting would be needed for that claim.
Subtracting and re-adding an old estimate obtained with the identical rule is
only algebraic rearrangement and does not by itself reduce integration error.

## 3. Normalized Gaussian-shell mixtures

For a \(k\)-dimensional standard Gaussian block \(z\), write
\(r=\|z\|\). A nonnegative radial power \(p\) defines the normalized
density

\[
q_p(z)=\frac{r^p\varphi_k(z)}{M_{k,p}},
\qquad
M_{k,p}=2^{p/2}\frac{\Gamma((k+p)/2)}{\Gamma(k/2)}.
\]

It is sampled with independent uniform direction and squared radius having
the chi-square law with \(k+p\) degrees of freedom. For a mixture with
nonnegative coefficients \(\alpha_p\) summing to one, including
\(\alpha_0>0\), use

\[
\frac{q(z)}{\varphi_k(z)}
=\sum_p\alpha_p\frac{r^p}{M_{k,p}},
\qquad
\omega_n=\frac1N\frac{\varphi_k(z_n)}{q(z_n)}.
\]

Every point uses the complete mixture density, regardless of its sampled
component. Independent tilted blocks multiply density ratios. Evaluate the
mixture ratio in logarithms using log-sum-exp, treating \(p=0\) separately
at \(r=0\). If using fixed component allocations, their actual fractions
must match the mixture coefficients in the deterministic-mixture estimator.

Retain the raw positive importance weights and report their total, together
with effective sample size and largest contribution diagnostics. Dividing by
their random sum produces a different, self-normalized estimator and hides
the constant-function normalization error. It may be used only as an explicit
separate method, not silently substituted for the normalized proposal.

Gaussian-component protection bounds the importance ratio but does not
control the size of a high-degree response. Mixture and scramble agreement
therefore remain numerical evidence, not a missed-tail certificate.

## 4. Required implementation audit points

- Retain both Stein contractions and both learned-history sums with the
  specified Euler time indices. Residuals belong to the Euler and learned
  history coefficients, not inside the definitions of backward responses.
- Cache the exactly repeated initial forward call by its causal identity.
  Do not identify an arbitrary small innovation with an exact dependency.
- Reorthogonalize new residual fields and check reconstruction and weighted
  orthogonality. A positive innovation below resolvable precision is a failed
  numerical gate, unless an exact identity establishes its absence.
- Preserve paired source-coordinate order when extending bases. Retain all
  source factors and physical histories needed for the requested full Grams.
- Stop if the number of genuine producer directions exceeds the effective
  positive-weight record dimension, or if finiteness, orthogonality, or
  reconstruction fails. Rank truncation and covariance ridges would change
  the specified solver.
- Distinguish an analytically enforced anchor check from an independent
  early-geometry check. Correct predictions alone do not validate source or
  backward-response geometry.

## 5. Core implementation inspection

Root explicitly assigned `CIRCLE_STEIN_CORE.py`. The complete 461-line file
was read at SHA-256
`c2e3acdadce2ba5394dfcfffaf8e277267aa30cc54110ad75b27b354d12d6934`.
No code, unit test, or population trajectory was executed by this auditor.

No blocking recurrence defect was found by inspection. In particular:

- The simultaneous Euler update uses the preceding completed residual and
  backward field. It uses \(\tau=2h/3\) and the correct input Gram factor.
- The forward Stein term uses only the existing reverse basis. The reverse
  Stein term uses the forward basis enlarged through the current time.
- Both learned-history sums run over physical times \(1,\ldots,t-1\),
  with the required residual factor, sign, and same-population Gram.
- Time-one forward fields are cached using the exact zero-initial-backward
  identity. Time-zero reverse fields and factors are explicitly zero.
- Producer QR and source factors use the same supplied positive metric.
  There is no analytic initial-covariance splice. Two projection passes,
  orthogonality and reconstruction checks, and a positive-innovation gate
  prevent silent numerical rank deletion.
- The lower physical Gram includes \(1,Z^{(1)},H^{(1)},B,\Delta^{(1)}\)
  at every completed time; the upper includes
  \(1,w,Z^{(2)},H^{(2)},\Delta^{(2)}\). All producer source factors and
  source/physical cross products are returned for those times. There is no
  hidden geometry time cutoff. A prediction whose backward construction
  failed remains explicitly marked incomplete and is excluded from completed
  physical history.
- The optional newest-block formulas for prediction and reverse Stein
  moments are algebraically correct with frozen preceding coefficients.
  They are disabled by default, are reported separately, and leave producer
  Grams on the original positive rule. Their contribution to accuracy still
  requires the planned independent numerical comparisons.

The output called `source_grams` is the producer Gram. If \(R\) is the
returned source factor, it agrees with \(RR^\top\) up to the QR arithmetic
error. This is the covariance of the intended source law when its independent
coordinates are truly standard Gaussian. It need not equal the receiver
population's finite-rule source Gram:

\[
\widehat{\mathbb E}_{\rm receiver}[gg^\top]
=R\,\widehat{\mathbb E}_{\rm receiver}[\xi\xi^\top]R^\top.
\]

The two populations use different integration rules. Their covariance
discrepancy is quadrature error, and recording it is a useful additional
diagnostic; it must not be erased by relabeling the producer Gram as the
actually integrated source Gram.

One robustness issue was reported to the implementer: final `source_cross`
assembly was outside the numerical exception guard and did not call the
finiteness gate. Extreme finite inputs could therefore overflow this output
even after earlier physical Gram checks. The implementer repaired that issue
without changing the recurrence. The revised final assembly was inspected at
SHA-256
`c0e19188cb66589da2e4b0444b067419e5c20b192a66fd049ce67cbf5f3f2594`.
It now catches and records output failures, checks source cross products and
source covariance diagnostics for finiteness, and exposes both the factor
Gram and the receiver-rule Gram with their normalized discrepancies from
the producer Gram. No unresolved scoped correctness defect was identified in
this revision by static inspection. The implementer separately reports five
deterministic unit checks passing; those checks were not run by this auditor.

The scoped result is static agreement with the specified recurrence, not a
trajectory correctness certificate. Early full-geometry oracle comparisons,
resolution/scramble checks, source conditioning, and tail coverage remain
necessary. No validated horizon, fitting, or divergence conclusion is made.

## 6. Integration rules and runner inspection

Root explicitly assigned the complete `CIRCLE_STEIN_RULES.py` and
`CIRCLE_STEIN_RUN.py`. Both initial implementations were read completely;
they were still being edited concurrently, so this initial inspection is not
a source-freeze claim. The final inspected hashes will be listed with the
follow-up review below. No numerical rule check was executed by this auditor.

The standard-normal Gauss–Hermite normalization, chi-square radial law,
Gaussian-direction normalization, full single-block mixture density,
log-sum-exp evaluation, positive raw importance weights, and antithetic
reflection are correct by inspection. Reflection preserves the radial
proposal density. The root tensor rule is a genuine positive product with
its common innovation rule, so exact root moments and the producer metric
are coherent. Its cost allocation should be visible: at power 14, an upper
root order of eight spends 512 nodes on the root product and leaves only 32
distinct innovation nodes. This can make later innovation integration poor
despite the total node count being 16,384.

Three findings were reported:

1. **Runner coverage gate:** the inspected `compare` takes the minimum of
   actual and reference extents. Consequently, every available entry can pass
   even when a run failed before the required horizon. Preserve those prefix
   metrics, but require explicit expected coverage, no solver/output failure,
   and the relevant completed horizon before setting an overall acceptance
   flag. Empty predictions must produce an incomplete comparison rather than
   calling `max` on an empty array and losing the solver's result artifact.
2. **Optional two-block mixture:** the code uses empirical marginal component
   fractions in each block and multiplies their mixture densities. If the
   actual joint component allocation is not exactly the product of its
   marginals, this is not the corresponding deterministic-mixture density.
   Use the fixed probabilities defining the sampling cutpoints, or use the
   actual joint allocation for a deterministic-mixture estimator. The
   initial-block-only implementation does not have this joint-allocation
   issue. This issue is confined to the optional `extra_block` branch.
3. **Oracle provenance:** when oracle arrays are loaded from `geometry.npz`,
   hash that file as well as the JSON metadata. The metadata hash alone does
   not fix the array contents used for comparison.

The comparison's error denominator correctly uses the reference diagonal,
\(\sqrt{(1+G_{ii})(1+G_{jj})}\), rather than separately normalizing the
approximate and reference Grams.

## 7. Additional coherent initial-moment control

A cheap admissible candidate, proposed before any pilot by this auditor, is
to calibrate one set of positive cubature weights and then keep that same
metric throughout the solver. This is a separate cubature construction, not
an unbiased raw importance-sampling estimator.

At the existing nodes, let the columns of \(P\) contain normalized Gaussian
Hermite anchor polynomials, including the constant, and let \(b\) be their
known Gaussian expectations: one for the constant and zero otherwise.
For original positive weights \(\omega\), use a thin QR factorization

\[
\operatorname{diag}(\sqrt\omega)P=QR,
\qquad
\delta\omega
=\operatorname{diag}(\sqrt\omega)Q
  R^{-\top}(b-P^\top\omega).
\]

Then \(P^\top(\omega+\delta\omega)=b\), provided the anchor columns
are independent and the solve is accurate. Accept this rule only if every
updated weight is strictly positive, finite, and the moment residual passes
its gate. Otherwise reject the calibration; clipping negative weights or
silently damping the correction would invalidate the exact-anchor claim.

Initial lower-root anchors through total degree four require 15 columns;
upper-root anchors through total degree six require 84 columns. These control
the initial feature and first upper-backward producer Grams without spending
an entire tensor factor on every root node. Including all degree-at-most-two
Hermite anchors of the full coordinate vector also makes the receiver-rule
coordinate Gram the identity, and hence makes the factor and receiver source
Grams agree under this fixed calibrated rule. At an early four-step horizon,
the combined anchor sets remain modest. Their cost grows with horizon and
must not be hidden inside the original fixed-rule complexity claim.

This derivation establishes the calibration's algebra and coherence if its
positivity gate passes. Its practical usefulness, positivity, and any longer
validated horizon remain untested by this auditor. Even perfect matching of
these anchors supplies no bound on omitted high-degree response tails.

## 8. Calibration helper and coordinate standardization

Root explicitly assigned `CIRCLE_STEIN_CALIBRATE.py`, read completely at
SHA-256 `adbdc638ebf4c3160d041c4a12d750953056afa73bdacd95fd8dfb268a46745d`.
Its normalized-Hermite recurrence, total-degree anchor list, weighted QR,
transposed triangular solve, positivity/rank gates, and separately reevaluated
final moments implement Section 7 correctly by inspection. It preserves
nodes, rejects rather than clips nonpositive corrected weights, and labels
the result as deterministic calibrated cubature. It neither reads source
covariances nor consults a trajectory oracle. No blocking defect was found.
Its embedded self-tests were read but not executed by this auditor.

The subsequent `standardize_rest` rule was also read completely. For its
equal-weight innovation-node matrix \(V\), it subtracts the column means,
forms \(C=V^\top V/N=LL^\top\), and replaces \(V\) by
\(VL^{-\top}\). Consequently its new empirical mean is zero and its
empirical covariance is the identity. It retains the true product with the
Gauss–Hermite root rule and leaves the positive product weights intact.
The covariance residual is checked, and insufficient node dimension or a
Cholesky failure rejects the construction.

This transformation is a calibrated deterministic quadrature rule. Its
transformed finite rows must not be described as exact independent Gaussian
draws. It does not project nonlinear responses, discard producer innovations,
or insert a covariance ridge. All subsequent producer QR and source factors
still use its one fixed positive metric. Moment matching alone supplies no
accuracy guarantee for higher-degree integrands.

## 9. Independent saved-run reproduction checker

Root separately authorized this auditor to implement
`CIRCLE_STEIN_REPRO.py`; no solver code was authored by this auditor.
Its comparison logic was initially frozen at SHA-256
`3f564a7e16c3ccdc4e87f44794e96b2473e674cdc947964109c28b2b6153c2ef`.
Root subsequently added the archive-compatible loader and its provenance
hashes; the final inspected hash is listed below.
It reads two saved runs, checks identical model parameters, and compares all
requested historical predictions, both complete physical Grams, both named
source Grams, and both named-source/physical-response cross matrices. It
requires full canonical label order and complete matrix shapes; different
requested horizons are allowed, but missing requested coverage cannot pass.
Basis-coordinate cross matrices are not compared because those coordinates
can change with the numerical QR basis.

Every matrix error uses the larger of the two reference-diagonal normalized
errors. Prediction errors must meet both absolute and relative \(10^{-4}\)
tolerances, with relative denominator \(\max(10^{-12},|f|)\) in each
direction. It reports new-time and cumulative-prefix maxima separately and
requires no input numerical failure for its overall pass. An optional
step-four comparison uses the saved oracle's decimal prediction fields,
checks its model and completion, and remains separate from full-geometry
reproduction.

Fourteen synthetic regression checks passed, covering missing/truncated
coverage, label order, cross-geometry differences, diagonal scaling, nonfinite
entries, model mismatch, numerical-failure flags, unequal requested horizons,
and decimal-oracle comparisons. A self-comparison of one saved complete run
also passed its real-format schema/coverage check. These are checker tests,
not population trajectories; this auditor has executed zero trajectories.
The two explicitly assigned earlier step-four oracle JSON files were read
completely for the decimal-field interface; no linked source or other prior
study artifact was read.

## 10. Timing scope

Root reported that the original runner records CPU time and peak RSS before
serializing its final inline JSON arrays. Those numbers therefore cover setup
and core evaluation, not the complete output pipeline. The reported 100-step
run is explicitly a performance-only calculation and is not accuracy evidence.
Its large output motivates a separate array archive and timing after
serialization. Final benchmark claims must use the revised complete-pipeline
measurement or explicitly retain the earlier narrower timing scope.

## 11. Closing implementation review

The repaired shell rule uses the fixed uniform component probabilities that
define its sampling cutpoints. Its independent block densities therefore
multiply consistently, while realized component counts remain diagnostics.
This resolves the optional multiblock mixture issue in Section 6.

The final runner separately reports checked-entry accuracy, required reference
coverage, requested-run completion, and numerical failure flags. Empty or
truncated comparisons cannot obtain its overall reference-validation pass.
The comparison includes both named-source/physical-response cross blocks,
and the reference's JSON and array archive are both hashed. A reference pass
still concerns only the explicitly reported reference horizons; the runner
does not convert that flag into longer-horizon accuracy.

The complete `CIRCLE_STEIN_IO.py` was read. It stores NumPy arrays directly in
an uncompressed NPZ archive, records its content hash and every array's shape
and dtype, rejects object arrays and reserved-marker ambiguity, and refuses
to overwrite existing results. Loading checks the archive hash, dimensions,
dtypes, byte counts, array catalog, and all references with
`allow_pickle=False`. Legacy inline JSON remains readable. Failed or partial
serialization is not silently reused as a successful archive. Its eight
tiny temporary-file regression checks passed when run by this auditor.

The runner now writes `cost.json` after both the array archive and JSON
manifest have been serialized. That record includes the setup, solver,
validation, and result-serialization costs. It explicitly excludes interpreter
imports and the final tiny cost record. Manifest timing has its narrower
scope stated. This resolves the reporting issue for new benchmark runs;
it does not retroactively repair earlier inline-JSON timing measurements.

The final reproduction checker uses the verified backward-compatible loader
and records both input-manifest hashes and archive hashes. Its 14 synthetic
regressions passed again after the loader change. No scientific trajectory
was executed by this auditor.

The complete assessment helper was also read. It retains explicit failure
records and metadata/events-only incomplete runs, verifies model and step-size
agreement before using a case oracle, hashes its comparison-helper sources and
the full early reference artifacts, and prefers post-serialization cost
records when available. Performance-only runs are excluded from its accuracy
comparisons. Its fourth-prediction oracle checks and full-history reproduction
checks remain separate. Earlier aggregate CPU totals are explicitly qualified
because old inline-JSON records exclude serialization.

Final inspected source hashes:

| File | SHA-256 |
|---|---|
| `CIRCLE_STEIN_CORE.py` | `c0e19188cb66589da2e4b0444b067419e5c20b192a66fd049ce67cbf5f3f2594` |
| `CIRCLE_STEIN_RULES.py` | `17fd63fa470bcd615828c10266e055cc6d5295d9da7d9509b6516c3bd7d9e045` |
| `CIRCLE_STEIN_CALIBRATE.py` | `adbdc638ebf4c3160d041c4a12d750953056afa73bdacd95fd8dfb268a46745d` |
| `CIRCLE_STEIN_IO.py` | `24c5130a26f95770ccd527f17172b8e0124044bf38bff5899fc5e51a4b158e25` |
| `CIRCLE_STEIN_RUN.py` | `703eedef98276b9b7f0e5d1b67c5f0c9a887978d68192e766e7dd00f915c6be1` |
| `CIRCLE_STEIN_REPRO.py` | `cbb403375089e6239c037cc1a5e4b3914991e72cc404fd9321d79b996c5d3f5f` |
| `CIRCLE_STEIN_ASSESS.py` | `596a671ea1df21eb23c3cc4bfe440e02db152e2b81315ffeadc92bbfb0d974df` |

The closing verdict is agreement of the inspected implementation with its
specified algebra and explicit numerical gates, subject to the documented
finite integration errors. This is not an independent promotion review, an
interval certificate, a proof that tails were covered, or a general
50–100-step accuracy result. The scientific horizon must be taken from the
actual complete-geometry oracle and reproduction records. A fast finite
100-step performance run does not establish that horizon, fitting, or
divergence.
