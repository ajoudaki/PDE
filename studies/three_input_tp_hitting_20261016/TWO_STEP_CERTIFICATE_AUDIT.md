# Scoped audit of the exact two-step fitting certificate

**Verdict: PASS, conditional on the supplied finite-program identification.**
The stated canonical model with orthogonal inputs and labels \((4,1,1)\)
fits at the fixed common physical step \(h=171/2000\) after two updates.
The exact output bounds in the certificate hold, and they imply
\(\mathcal L_2<1737/10000<1/2\).

The code was checked against the supplied population formulas and its
complete rational output was reproduced by an independently arranged
Gaussian contraction. No new step value was tested. The concrete example
is therefore resolved; the universal arbitrary-label fitting problem is
not resolved by this certificate.

## Inputs and review scope

This was an explicitly authorized scoped follow-up to `RENEWED_AUDIT.md`,
not a fresh history-blind review. The new scientific inputs were read
completely:

| Input | SHA256 |
| --- | --- |
| `TWO_STEP_CERTIFICATE.py` | `59cc1b64fb56eeff1a93df85a4ad9fd36617ccc88f61b6d1b841f8bc848e609f` |
| `TWO_STEP_CERTIFICATE.md` | `5e8c6156e26c1bfa578b90a791a541e44d76f3068232512a4646eb83327bc310` |

The scientific prerequisite remained the already-read explicit geometry
`RESULT.md`, SHA256
`d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc`.
The rigorous-proof and canonical-notation instructions, including the neural
reference, were reused. The underlying finite Gaussian-program theorem was
not independently re-proved or inspected beyond that supplied source.

The audit evaluated only \(\tau=57/1000\), the already-selected point.
The author's reported count of thirteen search points was not independently
audited; it is not needed for the mathematical certificate. No stochastic
simulation was used. No frozen report or implementation was changed.

## Normalizations and implementation correspondence

For loss \(\mathcal L=\sum_a(f_a-y_a)^2/3\), readout normalization
\(f_a=w^\top h_a^{(2)}/n\), and mobilities \((n,1,n)\) in the
order \((A,W,w)\), the common physical step satisfies
\(\tau=2h/3\). Hence \(\tau=57/1000\) corresponds exactly to
\(h=171/2000\). The middle-matrix update has coefficient \(\tau/n\),
and both other block updates have coefficient \(\tau\). The vanishing
first hidden-block update is required by \(w_0=0\); it is not an
artificial layer freeze.

Let \(S\) have diagonal one and off-diagonal \(1/3\), let
\(G\sim N(0,S)\), and set
\[
J(G)=\sum_c y_cG_c^2,\qquad
r_a=\tau(Q_0y)_a-y_a,\qquad
(Q_0)_{aa}=1,\quad (Q_0)_{ab}=11/27\quad(a\ne b).
\]
Here \(r=r_1\) is the residual used by the second simultaneous update.
The evaluator's `alpha` is exactly
\[
\alpha_{ac}=\frac{2\tau}{3}
\left(\mathbf1_{a=c}\sum_b y_b+2y_cS_{ac}\right).
\]

If \(T\) is the reverse source in `RESULT.md`, then
\(U=T/\sqrt3\) is independent of \(X\sim N(0,I_3)\), and
\[
V_{ab}:=\mathbb E[U_aU_b]
=\frac{4\tau^2}{27}\mathbb E[G_aG_bJ(G)^2].
\]
This verifies the code's factor \(4/27\), including the extra factor
\(1/3\) from scaling the covariance. The lower polynomial is exactly
\[
P_a=X_a-2\tau r_aX_aU_a
-\frac{2\tau}{3}r_aX_a\sum_c\alpha_{ac}X_c^2.
\]
All its coefficients are rational at the prescribed step.

The code retains the complete reuse and trained-matrix coefficient
\[
\Gamma_{ab}=-\tau r_b\left[
\frac43\mathbf1_{a=b}\mathbb E[X_bP_a]
+\frac13\mathbb E[X_b^2P_a^2]\right].
\]
Its upper Gaussian covariance has precisely the three required blocks
\[
\operatorname{Cov}(G_a,G_b)=S_{ab},\qquad
\operatorname{Cov}(G_a,G_{b,2})=\mathbb E[X_a^2P_b^2]/3,
\qquad
\operatorname{Cov}(G_{a,2},G_{b,2})=\mathbb E[P_a^2P_b^2]/3.
\]
The indices and transposed old/new block assignment agree with these
formulas. These blocks define a joint Gaussian law because they are a
Gram of the old and current lower features.

Finally,
\[
Z_a=G_{a,2}+\frac{2\tau}{3}J(G)\sum_b\Gamma_{ab}G_b,
\qquad
f_{a,2}=\frac\tau3\mathbb E\left[
\left(\sum_c(y_c-r_c)G_c^2\right)Z_a^2\right].
\]
The output prefactor is \(\tau/3\), from multiplying the
\(\tau/\sqrt3\) readout by the \(1/\sqrt3\) activation. No
activation, gradient, or loss normalization is missing.

The sparse-polynomial operations preserve exact `Fraction` arithmetic.
The Wick routine removes one occurrence of the first variable and sums
over all choices of its partner with their correct multiplicities. The
base and odd-degree cases are correct. Floating-point conversion occurs
only when printing descriptive decimal values; the fitting decision uses
the exact rational loss.

## Independent exact recomputation

The independent calculation did not use the evaluator's sparse polynomial
operations or exponent-based Wick routine. It first integrated out \(U\)
analytically. Define
\[
k_a=-2\tau r_a,\qquad
l_{ac}=-\frac{2\tau}{3}r_a\alpha_{ac},\qquad
\ell_a(X)=1+\sum_c l_{ac}X_c^2,
\]
so that \(P_a=X_a(\ell_a+k_aU_a)\). Independence of \(U\) and
\(X\) gives
\[
\begin{aligned}
\mathbb E_U[P_a^2]
&=X_a^2(\ell_a^2+k_a^2V_{aa}),\\
\mathbb E_U[P_a^2P_b^2]
&=X_a^2X_b^2\bigl[
\ell_a^2\ell_b^2+\ell_a^2k_b^2V_{bb}
+\ell_b^2k_a^2V_{aa}+4\ell_a\ell_bk_ak_bV_{ab}\\
&\hspace{34mm}+k_a^2k_b^2(V_{aa}V_{bb}+2V_{ab}^2)\bigr].
\end{aligned}
\]
These identities also hold when \(a=b\), giving the expected coefficient
six on the quadratic-variance term and three on the fourth Gaussian moment.
Expanding the at most four factors \(\ell_a\) and multiplying scalar
moments of the independent \(X\) coordinates supplies every lower
moment used above.

For the upper output, the calculation expanded \(Z_a^2\) into its
source square, cross term, and trained-response square. It evaluated the
resulting moments of orders four, six, and eight by recursively pairing
labeled Gaussian positions. This is a different contraction implementation
from the candidate's recursion on monomial exponents. All operations used
integers and rational numbers.

The independent predictions equaled the candidate's complete three
`Fraction` outputs, exactly, and the independently formed rational loss
also equaled the candidate loss. In particular, it reproduced both full
prediction fractions printed in the certificate. The independent run
asserted all the following exact inequalities:
\[
\frac{397}{100}<f_{1,2}<4,\qquad
\frac{49}{100}<f_{2,2}=f_{3,2}<\frac12,\qquad
\mathcal L_2<\frac{1737}{10000}<\frac12.
\]
All assertions passed. The descriptive decimal values were
\[
f_2\approx(3.970202871498334,\;0.4960402900405032,\;
0.4960402900405032),\qquad
\mathcal L_2\approx0.169612882463955.
\]
The simple certificate implication is correct: the first residual has
magnitude below \(3/100\), and each transverse residual has magnitude
below \(51/100\). Their squared sum divided by three is therefore below
\[
\frac{(3/100)^2+2(51/100)^2}{3}=\frac{1737}{10000}.
\]

## Robustness, width limit, and remaining scope

The stated neighborhood consequence is valid. For fixed step and count,
the supplied general formulas are polynomial, hence continuous, in the
input Gram entries and labels. The strict loss margin therefore persists
in a neighborhood of \((I_3,(4,1,1))\) with the same \(h\) and
\(K\). Positive definiteness is open around \(I_3\) in the symmetric
unit-diagonal matrices. Those Grams are realized by unit vectors in
\(\mathbb R^3\), and sufficiently nearby pairs are neither parallel
nor antiparallel. Such a neighborhood includes nonorthogonal triples.
No quantitative radius or uniform finite-width claim is established.

The fixed-program identification supplies convergence in probability of
the finite-width predictions, hence of their loss. Since the population
loss is strictly below \(1/2\), the probability of satisfying that
threshold tends to one at this fixed step and count. This conclusion does
not require or establish convergence over increasing horizons or steps
that vary with width.

The earlier statement that this particular example was unresolved is
superseded by the certificate. The earlier obstruction results concern
other quantifiers or limits and are not contradicted. No universal result
over arbitrary admissible input triples and labels follows from this
successful point and its neighborhood.
