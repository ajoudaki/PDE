# Unconditional Taylor compression for the superflat network

Started 2026-10-15 as a new theoretical study. The user requested a proof
that at least one compression construction applies to the nonlinear
architecture under discussion, and directed the task to compare Legendre
and Taylor in the current paper.

## Target and scientific scope

Retain the original superflat integral first activation and
z/(1+z²)^(1/4) second activation, two hidden layers, independent canonical
Gaussian matrices, exactly zero initial readout, and all-block physical-time
gradient flow with mobilities (n,1,n). The initial target used a fixed finite
orthonormal unit training list; the authorized continuation removes that
restriction as described below. Labels are arbitrary fixed real numbers. Compression
must be initialized from allowed initial data, autonomous, accurate through
the fitted limit, and have an explicit total retained-state count.

Permitted scientific inputs are this study, maintained docs/ and code/,
and current paper/ sources explicitly requested by the user. The relevant
paper files are main.tex, compact_selected.tex, compact_foundations.tex,
compact_fitting.tex, and compact_legendre.tex. No other study supplies a
research dependency. The supervisor had prior conversational exposure to
related investigations; the fitting result needed here was independently
rederived in a fresh prompt-only scoped assignment. An early broad paper
search returned historical review excerpts, which were not used as
scientific evidence or as substitutes for current proof bodies.

## Current result and correlated-data continuation

The user now requests the same result with polylogarithmic total retained
state. The active target is `N_n <= C (log(en))^K` for some fixed finite
exponent K, for the same fixed activations, linearly independent correlated
unit training inputs, arbitrary fixed labels, canonical dense Gaussian
initialization and all-block flow, any fixed finite declared observation
panel, and every prescribed fixed inverse-polynomial all-time error. All
fixed coefficients and moving coordinates count. The runtime remains
autonomous and initialized from permitted finite origin jets; trajectory
playback, a retained dense mixer, or real-number encodings do not qualify.
No polylogarithmic theorem is currently claimed.

The active theoretical routes have separate files and scopes: the carrier
agent owns POLYLOG_CARRIER_ROUTE.md (Gaussian moment continuation), the
regularity agent owns POLYLOG_REGULARITY_ROUTE.md (source approximation and
anisotropic/Gevrey regularity), and the structural agent owns
POLYLOG_STRUCTURE_ROUTE.md (gradient/observable stability and alternative
compression geometry). The root coordinates the proof contract and checks.
No experiment or training campaign is part of this continuation.

[POLYLOG_CONTINUATION.md](POLYLOG_CONTINUATION.md) records the current
continuation and its exact claim boundary. A positive diagonal quadrature
now gives an autonomous reduced network of constant retained exact-real
size that itself fits arbitrary fixed labels, including on dependent
nonparallel training sets, and matches the dense initial panel prediction
slopes. This is a **fitting-only** result: it does not give the required
all-time approximation to the realized dense trajectory. The reduced
optimizer is the explicitly specified weighted gradient flow; the dense
canonical model is unchanged.

The same continuation proves a global real derivative bound for the
superflat gate, a finite-order source approximation criterion, and stronger
localized response estimates. A second Gaussian-jet argument also validates
an actual initial complex-time source disk of radius `c (log(en))^(-H)`;
on half that initial interval, `O(log n)` origin coefficient vectors give
any fixed inverse-polynomial source accuracy. This is an initial source
result, not an all-time reduced-runtime approximation. The diagonal
fitting construction and this initial chart have separate complete
within-study checks in POLYLOG_STRUCTURE_CHECK.md and
POLYLOG_ORIGIN_CHART_CHECK.md; the original regularity lemmas are checked
in POLYLOG_REGULARITY_CHECK.md.

Three proof routes and a second pass on each
have not closed the all-time source regularity and evolved-kernel accuracy
requirements. The previously proved `o(n^2)` all-time storage bound below
therefore remains the headline approximation result; no polylogarithmic
all-time theorem or impossibility theorem is claimed.

The user subsequently requested removal of orthogonality for both fitting
and compression. This is a continuation of the same architecture-specific
investigation. The completed orthogonal theorem and its frozen proof files
below remain unchanged.

[CORRELATED_COMPRESSION_RESULT.md](CORRELATED_COMPRESSION_RESULT.md) gives
the new compression extension for every fixed linearly independent unit
training set, with arbitrary correlations and arbitrary fixed labels.
The canonical dense network is unchanged. The compiled raw selected model
is autonomous, fits, converges, and approximates the dense predictions with
any fixed inverse-polynomial error uniformly through infinite time on any
fixed declared finite panel. Counting fixed and moving exact-real state,
its sufficient storage bound is
`C n^2 exp(-c log(en)/loglog(e^e+n)) = o(n^2)`.

The new proof [CORRELATED_CONE_STABILITY.md](CORRELATED_CONE_STABILITY.md)
uses common intervals of bounded control variation and signed dual input
vectors to control the actual coupled variational flow. It does not assume
the missing carrier moment bound. A diagonal floor in the selected metric
preserves source isometry and gives the polynomial coordinate control
needed for the nonlinear comparison; see
[SPARSE_METRIC_LOWER_BOUND.md](SPARSE_METRIC_LOWER_BOUND.md).
Two complete scoped audits,
[A](CORRELATED_CONE_AUDIT_A.md) and [B](CORRELATED_CONE_AUDIT_B.md), pass
the corrected candidate. Audit A also checks the relative-error extension.
These are internal study checks, not promotion reviews.

[CORRELATED_RUN_COMPARISON.md](CORRELATED_RUN_COMPARISON.md) extends the
elementary initial-slope anti-concentration argument to correlated inputs.
Combined with the new compression theorem, it proves that compression error
divided by independent dense-run discrepancy tends to zero in probability
for nonzero labels, on the same fixed panel.

The full dependent-input compression extension is still unresolved. In
particular, a nonparallel triple spanning only a plane is not covered by
the new compression theorem. It is covered by the dense fitting theorem
below. This distinction is essential; no arbitrary-configuration compression
claim is made.

[CORRELATED_DYNAMICS.md](CORRELATED_DYNAMICS.md) now proves unconditional
canonical dense fitting for every fixed finite set of unit inputs with no
duplicate or antipodal pair, including linearly dependent inputs, and every
fixed label vector. Its [complete scoped audit](CORRELATED_DYNAMICS_AUDIT.md)
passes. The probability is 1-C exp(-cn), with exponential loss decay and
finite parameter travel. The activations, initialization and optimizer are
unchanged.

[CORRELATED_ROW_GEOMETRY.md](CORRELATED_ROW_GEOMETRY.md) additionally proves
a deterministic finite-direction confinement lemma. Combined with the dense
theorem and Gaussian initialization, it bounds all trained first-layer row
norms by O(sqrt(log n)), uniformly over time, with any prescribed polynomial
failure probability. Its [complete scoped check](CORRELATED_ROW_GEOMETRY_AUDIT.md)
passes.

The earlier conditional route remains useful for dependent data and for
sharper storage bounds.
[CORRELATED_TAYLOR_ROUTE.md](CORRELATED_TAYLOR_ROUTE.md) derives an exact
conditional direct-coordinate construction and identifies the remaining
quantitative backward-carrier bound. A normalized finite-p carrier bound
with any p>2 would suffice once combined with the new row confinement.
The proved normalized fourth-readout bound does not by itself supply it.
Its [complete scoped audit](CORRELATED_TAYLOR_AUDIT.md) passes the conditional
theorem; it is not an unconditional general-input compression claim.
[CORRELATED_RESULT.md](CORRELATED_RESULT.md) preserves that earlier
conditional synthesis with a link to the stronger independent-input result.

[CORRELATED_ALTERNATIVE.md](CORRELATED_ALTERNATIVE.md) records an independently
developed partial route and further derived reductions. Learned middle-matrix
columns have bounded coordinatewise backward contribution; top response
history envelopes have bounded normalized fourth moments; and independent
deleted-neuron Gaussian reference processes have controlled suprema. The
comparison of those independent references with the actual adaptive Gaussian
action remains unproved. Keeping exceptional neurons exactly also does not
by itself remove their amplification of neighboring approximation errors.
This note is not a dependency supplying the missing moment hypothesis.
The continuation notes CORRELATED_MOMENT_CONTINUATION.md,
CORRELATED_ANALYTIC_CONTINUATION.md, and CORRELATED_NEW_STABILITY.md record
further partial estimates and explicit limits of those routes.
[CORRELATED_SELF_RESPONSE.md](CORRELATED_SELF_RESPONSE.md) additionally
derives a uniform weighted-column self-response bound and an improved
control-variation bound for the actual canonical flow. These partial notes
do not close dependent-input compression and are not assumptions of the
completed cone-stability proof.

## Completed orthogonal result

[RESULT.md](RESULT.md) states the unconditional combined theorem.
Its proof components and [combined scope check](RESULT_AUDIT.md) pass;
the result is internally checked, not promoted.

Taylor extends to this pair and orthogonal training geometry, with
arbitrary fixed labels. The preferred construction uses an enlarged
collection of tangent source fields to prove that the raw selected model
itself fits. It does not require a terminal freeze, label interpolation,
output buffer, or switched optimizer. The dense canonical system remains
unchanged.

For a fixed problem, the total retained real-coordinate count is
O(n^(3/2) log² n) on the training panel, or O(n^(3/2) log⁵ n) on any fixed
larger declared panel. Every fixed inverse-polynomial accuracy is available
uniformly over all times, including the fitted limit. In particular the
compression error divided by the discrepancy between two independently
initialized dense runs tends to zero in probability.

The result is weaker than the paper's original O(log³ n) Taylor count.
Its constants can depend on every fixed problem parameter. It does not
prove whole-sphere approximation, general correlated training data, or
canonical gradient flow for the smaller selected model. These are exact-real
storage results with unrestricted disposable setup work; no numerical
efficiency or finite-bit guarantee is asserted.

The original first activation still violates the paper's uniform strip
derivative hypothesis. An exact change of training coordinates and a new
source/stability proof replace that hypothesis for this particular pair.
The original hypothesis has not been made true or silently imported.

## Proof chain and checks

- [SUPERFLAT_DYNAMICS.md](SUPERFLAT_DYNAMICS.md) proves canonical dense
  exponential fitting, a uniform full tangent gap, finite total parameter
  travel, operator bounds, normalized fourth-readout bounds, and coordinate
  estimates, with probability 1-C exp(-cn).
  [Its full audit](SUPERFLAT_DYNAMICS_AUDIT.md) passes.
- [TRANSFORMED_COORDINATES.md](TRANSFORMED_COORDINATES.md) gives the exact
  primitive-coordinate transformation, uniform analytic inverse, source
  disks, and stability mechanism.
- [TAYLOR_EXTENSION.md](TAYLOR_EXTENSION.md) proves the initialization-only
  Taylor source compiler, exact sparse geometry, paired action defects,
  finite-horizon selected comparison, and passive-panel extension.
  [Its full audit](TAYLOR_EXTENSION_AUDIT.md) passes.
- [RAW_TAYLOR_FITTING.md](RAW_TAYLOR_FITTING.md) adds tangent sources,
  derives the actual raw prediction kernel, and closes all-time raw fitting
  in a shrinking neighborhood of the terminal comparison reference.
  [Its full audit](RAW_TAYLOR_FITTING_AUDIT.md) passes the final frozen
  version, including the raw independent-run error-ratio consequence.
- [INDEPENDENT_RUN_COMPARISON.md](INDEPENDENT_RUN_COMPARISON.md) proves a
  polynomial lower bound for independent dense-run discrepancy and hence
  the relative-error guarantee.
  [Its full audit](INDEPENDENT_RUN_COMPARISON_AUDIT.md) passes.

The complete proofs and audit reports identify exact checked source hashes.
This README and those reports give the current check status; earlier
"pending review" text inside frozen proof files is retained to preserve
their audited hashes.
The root has additionally read the complete relevant arguments and checked
the combined implication. All results remain study-level research and are
not promoted established theory.

## Other retained routes and supersession

[TERMINAL_PREDICTOR.md](TERMINAL_PREDICTOR.md) gives a checked alternative
using a bounded clock and a small terminal linear correction. The
output-buffer variant remains in the frozen Taylor note. These are valid
fallbacks, superseded for the headline by the stronger raw-fitting result.

[LEGENDRE_EXTENSION.md](LEGENDRE_EXTENSION.md) is a conditional alternative.
Its stronger carrier hypothesis has not been established. It is not a
dependency of the completed Taylor route.

## Ownership and reproducibility

This is a theory-only study. There are no empirical claims or experimental
data. Verification consists of reading the complete proof dependencies and
audit reports. No simulation, numerical implementation, or reproduction
claim is made.

The root owns this README, RESULT.md, and TRANSFORMED_COORDINATES.md.
The fresh fitting agent owns SUPERFLAT_DYNAMICS.md and the Taylor/relative
audits. The Taylor agent owns the source/runtime extensions. The Legendre
agent owns its conditional extension, the dense-proof audit, and the
independent-run comparison. These are scoped within-study checks, not
isolated promotion reviews.

Initial HEAD: 99f81da53ffd64ad8d27ce89a45e3232b4eceb90.
The shared checkout contained unrelated changes, which were preserved.
No book, code, paper source, Git index, commit, or worktree was changed.
The original orthogonal proof task is complete. The authorized correlated-data
continuation has resolved dense fitting and first-layer confinement for
arbitrary fixed nonparallel inputs, and has derived unconditional Taylor
compression for linearly independent correlated inputs. Compression for
dependent nonparallel training sets and the original sharper storage bound
remain open. No negative compression result is claimed.
