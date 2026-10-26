# Scoped audit of correlated cone stability and independent-run comparison

Date: 2026-10-15.

**Verdict: PASS for the stated scope at the hashes below.** The cone argument proves initialized all-time raw compression with \(o(n^2)\) retained exact-real state for fixed **linearly independent** training inputs. The sparse-metric dependency and the independent-run separation argument also pass. I found no remaining mathematical gap in these statements after the norm wording correction recorded below.

This is an internal scoped mathematical audit, not approval for promotion into maintained theory. No experiment was run. No claim is made here about compression for linearly dependent training inputs, finite-bit storage, efficient setup, or an optimal separation scale.

## Frozen inputs and independence

The three audited files have SHA-256 hashes:

| File | SHA-256 |
|---|---|
| CORRELATED_CONE_STABILITY.md | 7e9b3b657996f4b7d3161aa349a9bbacf67aee914617a31856a5da5545032537 |
| SPARSE_METRIC_LOWER_BOUND.md | 9dc49d33e68997a3b1b98fffed7fe398956827ef93b999193081700c5289d7c4 |
| CORRELATED_RUN_COMPARISON.md | 7db02b1bce79f69e00c4f246bd9c320090618d66a2325be7fe984c696ffd8971 |

I read the complete candidate and metric dependency, their permitted relevant dependencies, and the complete run-comparison note. The scientific input boundary was the supervisor's named own-study files and the current paper. I did not read another reviewer's report, another study, or the archived book. The required canonical-notation, rigorous-proof, and research-process instructions were applied.

The dependency versions checked were:

| File | SHA-256 |
|---|---|
| CORRELATED_DYNAMICS.md | 21c422f79e6b607f7c661de806178d0e09e3acae1fd67696aff1453b47b0ed41 |
| CORRELATED_ROW_GEOMETRY.md | 95c3b23336c700da0772c7f463ab1a5e85a2d7b301f8238848c9019cdee0653a |
| CORRELATED_TAYLOR_ROUTE.md | 1666e5e2d74a9e6fa21d6f0c93462319e57d75ad310e33755da0b750d89cc462 |
| RAW_TAYLOR_FITTING.md | 8fa46467346af4dada1109b5a539a84a5fc9be2c30eaf9ddef123a1690534b7b |
| TAYLOR_EXTENSION.md | 1d430b0eec5587a672f0206bfb25bffde3af4e3785884f3a6a1d840e1728b5e4 |
| paper/compact_foundations.tex | 44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a |
| paper/compact_selected.tex | cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd |

The two paper paths are relative to the repository root; the other paths are relative to this study. I previously authored the separately scoped carrier-moment continuation note. I did not author the cone candidate, metric dependency, or run-comparison proof. The carrier-moment note is not a premise of this audit.

I independently identified and reported the norm-wording issue below before receiving the supervisor's coordination message that another reviewer had identified the same sentence. No other review text was accessed. The supervisor subsequently requested the separate run-comparison check.

## Resolved finding

The original cone candidate asserted near (25) that all reference parameter and source norms were uniformly bounded. In the declared parameter norm, the middle matrix has a Hilbert–Schmidt norm; the available estimates uniformly bound its **operator** norm, not necessarily its Hilbert–Schmidt norm. A first-matrix norm bound was also unnecessary for the derivative argument.

The final candidate now explicitly distinguishes the bounded feature, readout, and middle-operator norms from the potentially growing middle Hilbert–Schmidt norm. It states that first-matrix values enter through globally bounded real activation derivatives. This resolves the finding without changing a formula or theorem. The direct derivative ledger below verifies that the corrected bounds suffice.

## Setup checked

For fixed unit training inputs \(v_1,\ldots,v_m\in\mathbb R^d\), define
\[
 A_a=Bv_a,\quad U_a=\phi_1(A_a),\quad Z_a=WU_a,\quad
 H_a=\phi_2(Z_a),\quad f_a=n^{-1}w^\top H_a,
\]
\[
 r_a=f_a-y_a,\qquad
 \delta_a=w\odot\phi_2'(Z_a),\qquad k_a=W^\top\delta_a.
\]
The first activation satisfies \(g=\phi_1'=c\exp(-\exp(z^4))\), is odd, and has limits \(\pm1\). The second activation is \(\phi_2(z)=z(1+z^2)^{-1/4}\). The Gaussian initialization, squared loss, and mobilities \((n,1,n)\) are the canonical ones in the candidate.

Write \(R=\|r\|_2\), \(L_n=\log(en)\), and \(\ell_n=\log\log(e^e+n)\). The established dense event supplies bounded normalized forward/backward norms, bounded \(\|W\|_{\mathrm{op}}\), \(\|w\|_\infty\le Cn^{1/4}\), exponentially decaying \(R\), and \(\int_0^\infty R\,dt\le C\). The row-maximum event is needed later for complex source disks; it is not needed for the stronger displacement estimate.

## Dense variation, displacement, and common windows

The exact tangent kernel has bounded operator norm on the dense event, so \(\|\dot r\|_2\le CR\). Differentiating \(\delta_a\) and \(k_a\) gives
\[
 n^{-1/2}\|\dot k_a\|_2\le Cn^{1/4}R.
\]
For \(q_{ja}=r_a k_{ja}\), coordinate conversion from normalized Euclidean norm gives
\[
 \max_{j,a}|q_{ja}|\le C\sqrt n,\qquad
 \max_{j,a}|\dot q_{ja}|
 \le C\sqrt n R+Cn^{3/4}R^2.
\]
The claimed total variation \(Cn^{3/4}\) follows because \(R\) is bounded and integrable. No adaptive-Gaussian independence or stronger carrier moment is used.

The strengthened slab argument is valid. In the large-initial-projection case, the original trapping proof already controls displacement. In the complementary case, the initial projection onto the span of the directions has norm at most \(DQ^mR_*\); the original norm bound and a triangle inequality give displacement at most \((2DQ^m+C_{\rm geom})R_*\). Here \(D,Q,R_*,C_{\rm geom}\) are the constants and slab radius of the row lemma. The orthogonal component is constant. Applying this version on every suffix of the row trajectory, with control budget \(C\sqrt n\), gives
\[
 \sup_{s\le t}\|B_{j:}(t)-B_{j:}(s)\|_2\le C\ell_n^{1/4}.
\]
The bound is independent of the initial row norm.

Partitioning by increments \(M_n=n^{3/8}\) of
\[
 V(t)=\int_0^t\max_{j,a}|\dot q_{ja}(u)|\,du
\]
gives at most \(Cn^{3/8}\) common windows. Each high control, defined by \(|q_{ja}(s_0)|>2M_n\), keeps its sign; every low control remains at most \(3M_n\).

Linear independence supplies dual vectors \(v_a^*\). For a fixed row and window,
\[
 l_j=-\sum_{a\ {\rm high}}\operatorname{sign}(q_{ja}(s_0))v_a^*
\]
annihilates all low directions and pairs the high velocity with the nonnegative quantity \((2/m)\sum_{\rm high}|q_{ja}|g(A_{ja})\). Integrating on **any subinterval** of the window and using displacement proves
\[
 \int_s^t\sum_{\rm high}|q_{ja}|g(A_{ja})\,du
 \le C\ell_n^{1/4}.
\]
This is the precise place where the linearly independent input assumption is essential.

## Row propagators and coupled linearization

The large first-row block of the Jacobian is
\[
 D_j(t)=-\frac2m\sum_a q_{ja}(t)g'(A_{ja}(t))v_av_a^\top.
\]
For \(E_n=\varepsilon L_n/\ell_n\) and \(b_n=(\log E_n)^{1/4}\),
\[
 \sup_{|z|\le b_n}\frac{|g'(z)|}{g(z)}
 \le C\varepsilon L_n\ell_n^{-1/4},\qquad
 \sup_{|z|>b_n}|g'(z)|
 \le C\varepsilon L_n\ell_n^{-1/4}e^{-E_n}.
\]
The latter follows by differentiating the logarithm of \(z^3e^{z^4-e^{z^4}}\). The constants can be fixed independently of sufficiently small fixed \(\varepsilon\); the width threshold may depend on it.

Splitting into low controls, high controls inside the cutoff, and high controls outside gives on every window subinterval
\[
 \int_s^t\|D_j(u)\|_{\rm op}\,du
 \le C_1\varepsilon L_n+A_n(t-s),\qquad
 A_n=C_2\{n^{3/8}+\sqrt nL_ne^{-E_n}\}.
\]
Thus the individual row propagator is bounded by
\(e^{C_1\varepsilon L_n}e^{A_n(t-s)}\).

The selected metric is uniformly comparable, with factor five, to a diagonal metric. Hence the direct sum of these row propagators costs only an extra factor \(\sqrt5\), without a factor depending on the selected row count or the minimum diagonal weight.

For the reference selected trajectory, the remaining Jacobian terms obey
\[
 \|E(t)\|\le C(1+n^{1/4}R(t))+Cn^3\eta,
\]
where \(\eta\) is the source tolerance. The carrier derivative contains
\(\phi_2'(Z)\odot dw+w\odot\phi_2''(Z)\odot dZ\); the reference readout maximum is \(Cn^{1/4}\). Observation derivatives have norm \(O(1)\), and the residual-free update directions have norm \(O(1)\). Differences between fresh reference fields and restricted dense fields are absorbed by the stated polynomial source error. No first-carrier maximum is implicitly included in \(E\).

With \(a_n=C_3e^{C_1\varepsilon L_n}\), variation of constants gives on one common window
\[
 \|P(t,s)\|\le a_n
       \exp\{(A_n+Ca_nn^{1/4})(t-s)\}.
\]
Concatenating the common windows proves the candidate's global logarithmic bound. Choosing \(C_1\varepsilon<1/16\), and using \(T_n=O(L_n)\), yields
\[
 \sup_{s\le t\le T_n}\|P(t,s)\|\le e^{\Gamma_n},\qquad
 \Gamma_n=C\{n^{3/8}L_n^2+
       \sqrt nL_n^2e^{-\varepsilon L_n/\ell_n}\}.
\]
For every fixed \(b>0\), \(\Gamma_n=o(\sqrt n/L_n^b)\). There is no invalid exchange of a row maximum with a time integral.

## Sparse-metric algebra

I checked both constructions in SPARSE_METRIC_LOWER_BOUND.md against the paper's concrete barrier algorithm.

For the original weights, the shifted lower-barrier gap is at least two, the frame vectors have squared norm at most one, and the lower-potential increment is at least \(1/(324r)\), where \(r\) is the source-space dimension. Consequently the lower selection quantity satisfies \(L(v_i)\le81r\), every admissible update has weight \(t\ge1/(81r)\), and the normalized positive diagonal weights obey
\[
 (D_0)_{ii}\ge(486nr^2)^{-1},\qquad
 M_0\succeq(1944nr^2)^{-1}I.
\]
The existence of an admissible update follows from the sums of the upper and lower selection criteria, bounded respectively by \(2/3\) and below by \(2/3\). The rank-one inverse identities preserve both potentials and strict barriers. These statements cover every admissible sequence of choices.

For the stronger construction used by the cone proof, let \(P\) be the restricted RMS-orthonormal source basis, let \(D\) be its original diagonal weights, and put
\[
 D_+=D+n^{-1}I,\quad Q=P^\top D_+P,\quad
 F=D_+^{1/2}PQ^{-1/2}.
\]
Restriction gives \(P^\top P/n\preceq I\), so \(I\preceq Q\preceq5I\) and \(F^\top F=I\). The candidate's formula
\[
 M=D_+^{1/2}\{I+F(Q^{-1}-I)F^\top\}D_+^{1/2}
\]
therefore gives
\[
 P^\top MP=I,\quad D_+/5\preceq M\preceq D_+,\quad
 M\succeq(5n)^{-1}I,\quad
 \mathbf1^\top D_+\mathbf1\le5.
\]
The exact-metric formulas in the candidate and dependency are algebraically equivalent. Exact source inner products and paired initialized actions are preserved. No coordinates are added.

In particular,
\[
 \|\operatorname{diag}(a)\|_{M\to M}\le\sqrt5\|a\|_\infty,
 \qquad \|z\|_\infty\le\sqrt{5n}\|z\|_M.
\]
The same comparison applies to vector-valued rows and to the selected parameter product norm.

## Explicit nonlinear derivative check

This supplies a direct check of the polynomial remainder after the resolved wording correction. All orders below are uniform on a unit real parameter ball about the reference trajectory, for unit parameter directions in the selected product norm.

The metric norms of \(U,Z,H,w,\delta,k\) and the middle **operator** norm are bounded. For the middle matrix, a unit Hilbert–Schmidt perturbation has operator norm at most one. First-matrix values need no norm bound: \(\phi_1\) is bounded, and the needed real scalar derivatives of both activations are globally bounded.

The metric inequalities imply
\[
 \|x\odot y\|_M\le5\sqrt n\,\|x\|_M\|y\|_M.
\]
Products of three variable factors consequently cost \(O(n)\). Bounded coordinate multipliers cost \(O(1)\). The derivative orders are:

| Object | First derivative | Second derivative |
|---|---:|---:|
| \(U,Z,H\) | \(O(1)\) | \(O(\sqrt n)\) |
| \(r=f-y\) | \(O(1)\) | \(O(\sqrt n)\) |
| \(\delta=w\odot\phi_2'(Z)\), \(k=W^*\delta\) | \(O(\sqrt n)\) | \(O(n)\) |
| Residual-free update directions | \(O(\sqrt n)\) | \(O(n)\) |

Here \(W^*\) denotes the adjoint in the selected source metrics, and each residual-free update direction itself has norm \(O(1)\). The ordinary first matrix has a linear preactivation map; its second derivative vanishes. The outer-product middle update uses the Hilbert–Schmidt identity for rank-one operators and introduces no additional dimension factor.

Writing the full vector field \(F_C\) as the finite sum of residuals times these directions gives \(\|D^2F_C\|\le Cn\) on this ball. Taylor's integral formula thus implies the weaker \(Cn^3\|z\|^2\) remainder used in candidate (25). No uniform bound on the middle Hilbert–Schmidt norm is required.

For \(e(t)=\|\Theta_C(t)-\Theta_R(t)\|\), combining this remainder with the source defect and propagator gives
\[
 e(t)\le Cn^3e^{\Gamma_n}\int_0^t(\eta+e(u)^2)\,du.
\]
For \(e_*=n^{-B}e^{-\Gamma_n}\) and
\(\eta=n^{-2B-5}e^{-2\Gamma_n}\), the two contributions divided by \(e_*\) are at most
\[
 CT_n n^{3-B},\qquad CT_n n^{-B-2}.
\]
They close the strict first-exit bootstrap for fixed \(B>5\). Increasing \(B\) supplies any prescribed inverse-polynomial prediction accuracy.

## Source count, initialization, and all-time continuation

The ordinary-coordinate complex source radius from the named Taylor dependency is at least \(cn^{-1/2}L_n^{-3/2}\). The trained first-row maximum supplies this radius uniformly over the logarithmic horizon and fixed passive panel. There are \(O(\sqrt nL_n^{5/2})\) half-radius panels. The source precision has logarithm \(2\Gamma_n+O(L_n)\). Including the finite collection of augmented tangent sources therefore gives
\[
 Q_n\le C\sqrt nL_n^{5/2}(\Gamma_n+L_n)
 \le C\{n^{7/8}L_n^{9/2}
           +nL_n^{9/2}e^{-\varepsilon L_n/\ell_n}\}=o(n).
\]
Squaring gives the stated retained-state estimate. The second term only gives a subpolynomial saving relative to \(n^2\); the theorem correctly claims \(o(n^2)\), not a fixed polynomial saving for the total bound.

The finite-origin-jet compiler uses the established analytic rectangle and source bounds. The common control-window endpoints enter only the proof. They are neither runtime data nor later trained-state input. The metric modification preserves the exact source identities needed by the compiler and adds no asymptotic storage.

The correlated augmented-source kernel formula includes the cross-input Gram factor \(v_a^\top v_b\). The named dependency controls its difference from the dense kernel by \(C\sqrt n(e+\eta)\). Near the fixed terminal reference, a ball of radius \(c/\sqrt n\) consequently retains a positive symmetric part of the raw selected kernel.

At a sufficiently large fixed multiple of \(\log n\), the selected residual and parameter error are arbitrarily small inverse powers. Within this ball the residual decays exponentially, while parameter velocity is bounded by a constant times residual norm. The remaining travel is smaller than the ball radius, closing the first-exit argument. This gives global continuation, finite total travel, fitted predictions, and parameter convergence. Passive observation derivatives remain bounded on the ball, so dense and selected tails preserve the stated all-time passive error. This argument uses the correlated dense gap, not a small-label theorem. Zero labels give the stationary zero-output case directly.

## Independent-run comparison

**PASS** at the run-comparison hash above. Its separation claim allows any fixed nonparallel, nonduplicate unit inputs; linear independence is needed only when invoking the cone compression theorem for the numerator.

For \(b\sim N(0,I_d)\), define \(u(b)_a=\phi_1(b^\top v_a)\). The initial covariance \(Q=\mathbb E[u(b)u(b)^\top]\) is positive definite: a zero quadratic form forces a continuous linear combination of features to vanish everywhere; scaling \(b\) to infinity then forces orthogonality to every sign vector, which span the sample space for the stated inputs. Entrywise Chebyshev and a union bound correctly yield the \(O(1/n)\) exceptional probability for
\(c_-I\preceq U^\top U/n\preceq c_+I\), with fixed \(0<c_-\le c_+<\infty\).

For \(Z\sim N(0,C)\) with covariance in that spectral interval and \(y\ne0\), condition on all but a coordinate with nonzero label. The conditional variance is bounded above and below. The inverse derivative
\[
 \frac1{\phi_2'(z)}
 =\frac{(1+z^2)^{5/4}}{1+z^2/2}
 \le2(1+|z|^{1/2})
\]
and the bounded second moment of the conditional Gaussian mean give a uniform bounded density \(p_T\), with \(\|p_T\|_\infty\le L_y\), for \(T=\sum_a y_a\phi_2(Z_a)\). Thus
\[
 p_{T^2}(v)\le L_yv^{-1/2},\qquad
 \|p_{T_1^2+T_2^2}\|_\infty\le\pi L_y^2
\]
for independent copies \(T_1,T_2\). Further independent convolution does not increase this supremum.

Conditional on the first matrix, the second preactivation rows are independent Gaussians. Since the readout is zero initially,
\[
 S_n=y^\top\dot f_n(0)
 =\frac2{mn}\sum_{i=1}^n
       \left(\sum_a y_a\phi_2(Z_{ia}(0))\right)^2.
\]
Its conditional density is \(O(n)\) on the covariance event. Conditioning additionally on the independent second initialization is legitimate and gives, after adding the covariance-event failure,
\[
 \mathbb P(|S_n-\widetilde S_n|\le n^{-2})\le C/n.
\]
Here tildes designate the independent dense run. The proof correctly adds dense-training and row-event failures afterward; it does not condition the density calculation on those trajectory events.

The complex source disk has radius \(r_n=cn^{-1/2}L_n^{-3/2}\) and yields
\(\max_a|f_a''(t)|\le CnL_n^3\) for \(0\le t\le r_n/4\).
At \(t_n=n^{-4}\), the Taylor remainder for
\(h(t)=y^\top(f_n(t)-\widetilde f_n(t))\) is
\(O(n^{-7}L_n^3)=o(n^{-6})\). Hence, with probability at least \(1-C/n\),
\[
 \|f_n-\widetilde f_n\|_{\mathcal X}
 \ge \frac{n^{-6}}{2\|y\|_1}
\]
on any fixed panel \(\mathcal X\) containing the training inputs. Here the norm is the supremum of absolute prediction difference over that panel and all \(t\in[0,\infty]\). Combining this with an \(n^{-8}\) all-time compression numerator gives the claimed ratio at most \(2\|y\|_1n^{-2}\).

The note explicitly excludes zero labels from the ratio claim, correctly allows dependent inputs for dense-run separation alone, and makes no central-limit or optimal-scale assertion.

## Final claim boundary

At the recorded hashes, the cone theorem, both sparse-metric constructions, and the independent-run comparison have passed this scoped algebraic audit. The earlier norm-wording finding is resolved. General linearly dependent correlated-input compression remains outside the proved result; no result in this report fills that gap.
