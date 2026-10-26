# Independent review of the trap hierarchy and structural checks

Review date: 2026-10-14. Scope: internal mathematical checking only.

**Verdict: the stated partial results are correct.** I found no wrong normalization, invalid probability inference, or substantive gap in the hierarchy construction, its fixed-width dependency, the readout-sign counterexample, or the finite-critical-value stationary-loss restriction. The generic-motion paragraph in the sign counterexample benefits from one explicit chain-rule argument, supplied below. None of these results establishes a probability of positive limiting loss bounded below uniformly in width.

## Inputs and isolation

I read the complete frozen files listed below, the neutral review assignment, and the three required instruction files. I did not consult the study README, other scientific notes, prior reviews, history, other studies, maintained scientific sources, or external literature. The only numerical check was an in-memory evaluation of the displayed scalar readout value at time two; no experimental evidence is needed for the conclusions.

SHA256 hashes of the scientific inputs:

| File | SHA256 |
| --- | --- |
| `vanishing_loss_traps.md` | `155362e93edc1cd57f051ee01c0ee533d360f3e5dbdb1cf82e2ce243e0811ce1` |
| `structural_checks.md` | `18b75c6d18de15582aab943f7403fcdee25112531d2340e9ca58d591c1de9288` |
| `fixed_width_traps.md` | `336ada11c562e1aedb1dc0202f192de6a2df4937d7a4f94a1b4dc0d625c3c6d8` |

All three paths are relative to `/home/amir/Codes/PDE/studies/gaussian_mup_failure_20261014/`.

Required instructions actually read:

| Absolute path | SHA256 |
| --- | --- |
| `/etc/codex/skills/solve-math-rigorously/SKILL.md` | `9be5cb903f8957c5da9e2acfb1302eba4ba45e3ef9d45e30b9740ad7dbc8cff7` |
| `/home/amir/.codex/skills/explain-with-canonical-notation/SKILL.md` | `daac37e41dca5e618c5baf2a65689000e526930f059b822ebec61aafbfd1abfc` |
| `/home/amir/.codex/skills/explain-with-canonical-notation/references/neural-response-memory.md` | `c2d570aac8950b5766513d81dd2dada4a9babeba92bbb554f1042107207a52b1` |

## Model factors and the fixed-width dependency

For sample index \(a\in\{1,2,3\}\), retain the sources' definitions
\[
h_a^{(1)}=\phi_1(Ax_a),\qquad z_a=Wh_a^{(1)},\qquad
h_a^{(2)}=\phi_2(z_a),\qquad f_a=n^{-1}w^\top h_a^{(2)},
\]
where \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Write \(H_\ell=[h_1^{(\ell)},h_2^{(\ell)},h_3^{(\ell)}]\), \(r=f-y\), and \(\mathcal L=\|r\|^2/3\); this \(\mathcal L\) is the quantity denoted \(L\) in the two trap notes. Differentiation with mobilities \(n,1,n\) gives exactly
\[
\begin{aligned}
\dot w&=-\frac23H_2r,\\
\dot W&=-\frac{2}{3n}\sum_a r_a(w\odot\phi_2'(z_a))h_a^{(1)\top},\\
\dot A&=-\frac23\sum_a r_a
 [\phi_1'(Ax_a)\odot W^\top(w\odot\phi_2'(z_a))]x_a^\top.
\end{aligned}
\]
In particular, exact zero readout implies zero initial hidden velocities and
\[
\dot{\mathcal L}(0)=-\frac{4}{9n}\|H_2(0)y\|^2.
\]
All factors in the frozen files agree with these equations.

The global-existence argument in the dependency is valid. If \(\theta\) collects the parameters and \(M\) is their fixed positive diagonal mobility matrix, then
\(\dot{\mathcal L}=-\|\dot\theta\|_{M^{-1}}^2\). Cauchy–Schwarz bounds the displacement up to any finite time by \(\sqrt{T\mathcal L(0)}\) in that norm. At fixed width, norm equivalence and smoothness bound the vector field on the closure of this bounded set. There is therefore no finite-time escape. This applies to the analytic activations in both other notes as well.

For the dependency's \(\phi_2=3+\cos\), \(v=(2,2,4)^\top\), and residual \(r=(1,1,-1)^\top\), the inequality \(r^\top\phi_2(z)\ge0\), the value \(\mathcal L=1\), the Hessian coefficient \(16\) in the mean-readout direction, and the normal term \(2\sum_iw_i\|\delta Z_i\|^2/(3n)\) are all correct. Rank three of \(H_1\) makes \(Z=WH_1\) freely variable locally through the displayed invertible-submatrix formula.

The local attraction proof also supplies what the later hierarchy requires. The critical manifold has constant loss and a positive definite Hessian in normal coordinates. Taylor expansion in a sufficiently small chart gives quadratic bounds on excess loss and linear bounds on its gradient. The positive mobility matrix then gives exponential decay of excess loss and an integrable speed bound. Taking the initial point in an inner chart and its excess loss sufficiently small proves retention by a first-exit argument; finite length gives convergence to a point of the critical manifold. The chart, its positive readout lower bounds, and all constants may depend on width and on the selected point. No uniformity is used implicitly.

The dependency's explicit zero-readout trajectory, finite-time pullback of the attracting neighborhood, and open Gaussian-positive set with both nonzero feature accelerations are valid. Its displayed realizability weights also solve the three output equations.

## One fixed activation and infinitely many losses approaching zero

For
\[
\phi_2(z)=3+\alpha(z)\cos z,\qquad
\alpha(z)=1-\frac{1}{2(1+z^2)},
\]
the claimed real bounds \(2<\phi_2<4\) and holomorphy with bounded first derivative on the strip of height \(1/2\) hold. The rational factors have no poles on its closure and converge uniformly at horizontal infinity; the trigonometric factors are bounded there. The corresponding assertions for \(\tanh\) follow from the displayed lower bound on \(|\cosh(x+it)|\).

Both formulas for \(\alpha'\) and \(\alpha''\) are correct. On each sufficiently distant interval \(I_j\), the bracket controlling \(\phi_2''\) is uniformly negative, and the bracket controlling \(\phi_2'\) changes from positive to negative. This proves a unique nondegenerate extremum there, with the stated alternating types. The critical-point equation and \(|c_j-j\pi|<\pi/4\) imply \(c_j-j\pi\to0\). Consequently the chosen minimum and maximum values satisfy
\(m_k>2\), \(M_k<4\), \(m_k\to2\), and \(M_k\to4\).

For fixed \(n\ge3\) and an admissible index \(k\), put
\[
v_k=(m_k,m_k,M_k)^\top,\quad D_k=2m_k^2+M_k^2,\quad
\delta_k=2m_k-M_k,\quad s_k=\frac{2(m_k+M_k)}{D_k}.
\]
Then \(\delta_k>0\), and direct projection of \(y=(1,1,2)^\top\) onto \(v_k\) gives
\[
r_k=s_kv_k-y
=\frac{\delta_k}{D_k}(M_k,M_k,-2m_k)^\top,
\qquad
\mathcal L_k=\frac{2\delta_k^2}{3D_k}>0.
\]
Thus \(r_k^\top v_k=0\), its signs match the chosen extrema, and \(\mathcal L_k\to0\). A positive sequence tending to zero must have infinitely many distinct values, so the assertion about a strictly decreasing subsequence requires no extra monotonicity of the extrema.

The local supporting inequality and Hessian are valid. In the selected neighborhoods, the first two feature coordinates cannot fall below \(m_k\), and the third cannot exceed \(M_k\). Positive readouts therefore give \(r_k^\top f\ge0\). Expanding the square around \(s_kv_k\) proves local minimality. The first variation of the output is \(v_k\delta\bar w\), while its second variation in preactivations is weighted by \(w_i\phi_2''\). Hence the mean-readout Hessian coefficient is \(2D_k/3\), and the preactivation coefficients are precisely \(2w_ir_{k,a}\phi_2''/(3n)\). All are positive in normal directions. There are no omitted mixed terms because \(\phi_2'\) vanishes at every selected preactivation.

The local attraction argument from the dependency applies for each fixed pair \((n,k)\). The explicit zero-readout solution has
\[
w_i(t)=s_k(1-e^{-2D_kt/3}),
\]
and fixed hidden layers. It approaches one of these minima. Continuity at a finite time pulls its open attracting neighborhood back to an open set of hidden initial conditions on the exact plane \(w=0\). The Gaussian law on \((A,W)\) has positive density everywhere for each fixed width, which is precisely the support property needed here.

The separate feature-motion verification is sound. Perturbing only \(W_{11}\) by \(2\varepsilon\) changes only \(Z_{11}\), since the first row of \(H_{1,*}\) is \((1/2,0,0)\). For \(d=\phi_2'(b_k+\varepsilon)\ne0\) and \(c=\dot w(0)>0\), the two displayed feature-acceleration identities have the correct factors and signs. The expression for \(\ddot H_{2,11}(0)\) is strictly positive; the first-layer acceleration is nonzero because the relevant row of \(W\) is nonzero and \(\tanh'>0\). Continuity leaves a nonempty open subset of the same attraction event with genuine motion of both feature matrices.

The Gaussian feature second-moment matrix is positive definite: independent sample coordinates give the stated diagonal-plus-rank-one formula, and the variance of the continuous nonconstant activation under a nondegenerate Gaussian is positive. The realizability construction is also valid. Its matrix \(B_k\) is symmetric and invertible, so using readouts \(nB_k^{-1}y\) indeed gives \(B_k^\top B_k^{-1}y=y\).

## The countable common-well bound and its exact scope

Conditionally on \(A\), different rows of \(WH_1\) are independent centered Gaussian vectors with covariance \(H_1^\top H_1/n\). The boxes \(C_k\) are pairwise disjoint, so the probability that all rows occupy one common box is exactly \(\sum_kp_k(A)^n\).

On the event \((H_1^\top H_1/n)_{11}\ge q/2\), every first-coordinate interval has Gaussian mass at most
\[
\rho=\mathbb P\{|N(0,q/2)|\le\pi/4\}<1.
\]
This uses both centering of the maximizing interval of fixed length and the decrease of its centered mass as the variance increases. No assumption of independent coordinates within a row is needed. Since \(\sum_kp_k(A)\le1\), the conditional sum is at most \(\rho^{n-1}\). Chebyshev's inequality for the independent variables \(\tanh^2G_i\in[0,1]\) gives the stated, deliberately coarse exceptional-event bound \(4/(nq^2)\). Thus the displayed unconditional upper bound is correct even with infinitely many boxes.

This controls the union of the explicitly restricted initial neighborhoods contained in those common-box events. It does not control a union of full attraction basins, other initial neighborhoods extending outside the boxes, mixed-well initial configurations, or total failure probability. The source states this distinction explicitly. The hierarchy therefore leaves the original width-uniform probability quantifier unresolved.

## Readout sign changes and a minor feature-motion completion

In the structural counterexample, the group matrix \(V=2I_3+\mathbf1\mathbf1^\top\) has eigenvalues \(5\) and \(2\). The exact group equation is \(\dot u=2V(y-Vu/3)/3\), so the decay rates \(50/9\) and \(8/9\), all three displayed readout formulas, and their limits are correct. In particular,
\[
u_1(2)=-\frac35+2e^{-16/9}-\frac75e^{-100/9}<0.
\]
For a purely analytic sign check, \(e^{16/9}>1+16/9+(16/9)^2/2>10/3\), hence \(2e^{-16/9}<3/5\); the last term is negative. The exact trajectory is a trajectory of the full flow because every hidden velocity vanishes through \(\phi_2'=0\). Finite-time continuity gives the claimed positive Gaussian probability of a sign change at each width divisible by three. Its limiting output is exactly \(y\).

The generic-motion paragraph explicitly proves nonzero \(\ddot A(0)\) and \(\ddot W(0)\). If “both hidden layers” means the feature matrices, parameter motion alone is insufficient as a general implication. Here the required implication does hold, as follows.

First, with \(x_a=e_a\), zero initial hidden velocities, and \(\tanh'>0\), the identity
\(\ddot H_1(0)=\tanh'(A(0))\odot\ddot A(0)\)
proves first-layer feature motion. For the second layer, flatten \(\eta=(A,W)\), let \(M_h=\operatorname{diag}(nI_A,I_W)\), and let \(J\) be the derivative of the flattened matrix \(H_2\) with respect to \(\eta\), all evaluated initially. Let \(g\) be the flattened matrix with entries \(g_{ia}=b_i y_a\), where \(b=\dot w(0)\). Differentiating the hidden flow at zero readout gives
\[
\ddot\eta(0)=\frac{2}{3n}M_hJ^\top g,
\qquad
\operatorname{vec}\ddot H_2(0)=J\ddot\eta(0).
\]
Therefore
\[
g^\top\operatorname{vec}\ddot H_2(0)
=\frac{2}{3n}\|M_h^{1/2}J^\top g\|^2>0
\]
whenever \(\ddot\eta(0)\ne0\), which the source proves almost surely on its open event. This supplies the missing explicit connection without an additional assumption. The conditional Gaussian argument behind \(\cos z_{ia}\ne0\) almost surely is valid, since each scalar preactivation has nonzero conditional variance almost surely. The stated second-layer Gaussian Gram formula is also correct.

## Finite critical values and the local-minimum restriction

The stationary-loss argument correctly handles nonzero, mixed-sign, and zero readouts. If \(I=\{a:r_a\ne0\}\), stationarity of row \(W_i\) and independence of the three columns of \(H_1\) force \(r_aw_i\phi_2'(z_{ia})=0\). Each active row therefore has its restricted feature vector in the finite set \(C^I\). If \(S\) is their span, then \(f_I\in S\) and readout stationarity gives \(r_I\perp S\). This proves
\[
f_I=P_Sy_I,\qquad \mathcal L=\tfrac13\operatorname{dist}(y_I,S)^2.
\]
There are finitely many such spans and residual supports, independently of width. For \(y\ne0\), the finite candidate set has positive entries, since it includes the empty span and a support containing a nonzero label. Its positive minimum supplies a width-independent lower bound for every covered positive stationary loss. If a strict inequality is desired, half that minimum is a valid constant.

The empty-critical-set and all-zero-readout cases are included correctly. For \(y=0\), the same projection calculation rules out positive stationary loss under the rank hypothesis. Applying the claim to a finite trajectory limit uses continuity of the vector field to infer stationarity; the analytic model here satisfies this requirement. Mere differentiability without continuity of the derivative is not needed for that extension and should not be read as an extra generality claim. Full rank is required at the limiting stationary point, as the source explicitly states.

The two-critical-value local-minimum restriction is also correct. With a zero readout, changing its feature row leaves the output unchanged. Analyticity and nonconstancy ensure that an arbitrarily close row can have nonzero residual inner product. Optimizing its new scalar readout gives exactly the displayed strict loss decrease, with both perturbations tending to zero. Thus every readout is active. The second derivative in an independently variable preactivation imposes \(w_ir_a\phi_2''(z_{ia})\ge0\). Positive and negative readouts would respectively force \(mR_+=MR_-\) and \(MR_+=mR_-\); positivity of features and nonzero residual imply \(R_+,R_->0\), making these identities incompatible when \(m<M\). Strictly positive labels then exclude a common negative readout sign. This is a statement about such local minima, not a positivity invariant along the training trajectory.

No changes to the frozen candidates are required to preserve their stated partial conclusions. Adding the feature-motion identity above would make the structural paragraph fully explicit. The main existence conjecture remains unresolved by these inputs.

## Addendum: verification of the feature-motion completion

On 2026-10-14 I inspected the updated feature-motion paragraph and the corrected stationary-loss-set display in `structural_checks.md`, now with SHA256 `096e677edc02bc9a60c36499fc2ed14864d3135711bf51399d44c3610e4ae5ad`. The added definitions of the hidden parameter vector, mobility matrix, Jacobian, and vector \(g\) agree exactly with the completion reviewed above, including their dimensions and the factor \(2/(3n)\). The positive quadratic-form identity proves nonzero second-layer feature acceleration under the already established generic nonzero parameter acceleration; the first-layer chain rule is also correct. The addition closes the sole explanatory omission noted in the original review without changing the result's scope. Removing the extra TeX slash after \(\cup\) changes only presentation.

The hashes of `vanishing_loss_traps.md` and `fixed_width_traps.md` remain exactly those recorded above. The verdict is unchanged: the stated partial results are correct, and the width-uniform failure-probability question remains unresolved. No additional sources or claims were reviewed in this addendum.
