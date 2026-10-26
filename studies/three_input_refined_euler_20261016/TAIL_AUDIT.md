# Independent audit of the Gaussian-tail threshold theorem

Verdict: **PASS for the finite-step threshold-crossing theorem and its crossing/overshoot dichotomy. No no-fitting counterexample is established.** The proof uses the maintained fixed finite-program population theorem in its admitted scope. No correction to the mathematical claim is required. Failure of continuous-time refinement is a consequence, not a resolution of the discrete fitting question. This is an internal scoped audit, not a promotion review.

## Assignment, isolation, and exact input coverage

The neutral assignment was to audit the orthogonal, equal-label threshold theorem in `NEGATIVE_ROUTE.md`, specifically its mobility factors, coefficientwise Gaussian-polynomial positivity, frozen-first-layer comparison, scalar monomial iteration, and limit order, and to decide whether the refinement obstruction holds without implying a no-fitting counterexample.

The sole study input was the complete `NEGATIVE_ROUTE.md`, including its final statement of the missing post-overshoot obligation. Its SHA-256 was

`fe59c470c513aadece5b37c146cc41d6add7ed248ee148ca08f0ad623fe087a8`.

The permitted maintained input was `docs/02-gaussian-reuse.qmd`. Read coverage was lines 170–1016: the metric differentiation discussion; complete exact polynomial Gaussian moment section; complete finite-program language, theorem, source-response construction, raw-entry moment proof, clipping proof, derivative/training compilation, and initialization polynomial-moment reduction. Its SHA-256 was

`a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708`.

The bounded-program theorem cited by that maintained chapter is accepted as established input; this audit is not a fresh foundational review of its dependencies in other chapters. No other scientific source was read. Required inputs read in full were `solve-math-rigorously/SKILL.md`, `explain-with-canonical-notation/SKILL.md`, and the latter's neural-response-memory reference. Shared `AGENTS.md` and the applicable Part 1 process instructions were read. The study README, other routes, other reports, other studies, archived book, and task history were not read. Repository status was inspected only as permitted coordination metadata.

All mathematical checks below were analytic. No simulation, numerical experiment, code execution for a scientific result, or Git write occurred. The only written file is this report. Before editing, HEAD was `108d315b740d8ac2d5d25947cadc4af7b42ed57f`; the index was empty and unrelated working changes were preserved.

## Model and population identification

The audited model is

\[
f_a=\frac1n w^\top\phi(W\phi(Ae_a)),\qquad
\phi(z)=\frac{z^2}{\sqrt3},\qquad
\mathcal L=\frac13\sum_{a=1}^3(f_a-y)^2,
\]

where \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), \(w\in\mathbb R^n\), and \(y>0\). Initial entries of \(A\) and \(W\) are mutually independent centered Gaussians of variances one and \(1/n\), respectively, and \(w(0)=0\). Simultaneous explicit Euler uses mobilities \((n,1,n)\). The source has no \(1/\sqrt3\) normalization inside \(Ae_a\); none has been inserted in this audit.

The maintained finite-program theorem applies: the three columns of \(A(0)\) are one Gaussian root tuple, \(w(0)\) is a degenerate Gaussian root on the second type, the initialized \(W\) connects distinct types, and the quadratic activation and all its derivatives have polynomial growth. For any fixed step size and fixed finite number of steps, trained \(W\) is its initialized matrix plus finitely many normalized rank-one updates. Current ambient gradients and simultaneous updates compile to the admitted program. In particular, scalar predictions converge to deterministic limits in \(L^1\), not merely in probability.

Permutation invariance of the three input coordinates and labels makes those three deterministic prediction limits equal. Write their common value as \(F_k\). In the population evaluator, causal scalar residuals are replaced by their deterministic limits. Thus the forced finite-width program with deterministic

\[
s_k=2h(y-F_k)
\]

has the same population state and output as the actual feedback program. This is not a claim that finite-width residuals are equal. The permitted theorem's causal scalar-feedback rule is the needed justification for the replacement.

## Loss factors and coefficientwise comparison

Put

\[
h_{ja}^{(1)}=A_{ja}^2/\sqrt3,\quad
z_{ia}=\sum_j W_{ij}h_{ja}^{(1)},\quad
H_i=\frac1{3\sqrt3}\sum_a z_{ia}^2,\quad
F=\frac1n\sum_iw_iH_i.
\]

When residuals have common value \(F_k-y\), the loss gradient is \(2(F_k-y)\nabla F\). Direct differentiation gives the forced updates

\[
\begin{aligned}
w_i^+&=w_i+s_kH_i,\\
W_{ij}^+&=W_{ij}+\frac{2s_k}{3\sqrt3\,n}
w_i\sum_a z_{ia}h_{ja}^{(1)},\\
A_{ja}^+&=A_{ja}+\frac{4s_k}{9}
A_{ja}\sum_i w_iW_{ij}z_{ia}.
\end{aligned}
\]

All factors in the source are correct. In particular, differentiating \(z_{ia}\) with respect to \(A_{ja}\) gives \(2W_{ij}A_{ja}/\sqrt3\); multiplication by the derivative of \(z_{ia}^2/(3\sqrt3)\) gives \(4A_{ja}W_{ij}z_{ia}/9\), and the vector mobility cancels the output's factor \(1/n\).

For fixed deterministic nonnegative \(s_j\), every coordinate is a polynomial with nonnegative coefficients in the independent initial Gaussian entries. Multiplication and substitution preserve this polynomial cone. Deleting the updates of \(A\) therefore decreases every coordinate polynomial coefficientwise and then decreases the output polynomial coefficientwise. Signed values of individual Gaussian entries do not invalidate this statement, because no pointwise ordering of their realized values is used.

For independent centered Gaussians, the expectation of every monomial is nonnegative: it is zero when any exponent is odd, and otherwise a product of positive even moments. Hence the coefficientwise output comparison implies an expectation comparison at each finite width. The established \(L^1\) scalar convergence then yields

\[
F_k\ge F_k^{\mathrm{frozen}}
\]

for every fixed finite program with the same nonnegative forcing coefficients. The source's explicit requirement of moment convergence is essential and is satisfied here.

## Frozen rows and the scalar deletion

With \(A\) frozen, the initial second-layer preactivation row converges to \(N(0,Q)\), where

\[
Q_{aa}=1,\qquad Q_{ab}=1/3\quad(a\ne b).
\]

Conditioning on the finite-width first-layer array gives an exact Gaussian row with covariance \(Q^{(n)}_{ab}=n^{-1}\sum_jh_{ja}^{(1)}h_{jb}^{(1)}\). The exact row update has \(Q^{(n)}\) in place of \(Q\); its fixed-program moments converge to those of

\[
w^+=w+a_0s_j\sum_a z_a^2,\qquad
z_b^+=z_b+2a_0s_jw\sum_aQ_{ab}z_a,
\qquad a_0=\frac1{3\sqrt3}.
\]

This confirms both the row law and the factors. The population output is \(a_0\mathbb E[w\sum_a z_a^2]\).

Deleting all but the first coordinate gives the claimed scalar recursion

\[
w_{j+1}=w_j+a_0s_jq_j^2,\qquad
q_{j+1}=q_j+2a_0s_jw_jq_j,\qquad
w_0=0,\quad q_0=G\sim N(0,1).
\]

The correlated-Gaussian step is valid because every covariance entry of \(Q\) is nonnegative. Iterating the Gaussian moment recursion in the maintained chapter expresses every even-total-degree monomial moment as a sum of products of covariance entries with nonnegative coefficients; odd-total-degree moments vanish. Thus coefficientwise deletion again decreases expectation. Positive semidefiniteness alone would not suffice for this sign argument, but this particular \(Q\) has the stronger entrywise nonnegativity required.

The same polynomial comparison allows \(s_j\) to be replaced by any common positive lower bound \(s\). With \(u_j=\sqrt2w_j\) and \(t=\sqrt2a_0s\), this yields

\[
u_{j+1}=u_j+tq_j^2,\qquad
q_{j+1}=q_j+tu_jq_j.
\]

Here \(t\) is the scalar step coefficient, not physical time.

## Monomial growth and the crossing estimate

At step one \((u_1,q_1)=(tG^2,G)\); at step two \((u_2,q_2)=(2tG^2,G+t^2G^3)\). These checks include the degree tie in the first coordinate. For all \(k\ge1\), the degree recursion gives

\[
d_{u,k}=\frac{2^{k+1}-2(-1)^k}{3},\qquad
d_{q,k}=\frac{2^{k+1}+(-1)^k}{3}.
\]

Indeed, the subsequent degrees are \(2d_{q,k}\) and \(d_{u,k}+d_{q,k}\); the sole tie at \(k=1\) adds positive coefficients. Induction gives a leading coefficient at least \(t^{d-1}\) for either coordinate of degree \(d\). Hence \(u_kq_k^2\) has degree \(D_k=2^{k+1}\), leading coefficient at least \(t^{D_k-3}\), and only even powers of \(G\). Consequently,

\[
F_k\ge\frac{a_0}{\sqrt2}t^{D_k-3}\mathbb E G^{D_k}
\ge\frac{a_0}{\sqrt2}t^{-3}
\left(t\sqrt{\frac{D_k}{2e}}\right)^{D_k}.
\]

The moment inequality uses \(\mathbb E G^{2m}=(2m-1)!!\ge m!\ge(m/e)^m\). Each inequality has the direction claimed in the source.

Fix \(0<b<y\), and let \(\tau_b(h)=\inf\{k\ge1:F_k\ge b\}\). As long as \(j<\tau_b(h)\),

\[
s_j\ge2h(y-b),\qquad
t=\frac{2\sqrt2}{3\sqrt3}(y-b)h.
\]

For sufficiently small \(h\), choose

\[
K(h)=\left\lceil\log_2\frac{4e}{t^2}\right\rceil.
\]

Then \(D_{K(h)}\ge8e/t^2\), so the last lower bound is at least \((a_0/\sqrt2)t^{-3}2^{D_{K(h)}}>b\). If the threshold has not been reached before step \(K(h)\), all its first \(K(h)\) forcing coefficients meet the lower bound, forcing a crossing at that step. Therefore

\[
\tau_b(h)\le K(h)=O(\log(1/h)),\qquad
h\tau_b(h)\longrightarrow0.
\]

The constants may depend on the fixed \(y,b\). Every fixed-index population prediction is a polynomial in \(h\) with value zero at \(h=0\). One rigorous verification, avoiding any covariance-square-root regularity question, is to note that the finite-width expectation is a polynomial in \(h\) of degree bounded in terms of the fixed step index alone. Its values converge at every fixed \(h\) by the scalar theorem, so its coefficients converge by evaluating at finitely many distinct values of \(h\) and inverting the resulting fixed Vandermonde matrix. Its limiting polynomial has zero constant term. Thus \(F_k(h)\to0\) for each fixed \(k\); applying this to any finite prefix proves \(\tau_b(h)\to\infty\).

As an independent normalization check, \(\mathbb EH^2=49/81\) and \(F_1=(98/81)hy\), exactly as stated in the source.

## Limit order and precise consequence

There is no growing-program use of the width theorem. For each fixed positive \(h\), the chosen \(K(h)\) is a finite integer independent of width. The entire comparison is established after taking the width limit at that fixed \(h\). Only then is \(h\downarrow0\). No estimate uniform in \(h\) for finite-width moment convergence is needed. The argument would not establish the same claim for a simultaneous width/step-size limit, and it does not claim one.

Any interpolation agreeing with the Euler values at grid points has value zero at time zero and value at least \(b\) at physical time \(h\tau_b(h)\to0\). The family therefore fails equicontinuity at zero and has no locally uniformly convergent subsequence to a continuous curve with zero initial prediction.

The fitting band is

\[
y(1-1/\sqrt2)\le F_k\le y(1+1/\sqrt2).
\]

A crossing of its lower endpoint can land inside this band. Therefore, with \(b=y(1-1/\sqrt2)\), the exact finite-step conclusion is: by an index \(K(h)=O(\log(1/h))\), either a half-loss iterate has occurred, or the first crossing of the lower endpoint overshoots the upper endpoint. In the latter case the next forcing coefficient is negative and the coefficientwise positivity comparisons no longer apply; the proof gives no exclusion of later return. The existence of a successful discrete fitting iterate for every sufficiently fine step remains unresolved. The failure of continuous compact-time refinement is valid but does not answer that discrete question. No correctness objection to the restricted threshold theorem remains.
