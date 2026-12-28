# Direct bounds for entry on the original 24-step mesh

This continuation targets only the population squared loss at step 24 on the original unit-scale, two-tanh, three-example problem with effective step 0.15. The primary success criterion is a deterministic bound strictly below one percent. A finite-dimensional approximation or a passing sampled population moment is a diagnostic.

## Comparison fixed before evaluation

Use the two archived normalized Gaussian recursions to test whether deterministic prefix bounds can bypass the equal 0.131 accuracy requirement at early nodes. Use prefixes ending at steps 4 through 13, the certified step-two/three moment inputs, and the readout energy inequality with the universal three-feature bound. For each prefix use the true per-step normalized residual responses on the remaining steps, and find the largest common allowable response error for reaching one percent under the deterministic prefix ceiling. Check agreement of the two designs, positivity of the response allowance, and the product identity. This is a post hoc diagnostic using the two existing trajectories. No training runs are needed. A positive allowance proves only that this comparison is viable on the numerical designs. Attempt tighter deterministic prefix bounds from the simultaneous updates if the early estimates consume much of the margin. Run an additional Gaussian diagnostic with the two existing seeds only if needed to quantify the rigorous signed single-step gain formula. Preserve original model and width-first fixed finite step count throughout.

Before the two additional replays, also test an exact backward calculation for the readout from each cut. At step 24 transport the three terminal feature columns backward with each actual readout update. Compare the sum of the transported target contributions with the target, allowing an arbitrary cut readout with its unconditional RMS ceiling. This tests whether the terminal features forget enough about the earlier readout to remove its individual defect estimates. Report every cut from 4 to 13 whether it passes or fails. Compare the exact four signed curvature terms, their separate norms and their RMS majorants on these same two paths.

For a direct attempt to enclose the remaining trained-feature test, freeze its 20 backward coefficient matrices by rounding the 32,768-point original ordinary Gaussian design to four decimals. Hold these rational matrices fixed on the 65,536-point ordinary design. Compute the true sufficient signed moment expressions and compare them with bounds using pointwise absolute row errors before integration. The latter would permit a certificate from feature proximity without signed quadrature if it passes. Record both outcomes and the rigorous budget on the underlying true moments. Independently cross-check that perfect empirical coefficients reproduce the earlier backward identity. Keep the same seeds, program, scale and mesh.

The cut-four identity shows that starting the backwards test at zero eliminates the unknown cut readout altogether. Extend the same four-decimal frozen matrix construction to all 24 steps on the same two designs. Check whether the original zero initialization turns entry into one strict bound on a signed, explicitly given matrix of history moments. Compare its sufficient radius to the held-out computed value and verify the identity on each design.

## A single signed test for the terminal prediction

Take \(X=[e_1,e_2,(3/5,4/5)^\top]\), \(y=(3,4,-5)^\top\), two trained tanh layers, canonical Gaussian initialization, zero readout and effective simultaneous step \(d=3/20\). Write \(V_k\) for the map from three coefficients to their linear combination of the three trained top-layer responses at step \(k\). Its adjoint uses the population neuron inner product. The prediction, residual and readout satisfy \(F_k=V_k^*w_k\), \(r_k=y-F_k\), and \(w_{k+1}=w_k+d V_k r_k\). For squared training loss, \(L_{24}/L_0=\|r_{24}\|^2/50\). Each population statement below concerns the original finite 24-step Gaussian program.

Fix the matrices \(C_0,\ldots,C_{23}\) given by the [integer table](../../data/generated/coarse-euler-response-geometry/entry-adjoint-zero.json) divided by 10,000. Define
\[
 U_k=V_{24}-d\sum_{j=k}^{23} V_j C_j,\qquad
 D_k=V_k^*U_{k+1}-C_k.
\]
Stack the \(D_k\) vertically into a \(72\)-by-three matrix \(D\). Its entries are signed cross-time feature moments on the trained path combined with fixed rational coefficients.

**A population bound \(\|D\|_{\rm op}\le0.071\) would prove \(L_{24}/L_0<0.01\).** Indeed,
\[
 U_{k+1}^*w_{k+1}-U_k^*w_k
 =dC_k^\top F_k+d(V_k^*U_{k+1})^\top r_k
 =dC_k^\top y+dD_k^\top r_k.
\]
Summing uses \(w_0=0\) and \(U_{24}=V_{24}\). Thus \(F_{24}=b+d\sum D_k^\top r_k\) with the rational vector \(b=d\sum C_k^\top y=(2.966700,3.941505,-4.783710)^\top\). Integer arithmetic gives \(\|b-y\|^2=410495353/8000000000\). Since \(\|V_k\|_{\rm op}^2\le3\), the readout update gives
\[
 \|w_{k+1}\|^2-\|w_k\|^2
 \le 2d\,y^\top r_k-d(2-3d)\|r_k\|^2 .
\]
Summing and using Cauchy–Schwarz yields \(d(\sum_{k=0}^{23}\|r_k\|^2)^{1/2}\le 2d\sqrt{24\cdot 50}/(2-3d)<6.71\). Hence \(\|r_{24}\|\le0.22653+6.71\|D\|_{\rm op}\), and \(0.22653+6.71(0.071)=0.70294<1/\sqrt2\). Both identities hold at each width with empirical row inner products.

## Attempt to enclose the signed moment

Transporting the terminal features backwards on the 32,768-point integration design and rounding each transport coefficient to four decimals gives the fixed matrices. The same rational matrices were tested on a separate 65,536-point design. The resulting norms of \(D\) were below 0.000305 and 0.009836 on the respective designs. The second value is a factor of 7.2 below the sufficient ceiling. Reconstructing the predictions from the identity had numerical error below \(9\cdot10^{-15}\). The designs approximate the history moments in the training law as well as the final averages. The population value of \(D\) remains unenclosed.

A repeat using two BLAS threads reproduced the rounded coefficients exactly and the scalar diagnostics within \(10^{-10}\). On the held-out design the largest individual block discrepancy was \(0.00408\) rounded up, at \(k=23\), followed by steps 22 and 21. That block is simply \(V_{23}^*V_{24}-C_{23}\). A common certified ceiling of \(0.0144\) on each of the 24 block norms would suffice because \(0.0144\sqrt{24}<0.071\). This gives a specific first test for validated integration of the trained prefix.

An exact obstruction explains which cancellation matters. Write \(M=10000C_{23}\). The leading two-dimensional principal block of \(M^\top M-4000^2 I\) has upper-left entry 32510081 and determinant 128978451877069. Both are positive. Thus \(C_{23}\) stretches every unit vector in the span of the first two coordinate axes by more than 0.4. Each neuron row contributes the rank-one matrix \(v_{23}^\top v_{24}\) to the last cross moment. This outer product has a unit null vector on the same plane. Its difference from \(C_{23}\) consequently has operator norm greater than 0.4 on *every row*. The argument still holds if \(v_{24}\) is averaged over new Gaussian noise while \(v_{23}\) is fixed. Moving the norm inside the expectation cannot certify 0.071, at any integration resolution. Averaging signed matrices over the variation in the trained features is essential to this particular certificate.

The [last-update proof](endpoint-proof.md) gives a deterministic integration rule whose Euclidean error contribution from both new Gaussian blocks is below \(4\cdot10^{-9}\) for exact earlier expectations. This is a uniform bound without a smallness assumption on those blocks. The [source-row calculation](endpoint-proof-source.md) reduces the earlier source integration to at most 46 independent scalar normals. The earlier target integration can use up to 69. Two [full-horizon cubic polynomial trials](entry-alternative.md) failed to supply enclosures on those earlier laws. Both frozen endpoint residuals exceed 7.69. Their failure leaves the true trajectory open.

The same scalar integration bound controls the final update throughout the matrix test. In each entry of \(V_k^* V_{24}\), replace the readout weight in the last-update proof by the corresponding scalar component of \(v_k\), which is prefix-measurable with RMS at most one. Its scalar error is bounded by \([430+d\sqrt2(300)+3(2/(3\sqrt3))+1]\,4\cdot10^{-13}\). The rest of \(D_k\) uses only features through step 23. Taking a Frobenius bound over \(24\cdot9\) entries changes \(\|D\|_{\rm op}\) by less than \(3\cdot10^{-9}\) when the earlier expectations are exact. This calculation isolates the outstanding precision requirement in the earlier trained history.

## Comparisons starting from four updates

The certified initial top Gram gives \(\|V_0y\|<0.77\) and \(\|V_0\|_{\rm op}<0.68\). Earlier [outward enclosures](step24-witness.md) give \(\|F_2\|<0.029,\ \|F_3\|<0.151,\ \|w_2\|<0.229603\), and \(\|V_j-V_0\|_{\rm op}\le\delta_j\) with \(\delta_2=0.039244,\delta_3=0.270135\). The latter follows from the preceding two upper preactivation differences and the Lipschitz bound on tanh. The readout increment at either step has norm at most \(d[0.77+\delta_j\sqrt{50}+(0.68+\delta_j)\|F_j\|]\). Substitution gives \(\|w_3\|<0.390\) and \(\|w_4\|<0.814\). The [signed enclosure](signed-four.md) improves the latter to 0.631059. The auxiliary tests used the looser 0.82. Completing the square in the readout energy inequality gives \(\|w_{k+1}\|^2-\|w_k\|^2\le d\|y\|^2/(2-3d)=150/31\). Along with \(|F_{k,a}|\le\|w_k\|\), this gives a rigorous starting residual ceiling at each cut.

In particular \(\|r_4\|/\sqrt{50}<1.20\). On steps 4–9, 10–13 and 14–23, respective upper bounds \(1.02,0.90,0.80\) on the single-step residual norm ratios would suffice by multiplication. Their product, counting every step and multiplying by 1.20, is below 0.09521. On the two numerical designs the three maxima lay below 0.992, 0.890 and 0.791. An exactly zero residual is a fixed solution. A common additive error allowance on the normalized response in the original product test was positive at each cut 4–10 on both designs. At cuts 11–13 the universal starting ceiling already exhausted the budget.

The [normalized response identity](normalized-suffix.md) splits into its tangent response and four signed terms. The program checks the sum against the exact update. Over steps 4–23, taking norms of the four signed vector averages individually gives a product of single-step majorants below 0.0434 on both designs. Taking absolute scalar and RMS majorants before averaging gives products above 0.130, exceeding the available \(0.1/1.20\).

Backward transport through the exact readout maps \(I-dV_i V_i^*\) allowed arbitrary cut-four readouts with RMS at most 0.82 to pass the endpoint test on each numerical design, keeping the original feature path fixed. With the corresponding universal cut ceilings every later tested cut 5–13 failed on both designs. The [four-decimal test from step four](../../data/generated/coarse-euler-response-geometry/entry-adjoint.json) gave an endpoint majorant below 0.529 on the independent ordinary Gaussian design. The cut-zero proof above eliminates this unknown starting readout altogether.

The [8,192-point normalized design](../../data/generated/coarse-euler-response-geometry/entry-block-8192.json) and [16,384-point design](../../data/generated/coarse-euler-response-geometry/entry-block-16384.json) give each cut and its allowance. From the checkout root, the normalized replay needs an output directory containing the matching archived normalized-curvature JSON.

~~~sh
study=studies/coarse-euler-response-geometry
out=data/generated/coarse-euler-response-geometry
OPENBLAS_NUM_THREADS=2 python3 -B "$study/entry-block.py" "$out/replay-entry-8192.json" 13
OPENBLAS_NUM_THREADS=2 python3 -B "$study/entry-block.py" "$out/replay-entry-16384.json" 14
OPENBLAS_NUM_THREADS=3 python3 -B "$study/entry-adjoint.py" /tmp/pde-entry-from-four.json 4
OPENBLAS_NUM_THREADS=3 python3 -B "$study/entry-adjoint.py" /tmp/pde-entry-from-zero.json 0
~~~
