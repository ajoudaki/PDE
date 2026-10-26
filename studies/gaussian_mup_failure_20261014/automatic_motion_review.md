# Independent review of automatic hidden-feature motion

Reviewed frozen input: `automatic_motion.md`.

SHA-256: `b5b07e5e9d6e4f4c47afdbab3b4904e6c352c8f9b4b3b5cd8118c9f35bbee38f`.

Scope: the assignment and this complete frozen file, together with the required mathematical-proof and canonical-notation skills and the linked neural-network conventions. No study history, other scientific file, book passage, previous review, numerical experiment, or Git history was used.

**Verdict: the three finite-width claims pass.** For each fixed pair of real-analytic nonaffine activations on \(\mathbb R\), each fixed admissible input triple, each fixed \(y\in\mathbb R^3\setminus\{0\}\), and each integer \(n\ge4\), the proof establishes almost-sure strict initial loss descent and nonzero initial second derivatives of both hidden feature matrices. The normalization factors, analytic nonvanishing argument, and treatment of rank-two input triples are correct. There is no substantive gap in these claims. The two cited scientific inputs can be proved directly from the frozen model, as below.

The probability quantifier is pointwise in the deterministic data and activations: this verdict does not assert one common null set for all possible target vectors or activations simultaneously.

## Model and exact derivative check

Preserving the note's notation, \(X=[x_1,x_2,x_3]\in\mathbb R^{3\times3}\), \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). The vectors \(x_a\) have unit norm and no two are equal up to sign. Entrywise activations define
\[
H_1=\phi_1(AX),\qquad H_2=\phi_2(WH_1),\qquad
f=H_2^\top w/n,\qquad r=f-y,\qquad L=\|r\|^2/3.
\]
The stated mobilities mean
\[
\dot A=-n\nabla_A L,\qquad
\dot W=-\nabla_W L,\qquad
\dot w=-n\nabla_w L,
\]
with \(w(0)=0\). The proof uses only real analyticity of the activations on all of \(\mathbb R\) and a jointly absolutely continuous initial law for \((A,W)\) of the stated nondegenerate Gaussian kind. No particular positive Gaussian variance enters the finite-width argument.

Let \(\eta=(\operatorname{vec}A,\operatorname{vec}W)\), let \(M_\eta=\operatorname{diag}(nI,I)\), and let \(J=D_\eta\operatorname{vec}H_2\). A fixed, consistent vectorization convention is sufficient. The differential of the loss gives
\[
\nabla_\eta L=\frac{2}{3n}J^\top\operatorname{vec}(wr^\top),
\qquad
\nabla_w L=\frac{2}{3n}H_2r.
\]
At initialization, \(r=-y\), hence \(\dot\eta=0\) and \(\dot w=2H_2y/3\). Differentiating the hidden-parameter flow, the terms differentiating \(J\) or \(r\) contain \(w=0\) and vanish. Thus, with all quantities in the next display evaluated at initialization,
\[
\ddot\eta
=\frac{4}{9n}M_\eta J^\top g,
\qquad
g=\operatorname{vec}((H_2y)y^\top).
\]
For \(F(A,W)=\|H_2y\|^2\), its differential is
\[
DF[\delta\eta]
=2(H_2y)^\top(DH_2[\delta\eta])y
=2g^\top J\delta\eta.
\]
Consequently
\[
\nabla_\eta F=2J^\top g,\qquad
\ddot\eta=\frac{2}{9n}M_\eta\nabla_\eta F,
\qquad
\ddot A=\frac29\nabla_A F.
\]
These confirm every factor of \(n\), \(2\), and \(3\) in the note.

## Affine independence and analytic nonvanishing

Nonaffinity and real analyticity imply \(\phi_1^{(k)}(0)\ne0\) for some integer \(k\ge2\). Otherwise its Taylor series would agree near zero with an affine function, and the real-analytic identity theorem on the connected real axis would extend this equality everywhere.

If \(c_0+\sum_{a=1}^3c_a\phi_1(u^\top x_a)=0\) for every \(u\in\mathbb R^3\), its \(k\)-th derivative at zero implies \(\sum_a c_ax_a^{\otimes k}=0\). Here is an explicit verification that these three tensors are independent, including when \(X\) has rank two. For a fixed \(a\), define, for each \(b\ne a\),
\[
\ell_b(u)=\bigl(x_a-(x_a^\top x_b)x_b\bigr)^\top u.
\]
Then \(\ell_b(x_b)=0\) and \(\ell_b(x_a)=1-(x_a^\top x_b)^2>0\). The homogeneous degree-\(k\) polynomial
\[
P_a(u)=\prod_{b\ne a}\ell_b(u)\,(x_a^\top u)^{k-2}
\]
satisfies \(P_a(x_b)=0\) for \(b\ne a\) and \(P_a(x_a)>0\). Pairing the tensor relation with the symmetric coefficient tensor of \(P_a\) therefore gives \(c_aP_a(x_a)=0\). Each \(c_a\) vanishes, and then \(c_0=0\). This proof uses pairwise noncollinearity only; it never assumes \(\operatorname{rank}X=3\).

The evaluation vectors
\[
(1,\phi_1(u^\top x_1),\phi_1(u^\top x_2),\phi_1(u^\top x_3))
\]
span \(\mathbb R^4\), since a proper span would have a nonzero annihilating linear functional, contradicting the independence just proved. Choosing four spanning rows, and adding arbitrary rows when \(n>4\), yields \(A_*\) with \([\boldsymbol1,H_1(A_*)]\) of rank four.

For any \(z\in\mathbb R^3\), this rank condition supplies a vector \(v\in\mathbb R^n\) satisfying \(v^\top\boldsymbol1=0\) and \(v^\top H_1(A_*)=z^\top\). Set the first row of \(W\) equal to \(v^\top\) and all other rows to zero. Writing \(Y=\sum_a y_a\), one obtains exactly
\[
F(A_*,W)=\left(\sum_a y_a\phi_2(z_a)\right)^2
 +(n-1)\phi_2(0)^2Y^2,
\qquad
F(0,W)=n\phi_2(0)^2Y^2.
\]
For the second equality, \(H_1(0)=\phi_1(0)\boldsymbol1\boldsymbol1_3^\top\), so the zero row sum of \(W\) makes \(WH_1(0)=0\). Since some \(y_a\ne0\), varying only \(z_a\) shows that \(s(z)=\sum_a y_a\phi_2(z_a)\) is nonconstant. Its square is also nonconstant: if \(s^2\) were constant, continuity and connectedness of \(\mathbb R^3\) would force \(s\) to take only one of the at most two possible values. At \(z=0\), \(s(z)^2=\phi_2(0)^2Y^2\); hence some choice of \(z\) makes the two displayed values of \(F\) differ.

For this fixed \(W\), differing values at \(A=0\) and \(A=A_*\) imply that \(\nabla_A F\) is nonzero somewhere. All network entries and \(F\) are real analytic in the finite-dimensional parameters, by composition and finite sums and products. Thus \(\|\nabla_A F\|_F^2\) is a nonzero real-analytic function on connected Euclidean space.

The analytic zero-set property applies in exactly this setting. For completeness, on any product box, expand a nontrivial real-analytic function in the first coordinate around an interior point. Some coefficient is a nonzero real-analytic function of the remaining coordinates; otherwise all slices would vanish and the function would vanish on the box, hence on the connected domain. By induction, that coefficient's zero set has measure zero. Off that set the one-dimensional slices are nontrivial analytic functions, so their zero sets are discrete. Fubini and a countable box cover show that the original zero set has measure zero. The initial Gaussian density therefore gives
\[
\nabla_A F(A(0),W(0))\ne0\quad\text{almost surely}.
\]
Only nonconstancy of \(\phi_2\), rather than its stronger assumed nonaffinity, is needed here.

## Nonzero feature accelerations and strict descent

Every row of \(\nabla_A F\) is a linear combination of \(x_1,x_2,x_3\), because the dependence on the corresponding row of \(A\) is through its three inner products with those inputs. Therefore every row of \(\ddot A\) lies in their span.

Since \(\phi_1\) is nonconstant and real analytic, \(\phi_1'\) is a nonzero analytic function with discrete zeros. Each initial preactivation \(A_j^\top x_a\) has a continuous nondegenerate Gaussian law. A finite union of null events consequently gives \(\phi_1'(A_j^\top x_a)\ne0\) for every pair \((j,a)\), almost surely. Because \(\dot A(0)=0\),
\[
(\ddot H_1(0))_{ja}
=\phi_1'(A_j(0)^\top x_a)\,\ddot A_j(0)^\top x_a.
\]
If this matrix vanished, every row of \(\ddot A\) would lie in the input span and be orthogonal to that same span. All its rows would be zero, contradicting \(\ddot A=2\nabla_A F/9\ne0\). Rank-two triples cause no exception.

For the second layer, \(\dot\eta(0)=0\) eliminates the second derivative term quadratic in \(\dot\eta\), giving
\[
\operatorname{vec}\ddot H_2(0)=\frac{4}{9n}JM_\eta J^\top g,
\qquad
g^\top\operatorname{vec}\ddot H_2(0)
=\frac{4}{9n}\|M_\eta^{1/2}J^\top g\|^2>0.
\]
Strict positivity follows from positive definiteness of \(M_\eta\) and the nonzero \(A\)-block of \(2J^\top g=\nabla_\eta F\). Thus \(\ddot H_2(0)\ne0\).

Strict initial descent also follows from the same argument, without any rank citation. If \(H_2y=0\), then \(g=0\) and \(\nabla_A F=0\). Hence the almost-sure nonvanishing already proved implies \(F>0\), and
\[
\dot L(0)=-n\|\nabla_w L(0)\|^2
=-\frac{4}{9n}\|H_2y\|^2<0.
\]
The hidden gradients vanish at initialization, so they contribute nothing to this energy identity. Nonzero second derivative implies that each hidden feature trajectory is nonconstant on its interval of existence.

## Independent checks of the cited inputs

The rank claim \(\operatorname{rank}H_2=3\) almost surely for \(n\ge3\) is also valid under the same assumptions. The affine-independence argument implies linear independence of the three first-layer feature functions, so three evaluation rows can give a nonsingular \(3\times3\) first-layer minor. Its determinant is a nonzero analytic function of \(A\). Absolute continuity of the Gaussian law gives \(\operatorname{rank}H_1=3\) almost surely for \(n\ge3\). Conditional on such an \(H_1\), the map \(W\mapsto WH_1\) is surjective onto \(\mathbb R^{n\times3}\); the stated independent nondegenerate Gaussian law for \(W\) therefore induces an absolutely continuous full-support Gaussian law for \(Z=WH_1\).

The vectors \((\phi_2(z_1),\phi_2(z_2),\phi_2(z_3))\), for \(z\in\mathbb R^3\), span \(\mathbb R^3\): a nonzero annihilating vector would, by varying a coordinate with nonzero coefficient, force \(\phi_2\) to be constant. Three such vectors yield a nonsingular second-layer minor. Its determinant is analytic and not identically zero as a function of the corresponding rows of \(Z\), so it vanishes with probability zero. Conditioning and integrating proves the asserted rank claim. This independently supplies the citation's needed conclusion.

Global forward existence and the loss limit also follow directly. With \(\theta=(\operatorname{vec}A,\operatorname{vec}W,w)\) and \(M=\operatorname{diag}(nI,I,nI)\), the analytic vector field is locally Lipschitz, and along its maximal solution,
\[
-\dot L=\dot\theta^\top M^{-1}\dot\theta
\ge\frac1n\|\dot\theta\|^2.
\]
Thus \(\int_0^T\|\dot\theta\|^2\,dt\le nL(0)\) before any finite endpoint. Cauchy–Schwarz gives
\[
\|\theta(t)-\theta(s)\|
\le\sqrt{nL(0)(t-s)}\qquad(0\le s<t).
\]
A putative finite maximal endpoint therefore has a finite limiting parameter vector. Local existence there extends the solution, a contradiction. The global loss is nonnegative and nonincreasing, so it has a finite limit. No growth bound on the analytic activations is needed for this argument.

## Presentation and scope qualifications

The frozen note refers to the “conjecture's analytic assumptions,” “specified independent Gaussians,” and the user's “entire joint failure event” without spelling out those definitions. The proof itself makes the needed activation domain and positive-density assumption recoverable, and its mathematical conclusions hold under the setup above. For a standalone statement, explicitly writing \(y\in\mathbb R^3\setminus\{0\}\), real analyticity on \(\mathbb R\), the nondegenerate initialization, and the gradient-flow equations would remove avoidable ambiguity.

The equality with the probability of positive limiting loss is valid if the omitted joint event consists of positive limiting loss together with strict initial descent and nonconstant trajectories of both hidden feature matrices, or any subset of those almost-sure extra conditions. Its literal equality to an otherwise unspecified “entire” event cannot be checked from the frozen input. This is a scope/definition qualification, not a defect in the finite-width motion proof.

The shortest improvement is to derive strict descent directly from \(\nabla_A F\ne0\), as above, and omit the unnecessary rank citation from that step. The finite-width argument establishes no lower bound uniform in width on the probability of positive limiting loss, and the note correctly keeps that question separate.

## Recheck of the revised complete note

Rechecked SHA-256: `f4b849b3a379526e5f3ffaa583d4e4e7411d05b355ed510ffe44b2c70a436e03`.

**Recheck verdict: PASS.** I read the complete revised `automatic_motion.md` within the same isolated scope. The now explicit input, activation, Gaussian, parameter-shape, and gradient-flow contract satisfies every hypothesis used above. Holomorphy on a strip containing the real axis supplies the required real analyticity; the stated independent Gaussian variances are positive at every fixed width. The affine-independence argument, analytic nonvanishing construction, all acceleration factors, and rank-two input treatment remain correct.

The revised direct deduction \(\nabla_A F\ne0\Rightarrow F>0\) proves strict descent without a rank citation. The new global-existence paragraph is valid: its energy identity gives \(\int_s^t\|\dot\theta\|^2\le nL(0)\), hence \(\|\theta(t)-\theta(s)\|\le\sqrt{nL(0)(t-s)}\). This makes the trajectory Cauchy at a putative finite maximal endpoint, and the locally Lipschitz vector field then extends it. Monotonicity and nonnegativity give the loss limit.

The revised joint event is fully specified. Its strict-descent and two nonconstant-trajectory conditions hold on one probability-one event for each fixed input, target, activation pair, and width \(n\ge4\); intersecting that event with \(\{L(\infty)>0\}\) leaves its probability unchanged. The displayed probability equality is therefore proved. The earlier standalone-definition and unspecified-event qualifications are resolved for this revised hash; no substantive or remaining presentation correction is required for the stated finite-width result. The pointwise probability quantifiers and the absence of a large-width probability lower bound remain as stated above.
