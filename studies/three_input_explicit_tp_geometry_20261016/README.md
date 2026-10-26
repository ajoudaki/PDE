# Explicit finite-step response geometry

This study starts 2026-10-16 for the user's revised, bounded task: compute
the exact population tensor-program geometry through Euler steps 0, 1, 2,
and an explicit closed finite-history induction. No fitting, loss-decay,
Lyapunov, or infinite-time claim is a target.

The model has three unit inputs, arbitrary fixed labels, two hidden layers
with phi(z)=z^2/sqrt(3), independent canonical Gaussian A and W, zero
stored initial readout, full mean-square loss, and simultaneous Euler
mobilities (n,1,n). Each separately fixed finite program is taken to width
infinity. Geometry includes the polynomial source descriptions and source
covariances needed to evaluate all historical same-population pairings;
pairwise response Grams alone are not assumed closed.

Permitted scientific inputs: the current user assignment and the maintained
docs/ and code/. Other studies are not inputs. Root read the research
workflow Part 1, docs/index.qmd, docs/notation.qmd, the rigorous-math skill,
and canonical-notation skill with its neural reference. The source law and
proof are in docs/02-gaussian-reuse.qmd. No stochastic experiments or Git
mutation are planned. Root owns RESULT.md and README.md; scoped independent
derivations and audits have separate flat files assigned explicitly.

Status: requested finite-step geometry task completed and internally checked.
RESULT.md gives all step-0/1/2 forward and backward response polynomials,
the complete Gaussian source covariances, a single explicit formula for
every historical Gram entry, rank-one update geometry, and a closed
coefficient-level induction for each finite subsequent step. Coefficients
use only finite sums, products, derivatives of displayed polynomials and
explicit Wick pairings in the step, input Gram and labels. No unknown
expectations, inverses, or implicit distributional equations remain.

The root independently derived RESULT.md. A prompt-only independent route
derived STEP_TWO.md, including distinct source arguments for the repeated
initial forward call; a second scoped route independently derived
INDUCTION.md from the maintained source law. The root read both completely
and checked agreement of their formulas, including the exact step-two
transpose coefficients.

AUDIT.md records a fresh isolated audit of the complete RESULT.md at hash
088fb38c7bb9d3534274b774a1be5614671fb156cae9c0d79332ce02d8c5829b.
All algebra, covariance extensions, degree claims, historical Gram coverage,
duplicate-call handling and induction indices passed. The sole subsequent
scope clarification states that raw cross-layer coordinate identification
is fixed independently of the observed network, as proved in the audit.
No algebraic formula changed. The audit's additional exact symbolic checks
verified the old/new-source derivatives and duplicate-call chain rule over
Q(sqrt(3)); no stochastic experiment was involved.

Frozen independent route hashes:

- STEP_TWO.md: 07820528504b6ce1d0eda4dcb4cc4bf0317b283f238a6b760eb7eeb7ba52d58d.
- INDUCTION.md: f058bf211ef385aa287a55dfabdb3707abbbe48290c9bdb6f1a343ba365f493c.

Maintained dependency docs/02-gaussian-reuse.qmd has hash
a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708.
No shared-book, integrated-compression-document, or Git-index edit was made.
These are internally checked study results, not promotion-reviewed material.
