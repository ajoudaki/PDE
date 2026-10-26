# Taylor compression: hypothesis and dependency audit

Scoped theory assessment, 2026-10-14. This report uses only the assigned scientific inputs `docs/index.qmd`, `docs/notation.qmd`, and `docs/08b-trajectory-compression.qmd`. The canonical-notation skill, its neural-network reference, the rigorous-mathematics skill, and shared process instructions were read. No other study supplied scientific inputs. No experiments were performed. The source and selected-runtime proof sections listed below were read completely. This is a source-contract audit and an elementary derived bound, not a new compression theorem or a global-fitting proof.

Source version: HEAD `99f81da53ffd64ad8d27ce89a45e3232b4eceb90`; SHA-256 of `docs/08b-trajectory-compression.qmd`: `4b18d60c47f760e91d0077182b56c97484697753937c814d64264d52df2d03aa`. All line references below concern that file.

## Exact theorem contract

The canonical dense architecture is the requested one when specialized to two hidden layers: first preactivation `W^(1)x/sqrt(d)`, second preactivation `W^(2)h^(1)`, and prediction `W^(3)ᵀh^(2)/n`; loss is the mean squared residual, and the block mobilities are `(n,1,n)` (lines 32–77). Hidden blocks are independent, with first entries `N(0,1)`, second entries `N(0,1/n)`, and exactly zero readout. All layers train.

Each activation must be real on the real axis, holomorphic on a common strip `|Im z|<a`, and have bounded first derivative on that strip. The explicit constant is

\[
\beta=\max\left\{10,1+\max_\ell|\phi^{(\ell)}(0)|,16/a,
\max_{\ell,\,j=1,2}\sup_{|\operatorname{Im}z|\le a/2}
| (\phi^{(\ell)})^{(j)}(z)|\right\}.
\]

Activation values need not be bounded. Nonaffineness is not an additional hypothesis of the headline compression result, although it can be imposed to match the user's target (lines 82–92).

Inputs have norm `sqrt(d)`. Let `v_a=x_a/sqrt(d)` and recursively define

\[
Q^{(0)}_{ab}=v_a^\top v_b,\qquad
Q^{(\ell)}_{ab}=\mathbb E[\phi^{(\ell)}(Z_a)\phi^{(\ell)}(Z_b)],
\quad Z\sim N(0,Q^{(\ell-1)}).
\]

The theorem assumes

\[
\gamma=\lambda_{\min}(Q^{(L)})>0,\qquad
\lambda=\gamma/m\le1,\qquad
0<Y=\|y\|_2/\sqrt m\le\lambda\beta^{-30L}.
\]

There is no input-rank, label-sign, centering, or orthogonality hypothesis. All problem parameters and activations are fixed separately as width grows (lines 93–114). Taylor covers only the training inputs and finitely many passive sphere inputs declared before initialization; its norm is uniform over those inputs and all physical times, including the fitted endpoint (lines 119–146). Its absolute error is at most `Y/n` and its error relative to independent dense-run variability tends to zero, eventually at every fixed confidence (lines 152–211).

Positive feature-Gram gap is stronger than mere label compatibility. If two inputs coincide, their features coincide at every initialized layer, so two rows of `Q^(L)` coincide and `gamma=0`, even if their labels agree. Thus an arbitrary compatible triple with repetitions is outside this literal theorem. Collapsing duplicates while retaining the original loss gives multiplicity weights; a weighted extension would require an argument, not just a citation of the unweighted theorem. Likewise some activation symmetries can force singularity on distinct antipodal inputs. The gap must be checked for the chosen activation and dataset.

## Why independent dense fitting does not remove the cap

The fitting lemma itself supplies considerably more than loss convergence: a persistent training feature gap, bounded operators and feature RMS, exponential residual decay, finite parameter length, parameter convergence, and uniform predictor tails (lines 283–313). Its proof closes a small-displacement argument using the cap at lines 358–360 and 451–461. A theorem asserting only arbitrary-label fitting would not supply this full interface.

Even replacing the entire fitting lemma with an arbitrary-label theorem giving its quantitative conclusions would leave these independent uses of smallness:

1. **Analytic Gaussian source control.** Put `S=16Y/lambda`. The source proof defines a positive allowance `S_*≤1`, depending on activation/depth coefficients (lines 700–709), and explicitly states that it needs both the fitting lemma's conclusion and `S≤S_*` (lines 872–875). The headline cap establishes this separately (lines 753–868). In particular:
   - The coefficient of `log n` in the cavity variational propagator is `S²D_*/eta_*`; the allowance bounds it by `1/4000`, giving the width power needed by the Gaussian union and remainder estimates (lines 1056–1075).
   - The residual-Hessian trace expansion needs convergent geometric series and bounded sums (lines 1480–1508).
   - The forward/backward scalar feedback requires `D=C_FS²≤1/(8D_0)`, so `4D_0D≤1/2` can be absorbed (lines 1535–1566).
   - The real reference modulus uses `S²Lambda_*/eta_*≤1` (lines 1585–1603).
   These are quantitative small-activity arguments, not consequences of eventual fitting.

2. **Taylor's expanding analytic panels.** The residual-adapted finite-panel source lemma explicitly uses the same allowance (lines 2043–2047). Its proof then uses the real exponential residual envelope and the preceding Gaussian source machinery to obtain analytic disks and the panel count (lines 2093–2239). The displayed count and envelopes use the power bounds that were proved under the cap. Merely knowing `loss(t)→0` supplies neither these disks nor the `O(log n)` real horizon and late-time truncation estimates.

3. **The selected optimizer must itself fit.** The Taylor runtime is the corrected autonomous selected system, not the original dense GF (lines 4787–4864). Its independent fitting proof uses `Y/lambda≤(16H_c sqrt(F_c))^-1` to preserve the selected feature Gram, so that the inverse in its readout remains defined, and to prove global existence, finite parameter length, and fitting (lines 4908–4939). Dense-network fitting says nothing directly about this selected system. The cap also simplifies its endpoint-tail coefficients (lines 4977–4980).

4. **The dense/selected comparison has another absorption.** The corrected-readout comparison has a dissipative term `-2u²` and a possible opposing term bounded by `200(Y/lambda)² F_c u²`. The cap absorbs the latter and permits the integral bounds used to close the comparison (lines 5224–5255). A subsequent estimate uses `4(Y/lambda)J_C≤5/4` (lines 5287–5293). Finally the cap bounds the comparison exponent by `1+sqrt(log(en))` and gives the stated parameter dependence (lines 5321–5357). The text expressly calls this a small-cap proof.

Taylor's own proof imports the analytic panel interface (lines 5788–5797) and then the selected runtime, fitting, cancellation, and endpoint proofs (lines 5830–5839). The final headline assembly retains the same label assumption (lines 7957–7959). Thus the cap is not solely an upstream dense-fitting hypothesis that can be deleted after obtaining a better dense-fitting theorem.

For the relative-error claim there is an additional inherited dependency: the initial fluctuation argument itself only needs the initial feature gap and nonzero labels, but its transfer to positive-time trajectory variability invokes the finite-query analytic source result (lines 3168–3196). That source result also has the allowance above.

## No activation choice admits a unit label under this cap

For two hidden layers the headline assumptions immediately give

\[
Y\le(\gamma/m)\beta^{-60}\le10^{-60}.
\]

For three samples, any label vector containing a label of magnitude one has `Y≥1/sqrt(3)`, so it cannot meet the hypothesis for any activations. The all-one label vector has `Y=1`. Increasing width cannot change this fixed-problem obstruction.

There is also an activation-growth bound showing that arbitrarily large feature gain cannot rescue the cap even if one informally drops the separate condition `gamma/m≤1`. Let `q_ell=sqrt(Q^(ell)_{11})`. Equal input norms give equal feature-Gram diagonals, and Minkowski's inequality with `|phi(0)|≤beta−1` and real Lipschitz constant at most `beta` gives

\[
q_0=1,\qquad q_\ell\le(\beta-1)+\beta q_{\ell-1},
\qquad q_\ell+1\le\beta(q_{\ell-1}+1).
\]

Induction yields `q_ell≤2 beta^ell−1`. Since a positive semidefinite matrix's least eigenvalue does not exceed any diagonal entry,

\[
\gamma\le Q^{(L)}_{11}\le(2\beta^L-1)^2,
\qquad
Y\le\frac{(2\beta^L-1)^2}{m}\beta^{-30L}
<\frac4m\beta^{-28L}.
\]

At `L=2,m=3`, this weaker bound is still below `(4/3)10^-56`, far below `1/sqrt(3)`. Scaling activation amplitudes enlarges the regularity constant as well as the feature Gram; it cannot make a unit label satisfy this sufficient cap.

## Consequence for the research target

An arbitrary-label dense-fitting theorem would be a substantive advance, but the existing complete-trajectory Taylor theorem would still not apply to that entire label range. One would additionally need to extend or replace the analytic-source estimates, selected-runtime global fitting and inverse-Gram control, and the stable all-time comparison and tails. This audit establishes a limitation of the available theorem and proof. It does not establish that complete-trajectory compression for arbitrary fixed finite labels is mathematically impossible.

Complete proof ranges read for this audit: fitting and signed stability 244–531; analytic sources 539–2328; dense variability 2948–3212; sparse selection, selected runtime, and initialized-jet compiler 4605–5501; Taylor panel construction 5763–5898; headline assembly 7914–7961. The polynomial-width and efficient-initialization strengthenings were not independently audited and are not needed for the negative applicability conclusion.
