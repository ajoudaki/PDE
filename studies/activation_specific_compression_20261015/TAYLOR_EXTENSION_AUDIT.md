# Adversarial audit of transformed Taylor compression

Verdict: **PASS for the stated conditional, exact-real, finite-panel theorem.**
No substantive mathematical gap was found. The separate dense fitting theorem
supplies equation (1) of the Taylor note. This audit does not promote the
results or establish the paper's original sharper count or unmodified optimizer.

## Scope and frozen inputs

The complete audited study inputs were:

- TAYLOR_EXTENSION.md, SHA256
  1d430b0eec5587a672f0206bfb25bffde3af4e3785884f3a6a1d840e1728b5e4;
- TRANSFORMED_COORDINATES.md, SHA256
  1ca7d99c7af8682ad399b267113fdecef9ab1f4baa83a0e5472c66d10ae3c0d6.

The first version supersedes the assignment's earlier df51ae... version by
the supervisor's instruction. Four missing display closers in the transformed
note were repaired before its final hash, without changing mathematics.

The complete paper/compact_selected.tex was read to check its sparse-coordinate
lemma and finite-origin-jet compiler, SHA256
cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd.
No result from paper/compact_foundations.tex was needed: the present proof
establishes its own source disks and assumes dense operator/fitting bounds.
The notation contract and required proof and canonical-notation skills,
including the neural-network reference, were applied. No other study,
experiment, or external paper was used.

This reviewer derived SUPERFLAT_DYNAMICS.md earlier in the same scoped task.
That theorem is used here only to discharge the Taylor note's explicit dense
hypotheses; this is not an independent re-review of the dense theorem.

## Exact coordinates and analytic bounds

With \(g=\phi_1'>0\), the primitive
\(\mathcal F(a)=\int_0^a g(u)^{-1}\,du\) is an increasing real bijection. Its
inverse satisfies \(\mathcal A'=g(\mathcal A)\), and
\(\psi=\phi_1\circ\mathcal A\) satisfies \(\psi'=g(\mathcal A)^2\).
Differentiating the primitive offset cancels exactly the factor \(g(A_a)\)
in the orthogonal first-coordinate flow. The factors \(2/m\) and \(1/n\),
physical clock, and dense optimizer in equation (6) check.

On the original-variable disk of radius \(b(1+|a|)^{-3}\), the change in
\(z^4\) is uniformly small. Thus
\[
|g(z)|\le c\exp(-c_*e^{a^4}).
\]
The ratio of disk radius to this speed has positive infimum. Picard iteration
therefore gives inverse branches on primitive-coordinate disks of fixed
radius. Overlapping branches agree on a real interval and hence on the
overlap. This proves the strip extension and bounded \(\psi,\psi'\) and
\(\mathcal A'\). Higher derivatives are bounded on smaller strips. The
argument does not assert a fixed-strip bound for the original \(\phi_1'\).

The derivative of \(\phi_2\) is bounded on a fixed strip strictly inside its
branch points at \(\pm i\). A parameter perturbation of norm \(b_0n^{-1/2}\)
changes each primitive coordinate and each second preactivation by bounded
small constants. The normalized forward and response norms stay bounded.
The complex matrix velocity has bounded Frobenius norm: the \(1/n\) factor
cancels the two \(O(\sqrt n)\) vector norms in each outer product. The other
velocities have bounded RMS. Cauchy's formula gives vector-field derivative
norm \(C\sqrt n\), and Picard gives the common time radius \(c n^{-1/2}\).
This establishes complex source disks, rather than inferring them from real
analyticity.

The real operator and exponential residual bounds imply all real RMS bounds
in (7). Since \(|\phi_2(z)|\le\sqrt{|z|}\), integration of the exact readout
equation gives \(\sup_{t,i}|w_i(t)|\le Cn^{1/4}\). No adaptive independence or
maximum estimate for \(W^\top\delta\) is assumed.

## Compiler provenance and paired Taylor errors

The common source disks contain a smaller closed rectangle with a holomorphic
neighborhood and a uniform coordinate bound. These verify the hypotheses of
the paper's finite-origin-jet compiler for the transformed autonomous ODE.
All inputs to that compiler are initial weights, offsets, data, labels, and
fixed functions. Finitely many derivatives at zero suffice to recover any
fixed finite set of later Taylor coefficients to any positive accuracy.
No later dense state or trajectory sample is an input. Setup work and its
number of origin jets are unrestricted and discarded.

The initialized-image pairing is valid for a specific reason worth retaining
in a consolidated proof. For source curves \(u(t)\) and \(W(0)u(t)\), their
exact Taylor coefficients at a common anchor satisfy
\[
c_k^{\rm image}=W(0)c_k^{\rm base}.
\]
Both curves have their own coordinate bound \(C\sqrt n\) on the same disk.
Consequently the exactly paired Taylor polynomials have coordinate tails
\(C\sqrt n\,2^{-K}\) simultaneously. This would not follow merely from a
generic coordinate approximation to the base; it follows from analyticity
of both curves and their coefficient identity.

For compiler error, approximate a scaled base coefficient in ordinary
Euclidean norm by \(\varepsilon\), then define its image by exact application
of \(W(0)\). The image error is at most \(C_0\varepsilon\) in Euclidean norm
and therefore coordinatewise. On a half-radius panel these errors sum to at
most \(2\varepsilon\) and \(2C_0\varepsilon\). For example
\(\varepsilon\le\eta/[64(1+C_0)]\), together with the independent Taylor-tail
bounds, gives both source errors at most \(\eta\). The transpose images have
the same proof. There is no missing \(\sqrt n\) in this Euclidean coefficient
step. Tightening base coordinate tolerance by \(\sqrt n\) would be a safe but
unnecessary alternative, adding only \(O(\log n)\) to the degree.

## Sparse metric and action defects

The finite barrier proof and normalization of the paper's sparse-coordinate
lemma check. Its exact isometry and inequalities
\[
D_j/4\preceq M_j\preceq D_j,\qquad
\mathbf1^\top D_j\mathbf1\le4
\]
give a coordinate multiplication bound of twice the coordinate supremum.
The selected directions correctly avoid assuming coordinate gates are
self-adjoint in these metrics.

A source approximation of coordinate error \(\eta\) has restricted
\(M_j\)-norm error at most \(2\eta\) and dense RMS error at most \(\eta\).
Expanding one factor at a time gives precisely
\[
|\langle u_I,v_I\rangle_M-u^\top v/n|
\le3\eta(\|u\|_2+\|v\|_2)/\sqrt n+9\eta^2.
\]
The inequality also applies at two different times, as needed below.

The initialized mixer has operator norm at most \(\|W(0)\|_{\rm op}\):
its source-basis coefficient matrix has that bound and the restriction maps
are metric isometries. For a paired approximant \(u_\eta\in E_1\) with
\(W(0)u_\eta\in E_2\),
\[
B(0)(u_\eta)_{I_1}=(W(0)u_\eta)_{I_2}.
\]
Subtracting this exact identity gives initialized action error at most
\(2(C_0+1)\eta\). Reversing the layers proves the adjoint statement.

For completeness, with \(\gamma=2/m\), subtracting the dense and reference
outer-product integrals gives the forward defect as
\[
\begin{aligned}
&B_R(t)(u_a(t))_{I_1}-(z_a(t))_{I_2}\\
&=d_{\rm init}-\gamma\int_0^t\sum_b r_b(s)(\delta_b(s))_{I_2}
\left[\langle(u_b(s))_{I_1},(u_a(t))_{I_1}\rangle_{M_1}
-u_b(s)^\top u_a(t)/n\right]ds .
\end{aligned}
\]
Every bracket is \(O(\eta)\), restricted response norms are bounded, and
\(\int\|r\|_2<\infty\). This proves the first estimate in (23).
The reverse defect is the initialized adjoint defect plus
\[
-\gamma\int_0^t\sum_b r_b(s)(u_b(s))_{I_1}
\left[\langle(\delta_b(s))_{I_2},(\delta_a(t))_{I_2}\rangle_{M_2}
-\delta_b(s)^\top\delta_a(t)/n\right]ds ,
\]
which proves the second. The output defect is the pairing estimate for
\(w,H_a\). No source approximation error is differentiated.

The reference mixer's operator norm stays bounded by its initial norm plus
an integral of bounded outer products against the residual. Its Frobenius
norm need not be uniformly bounded; the proof uses Frobenius norm only for
the difference of mixers. Hence no \(\sqrt q\) loss is hidden here.

## Stability, endpoint, and storage

Forward subtraction uses bounded real derivatives, metric multiplication,
and the action defects to give (24) and output error \(C(e+\eta)\).
The response difference is correctly split as
\[
\delta_C-\delta_R
=\phi_2'(Z_C)\odot(w_C-w_R)
+[\phi_2'(Z_C)-\phi_2'(Z_R)]\odot w_R.
\]
Only the second term costs \(Cn^{1/4}\), through the dense-reference readout
maximum. No selected-coordinate maximum is needed. There is no first-layer
activation gate in the transformed offset direction.

Residual-free directions have uniformly bounded norms on a fixed tube.
Splitting velocity differences using the candidate direction for residual
differences and the dense residual for direction differences yields
\[
D^+e\le C[1+(1+n^{1/4})\rho(t)](e+\eta).
\]
Its coefficient integrates to \(O(T+n^{1/4}+1)\). The chosen tolerance with
\(\log(1/\eta)=O(n^{1/4}+\log(en))\) closes the tube and gives polynomially
small error up to \(T=O(\log(en))\). Together with the source radius this gives
\(q=O(mn^{3/4}\log(en))\).

The terminal system (28) is autonomous. Its clock, thresholds, current
parameters, and output coordinates are all retained. Equation (29) is the
actual directional derivative of the raw observation from those states.
The chain rule gives \(F=f_C^{\rm raw}\) through time \(T\).

The transition uses only first-derivative observation estimates
\[
\|G_C\|\le C\rho_C^{\rm raw},\qquad \|Df_C^{\rm raw}\|\le C.
\]
These use metric Cauchy--Schwarz and bounded gates and do not differentiate a
backward response, so no \(n^{1/4}\) factor occurs. The raw residual starts
at \(O(n^{-D})\), remains at that scale on the unit transition interval, and
keeps the parameters in their fixed neighborhood. The output equation
preserves the same error scale. After \(T+1\), parameters are frozen and
\(\dot F=-(F-y)\). Every retained state converges, and training observations
fit exactly. This does not assert that the unmodified raw selected flow fits.

For passive inputs, the affine first-coordinate identity (33) follows
exactly from the training-span velocity. The Gaussian maximum event and
primitive bound put real passive arguments at \(O(\sqrt{\log(en)})\).
Their original-variable complex neighborhoods have radius at least
\(c[\log(en)]^{-3/2}\). Bounded inverse derivative gives source time radius
\(c n^{-1/2}[\log(en)]^{-3/2}\), and thus
\(q=O(Mn^{3/4}[\log(en)]^{5/2})\).
Real passive forward subtraction remains uniformly Lipschitz. Formula (39)
is its correct derivative. Dense passive tails obey \(|\dot f_b|\le C\rho\);
selected passive outputs follow the raw derivative and then freeze. This
establishes the claimed passive endpoint. The additional event fails with
probability \(O(Mn^{-2})\) for fixed panel size \(M\).

Metrics, their inverse/factorization caches, mixers, and matrix workspaces
cost \(O(q^2)\). Indices, selected offsets, fields, directions and outputs
cost \(O(Mq)\). Data and input coefficients cost \(O(Md+Mm)\), and the clock
adds one coordinate. This gives the stated counts
\[
O(m^2n^{3/2}[\log(en)]^2+md),\qquad
O(M^2n^{3/2}[\log(en)]^5+Md).
\]
They are \(o(n^2)\) for each fixed problem. No dense coefficients, source
bases, later trajectory, or panel schedule are retained.

## Qualifications

The theorem is an exact-real dynamical construction. The inverse activation
is a fixed mathematical function. The finite-accuracy quadrature/bisection
paragraph establishes evaluability and auxiliary storage, not the preservation
of the all-time theorem under a fixed-accuracy evaluator or numerical ODE
solver. No such numerical claim is required or asserted. Absence of a finite-bit
or efficient-setup guarantee is material.

The audited scope is a chosen finite panel coupled to the dense initialization.
It does not establish whole-sphere approximation, the paper's sharper count,
an independent-initialization error ratio, or a feature-learning witness
outside the panel. The dense canonical flow is unchanged; the selected
optimizer and terminal observation are explicitly changed.

No mathematical revision is required for the audited versions. A consolidated
presentation should retain the simultaneous paired-tail explanation above and
the distinction between the exact function and its approximate evaluator.

## Addendum: one predictor with a terminal linear correction

The complete TERMINAL_PREDICTOR.md was subsequently audited at SHA256
e3ff4aa720a9e479f759a84e8a6dd1a9fc05459bef0945a3294e1a16d7d9baa3.
Verdict: **PASS as a replacement for the moving-output-buffer construction.**
The earlier frozen audit remains valid for its original runtime.

The input reduction retains an orthonormal basis \(U_0\) of the full declared
panel span and the selected rows \(C_0=(W^{(1)}(0)U_0)_{I_1}\). Its width cost
is \(O(qM)\), while the input map costs \(O(Md)\). For queries in that span,
the initial first-layer action is exact. The affine first-coordinate update
in equation (3) follows from the fact that every trained first-layer velocity
lies in the span of the orthonormal training directions. At a training input
the coefficients isolate the corresponding trained coordinate. Hence the
single raw map agrees exactly with both the training and passive maps in the
underlying Taylor construction.

No exact metric isometry for the newly retained columns of \(C_0\) is needed:
this array supplies exact fixed selected initial coordinates. Source isometry
is used on the feature and response source families, already included in the
original construction. Its addition does not increase the source rank.

The smooth cutoff satisfies \(0\le\chi\le1\), is one through time \(T\), and
is zero after \(T+1\) under the autonomous clock \(\dot s=1-s\).
The parameter equation therefore agrees with the audited raw dynamics through
\(T\), and the same transition argument keeps the raw training residual
\(O(n^{-D})\) while moving parameters only \(O(n^{-D})\).
The cutoff's derivatives may grow with width, but no bound on those derivatives
is required for this argument; only its range and support are used.

The algebraic prediction correction uses the normalized coefficient
\[
\widehat v_a^\top\widehat v=v_a^\top v=x_a^\top x/d.
\]
Thus at a training input the corrected prediction is exactly
\(\chi f_a^{\rm raw}+(1-\chi)y_a\), and it fits exactly once \(\chi=0\).
For any unit query in the panel span,
\[
\sum_a|\widehat v_a^\top\widehat v|^2\le1,\qquad
|f_C-f_C^{\rm raw}|\le\|r_C^{\rm raw}\|_2.
\]
The correction is therefore \(O(n^{-D})\) throughout the transition and
afterward. It does not require passive labels or higher-degree cardinal
functions.

The derivative of the first-feature map used in equation (12) is correct:
it has an outer factor \(g(A_C(\widehat v))\) and inner factors
\(g(A_{C,a}^{\rm train})\) multiplying offset variations. Both are bounded
real coordinate multipliers. The metric multiplication inequality and
orthonormal query coefficients give an operator bound independent of width.
The product rule through the mixer, second activation and readout gives
\(\|Df_C^{\rm raw}\|\le C\); no selected backward maximum is needed.

Combining the finite-horizon raw comparison, the \(O(n^{-D})\) transition,
the correction bound, and the dense passive tail proves equation (15) on
the complete time interval including its endpoint. After \(T+1\) the raw
parameters and correction are fixed, while the bounded clock converges.
Training fitting and convergence are therefore exact. The zero-label case
is stationary in every parameter block, and the correction vanishes.

The runtime uses one common query map, one clock, a prescribed parameter
direction, and an algebraic linear output skip. It needs no moving output
coordinates or output directional derivatives. The extra first-map storage,
input map, fixed thresholds, and work arrays fit the stated total counts.
The theorem remains an exact-real, coupled, finite-panel theorem with an
explicitly modified selected optimizer and predictor. It does not prove
that the raw selected optimizer fits when run forever. No mathematical
revision is required for this addendum.
