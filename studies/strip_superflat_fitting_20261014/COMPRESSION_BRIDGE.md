# Applicability of maintained Taylor compression to arbitrary-label fitting

The proposed arbitrary-label fitting result does **not**, by itself, place arbitrary labels inside the current maintained Taylor-compression theorem. The activation, normalization, initialization and dense optimizer contracts match. The remaining obstruction is substantive: the maintained proof uses small labels in its analytic-source and cavity estimates and, independently, in the selected model's fitting and comparison arguments. Replacing only the dense fitting lemma leaves those dependencies unresolved.

This is a scoped applicability audit, conditional on the fitting statement supplied in the assignment. It does not verify that statement or establish a new compression theorem. Scientific inputs were the assignment and the maintained `docs/08b-trajectory-compression.qmd`, `docs/notation.qmd`, and `docs/index.qmd`; no other study or archive was read. The complete relevant setup, dense-fitting proof, source proof, selected-runtime proof, initialized-jet compiler, Taylor construction, dense-variability proof and headline assembly were inspected. The separate polynomial-width and efficient-initialization extensions are not asserted beyond their existing hypotheses.

## The model and the exact hypothesis boundary

Let $v_a\in\mathbb R^d$, $a=1,2,3$, be fixed unit inputs, declared before initialization, and let $y\in\mathbb R^3$ be fixed. For two hidden layers of width $n$, the dense network is

\[
\begin{aligned}
z_a^{(1)}&=W^{(1)}v_a,& h_a^{(1)}&=\phi^{(1)}(z_a^{(1)}),\\
z_a^{(2)}&=W^{(2)}h_a^{(1)},&h_a^{(2)}&=\phi^{(2)}(z_a^{(2)}),\\
f_{n,a}&=W^{(3)\top}h_a^{(2)}/n,&
r_a&=f_{n,a}-y_a,& \mathcal L_n&=\|r\|_2^2/3.
\end{aligned}
\]

Here $W^{(1)}\in\mathbb R^{n\times d}$, $W^{(2)}\in\mathbb R^{n\times n}$, and $W^{(3)}\in\mathbb R^n$. Independent initialization has first entries $N(0,1)$, second entries $N(0,1/n)$, and $W^{(3)}(0)=0$. The block mobilities are $(n,1,n)$. The book's input is exactly $x_a=\sqrt d\,v_a$; this change of notation neither whitens the inputs nor changes the optimizer.

Define the population feature matrices by

\[
Q^{(0)}_{ab}=v_a^\top v_b,\qquad
Q^{(j)}_{ab}=\mathbb E[\phi^{(j)}(Z_a)\phi^{(j)}(Z_b)],
\quad Z\sim N(0,Q^{(j-1)}),
\]

and put $\gamma=\lambda_{\min}(Q^{(2)})$, $Y=\|y\|_2/\sqrt3$, and $\lambda=\gamma/3$. The maintained [setup](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:80) requires $\gamma>0$, $\lambda\le1$, and

\[
0<Y\le\lambda\beta^{-60}.
\]

Every neural-network result in that chapter inherits the setup unless it explicitly says otherwise. In particular, [Taylor: panel accuracy and total state](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:5763) is not stated as a theorem conditional only on fitting and finite trajectory length. A finite panel of passive inputs must also be fixed before initialization; its labels are not used.

## The candidate activations satisfy the activation contract

Write

\[
A=\int_0^\infty e^{-\cosh u}\,du>0,\qquad
\phi^{(1)}(z)=A^{-1}\int_0^z e^{-\cosh u}\,du,
\qquad \phi^{(2)}(z)=z+\tanh z.
\]

The first integral defines an entire primitive because its integrand is entire. Both functions are real on the real axis and nonlinear. Choose the common strip $a=1<\pi/2$. For $z=x+iy$, $ |y|<1$,

\[
|e^{-\cosh z}|=e^{-\cosh x\cos y}\le e^{-\cos1},
\qquad
|\cosh z|^2=\sinh^2x+\cos^2y\ge\cos^21.
\]

Consequently the first derivatives are bounded throughout that strip:

\[
|(\phi^{(1)})'(z)|\le A^{-1}e^{-\cos1},\qquad
|(\phi^{(2)})'(z)|\le1+\sec^21.
\]

On the half strip $ |y|\le1/2$, $ |\sinh z|\le\cosh x$, so

\[
|(\phi^{(1)})''(z)|
\le A^{-1}\cosh x\,e^{-\cos(1/2)\cosh x}
\le\frac1{eA\cos(1/2)}.
\]

Also $ |\tanh z|\le1$ there, because $\sin^2y\le\cos^2y$, and therefore

\[
|(\phi^{(2)})''(z)|\le2\sec^2(1/2).
\]

Since $A\ge e^{-\cosh1}>e^{-2}$, $\cos(1/2)>1/2$, and both activations vanish at zero, all four half-strip first- and second-derivative bounds are below $10$. Thus the book's displayed definition permits **$\beta=16$** with $a=1$. Unbounded real values of $\phi^{(2)}$ are permitted by that definition. The explicit maintained label interval for these activations is accordingly

\[
0<\frac{\|y\|_2}{\sqrt3}\le\frac\gamma3\,16^{-60}.
\]

For completeness, the other population hypotheses hold if “nonparallel” means pairwise $v_a\ne\pm v_b$. To prove $Q^{(1)}>0$, a zero quadratic form would imply

\[
\sum_{a=1}^3c_a\phi^{(1)}(w^\top v_a)=0
\quad\text{for every }w\in\mathbb R^d,
\]

by Gaussian full support and continuity. Fix $a$, choose $u\perp v_a$ with $u^\top v_b\ne0$ for $b\ne a$, differentiate in direction $v_a$, and set $w=tu$. Such a choice exists because a finite union of proper subspaces cannot cover $v_a^\perp$. As $t\to\infty$, the other derivative terms vanish while the $a$-term is $c_a(\phi^{(1)})'(0)$. Hence $c_a=0$. Once $Q^{(1)}>0$, the Gaussian defining $Q^{(2)}$ has full support in $\mathbb R^3$; varying one coordinate in an alleged linear dependence among its $\phi^{(2)}(Z_a)$ proves $Q^{(2)}>0$.

One can also check $\gamma<3$ without a data assumption. On the real line, $ |\phi^{(1)}(t)|\le\min(1,c|t|)$, where

\[
c=e^{-1}/A\le e^{\cosh1-1}<\sqrt3.
\]

For a standard Gaussian $G$, bounding its density below on $[-1/\sqrt3,1/\sqrt3]$ gives

\[
Q^{(1)}_{aa}
\le\mathbb E\min(1,3G^2)
\le1-\frac{4e^{-1/6}}{3\sqrt{6\pi}}<\frac34.
\]

Since $ |t+\tanh t|\le2|t|$, $\gamma\le Q^{(2)}_{aa}\le4Q^{(1)}_{aa}<3$. Thus pairwise nonparallel inputs and nonzero labels meet every displayed setup condition except possibly the explicit label cap. If pairwise nonparallel was not intended, the positive feature-Gram condition must be checked separately.

## What the assumed fitting result supplies

The assignment assumes, with probability at least $1-Ce^{-cn}$, a uniform positive mobility tangent-kernel gap, width-independent normalized parameter length, exponential fitting and finite parameter limits for every fixed $y$. Constants may depend on the fixed data and labels.

The normalized parameter norm here is

\[
\|\theta\|_{\rm par}^2
=\|W^{(1)}\|_F^2/n+\|W^{(2)}\|_F^2+\|W^{(3)}\|_2^2/n.
\]

If $K_n$ denotes the mobility tangent kernel normalized by

\[
\dot r=-\frac23K_nr,
\qquad K_n(t)/3\succeq\kappa I_3
\quad (t\ge0),
\]

then the gradient-flow energy identity gives, with $\rho(t)=\|r(t)\|_2/\sqrt3$,

\[
-\frac d{dt}\rho^2=\|\dot\theta\|_{\rm par}^2
\ge4\kappa\rho^2,\qquad
\rho(t)\le Ye^{-2\kappa t},\qquad
\int_t^\infty\|\dot\theta(u)\|_{\rm par}\,du
\le\frac{\rho(t)}{\sqrt\kappa}.
\]

The last bound follows by weighted Cauchy–Schwarz and remains valid through zero residual by stationarity. Therefore a uniform kernel gap supplies finite residual activity and quantitative parameter tails. Together with initialized operator bounds and bounded activation derivatives, finite normalized length gives width-independent real operator and feature-RMS envelopes, with constants allowed to depend on $y$. Forward subtraction then also controls real output tails, including passive queries.

These conclusions can replace the *dense real fitting and tail responsibility* of the maintained fitting lemma in a new proof. They do not reproduce its small near-initialization tube or its specified constants. Nor does the supplied statement cover the independently initialized rectangular cavities obtained by deleting coordinates while retaining the original $n$ variances and denominators. That cavity extension would need justification; a square-network theorem does not state it automatically.

## Where small labels are used after dense fitting

The following are separate proof dependencies, rather than additional uses of dense loss decay. In the table, the source constants and $H_c,F_c$ are the positive, width-independent bounds defined in the cited proofs. The selected top feature Gram is $Q_C=(\langle h_{C,a}^{(2)},h_{C,b}^{(2)}\rangle_{M_2}/3)_{a,b=1}^3$, where $M_2$ is the selected layer metric. The selected and dense training deficits are $c_C$ and $c_n=y-f_n$, respectively, and the comparison proof uses $u=\|c_C-c_n\|_2/\sqrt3$ and $J_C=5\sqrt{F_c}$.

| Dependency | Maintained argument | What remains for arbitrary labels |
|---|---|---|
| Cavity response stability | The [working-source premise](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:872) explicitly requires both the fitting lemma and $S\le S_*$, where $S=16Y/\lambda$ and $S_*>0$ is the activation-and-depth allowance in the [local coefficient construction](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:690). | A finite, possibly large $S$ does not satisfy this smallness condition. |
| Variational powers of width | The [propagator estimate](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:1056) contains $\exp\{SA_*+(S^2D_*/\eta_*)\log(2n\mathcal B)\}$. Smallness fixes the width exponent at $1/4000$, which is used in the Gaussian-control entropy and insertion-remainder comparison. | An arbitrary constant multiplying $\log n$ cannot be removed by increasing the width threshold. A new response-stability estimate or a new insertion argument is needed. |
| Trace series and cavity feedback | The [trace calculation](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:1426) sums geometric insertion series using $2eD_*S^2/\eta_*\le1/2$, and the [scalar absorption](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:1543) uses $4D_0C_FS^2\le1/2$. | Merely finite activity does not make these series converge or permit absorption of their feedback term. |
| Complex-time source disks | The [finite-panel domain proof](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:2041) uses those cavity estimates to control coordinates, responses and imaginary preactivations, then continues holomorphically on residual-adapted disks with the stated panel count. | Real boundedness ensures local analyticity at each fixed width, but gives neither these quantitative disk radii nor the $O(\sqrt{\log n}+\log\log n)$ panel count. Those estimates need an extension. |
| Selected-model fitting | The [selected readout](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:4799) explicitly uses $Q_C^{-1}$. Its [independent fitting proof](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:4902) uses $Y/\lambda\le(16H_c\sqrt{F_c})^{-1}$ to preserve $Q_C\succeq\lambda I/4$. | Canonical dense fitting does not prove invertibility or convergence of this different autonomous selected system. A separate stability/fitting argument is needed. |
| Selected-versus-dense comparison | The [comparison proof](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:5218) absorbs a hidden-Gram contribution bounded by $200(Y/\lambda)^2F_c\,u^2$, and later uses $4(Y/\lambda)J_C\le5/4$. The [final coefficient simplification](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:5312) explicitly identifies itself as a small-cap proof. | Even granting analytic sources, the current comparison and all-time selected-runtime theorem do not follow for arbitrary labels. |

The displayed smallness restrictions are width-independent. They are not failures that the candidate's stronger probability bound can fix.

For complex-time continuation, there is also a useful distinction within the proof. The negative-Gram generator is dissipative on real time. On vertical complex segments the proof freezes the real generator, obtains unitary evolution there, and bounds its variation; it does not claim positivity of a complex Gram matrix. Those variation estimates use the source-response controls just discussed. Real positive tangent kernels alone do not supply them.

The selected optimizer already differs from canonical dense gradient flow: it carries a deficit state, uses metric adjoints, and corrects the readout by the feature-Gram inverse. This is part of the maintained compression construction. The assumed fitting theorem for the canonical dense optimizer cannot silently be applied to its selected surrogate.

## What is reusable and what a bridge would have to prove

Several deterministic ingredients are independent of label smallness once their actual hypotheses are supplied:

- The [sparse-coordinate metric lemma](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:4605) applies to any finite source subspace containing the constant vector.
- Cauchy's estimate gives the Taylor tail on each supplied disk. The Taylor rank count follows from the number of disks and the required approximation degree; neither is an input-free consequence of fitting.
- The [initialized-jet compiler](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:5386) works conditional on a suitable bounded holomorphic extension, with no initialization work bound.
- The exact reduction to the span of the declared inputs preserves their correlations and the coupled trajectory. It does not alter the label scale.
- The final-layer innovation and initial-derivative fluctuation arguments in the [dense-variability proof](/home/amir/Codes/PDE/docs/08b-trajectory-compression.qmd:3010) use positive $Q^{(2)}$ and nonzero $y$, rather than a small-label estimate. Their conversion into the stated positive-time variability lower bound nevertheless invokes the analytic-source event. The relative-error headline consequently needs that extension too.

A sufficient new bridge would therefore establish, on suitable simultaneous full/cavity events, quantitative finite-panel analytic-source bounds and source dimensions for the arbitrary-label trajectories; independently establish fitting, Gram invertibility and a stable dense comparison for the selected runtime; and recheck the tail, initialization and, if requested, relative-variability and computational consequences. This is a list of missing implications, not a proposal that these implications are false or impossible.

The present justified conclusion is: **the candidate removes the dense-fitting restriction, while the maintained $O((\log n)^3)$ Taylor-compression conclusion is currently available for these activations only inside the stated small-label interval. Arbitrary-label Taylor compression remains a separate extension.** Zero labels give the stationary zero predictor and are handled separately; the nonzero-denominator relative-variability statement is not inferred in that degenerate case.
