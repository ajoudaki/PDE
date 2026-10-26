# Audit of the exact two-step population circle-grid implementation

Date: 2026-10-17.

**Verdict: PASS for the stated two-step population implementation and the
prescribed finite grid.** No mathematical implementation defect was found.
The conditioned lower Gaussian integration, upper integration-by-parts
contractions, physical-step normalization, unhalved loss, and orbit counts
match the supplied source. Deterministic independent contractions and
full-grid precision checks passed.

This accepts only the implementation of updates 0, 1, and 2 at the six
prescribed physical steps. It does not establish later-step behavior,
full-grid hitting at any longer horizon, or the continuum fitting claim.
The root's campaign CSV files were not assigned inputs and were not read.

## Scope, independence, and frozen inputs

The reviewer is the reused all_steps_obstruction agent. This audit is
**not blind**: that context had previously read the supplied population
geometry and a shooting note. No previous shooting result is needed for
this audit. During this assignment, scientific reads were restricted to the
following complete files. No sibling audit or other study was retrieved.
Required rigorous-proof and canonical-notation instructions, including
neural-network conventions, were applied.

| File | SHA256 |
|---|---|
| studies/three_input_explicit_tp_geometry_20261016/RESULT.md | d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc |
| studies/three_input_tp_hitting_20261016/CIRCLE_GRID_PLAN.md | 3f6a5c995e940f4238b472f469645d0ef00c2e4a6d80053b806fcb40df01261b |
| studies/three_input_tp_hitting_20261016/CIRCLE_GRID_EXACT.py | 0e239308cf4e955cab12e0abfbc2e9fd5333b13d48f3576acec9e568141b3485 |
| studies/three_input_tp_hitting_20261016/TWO_STEP_CERTIFICATE.py | 59cc1b64fb56eeff1a93df85a4ad9fd36617ccc88f61b6d1b841f8bc848e609f |

All four hashes were unchanged after the tests. The selected RESULT.md
population identification is accepted as the dependency supplied to this
code audit; its underlying finite-program theorem was not independently
reproved. The candidate and oracle were read completely, not merely their
tests or docstrings.

## Mathematical correspondence

The source network has two activations \(\phi(z)=z^2/\sqrt3\), independent
canonical Gaussian first and middle weights, zero initial readout, loss
\(\mathcal L=\|f-y\|^2/3\), and simultaneous mobilities \((n,1,n)\).
Its physical step is \(h\), with \(\tau=2h/3\). For three unit inputs,
write \(C_{ab}=x_a^\top x_b\), and define

\[
S_{ab}=\frac{1+2C_{ab}^2}{3},\qquad
Q_{ab}=\frac{1+2S_{ab}^2}{3},\qquad
f_1=\tau Qy,\qquad r=f_1-y.
\]

The implementation uses exactly these definitions. Since \(w_0=0\), the
hidden matrices are unchanged at the first update. Thus its special
two-step construction is the full simultaneous model through update two,
including the first nonzero changes in both hidden matrices.

### Lower reverse source and conditional fourth moment

Let \(X\sim N(0,C)\), \(G\sim N(0,S)\), and
\(Y(G)=\sum_c y_cG_c^2\). The source's first reverse field has Gaussian
source \(T_1\), independent of \(X\), with

\[
\operatorname{Cov}(T_{a,1},T_{b,1})
 =\frac{4\tau^2}{9}\mathbb E[G_aG_bY(G)^2].
\]

The implementation integrates \(U=T_1/\sqrt3\), so the code's matrix V is

\[
V_{ab}=\frac{4\tau^2}{27}\mathbb E[G_aG_bY(G)^2].
\]

The factor \(1/27\) is correct. The covariance uses the supplied full
reverse-field second moment; it neither subtracts the deterministic
response nor treats a matrix reuse as an independent reinitialization.

With

\[
\alpha_{bc}=\frac{2\tau}{3}
 \left(\mathbf1_{b=c}\sum_jy_j+2y_cS_{bc}\right),
\]

the code's lower polynomials are

\[
\begin{aligned}
P_a&=u_a(X)+\sum_b v_{ab}(X)U_b,\\
u_a(X)&=X_a-\frac{2\tau}{3}
       \sum_{b,c}C_{ab}r_b\alpha_{bc}X_bX_c^2,\\
v_{ab}(X)&=-2\tau C_{ab}r_bX_b.
\end{aligned}
\]

These are precisely source equation (7) after substituting
\(T_1=\sqrt3U\). Conditional on \(X\), the centered part of \(P\) has
covariance \(M_{ab}(X)=\sum_{i,j}v_{ai}(X)V_{ij}v_{bj}(X)\).
Consequently

\[
\begin{aligned}
\mathbb E[P_a^2\mid X]&=u_a^2+M_{aa},\\
\mathbb E[P_a^2P_b^2\mid X]
 &=u_a^2u_b^2+u_a^2M_{bb}+u_b^2M_{aa}
   +4u_au_bM_{ab}+M_{aa}M_{bb}+2M_{ab}^2.
\end{aligned}
\]

All six terms, including the coefficient 4 on the mixed mean/covariance
term and the coefficient 2 on \(M_{ab}^2\), appear in the code.
These identities also hold when either Gaussian covariance is singular.

Write \(K_{ba}=\operatorname{Cov}(G_b,G_{a,2})\) and
\(D_{ab}=\operatorname{Cov}(G_{a,2},G_{b,2})\). The arrays upper_cross
and upper_new use

\[
K_{ba}=\frac13\mathbb E[X_b^2P_a^2],\qquad
D_{ab}=\frac13\mathbb E[P_a^2P_b^2],
\]

with the correct old/new index orientation. The response coefficient is

\[
\Gamma_{ab}=-\tau r_b\left(
 \frac43 C_{ab}\mathbb E[X_bu_a(X)]+K_{ba}\right).
\]

Here \(\mathbb E[X_bP_a]=\mathbb E[X_bu_a(X)]\), since \(U\) is
independent and centered. Thus both the initialized-matrix reuse correction
and the learned-matrix action from source equation (9) are retained.

### Upper integration by parts

Define the deterministic-coefficient upper polynomials

\[
R(G)=\sum_c(y_c-r_c)G_c^2,\qquad
L_a(G)=\sum_b\Gamma_{ab}G_b.
\]

The source gives

\[
w_2=\frac{\tau}{\sqrt3}R(G),\qquad
Z_a^{(2),2}=G_{a,2}+\frac{2\tau}{3}Y(G)L_a(G).
\]

Expanding their product yields

\[
f_{a,2}=\frac{\tau}{3}\left\{
 \mathbb E[RG_{a,2}^2]
 +\frac{4\tau}{3}\mathbb E[G_{a,2}RYL_a]
 +\frac{4\tau^2}{9}\mathbb E[RY^2L_a^2]\right\}.
\]

The code evaluates these three terms respectively as

\[
\begin{aligned}
\mathbb E[RG_{a,2}^2]
 &=\sum_c(y_c-r_c)(S_{cc}D_{aa}+2K_{ca}^2),\\
\mathbb E[G_{a,2}RYL_a]
 &=\sum_cK_{ca}\mathbb E[\partial_{G_c}(RYL_a)],\\
\mathbb E[RY^2L_a^2]&=\operatorname{Wick}_{S}[RY^2L_a^2].
\end{aligned}
\]

The middle identity is Gaussian integration by parts with the correct
cross covariance. It needs no inverse or nonsingular conditional
covariance. The coefficients \(r,\Gamma,y\) remain fixed under these source
derivatives, as required by the source. The factors \(\tau/3\),
\(4\tau/3\), and \(4\tau^2/9\) are all correct.

The batched Wick recurrence removes one occurrence of a chosen coordinate
and pairs it with every remaining occurrence, multiplying by its
multiplicity and covariance. This is the exact finite Wick sum. Remaining
lower polynomials require Gaussian moments through degree 12; the upper
memory term has degree 8. There is no moment cutoff, sampling, finite-width
network, or omitted conditioning term.

## Full grid and symmetry counts

The angle list is exactly \(0.2j\), \(1\le j\le31\). With the fixed first
angle zero, there are \(31\cdot30=930\) ordered pairs of distinct remaining
angles. No distinct pair is excluded by the antipodal determinant test:
the smallest absolute pair determinant in this grid is approximately
0.05837414342757991, far above \(10^{-12}\). Multiplying by all eight
labels gives \(930\cdot8=7440\) admissible configurations.

The reduced list has \(\binom{31}{2}=465\) unordered angle pairs and four
label vectors with \(y_1=1\), hence 1860 representatives. Its reduction
factor is exactly four:

1. Swapping samples 2 and 3 swaps their two angles, labels, and outputs.
   The parameter updates are sums over samples, so this is an exact
   symmetry of the entire trajectory.
2. Replacing \(y\) by \(-y\) keeps the hidden parameters fixed and negates
   the readout and outputs. Indeed \(r\) and both backward signals change
   sign, so the products in the two hidden updates stay unchanged.

Because the two angles are distinct and labels are never zero, all four
expanded configurations are distinct. Their losses and first-hitting
indices agree. The code does not incorrectly multiply by six for all
sample permutations. An independently materialized set of all 7440 ordered
configurations exactly matched the representative expansion, with no
omission or duplicate.

The implementation's minimum loss over steps 0, 1, and 2 correctly tests
whether a hit occurred in that prefix; later rebound does not erase a hit.
The CSV preserves each individual step, so the first index is recoverable.
The threshold in the code is \(0.2-10^{-4}\), matching the preregistered
success margin. Initial loss is one for the prescribed labels.

## Executed checks and retained evidence

The durable audit source is
CIRCLE_GRID_EXACT_AUDIT_CHECK.py in this study, SHA256
ab0434498cc3efbcad9fa091f02446b640cddad153f84849e5d23e1220b505d1.
Its only change from the originally executed script is replacing the
absolute candidate path with the adjacent CIRCLE_GRID_EXACT.py path.
The original executed script and its final output remain preserved under

    data/generated/three_input_tp_hitting_20261016/exact_audit_NW3MhA/

Their hashes are:

- check.py:
  26f700c5f9fc791fc34a41442ae40d70534543b925a911ec36587541f1b0ca7f
- result.json:
  7dc3e7a7da1b1dbf853e46f40ed29ac262e544a11ad85fb2042b9c35d48b4f81

The durable reproduction command, from /home/amir/Codes/PDE, is

    PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 45s python studies/three_input_tp_hitting_20261016/CIRCLE_GRID_EXACT_AUDIT_CHECK.py

The original recorded run used

    PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 45s python data/generated/three_input_tp_hitting_20261016/exact_audit_NW3MhA/check.py

Exit status was zero. The final script took 6.2824 seconds. Two bounded
preliminary versions took 3.0884 and 5.8414 seconds, respectively; all
deterministic executions together stayed below 16 seconds of the allowed
60 seconds. Environment: Python 3.10.12, NumPy 1.26.4, longdouble nmant 63.

The direct oracle uses a separate six-source polynomial representation
for \((X,U)\) and \((G,G_2)\). It performs the full Wick contractions
instead of the candidate's conditional moment reduction and upper IBP.
On prescribed representative indices 0, 59, 605, and 1859 at \(h=0.1\),
its maximum output discrepancy was \(3.253\cdot10^{-19}\). The largest
intermediate-block discrepancy was \(1.302\cdot10^{-18}\), in upper_new;
the conditioned reverse covariance agreed exactly.

The preexisting rational orthogonal oracle at \(h=171/2000\),
\(y=(4,1,1)\), agreed within \(1.085\cdot10^{-18}\). Its argument
\(\tau=57/1000\) is correctly related to that physical step.

For all 1860 representatives at all six prescribed steps
\(h=0.1/2^j\), \(0\le j\le5\), independent float64 and longdouble
grid construction and prediction were compared. This includes angle and
cosine rounding, rather than merely casting one shared Gram:

- The largest Gram discrepancy was \(9.282\cdot10^{-16}\).
- The largest prediction discrepancy was \(1.459\cdot10^{-15}\).
- The largest loss discrepancy was \(5.181\cdot10^{-16}\).
- Every prefix hitting decision agreed between precisions.
- An independently expanded initial kernel
  \((11+8C_{ab}^2+8C_{ab}^4)/27\) reproduced the first-step outputs.

At \(h=0.1\), full-batch global label sign symmetry was exact, and swapping
samples 2 and 3 had maximum discrepancy \(2.169\cdot10^{-19}\).
On the four fixed cases, all six sample permutations and all eight
individual input sign flips had discrepancy at most
\(1.085\cdot10^{-19}\). The latter symmetry follows from the even first
activation and is a check of the general-\(C\) implementation, not an
extra grid-reduction factor.

Covariance checks covered the full batch. The input Grams had the expected
rank-two null eigenvalue within \(9.879\cdot10^{-16}\). At \(h=0.1\),
the minimum scaled eigenvalues of V and the full six-dimensional upper
covariance were \(2.692\cdot10^{-8}\) and \(7.265\cdot10^{-13}\).
Across all six steps, the smallest upper scaled eigenvalue was no smaller
than \(-6.781\cdot10^{-16}\), consistent with float64 eigensolver roundoff
near the singular small-step limit and well inside the \(10^{-12}\)
audit gate. No covariance was repaired, clipped, or inverted.

## Acceptance boundary

The observed precision differences are many orders of magnitude below the
preregistered \(10^{-4}\) decision margin. This is numerical validation
of finite Wick arithmetic, not interval-certified exact inequalities for
the trigonometric grid. No numerical validity failure was found.

The mathematical and executed checks support accepting population
predictions produced by this exact source hash through step two, with
the stated precision and finite-grid scope. A later-step approximation
must independently satisfy its conditioning, tail, rank, and replication
requirements; this audit grants it no inherited approval.

The candidate code, plan, certificate, shared files, and Git index were not
edited. Only this report, its durable audit-check source, and the assigned
generated audit scratch were written. No stochastic simulation, finite
network, new training grid, or continued fitting proof search was performed.
