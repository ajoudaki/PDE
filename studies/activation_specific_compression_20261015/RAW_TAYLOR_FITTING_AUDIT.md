# Audit of autonomous raw Taylor fitting

Verdict: **PASS for the final frozen version.** The augmented source
construction, actual raw kernel comparison, small-neighborhood bootstrap,
all-time fitting, passive tails, and retained counts check. The proof removes
the clock and terminal correction without assuming that the selected flow is
gradient flow or already fits.

The complete final input was RAW_TAYLOR_FITTING.md, SHA256
8fa46467346af4dada1109b5a539a84a5fc9be2c30eaf9ddef123a1690534b7b.
The initial reviewed version had SHA256
1113ad78f0006e16a96e014fdca7b9b0bfa3c65013788ea1b1aaa214316d91ad.
Two issues were corrected before the final full reread:

- The actual raw kernel is symmetric in this orthogonal two-hidden-layer
  model, although it is not automatically positive semidefinite.
- The tangent-response vector formerly called \(v_a\) was renamed \(t_a\),
  preserving \(v_a\) for normalized training inputs.

Neither correction changes the source estimates or bootstrap. No unresolved
mathematical objection remains. This is a same-study audit, not promotion
approval. The reviewer authored the dense fitting dependency and separately
audited the complete transformed-coordinate, Taylor, terminal-predictor and
independent-run arguments. The sparse-coordinate and origin-jet proofs in
paper/compact_selected.tex were read completely in the preceding audit.
No other study, external paper, or experiment was used. Required proof and
canonical-notation instructions were applied.

## Actual prediction kernel

Let \(D_{C,b}\) denote the second activation derivative gate and \(Q_{C,b}\)
the transformed first activation derivative gate. Direct differentiation
of the raw observation along the actual selected directions gives:

- Readout direction \(a\):
  \(\langle H_{C,a},H_{C,b}\rangle_{M_2}\).
- Mixer direction \(a\):
  \(\langle w_C,D_{C,b}\delta_{C,a}\rangle_{M_2}
    \langle U_{C,a},U_{C,b}\rangle_{M_1}\).
- First-offset direction \(a\):
  zero for \(a\ne b\), and
  \(\langle w_C,D_{C,b}BQ_{C,b}B^*\delta_{C,b}\rangle_{M_2}\)
  for \(a=b\).

This verifies every term and the factor \(2/m\) in equation (11). The
first-offset term is diagonal because the training coordinates are
orthogonal and the raw training observation at input \(b\) depends only on
its own offset \(p_{C,b}\).

Since \(\delta_{C,a}=D_{C,a}w_C\), the diagonal gates commute and
\[
D_{C,b}\delta_{C,a}=D_{C,b}D_{C,a}w_C
=D_{C,a}D_{C,b}w_C.
\]
The middle term is therefore symmetric in \(a,b\). The readout term is
symmetric and the first-offset term is diagonal, so the complete raw
kernel is symmetric. Positive semidefiniteness does not follow: gates do
not generally commute with \(M_j\). For example, the middle scalar
\(w_C^\top M_2D_{C,b}D_{C,a}w_C\) is not the metric Gram pairing
\((D_{C,b}w_C)^\top M_2(D_{C,a}w_C)\).

In the dense Euclidean metric, the middle scalar becomes
\(\delta_b^\top\delta_a/n\), and the diagonal term becomes
\[
w^\top t_b/n
=\delta_b^\top Wq_b/n
=k_b^\top\operatorname{diag}(g(A_b)^2)k_b/n.
\]
This is precisely the dense canonical kernel. Thus the proof compares the
actual residual evolution, not a surrogate Gram matrix.

## Added sources and initialized action

The new curves are
\[
q_a=\psi'(P_{0,a}+p_a)\odot k_a,\qquad
u_{ba}=\phi_2'(Z_b)\odot\delta_a,\qquad
t_a=\phi_2'(Z_a)\odot Wq_a,
\]
together with the paired initialized image \(W(0)q_a\). Their layer
allocation is correct. Bounded complex derivative gates and the already
bounded complex operator and response RMS norms give bounded RMS norms for
all four families. They are holomorphic on the original time disks, with
coordinate bounds \(C\sqrt n\). Narrowing the fixed activation strip changes
only constants. There is no new width exponent or probability assumption.

The finite-origin-jet compiler applies to these finite analytic source
formulas. Their derivatives are functions of the original initial data and
the transformed autonomous ODE. Forming image coefficients by exact
application of \(W(0)\) preserves pairing. As checked in the earlier Taylor
audit, simultaneous analytic bounds for base and image control both Taylor
tails; Euclidean coefficient approximation controls compiler errors without
an unaccounted \(\sqrt n\) factor.

The additional action estimate (15) follows by the same direct outer-product
subtraction as the original forward estimate. Explicitly, its learned part is
\[
-\frac2m\int_0^t\sum_b r_b(s)(\delta_b(s))_{I_2}
\left[
\langle(U_b(s))_{I_1},(q_a(t))_{I_1}\rangle_{M_1}
-U_b(s)^\top q_a(t)/n
\right]ds.
\]
The bracket is \(O(\eta)\) by source isometry and approximation at the two
possibly different times. The response norm and residual integral are
bounded. The initialized part is \(O(\eta)\) by exact paired-image
reproduction. This proves (15).

It also bounds the restricted \(M_2\)-norm of \(Wq_a\), since \(B_R\) has
bounded operator norm and the restricted norm of \(q_a\) is controlled by its
source approximation. Consequently \(Wq_a\) does not need a separate source
family. Counting \(q_a,W(0)q_a,u_{ba},t_a\) adds \(m^2+3m\) curves, as stated.

## Anchored estimates without metric eigenvalue assumptions

The sparse metric gives
\[
\|\operatorname{diag}(b)z\|_{M_j}
\le2\|b\|_\infty\|z\|_{M_j}.
\]
This controls multiplication by bounded coordinate gates even if the metric
has extremely small eigenvalues. The proof uses the inequality in the correct
direction and never converts an arbitrary metric error to a coordinate
maximum.

On the unit ball about the dense reference tuple, selected operator and
readout norms are bounded. Their feature, response and residual-free
direction norms are then bounded by the real gate bounds. These are operator
and metric bounds; no uniform ordinary coordinate maximum of a selected
state is asserted.

Forward subtraction gives error \(C(e+\eta)\). Splitting the second-layer
response gate against the dense restricted readout gives
\[
\|\delta_C-\delta_R\|_{M_2}
+\|k_C-k_R\|_{M_1}\le Cn^{1/4}(e+\eta).
\]
The factor comes only from the dense bound \(\|w\|_\infty\le Cn^{1/4}\).
The reverse initialized/learned action defect is separately \(O(\eta)\).

For the new first source, use exactly
\[
q_C-q_R=Q_C(k_C-k_R)+(Q_C-Q_R)k_R.
\]
The first multiplier is bounded. For the second term, a coordinate divided
difference of \(\psi'\) is bounded by \(\sup|\psi''|\). Reorder its diagonal
multiplication with the fixed dense \(k_R\), and use
\(\|k_R\|_\infty\le C\sqrt n\). This gives \(C\sqrt n\,e\), without
converting the offset error to a coordinate supremum. Hence the stated
\(C\sqrt n(e+\eta)\) bound for \(q_C-q_R\) is valid.

The analogous split for \(u_{ba}\) uses the dense maximum
\(\|\delta_a\|_\infty\le Cn^{1/4}\). For \(t_a\), first subtract \(Bq_C\)
from the dense restricted \(Wq_a\) using (15), and then write
\[
t_C-t_R
=D_C[Bq_C-(Wq_a)_I]+(D_C-D_R)(Wq_a)_I.
\]
The first gate is bounded. The second uses a bounded divided difference of
\(\phi_2'\) and the dense coordinate maximum
\(\|Wq_a\|_\infty\le C\sqrt n\). It gives precisely
\(C\sqrt n(e+\eta)\).

These splits multiply a bounded selected gate by an error, or a gate
difference by an actual dense reference vector. They never multiply two
uncontrolled coordinate errors. Reference metric errors are kept as separate
defects. Thus no lower bound for the smallest selected metric weight or
eigenvalue is hidden in the argument.

All selected and reference tangent-field metric norms are themselves bounded:
for example \(t_C=D_CBQ_CB^*D_Cw_C\) is a product of bounded metric
operators applied to a bounded metric vector. Pairing subtraction therefore
gives
\[
\|K_C^{\rm raw}(\Theta)-K_n(t)\|_{\rm op}
\le C_K\sqrt n(e+\eta).
\]
The source families explicitly contain every dense restricted pair used
here: \(H_a,H_b\); \(U_a,U_b\); \(w,u_{ba}\); and \(w,t_a\).
Finite sample-matrix conversion changes only the fixed-problem constant.
This is an anchored estimate, not an unproved Lipschitz estimate between
arbitrary selected states.

## Terminal neighborhood, fitting, and limits

The finite-horizon Taylor comparison remains valid for the augmented spaces:
the metric constants and action estimates on the original families are
unchanged. Its constants do not depend on source rank. One can therefore
choose
\[
T=D\log(en)/\lambda,\qquad e(T)\le n^{-D},\qquad
\rho_C(T)\le Cn^{-D},
\]
with \(\log(1/\eta)=O(n^{1/4}+\log(en))\).

Freeze the proof reference, not the runtime, at the dense time \(T\), and
set
\[
d_n=\min\{1/4,\kappa/(8C_K\sqrt n)\}.
\]
For \(e,\eta\le d_n\), the kernel defect is at most \(\kappa/4\).
Consequently its symmetric part is at least \(3\kappa I/4\), and the weaker
\(\kappa I/2\) bound used in the note is valid. The source approximations
are needed only through \(T\); no future dense source evaluation is used.

Directly from the residual factors in the raw directions,
\(\|\dot\Theta_C\|\le C_G\rho_C\) on this ball. The actual residual equation
then gives
\[
\frac d{dt}\rho_C^2
=-\frac4{m^2}r_C^\top\operatorname{sym}K_C^{\rm raw}r_C
\le-\frac{2\kappa}{m}\rho_C^2.
\]
Thus \(\rho_C(t)\le\rho_C(T)e^{-\kappa(t-T)/m}\), and the remaining
parameter length is at most
\[
\frac{C_Gm}{\kappa}\rho_C(T)=O(n^{-D}).
\]
For \(D>1/2\), this length plus the initial distance from the fixed center
is eventually less than \(d_n/2\). The first exit is impossible. This proves
the required parameter bound and fitting together, without circularly
assuming either.

At each fixed width the positive definite metrics make their norms
equivalent to ordinary coordinate norms. Bounded parameters on each finite
interval therefore justify continuation of the smooth real ODE. The
remaining finite path length gives parameter convergence. The reconstructed
first matrix also converges because the real inverse activation is
continuous with bounded derivative.

For a passive query, differentiating the affine input-span reconstruction
introduces only the bounded real derivatives \(g,\mathcal A'\) and fixed
normalized input coefficients. The rest of the forward derivative uses
bounded gates, operators and readout norms. Hence \(\|Df_C\|\le C\) in the
same ball, with no coordinate carrier bound. The selected output tail is
bounded by the residual integral and decays exponentially. The dense passive
tail follows from its bounded real forward/backward RMS norms. Comparison
at \(T\) and the two tails prove the all-time and endpoint error.

The zero-label case is exactly stationary in every trainable parameter
block and requires no kernel bootstrap.

## Count, architecture, and independent-run ratio

The new source count is \(O(m^2+m+p)\), while panel number and Taylor degree
retain their previous width dependence. Therefore
\[
R=O((m^2+m)n^{3/4}\log(en))
\]
for training only, and
\[
R=O((m^2+m+p)n^{3/4}[\log(en)]^{5/2})
\]
with a passive panel. Metrics and mixers cost \(O(R^2)\), first offsets and
query/training arrays cost \(O((m+p)R)\), and the input map and data cost
\(O((m+p)d)\). Tangent sources, coefficients, bases and schedules are setup
objects and are discarded. No tangent runtime states, clock, or output
correction are required. This verifies equation (5), including its explicitly
charged \(m^2\) source factor.

The raw first preactivation is linear in the input through its reconstructed
first matrix; the original two activation functions are then applied in
order. The fixed readout metric can be absorbed into the readout vector.
Thus the observation has the stated two-hidden-layer activation architecture,
while the selected optimizer is explicitly different from canonical
gradient flow at its reduced widths. This distinction is retained correctly.

Any fixed accuracy \(n^{-\beta}\) follows by taking \(D>\beta\) and then
increasing the fixed width threshold to absorb constants. In particular
\(n^{-8}\) requires no changed storage power or new probability event.
Combining this raw predictor with the already audited independent-run
separation gives, for fixed nonzero \(y\),
\[
\frac{\|f_C-f_n\|_{\mathcal X}}
{\|f_n-\widetilde f_n\|_{\mathcal X}}
\le2\|y\|_1n^{-2}
\]
with failure probability \(O(n^{-1})\). The denominator proof is unchanged;
the raw source augmentation only replaces the numerator construction and
updates its fixed sample-count factor in the retained inventory.

The result remains coupled, initialization-only, finite-panel and exact-real.
It proves neither efficient setup nor numerical integration or finite-bit
guarantees, and it does not recover the paper's original polylogarithmic
storage count. Subject to these explicit limits, the final frozen proof
requires no further mathematical revision.
