# Isolated review of the distributional MFP extension

**Verdict: the claims actually stated in the three supplied notes pass this review.** Allowing arbitrary finite-jump distributional activation derivatives does **not** extend the unchanged MFP derivative/product language with its exact finite-width derivatives and deterministic finite expectations and limits in every finite \(L^p\). The supplied counterexamples disprove that unrestricted statement. The positive note proves a useful, more restricted calculus of population Gaussian pairings, including all finite parameter derivatives under its stated support and growth conditions. It does not prove an enlarged finite-width MFP theorem. I found no substantive mathematical defect requiring a correction to these conclusions.

This is an isolated mathematical review, not a promotion decision. The question supplied to the reviewer was whether distributional finite-jump derivatives preserve the original language and limits, without a prescribed positive or negative verdict. The review used the three complete scientific notes below, the complete notation contract, the finite-program section of the assigned book chapter, and the relevant complete statements and qualifications in the supplied Tensor Programs III v3 text. No study README, study history, earlier review, other study, or author's unlisted research artifact was read. An initial overbroad command also emitted later passages from the same assigned book chapter; those passages were not used in this assessment.

**Frozen inputs and provenance.** Paths in this table are relative to `/home/amir/Codes/PDE`; hashes are SHA256.

| Input | Reviewed hash |
|---|---|
| `studies/mfp_nonsmooth_calculus_20261015/distributional_master_boundary.md` | `931bbe5200369e40aaf0924bf21a5d008ad716f26caf88d79bb9383c7e5ef91e` |
| `studies/mfp_nonsmooth_calculus_20261015/general_classical_route.md` | `3090dd93f97aed4b09928d574fc6fe0dbd76c60b1a86678f0bc995bc0887678a` |
| `studies/mfp_nonsmooth_calculus_20261015/transverse_distribution_route.md` | `7d69783d8c5f6b9cdbd8f9f9d711fdb6e9703ceb881290af552bee40ca69fa02` |
| `docs/notation.qmd` | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |
| `docs/02-gaussian-reuse.qmd` | `a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708` |
| `data/generated/mfp_nonsmooth_calculus_20261015/sources/tp3-v3.txt` | `7da471803779bc2f584cf34b262b47d353ec98181c4ffaa88f4d18b2571648d7` |
| Corresponding `tp3-v3.pdf` | `6b0d6504c12373e6837de0aff5ab77bb18675a225fcda10d59b56540ec74b5da` |

The classical note was first read completely at hash `220e30333d785ab07afc1dd1765b4b8a7970fca084ccf80ab59d4c050e5b3e43`. Its subsequent change only replaced the first Gaussian-law expression's plain parentheses by inline-math delimiters. Reversing precisely that substitution in the final file reproduces the original hash, so the reviewed mathematics is identical. The positive note was read completely after the supervisor supplied its final frozen input.

The book material used was lines 252–1293, covering the primitive grammar, scalar theorem, source-response construction, full raw-entry moment and clipping proofs, exact differentiation, initialization normal form, worked programs, and symbolic interface. The TP text was consulted for Definition 2.1, Setup 2.2, Box 1, Theorem 2.10 and Remarks 2.11–2.12; Appendix A.1, including Theorems A.1–A.2 and Conjecture A.4; and Appendix E through Theorem E.15, including its parameter-control and rank-stability definitions and qualifications. The required canonical-notation skill, its neural reference, and rigorous-math skill were applied. The two primary external references explicitly cited by the notes were checked only for the cited distribution-product and submersion statements.

**1. Scope of the original language and the negative algebra result.** The book permits coordinate products, derivative atoms, normalized averages, deterministic scalar parameters and scalar feedback, normalized gradient contractions, and finite flow jets. Thus the supplied examples test operations the requested extension would actually retain. The examples use fixed Gaussian root laws and fixed program descriptions before taking width limits. Their order-one readout is explicitly within the book's finite-program specialization, rather than the separate small-readout initialization.

For the step function \(H\), ordinary multiplication gives \(H^2=H\). In a commutative associative algebra with a derivation \(D\), differentiating \(H^2=H\) and \(H^3=H\) gives

\[
2H\,DH=DH,\qquad 3H\,DH=DH.
\]

The two equations force \(DH=0\), contradicting the required \(DH=\delta_0\). This contradiction uses exactly the preserved ordinary identities, associativity and Leibniz rule; it does not assume that every possible generalized-function theory is impossible. A final linear Gaussian pairing cannot remove it because the pairing of \(\delta_0\) with a nondegenerate Gaussian density is positive. The cited [distribution-product discussion, Section 2](https://arxiv.org/html/1404.1778v1) gives this same obstruction. The proof in the supplied note is independently sufficient.

Both notes' jump formulas have the correct coefficients and signs. In particular,

\[
D^r\phi=\phi_{\mathrm{pw}}^{(r)}+
\sum_{b\in B}\sum_{j=0}^{r-1}
[\phi^{(r-1-j)}]_b\,\delta_b^{(j)}.
\]

The boundary note's finite traces through order \(p-1\), together with integrability of the branch derivative through order \(p\), justify its integrations by parts. The positive note assumes the stronger finite endpoint regularity it uses. Assigned values at single breakpoints do not affect these distribution identities. A jump of an ordinary function is not itself a Dirac mass.

**2. Kernel normalization, divergence and every finite derivative order.** With
\(f_{n,\varepsilon}=n^{-1}\sum_i a_iH_\varepsilon(w_i)\), independent standard Gaussian \(a_i,w_i\), and mobility \(n\) on each vector block, differentiation gives

\[
K_{n,\varepsilon}
=\frac1n\sum_i\bigl[a_i^2\eta_\varepsilon(w_i)^2+
H_\varepsilon(w_i)^2\bigr].
\]

There is no missing width factor. If \(\rho\) is the standard normal density, its expectation is

\[
\mathbb E K_{n,\varepsilon}
=\frac1\varepsilon\int\eta(u)^2\rho(\varepsilon u)\,du+
\mathbb EH_\varepsilon(G)^2
\sim\frac{\rho(0)}\varepsilon\int\eta(u)^2\,du.
\]

The identity holds at every width; the bounded second term cannot cancel the positive divergence. At fixed smoothing scale, iid averaging gives the width limit and every finite \(L^p\) convergence. For any joint choice \(\varepsilon_n\downarrow0\), the exact expectation still diverges. The latter calculation does not incorrectly apply the fixed-program theorem to a width-dependent activation. It rules out finite expectation and hence finite \(L^1\) limits for these smoothed kernels; it does not rule out every possible weaker probability limit of a badly non-uniformly-integrable triangular array.

For full squared loss \(\mathcal L=(f-y)^2\), the stated derivative
\(\dot{\mathcal L}=-4(f-y)^2K\) has the correct loss and mobility factors. At fixed \(\varepsilon\), convergence in higher moments justifies replacing \(f\) by zero in its expected width limit. The resulting value is \(-4y^2k_\varepsilon\), which tends to minus infinity for \(y\ne0\). The exact unsmoothed step network instead has zero classical hidden-weight derivative almost surely and readout contribution with expectation \(1/2\). These are different derivative objects, as the note explicitly states.

For every fixed \(r\ge1\), the truncated-power family

\[
\phi_r(x)=\chi(x)(x-a)_+^{r-1}/(r-1)!,\qquad
D^r\phi_r=\delta_a+g_r,
\]

has \(g_r\in C_c^\infty\): every term differentiating the cutoff is supported away from the kink. The cases \(r=1\), \(r=2\), and \(r\ge3\) have exactly the stated value-jump, Lipschitz, and \(C^{r-2}\) regularity. Expanding the mollified derivative square gives its leading term \(\rho(a)\varepsilon^{-1}\int\eta^2\). The density's local Lipschitz bound makes the leading-term error bounded, and the smooth remainder and cross term are bounded. The scalar observable averaging this square is admitted by the proposed unchanged product language. This establishes the obstruction at any prescribed derivative order, including when the activation itself is continuous and Lipschitz.

Weak differentiation of an entire ordinary polynomial-growth observable is nevertheless well defined by integration by parts against the Gaussian density. That operation does not justify separately multiplying its weak derivative factors. The distinction in Section 5 of the boundary note is correct.

**3. Classical counterexamples and the analytic-germ theorem.** The scalar-feedback example is decisive independently of the distribution-product obstruction. For \(s_n=n^{-1}\sum_i g_i\) and \(O_n(\theta)=\operatorname{ReLU}(s_n+\theta)\), the derivative at zero is almost surely \(\mathbf1_{\{s_n>0\}}\). Its Bernoulli law does not change with width. The lower bound
\(\mathbb E|O_n'(0)-c|^p\ge2^{-p}\) is correct, while \(O_n(0)\to0\) in every finite \(L^p\). All derivative moments are bounded, so an improved moment estimate cannot restore deterministic convergence. Broadcasting an earlier average and differentiating a scalar parameter are explicitly allowed by the book.

For the ReLU network at the deterministic datum \(x=0\), the difference between its right and left input derivatives is \(n^{-1}\sum_i a_i|w_i|\). Its conditional Gaussian variance is \(\tau^2n^{-2}\sum_iw_i^2>0\) almost surely. The derivative therefore fails at every finite width almost surely. This is compatible with the same prediction being identically zero as a function of the parameters at fixed datum zero. The note correctly separates deterministic-data derivatives from parameter derivatives.

The smooth fat-zero-set construction also works. On a gap \((a_j,b_j)\), derivatives of \(g\) are finite sums of reciprocal-distance powers times \(\exp[-(x-a_j)^{-2}-(b_j-x)^{-2}]\). These expressions and all their fixed derivatives tend to zero uniformly as the distance to the closed zero set tends to zero. To make the gluing argument explicit, let \(g_m\) denote the piecewise \(m\)th derivative, extended by zero on the closed set. For a point \(z\) of that set and a nearby gap point \(x\), choose the gap endpoint \(e\) between \(z\) and \(x\). Then

\[
|g_m(x)|\le |x-e|\sup_{u\in[e,x]}|g_{m+1}(u)|
\le |x-z|\sup_{u\in[e,x]}|g_{m+1}(u)|.
\]

The final supremum tends to zero. Thus \(g_m\) is differentiable at \(z\), with derivative zero, establishing the successive smooth extensions claimed in the note. Compact support then gives bounded derivatives and their Lipschitz bounds.

The event used for the two-hidden-layer discontinuity has probability \(p_K^n2^{-n}>0\). On that event all first features vanish, while all second activations equal the assigned value \(\phi(0)=1\). A perturbation into a complementary gap makes every second preactivation small and negative; its activation becomes zero. The readout changes by a nonzero Gaussian average almost surely. The probability decays with width, so this proves the stated failure of exact almost-sure finite-width compilation, without asserting failure of every high-probability replacement theorem.

The piecewise-analytic positive theorem has the right induction invariant: every feature has an analytic parameter germ, and a feature equal to zero has a locally identically zero germ. For nonzero input features, the next independent Gaussian row gives a nondegenerate scalar Gaussian preactivation, which avoids both the finite breakpoints and the countable noninterior zeros of analytic branches. For zero input features, the induction invariant makes the entire previous finite vector locally zero, so the next preactivation is locally constant. Applying even a discontinuous activation to that locally constant argument produces a constant germ. Finite intersections cover all neurons and samples, including correlated sample preactivations and zero data. Readout and squared loss are then locally analytic; the local smooth gradient field has its finite flow jets. No width-uniform time interval or arbitrary post-update smoothness follows, and neither is claimed.

The proposed weaker smooth-branch condition, that the noninterior zero set have measure zero, supports the same induction with smooth germs. Assigning finite auxiliary activation derivative values at a locally constant breakpoint node is valid for forward parameter differentiation because every positive-order derivative of its preactivation vanishes. It does not supply a derivative with respect to an independently varied intermediate node.

**4. Positive affine Gaussian theorem and parameter derivatives.** Let \(X\sim N(0,I_{d_G})\), \(Y=A(\theta)X+b(\theta)\), and \(\Gamma=AA^\top>0\). With \(R=A^\top\Gamma^{-1}\) and an orthonormal kernel frame \(N\), the change of variables \(x=R(y-b)+Nw\) has Jacobian \((\det\Gamma)^{-1/2}\). Thus the weighted density in equation (7) has the correct normalization, including the zero-dimensional kernel case.

All spatial and parameter derivatives of the smooth coefficient have locally uniform polynomial growth. On a compact parameter neighborhood, the covariance eigenvalues are bounded above and away from zero and the local frame has bounded derivatives of each needed order. Differentiated density integrands are consequently dominated by a polynomial times a Gaussian in \((y-b,w)\). Taking one additional derivative establishes continuity in each weighted Schwartz seminorm. A finite collection of local frame neighborhoods handles a compact set; no global kernel frame is needed.

It follows that

\[
F_r(\theta)=(-1)^{|r|}\int
\prod_j\phi_j(y_j)\,\partial_y^r q_\theta(y)\,dy
\]

is finite and smooth for all fixed derivative lists, even when only the activation values have the stated polynomial bound. Tensor products in separate coordinates and the surjective affine pullback supply its canonical meaning. At order zero, this is the ordinary expectation. The conditional-density formula, signs of delta derivatives, and nonlinear branch example in the note are correct.

The proof of the parameter chain rule is valid without a uniform pointwise bound on mollified activation derivatives. Separate mollification gives locally \(L^1\)-convergent activation values with a common polynomial envelope; their tensor products converge locally in \(L^1\). Transferring derivatives onto the smooth weighted densities controls every term and its tails. The same argument applies to coefficients containing \(\partial_\theta Y_j\), which are smooth and polynomially bounded. Iteration proves every finite parameter order and independence of the mollifier choices and relative rates.

For singular ambient sources \(Z=\mu+BX\), the actual criterion is indeed \(\operatorname{rank}(CB)=k\) for \(Y=CZ+c\). Rank of the formal matrix \(C\) alone is insufficient. Retaining formal off-support expressions before source differentiation is consistent with the book. The finite population-graph corollary follows by ordinary finite induction only when its stated open-neighborhood and locally uniform hypotheses are checked at every node. It does not establish these hypotheses for arbitrary MFP reuse graphs.

**5. Sharper affine arrangement and nonlinear arguments.** Proposition 2's affine certificate is sufficient. Each inconsistent finite breakpoint system has a positive minimum residual because its attainable residual vectors form a closed affine subspace. Finiteness supplies a common separation radius. After the near/far cutoff expansion, every nonzero near-factor collection therefore corresponds to a consistent breakpoint system and has independent rows by hypothesis. Its singular factors have a surjective joint affine map; all far factors are smooth with polynomially bounded derivatives. Theorem 1 applies term by term. Common refinements identify different cutoff constructions, so the resulting distribution is canonical. This accommodates disjoint parallel singular hypersurfaces while excluding coincident delta factors. The additional uniform separation and singular-value conditions stated for parameter derivatives are necessary qualifications to this proof and are retained in the conclusion.

For the nonlinear extension, polynomial growth of the forward diffeomorphism implies a polynomial lower bound on the size of its inverse image. The Gaussian composed with the inverse therefore decays faster than every polynomial in the transformed coordinates. Polynomial growth of all inverse and coefficient derivatives then gives the claimed Schwartz bounds, including parameter derivatives; integrating out the remaining coordinates preserves those bounds. The absolute Jacobian is smooth locally because its nonzero determinant has constant sign there. The same integration-by-parts proof establishes the parameter rules. The example \((x_1,x_2)\mapsto(x_1+\tanh x_2,x_2)\) satisfies these hypotheses.

The cited [Dyatlov notes, Theorem 10.2 and Remark 10.9](https://math.mit.edu/~dyatlov/18.155/155-notes.pdf), concern pullback under a smooth submersion through projection/diffeomorphism charts. The candidate's Gaussian tail conclusions use its additional explicit global growth hypotheses, rather than importing them from that local theorem. This distinction is correct.

The rank-loss example \(\mathbb E[\delta(Y_1)\delta(Y_2)]=(2\pi\sqrt{1-\varrho^2})^{-1}\), and the \(X^2\) example with divergence of order \(\varepsilon^{-1/2}\), have the correct normalizations and demonstrate different failures. Marginal atomlessness is insufficient. The iid testwise distributional limit in equation (16) also checks: each tested derivative is an iid average of random variables with every finite moment; variance convergence and interpolation give every finite \(L^p\) limit. This is convergence after testing in a deterministic parameter, not convergence of pointwise delta values or their products.

**6. Probability-source audit and remaining claim boundary.** TP III Theorem 2.10 concerns fixed parameterless polynomially bounded measurable coordinate maps and Gaussian initialization; it gives almost-sure empirical-test convergence. Its nonsmooth source responses are defined through Gaussian cross-moments and a covariance pseudoinverse in Remark 2.12. This is an evaluation convention, not an assertion that nonsmooth branch substitutions are actual finite-network derivatives.

With scalar feedback, Theorem E.11 requires parameter control of the unwound coordinate functions and rank stability. Theorem E.15 trades rank stability for pseudo-Lipschitz hypotheses and correspondingly restricted tests. The scalar-feedback gate at limiting scalar zero does not meet those conditions. Appendix A distinguishes bounded-test mean convergence and the linearly bounded-program/quadratically bounded-test case from Conjecture A.4's general polynomial-growth mean-convergence claim. The classical note accurately identifies these qualifications; Theorem 2.10 alone does not prove all-finite-\(L^p\) convergence of arbitrary compiled derivative products.

The book's raw-entry moment proof specifically uses the ordinary fundamental theorem of calculus along entire raw-entry segments. A branchwise derivative ignores jumps along those segments, so bounded regular derivatives cannot justify the identical cancellation formula after the proposed replacement. This identifies a gap in that attempted proof extension, not a demonstrated failure of all moments for every restricted neural initialization subclass. The classical note correctly leaves the latter question unresolved by its argument.

No additional counterexample or numerical experiment is needed to decide the unrestricted question: the algebra contradiction, normalized kernel expectation divergence, and bounded Bernoulli derivative already settle it. No repair of the positive theorem is required within its declared assumptions. Any new finite-width extension must instead specify its derivative object and convergence topology, certify all singular operations on their actual support, and prove reuse/scalar-feedback identification and the needed integrability for that chosen class. Those are missing from a full extension, and none of the three reviewed notes presents them as established.
