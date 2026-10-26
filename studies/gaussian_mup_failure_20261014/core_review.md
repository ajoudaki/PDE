# Independent internal review of the fixed-width trap and initial geometry

**Verdict:** the stated partial mathematical conclusions are proved. I found no substantive mathematical error in either frozen input. The construction proves the desired joint event with positive probability separately for every fixed width \(n\ge3\), for one fixed choice of inputs, labels, and activations. It does **not** prove a positive probability bound uniform in width and therefore does not resolve the conjecture in the assignment. This is internal checking, not a promotion review or an approval to promote.

## Scope and frozen inputs

The review used only the neutral assignment, the following two complete mathematical files, and the required mathematical skills listed below. I did not read a study README, other study notes, author history, other studies, prior reviews, repository scientific sources, or external literature. The calculations below were reconstructed directly from the frozen inputs. No numerical experiment or external optimization theorem was used.

SHA256 of the complete files read:

| File | SHA256 |
| --- | --- |
| studies/gaussian_mup_failure_20261014/fixed_width_traps.md | 336ada11c562e1aedb1dc0202f192de6a2df4937d7a4f94a1b4dc0d625c3c6d8 |
| studies/gaussian_mup_failure_20261014/initial_geometry.md | 3366d27547019b2b1802d6f4522fc9232d93f6c062b5d6e49374086f60427bcf |
| /etc/codex/skills/solve-math-rigorously/SKILL.md | 9be5cb903f8957c5da9e2acfb1302eba4ba45e3ef9d45e30b9740ad7dbc8cff7 |
| /home/amir/.codex/skills/explain-with-canonical-notation/SKILL.md | daac37e41dca5e618c5baf2a65689000e526930f059b822ebec61aafbfd1abfc |
| /home/amir/.codex/skills/explain-with-canonical-notation/references/neural-response-memory.md | c2d570aac8950b5766513d81dd2dada4a9babeba92bbb554f1042107207a52b1 |

The assignment requires one fixed setup and a number \(p>0\) such that, for every sufficiently large \(n\), the unconditioned canonical Gaussian law gives probability at least \(p\) to strict initial loss descent, positive limiting loss, and motion of both hidden feature layers. Infinite training time is taken at each finite width before considering width asymptotics.

## Model, mobility, and global flow

I retain the frozen files' notation. For inputs \(x_a\in\mathbb R^3\), \(a=1,2,3\), let

\[
h_a^{(1)}=\phi_1(Ax_a),\qquad
z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=\phi_2(z_a^{(2)}),\qquad
f_a=\frac1n w^\top h_a^{(2)}.
\]

Here \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), \(w\in\mathbb R^n\), \(H_\ell=[h_1^{(\ell)},h_2^{(\ell)},h_3^{(\ell)}]\in\mathbb R^{n\times3}\), and \(Z=WH_1\). Define the residual \(r=f-y\in\mathbb R^3\) and loss \(L=\|r\|^2/3\). Flattening parameters as \(\theta=(A,W,w)\), the stated flow is

\[
\dot\theta=-M\nabla L,\qquad
M=\operatorname{diag}(nI_{3n},I_{n^2},nI_n).
\]

Thus

\[
\dot L=-\nabla L^\top M\nabla L
          =-\|\dot\theta\|_{M^{-1}}^2.
\]

The factors in both candidates agree with these mobilities and this loss normalization. Integrating and applying Cauchy–Schwarz gives

\[
\|\theta(t)-\theta(0)\|_{M^{-1}}\le\sqrt{tL(0)}.
\]

At fixed \(n\), this bounds ordinary Euclidean displacement by \(\sqrt{ntL(0)}\). If a finite maximal existence time existed, the entire trajectory before it would lie in a compact ball. The smooth vector field is bounded and locally Lipschitz on that ball, which supplies a limit and local continuation at the purported endpoint. Hence every finite-width flow is global. Nonnegativity and monotonicity also give a limiting loss. This argument does not require coercivity of \(L\).

## The fixed-width bad minima and their attraction

The proposed fixed setup is

\[
x_a=e_a,\quad \phi_1=\tanh,\quad
\phi_2(z)=3+\cos z,\quad y=(1,1,5)^\top.
\]

Both activations are nonlinear. On \(|\operatorname{Im}z|<\pi/4\), \(|\cosh z|^2=\sinh^2(\operatorname{Re}z)+\cos^2(\operatorname{Im}z)>1/2\), so \(|\tanh'(z)|\le2\); also \(|\sin z|\le\cosh(\pi/4)\). Both activations are holomorphic on this common strip and have bounded first derivatives there. The three unit inputs are pairwise nonproportional.

For this paragraph and the local geometry calculation, write \(v=(2,2,4)^\top\) and \(r_*=(1,1,-1)^\top\), so \(y=v-r_*\), \(r_*^\top v=0\), and \(\|r_*\|^2=3\). Here \(r_*\) is the fixed minimum residual, distinguished from the evolving \(r=f-y\). For every real \(z\in\mathbb R^3\),

\[
r_*^\top\phi_2(z)
=(1+\cos z_1)+(1+\cos z_2)+(1-\cos z_3)\ge0.
\]

If all readouts are positive, this implies \(r_*^\top f\ge0\), and therefore

\[
L=1+\frac23r_*^\top f+\frac13\|f-v\|^2\ge1.
\]

At points with every row \(Z_i=(\pi,\pi,0)\) and average readout \(\bar w=n^{-1}\sum_iw_i=1\), the loss is exactly one. In a small neighborhood of such a point with positive readouts, equality requires each of the three nonnegative summands above to vanish for every row, and also \(f=v\). Consequently the equality set is exactly \(Z_i=(\pi,\pi,0)\), \(\bar w=1\) locally. Positivity of every readout is essential here and is supplied by the chosen neighborhood.

The rank-three hypothesis on \(H_1\) correctly makes \(Z\) independent local coordinates. Choose a three-row index set \(I\) for which \((H_1)_I\) is invertible. The map from \((A,Z,W_{:,I^c},w)\) to the original parameters is smooth, with

\[
W_{:,I}=(Z-W_{:,I^c}(H_1)_{I^c})(H_1)_I^{-1}.
\]

The pivot remains invertible on a smaller chart. Thus the indicated set of minima is a smooth local manifold of codimension \(3n+1\).

At a minimum, \(Df=v\,\delta\bar w\), while the second derivative in the \(Z\) directions has signs \((+,+,-)\). Pairing those signs with \(r_*=(+,+,-)\) gives

\[
D^2L[\delta\theta,\delta\theta]
=16(\delta\bar w)^2
 +\frac{2}{3n}\sum_iw_i\|\delta Z_i\|^2.
\]

Indeed \(2\|v\|^2/3=16\), and the mixed \(Z,w\) terms vanish because \(\phi_2'\) vanishes at the specified preactivations. The displayed form is positive in every normal direction; its kernel comprises precisely \(\delta Z=0,\delta\bar w=0\), together with the free coordinates. It therefore equals the tangent space of the minimum manifold. Since the gradient vanishes at the point, changing coordinates transforms this Hessian by congruence without an additional first-derivative term.

The supplied local attraction argument is sufficient; a named invariant-manifold theorem is not needed. In coordinates \((u,\xi)\) with the minimum manifold given by \(\xi=0\), restrict to a compactly contained chart where readouts stay positive and the pivot stays invertible. The positive normal Hessian has a strictly positive lower eigenvalue on this smaller chart. Taylor expansion gives

\[
c_1\|\xi\|^2\le E\le c_2\|\xi\|^2,\qquad
c_3\|\xi\|\le\|\nabla_\theta L\|\le c_4\|\xi\|,
\qquad E=L-1.
\]

For the gradient lower bound, the normal coordinate derivative equals an invertible positive matrix times \(\xi\), plus \(O(\|\xi\|^2)\); bounded derivatives of the chart and its inverse transfer this estimate to original parameters. Tangential derivatives are \(O(\|\xi\|^2)\). Because \(M\) is a fixed positive matrix at each finite \(n\), these estimates imply

\[
\dot E\le-c_5E,\qquad
\|\dot\theta\|\le c_6\sqrt E.
\]

Up to any potential first exit, the trajectory length is bounded by \(2c_6\sqrt{E(0)}/c_5\). Choose initial points in an inner neighborhood and make this bound less than their fixed positive margin to the outer chart boundary. A first exit is then impossible. The finite total length gives a limit in the chart, and \(E(t)\to0\) puts that limit on the minimum manifold. This yields an open attracting neighborhood in the full original parameter space. All constants may depend on \(n\); the proof makes no uniformity claim.

## Exact zero readout, Gaussian probability, and feature motion

The concrete \(A_*\) has its first three rows equal to \(\operatorname{arctanh}(1/2)e_a^\top\), with remaining rows zero. Hence the first three rows of \(H_{1,*}\) are \(I_3/2\). Every row of \(W_*\) is \((2\pi,2\pi,0,\ldots,0)\), giving \(Z_i=(\pi,\pi,0)\). Starting from \(w=0\), the hidden gradients remain zero because \(\phi_2'(Z)=0\), and

\[
\dot w_i=-\frac23v^\top(\bar wv-y)=16(1-\bar w).
\]

Therefore \(w_i(t)=1-e^{-16t}\). The exact trajectory approaches the positive-readout minimum above; its loss is \(1+8e^{-32t}\). At some finite time it enters the local attracting neighborhood. Continuity of the finite-time solution map produces an open neighborhood \(U_n\) of \((A_*,W_*)\) on the exact plane \(w=0\), all of whose trajectories converge to loss one. This step does not replace zero readout by a random or perturbed readout.

At any zero-readout initialization in this setup,

\[
\dot w(0)=c=\frac23H_2y,\qquad
\dot L(0)=-\frac4{9n}\|H_2y\|^2<0.
\]

The strict sign holds everywhere because \(2\le H_{2,ia}\le4\) and all three labels are positive. Every component of \(c\) is positive.

The frozen proof correctly distinguishes parameter movement from feature movement. At time zero \(\dot A=\dot W=0\); differentiating their equations yields

\[
\begin{aligned}
\ddot W(0)&=\frac{2}{3n}\sum_a y_a
   (c\odot\phi_2'(z_a^{(2)}))h_a^{(1)\top},\\
\ddot A(0)&=\frac23\sum_a y_a
 \left[\phi_1'(Ax_a)\odot W^\top(c\odot\phi_2'(z_a^{(2)}))\right]x_a^\top.
\end{aligned}
\]

Perturb only \(W_{11}\) by \(2\varepsilon\). At the unchanged \(A_*\), only \(Z_{11}\) changes, to \(\pi+\varepsilon\). For small nonzero \(\varepsilon\), the only nonzero entry of \(\phi_2'(Z)\) is \(d=\sin\varepsilon\) at \((1,1)\). Both parameter accelerations are nonzero. The actual feature accelerations are

\[
\ddot H_{1,j1}(0)
=\frac23c_1d\,\phi_1'(A_{j1})^2W_{1j}
\]

and

\[
\ddot H_{2,11}(0)
=\frac23c_1d^2
\left[\frac{\|h_1^{(1)}\|^2}{n}
 +\sum_jW_{1j}^2\phi_1'(A_{j1})^2\right]>0.
\]

The second formula follows from \(\ddot Z=\ddot WH_1+W\ddot H_1\) and \(\ddot H_2=\phi_2'(Z)\odot\ddot Z\); the omitted velocity-product terms vanish at time zero. The first displayed column is nonzero because \(\phi_1'>0\), \(c_1>0\), \(d\ne0\), and row one of \(W\) is nonzero. Thus both feature matrices are nonconstant.

The perturbation can be chosen inside \(U_n\), and continuity gives a nonempty open subset \(V_n\subset U_n\) on which all four accelerations remain nonzero. For each fixed \(n\), the independent Gaussian entries of \(A\) and \(W\), with variances \(1\) and \(1/n\), have a strictly positive joint density on their entire finite-dimensional space. Consequently \(\mathbb P((A,W)\in V_n)>0\). This is an event under the unconditioned canonical law; no conditioning or altered law was introduced. Its probability can depend on \(n\).

## Initial positive definiteness, rank, and realizability

For clarity, the recursive matrices used in the initial-geometry input are the **uncentered second moments**

\[
Q^{(1)}_{ab}=\mathbb E[\phi_1(g^\top x_a)\phi_1(g^\top x_b)],
\quad g\sim N(0,I_3),
\qquad
Q^{(2)}_{ab}=\mathbb E[\phi_2(Z_a)\phi_2(Z_b)],
\quad Z\sim N(0,Q^{(1)}).
\]

Here the three inputs are pairwise nonproportional unit vectors, \(\phi_1\) is real analytic and nonaffine, and \(\phi_2\) is real analytic and nonconstant. Bounded real first derivatives imply at most linear growth, so the expectations are finite. For every integer \(k\ge2\), the tensors \(x_a^{\otimes k}\) are linearly independent: the homogeneous polynomial

\[
p_a(x)=(u_b^\top x)(u_c^\top x)(x_a^\top x)^{k-2}
\]

with \(u_b\perp x_b\), \(u_b^\top x_a\ne0\), and the analogous choice for \(c\), isolates coefficient \(a\) in any tensor relation. All choices exist by nonproportionality, and \(p_a(x_a)\ne0\).

If \(c^\top Q^{(1)}c=0\), full Gaussian support and continuity imply \(\sum_a c_a\phi_1(g^\top x_a)=0\) for every \(g\). A real-analytic nonaffine \(\phi_1\) has a nonzero Taylor coefficient at zero of some degree \(k\ge2\): otherwise it agrees locally with an affine function and hence globally on the connected real line. Equating that homogeneous Taylor term gives \(\sum_a c_ax_a^{\otimes k}=0\), so \(c=0\). This proves \(Q^{(1)}\succ0\), including when the inputs themselves span only a plane.

The Gaussian vector with covariance \(Q^{(1)}\succ0\) has full support. A null quadratic form for \(Q^{(2)}\) would therefore give \(\sum_a c_a\phi_2(z_a)=0\) for every \(z\in\mathbb R^3\). Differentiating each coordinate and using nonconstancy of \(\phi_2\) forces all coefficients to vanish. Thus \(Q^{(2)}\succ0\).

Positive definiteness of \(Q^{(1)}\) means the possible first-layer feature rows span \(\mathbb R^3\). Hence the determinant of three such rows is a nonzero real-analytic function of nine Gaussian coordinates. Its zero set has Lebesgue measure zero. The input supplies a valid induction proof of this last fact: choose a nonzero analytic coefficient in a local expansion in one coordinate, apply the induction hypothesis to its exceptional zero set, and apply Fubini to the remaining one-dimensional analytic slices. Analytic continuation excludes an identically zero open chart; a countable cover finishes the argument. It follows that \(H_1\) has rank three almost surely for every \(n\ge3\).

Conditional on such an \(H_1\), independence of \(W\) makes the rows of \(WH_1\) independent Gaussians with positive covariance \(H_1^\top H_1/n\). The coordinatewise \(\phi_2\) feature vectors span \(\mathbb R^3\) by the preceding coordinate-differentiation argument. Applying the analytic determinant argument under this conditional full-support law gives rank-three \(H_2\) almost surely. Thus arbitrary fixed labels are realizable with these initial hidden weights via

\[
w=nH_2(H_2^\top H_2)^{-1}y,
\]

and the actual initialization \(w=0\) has strict initial descent almost surely when \(y\ne0\). Existence of this fitting readout makes no claim about the readout reached by joint training.

For the particular trap construction, independence and oddness give \(Q^{(1)}=qI_3\), \(q=\mathbb E\tanh^2G>0\). Therefore

\[
Q^{(2)}=\operatorname{Var}(\cos Z_1)I_3
 +(3+\mathbb E\cos Z_1)^2\mathbf1\mathbf1^\top\succ0,
\qquad Z_1\sim N(0,q).
\]

The variance is strictly positive. The construction's separate explicit realization is also correct: feature rows \((4,2,2),(2,4,2),(2,2,4)\), with readouts \(n(-3/8,-3/8,13/8)\), give exactly \((1,1,5)\).

## Conditional fitting and the unresolved quantifier

For the output Jacobian \(J\in\mathbb R^{3\times(n^2+4n)}\), define \(K=JMJ^\top\). The exact identities are

\[
\dot r=-\frac23Kr,\qquad
\dot L=-\frac49r^\top Kr,\qquad
K\succeq\frac1nH_2^\top H_2.
\]

The last term is precisely the readout contribution because \(J_w=H_2^\top/n\) and its mobility is \(nI_n\). Thus, setting \(\lambda(t)=\lambda_{\min}(H_2(t)^\top H_2(t)/n)\ge0\),

\[
L(t)\le L(0)\exp\left(-\frac43\int_0^t\lambda(s)\,ds\right).
\]

The claimed sufficient condition for exact fitting follows. Initial rank or initial positive definiteness supplies no divergence of this integral, so there is no contradiction with the attracting rank-one limiting features in the trap construction.

The fixed-width conclusion has the quantifiers

\[
\text{one fixed setup},\qquad
\forall n\ge3\quad\exists p_n>0:
\quad\mathbb P\bigl(L'(0)<0,\ L(\infty)=1,
\ H_1,H_2\text{ nonconstant}\bigr)\ge p_n.
\]

The conjecture requires one \(p>0\) valid for every sufficiently large \(n\). Neither positive Gaussian density nor the local attraction estimates provide that bound. Conversely, convergence \(L_n(\infty)\to0\) in probability would only control fixed positive loss thresholds, not the probability of strictly positive limiting loss. The distinction in the second input is correct. Neither file interchanges infinite time and infinite width.

## Non-substantive presentation corrections

The first use of \(Q^{(1)}\) and \(Q^{(2)}\) in the initial-geometry input should explicitly define them as the uncentered second moments written above; “covariance” alone can suggest subtraction of feature means. Also, many inline mathematical expressions in that file are enclosed in ordinary parentheses rather than Markdown math delimiters and will not render as intended. These are self-containment and formatting issues, not gaps in the reviewed mathematical conclusions. No candidate file was edited during this review.

## Addendum: revised initial-geometry presentation

I read the complete revised initial_geometry.md and verified its SHA256 as **f7d7f0d10c6d33c2058f4560d15014a10b0f2e3687b1bccffe1bc8f1163e74f2**. The new definitions of \(Q^{(1)}\) and \(Q^{(2)}\) are precisely the uncentered moments reviewed above. The added finite-network definitions, independent Gaussian laws with variances \(1\) and \(1/n\), exact zero readout, loss normalization \(1/3\), and block mobilities \(n,1,n\) all match the already-reviewed model. The added observation \(Q^{(0)}_{ab}=x_a^\top x_b\) correctly identifies the first Gaussian preactivation covariance.

The mathematical arguments and probability limitations remain intact. The inline math delimiters are corrected, and both presentation issues identified above are resolved. The verdict is unchanged: the stated partial results are proved, with the width-uniform probability conjecture still unresolved. The fixed_width_traps.md hash was rechecked and remains **336ada11c562e1aedb1dc0202f192de6a2df4937d7a4f94a1b4dc0d625c3c6d8**. This addendum did not broaden the review scope.
