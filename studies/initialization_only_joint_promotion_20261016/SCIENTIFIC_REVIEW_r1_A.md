# Independent scientific review A — frozen round r1

Verdict: **CORRECTION REQUIRED; this frozen version does not pass.**

The complete proposed addition and the necessary established proof bodies have been read and audited. I found one required correction: a corrupted mathematical qualifier in the Harmonic reconstruction-mass definition. This is an actual source-content defect, verified against the supplied module hash, rather than an inferred rendering problem. I found no additional mathematical objection to the clock, finite-precision source construction, rational assembly, transfer argument, or stated asymptotic costs after the checks described below. The required correction remains unresolved in r1. This report does not silently repair it or issue a qualified PASS.

## Assignment, independence, and completion

Reviewer identity: `/root/joint_init_review_r1_a`. The author/assembler identities supplied by the assignment are `/root`, `/root/joint_init_clock_author`, and `/root/joint_init_assembly_author`; the selector is `/root/joint_init_selector`. I am distinct from all four. Scientific inputs were restricted to the neutral assignment, the frozen addition and candidate, their manifest, the assembly script, and the permitted frozen edition. I did not read the study README, author modules, author drafts or history, other studies, other review reports, selection reports, or live scientific sources. Messages to the coordinator concerned review progress and my own findings only; none supplied scientific findings from another reviewer.

The required `solve-math-rigorously`, `explain-with-canonical-notation`, and its neural-response-memory reference were read completely. I read the independent-review instructions at `RESEARCH_WORKFLOW.md` lines 225–249 and the promotion/reviewer scope at lines 152–158; I did not perform author startup. No subagents were used. No candidate input was edited. This report is the only written artifact from this review; no scratch files were needed.

Status: **full assigned scientific audit complete**, including continued review after the defect was identified. There are no missing scientific inputs for the reviewed compiler claim. No empirical implementation or production-code claim is made by the proposal, so no execution test of a compiler implementation was available or required.

## Actual input hashes and source correspondence

SHA-256 values computed during this review:

| Input | SHA-256 |
|:--|:--|
| `REVIEW_ASSIGNMENT_r1.md` | `2f152a2911ad071bc99311bb35064f63e90839c4a09be8c50f124ff034ab95e8` |
| `ADDITION_r1.qmd` | `a743f8ee0bb005d15be71fb85e5971e95389a60ab96a4301ea1c12f482feae60` |
| `CANDIDATE_r1.qmd` | `467ae5b5a3d24a54ef8e3b6a7f1a240b02da740804420efd0d9a6b813fdb6d6c` |
| `INPUTS_r1.json` | `57beef2f98bbff7d5c6f41532907c5317ac6598b69359f16396575d1d82b686f` |
| `assemble_candidate.py` | `9452f7d1e62ea6a7369e82605541d3e6ed050af5ede1f5bb33a46bd581aac509` |
| Frozen `docs/index.qmd` | `8246e044093b241d51b5eb964d65932dbe5d4e7f97a61f1389c9f16eb5402a68` |
| Frozen `docs/notation.qmd` | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |
| Reconstructed original Chapter 9 | `4b18d60c47f760e91d0077182b56c97484697753937c814d64264d52df2d03aa` |

The frozen Chapter 9 is byte-identical to `CANDIDATE_r1.qmd`. The addition occurs exactly once, at candidate lines 7397–9461. Removing it and reversing the six manifest replacements gives exactly the manifest's original-chapter hash. Parsing the script's literal `REPLACEMENTS` with Python's AST gives exactly those six replacements. There are no duplicate candidate identifiers and no missing local references from the addition. All 143 nonchapter files in the frozen source-tree hash manifest match their recorded hashes. Chapter 9 is the intentional replacement, and was checked against the candidate instead of the original digest.

I also reconstructed each module's content from its corresponding addition range, without opening any author module. Statement, clock, adapter, and completion segments, each with one terminal newline, reproduce their manifest module hashes. The assembly segment initially does not. Replacing the single newline between `\\max_{j\\ {` and `m retained}}` with a carriage-return byte reproduces its manifest hash exactly:

`fc80e0839d116793a86fca475fdce21cb8ebd0d0900a25e9e48ff8225a14fef4`.

Thus all five segments have verified provenance, including the source of the corruption. Python text-mode newline normalization in the assembly script explains the carriage return becoming the visible line break. The reconstruction is evidence about the supplied bytes; it is not a claim to have inspected the prohibited author module.

## Complete read coverage

`ADDITION_r1.qmd`: all lines 1–2065, including every statement, proof, cost ledger, caveat, and source adapter. It was read in consecutive ranges 1–300, 301–650, 651–1020, 1021–1410, 1411–1810, and 1811–2065. The later targeted read of 1888–1918 checked the exact defect location.

Both frozen `docs/index.qmd` (260 lines) and `docs/notation.qmd` (98 lines) were read completely. One initial combined output was truncated during the notation/script/manifest portion. I repaired that by rereading the entire notation file and entire 110-line assembly script separately, and later reread the full index. The manifest's metadata was parsed completely; its hash table was checked mechanically, and the source replacements and 42 listed dependencies were inspected. No truncated mathematical passage was used as the basis of a verdict.

The following candidate ranges were read as complete relevant statements and proof bodies:

| Candidate lines | Content audited |
|:--|:--|
| 1–490 | Model, conventions, headline scope, initialization, real fitting, parameter length and tails |
| 538–2334 | Entire analytic-source proposition and proof: coefficient powers; stopped cavities; local maps and remainders; Gaussian event; trace absorption; Gaussian moments; complete-path budget removal; whole-sphere, finite-query, and flaring-domain verification |
| 3219–4077 | Quantitative source-width setup and complete finite source probability proof, including prefix grids, confidence moments, strict strip bounds, capped flaring domain, and panel count |
| 4477–4600 | Taylor accuracy, degree/storage and explicit finite-width gates |
| 4601–5507 | Exact selector, selected dynamics, full fitting and endpoint proof, full cancelled comparison and coefficient ledger; also the established initialized-jet provenance proof |
| 5508–5904 | Full harmonic approximation and dimension proof; whole-sphere construction and count; full finite-panel Taylor construction |
| 5905–6757 | Efficient-setup input contracts, numerical field, real subtraction proof, complex neighborhood constants, complete activation-polynomial approximation proof, real-node interpolation, positive quadrature and its joint domain justification |
| 7002–7150 | Scope of operation ledgers, complete scalar geometry/basis recurrence, normalization ratios, metric/selection arithmetic and composition counts |
| 7292–7396 | Evaluator charging, fixed-parameter orders and the scoped summary replacement immediately before the addition |
| 7397–9461 | Entire addition, read through the byte-identical addition file |
| 9984–10031 | Assembled closing summary and unchanged headline assembly context |

The unread candidate complement is exactly 491–537, 2335–3218, 4078–4476, 6758–7001, 7151–7291, and 9462–9983. These concern the separate signed lemma, Legendre/lower-fluctuation results, implicit Gaussian execution, its separate rollout ledgers, and the separate nonlinear-feature-learning certificates. They are not proof dependencies of the new supplied-dense initialization-only absolute-error/bit-cost claim. The closing original relative-variability discussion was checked for scope preservation; this review does not independently recertify its unchanged fluctuation theorem. Other frozen chapters and maintained code bodies were not read because no needed dependency leaves the frozen Chapter 9. Their hashes were checked, which is explicitly not claimed as scientific read coverage.

## Required correction

**R1-A-1 — restore the Harmonic reconstruction-mass index set.**

Location: addition lines 1909–1910, candidate lines 9305–9306, equation `eq-initonly-harmonic-assembly-rank`.

The frozen display contains:

```tex
\mathfrak A=N\max_{j\ {
m retained}}\lceil\sqrt{h_j}\rceil,
```

This no longer defines the index set of the maximum. In particular `m retained` is not the intended qualifier on the harmonic degree; `m` is already the training-sample count. The control-sequence corruption must be corrected in a new packet. An unambiguous formulation using already-defined quantities is

```tex
\mathfrak A=N\max_{0\le j\le J_x}\lceil\sqrt{h_j}\rceil.
```

Equivalently, spell out that the maximum ranges over degrees appearing in the retained mode set. The preceding adapter already supplies the intended bound, so this is a localized mathematical-presentation/source-encoding correction, not a counterexample to the compiler theorem. Nevertheless the assignment explicitly requires every necessary correction to block this frozen version. The hash reconstruction above shows exactly where the bad byte entered the supplied content. Check the corrected source and newly assembled display, and retain the adverse r1 packet/report.

No additional required correction was identified. There is no permission here to carry this report forward as a PASS for different bytes.

## Mathematical audit and component verdicts

### Clock and full analytic domain — no mathematical objection found

I checked the flaring-domain proof, including the negative-real corner, rather than inferring a domain from a panel cover. The quantitative cap supplies the base-propagator bound, coordinate strip margin, and source envelopes on that domain. The new clock uses its convex height with slope at zero, the positive-real-part Möbius transform, and an exponent smaller than one; these suffice for the principal branch, injectivity, and positive Taylor coefficients. The radius used for the enlarged image is below the Möbius pole. The upper real edge and the lower edge remain strictly inside the domain, and the displayed vertical slack exceeds the cost of an additional radius-r/8 perturbation.

The radial-length estimate uses the nonnegative coefficients and is applied only on the unit disk in the forced-solution argument. On the explicitly larger radius-R disk the proof correctly uses T+2a_c. For the inverse gap, the hyperbolic identity and the lower logarithmic increment yield the stated bound with 128/(lambda r); the cap 2 K r <= 1 supplies this constant. Its logarithm is O(sqrt(log(en)) log(e+log(en))), so the temporary degree is n^{o(1)}. I also checked the same gap argument for R-1 and the near-unit scalar evaluation scheme.

### Complex tube and rounded-prefix source computation — no mathematical objection found

The mobility coordinates match the dense flow; complex products use algebraic transposes, whereas all error estimates use Hermitian Euclidean norms. The cited subtraction recurrences give a pairwise field Lipschitz bound on each moving ball. Training carrier coordinate control is used for the field; passive backward fields instead use their Euclidean/RMS bound with the extra sqrt(n) conversion. This separation prevents an unsupported passive maximum from entering the field stability constant. The real-part envelope pays the initial finite-list Gaussian maximum, the full real displacement, and the negative-corner displacement. The resulting rectangle and a/16 ball motion fit inside the activation approximation ellipses.

I checked the value-only activation approximation, discrete cosine aliases, inner disks, derivative errors, and polynomial forward/backward substitution. The tighter field tolerance has inverse logarithm O(log(en)^{3/2}); together with the inverse ellipse gap this gives degree O(log(en)^2). High original activation derivatives are not required.

The recurrence defect argument is not circular. Once the preceding rounded coefficients satisfy their defect budgets, they are coefficients of a nearby forced analytic solution, constructed and continued on the disk. Its error bound follows from the true field's Lipschitz constant plus the uniform polynomial substitution defect; a Lipschitz bound on a potentially unstable rounded truncation is not assumed. The forcing is integrated in the clock variable and contributes P times its coefficient budget, without division by a small clock derivative. The continuation argument and local analytic dependence along rays justify holomorphy, not merely separate radial existence.

Cauchy bounds on that actual nearby solution then bound the next exact circuit before it is evaluated. The completed-network intermediates have polynomial envelopes; internal Horner nodes are bounded separately. The coefficient norm, layerwise propagation, convolution lengths, parameter-output Euclidean conversion, and recurrence division give the stated O(log(en)^3) word length. The final source tail, coefficient accumulation, inverse-clock error and Horner evaluation allowances sum to less than the requested Euclidean error. At zero residual no division is introduced. All source construction remains a recurrence at initialization followed by polynomial evaluation, rather than a dense positive-time field rollout.

### Taylor and Harmonic source adapters — no mathematical objection found

For Taylor, I checked the capped-domain panel count and the real Chebyshev interpolation norm 2K+1. The tightened nodal accuracy is below the assembly allowance after multiplication by that mass. Independent tails for each original initialized image avoid incorrectly applying an operator bound to a coordinate error. The first-preactivation table eliminates unrounded input-rank decisions, while retaining exactly the declared query domain. Squaring the panel count preserves the label factor (Y/lambda)^4 and the second lambda^{-2} term.

For Harmonic, I checked the full spatial-decay proof, its addition identity, the joint time/spatial cutoff, and the simplex counting argument. Inward rational radii are permissible by restriction of the analytic domain. The coefficient reconstruction mass uses time factors of modulus at most one and the harmonic bound sqrt(h_j). The required correction is in the later repetition of that mass definition, as identified above.

The positive Fejer weights, normalized Jacobian, product quadrature telescoping, joint complex angular/time domains, and Euclidean factor sqrt(n) in the coefficient tolerance were checked. The order formulas pay every term. The sequential replacement of weights, basis values, cosines and source nodes costs at most 9 epsilon/16; with quadrature error and final rounding this yields the stated coefficient budget. Applying the same contracted initialized map after accumulation costs at most 17 epsilon in the image estimate, which remains below the uniform source tolerance after summing with the reconstruction mass.

The quadrature node list is deterministic before Gaussian initialization. Its actual size, rather than a fixed-list limiting surrogate, appears in N_src(m+N_x,rho). The explicit polynomial source theorem permits that substitution at each individual width. N_x is a fixed power of log(en), and the displayed eventual gate dominates the resulting power 320000s. Splitting failure probability from the independent whole-sphere source event uses only a union bound. A whole-sphere clock is not assumed. Dimension one is handled separately by the two-point construction; no nonexistent angular basis or polar rule is used there.

### Rational selector, metric, and coefficient descriptions — no mathematical objection found

The selector starts with the displayed potential bounds and has strict shifted gaps. Summing its upper and lower tests gives the positive 1/(8n) row slack. I checked the denominator lower bounds using the barrier width through all 16r steps, the 100r test cap, the selected-row norm lower bound, and the resulting reciprocal-weight interval of length at least 1/(80000nr^2). The common dyadic mesh fits inside that interval, bounds both minimum and maximum positive weights, and prevents growing denominators across iterations.

All rank decisions concern a rational rounded generator matrix. The conceptual whitening is eliminated in the actual tests by the rational source Gram. Clearing denominators and bounding minors establishes O(R[b+log(nR+1)]) temporary bit lengths even for an arbitrarily small nonzero source singular value. I checked the metric and inverse formulas by the selected subspace/complement decomposition. They yield exact source isometry and a metric minimum eigenvalue at least 1/(4000nr^2), despite possible poor conditioning of the source Gram.

The final metric is rounded inward, and the mesh gives a strict positive comparison to the intermediate metric and D/4. Contracting before mixer rounding preserves operator cap eight in the final metrics. The changed-adjoint identity and its 100 sigma estimate account for both metric changes. The first-map rounding reserves the necessary sqrt(n) factor for uniform sphere restriction. Retaining the short metric itself, with runtime solves, avoids incorrectly charging its potentially long rational inverse as a short fixed coefficient.

### Dynamics, initialization margin, cancellation and tails — no mathematical objection found

The altered source norm, pairing and initialized forward/reverse action defects fit the established comparison allowances. The metric change is explicitly included; exact pairing with the original unrounded map is not asserted. The common approximate initial training vectors supply the singular-value estimate with no extra sample-count factor. Together with the small-label cap, the new initial loss is less than sqrt(lambda)/16 and subsequent feature movement is less than sqrt(lambda)/8, leaving a strict Gram margin because 1/sqrt(2)-1/16-1/8 > 1/2.

For Taylor's table, the proof-only first-matrix increment supplies the exact velocity and Gram contribution even if the rounded initial columns no longer satisfy an input linear relation. The table uses the original input pairings and training residuals only. The parameter-energy identity is therefore valid, and the fitting proof needs no unproved gradient interpretation of the corrected predictor.

I checked the residual convention directly: the old deficit error is the negative of the new residual error, and the new z_{L+1}-T_C e equals the old cancellation variable. Subtracting the equations gives the displayed cancellation because T_C Q_C=V_C. The hidden-Gram term leaves the stated 39/32 dissipation. The proof reference starts at the same rounded initial arrays, so the comparison errors start at zero; the fixed first-map discrepancy enters the source forcing rather than a homogeneous initial-error term. The source-energy estimate retains its factor Y/sqrt(lambda), since the final metric is bounded above by the intermediate one. The integrable comparison ledger and readout subtraction then preserve the label factor. Endpoint extension uses fitted exact-real flows and their integrable tails, not an infinite-time numerical error sum.

### Work, retained size, and scope — no mathematical objection found

Recomputing truncated circuits and using schoolbook convolutions gives the conservative P^3 source-work ledger; the temporary dense arrays are counted. Source batches, evaluation times, coefficient accumulation, initialized image formation, scalar geometry, exact selection and matrix assembly all appear in the combined costs. The harmonic normalization recurrences use positive rational factors; their lower bounds, polynomial recurrences and bisection costs support the geometry precision estimate. For d>=2 its extra log-log factor is dominated by the assembly bound in the proposition; at d=1 there is no spatial geometry. Taylor assembly needs at most O(log(en)^{5/2}) bits per temporary exact word, below the source O(log(en)^3) allowance. Harmonic assembly gives the stated dimension-dependent O(log(en)^{3d/2+2}) allowance.

Since P=n^{o(1)} and all other orders are fixed powers of log(en), polynomial arithmetic overhead gives n^{2+o(1)} bit work and peak bits for supplied dense initialization. The source rank is squared only after retaining its label factor. Final fixed numerical coefficients use O(log(en)) bits; arbitrary real retained data are expressly excluded from that statement and their actual resource costs are charged. The proof's separately fixed-parameter constants are not confused with the activation/depth-only storage constant. No raw-GD, population-limit, indefinitely rounded runtime, implicit-Gaussian bit compiler, or fixed-machine-precision conclusion is inferred.

## Actual commands/results and limits of verification

Reads used `sed -n` over the complete ranges listed above, `cat` for complete short instruction/source files, `rg -n` for candidate section locations and the exact malformed display, and `nl -ba` for its verified line numbers. The initial truncated combined read was repaired as recorded above. Python was used only for in-memory metadata/hash/AST checks; it did not write files or inspect disallowed modules.

The mechanical audit used `hashlib.sha256`, loaded `INPUTS_r1.json`, compared the frozen chapter bytes to candidate bytes, removed the unique addition, reversed every replacement with an occurrence-count assertion, parsed the script's literal replacements using `ast.literal_eval`, hashed all 143 unchanged frozen entries, and checked identifier/reference sets. All expected correspondence assertions succeeded. A second in-memory module-segment audit reproduced four module hashes directly and the assembly hash after the one-byte carriage-return reconstruction described above. No mathematical claim was accepted solely because these checks passed.

Mathematical verification was by the explicit algebraic, analytic and probability checks in this report; no numerical example, rendering, or compilation was used as a substitute for a proof. There is one unresolved required correction, R1-A-1. There are no optional changes needed for the scientific acceptance of the other audited components, and no additional unresolved scientific objections were identified in this review.

The report remains adverse for r1. The independent-review process requires a new complete corrected packet and fresh complete reviews after the correction; this report itself authorizes no promotion.
