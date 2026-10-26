# Bounded independent implementation audit

Date: 2026-10-18. Verdict: **PASS for the inspected importance-integration and
causal-rebuild implementation, with the operational qualifications below.**
This is an implementation review, not an accuracy certificate, a review of an
experimental result, or a proof of a population trajectory or hitting time.
No blocking estimator defect was found in the assigned frozen inputs.

## Scope and source identity

I read the complete five assigned files and the required canonical-notation
skill and neural-network reference. I did not read other studies, study
history, prior verdicts, experimental outputs, or the mathematical internals
of the imported replay and tail/point certifiers. The population-law source
named in the core's docstring was outside the assignment. Accordingly, the
review establishes consistency with the inspected recurrence and the stated
plan; it does not independently derive that recurrence from a network limit
or establish the validity of the imported certificate theorems.

Frozen SHA-256 identities:

| File | SHA-256 |
| --- | --- |
| `CIRCLE_STEIN_CAUSAL_IMPORTANCE.py` | `713ed9f9ffe21e33505c1c775e062b6370d8be6db7741b36e5dfa2d9aa420c6a` |
| `CIRCLE_STEIN_CORE.py` | `73bc524a4ce6ab4080d7ccc4872a80c769a293b42a5b3c9cd3c1594935dba3aa` |
| `CIRCLE_STEIN_IO.py` | `24c5130a26f95770ccd527f17172b8e0124044bf38bff5899fc5e51a4b158e25` |
| `CIRCLE_STEIN_SCREEN.py` | `06a66022f6566509a38cc25d8332a597aec7897954ef32e9ab1727309e305ddf` |
| `HARD_TAIL_PLAN.md` | `584b0386367e5e56394bade9ecc8e914dfa5401b7709aea69eb1dc51efb1ee5c` |

## Sampling, densities, and weights

For a rule with \(N\) integration records in dimension \(d\), write
\(\varphi_d\) for the standard Gaussian density and
\(\varphi_a(\cdot;\mu,\Sigma)\) for the Gaussian density with mean \(\mu\)
and covariance \(\Sigma\). The variance proposal with \(a\) active coordinates is

\[
q(x)=\sum_j p_j\,
\varphi_a(x_{1:a};0,v_j I_a)\,
\varphi_{d-a}(x_{a+1:d}),
\qquad
\omega_i=\frac{\varphi_d(x_i)}{Nq(x_i)}.
\]

Here \(p_j>0\) sum to one and \(v_j>0\). The default uses
\((v_j)=(1,4,16)\), \((p_j)=(.6,.3,.1)\), with \(a=2\) for lower
coordinates and \(a=3\) for upper coordinates. The root proposal replaces
the lower active-coordinate mixture by the supplied two-dimensional normal
modes plus the recorded central and defensive components.

`sample_rule` and `log_density` implement the same component masses,
Gaussian transforms, determinants, and complete mixture denominator. The
component label is never substituted for the full denominator. Inactive
coordinates retain their standard-normal construction. Raw weights include
the required factor \(1/N\); they are not normalized to unit sum, clipped,
or multiplied by an empirical acceptance fraction. Zero or nonfinite weights
invalidate the complete rule. The large-root underflow self-test is consistent
with this explicit rejection policy.

Scrambled Sobol sampling uses an additional categorical coordinate. The
manifest correctly identifies it as randomized quadrature without iid
standard errors. For fixed integrands, the usual importance identity applies;
it does not imply an unbiased recursively estimated trajectory, nor do
observed weight counts or energy concentration bound unsampled tails.

## Causal evolution and Gaussian averaging

The wrapper supplies fresh nodes and raw weights to `core.solve`; it passes
no prior predictions, coefficient history, or saved response arrays. Root
proposal input supplies only proposal parameters. Inside the core, physical
histories, producer QR bases, all historical activation/backward pairings,
Stein coefficients, residuals, and responses are rebuilt in causal order.
The exact time-one activation alias follows the zero initial readout and
simultaneous Euler update. It is checked by array equality. Positive unresolved
QR residuals raise a numerical failure rather than being discarded.

The physical step remains fixed. For examples \(a=1,2,3\), let \(f_a\) be
the prediction and \(y_a\) the prescribed label. The inspected code uses
\(\tau=2h/3\), activation \(\phi(z)=z^2/\sqrt3\), residual
\(r_a=f_a-y_a\), and loss \(\frac13\sum_a r_a^2\). Record count controls
quadrature storage, not network width.

The newest-block option is mathematically valid at the conditional-integrand
level. To state exactly what is averaged, retain the core's `w`, `Z2`, and
`factor_H` notation. Let \(\xi\) be the fresh standard Gaussian block, let
\(R\) be the corresponding new rows of `factor_H`, and let \(m\) be
`conditional_Z2`. With prior Gaussian coordinates and the already constructed
coefficients fixed, \(Z2_a=m_a+\sum_j\xi_jR_{ja}\), while `w` is independent
of the fresh block. Therefore

\[
\mathbb E_\xi\!\left[\frac{wZ2_a^2}{\sqrt3}\right]
=\frac{w}{\sqrt3}\left(m_a^2+\sum_jR_{ja}^2\right),
\qquad
\mathbb E_\xi[\xi_jD2_a]=\frac{2w}{\sqrt3}R_{ja},
\quad D2_a=\frac{2wZ2_a}{\sqrt3}.
\]

The core implements these formulas for predictions and the reverse Stein
cross, including conditional averaging of the old-coordinate cross. It
continues to evaluate pointwise fields and the other physical/source Grams
on the supplied positive rules. Thus this option preserves the target
Gaussian equations while changing their numerical approximation. It is not
an exact evaluation of the remaining integrals and does not certify their
geometry. Both the option and the unaveraged prediction are retained.

## Failures, persistence, and acceptance

Arithmetic overflow, nonfinite arrays, QR ambiguity, and incomplete backward
construction stay inconclusive. A prediction emitted before a failed backward
construction is retained but has `backward_completed=False` and is excluded
from `completed_steps`. The wrapper keeps
`scientific_evidence_validated=False` and
`accepted_population_trajectory=False`. A tail-screen rejection propagates to
the run status. Screen errors, skipped screening, and nonrejection never yield
a positive accuracy status. `UNVALIDATED_CAUSAL_REBUILD` must retain its literal
meaning even when the solver completes the requested horizon.

Source snapshots and hashes, full sampled rule archives, result arrays, and
progress records support inspection of completed outputs. The array loader
checks the archive identity, shape, dtype, reference catalog, and pickle-free
representation; exclusive creation protects existing artifacts. These are
integrity checks rather than scientific validation.

Operational qualifications requiring coordinator attention:

1. The CPU timer starts after imports, argument checking, and proposal setup
   (`run`, lines 294--299). The hard process limit is
   `floor(cpu_started + cpu_seconds)`, and recorded CPU precedes final JSON
   writes. Consequently the reported CPU is not complete process-lifetime
   accounting. Use outer process accounting for a literal 60-second process
   cap and the aggregate 20-minute budget. Aggregate trajectory count and
   concurrency limits are also coordinator responsibilities.
2. Resource setup, source copying, and initial configuration writing precede
   the main exception handler; final metadata writing follows it. A hard kill,
   setup failure, or exhausted-memory failure can leave only partial artifacts.
   Missing final output must remain an inconclusive run and must be retained
   in the aggregate accounting.
3. The wrapper does not implement the plan's complete acceptance procedure:
   early-reference comparison, all required normalized geometry comparisons,
   independent-scramble/larger-resolution agreement, and through-hit screening
   must be performed separately. Its convenience field
   `first_completed_loss_below_0.1` is unrelated to the requested 0.2 and 0.5
   thresholds. Those first-hitting claims must be reconstructed from completed
   records and their applicable validation prefixes.
4. A numerical gate at a later step does not retroactively prove that earlier
   steps were inaccurate or accurate. Likewise, a frozen-function screening
   contradiction and a population-law fitting claim are different statements.
   Retain the step of each failure/contradiction and apply the plan's prefix
   rules explicitly. The point-screen horizon is bounded independently of the
   requested trajectory horizon.

These qualifications do not identify a proposal-density or conditional-moment
error, but prevent this audit from being used as a completed experiment or a
positive trajectory certificate.

## Independent deterministic checks

All checks below passed in one short process; no research trajectory or
external reference was evaluated. The point/tail certifier modules were
replaced by explicit in-memory stubs, so their implementations were not
silently added to the audit scope.

- Independently reconstructed iid and scrambled-Sobol mixture labels and
  transformed nodes for dimension 8, 64 records, seed 771923, both the default
  variance proposal and an asymmetric two-mode root proposal. Verified the
  unchanged inactive coordinates. Compared every raw weight with a separate
  sum of SciPy multivariate-normal densities: maximum relative discrepancy
  \(5.1071\times10^{-15}\). Verified that the non-unit realized weight sums
  were retained.
- Used a three-node product Gauss--Hermite rule in two fresh coordinates to
  integrate the quadratic prediction and both old/new reverse Stein crosses.
  The independent integrals matched the displayed conditional formulas with
  relative tolerance \(3\times10^{-14}\), absolute tolerance
  \(3\times10^{-15}\).
- Injected a numerical failure immediately after the time-one prediction in
  a 64-record, one-update deterministic check. The result retained that
  prediction, reported only time zero complete, and marked the last record
  numerically incomplete and unvalidated.
- Exercised the screen wrapper with synthetic nonrejection, contradiction,
  and arithmetic-error results. The respective outcomes were
  `NOT_CERTIFIED`, `REJECTED_FROZEN_GEOMETRY`, and `NOT_CERTIFIED` with both
  component checks `INCONCLUSIVE`; validation remained false throughout.

The inspection and checks support using this frozen implementation for the
precommitted bounded experiment. Any experimental accuracy or hitting claim
still depends on that experiment's independently reported evidence and gates.

## Final analysis audit: explicit scope extension

The supervisor subsequently authorized `HARD_TAIL_ANALYZE.py`, the complete
`HARD_TAIL_REFERENCES.json`, the generated
`hard_tail_20261018_summary.json`, and its twenty referenced manifests and
available result archives. This section reports a separate audit of those
outputs. The initial implementation verdict above predates this extension.
No new research run was performed, and the source references named inside the
reference-extraction JSON were not followed outside the expanded input set.

Additional source identities:

| File | SHA-256 |
| --- | --- |
| `HARD_TAIL_ANALYZE.py` | `68068de196dc70d0e1baaebdd527d83d1b28c1ec0b1836979c91e94fff196648` |
| `HARD_TAIL_REFERENCES.json` | `6152dfb1e719c037af52369eb1fcf7ec8fbad115fb7b6ada8e7de77520ffe1f3` |
| `hard_tail_20261018_summary.json` | `16daede652cb0821d359fc479c622f606a2de8e60dfeb6817ac458b525ef80d1` |

Verdict: **the summary's diagnostics and its no-accepted-hit conclusion are
reproduced. No credible hitting of loss 0.5 or 0.2 was established.** This is
an inconclusive numerical investigation of fitting, not evidence that the
population law cannot reach either threshold.

I independently parsed every listed manifest, checked its recorded summary
hash, loaded all eighteen available result archives through the verified
array loader, and checked the result-manifest hashes. I recomputed every
completed-record loss directly from its prediction and labels; these agreed
exactly with the stored losses. I also recomputed the twelve reference losses,
all eighteen early-prediction comparisons, all reported minima, both raw
first-hit fields, the pilot-selection rule and its tie-break, the prescribed
seeds/counts/horizons, and every refinement-comparison prefix. The analysis
module's `summarize` and `compare` functions were not used for these checks.

For geometry comparisons I selected rows and columns through the requested
time using their stored field labels, independently checking the analyzer's
fixed block slicing. For two Gram estimates \(G\) and \(\widetilde G\), the
implemented normalized entry discrepancy is

\[
\max_{i,j}\frac{|G_{ij}-\widetilde G_{ij}|}
{\sqrt{1+\max(G_{ii},\widetilde G_{ii})}
 \sqrt{1+\max(G_{jj},\widetilde G_{jj})}}.
\]

For source/response cross matrices, the two denominator factors use the
corresponding source and physical Gram diagonals. This independently
reproduced all saved physical, source, and source/response cross comparisons.

The twenty listed attempts comprise twelve broad-proposal pilots, six
broad-proposal refinements, and two root-proposal attempts. The latter fail
during lower-rule sampling with respectively 44 and 51 zero float64 weights;
they have no solver result and no completed Euler update. The eighteen solver
attempts fail at updates 6 through 9, leaving completed updates 5 through 8.
Ten runs are `REJECTED_FROZEN_GEOMETRY`, eight are
`NUMERICALLY_INCONCLUSIVE`, and the two sampling failures are
`INCONCLUSIVE_NUMERICAL_OR_BUDGET_FAILURE`.

No completed raw loss reaches 0.5, even before imposing an accuracy gate.
The smallest is 0.7487442016151156 in the near-case pilot at \(h=.025\),
update 7. All `accepted_hit` fields are false, all raw first-hit fields are
null, and all eighteen early-reference comparisons fail the combined
absolute/relative \(10^{-4}\) criterion. Accordingly, neither that raw
minimum nor any other low displayed value supplies accepted fitting evidence.

The selected pilots match the precommitted calibration rule: minimize the
completed-record loss strictly before the first detected arithmetic failure
or screening contradiction, breaking ties toward larger \(h\). This rule
does not screen out an already inaccurate early prefix. The summary retains
the necessary `calibration_only` label and does not call selection validation.

| Case | Selected \(h\) | Pilot calibration loss | Update |
| --- | ---: | ---: | ---: |
| worst | 0.0125 | 0.8140084469232299 | 7 |
| clustered | 0.1 | 0.8731454769370574 | 5 |
| near | 0.025 | 0.7487442016151156 | 7 |

The refinement minima below distinguish the unrestricted completed-record
minimum from the minimum strictly before a detected failure/contradiction.
Neither column is validated population loss.

| Case | Records per population | Raw minimum | Before detected failure/contradiction | Update of latter |
| --- | ---: | ---: | ---: | ---: |
| worst | 131072 | 0.9729497638544666 | 0.9729497638544666 | 7 |
| worst | 262144 | 0.9729445478033393 | 0.9729445478033393 | 7 |
| clustered | 131072 | 0.8470409753670980 | 0.8733286447373921 | 5 |
| clustered | 262144 | 0.8458653825507079 | 0.8732863655427856 | 5 |
| near | 131072 | 0.9173337705943649 | 0.9279435785021096 | 7 |
| near | 262144 | 0.9279723521403501 | 0.9279723521403501 | 7 |

The worst and near pilot reductions do not reproduce at the prescribed larger
resolutions. Even the close refinement minima cannot establish accuracy: all
six refinement runs fail the early-reference relative tolerance. Their maximum
relative prediction errors through update 3 are respectively
\((5.202627598480958,4.575867447813368)\times10^{-4}\) for worst,
\((3.824498370264867,1.982844626516961)\times10^{-4}\) for clustered,
and \((8.472977017850676,3.348877672992164)\times10^{-4}\) for near.

Every common refinement prefix fails at least one full-geometry comparison.
Already at update zero, the maximum geometry discrepancies are
0.00024041435351275647 for worst, 0.00016867995005274977 for clustered,
and 0.0005585771158770631 for near, each above \(10^{-4}\). The common
completed prefixes extend only through updates 8, 6, and 8 respectively.
Neither refinement in any pair completes the requested twelve-update
horizon. The plan's branch to fifty updates is therefore inapplicable.

The sum of reported run CPU is 35.460370751 seconds, and the largest reported
peak RSS is 1311328 KiB. These match direct aggregation of the twenty
manifests. The earlier accounting qualification remains: reported CPU excludes
imports/setup before the timer and final JSON writes, so it must not be
presented as complete process-lifetime cost. The audit did not independently
establish the schedule's maximum concurrency or rederive the certificate
witnesses; it checked the saved screen statuses and their correct use.
