# Isolated audit of common-step shooting and tail-selected fitting

**Verdict:** no material mathematical defect was found in either frozen
candidate report, conditional on the finite-program population identification
provided by `RESULT.md`. In particular, the small-step singularity in
`TAIL_SELECTED_FITTING.md` follows from a valid nonnegative-coefficient
representation in the named, correlated Gaussian sources. It does not require
the sources to be independent, or to have a coefficientwise nonnegative
whitening transformation.

The arbitrary-finite-step fitting problem remains unresolved. None of the
checked results proves or disproves the existence of a common positive step
and a finite fitting iterate.

## Scope and frozen inputs

The complete scientific inputs were exactly the following four files. Their
SHA256 hashes at audit time were:

| Input | SHA256 |
| --- | --- |
| `STEP_SHOOTING.md` | `734a948c7979c1feef15e5d2fb464a2ebfc3cf812c9f5145b320562b50efd6b9` |
| `TAIL_SELECTED_FITTING.md` | `06096f1f169847e357714e519597b529733c40c6e29ed006047c702be71ff5be` |
| `../three_input_explicit_tp_geometry_20261016/RESULT.md` | `d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc` |
| `EULER_TAIL_OBSTRUCTION.md` | `ec6ecbdc35da73d1e7f3e4df2fd3b61e6d086fda5e20f29e4c6f32b35ff80fa0` |

No study history, other scientific report, sibling summary, or prior review
was consulted. Claims of prior checking within the supplied files were not
treated as mathematical evidence. The rigorous-proof and canonical-notation
skills, including the neural-network reference, were read completely.

The supplied `RESULT.md` attributes its actual-network identification to the
finite Gaussian-program theorem and conditioning identity in
`docs/02-gaussian-reuse.qmd`. That foundational source was outside the assigned
scientific input scope and was not opened. This audit checks the candidate
arguments against the supplied explicit recursion; it does not independently
certify that underlying theorem. `STEP_SHOOTING.md` also cites
`ALGEBRA_ROUTE.md`, which was not supplied. No formula from that additional
file was needed: the formulas used here are directly checkable from
`RESULT.md`.

## Model normalization and dependency order

The model has
\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\quad f_a=w^\top h_a^{(2)}/n,
\]
with loss \(\mathcal L=\sum_a(f_a-y_a)^2/3\). For
\(r_a=f_a-y_a\), define
\(\delta_a^{(2)}=2wz_a^{(2)}/\sqrt3\) and
\(\delta_a^{(1)}=2z_a^{(1)}W^\top\delta_a^{(2)}/\sqrt3\).
Direct differentiation gives
\[
\nabla_w\mathcal L=\frac2{3n}\sum_a r_a h_a^{(2)},\qquad
\nabla_W\mathcal L=\frac2{3n}\sum_a r_a\delta_a^{(2)}h_a^{(1)\top},
\qquad
\nabla_A\mathcal L=\frac2{3n}\sum_a r_a\delta_a^{(1)}x_a^\top.
\]
Mobilities \((n,1,n)\), in the order \((A,W,w)\), and
\(\tau=2h/3\) therefore give exactly the updates in both reports.
The \(1/n\) middle-matrix factor and both activation derivative factors
are preserved.

For orthogonal inputs, the lower roots have covariance \(I_3\), the
initial upper roots have covariance \(S\) with diagonal one and
off-diagonal \(1/3\), and the initial upper-feature Gram has off-diagonal
\(q=11/27\). Both reports use these normalizations correctly.

In the supplied recursion, new lower features depend only on existing
lower sources. Their Gram defines the new forward Gaussian sources; the
upper responses and readout then define the new reverse-source Gram.
The same-step forward call precedes the reverse call. Scalar residuals,
covariances, and previously evaluated coefficients are held fixed in
formal source derivatives. Neither candidate differentiates these scalar
feedback quantities as though they were neuron coordinates.

## Positivity and the small-step singularity

Here is the substantive sign check. At every update before the first
crossing of a level \(0<\delta<\min_a y_a\), put
\(\eta_{a,t}=-\tau r_{a,t}>0\). These are deterministic coefficients
of the fixed population program. Rewrite `RESULT.md` (19) and (22) using
\(\eta\): every trained-memory term has a plus sign. The remaining
response coefficients are expectations of formal source derivatives.

Initially all field polynomials have nonnegative coefficients, and all
Gaussian covariance entries are nonnegative. Suppose these properties
hold through an update. Products, squares, and formal partial derivatives
preserve nonnegative polynomial coefficients. Wick evaluation preserves
nonnegativity because every pairing is a product of nonnegative covariance
entries. Thus the forward-response coefficients, reverse-response
coefficients, and both new covariance blocks are nonnegative. The lower
update also preserves this property because \(C=I_3\). The covariance
extensions are positive semidefinite independently of this sign argument:
they are the feature and backward-field Grams specified in `RESULT.md`.
This closes the induction in the displayed dependency order.

This argument concerns polynomial coefficients and Gaussian expectations,
not pointwise signs of the Gaussian variables. It never drops a signed
random term by a pointwise comparison. The separate assertion
\(w_t\ge0\) is pointwise valid because
\[
w_t=\tau\sum_{s<t,b}(y_b-f_{b,s})H_b^{(2),s}
\]
is a positive combination of squared activations before the crossing.

Repeated or singular sources do not invalidate the induction. Wick's
formula remains valid for positive semidefinite covariances, and formal
derivatives are taken before restricting to the Gaussian support.
In particular, with distinct formal calls,
\[
\partial_{G_{b,t}}\Delta_a^{(2),t}
=\frac2{\sqrt3}w_t\mathbf1_{a=b},
\]
because the readout uses earlier upper features. Identifying the duplicate
initial calls prematurely would obscure this formula, but the supplied
recursion explicitly avoids that identification. The duplicate call
contributes additional nonnegative older-response terms, not a cancellation
of the current term.

The current-source contribution to the lower update is consequently
\[
-\frac{4\tau}{3\sqrt3}r_{a,t}\mathbb E_2[w_t]
(Z_a^{(1),t})^3.
\]
Before the level crossing,
\(\mathbb E_2[w_t]\ge\tau Y/\sqrt3\), where
\(Y=\sum_a y_a\), and \(-r_{a,t}\ge\varepsilon:=\min_a y_a-\delta\).
Its coefficient is at least
\(\beta=4\tau^2\varepsilon Y/9\), exactly as asserted.

After \(m\) lower updates with indices at least one, let \(d=3^m\).
The retained monomial coefficient is at least
\(\beta^{(d-1)/2}\). Expanding the fourth power and using the
nonnegative Wick terms gives
\[
S_{aa,m+1}\ge\frac13\beta^{2(d-1)}(4d-1)!!.
\]
The upper response retains its current source, and the readout retains
its first-step quadratic contribution. Wick evaluation of these terms
gives
\[
f_{a,m+1}\ge\frac{\tau Y}{3}S_{aa,m+1}.
\]
The variance of the initial forward source is one; the variance of the
current source is \(S_{aa,m+1}\). Thus the \(1/3\) and \(1/9\)
factors in `TAIL_SELECTED_FITTING.md` (9)--(12) are correct.

The factorial estimate also checks:
\[
(4d-1)!!\ge(2d)!\ge(2d/e)^{2d},\qquad
F_m\ge\frac{\tau Y}{9\beta^2}
\left(\frac{2\beta d}{e}\right)^{2d}.
\]
Choosing \(m=\lceil\log_3(e/\beta)\rceil\) for sufficiently small
\(\tau\) gives the claimed
\(K_\delta\le2\log_3(1/\tau)+\log_3(9e/(4\varepsilon Y))+2\).
The argument needs no positivity after the first crossing: assuming no
crossing through the indicated finite time supplies all required earlier
update signs, and then contradicts the output bound.

The feature-divergence conclusion is also valid. If
\(D_\delta=\max_{s\le t_\delta,b}Q_{bb,s}\), the exact readout
identity and Cauchy--Schwarz give
\[
\delta\le\tau Yt_\delta D_\delta,
\qquad
D_\delta\ge\frac{\delta}{\tau YK_\delta}\longrightarrow\infty.
\]
The historical upper fields share a joint source space within each finite
program, so the reverse triangle inequality gives the claimed feature
displacement from initialization. Likewise, grid-matching prediction
interpolants cannot converge uniformly to a continuous path starting at
zero: a fixed positive level is attained at times tending to zero.
These are comparisons of already-defined fixed-program population limits;
no uniform-in-width or simultaneous width/time limit is established or used.

## Two-step obstruction, shooting, and rebound

Specializing `RESULT.md` (3)--(11) to \(y=Re_1\), and writing
\(s=\tau R\), reproduces `STEP_SHOOTING.md` (1)--(6), including
the Gaussian-reuse part of \(\Gamma_{ab}\). In particular, the reverse
source variances are \(20/3\) and \(52/27\), and the upper response
is a polynomial of total degree at most three in jointly Gaussian sources.

The Gaussian multiplier estimate in (9) is valid. In the orthonormal
Hermite basis, the even and odd blocks for the quadratic form
\(P\mapsto\mathbb E[g^2P^2]\) on degree at most three have matrices
\[
\begin{pmatrix}1&\sqrt2\\\sqrt2&5\end{pmatrix},\qquad
\begin{pmatrix}3&\sqrt6\\\sqrt6&7\end{pmatrix}.
\]
Their extreme eigenvalues are \(3-\sqrt6\) and \(5+\sqrt{10}\).
Expanding in the other independent Gaussian coordinates proves the same
bounds for a multivariate polynomial, including singular original source
covariances. The new linear source cannot cancel the third Hermite chaos
of the trained cubic contribution. Its squared norm is
\(2v^\top Sv+4(v^\top Se_1)^2\), with the claimed lower bound.

The lower-field calculation gives
\[
\mathbb E[X_1^2P_2^2]
=1-\frac{40}{9}v+\frac{2240}{243}v^2
\ge\frac{13}{28},\qquad v=q\tau s^2.
\]
Combining these estimates reproduces
\[
f_{2,2}=f_{3,2}\ge
\frac{169(3-\sqrt6)}{142884}s^5
\]
on the stated uniform interval of steps. Bounded two-step loss would
bound \(s\); polynomiality then bounds \(f_{1,2}\) on a compact
\((s,\tau)\) rectangle, contradicting \(f_{1,2}=R+O(1)\) as
\(R\to\infty\). This final compactness step is valid.

In the shooting regime \(\tau\to0\), \(s\to\infty\),
\(\tau s^2\to0\), the upper new-source norms are \(O(s^4)\)
for sample one and \(O(1)\) for the transverse samples. They are
smaller than the retained response terms of orders \(s^6\) and
\(s^2\), respectively. The discarded transverse response terms have
the stated additional factor \(\tau\). This verifies (17)--(19), with
\[
A_*=\frac{114688000}{729},\qquad B_*=\frac{280}{81}.
\]
Substituting \(\tau=aR^{-12/13}\) gives uniform asymptotics on a
compact positive interval in \(a\), so the intermediate-value construction
of actual roots \(f_{1,2}=R\) is justified.

At those roots the next population residual is exactly \((0,b,b)\).
Orthogonality fixes the first lower feature under that next update.
Consequently the exact identities \(w_3=w_2-U\) and
\(Z_1^{(2),3}=Z_1-V\) follow from the readout and trained-matrix
updates, with the factors in (22) unchanged. The finite-width residual
need not vanish identically: the limit is taken at each fixed choice of
parameters before the large-label comparison.

The orders \(U=O_{L^p}(s^{-3})\), \(V=O_{L^p}(1)\),
\(w_2=O_{L^p}(s)\), and \(Z_1=O_{L^p}(s^6)\) make every
term other than \(-\mathbb E[UZ_1^2]/\sqrt3\) at most \(O(s^7)\).
The latter has the nonzero leading coefficient
\[
\frac{2B_*}{3A_*}\left(\frac29\right)^2
\left(\frac{1280}{27}\right)^2\mathbb E[G_1^{12}]
=\frac{12320}{729}.
\]
Thus the stated negative target-output rebound and the divergence of
\(L_3/L_2\) follow. They concern this selected family, not every
choice of common step or every later iterate.

## Projection constants and fitting boundary

For the limiting lower feature span generated by
\(F=(D_1^2,X_2^2,X_3^2)\), the moments are
\[
\mathbb E[D_1^2]=320/9,\quad
\mathbb E[D_1^4]=43520,\quad
\mathbb E[X_1^2D_1^2]=640/3.
\]
Here \(D_1\) is independent of \(X_2,X_3\), even though its
transpose source can be correlated with the other transpose sources.
The Schur complement of the lower Gram block is positive. Its inverse
calculation gives
\[
\|(I-\Pi_F)(X_1^2/\sqrt3)\|_2^2=\frac{1455}{2714}.
\]
The leading learned-matrix increment has upper factor \(2G_1^3/3\)
of squared norm \(20/3\), so its projected squared-norm coefficient
is \(4850/1357\). This checks the report's statement about the learned
increment; it supplies no calculation of cross terms involving \(W_0\).

For \(y=(4,1,1)\), direct rational arithmetic reproduces
\[
Q_0y=(130,82,82)/27,\qquad
\tau_{\rm opt}=171/281,\qquad
\inf_{\tau>0}\mathcal L_1=242/281.
\]
The highest pure-mode coefficient recursion follows from the current
cubic term: for \(t\ge2\), every older feature has strictly smaller
source degree. Independence of the lower roots from the transpose sources
justifies the Hermite projection bound, including when other source
covariances are singular. The ratio estimate (21) in
`TAIL_SELECTED_FITTING.md` therefore checks, but is only a coefficient
ratio. As the report correctly states, two lower moment bounds do not
give an output ratio bound.

The selected boundary in (23) is a legitimate minimum of a nonempty
closed set, is positive, and satisfies \(g_K(\tau_*)=\delta\).
Its trajectory remains in \([0,\delta]^3\). For \(\delta=1/2\),
the loss bound is indeed \(17/4\), so this selection proves no fitting
claim. The formatting `min` in that display is merely a typography issue.

All displayed rational constants checked above were additionally recomputed
with exact rational arithmetic and integer Gaussian moments, without
stochastic simulation. No input file or shared repository path was edited.

The unresolved statement for this unequal-label example is still
\[
\exists\tau>0\ \exists K<\infty:
(u_K(\tau)-4)^2+2(v_K(\tau)-1)^2\le3/2.
\]
The tail singularity, the small-step two-update exclusion, and the selected
next-update rebound neither force nor exclude this event. This audit does
not convert their conditional mathematical validity into an established
fitting theorem or a promotion decision.
