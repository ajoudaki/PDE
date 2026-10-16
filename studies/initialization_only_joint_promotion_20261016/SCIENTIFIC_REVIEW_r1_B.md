# Independent scientific review B — frozen round r1

## Verdict and completion

**REQUIRES CORRECTION.** The scientific audit is complete. I found no mathematical obstruction to the compiler theorem in the supplied proofs, but the frozen addition contains one required, localized correction: the harmonic reconstruction-mass formula has a corrupted index qualifier (L1 below). Under the neutral assignment's rule that any required correction blocks the frozen version, this report is not a PASS. The correction is minor and does not require a different argument or a weaker theorem.

The proposed contribution is a finite-bit compiler from supplied initialization to the chapter's selected, exact-real autonomous dynamics. The two source adapters retain their respective panel and sphere guarantees. Its finite-bit claim concerns construction of fixed coefficients; it does not prove an indefinitely rounded numerical trajectory. The polynomial sufficient-width qualification for Taylor and the eventual qualification for Harmonic remain distinct.

Review identity: `/root/joint_init_review_r1_b`, distinct from all three listed authors/assemblers and the selector. I began with the neutral assignment, not an author discussion. I read no study README, selection report, other review, author module draft, other study, historical version, or live scientific book/code file. I consulted shared process instructions and required skills. No inputs were modified. The only writes were this report and the reviewer-owned scratch script identified below.

## Inputs, hashes, and correspondence

The actual SHA-256 hashes were:

| Input | SHA-256 |
|---|---|
| `REVIEW_ASSIGNMENT_r1.md` | `2f152a2911ad071bc99311bb35064f63e90839c4a09be8c50f124ff034ab95e8` |
| `ADDITION_r1.qmd` | `a743f8ee0bb005d15be71fb85e5971e95389a60ab96a4301ea1c12f482feae60` |
| `CANDIDATE_r1.qmd` | `467ae5b5a3d24a54ef8e3b6a7f1a240b02da740804420efd0d9a6b813fdb6d6c` |
| `INPUTS_r1.json` | `57beef2f98bbff7d5c6f41532907c5317ac6598b69359f16396575d1d82b686f` |
| `assemble_candidate.py` | `9452f7d1e62ea6a7369e82605541d3e6ed050af5ede1f5bb33a46bd581aac509` |
| frozen `docs/index.qmd` | `8246e044093b241d51b5eb964d65932dbe5d4e7f97a61f1389c9f16eb5402a68` |
| frozen `docs/notation.qmd` | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |
| frozen `docs/08b-trajectory-compression.qmd` | `467ae5b5a3d24a54ef8e3b6a7f1a240b02da740804420efd0d9a6b813fdb6d6c` |

The full frozen edition root is `data/generated/initialization_only_joint_promotion_20261016/r1/edition/`. Its Chapter 9 is byte-identical to the candidate. The addition occurs exactly once, starting at candidate line 7397 and ending at line 9461. Removing it and reversing all six scoped replacements, each with exactly one match, reconstructs original Chapter 9 with hash `4b18d60c47f760e91d0077182b56c97484697753937c814d64264d52df2d03aa`, exactly the manifest's original hash. This also explains the intentional difference between the manifest's original Chapter 9 entry and the assembled edition's Chapter 9.

All other 143 frozen file hashes match the manifest. The script's replacement list equals the manifest's list. The candidate has 409 identifiers, all unique; its 109 new identifiers and the addition's external-to-addition reference set agree with the manifest, and all those references resolve locally. The script was read in full and inspected statically; its assembly routine was not executed, since doing so would produce another packet. The independent check reconstructs correspondence without writing a candidate or accessing live source files. The author module hashes in the manifest are provenance metadata; excluded author modules were not retrieved or used to supplement the complete addition.

## Complete reading coverage

I read all 2065 lines of the addition, using nonoverlapping numbered ranges 1–420, 421–840, 841–1260, 1261–1680, and 1681–2065. None of those reads was truncated. Candidate correspondence establishes that these are the exact assembled new scientific lines, not a separate draft.

I read frozen `docs/index.qmd` (260 lines) and `docs/notation.qmd` (98 lines) completely. I read the following complete ranges of frozen Chapter 9, including the proof bodies, not merely the displayed results:

| Candidate lines | Dependency coverage |
|---|---|
| 1–2334 | Setup; initialization and fitting; signed perturbation estimate; all source coefficient definitions and power estimates; local insertion and nonlinear remainders; Gaussian controls and trace absorption; Gaussian rectangle lemma and proof; budget removal; whole-sphere, finite-query, and residual-adapted domain proofs; reduction to public source bounds. |
| 3219–4077 | Quantitative width notation and source-width gate; complete finite initialization and finite-panel source-probability proof, including the actual growing-list dependence, clamped endpoint construction, quantitative remainders, correction moments, and capped domain. |
| 4477–5388 | Taylor accuracy/count/tail qualifications; original sparse selector and exact metric proof; selected dynamics; complete fitting and endpoint proof; all comparison coefficients and complete cancellation/source-energy comparison; retained inventory. |
| 5508–6757 | Complete time–sphere approximation and dimension proof; Harmonic and Taylor source constructions; efficient-setup input contract; original field, complex tube and scalar activation approximation; full certified-source proof; real-node interpolation and positive time–sphere quadrature proofs. |
| 7002–7150 | Finite operation-model conventions; explicit harmonic basis, norm recurrence, quadrature geometry, selector, and assembly costs. |
| 7292–7396 | Existing primitive/evaluator accounting, fixed-parameter statements, and the edited transition into the proposed compiler. |
| 9984–10031 | Edited headline assembly text and its surrounding proof, to assess the scoped summary change. |

Together with the addition, this covers all directly invoked scientific proof bodies needed by the new compiler. The original initialized-jet existence compiler is not needed by the new origin recurrence; the harmonic coefficient proof's analytic tail and count are used, while its old jet-based coefficient-production clause is replaced by the new quadrature supplier.

The unread Chapter 9 complement is 2335–3218, 4078–4476, 5389–5507, 6758–7001, 7151–7291, and 9462–9983. These contain the separate Legendre and dense-variability developments, the old initialized-jet compiler, implicit Gaussian execution, the old detailed explicit/implicit execution ledgers, and the unchanged nonlinear-feature-learning addition. I do not claim a fresh audit of those results or of the entire book. Other frozen chapters and maintained code files were hash-checked, not scientifically read; no maintained API or empirical producer is invoked by this theory-only addition.

The initial combined tool output for workflow/manifest/skills was truncated at the tool-output level. I repaired the required workflow and severity-rubric reads by reading each again in full with sufficient output allowance. The canonical-notation skill, its neural-network reference, and `solve-math-rigorously` were read completely. The complete manifest was subsequently parsed and checked mechanically, including every frozen-file entry and both identifier lists. There is no unresolved truncated scientific read. Shared `RESEARCH_WORKFLOW.md`, including its independent-review requirements, was read completely. The review skill's general artifact organization was subordinated to the assignment's instruction to write only this assigned report; the evidence, claim audit, and code-correspondence assessment are therefore consolidated here.

## Mathematical audit

### Clock and complex tube — sound

The construction uses the full capped, vertically fibered domain actually proved in the finite-panel source proof, including its negative-real corner. Its use does not infer a connected complex domain from a real collection of disks. The finite-source probability theorem has the needed operator, residual, preactivation-strip and training-carrier bounds on this domain. Passive backward sources follow by their finite algebraic recursion and do not change the training field.

I checked the clock's branch, injectivity, inverse, derivative, coefficient recurrence and gap bounds. The Möbius map lies in the right half-plane; multiplication of its logarithm by the small positive exponent is injective after exponentiation. With `R=k(T+2a_c)/k(T+a_c)`, the real extent and the sector bound place the radius-`R` image strictly inside the declared domain. The vertical slack calculation pays for the graph's Lipschitz constant as well as vertical motion. Nonnegative coefficients give the radial length bound on the unit disk, which is the bound used by the later proof.

The inverse-gap identity has the correct denominator. The lower bound on the logarithmic increment gives the stated upper bound on `log(1/delta_c)`; hence its inverse is subpolynomial in width. The order `P` has logarithm `O(sqrt(log(en))*log(e+log(en)))`, with additional logarithmic terms, and is therefore `n^{o(1)}`. The small clock gap is accounted for in arithmetic precision and is not assumed machine-resolvable at fixed precision.

For the tube, the mobility coordinates and gradient scaling agree with the frozen field formula. The training carrier bound suffices for the field Lipschitz constant, while a separate `sqrt(n)` passive coordinate conversion is explicitly paid in the source bound. This separation is necessary: imposing the training carrier maximum on passive backward fields would not follow from the finite-panel event. The rectangle bound includes initialized finite-list maxima, integrated real motion, negative-corner motion, and the moving-ball allowance.

### Rounded origin coefficients — sound

The scalar activation polynomial uses only real value calls and differentiation of the resulting polynomial. The inner/outer ellipse and Cauchy-disk argument in the supplied dependency supplies the needed simultaneous value and derivative control. Replacing the scalar tolerance by the tighter displayed one gives field error `zeta_F`, source substitution error at most `epsilon_s/16`, and degree `D=O(log(en)^2)`.

The noncircular step is valid. For any already completed prefix, its exact recurrence defects are coefficients of a finite forcing polynomial. Local analytic ODE existence, radial continuation inside the uniform tube, and parameter-dependent uniqueness give one holomorphic forced solution on the smaller disk. Coefficient comparison makes the completed prefix its actual Taylor prefix. The norm discrepancy integrates the forcing in the clock variable and the field error in physical arc length; neither term is divided by a small clock derivative. The allocation gives discrepancy at most `3 epsilon_theta/8`, strictly within the tube.

That analytic solution bounds the *next* exact circuit's completed network groups before the circuit is run. Cauchy's estimate yields a coefficient-sum envelope with logarithm `O(log(en))`. The polynomial coefficient envelope and Horner subtraction then pay the larger internal values. Keeping completed groups within one of their exact targets closes the finite error induction. The argument never needs the truncated rounded polynomial itself to remain in the tube, or a generic conditioning bound for a polynomial of degree `D^L`.

I checked the vector rather than coordinate interpretation of the source tail, the factor `k+1` in recurrence defects, the conversion by the square root of parameter dimension, the coefficient-error geometric sum, and the inverse-clock perturbation bound. The error allocations remain below `epsilon_s`. The resulting `O(log(en)^3)` word bound includes the `L_n(T+a_c)` loss, internal Horner magnitudes, coefficient preparation, and gaps. The scalar implementations and original-value evaluator charges prevent an uncharged real-arithmetic oracle from entering the claimed bit cost.

### Adapters, probability, and counts — sound, except L1 in the later repeated mass formula

Taylor's interpolation norm `2K+1`, exact analytic tail, supplied nodal error, and contracted initialized-image error meet the assembly interface with slack. Its rank counts forward queries on the whole declared panel and backward queries only on training inputs. Replacing input-span selection by a preactivation table removes exact rank decisions about unrounded input data. Squaring the panel count preserves the displayed fourth power of `Y/lambda`.

For Harmonic, inward rational radii and a rational cutoff make the finite retained mode set decidable. The supplied harmonic proof gives the coordinate tail separately for a source and its original initialized image. The addition identity bounds reconstruction mass. The actual positive quadrature grid is specified before initialization; its additional source event is applied with its actual list size at each width. This is a valid quantitative invocation of the finite-list theorem, not an inference from a fixed-list asymptotic event. The whole-sphere source event is retained separately and intersected by a union bound.

I checked the grid exponents, the `sqrt(n)` conversion from scalar quadrature accuracy to Euclidean coefficient accuracy, the positive-weight mass bound, all four rounding-error terms, and the extra coefficient rounding. Their sum is below the claimed tolerance. Image errors are formed through the same rational initialized map and explicitly compared with the original map. The `d=1` case uses two inputs and time quadrature only; no polar formula is applied there. The explicit eventual gate follows from bounding `B_0 [log(en)]^{320000s}` against `n`; it does not establish polynomial whole-sphere onset.

The harmonic basis recurrence's normalization factors are positive rationals. The lower factor bound, coefficient envelope and finite arithmetic depth give the stated conservative geometry precision. The count retains the `Y^2/lambda^2` factor before squaring, and the factorial estimate produces the original dimension dependence. All temporary bases, nodes and coefficient tables are discarded.

### Rational selection and metric construction — sound

The source rank is the rank of rational rounded generators, not an oracle decision about the true source space. In conceptual isotropic coordinates, the barrier invariants give spectral gaps four and eight, and the shifted gaps three and ten. Isotropy bounds the upper-test sum by `5/8` and lower-test sum by `3/4`, hence some row has slack at least `1/(8n)`. The displayed interval for its reciprocal weight has width at least `1/(80000nr^2)`. The fixed dyadic mesh therefore contains an admissible weight; it avoids comparisons requiring arbitrary extra precision.

The rational formulas for the tests have the correct congruence factors and normalized `1/n`. After `16r` steps, dividing by `12r` gives the asserted spectral interval and positive weight lower bound. The fixed weight denominator prevents denominator accumulation over iterations. Integer minors and fraction-free elimination give the stated `O(R[b+log(nR+1)])` temporary bit bound even for nearly dependent source columns.

Multiplication verifies the exact metric inverse and `P^T M P=H`. The source-space isometry, diagonal mass, and selected smallest eigenvalue then follow from the selector. The selected metric is polynomially conditioned independently of the original generator Gram's condition number. The mixer formula is the orthogonal compression of the contracted initialized map, and its adjoint reproduces the paired transpose image in the intermediate exact metrics.

As supplementary checks, I executed the complete barrier updates and exact metric identities on rank-one, rank-two, and strongly ill-conditioned rational examples. These are arithmetic sanity checks; the general verdict rests on the inequalities above, not on those examples.

### Final rounding, fitting, and all-time transfer — sound

The metric rounding is deliberately inward. Its operator allowance is smaller than the reserved fraction of the exact minimum eigenvalue, preserving both `D/4 <= M_hat <= D` and the constant-vector norm bound. Mixer contraction pays both metric conversion and entry rounding. The adjoint perturbation is derived from the changed metrics, rather than identifying the two adjoints; its bound is sufficient for the reverse-action allowance.

For Harmonic, the full first matrix remains present, and the original-to-rational first-map error pays the required `sqrt(n)` restriction factor. For Taylor, a proof-only first-matrix increment represents the table velocity even if rounding broke an initial input relation. Its norm gives the correct first-block energy identity and uniform movement estimate on the declared panel. No input inverse, passive label, or new residual equation is introduced.

The perturbed source pairings satisfy the old feature and response allowances, including the response factor `S`. The initialization proof loses less than `sqrt(lambda)/16` from the original singular-value margin; the subsequent feature movement loses less than `sqrt(lambda)/8`. Their sum still leaves a strict margin above `sqrt(lambda)/2`. Thus the old stopped fitting proof applies with the new initial data and yields a global fitted selected trajectory and integrable residual activity.

The comparison reference starts from the final rounded first arrays and mixers, so its hidden comparison error is zero initially. Dense source restrictions remain the original unrounded fields; the proof does not identify them with a forward pass through the reference matrices. The fixed first-layer discrepancy is paid as an inhomogeneous source allowance. The source-energy argument integrates approximants and never differentiates their errors.

I independently checked the residual-sign conversion: with `e=(r_C-r_n)/sqrt(m)`, the cancelling combination is `z_{L+1}-T_C e`. Its differentiated expression agrees with the addition, because `T_C Q_C=V_C`. It is the negative of the old deficit variable in the appropriate places, leaving all norm estimates unchanged. The negative `Q_C` term in the `p` energy remains `-2||e||^2`; the hidden-Gram term is absorbed by the same small-label cap. Every changed input to the old integrable comparison is checked explicitly in the addition. Its source-energy and residual integrals preserve the label factor in the final bound.

The endpoint estimate uses global fitting, the corrected readout, and the promised-query first-block movement. It is not a Gronwall estimate across infinite physical time. At `T=32 log(en)/lambda`, the tail and finite-time allocations each fit half of `Y/n`, under the stated gates.

### Costs and scope — sound

The finite ledgers include reading dense initialization, recomputing coefficient prefixes, activation composition, source evaluation, initialized-image multiplication, rational rank/selector operations, and exact small-matrix assembly. At fixed parameters, only the temporary origin degree is subpolynomial rather than polylogarithmic; multiplying its displayed powers and the bit allowances still gives `n^{2+o(1)}`. The potentially dimension-dependent harmonic assembly precision dominates the extra geometry logarithm for `d>=2`, and the two-point case has no spatial geometry. The final coefficient meshes and polynomial magnitude bounds give logarithmic bit lengths for compiled fixed entries. An exact rational inverse is not silently charged as one such short entry.

Original retained inputs and labels remain supplied real objects. The theorem explicitly adds their access/description costs and activation evaluator work and scratch. The selected runtime still uses original activations and exact-real solves. No empirical, raw-GD, fixed-machine-precision, or implicit-Gaussian speedup claim has been inferred from the finite-bit setup proof.

## Required correction

**L1 — Minor flaw; harmonic reconstruction mass has a corrupted index qualifier.** Addition lines 1909–1910, candidate lines 9305–9306, in `eq-initonly-harmonic-assembly-rank`, contain exactly:

```tex
\mathfrak A=N\max_{j\ {
m retained}}\lceil\sqrt{h_j}\rceil,
```

The literal `m retained` is neither a defined mathematical condition on `j` nor a valid textual qualifier of the intended kind. In this chapter `m` already denotes the number of training samples. Replace the corrupted qualifier with a well-formed explicit range, for example `\max_{0\le j\le J_x}`, or properly typeset “retained” together with its defined mode condition. The earlier uncorrupted reconstruction-mass definition and the proof make the intended meaning recoverable, so this is a localized notation/typesetting correction. It does not invalidate the tail, selector, comparison, or cost reasoning. It does, however, leave the frozen maintained-book candidate in need of correction.

There are no other required corrections or unresolved scientific objections from this audit. Optional: specify “on the unit disk” directly in the clock lemma's radial-length sentence; its proof already states and uses this restriction correctly.

## Commands and observed verification

All commands ran from `/home/amir/Codes/PDE`. Scientific reads used `cat`, `nl -ba ... | sed -n ...`, and `sed -n` on the exact files and ranges listed above. Heading discovery used:

```sh
rg -n '^#{1,6} |^::: \{#(lem|prp|thm)' data/generated/initialization_only_joint_promotion_20261016/r1/edition/docs/08b-trajectory-compression.qmd
```

The retained executable verification is:

```sh
python data/generated/initialization_only_joint_promotion_20261016/r1/reviewer_B/audit_checks.py
```

It exited 0 and reported:

```text
Correspondence PASS: 144 frozen files; candidate exception explicitly checked;
six inverse replacements recover the recorded original hash; 409 unique IDs, 109 new.
constant_rank_one PASS steps 16 support 1
rank_two PASS steps 32 support 4
ill_conditioned_rank_two PASS steps 32 support 4
```

The script's SHA-256 is `6d8ac68268b158f45bde2df0f20b034c0b331323b4184ba721300bcff998bdc1`. It uses only the Python standard library. Its rank-two examples use rows `(1,i)` and `(1,i/2^80)` for `i=0,1,2,3`; all comparisons and identities are exact rational operations. It tests the barriers, positive interval slack, admissible dyadic weights, final spectral comparisons, metric inverse, source isometry, diagonal metric bounds, constant norm and minimum weights.

An earlier environment probe `python -c 'import sympy; print(sympy.__version__)'` exited 1 because SymPy is not installed. No package was installed; the independent rational check above replaced that optional backend. This did not leave a verification gap. Metadata-only Git checks showed HEAD `99f81da53ffd64ad8d27ce89a45e3232b4eceb90`, no existing assigned report, and no staged paths at the time checked. No Git writes occurred.

No compilation, numerical training experiment, rendering, or production implementation test was used as evidence for a mathematical claim. A separate assembled-edition build/integration review remains outside this scientific review. The full requested scientific reading and dependency audit were finished despite the localized defect; this report records a completed review with a minor required correction, not an unfinished or conditionally passing review.
