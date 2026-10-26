# Independent audit: explicit clock and rounded initialized coefficients

Date: 2026-10-16. Source-supplier verdict: **PASS**. Expanded full-chain verdict: **PASS for the frozen `STABLE_RESULT.md` theorem under its stated numerical-input and exact-real-runtime conventions**. The expanded review is recorded after the original supplier audit below. No substantive mathematical blocker was found. Neither verdict certifies infinitely many rounded runtime steps.

## Reviewed submission and independence

The substantive submission was read in full:

| Input | SHA-256 |
|---|---|
| `CLOCK_CONSTRUCTION.md` | `d2aa711e7d3d6ff15f24d65f2a1770e8a943b16279dd59011271a94651829e52` |
| `ROUNDING_CLOCK_JETS.md` | `b48f5bcd2c3d2118d7477a14356216f7701cbcad37e7d2bb589f3ea913a50def` |

The second hash is the revision containing the certified uniform-tube lemma and the explicit work/storage ledger. The earlier conditional version was encountered before that revision and is not the basis of this verdict.

The allowed paper inputs were used for the network, source-domain and restart interfaces and their relevant proofs, activation approximation, initialized-jet construction, source-node tolerances and operation model. Their hashes are:

| Input | SHA-256 |
|---|---|
| `paper/main.tex` | `a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6` |
| `paper/compact_foundations.tex` | `44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a` |
| `paper/compact_width.tex` | `e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe` |
| `paper/compact_initialization.tex` | `f50b3d6f45d7aebdb37cfe6486b0f55637be5c7fc27386e52094112ca76f091a` |
| `paper/compact_selected.tex` | `cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd` |
| `docs/notation.qmd` | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |

The underlying probabilistic finite-source theorem is an input to this audit; this is not a new audit of its entire stopped-cavity proof or of the paper's selection theorem. I read no other study artifact, study history, prior audit, or another reviewer's findings. The rigorous-mathematics and canonical-notation skills, including the neural-network reference, were applied. No numerical experiment is used as proof evidence.

## Exact claim supported

Fix the admissible paper parameters separately, let \(\ell=\log(en)\), and condition on the paper's finite-panel source event. The network has zero initial readout and the paper's loss and block mobilities. In mobility coordinates

\[
\theta=(W^{(1)}/\sqrt n,W^{(2)},\ldots,W^{(L)},w/\sqrt n),
\qquad \dot\theta=F(\theta),
\]

all complex derivatives and products are the holomorphic extensions, with algebraic transposes. For every declared forward feature vector or training backward response \(G(\theta(t))\), and every \(0<\varepsilon_s\le1\) with \(\log(1/\varepsilon_s)=O_{\rm fixed}(\ell)\), the construction computes its values at the original real source nodes with Euclidean error below \(\varepsilon_s\). It uses only the supplied initialization and fixed data, and real activation-value calls used to construct polynomial approximators. No later dense state or dense field evaluation is an input.

The demonstrated bounds are

\[
P=n^{o(1)},\qquad D=O_{\rm fixed}(\ell^2),\qquad
b_{\rm work}=O_{\rm fixed}(\ell^3),\qquad
\text{bit work}=n^{2+o(1)},
\]

where \(P\) is the clock Taylor degree, \(D\) the activation-polynomial degree, and \(b_{\rm work}\) the total bits per arithmetic word. These bounds exclude the actual nonprimitive activation evaluator's work and scratch, as the submission states. They also presume requested-precision access to the supplied numerical inputs and envelope certificates. Analytic regularity alone is not such an access or complexity guarantee.

## Clock geometry and arithmetic

Write \(r=r_{\rm cap}\), \(\nu=\lambda/4\), \(\lambda=\gamma/m\), and

\[
h(t)=\frac{\log(1+2\mathcal K r e^{\nu t})}{2\mathcal K},
\quad a_c=r/16,\quad
\alpha=\frac{\nu r}{16(1+2\mathcal K r)}.
\]

Here \(a_c\) is the clock offset; the activation strip width remains \(a\). The paper gives \(\lambda\le\mathcal K\), \(2\mathcal K r\le1\), and \(r^{-1}=O_{\rm fixed}(\sqrt\ell)\). In particular,
\(h(0)\ge r/2\), \(0<h'\le1/8\), and \(h\) is convex. For

\[
\psi(z)=a_c\left[\left(\frac{1+\kappa z}{1-\kappa z}\right)^\alpha-1\right],
\]

the Möbius image is in the right half-plane for \(|\kappa z|<1\); the principal power is therefore single-valued and holomorphic. The sector estimate

\[
|\operatorname{Im}\psi(z)|\le
\frac{h'(0)}4\bigl(\operatorname{Re}\psi(z)+a_c\bigr)
\]

and \(h(x)\ge h(0)+h'(0)x\) put the closed unit disk strictly inside the full flaring time domain. The larger-radius construction in equations (14)–(16) also checks: its image has a full time-neighborhood of radius \(r/8\) inside that domain. Thus neither the strip branch nor holomorphy near the closed disk is being inferred merely from real-time control.

The endpoint-gap identity (18) is exact. Its positive form avoids cancellation, and the stated lower bounds imply

\[
\log\frac1{1-\xi_T}
=O_{\rm fixed}(\sqrt\ell\log(e+\ell)).
\]

The bound for the slightly larger clock radius follows by the same calculation; the change from a ratio gap to \(R-1\) only improves the lower bound. The vector-valued Cauchy and geometric-tail estimates are valid in Euclidean norm.

The clock coefficient recurrence has nonnegative coefficients and recurrence weights with sum at most one. This proves both the short-path bound and stable scalar generation. In particular,

\[
\int_0^r|\psi'(se^{i\vartheta})|\,ds\le\psi(r)\le T+a_c.
\]

The bound does not involve the possibly very large supremum of \(|\psi'|\). Equations (32)–(38) of the clock note adequately account for perturbed weights, endpoint gaps, logarithm/exponential evaluation, and inverse-clock precision. The derivative-loss factors \(P\) and \(P^2\) require only \(O(\log(P+1))\) additional bits.

## Uniform complex tube and activation hypotheses

The revised tube lemma addresses the critical domain issue. In `compact_width.tex`, the proof of `cp:poly:source` explicitly uses the full domain of `cp:src-panel-working` with the capped radius. The resulting operator, training-carrier, residual and imaginary-preactivation bounds hold on that domain, not just the real axis or the covering disks.

The passive real-part estimate in the revision is also justified. The source normalization gives

\[
\dot z_{b,i}^{(j)}=-\frac2m\sum_a r_aR_{ba,i}^{(j)},
\qquad
|R_{ba,i}^{(j)}|\le S U_{\rm fin}\sqrt\ell.
\]

Cauchy–Schwarz and \(\int\|r\|_2/\sqrt m\le2Y/\lambda\) bound the real displacement by
\(4YSU_{\rm fin}\sqrt\ell/\lambda=(S^2U_{\rm fin}/4)\sqrt\ell\).
The initialization maximum quoted in the revision occurs explicitly in the width proof. Adding the certified vertical or negative-corner displacement therefore supplies \(Z_*=O_{\rm fixed}(\sqrt\ell)\) throughout the full domain. No missing factor of \(n\) occurs in this identity.

The restated forward/backward subtraction recurrences give coordinate preactivation change at most \(a/16\) and training-carrier change at most one in the chosen parameter ball. Consequently the tube stays inside \(|\operatorname{Im}z|<7a/16\), the original half-strip bounds apply, and the field has the stated pairwise Lipschitz constant. The estimates yield

\[
b_n^{-1}=O_{\rm fixed}(\sqrt{n\ell}),\qquad
L_n=O_{\rm fixed}(\sqrt\ell),\qquad
C_G=O_{\rm fixed}(\sqrt{n\ell}).
\]

Only the order, not the last explicit expression, is needed for the proof. Declared passive forward sources use the forward subtraction estimate; training backward sources use the carrier bound. The parameter and completed forward/backward intermediate bounds are polynomial in \(n\).

The paper's ellipse construction contains the required tube rectangle with room for polynomial-activation substitution. Taking scalar accuracy \(\exp[-O_{\rm fixed}(\ell^{3/2})]\), divided by the polynomial replacement constants, gives \(D=O_{\rm fixed}(\ell^2)\). Its value-and-first-derivative approximation suffices for the field and sources. The stronger value-call precision needed by the rounded coefficient circuit remains within \(O_{\rm fixed}(\ell^3)\) bits. No high original-activation derivative oracle is used.

## Forced-prefix continuation and arithmetic induction

Let \(\delta=1-\xi_T\), \(\rho=1-\delta/2\), and choose the degree of the stated order. Since \(1-q=\delta/(2\rho)\) for \(q=\xi_T/\rho\), the tail choice gives both \(P=n^{o(1)}\) and \(P\log(1/\rho)=O_{\rm fixed}(\ell)\).

For a completed prefix through degree \(k+1\), with \(0\le k<P\), define its defects exactly by (15) and use the forcing polynomial \(E_k(z)=\sum_{j=0}^ke_jz^j\). Before a tube exit, comparison with \(\theta(\psi(z))\) along a ray gives

\[
\|U-\theta\circ\psi\|
\le e^{L_nS_\psi}
\left(\varepsilon_0+\zeta_FS_\psi+P\varepsilon_r\right)
\le3\varepsilon_\theta/8.
\]

This is a strict improvement of the exit threshold. The polynomial field is locally Lipschitz on a bounded neighborhood, and \(\psi'\) and the forcing are bounded on each compact subdisk. Thus there is no finite terminal point along any compact ray.

The parameter-dependent Picard construction supplies a single holomorphic function on the disk. More explicitly, solve the displayed radial equation for \(V(s,z)\); locally uniform analytic dependence gives holomorphic \(V(1,z)\). Near zero it agrees with the unique local holomorphic ODE solution. The analytic identity
\(U'-\psi'F^p(U)-E_k=0\) therefore extends throughout the connected disk. This rules out independent raywise branches. Coefficient comparison is triangular and proves that the forced solution has exactly the supplied rounded prefix.

This lemma is used in the correct order in the arithmetic proof. At stage \(k\), the preceding defects produce a holomorphic \(U\) with the already computed coefficients. Completed polynomial-network intermediates evaluated on \(U\) are bounded, so Cauchy's formula bounds their coefficient prefixes by
\(R=n^C(P+1)\rho^{-P}\), with \(\log R=O_{\rm fixed}(\ell)\). This does not require the truncated parameter polynomial to remain in the tube.

Monomial Horner intermediates can be large. The explicit bound involving
\(C_p=3M_\phi(D+1)^2 3^D\) allows that growth. Subtracting Horner recurrences in the truncated-series one-norm gives the stated error majorant. After each completed activation stage, the exact output again has norm at most \(R\); sufficiently small primitive error keeps the computed output within one. Only \(O(L)\) stage amplification factors multiply. Consequently the logarithm of the full circuit condition factor is \(O_{\rm fixed}(D\ell)\), rather than a bound involving the expanded polynomial degree \(D^L\).

Combining this bound with \(P\varepsilon_r\le\varepsilon_\theta e^{-A}/8\) proves the next defect estimate. Both fractional and integer bits fit (25). This closes the induction; no unproved numerical stability premise is being reused as its conclusion.

## Output error, work and memory

The source error decomposition (26) is valid. The forced solution lies in the tube, so \(G^p(U)\) is bounded by \(B_G+1\) on \(|z|<\rho\). Its Taylor tail is bounded by (11). Euclidean coefficient errors of at most \(\varepsilon_s\delta/64\) sum to at most \(\varepsilon_s/64\) on the real clock interval. The inverse-node derivative estimate follows from the differentiated geometric series on \([0,\xi_T+\delta/4]\). Polynomial evaluation has only polynomial additional conditioning there. The stated budgets leave substantial room below \(\varepsilon_s\).

A degree-\(k\) recomputed network circuit uses
\(O(L(n^2+nd)B_0(k+1)^2+LnB_0D(k+1)^2)\) scalar arithmetic operations. Summing over \(k<P\) gives (27); source evaluation, dense initialized-image contractions and polynomial preparation account for its other leading terms. The stored dense parameter coefficients require \(N_\theta(P+1)\) words. Equation (28) safely includes them and the source/coefficient buffers. Hence the submission correctly relinquishes the local scheme's \(O(n^2)\) temporary-memory bound.

At fixed parameters, \(N_s=O(\ell^{3/2})\), \(D=O(\ell^2)\), and \(P=n^{o(1)}\). Multiplication of (27) by a polynomial in \(b_{\rm work}\) therefore gives \(n^{2+o(1)}\) bit work. Peak storage is likewise \(n^{2+o(1)}\) bits under (28), excluding separately charged evaluator scratch. An eventual bound below \(n^3\) follows, but there is no practical-width or float64 conclusion.

## Clarifications and limits

No substantive fix is required for the base-source supplier claim. The following small edits would make its standalone theorem harder to misread:

1. State \(0\le k<P\) in the forced-prefix lemma itself. That is the range used by the displayed \(P\varepsilon_r\) estimate and by the algorithm.
2. Say that \(P\) is the least positive degree satisfying (11), or give an explicit sufficient choice of order (12). Merely choosing an arbitrary larger degree satisfying the tail inequality does not establish (13).
3. In the bit ledger, explicitly say that elementary scalar functions and real-node construction are implemented to the guarded precision with polynomial bit cost. The clock note supplies logarithm/exponential algorithms; bounded-angle sine/cosine series and ordinary guarded division/square-root computation give the remaining polynomial overhead. Treating those calls as unit-cost black boxes would establish an arithmetic count, not by itself the bit count.

Initialized images require a separate interpretation from base-source values. If \(\widetilde g\) has base error \(\varepsilon_s\), exact multiplication by the initialized hidden matrix gives image error at most \(8\varepsilon_s\). A rounded matrix contraction needs its own small additive error budget, which the precision bound can accommodate. Such a rounded image generally does **not** equal \(W_0\widetilde g\) exactly. The current note does not certify that algebraic pairing, initialized training isometry, numerical rank/selection, selected metrics, or all-time runtime stability. Its references to an appropriately certified assembly must remain qualified. Preserving the count of supplied generators alone does not prove those downstream properties.

The supported result of this initial review is a stable initialization-only numerical supplier of the required base-source values, with the stated input-access and evaluator-cost conventions. The subsequently authorized full-chain review follows.

## Expanded full-chain review

The supervisor extended the isolated assignment to the following two frozen inputs. Both were read completely, together with the full sparse-selection, selected-model, fitting and finite-horizon comparison proofs in `paper/compact_selected.tex`. The source-supplier hashes and paper hashes above are unchanged.

| Additional input | SHA-256 |
|---|---|
| `STABLE_ASSEMBLY.md` | `b5d166df68ecbf54a11e3959796213694c93b593e0905f17638324aaeec789fd` |
| `STABLE_RESULT.md` | `36d70d22d9e00dbe09956bcf62cb106a22eb41b42cc0806abd5b094c2b0ee777` |

No other audit, study history or unassigned scientific artifact was read. This extension supersedes the initial audit's exclusion of assembly; its exclusion of an indefinitely rounded ODE integrator remains in force.

**Full-chain verdict: PASS.** The combined argument supports the stated initialization-only compiler, the original all-time \(Y/n\) comparison on the declared panel, the original cubic-logarithmic retained-coordinate bound, \(n^{2+o(1)}\) setup bit work and storage, \(O_{\rm fixed}(\ell^3)\) maximum setup precision, and \(O_{\rm fixed}(\ell)\) bits per compiled fixed coefficient. The qualifications about input/value-oracle costs and exact-real autonomous evolution are essential parts of this statement. The original probabilistic source/fitting and sufficient-width hypotheses remain inputs; this verdict adds no independent probability assertion.

### Source-node interface

The final theorem correctly uses the original real interpolation nodes, rather than retaining the \(P\) clock coefficients as generators. Its degree formula (6) is an explicit sufficient choice of the required order and therefore resolves clarification 2 above for the combined theorem. The geometric tail on \(|z|<\rho\) is at most \(\varepsilon_s/16\): \(1-q\ge\delta/2\) and \(q^{P+1}\le e^{-\delta(P+1)/2}\) give this directly.

The assembly note initially writes monomial-panel approximants with coefficient mass at most two, but expressly allows a representation with polynomial coefficient mass. The final theorem makes the required substitution: at the Chebyshev nodes, the interpolation operator has norm at most \(2K+1\), so node and quantization errors must be divided by \(K+1\). Its displayed \(\eta_0/[128(K+1)]\) base-node budget and corresponding initialized-image budget do this. The analytic tail and interpolated perturbation then fit strictly below \(\eta_0\). This is a valid interface; using the monomial mass two directly for node perturbations would not have been valid.

Images are formed by exact rational multiplication with the contracted rational initialized map. Thus the rational source spaces have exact pairing with that intermediate map. The map's error from the original dense initialization is paid separately in the source/image tolerance. No exact pairing with the original irrational matrix is assumed. Approximate initial features and the panel's first preactivations are added to the rational spans explicitly.

### Rational span and selector

Quantized generators have a common denominator of \(O_{\rm fixed}(\ell)\) bits and polynomial magnitudes. Rank is taken for their rational Gram, not for the unknown unrounded matrix. Fraction-free elimination and the minor bound prove the stated \(O(R[b+\log(nR+1)])\) bit allowance, including inverses of small Gram matrices. A very small nonzero singular value changes determinant magnitudes but does not defeat this integer-description bound.

The selector proof has sufficient strict slack. Its initial potentials are \(1/4\) and \(1/8\). The summed upper and lower update tests are bounded by \(5/8\) and below by \(3/4\), respectively, so some row has \(L-U\ge1/(8n)\). The lower-sum derivation uses

\[
\left(\sum a_j'b_j'\right)^2
\le\left(\sum (a_j')^2b_j'\right)\sum b_j'
\le\sum(a_j')^2-\sum a_j'b_j',
\]

where \(b_j'=a_j'/(1+a_j')\) and \(\sum b_j'\le1/4\). The inequality and signs are correct.

During the \(16r\) steps, the barrier width is at most \(28r\). The upper potential decrement is at least \(1/(420r)\) and the lower increment at least \(1/(784r)\); the shifted spectral gaps are at least ten and three. These estimates imply the quoted bounds on \(U,L\), the selected row norm, and the interval length

\[
1/U-1/L\ge1/(80000nr^2).
\]

The common dyadic mesh therefore supplies a valid rational weight with the claimed lower and upper bounds. Repeated row selection is harmless: weights accumulate on its support. The final barriers are \(12r,40r\), giving the stated spectral interval \([1,10/3]\) after division by \(12r\).

The substitutions in (14) remove the conceptual whitening exactly. The matrices accumulated during selection have a single denominator fixed by the input grid, \(n\), and the weight grid; it is not multiplied afresh at every step. Small inversions, potential differences and exact interval comparisons involve only a bounded number of determinants per operation. This justifies the rational bit bound and avoids a hidden denominator explosion.

### Exact intermediate geometry and final rounding

For \(H=A^\top A/n\), \(P=A_I\), \(G=P^\top DP\), equations (16) are correct. Multiplication gives \(P^\top MP=H\), and the whitened middle form has spectrum in \([3/10,1]\) on the source range and value one on its orthogonal complement. Since the constant belongs to the span, the mass identities hold. Every selected coordinate has weight at least \(1/(1200nr^2)\); hence

\[
\lambda_{\min}(M)\ge1/(4000nr^2),\qquad
\lambda_{\max}(M)\le10/3.
\]

This is a bound for the actual selected metric, independent of the condition number of the discarded source Gram. The rational mixer formula is the orthogonal compression of the contracted initialized map under these source isometries. It consequently has norm at most eight and reproduces paired forward and adjoint images.

Rounding a contraction of \(M\) with operator error at most \(\sigma\lambda_{\min}(M)/8\) gives
\((1-\sigma)M\preceq\widehat M\preceq M\) and \(D/4\preceq\widehat M\preceq D\). Thus the gate norm constant remains two. Contracting the mixers before rounding preserves their norm cap eight after the metric change. The adjoint identity (22) is exact; its perturbation bound accounts for both metric changes, rather than using an unchanged transpose.

The eigenvalue bounds convert polynomially small entrywise errors into the required operator and column errors. Final metric, mixer and table entries have polynomial magnitudes, and \(\log(1/\sigma)=O_{\rm fixed}(\ell)\). Their retained representations therefore need only \(O_{\rm fixed}(\ell)\) bits. Exact inverses of these rounded matrices are defined by solves in the mathematical runtime; no longer exact inverse table is silently retained.

### First-layer table, fitting and all-time transfer

The panel-table construction is a valid finite-panel autonomous model. Its proof-only increment satisfies

\[
Z_{C,:,i}^{(1)}(t)=Z_{C,:,i}^{(1)}(0)+U_C^{(1)}(t)v_i,
\qquad
\dot U_C^{(1)}=\frac2m\sum_a c_{C,a}\delta_{C,a}^{(1)}v_a^\top.
\]

The initial offsets need not arise from one common matrix. The learned increment nevertheless has exactly the first-layer velocity norm and kernel contribution in the paper's energy identity, including cross-sample input pairings. Since \(\|v_i\|=1\), its parameter norm controls the movement of every declared column. Initial column norm at most eight suffices for the forward and fitting inductions. Nothing here yields an unseen-input decoder, and the theorem does not claim one.

The changed metric adds precisely the last term in (25). The tolerances (23), together with \(\eta\le1,S\) and the small-label cap, make feature-pair and response-pair defects no larger than the original \(P_h\eta\) and \(SP_\delta\eta\) allowances. Equation (26) follows by inserting the paired rational source, bounding its input residual by \(2\eta_0\), using mixer norm eight, bounding its output residual by \(2\eta_0\), and adding the mixer perturbation. The reverse estimate uses (22). Both fit the original \(18\eta\) allowance.

The initial singular-value estimate (27) is a genuine perturbation argument. Source isometry followed by \(\widehat M\succeq(1-\sigma)M\) gives the lower singular bound for the restricted dense features; the forward recursion pays the selected-feature discrepancy. The resulting loss is at most \(\sqrt\lambda/16\). The original feature-movement bound is less than \(\sqrt\lambda/8\), leaving a strict margin above \(\sqrt\lambda/2\). The Gram stop, energy identity, residual decay, global existence and endpoint tails therefore survive without exact initialized training isometry.

The comparison reference is reset at the final compiled arrays, while its feature and response symbols continue to denote restricted original dense fields. Its first-layer action has a fixed column defect at most \(\eta/100\); the original forward coefficient \(F_1^z=1\) already has an \(\eta\) allowance for it. All hidden-parameter, deficit and raw-readout error variables start at zero. This avoids an unaccounted initial homogeneous error.

The source-energy bound survives because \(\widehat M\preceq M\). The corrected readout still obeys \(T_CQ_C=V_C\) exactly, so the cancellation in (28b) is unchanged. After the verified source/action substitutions, every input used by the paper's finite-horizon comparison proof is available with the original upper constants: gate norm two, initialized-map norm eight, positive training Gram, carrier bound, source-pair bounds, source-energy bound, and zero initial error variables. Equations (28c) and (29) therefore follow from that proof. The fitting tail adds the same endpoint allowance, establishing the stated all-time \(Y/n\) estimate under the original tolerance and width qualification.

### Final accounting and scope

The supplier uses \(N_s=J(K+1)\) nodes, and replacing the first-map input basis by the \(M=m+p\) table columns gives

\[
R=2m+M+1+2(2m+p)N_s.
\]

Thus \(R=O_{\rm fixed}(\ell^{3/2})\), independently of \(P\). Since \(R\ge M\), the two first-layer tables and their workspaces cost \(O(R^2)\), just as the selected mixers and metrics do. Substituting the stated \(J,K\) bounds yields the two terms of `STABLE_RESULT.md` equation (2), with an activation/depth constant. The selector's increase from nine to sixteen only changes that constant.

The assembly count includes dense image products, Gram formation/rank, row scans and small inversions, mixer formation, and initial tables. Its rational precision is \(O_{\rm fixed}(R\ell)=O_{\rm fixed}(\ell^{5/2})\), below the supplier's \(O_{\rm fixed}(\ell^3)\). Polynomial long-arithmetic overhead and the explicitly stated elementary-function/node preparation costs preserve total setup work and memory \(n^{2+o(1)}\). The input/value-oracle costs remain separate. The explicit final-result sentence on elementary polynomial-bit preparation also resolves clarification 3 above for the combined theorem.

No required substantive correction remains for this frozen integrated claim. For standalone precision, the source note should still explicitly state the prefix range \(0\le k<P\), and the assembly note would be clearer with the Chebyshev-node substitution written next to its opening monomial contract. These do not change the theorem or its proof when read as the frozen combined submission.

The conclusion concerns finite-bit compilation of fixed arrays followed by the stated real-coordinate autonomous ODE. It does not establish a fixed-precision integrator for all physical times, practical costs at moderate width, or a bit algorithm for unspecified noncomputable inputs or activations. Subject to those explicit conventions, the source, assembly and transfer interfaces close.

## Clarification-only revision check

The supervisor supplied the following later hashes for a narrow check of the identified clarifications. The updated passages and their immediate mathematical context were read; the full-chain verdict above remains **PASS**.

| Input | Reviewed SHA-256 |
|---|---|
| `CLOCK_CONSTRUCTION.md` (unchanged) | `d2aa711e7d3d6ff15f24d65f2a1770e8a943b16279dd59011271a94651829e52` |
| `ROUNDING_CLOCK_JETS.md` | `226b8483ca45966b977f6aa13ece5e299c7e2a112ccb7e226bc0670165cc059c` |
| `STABLE_ASSEMBLY.md` | `657bbb3c4319ab6792cd9dce9e400f9e332b53dfb63bbffe411dd4e890fc96cd` |
| `STABLE_RESULT.md` | `f2f0216ac861bb0068c27f13eeed7a3cad1eb0705bb21279b710cf7e1bce35ab` |

The rounded-prefix lemma now states \(0\le k<P\), and its degree selection now has the required upper-order control by choosing the least sufficient degree. The integrated theorem also retains its explicit sufficient degree formula. The elementary scalar preparation paragraph explicitly charges guarded finite-bit logarithm/exponential, trigonometric, division and square-root computations. These changes resolve the standalone precision clarifications without changing the proof mechanism.

The explicit node allocation is consistent. Put \(b=\eta_0/[128(K+1)]\). Source generation and dyadic rounding each consume at most \(b/4\), so their combined base error is at most \(b/2\). Applying the contracted initialized map of norm at most eight contributes at most \(4b\) to image error. Allocating another \(4b\) to the initialized-map perturbation gives total image error at most \(8b\). Multiplication by the interpolation norm \(2K+1\) gives less than \(\eta_0/8\); adding the analytic tail \(\eta_0/16\) remains strictly below \(\eta_0\). Polynomial generator bounds make the required map precision polynomially small. The rational pairing and source rank are unchanged.

The final theorem now explicitly adds both evaluator time and peak evaluator scratch to the stated compiler bounds. This makes the cost qualification more precise and does not strengthen the theorem beyond the audited computational contract. No substantive defect or new unresolved proof obligation was introduced by these revisions. The earlier standalone clarification requests are resolved for this reviewed version.

## Final integer-degree clarification

The final narrow revision was checked at these hashes:

| Input | Reviewed SHA-256 |
|---|---|
| `ROUNDING_CLOCK_JETS.md` | `b91bf9dcca8b6370a98e0325ec5398c514eb52484f03b012efc38490a9fe5f99` |
| `STABLE_RESULT.md` | `e77d00ff44c308feeb847e816379ec7359f0640dd92a89ce1e3207e93cfd8572` |
| `STABLE_ASSEMBLY.md` (unchanged) | `657bbb3c4319ab6792cd9dce9e400f9e332b53dfb63bbffe411dd4e890fc96cd` |
| `CLOCK_CONSTRUCTION.md` (unchanged) | `d2aa711e7d3d6ff15f24d65f2a1770e8a943b16279dd59011271a94651829e52` |

The source note now requires a sufficient degree of the proved order, and the integrated theorem rounds a rational upper enclosure of its conservative real degree expression. This correctly avoids exact equality tests or a computation of the exact least admissible degree. An enclosure of width below one increases the integer choice by at most the stated two, preserves the tail inequality, and leaves both \(P=n^{o(1)}\) and \(P\log(1/\rho)=O_{\rm fixed}(\ell)\) intact.

Obtaining that enclosure fits the precision allowance: the degree expression's sensitivity to \(\delta\) is bounded by a polynomial in \(\ell\) times \(\delta^{-2}\), while \(\log(1/\delta)=O_{\rm fixed}(\sqrt\ell\log(e+\ell))\). The extra accuracy therefore costs only \(O_{\rm fixed}(\ell)\) bits at the prescribed polynomial source tolerance, within the existing \(O_{\rm fixed}(\ell^3)\) budget. Its elementary preparation retains polynomial bit cost. **PASS remains unchanged**, with no outstanding substantive correction for these final scientific versions.
