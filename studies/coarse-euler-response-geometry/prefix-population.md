# Projected continuation of the step-24 Gaussian law

At label scale one and effective step 0.15, replay the Gaussian query recursion through step 24 on 8,192 and 32,768 Sobol points per row law using the stored seed pair 18017/18018. The smaller design is nested in the larger. Freeze exactly the available forward and backward query spans. In particular, the step-24 endpoint in the original program has no backward query; no new innovation is added to fill it. Continue the two nonlinear row laws for 72 auxiliary updates using the projected middle matrix and the retained middle displacement from the suffix study. Use absolute SVD cutoff 1e-14.

Record the projected residual, three tangent eigenvalues, the two projection tails, quadratic output error budget, and Gaussian-compatible contraction budgets at every auxiliary node. Distinguish attraction at a projected-model state, attraction at a lifted state, and attraction of the true continuation from the step-24 Gaussian state. Use the high-probability Gaussian initial operator bound 6, the prefix Gram formula for the trained perturbation, clipping level 48, and the sum of absolute readout increments. Stop a distance recurrence once its bound exceeds 0.01. The prefix must reproduce the stored 32,768-row predictions to 1e-9 at every node, have orthogonality and adjoint errors below 1e-8, and reconstruct the starting prediction within 1e-9 on both designs. Run two primary designs with one deterministic replay if feasible. A passing numerical test on the quadrature remains subject to integration error.

## Construction and checks

Use two row spaces with inner product given by the normalized quadrature sum. Let $P$ project onto the observed lower queries to the initial Gaussian matrix $W_0$ and $P_b$ onto the observed upper queries to $W_0^\top$. If $W_c$ is the middle matrix at $K=24$, its trained change is a sum of outer products of observed upper and lower columns. Thus
$$
 \widehat W_c=W_cP+P_bW_c(I-P),\qquad W_c-\widehat W_c=(I-P_b)W_0(I-P).
$$
The first projection has rank 72 and the second rank 69 on both quadratures. The stored Gaussian program supplies an image for each orthonormal query direction. Adding the known trained outer products to these images gives every action of $\widehat W_c$ and its transpose used in the continuation. The terminal step in the original program evaluates its three outputs, so the last upper adjoints are unqueried. At auxiliary step zero the lower projection error is below $5.2\,10^{-16}$ RMS, while the largest upper adjoint projection errors are $9.90\,10^{-5}$ and $1.55\,10^{-4}$ on the smaller and larger designs. Both runs retain this discrepancy.

For each auxiliary step evolve the lower preactivations and readout by the simultaneous Euler update evaluated with $\widehat W_c$ plus the auxiliary middle displacement. Update that displacement by its three ordinary rank-one increments and retain its singular values at least $10^{-14}$. It attained rank 13 on both designs. The calculation uses two quadrature row laws throughout. The number of quadrature points is an integration resolution. The calculation never constructs a dense random network of that width.

The 32,768-row replay reproduced all 25 saved Gaussian-program prediction vectors exactly in float64. Adjoint and orthogonality checks were within $1.2\,10^{-15}$ on both designs. The smaller design is the same Sobol scramble restricted to its initial points. Agreement between the two resolutions does not enclose the integral. The complete two-design execution was reproduced byte for byte.

## Terminal prediction and attraction budgets

At $K+72=96$ the following are estimates for the projected continuation. The tangent spectrum is that of $JJ^\top$ in the original simultaneous-training metric, evaluated at the projected model's state. The residual is the Euclidean norm in the three output coordinates.

| Quadrature points per layer | Projected terminal residual | Projected tangent eigenvalues | First projected-model ball pass after $K$ | Terminal projected residual capacity | Terminal projected contraction factor |
|---:|---:|---|---:|---:|---:|
| 8,192 | $5.535\,10^{-8}$ | 1.26296, 3.22783, 5.03094 | 41 | $4.604\,10^{-5}$ | 0.89684 |
| 32,768 | $5.071\,10^{-8}$ | 1.26973, 3.26314, 5.03317 | 40 | $4.657\,10^{-5}$ | 0.89564 |

The projected ball is centered on a state whose middle matrix is $\widehat W_c$ plus the retained displacement. The derivative bounds use the finite-rank operator norm of $\widehat W_c$ (4.480 and 4.474), the readout supremum upper bound from the prefix and auxiliary residual sums, and the clipped adjoint tail. This tests the implications of starting ordinary, untruncated simultaneous training at that projected state. It does not identify such a state with the original trajectory.

To lift the same auxiliary parameters to the original network retain the full $W_c$ plus the same displacement. Use $M_0=6$ for the Gaussian complement, $M=6+\|W_c-W_0\|_F+\|W-W_c\|$ for the full middle operator bound, and the first-order tangent and quadratic output bounds from [the two-sided projection calculation](suffix.md). The trained Frobenius norms from the prefix correlations were 3.334 and 3.328. The comparisons in the following table are at the final node.

| Quadrature points | Normalized omitted lower column, largest RMS | Omitted upper adjoint, largest RMS | Upper bound on output difference at fixed parameters | Lower bound on lifted tangent's smallest singular value | Lifted residual ceiling | Best tested lifted residual capacity at zero distance |
|---:|---:|---:|---:|---:|---:|---:|
| 8,192 | $7.86\,10^{-5}$ | $5.46\,10^{-3}$ | $5.76\,10^{-6}$ | 0.9660 | $5.81\,10^{-6}$ | $1.571\,10^{-7}$ |
| 32,768 | $8.76\,10^{-5}$ | $6.86\,10^{-3}$ | $7.83\,10^{-6}$ | 0.9403 | $7.88\,10^{-6}$ | 0 |

The smaller-design lifted test misses even at zero parameter distance by a factor of 36.98. On the larger design the attraction rate lower bound is already negative at the smallest trial radius $10^{-8}$ and decreases thereafter. The fixed-parameter lower bound on the smallest singular value stays positive. The larger-design upper bound on the Jacobian change from the omitted matrix is 0.18651, and the uncertainty in the lifted adjoint enters the derivative-variation bound. A positive instantaneous singular-value margin alone cannot certify a neighborhood. The measured clipped tails of the projected adjoints are zero in both quadratures. Rigorous Gaussian use requires a bound on the population tails, including their change on lifting.

The true-trajectory comparison fails before either terminal test. At the third auxiliary update the propagated distance upper bound exceeded 0.01 on both designs, reaching 0.0785 and 0.1557. Even discarding stability amplification, the accumulated gradient-error bounds through the final node were 0.00456 and 0.00649. The corresponding accumulated bounds from the quadratic output errors were 0.000124 and 0.000171. These are upper bounds that fail a sufficient test. The true Gaussian training residual beyond the prescribed prefix was never observed. The experiment supplies a finite Gaussian target with a stable projected spectrum and quantifies the missing transfer bound. It establishes neither rigorous population entry nor all-time fitting for the original model.

From the repository root, use new directories for both executions.

```sh
study=studies/coarse-euler-response-geometry
out=data/generated/coarse-euler-response-geometry/prefix-population
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/prefix_population.py" "$out/run1"
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/prefix_population.py" "$out/run2"
diff -qr "$out/run1" "$out/run2"
```

The [larger quadrature output](../../data/generated/coarse-euler-response-geometry/prefix-population/run1/points32768.json) and [smaller quadrature output](../../data/generated/coarse-euler-response-geometry/prefix-population/run1/points8192.json) contain the predictions, spectra, tail estimates, and radius tests at every auxiliary step.

### A sharper terminal budget from the angle between gradient rows

There is a positive lifted-neighborhood budget on both numerical designs, even with the Gaussian-compatible global operator bounds above, if one estimates the signed residual change directly. This is a post hoc evaluation using only the stored scalars. It still misses the terminal residual ceiling.

Let $s>0,S>0$ lower- and upper-bound the extreme singular values of the exact Jacobian at the lifted center, and let $\delta$ bound the Jacobian variation on a radius-$R$ ball. On a contained Euler segment let $J$ be the starting Jacobian, $\bar J$ the segment average, and $J_c$ the center Jacobian. For a unit output direction $e$ the vectors $v=J^\top e$ and $w=\bar J^\top e$ both lie within $\delta$ of $z=J_c^\top e$. Write $a=\|z\|\ge s$ and $t=\|v\|$. If $s\ge2\delta>0$, then
$$
 \frac{v^\top w}{t^2}\ge
 \frac12 + \frac{a^2-\delta^2}{2t^2}-\frac{\delta}{t}
 \ge \frac{a-\delta}{a+\delta}\ge\frac{s-\delta}{s+\delta}.
$$
Indeed $2v^\top z\ge a^2+t^2-\delta^2$ and $v^\top(w-z)\ge-\delta t$. The middle expression decreases over the allowed $0<t\le a+\delta$ because $\delta(a+\delta)\le a^2-\delta^2$. At $t=a+\delta$ it has the stated value. For $\delta=0$ the ratio equals one. Expanding the squared norm of $e-d\bar J J^\top e$ now gives a residual norm contraction factor at most $1-d\alpha$ whenever the quantity
$$
 \alpha=\tfrac12(s-\delta)^2
       \left[\frac{2(s-\delta)}{s+\delta}-d(S+\delta)^2\right]
$$
is positive. Here $\|\bar J v\|\le(S+\delta)t$, $t\ge s-\delta$, and $\sqrt{1-x}\le1-x/2$ for $0\le x\le1$. As in the previous ball test, the maximum residual sufficient for all-future containment from the lifted center is $R\alpha/(S+\delta)$.

For reproducibility, on each saved design let $C_0$ be the stored readout supremum bound at step 24 and $M_0'=6+\|W_c-W_0\|_F$. Along the auxiliary residuals set $M_{i+1}'=M_i'+dC_i\|\widehat r_i\|_1$ and $C_{i+1}=C_i+d\|\widehat r_i\|_1$. The first recurrence bounds the displacement norm by the sum of the pre-truncation rank-three increment bounds; truncation never increases the preceding sum. At the final node put $M=M_{72}'$, $C=C_{72}$ and $G=LC$. In the derivative matrix in [the row bound](suffix.md) use $H=\sqrt G M, Q_R=1, U=48L, \|b\|_n\le C, B_R=R(1+GM+G)$. If its largest eigenvalue is $h_R$, take $\delta=\sqrt3 R h_R+j+\|T_{\widehat u}\|_2$, where $j$ is the stored change bound on the lifted tangent and $T_{\widehat u}$ is the vector of three projected clipped tails. The bound follows because $j$ dominates the Euclidean norm of the three adjoint-error bounds $a_u$. Use the stored lifted singular-value bounds for $s,S$.

For 8,192 points, $R=7.69\,10^{-6}$ gives $\delta<0.215$, $\alpha>0.069$, and capacity $2.04\,10^{-7}$. For 32,768 points, $R=5.40\,10^{-6}$ gives $\delta<0.227$, $\alpha>0.041$, and capacity $8.53\,10^{-8}$. The lifted residual ceilings still exceed these capacities by factors of approximately 28.4 and 92.3. Thus the zero in the larger design's first table of lifted capacities is particular to its residual-map estimate. The sharper estimate distinguishes existence of a neighborhood with a positive contraction margin from a neighborhood large enough to capture the lifted or true trajectory.
