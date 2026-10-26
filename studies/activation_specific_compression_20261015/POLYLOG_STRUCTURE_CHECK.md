# Internal check of the diagonal structural route

Verdict: **PASS for the stated new reductions and the constant-size
fitting-only corollary.** I found no mathematical error in the diagonal
gradient flow, the weighted fitting transfer, the observable estimates
(13)--(18), or the constant-size construction (38)--(43). The requested
polylogarithmic dense-trajectory approximation is correctly left open.
The two nonblocking wording clarifications identified in the first check
have been repaired and verified in the frozen revision below.

This is a within-study internal check, not an independent isolated
promotion review. The checker authored `POLYLOG_CARRIER_ROUTE.md` and
already had the supervisor's study context. No promotion or acceptance
into the maintained book is implied.

## Frozen input and coverage

The complete checked file was
`studies/activation_specific_compression_20261015/POLYLOG_STRUCTURE_ROUTE.md`,
SHA-256
`2b8a75b186aa40e68f72544e22423b829a39edf41a538d868b90cbff56306d91`.

The earlier complete check covered revision
`a8294b9c3be2ab38be23eff70f8b8be2ab3bda2391a7cd2e8025101d7b889284`.
After the author's wording repairs, I reread the complete final file,
rechecked the affected statements, and verified its final hash. The
verdict and coverage in this report apply to the final hash above.

The complete supplied scientific dependency was
`CORRELATED_DYNAMICS.md`, SHA-256
`21c422f79e6b607f7c661de806178d0e09e3acae1fd67696aff1453b47b0ed41`.
That dependency had already been read completely in this scoped context.
The required notation, proof, research, and repository instructions had
also been read and were applied. No regularity-route peer file, other
study, archived book, or external scientific source was used for this
check. The author file was not changed.

Coverage includes every displayed equation (1)--(43), all proof
paragraphs, both counterexamples, the source-complement appendix, and
the complete final fitting-only corollary. Claims describing earlier
compiler results are treated as contextual premises; this is not a new
audit of all those external-to-this-packet compiler implementations or
proofs. None is needed to verify the standalone constant-size fitting
corollary, whose dependence is fully supplied by the dense fitting note.

The actual checks were direct differentiation, metric adjoints,
quadrature elimination, weighted inequalities, residual-clock integration,
and recomputation of the two counterexamples. No experiment or numerical
test was run; none is required for these exact identities. File hashes
were obtained with `sha256sum`, and locations were checked with `rg -n`.

## 1. Exact diagonal selection and all three gradient blocks

The finite elimination proof of (1) is valid. The rank-one symmetric
matrices live in a vector space of dimension $q(q+1)/2$. Whenever more
matrices are active, a linear dependence exists. Every row vector is
nonzero because the source space contains the constant vector. Taking
traces of the dependence therefore forces coefficients of both signs.
Subtracting the first positive multiple at which one weight reaches
zero preserves positivity of the other weights and the exact matrix
sum. This proves the support bound without an extra additive one.

The source isometry in (2) follows by expressing both source vectors
in the RMS-orthonormal basis. Applying it to the constant vector gives
total quadrature mass exactly one. Every retained weight is strictly
positive after zero weights are deleted. Diagonal gates are therefore
self-adjoint, and bounded coordinate multiplication has its usual
weighted norm bound independently of the smallest weight.

For clarity, let the selected output at training input $v_a$ be $f_a$.
Under the metric (5), its three block gradients are exactly

\[
 \nabla_B f_a=\{g(Bv_a)\odot k_a\}v_a^\top,
 \quad
 \nabla_W f_a=\delta_aU_a^\top M_1,
 \quad
 \nabla_w f_a=H_a.
\]

For the middle block, substitution verifies

\[
 \operatorname{tr}
  [ (\delta_aU_a^\top M_1)^\top M_2\Delta W M_1^{-1}]
   =\delta_a^\top M_2\Delta W U_a=D_Wf_a[\Delta W].
\]

For the first block, the differential is
$\langle k_a,g(Bv_a)\odot\Delta Bv_a\rangle_{M_1}$.
Commutation of the diagonal gate with $M_1$ gives the claimed
gradient. These calculations establish every update in (4) with
$\gamma=2/m$, as well as the dissipation and residual identities
in (6). There is no missing $n$, weight, transpose, or factor two.

In (3), $P_\ell$ maps coefficient space isometrically into the selected
weighted space. Thus the selected middle operator is the restriction
of the projected initialized operator followed by an orthogonal
extension by zero. Its norm is at most $\|W(0)\|_{\rm op}$.
If $u\in E_1$ and $W(0)u\in E_2$, substitution in (3) gives
$W_C(0)S_1u=S_2W(0)u$ exactly. No backward initialized-image closure
is needed for this forward statement.

## 2. Weighted fitting transfer and inherited hypotheses

The deterministic hypotheses needed from `CORRELATED_DYNAMICS.md`
are all inherited:

1. The initial middle operator norm is at most ten.
2. The initial second-feature training Gram is at least $h_0I_m$.
3. Every protected first-row ball has selected weight at least $p/2$.
4. Both selected layer metrics have total mass one, and the readout
   starts at zero.

The operator statement follows from (3). Feature and paired-image
inclusion establish the exact initialized forward pass and then (8).
The indicator/constant pairings establish (7). These are statements
about the same realized dense initialization; no independent Gaussian
distribution is asserted for the smaller selected network.

The weighted energy argument is valid in the fixed norm (5). With
$R=\|r\|_2$, $s=\int_0^tR$, and $h=r/R$ before a residual zero,

\[
 \frac{dR}{ds}=-\gamma h^\top Kh,
 \qquad
 \left\|\frac{d\Theta}{ds}\right\|_C^2
           =-\gamma\frac{dR}{ds}.
\]

Integration and Cauchy--Schwarz give (9) with the stated constant.
The middle operator displacement is bounded by its metric
Hilbert--Schmidt displacement. Mass one and $|\phi_1|\le1$
provide the first-feature norm bound used throughout the dense proof.
Forward subtraction preserves that proof's initial progress argument.

I explicitly checked the lower bound for every backward sample, rather
than only a sample having nonzero prediction. Weighted Cauchy--Schwarz
in (25)--(26) gives

\[
 f_b^2\le4D(1+s)\|\delta_a\|_{M_2}^2
 \quad\text{for every }a,b.
\]

Once $\|f\|_2\ge\delta$, choose one $b$ with
$f_b^2\ge\delta^2/m$ and retain it while varying $a$. This proves
(10) and (27) for every sample, without any readout fourth-moment
assumption or comparison of individual quadrature weights.

The middle gradient Gram is

\[
 \sum_i\alpha_{2,i}w_i^2D_i G_U D_i,
 \quad
 D_i=\operatorname{diag}(\phi_2'(Z_{i1}),\ldots,
                                      \phi_2'(Z_{im})).
\]

Hence $G_U\succeq\lambda I_m$ implies exactly the lower bound
stated after (10). Its positivity does require the diagonal metric,
which the construction has supplied.

The row-escape calculation is also valid for unequal weights. A row
traveling distance one from its initialized protected location satisfies
$g_*a_j\ge1$. The escaped total weight is bounded by
$g_*^2\sum_j\alpha_{1,j}a_j^2$, as in (11). Since the initial
group weight is at least $p/2$ and total escaped weight is at most
$p/16$, every group has surviving weight at least $7p/16$, more
than the $p/4$ used in the proof. Scaling a group's surviving weights
to total mass $p/4$ defines a legitimate submeasure, even if one
individual selected weight exceeds $p/4$.

The sign-vector approximation then gives

\[
 G_U\succeq\frac p4
       \left(\sum_\ell s_\ell s_\ell^\top-\frac1mI_m\right)
       \succeq\frac p{4m}I_m.
\]

Thus the original safe choice $\lambda=p/(8m)$ applies. The
residual-budget contradiction, subsequent uniform kernel gap, and
tail estimate (12) follow with the same deterministic constants.
Those constants do not depend on the smallest selected weight.

At each fixed width all weights are positive, so the parameter norm
is equivalent to an ordinary finite-dimensional Euclidean norm.
Finite-time energy bounds exclude finite-time escape, and (12)
proves convergence of the parameters. Equivalence constants need
not be uniform in width for these existence/convergence statements.
For zero labels, the zero readout makes all velocities vanish, so
the separate stationary case is correct.

## 3. Observable comparison (13)--(18)

The full cross-kernel (13) is correct. Its three terms are the
readout, middle, and first-matrix gradient pairings in (5). In
particular the input inner product multiplies the first-matrix
term, and there is no such factor in the other two terms.

All its entries are uniformly bounded on the independently proved
fitting events, including passive unit inputs. Indeed
$\|U(v)\|\le1$, $\|Z(v)\|\le\|W\|$, the sublinear outer
activation bounds $\|H(v)\|$, and the backward recursion gives
$\|\delta(v)\|\le\|w\|$ and
$\|k(v)\|\le\|W\|\|w\|$. Bounded scalar gates then bound the
first-matrix term. All of these are metric norms, so small quadrature
weights introduce no extra coordinate factor.

Subtracting the two exact residual equations gives exactly the
displayed equation before (15). Symmetry and coercivity of the
actual selected training kernel yield (15), including through zeros
of the error norm by regularization. Integrating that convolution
and exchanging nonnegative integrals gives

\[
 \int_0^T\|e(t)\|_2dt
 \le\int_0^T\gamma\int_s^T
      e^{-\gamma\kappa_C(t-s)}dt\,
                  \|(K_C-K_D)r_D\|(s)ds
 \le D_{\rm train}(T)/\kappa_C.
\]

Thus both constants in (16) are correct. The passive differentiated
identity and zero initial predictions give (17) with the stated
$C_K/\kappa_C$ coefficient.

Finally, a query's output gradient has uniformly bounded metric norm
by the same cross-kernel estimates. Integrating it against each
parameter tail in (12) bounds the remaining output travel by
$CR_C(T)$ or $CR_D(T)$. Since
$R_C(T)\le R_D(T)+\|e(T)\|$, (16)--(17) give (18).
No bound for the full parameter discrepancy or parameter propagator
has been inserted into this deduction.

The logical limit is correctly stated: (14) must concern the
**actual selected evolution**. Pairings evaluated only on restricted
dense source fields cannot establish it. Consequently (18) is a
useful conditional observable estimate and is not an unconditional
trajectory-compression theorem.

## 4. Constant-size corollary, exact slopes, and wider input scope

The spaces in (38) contain every feature and indicator required above.
The dimension bounds (39) follow by counting the listed vectors;
dependencies can only reduce those dimensions. Applying the verified
quadrature bound gives (40), independently of $n$.

Equation (42) follows from $U_D(0,v_b)\in E_1$ and
$W(0)E_1\subset E_2$. Applying the fixed outer activation to
the exact selected preactivation restriction gives the stated
feature restriction. Because every initialized panel second feature
also lies in $E_2$, all initial panel feature pairings are exact.
This includes the training Gram required for fitting.

Both readouts start at zero. Thus initially $\delta=k=0$,
$\dot B=\dot W=0$, and
$\dot w=\gamma\sum_a y_aH_a$. Differentiating the raw output
then proves (43) with the exact physical-time normalization. This
also checks the claim for passive panel members. Neither initial
slope equality nor endpoint training interpolation implies equality
of intermediate predictions or passive endpoints; the source
explicitly declines those stronger claims.

The count (41) is safe for fixed $d,m,P$. It includes both weight
matrices, readout, diagonal metrics and their inverses/work copies,
selected indices, labels, fixed panel data, and forward/backward
workspace. Any fixed number of extra matrix copies changes only its
constant. Initialization bases and original dense arrays can be
discarded because the autonomous vector field (4) uses only the
retained matrices, weights, data, and current selected state.

The count is constant in exact-real coordinates and integer words,
not in bits. Selected indices need $O(\log n)$ bits apiece in an
ordinary binary representation; this is expressly acknowledged in
the corollary. The setup can require the full dense initialization
and expensive linear algebra without contradicting the stated
retained-state count. No efficient-setup or numerical-conditioning
guarantee is claimed.

The broader fitting-only input scope is justified. The dense
dependency proves protected sign diversity and the initialized
feature gap for every fixed unit training set without duplicate
or antipodal pairs, including linearly dependent sets. Every step
of the weighted transfer uses those properties and never uses a
dual input basis or a pointed-cone comparison. A passive panel may
have arbitrary dependencies, repetitions, or antipodal relations.
Its members do not enter the training loss or the protected-group
construction. For the permitted training class, the initialization
event remains $1-Ce^{-cn}$ for sufficiently large $n$; no separate
Gaussian maximum event is needed for this fitting-only corollary.

## 5. Remaining parts of the file

The scalar counterexample (19)--(22) checks out. Dividing the two
positive-deficit equations gives the exact tangent formula (21).
Before $x=1/2$, the lower bound $\dot x\ge1/4$ permits the
change of variable used to obtain $4/L^2$. At that time the outer
term is $1/L$, yielding the claimed output separation. The two
flows retain their kernel gap, dissipation, fitting, and bounded
travel. This is accurately labeled as an obstruction to a generic
stability inference, not to the specified neural model.

Equations (28)--(30) correctly distinguish source isometry from
ambient-tail orthogonality. The omitted-coordinate calculation for
$\mathcal H\mathbf1_n$ and the two-coordinate example are exact.
Direct subtraction of the two middle outer-product integrals gives
(32); taking the weighted adjoint gives (33), with the stated
normalizations and signs. They expose a genuine first-order defect.

The Galerkin subtraction (34)--(35), squared-loss derivative (36),
and frozen two-dimensional example (37) are also correct. In (37),
at the origin the scalar residual is $-1$, the gradient is $(1,0)$,
and the Hessian is
$\left(\begin{smallmatrix}0&a\\a&L\end{smallmatrix}\right)$;
their combination gives exactly the asserted generator. The file
does not confuse this frozen example with a realized neural path.

The source-to-kernel obligation (23), and the two requirements behind
(24), remain correctly labeled open. The file does not claim that
the new diagonal fitting argument supplies those estimates.

## Resolved wording clarifications

1. The setup statement after (41) now explicitly permits evaluations
   of the fixed activations, membership tests for the protected balls,
   and finite linear algebra. This resolves the overly literal former
   phrase “finite algebraic operations only”: (38) necessarily evaluates
   the specified nonalgebraic $\phi_1$. The final statement accurately
   describes the initialization-only construction and does not change
   its retained-state count.

2. The second-pass introduction, the source-action subsection title,
   and the explanation after (33) now identify the relevant spans as
   those of the **restricted dense source histories**. The text also
   explicitly says that these spans need not lie exactly in the compiled
   source bases when containment is approximate. This removes an
   ambiguity in the former phrase “represented source families.” The
   exact identities and failure of automatic orthogonality are unchanged.

Both corrections are verified in the final frozen input. No requested
correction remains outstanding. Neither concerns a mathematical step
used by the fitting corollary or observable theorem. This internal check
accepts those stated reductions and the constant-size fitting-only
corollary; the polylogarithmic trajectory-accuracy obligation remains open.
