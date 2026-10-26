# Independent isolated review of the classical initial-jet route

**Verdict: PASS for the expressly restricted initial-jet theorem and the almost-sure piecewise-analytic corollary.** I found no substantive gap in those conclusions. This is an internal mathematical review, not a promotion decision or an endorsement of the entire smooth MFP primitive language with nonsmooth activations substituted into it. Minor scope clarifications and a harmless correction to the primary source's proof are recorded below.

## Frozen inputs and review boundary

The reviewed note is `classical_route.md`, SHA256
`dfbd57e9c115a941dbd360769a6adac16a4b7026d716a333aa43a5f3eb54e2cb`.
The inspected primary source is Greg Yang, *Tensor Programs III: Neural Matrix Laws*, arXiv:2009.10685v3, local PDF SHA256
`6b0d6504c12373e6837de0aff5ab77bb18675a225fcda10d59b56540ec74b5da`, and its supplied text.
I checked Definition 2.1, Setup 2.2, Box 1, Theorem 2.10, Remarks 2.11–2.12, Appendix A.1, the complete Appendix L proof, its Gaussian-conditioning and concentration dependencies in Appendix K, and the elementary measurability observation in Proposition I.7. The current notation contract and the finite-program/differentiation sections of `docs/02-gaussian-reuse.qmd` were read only to compare scope. No study history, other route, other review, or other study was used. The canonical-notation skill, its neural reference, and the rigorous-mathematics skill were applied. No numerical agreement is used as evidence.

## Exact scope accepted

Fix depth, batch size, input dimension, deterministic data, positive block mobilities, and a finite requested derivative order. The data Gram may be singular, contain zero rows, or contain repeated samples. Hidden matrices have the original independent Gaussian entries of variance \(1/n\); their transposes are the actual shared transposes. First-matrix columns remain shared across samples. The stored readout is \(\alpha_n A_n\), with bounded deterministic \(\alpha_n\to\alpha\) and iid standard Gaussian \(A_n\). Both specified readout regimes are covered.

For piecewise-affine activations, the accepted hypotheses are exactly the closed countable knot set, the global linear value bound, and bounded branch slopes. Jumps and arbitrary assigned knot values satisfying the value bound are allowed. The conclusions concern classical derivatives at the realized finite-width initialization, followed by a width limit. They do not concern derivatives of a positive-time population limit.

The scalar \(L^p\) conclusion covers fixed polynomial expressions in normalized same-layer pairings of the constructed vector jets and scalar output/residual jets. In particular it covers every fixed physical-time derivative of outputs, squared loss, feature/preactivation Gram entries, the output tangent pairing with the stated metric, and its polynomial combinations including the loss-gradient metric pairing. The finite tensor-program representatives also give almost-sure empirical Wasserstein limits. Neither this empirical assertion nor the scalar theorem establishes uniform expected higher coordinate moments.

## Local branch and actual classical derivatives

The strengthened induction in (3) is sufficient and valid. On each open affine branch, a nonconstant activation has at most one zero. There are only countably many open branches. Thus the knot set together with non-open branch zeros is countable and is avoided by every nondegenerate conditional Gaussian preactivation.

For a nonzero input, the first preactivation has positive variance. It stays in its realized open branch on a parameter neighborhood. A zero activation value on the probability-one avoidance event can occur only on an identically zero affine branch. For a zero input, the first preactivation is identically zero under arbitrary parameter perturbations, so its activation is the constant assigned value \(\phi^{(1)}(0)\). This remains valid when the activation jumps at zero.

At a higher layer, conditioning on earlier weights gives variance

\[
\operatorname{Var}(z_{a,i}^{(\ell)}(0)\mid W^{(1)},\ldots,W^{(\ell-1)})
=\|h_a^{(\ell-1)}(0)\|_2^2/n.
\]

If this is positive, the same avoidance argument applies. If it vanishes, the stronger induction makes the entire preceding feature vector identically zero on a neighborhood, not merely zero at the initial point. Consequently the new preactivation is identically zero even as the current weight matrix varies. The next feature is the constant vector \(\phi^{(\ell)}(0)\mathbf1\). It may revive after a dead layer; the following induction step still applies. Finite intersections over all coordinates and samples give one full parameter neighborhood.

The affine replacement (4) therefore agrees with the actual parameterized network on that neighborhood. Arbitrary bounded choices of the selector at structural knots cannot change parameter gradients or physical derivatives of actual observables. They can change the auxiliary backward variables themselves; those variables should retain the note's interpretation as backward variables of the chosen replacement, rather than independent-preactivation derivatives.

The resulting squared loss is polynomial on the neighborhood. Its gradient field is locally Lipschitz and has a unique local solution, which stays in that neighborhood for some realization-dependent positive time. The polynomial field makes this solution smooth to all orders. No uniform-in-width neighborhood or existence time is needed. This proves simultaneous existence of all initial classical physical derivatives, including in the degenerate cases requested.

## Exact jets, scalar feedback, and observable coverage

The normalizations in (5) are correct: the output gradients on the first, hidden, and readout blocks are respectively

\[
\frac{\delta_a^{(1)}x_a^\top}{n\sqrt d},\qquad
\frac{\delta_a^{(\ell)}h_a^{(\ell-1)\top}}n,\qquad
\frac{h_a^{(L)}}n.
\]

Contracting with mobilities \(n\kappa_1,\kappa_2,\ldots,\kappa_L,n\kappa_{L+1}\) and differentiating the full mean squared loss yields (5). The Cauchy products in (6) and (7), including all residual coefficients and the division by \(k+1\), are exactly the factorial-normalized coefficients of this moving vector field. The computation is acyclic: parameter coefficients through degree \(k\) determine the forward/backward coefficients of degree \(k\), which determine degree \(k+1\) parameters. No frozen-direction substitution occurs.

Every positive-order hidden matrix coefficient is a finite sum \(cuv^\top/n\), so both orientations lower by (8). The original first-matrix columns are vector roots and their positive-order updates are fixed-data linear combinations of backward vectors. Thus no unnormalized growing-dimensional matrix object has been silently introduced into the jet program.

The scalar-feedback elimination (10)–(11) is exact. The only nonlinear evaluations after constructing the original forward pass are multiplication by fixed initial gates. Such multiplication distributes over scalar-weighted vector sums. Matrix actions are linear, and pairings distribute bilinearly. Repeating these rules through a fixed computation leaves a finite parameterless basis program and polynomial scalar coefficients in finitely many empirical pairings and \(\alpha_n\). In particular there is no discontinuous gate applied to an argument that has only been approximated after replacing a random scalar by its limit. This is the decisive reason Theorem 2.10 applies without the extra hypotheses associated with scalar-feedback tensor programs.

Equation (9) explicitly verifies the full output metric pairing. Its derivatives are finite sums of products of jet pairings, and

\[
\nabla\mathcal L_n^\top D_n\nabla\mathcal L_n
=\frac4{m^2}\sum_{a,b}r_a r_b\,
\nabla f_{n,a}^\top D_n\nabla f_{n,b}.
\]

This proves the advertised output/loss/kernel/metric coverage at arbitrary fixed physical derivative order. It does not require a bound on \(n^{-1}\sum_i|u_i|^q\) for \(q>2\). For positive-order represented matrices, the basic Frobenius contraction is exactly

\[
\left\langle\frac{uv^\top}{n},\frac{pq^\top}{n}\right\rangle_F
=\frac{u^\top p}{n}\frac{v^\top q}{n},
\]

and finite chains of compatible rank-one actions likewise reduce to pairings. This validates the contraction claim when understood through the expressly stated lowering rule. It does not establish arbitrary tensor-index contractions or arbitrary coordinatewise powers of derivative fields.

## Primary theorem and singular Gaussian regression

The parameterless basis satisfies Setup 2.2: its root tuple comprises the \(d\) first-matrix columns and an independent standard Gaussian readout root; every hidden matrix is independent of those roots and other matrices. Constant vectors can be generated by constant coordinate maps. Singular Gaussian root covariance is permitted. All functions are measurable and polynomially bounded: activations are linearly bounded, selectors are bounded, and their products with basis-vector coordinates are polynomially bounded. The number of nodes and the functions are fixed as \(n\to\infty\). The factor \(\alpha_n\) is outside the program. Layer typing is compatible with the equal-width theorem.

Theorem 2.10 gives almost-sure convergence for every fixed polynomially bounded empirical test, with representatives defined by Box 1 and Remark 2.12. It does not supply the general polynomial-test \(L^1\) theorem: Appendix A explicitly calls that Conjecture A.4. The note correctly avoids using it.

I checked why rank stability in this theorem is proved rather than assumed. Appendix L inducts simultaneously on empirical moments and a core set of Gaussian-action variables. The core has a full-support density in its own independent coordinates and eventual avoidance of fixed triangular arrays of Lebesgue-null sets. A limiting linear identity among polynomially bounded functions of the core therefore becomes an exact identity at all coordinates for all sufficiently large widths. Lemmas L.11–L.12 apply this to squared linear combinations to show eventual equality of empirical and limiting Gram kernels. Pseudoinverses consequently converge on the resulting fixed-rank stratum. A zero limiting innovation is an eventual exact linear combination of previous calls (Lemma L.14), so a discontinuous test is never passed through an uncontrolled small nonzero innovation.

For a positive limiting innovation, Gaussian conditioning gives, with previous forward inputs \(Y\), reverse inputs \(V\), and corresponding outputs \(X,U\),

\[
Wh\mid\text{past}\ \stackrel d=\ Eh+\sigma\Pi_V^\perp z,
\qquad
E=XY^++V^{+\top}U^\top-V^{+\top}U^\top YY^+,
\]

where \(z\) is a fresh standard Gaussian vector and

\[
\sigma^2=\|\Pi_Y^\perp h\|_2^2/n.
\]

The conditioned coefficients converge by rank stability. Appendix K's projected-Gaussian moment bound makes empirical centered fluctuations summable; Gaussian convolution at positive variance controls changes of the conditional mean and variance even for merely measurable polynomially bounded test functions. The zero-innovation and positive-innovation cases complete the induction. This is adequate for the discontinuous gates and singular histories in the present note.

There is a harmless arithmetic error in the supplied primary proof of Theorem K.23, printed page 59: the one-double-index/small-correlation term is written as \(n^{1.75(p-1)}B''_{2p}\). From the preceding displayed product it is instead

\[
n^{-(p-1)/4}\,n\,n^{2p-2}B''_{2p}
=n^{1.75p-0.75}B''_{2p}.
\]

After dividing by \(n^{2p}\), the corrected exponent is \(-p/4-3/4\). For \(p\ge6\) it is at most \(-9/4\), so the required \(n^{-3/2}\) bound and the summable bound used in Appendix L still follow. The theorem needed here survives this explicit repair; its use is not resting on the incorrect exponent.

The evaluator (12)–(14) matches Remark 2.12 at matrix variance \(1/n\). Its Gaussian covariance is the uncentered input second-moment Gram, not the covariance of centered nonlinear inputs. The two orientations have independent Gaussian source groups, while their interaction remains in the correction. For \(C_{st}=\mathbb E[U_sU_t]\) and \(b_s=\mathbb E[\zeta_sH]\), every \(q\in\ker C\) gives both \(\sum_s q_s\zeta_s=0\) and \(\sum_s q_sU_s=0\) almost surely. Hence \(b\in\operatorname{im}C\), and all solutions of \(Ca=b\) produce the same correction field. This proves singular and duplicate-call consistency. Using every earlier opposite-orientation call, including one introduced after the current input was formed, is legitimate by Lemma L.4: enlarging that history leaves the correction unchanged.

The step-function example correctly separates physical branch derivatives from Gaussian source regression. For \(y=W\mathbf1\) and \(u=\mathbf1_{\{y>0\}}\), the correction coefficient is \(\mathbb E[\gamma\mathbf1_{\{\gamma>0\}}]=1/\sqrt{2\pi}\). Replacing it by the almost-everywhere zero classical derivative would give an incorrect limit.

## Independent moment and empirical-law check

The root RMS moments follow from Jensen for powers at least two and monotonicity of \(L^p\) norms for smaller powers. For each hidden matrix, two \(1/4\)-nets give

\[
\Pr(\|W\|_{\rm op}>t)\le 2\,9^{2n}e^{-nt^2/8}.
\]

For sufficiently large fixed \(t_0\), this is bounded by \(2e^{-nt^2/16}\) for \(t\ge t_0\). Integrating the tail proves uniform moments of every fixed order. Thus the note's \(B_n\) has all uniform moments.

The deterministic induction uses only matrix operator norms, bounded diagonal gates, linear activation growth, Cauchy–Schwarz for normalized pairings, and the exact rank-one operator norm. These operations preserve a polynomial bound in \(B_n\), with degree and constants depending on the fixed graph and requested order. First-matrix actions use only fixed coefficients \(x_{a,j}/\sqrt d\). It follows that every admitted scalar satisfies \(|O_n|\le P_R(B_n)\), hence has moments of arbitrary fixed order uniformly in width. This is an independent uniform-integrability proof, with no appeal to Appendix A's conjecture or to expected coordinate powers. Almost-sure scalar convergence plus a higher uniform moment gives every finite \(L^p\) conclusion by the stated tail split.

For the empirical-law claim, a countable determining family of bounded continuous tests and integer norm moments can be intersected on one probability-one event. Weak convergence plus an integer moment above the desired real \(q\ge1\) gives convergence of the \(q\)-th moments and therefore Wasserstein convergence. Replacing convergent scalar coefficients in (10) by their limits has vanishing empirical Wasserstein cost by the displayed coupling bound. This passage is valid without taking expectations of empirical higher moments.

## Piecewise-analytic corollary and ReLU example

For an analytic branch, zeros are isolated unless the branch is identically zero. The isolated zeros across countably many intervals are countable. The local induction therefore survives with analytic germs in place of polynomial germs. At a structural zero, a constant germ gives the actual composition on the parameter neighborhood. The global polynomial bounds on each fixed derivative selector make any fixed-order composition expansion a parameterless polynomially bounded program after distributing scalar coefficients and coordinate products. This proves the almost-sure scalar and empirical-law assertions. The note correctly leaves scalar \(L^p\) convergence open for that larger class: a term such as \(\phi''(z)\odot z_{[1]}^2\) is not controlled in RMS by the affine-case estimates.

For the one-hidden-layer ReLU example, (19) retains the full batch Gram, both mobilities, and the centered independent readout. The angular integrals for \(Q\) and \(D\) are correct, including perfectly correlated/anticorrelated samples and zero-variance samples. The initial tangent pairing is

\[
T_{ab}=\kappa_1\alpha^2G_{ab}D_{ab}+\kappa_2Q_{ab}.
\]

Direct differentiation of its finite-width counterpart gives (24); each term is linear in the independent centered initial readout, so its empirical limit is zero. Hence the moving-flow identities give

\[
f_n'(0)\to\frac2mTy,\qquad
f_n''(0)\to-\frac4{m^2}T^2y.
\]

The frozen-direction Hessian term in (26) has zero limit, so the distinction from the actual second physical derivative is substantive. Differentiating \(\mathcal L_n=r_n^\top r_n/m\) yields exactly the three limits in (27), including the coefficient \(16/m^3\) in the second derivative. Uniform scalar moments justify all products in these conclusions. The example is a valid full-batch symbolic check, not just a special-data or numerical check.

## Clarifications worth incorporating

1. At lines 90–104, say explicitly that the scalar polynomial expression and its deterministic coefficients are fixed independently of width, apart from the separately displayed \(\alpha_n\). This is the natural interpretation used by the proof; permitting arbitrary width-dependent coefficients would plainly invalidate the claim.
2. In the hidden-weight contraction bullet, specify positive-order represented increments and contractions that actually lower to the stated pairings. Equation (8) does not by itself define a theorem for arbitrary dense-matrix traces or arbitrary tensor contractions involving the initial matrix.
3. For compatibility with the notation contract, state the empirical-law assertion first for a same-layer tuple with the Euclidean tuple metric. If mixed-layer coordinate tuples are intended, specify the product realization obtained by joining the independently typed source spaces. The equal-width tensor-program embedding supports that realization, but the type convention should be explicit.
4. Record the repaired exponent in the primary-source proof audit if this result is later packaged as self-contained theory. It does not change the invoked theorem or the candidate's conclusion.

These are clarity/source-audit repairs, not an outstanding uniform-integrability or nondegeneracy obligation for the declared piecewise-affine scalar class. The substantive exclusions at the end of the note must remain: fixed discrete updates can cross branches; arbitrary nonlinearities of derivative fields and scalar-dependent gate evaluations are outside this proof; the smooth chapter's inverse-free normal form is not recovered; and no positive-time limit may be differentiated on the strength of this theorem.

## Authorized synthesis check and final revision recheck

After the frozen proof review, the supervisor explicitly added **master_extension.md**, initially SHA256 08fcff2805cc1193ec2431629d6b0971bbd76e5fafb56ae4a0d2b95219be38bc, to this review's allowed inputs. I checked Section 2 and the classical-scope statements elsewhere for faithful synthesis. I did not read its linked population route, obstruction note, foundation audit, implementation, or other reviews, and do not certify Theorem B.

Section 2 faithfully states the accepted local classical theorem, original Gaussian scaling, physical mobilities, singular-data allowance, bounded-gate moment argument, scalar-feedback elimination, and regression evaluator. Its exclusions correctly prevent an inference to arbitrary input derivatives at zero inputs, discrete updates, or unrestricted nonlinear derivative-field programs. The distinction between exact finite-width derivative compilation and subsequent Gaussian width evaluation is now explicit. Section 4 preserves the separate almost-sure status of the analytic corollary and does not advertise expectation convergence for it. Section 5 correctly separates the density-jet prototype from a physical derivative compiler.

The additional step-response second-moment example is independently checkable without its linked note. Put \(e=\mathbf1\), \(y=We\), and \(u=\mathbf1_{\{y>0\}}\). Conditioning on \(y\) gives

\[
\mathbb E\!\left[\frac{\|W^\top u\|_2^2}{n}\,\middle|\,y\right]
=\left(\frac{y^\top u}{n}\right)^2
+\left(1-\frac1n\right)\frac{\|u\|_2^2}{n}.
\]

Since the \(y_i\) are iid standard Gaussians, taking expectations yields

\[
\mathbb E\frac{\|W^\top u\|_2^2}{n}
=\frac1{2n}+\left(1-\frac1n\right)\frac1{2\pi}
+\left(1-\frac1n\right)\frac12
=\frac12+\frac{1-1/n}{2\pi}.
\]

Thus the synthesis's displayed limit and exact finite expectation agree with the regression rule. The simple ReLU-shift example in Section 4 also correctly shows that a finite classical second derivative need not equal the second derivative of the limiting Gaussian expectation.

The supervisor incorporated clarifications 1–3 into **classical_route.md**. The final checked hash is **7cebf00adf5e9d188fe024f79d0699878120f26f21cbf3a3cfa62e2479301251**: it now explicitly fixes polynomial coefficients, restricts the matrix-contraction bullet to positive-order represented coefficients lowering to pairings, and states the empirical law for same-layer tuples with the Euclidean tuple metric. These changes preserve the proof and close the corresponding presentation issues.

The final checked **master_extension.md** hash is **3d731a30247a4972abb3fed73d230ec1a7e1750831234e21aae0a95b2a068fac**. In addition to the compilation/limit distinction and same-layer tuple wording, the final narrow recheck verified that the readout scale is explicitly deterministic and that the analytic-corollary summary includes polynomial growth of assigned breakpoint values. These close the two missing hypothesis restatements in the earlier synthesis.

**Final recheck verdict: PASS for the revised classical route and PASS for the classical portions of the final synthesis.** There is no unresolved substantive mathematical objection within that declared scope. The broader population theorem remains outside this review, and this internal verdict is not promotion authorization.
