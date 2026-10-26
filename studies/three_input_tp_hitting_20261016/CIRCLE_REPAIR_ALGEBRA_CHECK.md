# Static algebra check of the weighted population integrator

## Scope and verdict

Internal, reused-context review by a non-author; not blind and not a promotion
review. This is a static code/algebra check, not a numerical convergence check.
No experiments or experimental outputs were inspected for this review.

Reviewed sources:

- `CIRCLE_POPULATION_WEIGHTED.py`, SHA256
  `b76c1c95333ddc60258dc9f46170d1fa9f4b4823ebe02d586413abd6b89d547c`.
- Preserved baseline `CIRCLE_POPULATION_QMC.py`, SHA256
  `5c3505f5fcffa48de5ee53de237d10dd13a4c3a0e517f495972d471bef625843`.
- Exact helper `CIRCLE_GRID_EXACT.py`, SHA256
  `0e239308cf4e955cab12e0abfbc2e9fd5333b13d48f3576acec9e568141b3485`.
- Previously assigned population source
  `../three_input_explicit_tp_geometry_20261016/RESULT.md`, SHA256
  `d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc`.

Verdict: the reviewed weighting, exact-prefix anchors, covariance extension,
formal derivative indices, and newest-innovation integration are algebraically
consistent with the population recurrence. Reporting caveats appear below.
This verdict is restricted to the listed hashes; it does not certify later
edits, quadrature convergence, or a hitting claim.

## Model and checks

The model has three unit inputs and two width-\(n\) quadratic hidden layers:
\(z_1=Ax\), \(h_1=\phi(z_1)\), \(z_2=Wh_1\), \(h_2=\phi(z_2)\),
and \(f=w^\top h_2/n\), with \(\phi(z)=z^2/\sqrt3\) componentwise.
Initialization has independent \(A_{ij}\sim N(0,1)\),
\(W_{ij}\sim N(0,1/n)\), and \(w=0\). The loss is
\(\mathcal L_k=\frac13\sum_{a=1}^3(f_{a,k}-y_a)^2\), and simultaneous
Euler block mobilities are \((n,1,n)\). The physical step is
\(h>0\); the population update coefficient is \(\tau=2h/3\). Integration
nodes represent Gaussian population expectations, not finite-width neurons.

1. **Weights and population orientation.** For target Gaussian density
   \(p\), equal-mixture proposal density \(q\), and total node count \(N\),
   mixture weights are \(p(z_i)/(Nq(z_i))\), without self-normalization.
   Radial weights use the normalized gamma law for half the squared Gaussian
   radius. Block-radial sampling applies that construction only to the initial
   Gaussian block and leaves the remaining independent coordinates Gaussian.
   Whole-vector antipodal pairing preserves the target measure. Forward
   source Grams use lower-population weights; reverse source Grams use
   upper-population weights. Population responses, pairings, and predictions
   use the corresponding weights. The remaining unweighted mean is the loss
   average over the three data points.

2. **Weighted regression and preserved historical covariance.** Write \(F\)
   for the matrix of historical input fields, \(G\) for the new input fields,
   and \(D\) for the diagonal matrix of positive integration weights. The
   normalized rectangular SVD computes the weighted regression coefficients
   \(A\), with residual \(R=G-FA\) and residual Gram \(Q=R^\top D R\).
   If \(K\) is the covariance already used to generate the historical
   Gaussian sources, the new joint covariance is

   \[
   \begin{pmatrix}
   K & KA\\
   A^\top K & A^\top KA+Q
   \end{pmatrix}.
   \]

   This is precisely the covariance of the old Gaussian sources together
   with their regression mean plus an independent innovation of covariance
   \(Q\). It preserves \(K\) and is positive semidefinite when \(K,Q\) are.
   After anchoring, it is intentionally not the raw weighted Gram of
   \((F,G)\). It is a control-variate covariance approximation: agreement
   with the intended population Gram requires convergence of the moment
   estimates. This review establishes no such convergence rate or bound.

3. **Exact-prefix anchors.** The initial upper covariance is
   \(S_{ab}=(1+2C_{ab}^2)/3\), where \(C_{ab}=x_a^\top x_b\). The first
   reverse covariance is three times the helper's returned covariance,
   because that helper uses \(T_1/\sqrt3\), whereas the history stores
   \(T_1\). The second upper cross/new covariance blocks, the first reverse
   response, the second forward correction, and predictions \(f_1,f_2\)
   have the correct scales and orientations. For an anchored cross block
   \(B\) and new covariance \(D_{\rm new}\), the code uses
   \(A=K^{-1}B\) and innovation covariance
   \(D_{\rm new}-A^\top B\), as required.

4. **Formal derivatives and innovation factors.** Forward-source times are
   \(0,2,3,\ldots\), since the unchanged step-one forward query is cached.
   Reverse-source times are \(1,2,3,\ldots\). The Jacobian slices follow
   these indices correctly. Gaussian regression coefficients and population
   moment coefficients remain fixed in named-source derivatives; the
   Gaussian sampler is not differentiated. The unanchored innovation root
   comes from the rectangular SVD of \(D^{1/2}R\), retaining every computed
   singular value. Singular innovations are allowed; this does not remove
   the separate historical-input rank gate.

5. **Newest-upper-innovation integration.** At update \(k\ge2\), write
   \(z_{2,k}=m_k+\eta_k\), where \(m_k\) includes all historical correction
   terms and \(\eta_k\) is independent of the older upper sources, with
   covariance \(Q_k\). The readout \(w_k\) depends only on those older
   sources. Therefore its conditional output integrand is exactly
   \(w_k(m_k^2+\operatorname{diag}Q_k)/\sqrt3\), componentwise.
   The code applies this identity only to prediction integration and retains
   sampled fields and formal Jacobians for future updates. The restriction
   \(k\ge2\) is necessary: at update one the readout depends on the initial
   upper Gaussian source.

## Reporting caveats in the reviewed version

- `--compare-exact-two` compares the replaced exact-prefix predictions with
  the same helper. Its passing tolerance flags are not independent evidence
  of quadrature accuracy. Independent step-three comparisons and the planned
  later-step acceptance checks remain necessary.
- `unanchored_prediction_quadrature` records prediction before output
  replacement, but its underlying source state already uses exact anchors.
  It is not the prediction of the original unanchored integrator.
- Innovation metadata always says `weighted_rectangular_svd`, including
  anchored covariance blocks that are actually factored by eigendecomposition.

These reporting issues do not alter the checked algebra, but must not be
used to overstate the independence or accuracy of numerical validation.

## Optional stopping at a first hit

Optional first-hit stopping is appropriate for this study: a later rebound
does not erase an earlier hit. It must leave every Euler update and every
coefficient before the hit unchanged. After recording a candidate hitting
prediction, the implementation may omit its reverse call, which is needed
only for a future update.

A quadrature-based candidate hit is not automatically an accepted hit.
The same threshold margin, covariance/finite-value checks, independent
refinement and replication requirements must still apply. Reproductions
must cover the candidate hitting prefix; prescribed independent step-three
calibration controls must not be bypassed by this option. A stopped pilot
should report a candidate-hit stop reason and its actual horizon, not claim
completion of the requested longer trajectory. If validation fails, the
case remains inconclusive and needs continuation or recomputation rather
than being counted as successful.

No stopping option was implemented or tested as part of this review.

## Additional static review: newest-block conditional moments

This separate, reused-context review covers only the diff of
`CIRCLE_POPULATION_CONDITIONAL.py`, SHA256
`63967cfb480b68bcc8155b232fd1a3b32b5081388e7f4fbcbb928ff3664c7f18`,
against `CIRCLE_POPULATION_WEIGHTED.py`, SHA256
`d7ef984945553d0e0c25dd1e98a28686b48107d056f6890536069f657dfbede9`.
It does not change the hash scope of the earlier review. No experimental
outputs or numerical runs were used. Verdict: no substantive algebraic
defect found in this diff, for the reasons below.

### Lower conditional moments and formal derivatives

At the update from time \(k-1\) to time \(k\), with \(k\ge2\), let
\(z=z_{1,k-1}\), \(r=f_{k-1}-y\), and
\(L_{ab}=-(2\tau/\sqrt3)C_{ab}r_b\). Write the lower backward field as
\(B=m_B+\xi\), where \(m_B\) contains its conditional Gaussian mean and
all historical corrections, and the newest reverse innovation \(\xi\)
has covariance \(Q\). Conditional on older lower sources, define

\[
\mu=z+L(z\odot m_B),\qquad
V=L\operatorname{diag}(z)Q\operatorname{diag}(z)L^\top.
\]

Then \(z_{1,k}=\mu+L\operatorname{diag}(z)\xi\). For the lower feature
\(H_a=z_{1,k,a}^2/\sqrt3\), Gaussian second and fourth moments give

\[
\mathbb E[H_a\mid\mathrm{old}]=\frac{\mu_a^2+V_{aa}}{\sqrt3},\qquad
\operatorname{Cov}(H_a,H_b\mid\mathrm{old})
=\frac{4\mu_a\mu_bV_{ab}+2V_{ab}^2}{3}.
\]

For a named-source coordinate \(d\), write \(Jz_{a,d}\) and
\(JB_{a,d}\) for the formal derivatives of the original, unconditioned
fields. Both \(z,Jz,JB\) are independent of this newest innovation.
In particular, \(JB\) is an identity contribution from the new named
source plus derivatives of older feature fields, not a derivative of
\(m_B\). The conditional mean of the updated formal derivative is

\[
\overline J_{a,d}=Jz_{a,d}
+\sum_bL_{ab}\bigl(Jz_{b,d}m_{B,b}+z_bJB_{b,d}\bigr).
\]

Its random part is \(\sum_bL_{ab}Jz_{b,d}\xi_b\). Consequently

\[
\mathbb E[JH_{a,d}\mid\mathrm{old}]
=\frac2{\sqrt3}\left(
\mu_a\overline J_{a,d}
+\sum_{b,c}L_{ab}z_bQ_{bc}L_{ac}Jz_{c,d}\right).
\]

The implementation's `covariance_z_jz` contraction has exactly these
indices and factors. It takes the formal derivative before conditioning;
it does not add derivatives of the Gaussian regression mean or covariance.

### Historical independence and source extension

When generating the new forward source at time \(k\), the historical lower
inputs \(H_{1,j}\), \(j\le k-1\), depend on reverse innovations only
through time \(k-2\). They are therefore independent of the integrated
innovation of \(T_{k-1}\). The previous lower state is likewise independent;
its Jacobian is padded with zeros on the newest source axes. When generating
the new reverse source at time \(k\ge2\), historical upper inputs
\(\Delta_{2,j}\), \(j\le k-1\), depend only on earlier upper innovations,
not the new innovation of \(G_k\). These facts justify replacing only the
new field by its conditional mean in historical pairings and regressions.

More explicitly, let \(Y\) be the new input field, \(m\) its rowwise
conditional mean, and \(\overline\Sigma\) the positive-weight average of
its conditional covariance. With historical input matrix \(F\), regression
coefficients \(A\), and weight matrix \(D\), the new residual covariance is

\[
Q_{\mathrm{new}}=(m-FA)^\top D(m-FA)+\overline\Sigma.
\]

The code implements this identity and retains the fixed-\(K\) extension
described above. If \(R_\Sigma R_\Sigma^\top=\overline\Sigma\), stacking
\(R_\Sigma^\top\), not \(R_\Sigma\), beneath the weighted rectangular
residual producer gives the correct Gram before its SVD. The code uses
this orientation. Actual sampled \(Y\), not \(m\), is retained in history;
future dependence on older innovations is therefore not discarded.

### Upper conditional moments and scope of exactness

For \(k\ge2\), put \(z_{2,k}=m+\eta\) with newest innovation covariance
\(Q\). The readout \(w_k\), its formal Jacobian, and the formal Jacobian
of \(z_{2,k}\) are independent of \(\eta\). Thus
\(\Delta_{2,k}=(2/\sqrt3)w_kz_{2,k}\) has conditional mean
\((2/\sqrt3)w_km\), covariance \((4/3)w_k^2Q\), and mean formal
Jacobian obtained by replacing \(z_{2,k}\) by \(m\) in the original
product-rule expression. All three replacements in the diff are correct.
The initial upper source is excluded from this affine argument because
\(w_1\) already depends on it.

These integrations are exact polynomial identities for the newest Gaussian
block with coefficients held fixed. Older-source moments, the covariance
control-variate approximation, floating arithmetic, and numerical hitting
acceptance remain outside that exactness claim. No conclusion about their
convergence or successful fitting follows from this static review.
