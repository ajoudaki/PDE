# Audit of the degree-exact third-step population engine

Date: 2026-10-17.

**Verdict: PASS for the third-step formula implementation and its stated
degree-exact quadrature rules.** No substantive mathematical or programming
defect was found. The original-source derivatives are taken before
conditioning, the necessary derivative covariance term is retained, and
all source-normalization and readout factors match the supplied recurrence.
The three prescribed numerical controls passed.

The audit covers updates through step three, conditional on the supplied
population identification. Its numerical execution covers only the three
preselected controls at \(h=0.1\), with one quadrature-order refinement.
It does not validate every case of the concurrently running grid, later
steps, or an all-horizon fitting claim.

## Scope, independence, and hashes

The all_steps_obstruction agent performed this review in a reused context.
It is **not blind** and is not a promotion review. The reviewer did not
author the third-step candidate. Earlier task context included research
and the two-step audit; this assignment read only the selected RESULT.md,
CIRCLE_GRID_PLAN.md, CIRCLE_GRID_EXACT.py, and CIRCLE_THREE_STEP.py.
Required rigorous-proof and canonical neural-network notation instructions
were applied. Both code files were read completely. Previously read source
and plan contents were reused only after confirming their unchanged hashes.

| Input | SHA256 |
|---|---|
| studies/three_input_explicit_tp_geometry_20261016/RESULT.md | d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc |
| CIRCLE_GRID_PLAN.md | 3f6a5c995e940f4238b472f469645d0ef00c2e4a6d80053b806fcb40df01261b |
| CIRCLE_GRID_EXACT.py | 0e239308cf4e955cab12e0abfbc2e9fd5333b13d48f3576acec9e568141b3485 |
| CIRCLE_THREE_STEP.py | 95effe2ec5ffb289b8688f3086e5a192b3d86d398c6df31d35fb36dca0d22487 |

The source identification theorem is the assigned scientific dependency,
not a theorem independently reproved in this audit.

## Source and normalization correspondence

The canonical network has two activations \(\phi(z)=z^2/\sqrt3\), zero
initial readout, the prescribed independent Gaussian initialization, loss
\(\mathcal L=\|f-y\|^2/3\), and simultaneous raw Euler updates with mobilities
\((n,1,n)\). Set \(\tau=2h/3\) and \(r_t=f_t-y\).

For the circle inputs, the code writes
\(X_a=\xi_1\cos\theta_a+\xi_2\sin\theta_a\), with independent standard
Gaussian \(\xi_1,\xi_2\). Hence \(X\) has the required rank-two Gram
\(C_{ab}=\cos(\theta_a-\theta_b)\). No artificial full-rank input Gaussian
is substituted.

Let \(G=G_0\), \(S_{ab}=(1+2C_{ab}^2)/3\), and introduce

\[
Y(G)=\sum_cy_cG_c^2,\qquad
d=y-r_1,\qquad R(G)=\sum_cd_cG_c^2.
\]

The two-step helper supplies the exact coefficients and source covariance
blocks from source equations (3)--(11). Thus

\[
\begin{aligned}
\Delta^{(2),1}_a&=\frac{2\tau}{3}G_aY(G),\\
Z_a^{(2),2}&=G_{a,2}+\sum_b\Gamma_{ab}\Delta_b^{(2),1},\\
\Delta_a^{(2),2}&=\frac{2\tau}{3}R(G)Z_a^{(2),2}.
\end{aligned}
\]

These are precisely delta1, z2, and delta2 in the candidate.
For the lower reverse sources, the code uses \(U=T_1/\sqrt3\) and
\(V=T_2/\sqrt3\), so their joint covariance blocks are

\[
\operatorname{Cov}(U,U)=\frac13\mathbb E[\Delta^{(2),1}\Delta^{(2),1\top}],
\quad
\operatorname{Cov}(U,V)=\frac13\mathbb E[\Delta^{(2),1}\Delta^{(2),2\top}],
\quad
\operatorname{Cov}(V,V)=\frac13\mathbb E[\Delta^{(2),2}\Delta^{(2),2\top}].
\]

All three factors \(1/3\) and the cross-block orientation are correct.
The source roots \(X\) remain independent of the joint pair \((U,V)\).

The cached-forward-call formula for the second lower backward response is

\[
\frac{B_{b,2}}{\sqrt3}
 =V_b+e_b(X)+\kappa P_b^2,\qquad
e_b(X)=\frac13\sum_c\beta_{bc}X_c^2,\qquad
\kappa=\frac{2\tau}{9}\sum_cd_c,
\]

where \(P=Z^{(1),2}\). The candidate implements

\[
\beta_{ac}=
\mathbb E[\partial_{G_c}\Delta_a^{(2),2}]
-\tau r_{1,c}\mathbb E[\Delta_c^{(2),1}\Delta_a^{(2),2}]
\]

with \(G_2\), residuals, and deterministic coefficients fixed under the
formal derivative. In particular, writing
\(L_a(G)=\sum_b\Gamma_{ab}G_b\), its differentiated preactivation is

\[
\partial_{G_c}Z_a^{(2),2}
 =\frac{2\tau}{3}
   \left(\Gamma_{ac}Y(G)+2y_cG_cL_a(G)\right).
\]

This reproduces every term of source equation (13). The separate
new-forward-source derivative is exactly the \(\kappa P_b^2\) term above;
it has not been omitted or counted twice.

## Lower conditioning and derivative-before-conditioning check

Write

\[
\begin{aligned}
P_a&=X_a-2\tau\sum_bC_{ab}r_{1,b}X_b
       \left(U_b+\frac13\sum_c\alpha_{bc}X_c^2\right),\\
M_{ab}&=-2\tau C_{ab}r_{2,b},\\
P_{3,a}&=P_a+\sum_bM_{ab}P_b(V_b+e_b+\kappa P_b^2).
\end{aligned}
\]

The matrix \(M\) is the code's rmatrix. These equations follow directly
from the simultaneous update \(Z_3^{(1)}=Z_2^{(1)}
-\tau\sum_b C_{\cdot b}r_{2,b}\Delta_b^{(1),2}\).

Let \(m=\mathbb E[V\mid U]\), let
\(\Psi=\operatorname{Cov}(V\mid U)\), and write \(V=m+\eta\), with
\(\eta\) independent of \((X,U)\). Define

\[
A_{ab}=M_{ab}P_b,\qquad
\mu_a=P_a+\sum_bM_{ab}P_b(m_b+e_b+\kappa P_b^2),\qquad
\Sigma=A\Psi A^\top.
\]

Thus \(P_3=\mu+A\eta\). The code's mean3, affine3, and variance3 are
exactly \(\mu,A,\Sigma\), respectively. The second and fourth conditional
moments used in its source covariance are

\[
\begin{aligned}
\mathbb E[P_{3,a}^2\mid X,U]&=\mu_a^2+\Sigma_{aa},\\
\mathbb E[P_{3,a}^2P_{3,b}^2\mid X,U]
 &=\mu_a^2\mu_b^2+\mu_a^2\Sigma_{bb}+\mu_b^2\Sigma_{aa}
   +4\mu_a\mu_b\Sigma_{ab}
   +\Sigma_{aa}\Sigma_{bb}+2\Sigma_{ab}^2.
\end{aligned}
\]

All six fourth-moment terms are present with the correct coefficients.
The lower conditional innovation is integrated analytically, so it need
not be factored or have full rank.

The crucial formal derivative holds the original \(V\), not its
conditional innovation \(\eta\), fixed. Set

\[
J_{bj}=\partial_{U_j}P_b=-2\tau C_{bj}r_{1,j}X_j.
\]

Then

\[
\partial_{U_j}P_{3,a}
 =J_{aj}+\sum_bM_{ab}(V_b+e_b+3\kappa P_b^2)J_{bj}.
\]

After taking the conditional expectation, its mean is

\[
\bar J_{aj}=J_{aj}
 +\sum_bM_{ab}(m_b+e_b+3\kappa P_b^2)J_{bj}.
\]

The product needed by the source-response rule is therefore

\[
\mathbb E[P_{3,a}\partial_{U_j}P_{3,a}\mid X,U]
 =\mu_a\bar J_{aj}
  +\sum_{b,c}A_{ab}\Psi_{bc}M_{ac}J_{cj}.
\tag{1}
\]

The second term is not zero. The code computes it as
(affine3_cov * rmatrix) @ dP_dU, with elementwise multiplication before
the matrix product. Its indices are exactly those in (1).
The code correctly excludes derivatives of the conditional regression
\(m(U)\); differentiating that substitution would be the wrong source
derivative.

Since \(H_a^{(1),3}=P_{3,a}^2/\sqrt3\) and \(T_1=\sqrt3U\), the response
coefficient is

\[
\mathbb E[\partial_{T_{j,1}}H_a^{(1),3}]
 =\frac23\mathbb E[P_{3,a}\partial_{U_j}P_{3,a}].
\]

This verifies the code's factor \(2/3\) on response1. Likewise
\(\partial_{V_j}P_{3,a}=A_{aj}\), so

\[
\mathbb E[\partial_{T_{j,2}}H_a^{(1),3}]
 =\frac23\mathbb E[\mu_aA_{aj}],
\]

which is response2. Subtracting the two trained-matrix history actions
then gives

\[
\begin{aligned}
\Gamma_{31,aj}
 &=\mathbb E[\partial_{T_{j,1}}H_a^{(1),3}]
     -\frac{\tau r_{1,j}}3\mathbb E[X_j^2P_{3,a}^2],\\
\Gamma_{32,aj}
 &=\mathbb E[\partial_{T_{j,2}}H_a^{(1),3}]
     -\frac{\tau r_{2,j}}3\mathbb E[P_j^2P_{3,a}^2].
\end{aligned}
\]

These match gamma31 and gamma32, including both covariance transposes.

## Upper conditioning and output normalization

Write \(K_{02}=\operatorname{Cov}(G,G_2)\),
\(K_{03}=\operatorname{Cov}(G,G_3)\), and
\(K_{23}=\operatorname{Cov}(G_2,G_3)\). Let \(D_2,D_3\) denote the
respective new-source covariance blocks. The code's square roots and
coefficients have the following column-vector interpretation:

\[
\begin{aligned}
S&=L_0L_0^\top,& A_2&=L_0^{-1}K_{02},&
L_2L_2^\top&=D_2-A_2^\top A_2,\\
G&=L_0\xi,&G_2&=A_2^\top\xi+L_2\zeta,\\
A_3&=L_0^{-1}K_{03},&
B_3&=L_2^{-1}(K_{23}-A_2^\top A_3).
\end{aligned}
\]

Here \(\xi,\zeta\) are independent standard three-dimensional Gaussians.
Thus

\[
\mathbb E[G_3\mid \xi,\zeta]=A_3^\top\xi+B_3^\top\zeta,\qquad
\Psi_3=D_3-A_3^\top A_3-B_3^\top B_3.
\]

Every matrix orientation in the code matches these identities. It does
not invert the nearly dependent full six-dimensional \((G,G_2)\) block.
The full third preactivation is the new source plus
\(\Gamma_{31}\Delta^{(2),1}+\Gamma_{32}\Delta^{(2),2}\), as required by
source equation (19). Call its conditional mean \(\mu^{(2)}_3\).

The simultaneous readout update uses the step-two features:

\[
w_3=\frac{\tau}{\sqrt3}
       \left(R(G)-\sum_br_{2,b}(Z_b^{(2),2})^2\right).
\]

It depends only on the old upper sources. Integrating the new independent
Gaussian innovation therefore gives

\[
f_{a,3}=\frac{\tau}{3}
 \mathbb E\left[
 \left(R(G)-\sum_br_{2,b}(Z_b^{(2),2})^2\right)
 \left((\mu^{(2)}_{3,a})^2+\Psi_{3,aa}\right)\right].
\]

This is the implemented readout3_scaled and final contraction, with the
correct factor \(\tau/3\). The code does not use already-updated hidden
features in the readout Euler update.

## Quadrature degree audit

A one-dimensional Gaussian rule with \(q\) Hermite-root nodes integrates
polynomials through degree \(2q-1\). In exact arithmetic this follows by
dividing a polynomial \(p\) by the degree-\(q\) Hermite polynomial:
\(p=H_qs+r\), with \(\deg s,\deg r\le q-1\). Gaussian orthogonality
annihilates the first term in the integral, the nodes annihilate it in the
quadrature sum, and the interpolatory weights integrate \(r\) exactly.
Tensor products preserve this property coordinate by coordinate.

For the lower computation, measure degrees separately in the two
independent coordinates generating \(X\) and the three generating \(U\).
The relevant maximum block degrees are:

| Quantity | \(X\) block | \(U\) block |
|---|---:|---:|
| \(P\) | 3 | 1 |
| \(m(U)\) | 0 | 1 |
| \(e(X)\) | 2 | 0 |
| \(\mu\) | 9 | 3 |
| \(A\) | 3 | 1 |
| \(\Sigma=A\Psi A^\top\) | 6 | 2 |
| Conditional second moment of \(P_3\) | 18 | 6 |
| Conditional fourth moment of \(P_3\) | 36 | 12 |

The response contractions have lower degrees: the mean product in (1)
has at most \((16,5)\), its covariance term at most \((4,1)\), and the
second response at most \((12,4)\). The largest lower old/new pairing,
\(\mathbb E[P_j^2P_{3,a}^2]\), has at most \((24,8)\).
Thus the fourth-moment bound dominates every lower integral.
Linear root transformations preserve each block's degree. Consequently
19 nodes for each of the two \(X\) coordinates and 7 for each of the
three \(U\) coordinates suffice:

\[
19^2\,7^3=123823.
\]

For the upper computation, after conditioning \(G_2\), its innovation is
linear in \(\zeta\). The step-two preactivation has degree at most 3 in
\(\xi\) and at most 1 in \(\zeta\). Therefore the scaled third readout
has block degrees at most \((6,2)\), while the conditional mean of the
third preactivation has at most \((5,1)\). Their output contraction has
block degrees at most \((16,4)\). All prior upper covariance and
\(\beta\) integrands are covered: \(\Delta^{(2),2}\) has total degree at
most 5, so its covariance has total degree at most 10 and innovation
degree at most 2. Hence

\[
9^3\,3^3=19683
\]

upper nodes suffice. These counts concern Gaussian integration coordinates,
not neural-network width. No random draws or polynomial truncation occur.

The quadrature cache is keyed by the complete order tuple and arithmetic
dtype name. It stores only nodes and weights. Candidate evaluation does
not mutate those arrays, and neither state-dependent coefficients nor
covariances are cached. The root's cache addition preserves the mathematics.

## Numerical controls and evidence

The durable check source is CIRCLE_THREE_STEP_AUDIT_CHECK.py, SHA256
0c030302f39963e4064acbebc0c2a991775512a0df136b9785c261e2650eb17c.
The original complete stdout stream is retained as

    data/generated/three_input_tp_hitting_20261016/three_audit_gRmn8l/run.jsonl

with SHA256
8b8fd14bbd7967955941d07f0db6025978a338ad8b3f9d26fb5ba4ff97f3b4ec.
It records candidate, helper, and check hashes; predictions and losses;
covariance diagnostics; and timings for both quadrature orders.

The command, from /home/amir/Codes/PDE, was

    PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 28s python studies/three_input_tp_hitting_20261016/CIRCLE_THREE_STEP_AUDIT_CHECK.py

Exit status was zero. One process was used for 4.1888 seconds, below the
30-second audit budget. Environment: Python 3.10.12, NumPy 1.26.4,
SciPy 1.13.0. The candidate uses longdouble contractions and float64
quadrature roots and eigensystems, as declared.

Only the three predetermined controls were evaluated, all at \(h=0.1\):

| Angles | Labels | Third-step loss | Maximum prediction change under refinement |
|---|---|---:|---:|
| \((0,0.2,3.2)\) | \((1,1,-1)\) | 0.9002995565848759 | \(6.138\cdot10^{-16}\) |
| \((0,2.0,4.2)\) | \((1,-1,1)\) | 0.5586996290085676 | \(1.524\cdot10^{-15}\) |
| \((0,2.0,4.2)\) | \((1,1,1)\) | 0.14766284188307957 | \(5.210\cdot10^{-15}\) |

Refinement used \(20^2\,8^3=204800\) lower and
\(10^3\,4^3=64000\) upper nodes. Every built-in source/step-two crosscheck,
factor reconstruction, rank gate, and conditional covariance gate passed
for both orders. The largest loss change was \(3.570\cdot10^{-15}\).
The difficult opposed-label control's small covariance eigenvalues remained
positive at both orders; no gate was disabled or covariance clipped.

Direct boundary-monomial checks also passed: the product lower rule
integrated \(\xi_1^{36}\zeta_1^{12}\) with relative error
\(2.199\cdot10^{-14}\), and the upper rule integrated
\(\xi_1^{16}\zeta_1^4\) with relative error \(6.496\cdot10^{-15}\).
Their references were exact double-factorial Gaussian moments.

Order refinement is a numerical check, not an independent third-step
algebraic oracle. The source-by-source derivation above supplies the
mathematical correspondence. These runs establish no additional grid
coverage.

## Finding and acceptance boundary

There is one nonblocking documentation imprecision: the opening claim
that all three-dimensional source blocks must be full rank is broader
than the implementation. Only the factored upper-initial,
upper-step-two-innovation, and lower-step-one blocks receive a full-rank
gate. The lower-step-two conditional covariance and final upper innovation
receive PSD gates and are integrated without factoring. This is
mathematically correct; the docstring could say “all factored
three-dimensional source blocks.”

The implementation passes this scoped audit. Its degree-exact claim is an
exact-arithmetic claim, while its evaluated numbers remain floating-point
results with the stated numerical gates. A configuration rejected by those
gates is inconclusive, not an optimizer failure. The full-grid runner must
retain each configuration's actual validity outcome.

No candidate, plan, helper, shared file, or Git index was edited. The
reviewer wrote this report, the two authorized durable audit-check sources,
the updated two-step audit reproduction instructions, and generated raw
audit output. Original raw runs were preserved. No broad grid, finite
network, stochastic simulation, or further fitting proof search was run.
