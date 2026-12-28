# Coarse Euler steps and response geometry on the 3:4:5 triple

## Study and precommitted experiment

Use the original bias-free network with two trained tanh layers, unit inputs e₁, e₂, (3/5,4/5), labels (3,4,−5), and squared error averaged over the three inputs. First-layer preactivations are AX, with iid standard normal A, iid N(0,1/n) middle matrix W and exactly zero initial readout w. The output is Vᵀw/n, where V contains the three last-layer feature columns. All blocks update simultaneously with physical step h and mobilities (n,1,n). Effective step d=2h/3 and effective time t=Kd. Width is fixed in each empirical run. The mathematical target takes width to infinity at each fixed h,K. This is a new finite-horizon experiment at unit scale.

Test whether a short coarse path crosses squared-error fraction 0.64 (the historical benchmark) and 1/3 with a similar mechanism on finer meshes. The alternative is a transient overshoot or a materially different representation. The initial summed squared error is 50. Report fractions relative to that value. Distinguish crossing 1/3 from making a one-third reduction.

1. Explore d in {0.25,0.4,0.6,0.8,1.0,1.2}, eight updates, width 512, seeds 11 and 29. Choose the smallest tested d reaching 1/3 by six steps in both runs and remaining below 0.64 at every subsequent observed node through step eight. If none qualifies, use the same rule at 0.64. If neither works use d=0.6 as a diagnostic. Record earliest crossing on this grid separately.
2. Confirm through six coarse steps on independent seeds 47,71,103,137 at widths 512,2048,4096. Couple meshes by reusing the same Gaussian initialization within each width and seed. Compare 6,12,24,48 and 17 steps through exactly the same time. Record predictions at matched times. Pass the endpoint comparison if all coarse and fine endpoints at the two larger widths are below 0.64; report 1/3 separately. Report actual margins, sample ranges, monotonicity and ordering reversals. Coarse/fine tracking is good for the thresholds only where normalized prediction discrepancy is smaller than the coarse residual-norm margin. Do not extrapolate from dyadic meshes.
3. Save the three-example cross-time forward and backward Gram matrices for the coarse trajectory and corresponding fine checkpoints. Measure gain in the normalized label direction in each layer, same-sample and signed-history alignment, the radial prediction and its perpendicular component, and exact finite-step change from readout and feature movement. Frozen-hidden, first-layer-only and middle-layer-only training (always with trainable readout) are paired controls at widths 512,2048 for all four seeds and both 6 and 48 steps. Their differences are evidence about necessity over the measured horizon. Inspect discrepancies across reruns before using the geometry as a proof target.
4. Numerical checks: float64, explicit full Gaussian matrix, no new randomness after initialization. Compare small networks against independent maintained raw GD (<1e-10 absolute), reconstruct predictions from all prior readout increments (<1e-9), and check the per-step loss decomposition (<1e-9). Repeat the main calculation in a fresh output directory. If an assembly check fails repair and rerun. Budget: six pilot step sizes, at most 250 trajectories including replication, 4,096 neurons per layer, up to 48 steps on the selected mesh family, 30 minutes CPU wall time. The independent population calculation uses a separate small deterministic integration budget. No all-scale or infinite-time claim follows from this design.

Owner: lead handles dense experiment and interpretation. Scoped checks cover the maintained GD oracle, short population calculation, and coarse/fine proof formulation. No shared book or API edits.

After the exploratory eight-step crossing, use the remaining two runs to check 16 and 31 steps at exactly its terminal time, coupling seed 47 at width 4096. Freeze the nine coarse axial residuals rounded to hundredths, linearly interpolate them, and test a readout-energy estimate on both new meshes and the three other coarse seeds. This is a post hoc diagnostic.

## Observations on the original trained network

At unit label scale the initial loss is 50/3. The table reports loss divided by that initial value. Each row for width 4096 uses the same four seeds unless otherwise specified. These are actual simultaneous finite-width trajectories. All four width-4096 seeds and all eight additional width-512 and width-2048 validation trajectories first crossed 0.64 at step eight for d=3.6/17. All twelve first crossed 1/3 at step thirteen for d=0.15.

| Effective step | Updates | Effective time | Loss fraction at width 4096 |
|---:|---:|---:|---:|
| 0.6 | 6 | 3.60 | 0.7998–0.8314 |
| 3.6/17 | 8 | 1.6941 | 0.5432–0.5539 |
| (8×3.6/17)/16 | 16 | 1.6941 | 0.3954 (seed 47) |
| (8×3.6/17)/31 | 31 | 1.6941 | 0.3379 (seed 47) |
| 0.15 | 13 | 1.95 | 0.2547–0.2704 |
| 0.075 | 26 | 1.95 | 0.1868–0.1959 |
| 0.15 | 24 | 3.60 | 0.00103–0.00117 |
| 0.075 | 48 | 3.60 | 0.00099–0.00112 |

The pilot yielded no qualifying six-step mesh under the predeclared two-seed rule. The six-step fallback failed its endpoint test at both larger widths. Increasing the step can even reverse the effect of first-layer training. At width 2048 and time 3.6, holding the first layer fixed gave 0.570–0.590 at d=0.6 compared with 0.798–0.868 when all layers trained. At d=0.075, holding that same layer fixed gave 0.308–0.351 compared with 0.00102–0.00107 when all layers trained. Freezing both hidden layers on the fine mesh gave 0.914–0.921. The eight-step crossing also allows a rebound. At step eleven on that mesh the four width-4096 losses spanned 0.451–0.856. The wide fine-mesh terminal estimates agree closely, but at width 512 one d=0.15 run finished at about 0.263. No finite-width error rate or eventual loss guarantee is inferred.

Let p=y/√50. Writing v₁,v₂,v₃ for the columns of V at a given step, the target contrast Vp=(0.6v₁+0.8v₂−v₃)/√2 measures the response to the one linear relation among the inputs, Xp=0. At initialization its RMS was 0.107–0.110 across the four width-4096 seeds. After eight steps it was 0.660–0.679. For each seed the smallest cosine of the endpoint contrast with any earlier contrast was 0.866–0.875. The maximum transverse prediction through step eight was below 0.025 in units of the target norm. At the thirteen-step endpoint the contrast RMS was 0.886–0.903, and the minimum cosine was 0.836–0.850. A simple diagnostic retains the measured top contrast inner products Cᵢⱼ=⟨Vᵢp,Vⱼp⟩/n and computes the predicted axial fraction by the scalar recursion $\alpha_i=d\sum_{j<i}C_{ij}(1-\alpha_j)$, starting from α₀=0. The absolute error in the terminal axial fraction was below 0.00069 at step eight and 0.00079 at step thirteen. This calculation uses the trained features. The data identify which part of the history mattered over these windows. The [figure](../../data/generated/coarse-euler-response-geometry/geometry.png) shows per-step means and four-seed ranges at width 4096, and a cosine matrix for seed 47.

## A test for transferring a coarse residual curve to a finer mesh

Write Ψⱼ=Vⱼ/√n, aⱼ=wⱼ/√(50n) and eⱼ=(y−Fⱼ)/√50=p−Ψⱼᵀaⱼ. The exact readout update is aⱼ₊₁=aⱼ+dΨⱼeⱼ. On this same sequence of trained features prescribe scalar residuals gⱼ and set

$$
a_0^g=0,\qquad a_i^g=d\sum_{j<i}g_j\Psi_j p,\qquad r_i^g=p-\Psi_i^\top a_i^g,\qquad b_i=r_i^g-g_i p .
$$

The following deterministic inequality holds for any realized features in this model, at any width, when $0<d<2/3$.

$$
\frac{L_K}{L_0}\le
\left(\|r_K^g\|+\sqrt{\frac{3}{2-3d}}\sqrt{d\sum_{j<K}\|b_j\|^2}\right)^2 .
$$

Indeed, let zⱼ=aⱼ−aⱼᵍ and vⱼ=eⱼ−gⱼp=bⱼ−Ψⱼᵀzⱼ. The exact update is zⱼ₊₁=zⱼ+dΨⱼvⱼ. Each of the three columns of Ψⱼ has norm at most one. Expanding squared norms and completing the square gives

$$
\|z_{j+1}\|^2-\|z_j\|^2
\le d\big(2\langle b_j,v_j\rangle-(2-3d)\|v_j\|^2\big)
\le d\|b_j\|^2/(2-3d).
$$

Sum over the prefix and use eₖ=rₖᵍ−Ψₖᵀzₖ at its endpoint. The same argument permits Hilbert-space features normalized by population expectation. Equivalently, the finite-width inequality passes to probability limits at each fixed finite mesh whenever the program gives the indicated Gram limits. Adaptive features introduce no independence requirement.

For a fixed trial curve, the only feature quantities used are three components of one weighted sum at each time, d∑ⱼ<ᵢ gⱼ VᵢᵀVⱼp/n. An independent audit checked the inequality. Its evaluation on measured correlations is a finite-network diagnostic. The remaining mathematical obligation is to bound these sums on the Gaussian-conditioned population trajectory.

A trial obtained by rounding the eight-step axial residuals from seed 47 to hundredths gave knots (1,1,.99,.99,.97,.95,.91,.83,.74). Linear interpolation at the finer sample times gave a squared upper bound at the common endpoint of 0.458 for 16 updates and 0.429 for 31. On the three other eight-step seeds it gave at most 0.593. In a post hoc search we tested constant, linear and polynomial profiles. One convenient common choice was g(t)=1−t³/18 with t=jd on the listed prefixes. This curve uses no run-specific coefficients once chosen. The following are maxima over the tested seeds, with quantities rounded upward in the table.

| Updates through endpoint | Seeds, width 4096 | Measured terminal trial residual norm | Measured root accumulated squared defect | Bound on loss fraction |
|---:|---:|---:|---:|---:|
| 8 | 4 | 0.748 | 0.024 | 0.614 |
| 16 | 1 | 0.617 | 0.038 | 0.446 |
| 31 | 1 | 0.554 | 0.072 | 0.417 |
| 13 | 4 | 0.508 | 0.045 | 0.314 |

The direct one-third proof target is at d=0.15, K=13 on the original population trajectory. It suffices to prove ‖r₁₃ᵍ‖≤0.510 and (d∑ⱼ<₁₃‖bⱼ‖²)¹ᐟ²≤0.047. Their combination gives a loss fraction below one third. These two proposed ceilings have empirical support at width 4096. The quadratic inequality holds at every width. Both population ceilings remain open. The thirteen-step crossing and the eight-step mesh comparisons cover s=1. The implication to smaller step sizes would require corresponding population estimates on those meshes, and eventual fitting would additionally require control at later times. A cubic profile was chosen after comparing the data, so success on these runs is exploratory.

Separately, the [Gaussian calculation](population.md) determines the population Gram at initialization and encloses the first-step loss. For every s>0 the loss fraction at a fixed first step is independent of s because the initial prediction vanishes, only the readout moves and its update is linear in the labels. For instance effective step d=40 yields a fraction in [0.28853531,0.28853540]. The bounds on the two coefficients in that note also give a fraction below 0.032 at d=82. These are one-step results at those step sizes. The note derives the Gaussian-conditioned second update and gives an exploratory numerical evaluation for d=1.2.

## Reproduction

The training script stores predictions, per-block changes and forward/backward histories. The main run and fresh repeat gave byte-identical JSON. The small-width oracle checked all parameter blocks against the maintained gradient implementation, with maximum error below 1e−10. The source hashes and numerical environment are in run1/run.json and oracle/updates.json. The checkout base was 85a7e0bf23fc5bccd24fc9163e3642e4b9ae9247. The tests used CPU float64, Python 3.10.12, NumPy 1.26.4, SciPy 1.13.0 and three BLAS threads. Seeds are coupled across meshes at fixed width. Width is included in the random initialization seed. There are 120 training runs in each main execution, eight full-history replays and two additional matched meshes. Replicating a deterministic run supplies no additional independent seed.

From the checkout root use a fresh output directory for each experiment or history run. Analysis expects the directory names shown below.

```sh
export OPENBLAS_NUM_THREADS=3 OMP_NUM_THREADS=3
study=studies/coarse-euler-response-geometry
out=data/generated/coarse-euler-response-geometry
python3 -B "$study/experiment.py" "$out/run1"
python3 -B "$study/experiment.py" "$out/run2" --replicate
python3 -B "$study/history.py" "$out/history"
python3 -B "$study/history.py" "$out/history" --refine
python3 -B "$study/check_updates.py"
OPENBLAS_NUM_THREADS=1 python3 -B "$study/population_check.py" certificate
OPENBLAS_NUM_THREADS=1 python3 -B "$study/population_check.py" two-step
MPLCONFIGDIR=/tmp/pde-coarse-plot /home/amir/miniconda3/bin/python -B "$study/analyze.py"
```

## Continuation toward fitting

The unit-scale thirteen-step claim, the later-time guarantee for all scales, and the fixed-width-first convention are unchanged. The lead examined cancellation and the parameter bounds needed to exclude stalls. Three scoped approaches pursued a deterministic enclosure of trained Gaussian moments, direct Gaussian-conditioned evaluation at thirteen steps, and a computable criterion for fitting after a finite prefix. Their frozen results are linked below.

The stationary-point calculation identifies one percent of initial loss as a strategic threshold. Use two independent, preselected Gaussian quadrature designs (32,768 and 65,536 points per layer, seed pairs 18017/18018 and 19147/19148) through step 24 at effective step 0.15 and unit label scale. Compare the initial thirteen-step result to the previous quadrature and the endpoint to saved dense-network histories. Record the first one-percent crossing, the absolute endpoint error permitted to certify entry, and the smallest accepted query pivots at steps 13 and 24. Report an inconclusive numerical test if orthogonality/adjoint errors exceed 1e−8, or if the design estimates differ by more than 0.002 in endpoint loss fraction. Gate passage supplies a target for rigorous integration. Neither quadrature precision nor agreement proves the crossing. Two primary runs and an exact deterministic software repetition, no further training or parameter scan.

**Theoretical result.** Across all label scales there are exactly three non-fitting stationary predictions with all signs correct, namely \(s(3.5,3.5,-5)\), \(s(3,4.5,-4.5)\), and \(s(4,4,-4)\). Explicit width-four networks attain all three. At width \(n\ge3\) every such state is a strict saddle with at least \(n-2\) negative eigenvalues. The same calculation gives a width-independent gradient-or-negative-curvature alternative near bounded approximate stalls. In the correctly signed region with distinct output magnitudes the full prediction Jacobian has rank three. On compact subsets the least singular value is uniformly positive over all widths under bounds on first-layer and readout RMS and the middle operator norm. An explicit concentrating-readout example shows why a large measured feature contrast alone cannot extend the conclusion to arbitrary parameters. All derivations and parameter scalings are in [the geometric proof](output-rank.md). Stationarity, degenerating sequences and the mixed second variation were challenged separately by three scoped agents. The [direct width-four derivative check](check_saddles.py) found losses 0.01, 0.04 and 0.01 in pair order (12,13,23), gradient norms below \(3\cdot10^{-13}\), and four negative eigenvalues in each of the three examples. This check uses complex-step differentiation of an independently assembled gradient. The proof is internal to this study.

**Gaussian calculation.** The [two-step certified comparison](trained-proof.md) at \(s=1,d=0.15\) gives \(L_2/L_0\in[0.99214737,0.99223686]\) with both hidden layers trained, versus \([0.99297740,0.99297741]\) with them held fixed. The deterministic enclosure was rerun with GCC and identical compiler flags. Its [output](../../data/generated/coarse-euler-response-geometry/proof-recheck/trained.log) supplies a rigorous early test for further numerical evaluation. The [full finite Gaussian recursion](tp_history.md) identifies fixed-step population outputs, with a deterministic integration procedure in principle. Three numerical integrations gave step-thirteen loss fractions 0.2596–0.2609. Independently seeded step-24 evaluations with 32,768 and 65,536 points first fell below one percent at step 20 and ended at 0.001026 and 0.001044. Checks of the numerical basis and adjoint identities were within \(1.8\cdot10^{-15}\), and fresh deterministic repetitions reproduced the step-24 JSON byte for byte. Both sample designs passed the predeclared comparison. Gaussian integration error has not been enclosed beyond two updates. The larger design gave \(F_{24}\simeq(2.96650,3.93990,-4.78217)\). An absolute Euclidean error bound of 0.478 on this prediction would certify entry below one percent. The smallest forward query residual norm before normalization fell from 0.00189 at step 13 to \(1.84\cdot10^{-6}\) at step 24 on this design. The increased numerical sensitivity is a reason to allow rigorously bounded omission of very small query directions, as in the recursion proof.

**What would suffice for all later steps.** A [single-state attraction test](capture.md) bounds the full tangent variation on a ball by clipped moments obtained from a fixed prefix. Passing gives geometric contraction for every subsequent step within its step-size range. Four original dense paths at unit scale passed numerically at the first scheduled test at effective time 14.4, corresponding to step 96 at \(d=0.15\) or 192 at \(d=0.075\). These are floating-point finite-width checks, without a certified population entry bound. At step 24 on the width-512 path with \(d=0.15\), the observed residual exceeded the allowed value by a factor of over 16,000, despite a positive tangent Gram. The one-percent geometric result eliminates bounded first-order stalls with positive loss strictly below that level. It does not impose monotone loss, prevent an excursion to unbounded parameters, or ensure that initialized training enters or stays in that region for every fine mesh.

The first proof priority for this route is a direct Gaussian enclosure of entry below the one-percent threshold at \(s=1\), together with control of the subsequent parameter motion. A 13-step one-third crossing alone leaves all three explicit saddles below it. For the global claim, parameter escape, entry for all sufficiently small steps, and entry at arbitrary label scale remain open. Research did not change shared theory or start a supervisor schedule.

Reproduce the analytic-witness checks and the precommitted step-24 test from the checkout root as follows. Use a new output directory per training calculation.

~~~sh
study=studies/coarse-euler-response-geometry
out=data/generated/coarse-euler-response-geometry
OPENBLAS_NUM_THREADS=1 python3 -B "$study/check_saddles.py"
g++ -std=c++17 -O3 -ffp-contract=off "$study/trained_certificate.cpp" -o "$out/proof-recheck/trained-certificate"
"$out/proof-recheck/trained-certificate"
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/one_percent.py" "$out/one-percent-a"
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/one_percent.py" "$out/one-percent-b"
diff -qr "$out/one-percent-a" "$out/one-percent-b"
~~~

The [raw saddle check](../../data/generated/coarse-euler-response-geometry/proof-recheck/critical.json) and [step-24 calculation](../../data/generated/coarse-euler-response-geometry/one-percent-a/points65536.json) include measured values. The Gaussian run records numerical versions, seeds and the hash of its program. The one_percent.py driver has SHA-256 e1f4fbf033e129f0deaf0ed96413135b508e6a73fcd73ac86abe900f34ccf8e1. No repository commit or promotion was made.

## From one-percent entry to all later steps

The all-scale, fine-step population fitting conjecture is open. At unit scale and effective step 0.15 there is now a concrete route from the step-24 entry certificate to geometric fitting. An [exact normalized Euler recursion and curvature estimate](normalized-suffix.md) bounds the loss from 24 to 96 using a tangent-spectrum enclosure and third moments of the forward/backward responses. After the step-24 gate, spectrum in [1.15,6] and directional curvature at most 4 on those 72 updates imply a residual below 1.532e−6. Broad terminal moment estimates, given in the note, then guarantee residual contraction by at least the factor 0.925 in the sense of an upper bound at every later finite step. Neither entry nor these finite-window population inequalities have been certified.

Two [full Gaussian numerical designs](observable-transfer.md) pass the local attraction diagnostic at the scheduled checks from 72 onward. At step 96 they have factors of 165–181 of slack in residual capacity (approximately). Recomputing the history using normalized feature increments tests the mechanism proposed for verification. Across the suffix the measured curvature is at most 1.375, the tangent spectrum lies between 1.263 and 5.116, and the actual one-step residual factor is at most 0.811. These are float64 Gaussian integration estimates for the original training rule; numerical agreement with direct readout and a small basis defect do not bound error in a deterministic population expectation. The programs record design seeds and source hashes. Each primary direct and normalized design was run once; the curvature diagnostics replayed the same normalized paths, not new seeds.

**Entry certificate.** The [step-24 deterministic comparison](step24-witness.md) now reduces entry to a signed three-vector moment of norm at most 0.131 per node. Nodes 0–3 satisfy the bound. The new [outward-arithmetic certificate](node3_certificate.cpp) gives an upper bound 0.098194 at node 3 and was independently rebuilt. The present unsigned estimate at node 4 already spends 0.22595 on one readout term. The remaining test is the signed change of upper features applied to the label residual. The step-24 prediction itself still has no deterministic enclosure narrow enough to certify entry.

**Other routes checked.** The [finite-block signed-feature inequality](signed-hull.md) gives a necessary cancellation for a positive-loss plateau below one percent with sufficient Euler decrease: times with residual-signed lower-feature separation above an inverse-square-root threshold must have finite logarithmic weight. This allows intermittent recovery and growing readouts. Eight finite-width trajectories at scales 1 and 4 tested the obstruction; signed separation can decrease on the scale-four paths. The [tail analysis](tail-dynamics.md) gives finite-prefix full support and shows why survival of Gaussian tails alone is too weak. Two independent derivations remove the bound on first-layer RMS from a bounded-upper-parameters rank result; the [second derivation and remaining escape cases](relative-obstruction.md) give its scope. An [auxiliary trajectory after step 24](suffix.md) passes on four dense paths if the full middle matrix at entry can still be queried. Using only [the Gaussian queries from the prefix](prefix-population.md) gives a close numerical predictor but fails to certify the later parameter states. The doubly projected [terminal observable derivative](observable-transfer.md) identifies a smaller alternative error quantity, supported by a three-amplitude finite-width test.

**Current priority.** Certify the signed node-4 feature contraction and subsequent prefix before investing in further parameter-distance bounds. The relative Taylor argument identifies a quantitative positive target for later Gaussian moments once entry is controlled. A completed unit-scale one-mesh proof would still require separate work on refinement from initialization and on unrestricted fixed label scales. All research remains within this study; no changes to the established book or maintained code. The lead handled the signed hull, observable derivatives, full/normalized Gaussian replay, and synthesis. Scoped proof attempts handled the entry enclosure, capture comparison and the two static escape analyses. Reproduction commands, assumptions, run limits and raw files are linked from their respective notes.

## Step-24 certification update

Entry below one percent at unit scale and effective step 0.15 is open. A [fixed signed moment test](entry-block.md) now covers all 24 updates together. From the actual zero readout, an operator norm at most 0.071 for one specified matrix of cross-time top-layer moments would imply entry. The 65,536-point Gaussian design, evaluated with coefficients frozen on the separate 32,768-point design, gave 0.009836 rounded up. A rank argument proves that taking errors in absolute norm one neuron at a time cannot meet the threshold. This test targets the signed population expectations on the trained path.

The [Gaussian integration proof](endpoint-proof.md) bounds the entire contribution of quadrature on the two new Gaussian blocks at the last update to Euclidean prediction error by \(4\cdot10^{-9}\), uniformly for exact prefix expectations. The error allowance in the signed matrix test for these same two integrations is below \(3\cdot10^{-9}\). The [early signed calculation](signed-four.md) reduces the third-node defect bound to 0.041266 and bounds the actual fourth-step readout RMS by 0.631059. Two [full-horizon polynomial trials](entry-alternative.md) failed, including a verified obstruction from their omitted directions. These results are internal to this study. The outstanding certification is the signed average over the trained history through step 23.

## Trained target signal and the six-direction entry test

At unit scale and effective step \(0.15\), the third simultaneous update is now certified as the first that reduces initial loss by more than one percent. The bound is \(L_3/L_0<0.98959\). The mean square of the top feature combination \(3v_1+4v_2-5v_3\) rises by at least 21% at step two and remains strictly above initialization at step three. This is a deterministic statement about the original population trajectory. [Loss proof](analytic-fit-nov23.md) · [Sharper directional bound and persistence](late-cert-nov23.md)

The step-24 objective \(L_{24}/L_0<0.01\) is open. A six-direction approximation retained the numerical crossing after recomputing the two trained layers from initialization on separate designs. An exact rational test shows that the discarded-direction error estimate based on a uniform absolute Laplacian exceeds the available signed-moment budget even at the zero Gaussian row of each frozen model. The unresolved estimate must account for averaging or otherwise control the endpoint with the training coefficients allowed to change. [Derivation, diagnostics, evidence and reproduction](correlated-fields.md)
