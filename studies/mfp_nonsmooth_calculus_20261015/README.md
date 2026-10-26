# Nonsmooth extensions of the MFP calculus

Started 2026-10-15 in response to the request to explore and rigorously upgrade
MFP for activations with jumps or derivative discontinuities. This is a new
research direction, separate from the earlier literature-positioning study.

## Contract and source boundary

Preserve the maintained Gaussian dense MLP, arbitrary fixed correlated data,
fixed hidden depth and derivative order, actual transpose reuse, and mean-field
block mobilities. The classical route permits a bounded deterministic convergent
readout scale, including both order-one and the canonical small-readout laws.
No whitening, fresh-copy transpose,
frozen-gradient replacement or positive-time conclusion is implicit.

Classical finite-network jets, distributional derivatives, and derivatives of
population expectations are distinct target types. The task is to prove useful
extensions, identify the accepted language and recursive calculation, and retain
counterexamples wherever a blanket extension is false. A smooth approximation
limit must specify its order relative to width and differentiation.

Scientific inputs: this study's artifacts, current established docs/ and code/,
and primary external sources downloaded for this study. Other studies' artifacts,
audits and generated files are not inputs. The root conversation motivated the
question; independently assigned routes receive fresh scoped contexts. The
maintained reference is docs/02-gaussian-reuse.qmd, with docs/notation.qmd.
Initial HEAD: 99f81da53ffd64ad8d27ce89a45e3232b4eceb90. Existing unrelated working
tree changes and the empty observed index are preserved.

## Routes and ownership

- Root: theorem synthesis, population Gaussian DAG closure, study record.
- Classical route: finite initialization jets for piecewise activations, explicit
  scope and width identification.
- Gaussian route: population Gaussian moment jets, singular support and boundary
  terms, with a constructive calculation and complete proofs.
- Fresh isolated reviewers: complete frozen candidates after author checks.

Theory and a small study-owned symbolic verification prototype are authorized.
No training campaign is planned. Deterministic analytic/algebraic checks support
the proof; numerical agreement cannot certify a missing theorem. No maintained
book/code edits or promotion are included before a concrete reviewed candidate.

## Deterministic verification contract

The study prototype computes exact rational polynomial coefficients of a
Gaussian density ratio. Before running it, the checks are fixed as follows:
normalization, moving first/second moments, a two-dimensional fourth moment
against the independent Gaussian pairing formula, shifted ReLU and step moments
through order six, and changing-variance ReLU-square moments. A singular base
covariance must be rejected unless support has first been reduced. These checks
verify the constructive recurrence only; they do not establish the width limit,
the classical derivative compiler, or interchange of population derivatives.

Fresh primary source: Tensor Programs III v3,
https://arxiv.org/pdf/2009.10685v3, downloaded 2026-10-15 into the study's
generated `sources/` folder. PDF SHA256:
`6b0d6504c12373e6837de0aff5ab77bb18675a225fcda10d59b56540ec74b5da`.

## Current result and claim status

Start with [the consolidated extension](master_extension.md). The research now
has complete proofs and independent internal reviews for two substantive
extensions, with a separate broader almost-sure corollary. **Internally checked;
not promoted.** Original maintained smooth MFP guarantees remain unchanged.

| Claim | Mathematical status | Exact scope and evidence |
| --- | --- | --- |
| C1: classical initial physical jets and their expectation limits | Proved under stated hypotheses; internally checked | Every fixed order, depth and batch size; arbitrary realizable correlated data and labels; piecewise-affine activations off closed countable breakpoint sets, linear value growth and bounded slopes; declared normalized-pairing/gradient-contraction outputs. Actual matrix reuse, dead layers, and singular Grams retained. All finite scalar Lp limits. [Complete proof and ReLU example](classical_route.md), [isolated review](review_classical.md). |
| C2: population Gaussian graph jets | Proved under stated hypotheses; internally checked | Fixed measurable polynomial-growth atoms, supplied smooth coefficient/mean/covariance maps, positive definite laws or a fixed affine support. Explicit finite mixed-order density recursion. [Complete proof](population_route.md), [isolated review](review_population.md). |
| C3: broader piecewise-analytic initialization jets | Proved at the almost-sure level; internally checked | Closed countable breakpoints, polynomial-growth branch derivatives at every order, polynomial-growth assigned breakpoint values. Existence and deterministic almost-sure Gaussian limits; no general expectation convergence claim. [Corollary](classical_route.md). |
| C4: unrestricted insertion and multiplication of Dirac activation derivatives | Falsified as a universal extension | Squared mollified delta expectations diverge. Classical finite jets can disagree with population derivatives even for ReLU. [Contained counterexamples](obstructions_and_reuse.md). |
| C5: full old nonsmooth primitive language, fixed discrete updates, and strong inverse-free activation-moment normal form | Open here | The initial-jet scalar expansion does not cover scalar-dependent gate evaluations after updates. The nonsmooth evaluator uses finite Gram solves. Broader expectation conclusions require additional moment proofs. |

The key positive mechanism for C1 is exact local branch differentiation,
algebraic elimination of scalar feedback before applying the parameterless TP
theorem, and a separate uniform-moment proof using bounded gates and RMS/operator
norms. C2 differentiates entire Gaussian densities and never multiplies
distributions. These are distinct target derivatives, not interchangeable
implementations of one derivative.

No positive-time full-network limit or Taylor-series reconstruction is claimed.
The population kernel-training example in the population note is explicitly a
different, fully defined model, not an identification with full-network training.

## Proof checks and provenance

- Root read the complete relevant maintained finite-program, differentiation,
  moment and initialization-normal-form sections, inspected both complete route
  drafts, reconstructed the normalization and boundary checks, and synthesized
  the final statement.
- The classical author read the exact TP statements; a separate foundation
  agent inspected the full Appendix L proof and its dependencies. The fresh
  isolated classical reviewer independently repeated that inspection and the
  new compiler, moments, singular-response and worked-example arguments.
  [Foundation audit](tp_foundation.md) and [classical report](review_classical.md)
  record a harmless exponent correction in the primary proof and explain why
  its summability conclusion survives. TP III Theorem 2.10 and Remark 2.12 are
  the needed foundation; E.15 is not being invoked for discontinuous gates.
- A fresh isolated population reviewer read the complete frozen population
  proof, obstruction note and prototype, reconstructed the analytic arguments,
  and ran two additional exact algebra oracles. The report records its input
  hashes, scope, findings and final revision checks. Common approximation
  envelopes, polynomial growth for distributional pairing, and intrinsic
  mollification on a singular support were clarified in response.
- The classical review prompted explicit width-independent scalar expressions,
  positive-order represented-matrix contraction scope, and same-layer tuple
  laws. Its final synthesis review also checked deterministic readout scaling
  and the analytic corollary's assigned breakpoint values.
- The population review covers the final population source and its synthesis
  at master hash `07b277d43b22231921b89b954edfbce794e6b91ce4d82b432f157cad5c7cfe98`.
  The final master adds only two classical hypothesis phrases: deterministic
  readout scale and growth of assigned breakpoint values. Root reversed exactly
  those edits and reproduced the reviewed hash, verifying that the population
  portions are unchanged. The classical reviewer checked the final master.
  This carry-forward check is retained under generated `verification/`.

Final proof versions:

| Artifact | SHA256 |
| --- | --- |
| master_extension.md | `3d731a30247a4972abb3fed73d230ec1a7e1750831234e21aae0a95b2a068fac` |
| classical_route.md | `7cebf00adf5e9d188fe024f79d0699878120f26f21cbf3a3cfa62e2479301251` |
| population_route.md | `f8d4d1e12a77156eb67927f1c9edf33e05ee035b10932df2da69d272b85abbcd` |
| obstructions_and_reuse.md | `753bc062036f84d0ef1f96d8cd672d2c026e973aeacb78aeedeaa5d7bc3d5a38` |

These are mathematical research reviews, not Lean verification or promotion
certification. Neither an isolated PASS nor the deterministic checks alone
establish a theorem beyond its recorded assumptions.

## Symbolic prototype and reproduction

[gaussian_density_jets.py](gaussian_density_jets.py) is a study-owned exact
rational implementation of the univariate-parameter density-ratio recurrence.
The integration variable may be multivariate. It returns polynomials multiplying
the original Gaussian integrand; it does not evaluate arbitrary activation
integrals, implement mixed parameter jets, or change the maintained MFP compiler.

From the repository root, with Python 3 (verified with 3.10):

```sh
python -B studies/mfp_nonsmooth_calculus_20261015/check_density_jets.py
python -B studies/mfp_nonsmooth_calculus_20261015/check_density_jets_independent.py
```

Both exited zero with **PASS**, using only the standard library and exact
fractions. The first checks moving means/covariances, Gaussian normalization,
first/second/fourth moments, shifted ReLU and step moments through order six,
changing-variance ReLU-square moments and invalid covariance rejection. The
independent checks compare an order-eight density coefficient with a determinant
binomial formula, and a mixed derivative recovered by polarization with direct
log-density differentiation. The independent script was retained from the
reviewer's scratch with only its import path adjusted; its relocated version
was rerun successfully. No training experiment or Monte Carlo inference was used.

Outputs and source PDF are under
`data/generated/mfp_nonsmooth_calculus_20261015/`, specifically `sources/`,
`verification/` and `review_population/`. Hand-written proof and reusable source
are retained in this flat study directory. The full supplied and independent
check outputs, final math-delimiter checks and scoped hash comparison are saved.

## Remaining boundaries and next work

The current task's scoped research extension is complete. The universal Dirac
substitution proposal is rejected by contained counterexamples, rather than
left as a claimed positive theorem. The highest-leverage open extensions are
uniform moments for the broader piecewise-analytic product language, nonsmooth
discrete updates with scalar-dependent gates, and a stronger inverse-free
normal form. They need new arguments, not just additional quadrature code.

No maintained book/compiler edits, promotion transaction, staging or commit
were performed. A future promotion would select a concrete canonical addition
and compiler API, complete the separate Part 2 gates, and obtain approval of
that reviewed addition. The existing study now supplies the proofs, examples,
review findings and prototype needed to prepare it.

## Continuation: general distributional derivative language (2026-10-15)

The user has reopened the scope above and explicitly requests a general
extension for activations whose derivatives have finitely many discontinuities,
including Dirac contributions, retaining MFP products and finite jets. This is
a continuation of this study's nonsmooth-calculus investigation. The earlier
scoped results and frozen reviews remain distinct from the new claims.

The new contract is to determine whether that full derivative algebra exists,
then prove the strongest concrete general extension supported by the analysis.
A positive universal conclusion is not assumed. The work has three bounded
routes: a self-contained algebraic and kernel obstruction; an independent
distributional Gaussian pairing theorem with explicit product admissibility;
and an independent audit of general piecewise-smooth classical jets. A fresh
isolated review will check the complete new proofs. No training experiments,
maintained API changes, promotion, or commit are part of this continuation.

New proof artifacts are distributional_master_boundary.md (lead author),
transverse_distribution_route.md (independent distribution route), and
general_classical_route.md (independent classical route). New generated scratch
is under the existing generated namespace in separate distribution_route/,
general_classical/, and distribution_review/ directories. The review artifact
will be review_distributional_upgrade.md. These are research drafts until their
final checks and exact claim statuses are recorded below.

### New results and supersession

The three complete notes have been reconstructed by the lead author and
checked by a fresh isolated reviewer. The [complete review](review_distributional_upgrade.md)
found no substantive mathematical defect in their stated claims, and records
all final input hashes and the exact source scope. These results are
internally checked research, not Lean verification or promotion. Their exact
new claims are:

| Claim | Result and scope |
| --- | --- |
| N1: unrestricted distributional MFP algebra | Disproved. Ordinary multiplication identities for the step function, Leibniz, associativity, and its nonzero weak derivative are incompatible. Mean-field gradient kernels also have divergent smoothing limits. A compactly supported truncated-power family places the first singularity at any prescribed derivative order. See [boundary proof](distributional_master_boundary.md). |
| N2: general Gaussian distributional evaluation | Proved under explicit hypotheses. Polynomial-growth locally integrable activation atoms; all finite weak derivative orders; jointly full-rank affine arguments on the actual Gaussian support; smooth polynomially controlled coefficients and parameters. Exact conditional Gaussian evaluation, finite parameter-derivative closure, and finite causal population graph closure. Sharper affine arrangement and controlled nonlinear diffeomorphism extensions are also proved. See [positive theorem](transverse_distribution_route.md). |
| N3: retaining the full classical finite-program limit theorem | Disproved without new admissibility assumptions. A ReLU scalar-feedback derivative is Bernoulli(1/2) at every width despite bounded moments and a.s. existence of the finite-width derivative. ReLU data derivatives can fail at zero input. General piecewise smooth branches can also fail to give a.s. finite-width parameter differentiability. See [classical audit](general_classical_route.md). |
| N4: broader local parameter germs | Proved for initialized finite MLPs with fixed data and piecewise analytic branches, or the stated weaker smooth-branch zero-set condition. This gives actual local parameter/flow jets but does not establish general expectation or all-Lp limits. See the classical audit. |

**Supersession of C5:** the unrestricted nonsmooth primitive language with
the original deterministic scalar-limit guarantee is now falsified, rather
than merely open. Restricted scalar-stable languages, particular update
schemes, moment theorems for the broader initialization subclass, and stronger
normal forms remain distinct unresolved questions. N1 and N3 do not invalidate
the earlier restricted C1--C3 results.

N2 is a population Gaussian pairing theorem. It is not a proof of width
identification for arbitrary distributional network derivatives. In particular,
a singular factor cannot be used as an ordinary vector in a covariance Gram,
and two separately evaluable singular factors need not have a product.
The original maintained MFP theorem and compiler have not been changed.

The continuation is complete at this scope: the unrestricted requested
extension is disproved, and the explicit population replacement has a complete
proof and fresh review. A general finite-width theorem for a newly restricted
distributional language is not claimed. No compiler implementation, promotion,
staging or commit was performed. The final checks verify the reviewed file
hashes, math delimiters, absence of control-character corruption, and artifact
links; no numerical experiment is used as mathematical evidence.
