# Taylor initialization from a short local rollout

## Contract

New theoretical investigation requested on 2026-10-16. Keep the current paper
and maintained book unchanged. Canonical target: the paper's finite Gaussian,
zero-readout, deep analytic feature-learning network, with its existing data,
gap, small-label, depth and probability qualifications. Retain the autonomous
Taylor model, declared input panel, complete-trajectory prediction accuracy
and cubic-logarithmic retained-state count. No relaxed observable or easier
architecture may silently replace these.

Seek an efficient compiler using initialization data and responses on a short
physical interval [0, kh], rather than a dense continuation through fitting.
Track number of samples/steps k, physical length kh, derivative order, dense
arithmetic, peak memory, and precision separately. Fixed k is the strongest
proposed version; a necessary growing order must be disclosed. Numerical
samples are not exact GF values, and shrinking h is not assumed to improve
high-order derivative accuracy monotonically.

Allowed inputs: current paper/ explicitly placed in scope, maintained docs/
and code/, public primary sources, and this study's own artifacts. Other
studies (including earlier work from this conversation) are not inputs.
No training experiments, paper edits, promotion or Git commit is requested.
Cheap deterministic algebraic/numerical checks of derived lemmas are allowed;
they are not empirical validation of a new compiler.

## Routes and ownership

- Coordinator: source reconciliation, final construction or gap, integrated
  proof, and audit management.
- Local analytic continuation: inspect the exact source/jet requirements and
  possible short-window reconstruction; write LOCAL_CONTINUATION.md.
- Finite-difference route: determine what k Euler observations actually
  identify, with discretization/roundoff accounting; write LOCAL_JETS.md.
- Alternative compiler: seek efficient source construction using only local
  dense information, without full dense rollout; write ALTERNATIVE_COMPILER.md.

### Continued stable-initialization search (user reauthorized)

The subsequent request explicitly continues this investigation until its
numerical-precision bottleneck is resolved. Polynomial setup work in width,
even n^3, is acceptable; n^{2+o(1)} is preferable. The retained Taylor bound
and model scope may not change. A pure initialization computation or a
vanishing physical-time dense prefix is required. A fixed fraction of dense
training, and an o(T) prefix whose duration diverges, do not silently qualify.
Target working precision is O(log n), or a modest fixed polylogarithm whose
exponent is explicitly given, not n^{o(1)} bits or an exact-rank oracle.

Active complementary assignments, fresh scoped contexts:

- explicit_clock: explicit disk-to-source-domain map, degree and coefficient
  conditioning; owns CLOCK_CONSTRUCTION.md.
- rounded_clock_jets: direct transformed-ODE jets, analytic backward error,
  activation approximation, and finite-precision work; owns ROUNDING_CLOCK_JETS.md.
- stable_selected_assembly: perturbation-safe source bases, coordinate metric
  selection and initial array assembly; owns STABLE_ASSEMBLY.md.
- coordinator: source verification, independent derivations, integration and
  later fresh audits. No positive result is presumed. Paper/book remain untouched.

The bounded exact-real investigation is not reopened without a new mechanism:
this round instead avoids physical-time recentering by differentiating directly
in a global analytic clock, and separately removes exact-rank dependencies.

Generated scratch belongs in data/generated/taylor_local_rollout_initialization_20261016/.
Routes start separately and do not read each other's drafts. No affirmative
claim is accepted until the necessary source-to-closed-runtime implication
is explicit and audited. Generic analytic-function obstructions are not
automatically counterexamples within the neural class.

## Status

**Current result: STABLE_RESULT.md.** A pure-initialization compiler preserves
the original all-time/endpoint `Y/n` Taylor error and cubic-logarithmic
retained-coordinate bound. At fixed admissible problem parameters it uses
zero actual dense training steps, `n^{2+o(1)}` setup bit work and peak setup
bits, `O(log(en)^3)` working precision, and `O(log(en))` bits per fixed
retained coefficient. Supplied-data/activation evaluation time and scratch
are charged separately; autonomous runtime retains the paper's real-coordinate
convention. No float64 or practical-width performance claim is made.

Complete proofs are modularized in CLOCK_CONSTRUCTION.md,
ROUNDING_CLOCK_JETS.md, and STABLE_ASSEMBLY.md. Two fresh independent
end-to-end reviews, AUDIT_CLOCK_PREFIX.md (expanded review) and
AUDIT_STABLE_COMPLETE.md, passed. They also checked clarification-only
revisions. No source/input singular gap or new statistical width gate
was introduced. The current result is internally checked, not promoted.

Entry HEAD 99f81da. Existing paper PDF and unrelated study changes are
preserved. No paper/book/source-code edit or training experiment was made.

The earlier vanishing-prefix theorem in RESULT.md remains a valid exact-real
result audited by AUDIT_A.md and AUDIT_B.md, but its finite-difference
implementation fails the updated precision requirement. The corresponding
obstruction in PRECISION_REQUIREMENT.md remains valid for that implementation
and its explicitly generic observation model, not for all neural initializers.
STABLE_PRECISION_ROUTE.md is the historical route assessment that led to the
new direct-clock construction. These earlier arguments and reviews are not
dependencies of STABLE_RESULT.md.

## Adversarial checks and decision rules

| Target | Strongest obstruction | Discriminator and validity gate | Consequence |
| --- | --- | --- | --- |
| Clock covers the original horizon. | Analytic bounds hold only on real times or isolated disks. | Explicit map into the full certified flaring domain, with strict neighborhood and bounded radial path length. | Whole-domain containment and tube estimates are proved. |
| Rounded coefficients are stable. | Circular coefficient estimates or amplification exponential in jet order. | Forced-prefix analytic equation, triangular coefficient identity, and layerwise arithmetic bounds. | Working precision is a fixed cubic logarithm. |
| Original retained state is unchanged. | Temporary high jets secretly remain in the runtime. | Supply only the original real-node family and discard all high-degree coefficients. | Original cubic-logarithmic coordinate count is preserved. |
| Selection has a finite-bit implementation. | Near-dependent sources or inputs demand arbitrary precision. | Rational quantized span, dyadic slack selector, polynomially conditioned final metric, and panel-table first layer. | No additional singular-value assumption is used. |
| Runtime accuracy and cost qualifications remain honest. | Rounded initialization is silently treated as exact isometry, or setup precision is mistaken for all-time integration. | Explicit source/action perturbations, zero-initial-error cancellation, fitting margin, and separate evaluator resources. | All-time mathematical predictor is certified; practical finite-precision integration is not claimed. |

Each reviewer receives the complete positive submission and current-paper
dependency files, but no study history, prior verdict, or other review. They
must check the combined positive chain, not merely their assigned favorite
lemma. Any necessary missing bridge blocks a positive verdict until repaired.

A deterministic exact-rational sanity check for the scalar ODE x'=x^2,
x(0)=1 verified Euler forward-difference cancellation through orders 1--8:
all lower powers vanish and the leading coefficient is j!, as required.
The order-2 and order-3 normalized bias coefficients are 1/2 and 5/3.
This is an algebraic check, not empirical evidence about neural compression.
An initial attempt to repeat the check using the system Python's SymPy failed
because that package is absent; the successful check used only standard
library Fraction arithmetic. No dependency was installed.

## Source snapshot

Scientific input hashes (unchanged during assembly):

- paper/main.tex: a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6
- paper/compact_selected.tex: cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd
- paper/compact_initialization.tex: f50b3d6f45d7aebdb37cfe6486b0f55637be5c7fc27386e52094112ca76f091a
- paper/compact_foundations.tex: 44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a
- paper/compact_width.tex: e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe

Candidate RESULT.md submitted for review:
2dab738605d3e54f614fb901691fa74443afa2ebc7fad7342fd4c68a046d1274.
Changes after this snapshot must be recorded with their review disposition.

Both reviewers checked the repaired joint value-approximation/roundoff budget
in revision 477b4400c2ebdcb26633ca031f43846c942859b3cf6477c39416ff4ca712f49a.
Subsequent RESULT.md edits change only status text to record the accepted
exact-real theorem and the unfulfilled new precision requirement. No audited
formula or proof was changed after that revision.

### Current stable-result review snapshot

Both complete reviewers accepted the following final scientific versions:

- STABLE_RESULT.md: e77d00ff44c308feeb847e816379ec7359f0640dd92a89ce1e3207e93cfd8572
- CLOCK_CONSTRUCTION.md: d2aa711e7d3d6ff15f24d65f2a1770e8a943b16279dd59011271a94651829e52
- ROUNDING_CLOCK_JETS.md: b91bf9dcca8b6370a98e0325ec5398c514eb52484f03b012efc38490a9fe5f99
- STABLE_ASSEMBLY.md: 657bbb3c4319ab6792cd9dce9e400f9e332b53dfb63bbffe411dd4e890fc96cd

The post-review STABLE_RESULT.md hash is
b30eb8cf58cd9b3be6fc0574d9e73e06f7ab7fd769f22e2343b0a9991b263366;
its only changes from the reviewed scientific version record accepted
review status. No formula, hypothesis, algorithm, or proof changed.
Final review report hashes are
fc3295afd8b433b748755ae7704c6d8ddc4f8a7caa2a2fddc72404457182ea63
(AUDIT_CLOCK_PREFIX.md) and
691033267a7882be613c474a88c9df60a696ecb4791ff561512ea83eca6a880f
(AUDIT_STABLE_COMPLETE.md). The coordinator read both full reports and
checked that all five paper-source hashes remained unchanged.
