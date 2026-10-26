# Independent audit B of the correlated cone-stability candidate

Verdict: **PASS for the stated linearly independent training-input theorem,
at the final candidate hash below.** No unresolved mathematical gap was
found in the selected-vector-field decomposition, non-diagonal metric
argument, nonlinear comparison, source count, or all-time passive tail.
This is a study-level mathematical check, not promotion approval.

The candidate explicitly leaves arbitrary linearly dependent nonparallel
training sets unresolved. This audit does not extend its scope.

## Scope, provenance, and frozen inputs

The complete candidate was read, and its delicate estimates were reconstructed
from the allowed dependencies. No other review report or verdict file was
read. The reviewer previously authored the metric-floor derivation in
SPARSE_METRIC_LOWER_BOUND.md; that prior author input was explicitly disclosed
in the assignment. Accordingly this is not a fresh blind review of that
particular lemma. The full cone argument and its coupled stability estimates
were reviewed separately here.

One nonessential wording defect was reported during this audit: the reference
middle matrix need not have a uniformly bounded Hilbert--Schmidt norm.
The author corrected the sentence near candidate equation (25) to distinguish
that norm from the uniformly bounded middle operator norm. The author then
removed an unnecessary uniform first-matrix norm claim from the same passage.
That stronger claim would need an initialization RMS bound beyond the
listed event, whereas the derivative argument uses global real activation
derivative bounds and does not need a first-matrix norm bound. Both corrected
passages were checked. No formula changed, and the estimates below use
neither that first-matrix bound nor a bound on the absolute Hilbert--Schmidt
norm of the reference mixer.

The candidate hashes are:

| Version | SHA-256 |
|---|---|
| Initial candidate read | 539dd8d481724a73eebe7091f2f523150d3d257ce708f7e7191b8fba1ad86476 |
| Final corrected candidate audited | 7e9b3b657996f4b7d3161aa349a9bbacf67aee914617a31856a5da5545032537 |

The permitted dependency hashes checked for this audit are:

| File | SHA-256 |
|---|---|
| CORRELATED_DYNAMICS.md | 21c422f79e6b607f7c661de806178d0e09e3acae1fd67696aff1453b47b0ed41 |
| CORRELATED_ROW_GEOMETRY.md | 95c3b23336c700da0772c7f463ab1a5e85a2d7b301f8238848c9019cdee0653a |
| CORRELATED_TAYLOR_ROUTE.md | 1666e5e2d74a9e6fa21d6f0c93462319e57d75ad310e33755da0b750d89cc462 |
| RAW_TAYLOR_FITTING.md | 8fa46467346af4dada1109b5a539a84a5fc9be2c30eaf9ddef123a1690534b7b |
| TAYLOR_EXTENSION.md | 1d430b0eec5587a672f0206bfb25bffde3af4e3785884f3a6a1d840e1728b5e4 |
| SPARSE_METRIC_LOWER_BOUND.md | 9dc49d33e68997a3b1b98fffed7fe398956827ef93b999193081700c5289d7c4 |
| paper/compact_selected.tex | cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd |

The candidate's final reference to CORRELATED_NEW_STABILITY.md was not read:
it is outside this audit's explicit inputs and is not needed for its positive
theorem. No conclusion here depends on that illustrative controlled-row
counterexample. No experiments were run and the candidate was not edited by
this reviewer.

## Exact selected equations and reference consistency

Here is the complete runtime used in the check. Let \(\widehat v\) be an
input expressed in an orthonormal basis of the declared input span.
Write \(X\) for the selected first matrix, \(S\) for the selected middle
matrix, and \(w_C\) for its readout. Their fixed metrics are \(M_1,M_2\).
For training input \(a\), define
\[
\begin{aligned}
A_a&=X\widehat v_a,& U_a&=\phi_1(A_a),&
Z_a&=SU_a,&H_a&=\phi_2(Z_a),\\
f_a&=\langle w_C,H_a\rangle_{M_2},&
r_a&=f_a-y_a,&
\delta_a&=\phi_2'(Z_a)\odot w_C,&
k_a&=S^*\delta_a,
\end{aligned}
\]
where \(S^*=M_1^{-1}S^\top M_2\), and \(\gamma=2/m\).
In this section all unsubscripted fields in these formulas are selected
fields, not dense fields. The prescribed raw vector field is
\[
\begin{aligned}
F_X&=-\gamma\sum_a r_a\{g(A_a)\odot k_a\}\widehat v_a^\top,\\
F_S&=-\gamma\sum_a r_a\delta_aU_a^\top M_1,\\
F_w&=-\gamma\sum_a r_aH_a.
\end{aligned}
\tag{A1}
\]
Its parameter norm for an increment \((\Xi,\Sigma,\omega)\) is
\[
\|(\Xi,\Sigma,\omega)\|^2
=\operatorname{tr}(\Xi^\top M_1\Xi)
 +\|M_2^{1/2}\Sigma M_1^{-1/2}\|_F^2
 +\|\omega\|_{M_2}^2.
\tag{A2}
\]
The passive observation uses the same forward map with its own
\(\widehat v\); no passive label enters (A1).

The first reference matrix is the restriction of the dense first matrix
on this input span. The reference readout is the restricted dense readout.
The reference middle matrix is the initialized paired selected mixer plus
the time integral of restricted dense rank-one writes. Hence first
preactivations at the reference equal the dense restrictions exactly.
The reference middle matrix has bounded metric operator norm: its
initialized term is bounded by exact source isometry, and each learned
rank-one term has norm bounded by the product of the restricted source
norms. Their residual-weighted integral is finite.

Write a superscript \(d\) for a dense field restricted to the selected
coordinates, and evaluate selected fields at the reference. The source
action estimates give
\[
\|S_RU_a^d-Z_a^d\|_{M_2}\le C\eta,\qquad
\|S_R^*\delta_a^d-k_a^d\|_{M_1}\le C\eta.
\tag{A3}
\]
The paired-source defects and the bounded metric multiplication constants
remain valid after the diagonal floor. Since \(A_a=A_a^d\) at the reference,
\[
\begin{aligned}
\|U_a-U_a^d\|_{M_1}&=0,\\
\|Z_a-Z_a^d\|_{M_2}+\|H_a-H_a^d\|_{M_2}
 +|r_a-r_a^{\rm dense}|&\le C\eta,\\
\|\delta_a-\delta_a^d\|_{M_2}
 +\|k_a-k_a^d\|_{M_1}&\le Cn^{1/4}\eta.
\end{aligned}
\tag{A4}
\]
The last line uses the actual restricted dense readout, whose coordinate
maximum is \(Cn^{1/4}\). These are estimates of actual forward evaluation
at the reference, not an identification of reference restrictions with
recomputed fields.

Subtracting (A1) from the reference derivative, one changed factor at a
time, proves a defect bounded by a polynomial times \(\eta\). In fact
\(Cn^{1/4}\eta\) suffices with these interfaces, so candidate equation (18),
which uses \(Cn^3\eta\), is safe. Exact common parameter initialization
holds, including the initialized middle mixer recomputed using the new
metrics.

## Full Jacobian decomposition under a non-diagonal metric

For an arbitrary perturbation \((\Xi,\Sigma,\omega)\), direct differentiation
gives
\[
\begin{aligned}
dA_a&=\Xi\widehat v_a,&
dU_a&=g(A_a)\odot dA_a,\\
dZ_a&=\Sigma U_a+S\,dU_a,&
dH_a&=\phi_2'(Z_a)\odot dZ_a,\\
dr_a&=\langle\omega,H_a\rangle_{M_2}
       +\langle w_C,dH_a\rangle_{M_2},\\
d\delta_a&=\phi_2'(Z_a)\odot\omega
       +\{w_C\odot\phi_2''(Z_a)\}\odot dZ_a,\\
dk_a&=\Sigma^*\delta_a+S^*d\delta_a.
\end{aligned}
\tag{A5}
\]
In particular the formula for \(dr_a\) does not move a diagonal gate through
\(M_2\). Such a commutation would be false in general and is unnecessary.

The derivatives of the three update blocks are exactly
\[
\begin{aligned}
dF_X=-\gamma\sum_a\big[
 &(dr_a)\{g(A_a)\odot k_a\}
 +r_a\{g'(A_a)\odot dA_a\odot k_a\}\\
 &+r_a\{g(A_a)\odot dk_a\}\big]\widehat v_a^\top,\\
dF_S=-\gamma\sum_a\big[
 &(dr_a)\delta_aU_a^\top
 +r_a(d\delta_a)U_a^\top
 +r_a\delta_a(dU_a)^\top\big]M_1,\\
dF_w=-\gamma\sum_a\big[
 &(dr_a)H_a+r_a\,dH_a\big].
\end{aligned}
\tag{A6}
\]
At the reference, the forward maps in (A5) have norm \(O(1)\) as maps
from (A2), and \(dr_a\) has norm \(O(1)\). Every residual-free direction
in (A1) is also bounded. The readout maximum \(Cn^{1/4}\) gives
\[
\|d\delta_a\|_{M_2}+\|dk_a\|_{M_1}
\le Cn^{1/4}\|(\Xi,\Sigma,\omega)\|.
\tag{A7}
\]
Thus the only term in (A6) not covered by
\(C(1+n^{1/4}R)\) is the first-gate variation
\[
-\gamma\sum_a r_a\,g'(A_a)\odot dA_a\odot k_a\,
          \widehat v_a^\top.
\]
Replace its coefficient \(r_ak_a\) by the dense coefficient
\(r_a^{\rm dense}k_a^d\). By (A4) and the metric floor,
\[
\|k_a-k_a^d\|_\infty\le Cn^{3/4}\eta,\qquad
\|k_a^d\|_\infty\le C\sqrt n.
\]
The resulting Jacobian error is at most \(Cn^{3/4}\eta\), and hence at
most \(Cn^3\eta\). The retained row block is exactly candidate equation
(10), with the original dense \(q_{ja}=r_a^{\rm dense}k_{ja}^{\rm dense}\).
Equations (A5)--(A7) exhaust the first, middle, readout, and residual
derivatives. They prove candidate equations (19)--(20) without hiding a
first-carrier maximum in the remainder operator \(E(t)\).

The rowwise propagator bound also survives the non-diagonal metric.
Indeed, the first-matrix norm is sandwiched between the diagonal
\(D_+\)-weighted row norm and \(1/\sqrt5\) times that norm. A rowwise
operator with all Euclidean row norms at most \(L\) therefore has induced
first-matrix norm at most \(\sqrt5L\). The other parameter blocks are
identities for the stiff propagator. This proves candidate equation (21)
with one absolute factor \(\sqrt5\), not a factor per row or per infinitesimal
time step. No lower metric eigenvalue is used in this part.

## Dense variation, displacement, and propagator exponent

The dense derivative estimates in candidate equations (5)--(6) follow
directly from
\[
\|\dot k_a\|_2/\sqrt n\le Cn^{1/4}R,\qquad
\|\dot r\|_2\le CR,\qquad
\|k_a\|_\infty\le C\sqrt n.
\]
Their integrated maximum bound is \(Cn^{3/4}\), as claimed. Both the
pointwise residual bound and its integrability are needed for the
\(R^2\) term and are available on the dense event.

The strengthened slab argument gives displacement, rather than merely
position, uniformly from any starting point: the far-start case already
has that conclusion; in the near-start case the projection of the initial
point onto the active span is \(O(R_*)\). Applying the original slab norm
bound there and using the triangle inequality proves the displacement
version. Applying it on any suffix with leakage at most one proves the
uniform \(C\ell_n^{1/4}\) row displacement bound.

The linearly independent input vectors have fixed dual vectors. The
candidate's signed dual sum annihilates every low direction, so pairing it
with the full row velocity gives exactly the nonnegative high-control
quantity. Integrating on any subinterval of one common window proves
equation (9). This is the precise point where linear independence enters.

The cutoff calculation is valid for sufficiently large \(n\):
\[
e^{b_n^4}=E_n=\varepsilon L_n/\ell_n,\qquad
b_n^3\le C\ell_n^{3/4}.
\]
Inside the cutoff, the logarithmic derivative of \(g\), multiplied by the
high-control displacement integral, costs \(C\varepsilon L_n\).
Outside it, eventual monotonicity of \(|g'|\) gives
\(C\varepsilon L_n\ell_n^{-1/4}e^{-E_n}\).
The low controls cost \(CM_n(t-s)\). This proves the row-integral
bound for every subinterval, which is stronger than a whole-window bound
and is exactly what variation of constants needs.

The perturbation \(E(t)\) in the full Jacobian is \(O(n^{1/4})\) when
\(\eta\le n^{-4}\). On each common window, variation of constants gives
\[
\|P(t,s)\|\le a_n
 \exp\{(A_n+Ca_nn^{1/4})(t-s)\}.
\]
Multiplying at most \(J_n+1\) such estimates produces the claimed logarithmic
bound. Choosing \(C_1\varepsilon<1/16\) makes
\(a_nn^{1/4}\le Cn^{5/16}\), which is below the retained
\(n^{3/8}\) contribution. Therefore
\[
\Gamma_n=C\{n^{3/8}L_n^2+\sqrt nL_n^2e^{-\varepsilon L_n/\ell_n}\}
\]
is a valid uniform propagator exponent. Both its terms are
\(o(\sqrt n/L_n^b)\) for every fixed \(b>0\). No integral of a row maximum
has been replaced by a maximum of row integrals.

## A direct polynomial nonlinear-remainder check

The metric floor gives, in either selected layer,
\[
\|x\odot y\|_M\le5\sqrt n\,\|x\|_M\|y\|_M.
\tag{A8}
\]
On the real unit tube around the reference, the middle operator norm and
readout metric norm are bounded. The first activation and the first three
scalar activation derivatives are bounded on the real axis. The second
activation has bounded first three derivatives and vanishes at zero.
Consequently the forward, backward, output, and residual norms are bounded
uniformly on this tube.

The following table records operator-norm bounds for first and second
parameter derivatives there. The symbols refer to the selected formulas
above; constants depend only on the fixed problem.

| Quantity | First derivative | Second derivative |
|---|---:|---:|
| \(A_a\) | \(C\) | \(0\) |
| \(U_a\) | \(C\) | \(C\sqrt n\) |
| \(Z_a,H_a\) | \(C\) | \(C\sqrt n\) |
| \(f_a,r_a\) | \(C\) | \(C\sqrt n\) |
| \(\delta_a,k_a\) | \(C\sqrt n\) | \(Cn\) |
| \(g(A_a)\odot k_a\) | \(C\sqrt n\) | \(Cn\) |
| Full vector field \(F_C\) | polynomial | \(Cn\) |

For example \(D^2U_a=g'(A_a)\odot DA_a\odot DA_a\) uses (A8) once.
In \(D^2\delta_a\), the most expensive term is
\(w_C\odot\phi_2'''(Z_a)\odot DZ_a\odot DZ_a\), which uses (A8) twice
and costs \(Cn\). The term involving \(w_C\odot D^2Z_a\) has the same
bound. Differentiating \(S^*\delta_a\) adds only bounded adjoint actions
and first derivative terms. Differentiating \(g(A_a)\odot k_a\) twice
again uses at most two products from (A8).
For the middle update, the weighted Hilbert--Schmidt norm of
\(\delta U^\top M_1\) equals \(\|\delta\|_{M_2}\|U\|_{M_1}\), so no
coordinate count is introduced by that outer product.

These rules and the product formula for \(r_a\) times each update direction
prove the final table entry. The actual second derivative bound \(Cn\)
is stronger than necessary; it verifies the candidate's \(Cn^3\|z\|^2\)
Taylor remainder. The absolute Hilbert--Schmidt norm of the reference
middle matrix is absent from every estimate. Its increment norm controls
its operator increment, which is all that is used.

Using the propagator and forcing defects in the exact perturbation equation
gives candidate equation (26). Substitution of
\[
e_*=n^{-B}e^{-\Gamma_n},\qquad
\eta=n^{-2B-5}e^{-2\Gamma_n}
\]
makes the nonlinear and source terms, divided by \(e_*\), respectively at
most \(CT_n n^{3-B}\) and \(CT_n n^{-B-2}\). For \(B>5\) both tend to
zero. The first-exit comparison is therefore valid and closes inside the
unit tube. It does not assume linear stability alone controls nonlinear
errors.

## Source compilation, storage, and all-time endpoint

The proof's common control windows are used only to estimate the propagator.
Their endpoints need not be known in setup, represented by origin jets,
stored, or evaluated at runtime. The actual compiler uses the existing
deterministic uniform source disks, giving
\(O(\sqrt nL_n^{5/2})\) panels through \(T_n=DL_n/\lambda\).
The required Taylor degree is \(O(\Gamma_n+L_n)\), since
\(\log(1/\eta)=2\Gamma_n+O(L_n)\). The source and initialized-image pairs,
including the correlated raw-kernel tangent sources, retain their exact
pairing through the finite-origin-jet construction.

Multiplying the panel and degree bounds gives
\[
Q_n\le C\{n^{7/8}L_n^{9/2}
        +nL_n^{9/2}e^{-\varepsilon L_n/\ell_n}\}=o(n).
\]
The diagonal floor adds no index and only changes absolute constants.
Metrics, their inverses or factorizations, and selected mixers require
\(O(Q_n^2)\) coordinates; all remaining fixed and moving arrays have the
counts already charged in the source-to-runtime construction. The squared
bound and \(2ab\le a^2+b^2\) prove candidate equation (3). No initialized
dense mixer, dense source basis, trajectory partition, or Taylor array
remains in the retained state.

For the terminal argument, the correlated augmented sources are exactly
the fields needed for the raw first-block term:
\[
q_{ba}=g(A_b)\odot g(A_a)\odot k_a,\quad
u_{ba}=\phi_2'(Z_b)\odot\delta_a,\quad
t_{ba}=\phi_2'(Z_b)\odot Wq_{ba}.
\]
Their paired action and scalar pairing estimates prove the anchored
kernel comparison
\[
\|K_C^{\rm raw}(\Theta)-K_n(T_n)\|_{\rm op}
\le C\sqrt n\{\|\Theta-\Theta_R(T_n)\|+\eta\}.
\]
This uses only the metric multiplier constant and actual dense coordinate
maxima, so replacing that constant by \(\sqrt5\) leaves its width order
unchanged. The selected raw kernel can be nonsymmetric; it is its symmetric
part that inherits the dense positive gap on a ball of radius
\(c/\sqrt n\).

Choose \(D,B\) sufficiently large for the desired accuracy. At \(T_n\),
both the parameter error and the actual selected residual are inverse
polynomial and much smaller than that ball radius. Within the ball the
exact raw residual equation gives exponential decay, while the exact
selected velocity bound is \(C\rho_C\). Its remaining parameter travel
is bounded by \(C\rho_C(T_n)\), so first exit is impossible.
At each fixed width the metric is positive definite, so the resulting
bounded trajectory extends globally and finite remaining length yields
parameter convergence and exact fitting.

For any declared passive input, differentiating the same raw forward map
gives a uniformly bounded derivative in the selected parameter norm on
this ball. Thus its selected tail is at most \(C\rho_C(T_n)\).
The dense passive tail is at most \(Ce^{-\lambda T_n}\) by the dense
remaining-length bound and bounded dense observation derivative.
Comparing both tails to their values at \(T_n\) proves uniform passive
accuracy through the fitted endpoint. No output correction, stopping
clock, or assumed selected fitting is being substituted for this argument.

If all labels vanish, the common zero readout gives stationary initialized
dynamics and the conclusions are exact. No step above divides by the
residual, so this case creates no singularity.

## Final assessment

The corrected candidate supplies a complete subquadratic exact-real
compression argument for every fixed linearly independent unit training
set, arbitrary fixed labels, and a fixed passive panel, on the stated dense
and row-maximum events. Its constants and sufficiently large width
threshold may depend on the fixed problem and requested accuracy.
The probability, initialization model, canonical dense mobilities, source
information restrictions, raw selected architecture, and all-time scope
are preserved.

The only issue found by this audit was the corrected distinction between
reference operator and Hilbert--Schmidt norms. The additional removal of
the unnecessary first-matrix norm claim was also checked. There are no outstanding blocking
findings in this audit. The broader theorem for linearly dependent
nonparallel data remains open, as the candidate states.
