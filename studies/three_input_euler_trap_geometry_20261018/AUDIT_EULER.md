# Scoped reconstruction of the Euler basin proof

Reviewer: `trap_population_characterization`, 2026-10-18.

Frozen source: `EULER_BASIN.md`.

Source SHA256:
`23c5b6f8f2a2d5007f954d7a6dd26e98fed96b025256a6aaa1ec5467dee00d10`.

Verdict: **PASS for the stated finite-width sufficient theorems.** No
mathematical defect was found in the reconstructed argument. This is a scoped
internal check, not an independent isolated promotion review. The reviewer
had previously developed the population equilibrium/topology route in the
same study and received the supervisor's request to audit this frozen
artifact. The complete 583-line frozen source was read. No other study,
external scientific source, simulation, numerical test, or formal verifier
was used for this check.

## Scope and reconstructed claims

The source fixes width \(n\ge3\), three unit inputs in \(\mathbb R^3\),
quadratic activation \(z^2/\sqrt3\), prediction
\(f_a=w^Th_a^{(2)}/n\), residual \(r_a=f_a-y_a\), loss
\(\mathcal L=\sum_a r_a^2/3\), and block mobility
\(D=\operatorname{diag}(nI,I,nI)\). The audit checked the two local Euler
theorems, their explicit constants, the construction of a reference
equilibrium from the current state, and the existence/manifold discussion.

The certified equilibrium has full column rank in the lower-feature matrix
\(H=[h_1^{(1)},h_2^{(1)},h_3^{(1)}]\), a strict common readout sign
\(s\), exact fitting of labels with sign \(s\), and vanishing second
preactivations on the other samples. At least one nonzero label must have
the opposite sign. This yields the strictly positive reference loss
\(\mathcal L_* =\sum_{a:sy_a<0} y_a^2/3\).

The conclusions are uniform over every sequence of future steps satisfying
the stated upper bound, including adaptive steps and zero steps. They give
an invariant open neighborhood, finite total parameter path length, and
positive loss. An infinite sum of steps additionally gives convergence to
an equilibrium with loss exactly \(\mathcal L_*\). A finite sum of steps
does not receive that additional conclusion.

## Normalizations and local estimates

The forward polynomial has coefficient
\(1/(3\sqrt3\,n)\): one first activation contributes \(1/\sqrt3\),
its square in the next activation contributes \(1/3\), and the second
activation and readout supply the remaining factors. The polynomial has
four first-layer factors, two middle factors, and one readout factor.

The coordinate change
\(\xi=(A/\sqrt n,W,w/\sqrt n)=D^{-1/2}\theta\) converts the actual
update into Euclidean gradient descent on
\(\Phi(\xi)=\mathcal L(D^{1/2}\xi)\). It does not freeze or omit any
block. The source's alternative step convention is consequently
\(\tau_j=2h_j/3\), consistent with the squared-loss derivative.

The derivative bounds were reconstructed from the seven-linear output
formula. Its second-derivative block counts are respectively
\(12,2,16,8,4\) for \(AA,WW,AW,Aw,Ww\). The raw direction factors
are \(\sqrt n,1,\sqrt n\); these give exactly the source's five
terms in \(F_2\). The Hessian bound

\[
\|\nabla^2\Phi\|_{\mathrm{op}}
\le M=2\bigl(F_1^2+(F_0+Y)F_2\bigr)
\]

has the correct factor from summing three losses divided by three.

The radius restrictions preserve the readout margin, the lower-feature
singular value, and a positive prediction margin on fitted nonzero labels.
In particular,

\[
\|H-H_*\|_F
\le\|A-A_*\|_F(\|A\|_F+\|A_*\|_F)
\]

is valid because the \(1/\sqrt3\) activation factor cancels the
square-root factor from the three unit-input column bounds. The resulting
singular-value estimate requires no unproved future rank assumption.

Writing \(b=sw>0\), \(t_a=sf_a\), and \(v_a=sy_a\), direct
differentiation gives the middle-gradient columns

\[
Q_a=\frac4{3n\sqrt3}(t_a-v_a)b\odot z_a^{(2)},
\qquad \nabla_W\mathcal L=QH^T.
\]

The signs are correct because \(r_aw=(t_a-v_a)b\). Squaring this
gradient and using the positive readout margin gives the source's bound

\[
\|\nabla\Phi\|_2^2
\ge\frac{2\sigma_*^2 b_*}{9\sqrt3\,n}
\sum_a(t_a-v_a)^2t_a.
\]

For nonzero labels this yields
\(\|\nabla\Phi\|_2^2\ge\lambda E\), with
\(\lambda=\sigma_*^2b_*\nu/(3\sqrt3\,n)\), where
\(E=\mathcal L-\mathcal L_*\). For zero labels the source instead
obtains \(\|\nabla\Phi\|_2^2\ge\kappa E^{3/2}\), with exactly
its displayed \(m_0\) and
\(\kappa=2\sigma_*^2b_*m_0/(3\sqrt3\,n)\). The conversion uses
\(\sum_a e_a^{3/2}\ge3E^{3/2}\) for the three nonnegative sample
summands \(e_a\) satisfying \(\sum_a e_a=3E\). These constants
were recomputed, not inferred from the source's stated conclusions.

## All-step bootstrap and convergence

The proof does not assume the future sign region is invariant. From a
current point within radius \(\rho/2\), equilibrium stationarity and the
Hessian bound give
\(\|\nabla\Phi(\xi_j)\|\le M\|\xi_j-\xi_*\|\). Thus any
candidate step with \(h_j\le1/M\) lies within radius \(\rho\).
The entire segment lies in that ball, so both the Hessian estimate and the
nonnegative excess-loss decomposition apply to the candidate. Therefore

\[
0\le E_{j+1}\le E_j-\frac{h_j}{2}\|\nabla\Phi(\xi_j)\|^2.
\]

For nonzero labels, dividing the loss decrease by
\(\sqrt{E_j}+\sqrt{E_{j+1}}\) and using the gradient inequality
gives

\[
\sqrt{E_j}-\sqrt{E_{j+1}}
\ge\frac{\sqrt\lambda}{4}h_j\|\nabla\Phi(\xi_j)\|.
\]

For arbitrary labels, the corresponding estimate is

\[
E_j^{1/4}-E_{j+1}^{1/4}
\ge\frac{\sqrt\kappa}{8}h_j\|\nabla\Phi(\xi_j)\|.
\]

These telescope to the source's full-parameter path-length bounds.
Combining each bound with the strict initial radius budget places the
candidate back inside radius \(\rho/2\), completing the induction.
There is no circular appeal to future invariance.

Zero excess means exact stationarity, so the divisions at positive excess
do not omit a boundary case. Zero steps also cause no problem. The
exponential estimate in accumulated step time, and the inverse-square
estimate when zero labels are present, follow from the same descent
inequality. Finite path length gives state convergence in the
finite-dimensional transformed parameter space. Divergence of
\(\sum_jh_j\) is exactly what forces the excess to vanish. No lower
bound on individual steps or square-summability assumption is hidden.

## Current-state construction and nonempty scope

The reference construction uses
\((H^TH)^{-1}H^T\), which is defined under the stated full-column-rank
condition. Multiplication by \(H\) proves that it realizes the target
second preactivation columns exactly. Scaling a good column by
\(\sqrt{v_a/t_a}\) produces its target prediction; the separate
\(t_a=0\) case supplies an explicit nonzero column without dividing by
zero. All bad and zero-label columns are set to zero. Since only \(W\)
changes, its Frobenius difference is exactly the distance in the transformed
parameter metric. The resulting radius test uses present-state data only.
Its continuity near each certified equilibrium gives an open neighborhood
on which the test succeeds.

The nonparallel-input existence argument is valid for three nonzero rank-one
projectors: any nontrivial dependence involving three coefficients would
equate one rank-one positive semidefinite matrix with a positive combination
of two independent rank-one ranges. This contradicts rank. It follows that
three lower rows can be chosen to give full column rank. The subsequent
explicit right-inverse construction of \(W\) realizes the required upper
responses for every \(n\ge3\).

For nonzero labels the local-coordinate construction also justifies the
claimed equilibrium manifold and Hessian kernel. Fitted samples impose one
constraint each, while missed samples impose \(n\) vanishing-response
constraints each. The source's Hessian coefficients are positive in the
normal directions. Zero labels instead give quartic normal directions,
consistent with the weaker gradient bound.

## Limits of this verdict

The result is a sufficient finite-width certificate, not a necessary
classification of every trap. All constants may depend on width and may
degenerate as width grows. This audit supplies no population basin theorem,
no uniform-width estimate, no Gaussian reachability or probability claim,
and no analysis of rank-deficient or zero-readout geometries. The open basin
approaches an equilibrium set, not necessarily one specified equilibrium.
The source explicitly recognizes these limits. No revision is required for
the mathematical claims audited here.
