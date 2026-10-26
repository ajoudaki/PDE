# Independent manuscript integration and transfer audit

Date: 2026-10-16. Reviewer: `/root/paper_transfer_independent`.

## Scope and verdict

**PASS for the assigned integration and new-proof-module scope.** I found no
required scientific correction, missing hypothesis, or misleading extension of
the initialization-only result in the frozen inputs. In particular, the new
rational construction verifies the changed hypotheses of the existing fitting
and comparison proofs; it does not simply invoke the exact-source transfer
proposition on rounded arrays that fail that proposition's assumptions.

This is not a whole-paper verdict, a new independent audit of all prior source
probability machinery, a practical implementation certificate, or an empirical
reproduction. It is an independent check of the added module, its actual
manuscript dependencies and main-text interface, and its fidelity to the
established book section supplied in the assignment. No other study, study
history, live manuscript, author discussion, or other reviewer's findings was
read. The parent supplied only the neutral scope and a later operational build
status; the latter is not used as scientific evidence here.

The author-owned local material requires no external conference review policy.
I used the rigorous-math and canonical-notation instructions, including the
neural-network reference. I also read the paper-review skill and its severity
rubric, applying their evidence and severity discipline within this explicitly
scoped assignment. The assignment's single-report and frozen-input restrictions
control over the generic whole-paper workflow. There is no code submission or
new empirical claim in scope.

## Frozen inputs and exact read coverage

All scientific reads were under
`data/generated/initialization_only_joint_promotion_20261016/paper-integration.04V4lX/review-input/`.
Line ranges below are one-based and inclusive. A hash of a file does not imply
that its unlisted portions were read.

| File | Read coverage | SHA-256 |
| --- | --- | --- |
| `paper/compact_initialization_only.tex` | Complete, 1–1214 | `03cb5fde66659223c8297afef39e3ac6ddda699197a6f736002a402d11764fa3` |
| `paper/compact_selected.tex` | Complete, 1–1098 | `38cb962602e6b0189269fd4bbcbaf3551794563c62e43ed81617c923259d43df` |
| `paper/compact_initialization.tex` | Complete, 1–1218 | `f5e775fffa6ec922373d19f42015660f6c81def9200c69495c7702d62ca8057b` |
| `paper/compact_fitting.tex` | Complete, 1–241 | `6efe077759c846c4b3d79f999c37d2d1478bae549d49fc9666837efbf9f1a01f` |
| `paper/compact_width.tex` | 1–705 and 1070–1184; includes the complete finite training/panel source statement and proof, its domain verification, and Taylor assembly/width gates | `e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe` |
| `paper/compact_foundations.tex` | 1–287 and 1160–1530; includes source interface, coefficient definitions and power proof, complete working-domain verifications, and public-bound reduction | `44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a` |
| `paper/main.tex` | 1–604 and 985–1025; setup, main theorem, both setup propositions, experiment/setup distinction, and concluding scope | `39a7e5ef07254c2c9038808266b08b631c02216b58b67db9677f196f4dd9f1a2` |
| `paper/appendix.tex` | Complete, 1–87 | `fbdb3450c567b0f61d3917cb43e9f2c3b4ad606430fb58de764f3bc7e624ec8b` |
| `docs/notation.qmd` | Complete, 1–98 | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |
| `docs/08b-trajectory-compression.qmd` | Complete assigned section, 7397–9508, “Stable compilation from initialization” | `c47b83939a6eced21e93b0feffb78b4fd191bd3bed03733b49d74b19974c4877` |

The frozen `.tex` inventory was listed, and all `.tex` files were hashed to
identify the submission. A label search returned isolated initialization-only
mentions in other files; those files were not scientifically ingested or
audited. The unrelated NTH, Legendre, feature-learning, experimental, and
earlier illustration modules remain outside the verdict. The established
book's supplied section was read completely; its proof was compared with,
rather than substituted for, the manuscript's own proof bodies.

## Claim-level checks

Throughout this report, \(\ell=\log(en)\), \(\lambda=\gamma/m\), and
\(S=16Y/\lambda\), as in the new module. Dense neuron norms retain the explicit
\(1/\sqrt n\) normalization. Selected norms use the fixed positive matrix
specified by the construction.

### 1. Origin computation, complex domain, and finite precision

Checked: new module 1–386; `compact_initialization.tex` 1–451;
`compact_width.tex` 87–703; `compact_foundations.tex` 1287–1457.

The clock uses the complete vertically fibered domain proved in the working
finite-panel argument, including the negative-real corner. The quantitative
source proof explicitly reuses that domain with the capped radius and verifies
its propagator and displacement gates. Thus the new module does not infer a
large simply connected domain from a collection of real-centered disks.

I checked the clock derivative, its nonnegative coefficient recurrence, the
radial-length estimate, and the identity for the inverse gap. In particular,
\(\alpha_c^{-1}=64(1+2\mathcal Kr)/(\lambda r)\le128/(\lambda r)\),
and the displayed lower bound on the inverse gap gives
\(\log(1/\delta_c)=O(\sqrt\ell\log(e+\ell))\). The chosen degree is therefore
\(P=n^{o(1)}\), while \(P\log(1/\rho_c)=O(\ell)\); these are the two distinct
estimates needed for subpolynomial series length and polynomial coefficient
envelopes.

The complex tube uses the actual endpoint-subtraction recurrences of the
rollout proof. Passive backward queries are handled with a separate
\(O(\sqrt n)\) coordinate envelope and an \(O(n)\) Euclidean Lipschitz bound;
they neither change the training field nor inherit an unproved logarithmic
coordinate bound. The new rectangle agrees with the finite-list initialization
envelope, integrated real displacement, and negative-corner allowance.

The rounded-prefix argument is not circular: the exact recurrence defects
define a forced analytic solution; radial continuation controls that solution;
Cauchy bounds then control the next arithmetic circuit before its execution.
The forcing is integrated in the clock coordinate, without division by a small
clock derivative. The induction does not assume that the rounded truncation
itself lies in the tube. The actual Chebyshev ellipse proof and polynomial
substitution recurrences support the stated \(D=O(\ell^2)\). Layerwise Horner
conditioning gives \(O(D\ell)=O(\ell^3)\) bits, rather than charging a formal
degree \(D^L\). Scalar inverse-clock, coefficient, and input-coordinate errors
are explicitly budgeted.

**Result:** sound in the checked integration chain. No positive-time dense
state is an input; evaluation of the one origin polynomial is appropriately
distinguished from advancing a dense physical-time anchor.

### 2. Rational selector and rounded metric/mixers

Checked: new module 389–665, against the complete selection and exact-metric
construction in `compact_selected.tex`.

I re-derived the upper and lower barrier sums. The lower calculation uses
\(a'_j-b'_j=a'_jb'_j\) and the weighted Cauchy–Schwarz inequality exactly as
stated. The strict sum gap yields a row with \(L-U\ge1/(8n)\). The spectral
gap bounds give the claimed lower bound for \(U\), upper bounds for both tests,
and hence an interval for the reciprocal weight of width at least
\(1/(80000nr^2)\). The common dyadic mesh fits that interval and does not
require rank decisions about unrounded real sources.

The rational test formulas are congruence transforms of the conceptual
whitened tests. Common generator and weight denominators prevent denominator
growth across selector iterations. Determinant bounds support
\(O(R[b+\log(nR+1)])\) temporary bits even for very poorly conditioned source
Grams. This does not assert numerical stability of naive floating-point rank
tests.

For \(P=A_I\), \(H=A^\top A/n\), and \(G_s=P^\top D_sP\), I checked the
metric and inverse identities and the decomposition proving
\((3/10)D_s\preceq M\preceq D_s\). The constant source bounds diagonal mass;
the explicit selector weight lower bound gives
\(\lambda_{\min}(M)\ge1/(4000nr^2)\). Thus the metric that is finally rounded
is polynomially conditioned even if the source Gram is not.

The asymmetric rounding reserve is adequate: rounding
\((1-\sigma/2)M\) preserves \((1-\sigma)M\preceq\widehat M\preceq M\), the
gate constant two, and constant-vector norm at most one. The mixer contraction
absorbs both the metric conversion and entry rounding. I checked the changed
adjoint formula and its \(100\sigma\) allowance. Harmonic pays the required
\(\sqrt n\) restriction loss in its first-map tolerance. Retaining
\(\widehat M\), with an exact-real runtime solve, does not silently count its
potentially long rational inverse as an \(O(\ell)\)-bit stored entry.

**Result:** sound. Exact-rational computational checks below independently
exercise the algebra and strict margins.

### 3. Perturbed-source fitting, cancellation, and endpoint

Checked: new module 667–862 and the complete fitting/comparison proofs in
`compact_selected.tex` 246–650.

The new pairing defect includes the extra metric term. Its tightened source
and metric budgets make the feature and response defects fit the actual
\(P_h\eta\) and \(SP_\delta\eta\) allowances. Paired images use the same
contracted rational initialized map; the discrepancy from the original map
is separately paid. The initialized forward and reverse action errors fit
the original allowances after mixer and adjoint rounding.

Rounded initial training features do not preserve the exact initial Gram.
The proof correctly replaces that premise by a singular-value margin:
\(\sqrt{1-\sigma}\sqrt{\lambda/2}-(F+3)\eta\), losing less than
\(\sqrt\lambda/16\). The original stopped fitting proof uses only the caps,
gate estimate, energy identity, and Gram margin. Its feature displacement
leaves a strict positive margin because
\(1/\sqrt2-1/16-1/8>1/2\).

Taylor's initial table may violate linear relations among the original
inputs. The proof does not incorrectly assert a genuine initial first matrix
for that table. Its proof-only matrix increment \(U_C^{(1)}(0)=0\) realizes
the table's velocities, gives exactly the first contribution to the sample
Gram, and controls each declared unit-input column by the parameter norm.
Harmonic retains all first-map columns and therefore supports the whole
sphere, including queries first supplied after setup. Neither construction
adds passive residuals or passive labels.

The proof reference starts at the same rounded first arrays and hidden
mixers, so the parameter comparison starts at zero. Reference features and
carriers remain restrictions of the original unrounded dense fields; their
action defects, rather than an imagined exact reference forward pass, are
used. The source-energy estimate preserves the factor
\(Y/\sqrt\lambda\) and differentiates no approximation error.

I independently checked the residual convention: with
\(e=(r_C-r_n)/\sqrt m\), \(p=T_Ce\), and \(\zeta=w_C-w_R-p\), the leading
terms cancel because \(T_CQ_C=V_C\). This is exactly the sign translation of
the existing deficit proof. The dissipative term, hidden-Gram allowance,
integrable coefficient, and output estimate transfer with the verified
hypotheses. The endpoint proof also applies columnwise to Taylor and
uniformly to Harmonic; the same tail gate and tightened tolerance give the
two halves of \(Y/n\), including parameter and prediction limits.

**Result:** sound. No unproved generic long-time stability statement or
nonzero homogeneous initial error was inserted in place of the existing
cancellation argument.

### 4. Source adapters, parameter powers, and width qualifications

Checked: new module 865–1111; the actual real-node, positive quadrature,
harmonic basis, and source-count proofs in the two earlier manuscript modules;
the finite source gate and Taylor width assembly in `compact_width.tex`.

Taylor's interpolation mass is \(2K+1\), and the Euclidean node errors fit
the assembly supplier tolerance. Separate analytic image tails and exact
rational map applications account for images without an image oracle. Adding
the declared initial preactivation columns replaces input-span rank decisions.
Squaring the displayed panel count gives the two claimed terms with
\((Y/\lambda)^4\) and \(\lambda^{-2}\), plus stored original inputs.
Constant tightening changes only activation/depth factors in the polynomial
count and tail gates.

Harmonic's inward rational radii preserve the established analytic domains.
Its decidable mode set has the displayed count; the addition identity controls
the reconstruction mass. Positive quadrature includes its normalized
spherical Jacobian. The extra \(\sqrt n\) is paid in coefficient accuracy,
not hidden in the retained dimension. Basis recurrences and positive norm
ratios supply finite algorithms, including their normalization cost; the
two-point sphere is handled separately.

The event is explicitly applied to the actual deterministic list of
\(m+N_x\) inputs at each individual width. Since
\(N_x=O(\ell^{3(d-1)/2})\), substituting in the given source threshold is
eventually satisfiable. The union with the whole-sphere event needs no
independence. The new proposition correctly retains only an eventual
Harmonic qualification, with the extra finite-width gate displayed. It does
not turn a fixed-list limiting statement into a growing-list event.

Before squaring the source rank, the harmonic count retains
\((Y/\lambda)^2\); after squaring and the factorial inequality it gives
the claimed \((Y/\lambda)^4\) and dimension factor. No label-cap substitution
removes a stated parameter power. The first-layer arrays, original data,
training arrays, sample solves, indices, and query buffers fit the claimed
retained-coordinate bounds.

**Result:** sound. The width and query-domain qualifications in the main
proposition match the proof and the established book section.

### 5. Main-text interface and resource semantics

Checked: `main.tex` abstract/introduction, setup and headline theorem,
457–570, 580–602, 994–1017; `appendix.tex` roadmap and assembly discussion;
new module 1113–1214.

The stated setup and loss match the maintained notation contract, with
\(w=W^{(L+1)}\), zero initial readout explicitly specified, and the usual
residual \(r=f-y\). The separate setup constants may depend on all fixed
parameters; they are not confused with the activation/depth-only storage
constant.

The work and peak-bit-memory ledgers retain all orders before taking the
fixed-parameter limit. The temporary source degree is subpolynomial and all
other orders are polylogarithmic, so their polynomial arithmetic overheads
fit \(n^{2+o(1)}\). Source words need \(O(\ell^3)\) bits. The harmonic
geometry allowance \(O(\ell^3\log(e+\ell))\) is dominated by assembly for
\(d\ge2\); no spatial geometry is used at \(d=1\). The table's maximum
word-length bounds follow.

Input and activation values are required at requested accuracy; analyticity
is explicitly not an evaluator. Their descriptions, work and scratch are
separately charged. Arbitrary original real data remain supplied objects.
The logarithmic bit bound applies to compiled fixed numerical coefficients,
and subsequent ODE evolution has exact-real semantics. The paper clearly
separates this result from the exact-real rollout alternatives, the earlier
existence-only initialized-jet construction, and the experiments. No
finite-precision infinite-time integration, raw-GD approximation, fixed
machine precision, or near-linear implicit-Gaussian compiler is claimed.

**Result:** faithful integration. No main-text claim in the read scope exceeds
the new module's proved contract.

## Executed checks and negative evidence

The independent check file is
`data/generated/initialization_only_joint_promotion_20261016/review_transfer_check.py`.
It uses only Python's exact `fractions.Fraction` arithmetic and contains no
imports or reads from scientific source files. It was created within the
assigned generated-data namespace and run from `/home/amir/Codes/PDE` with:

```text
python data/generated/initialization_only_joint_promotion_20261016/review_transfer_check.py
```

Environment: Python 3.10.12. Check-file SHA-256:
`0ca3885565f7e7bf3b7bf866f9c9f4fbe1faf62380c998031bc55f72b34c1d59`.
Exit status: 0. Observations:

- Exact metric, inverse, and source-isometry identities passed for 3, 7, and
  19 rows, using a constant column and a column scaled by \(2^{-30}\).
- The rational selector completed all \(16r\) steps for \((n,r)=(3,1),(4,2),
  (7,3)\), with near-dependent polynomial columns scaled by \(2^{-24j}\).
  Every step checked the row gap, reciprocal-interval width, chosen dyadic
  weight, and both maintained potentials exactly. Final supports were 1, 2,
  and 6, respectively.
- The mixer metric-conversion cap and the adjoint margin passed at 1000
  positive rational values of \(\sigma\le1/100\). These finite checks
  supplement, and do not replace, the algebraic inequalities reviewed above.

An earlier inline attempt to use SymPy failed immediately with
`ModuleNotFoundError: No module named 'sympy'` (exit 1), before any calculation.
No dependency was installed; the exact standard-library implementation above
replaced that attempt. No training or empirical reproduction was attempted.

There are no fatal, major, or minor scientific findings requiring correction
in this scoped report. This absence is the outcome of the stated checks, not
a certification of unread parts of the manuscript.

## Coverage limits and final assessment

Confidence is high for the transfer/rounding integration, parameter counts,
precision distinctions, and faithful rendering of the supplied established
section. The full new module and the complete reused selected and rollout
proof modules were read. The full finite-source lemma proof was read to
verify the invoked width/domain contract; the earlier long cavity argument
on which it builds was not re-audited in its entirety. Existing dense
variability, feature-learning, NTH, and empirical claims were not independently
re-established. No novelty or literature-priority opinion is offered.

The manuscript addition is scientifically coherent within that scope. Its
strict rational selection, rounded metric and mixer construction, perturbed
initial Gram, sign-correct readout cancellation, first-layer alternatives,
and explicit evaluator qualifications supply the necessary bridge from
finite-bit initialization to the previously analyzed exact-real autonomous
learners.
