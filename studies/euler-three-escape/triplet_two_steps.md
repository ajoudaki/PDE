# The first trained-feature node under Gaussian initialization

Take \(X\in\mathbb R^{3\times2}\) with rows \(x_1^\top=(1,0)\), \(x_2^\top=(0,1)\), \(x_3^\top=(3/5,4/5)\). Write \(G=XX^\top\), \(d=(3,4,-5)^\top\), \(\phi=\tanh\), \(g=\phi'=\operatorname{sech}^2\). At width \(n\), lower rows of \(A_0\) have independent standard Gaussian coordinates, \(W_0\) has independent \(N(0,1/n)\) entries independent of \(A_0\), and \(w_0=0\). Predictions are \(f_a=w^\top\phi(W\phi(Ax_a))/n\). Simultaneous Euler descent on \(\|f-d\|^2/3\) has block mobilities \((n,1,n)\), physical step \(h\), and effective step \(\eta=2h/3\).

At node 1 only the readout has changed. At node 2, both the lower weights and the middle matrix have moved. Its deterministic width limit has a representation involving one five-dimensional and one six-dimensional Gaussian expectation, in addition to initialization. This gives a computable population comparison for the earliest change of the feature Gram.

## Exact fixed-node law

For one lower row let \(\alpha\sim N(0,I_2)\), \(z=X\alpha\), \(H=\phi(z)\), and \(Q=\mathbb E[HH^\top]\). For one upper row let \(Y\sim N(0,Q)\), \(V=\phi(Y)\), and \(K=\mathbb E[VV^\top]\). The activation and its derivative act coordinatewise. The first readout value is \(w_1=\eta d^\top V\), with prediction \(f_1=\eta Kd\). Set \(r_1=d-f_1\). Here a prediction subscript denotes a training node and each \(f_k\) has three coordinates.

The backward vector submitted to \(W_0^\top\) for example \(a\) is \(\eta U_a\), where
\[
 U=(d^\top V)g(Y),\qquad R=\mathbb E[UU^\top],\qquad
 B=Q^{-1}\mathbb E[YU^\top].
\]
The three initial lower ridge functions are linearly independent. For a direct check, restrict a proposed relation to the first coordinate axis and compare the linear and cubic Taylor coefficients of \(\tanh(t)\) and \(\tanh(3t/5)\). Both coefficients in the relation must vanish, then varying the second axis removes the third coefficient. Full support makes \(Q\) positive definite. The upper Gaussian therefore also has full support. If \(c^\top U\) vanishes, \(\sum_a c_a g(Y_a)\) vanishes on the dense open set \(d^\top\phi(Y)\ne0\), then everywhere by continuity. Varying each coordinate separately gives \(c=0\). Thus \(R\) is positive definite.

Condition the initial matrix on its three forward products with the lower columns. The component of its transpose along those columns yields \(B^\top H\). The independent residual matrix gives a centered Gaussian with covariance \(R\) at a lower coordinate. Consequently the joint law of its three transpose outputs at a lower row is
\[
 P=B^\top H+\Gamma,\qquad \Gamma\sim N(0,R),\qquad \Gamma\text{ independent of }\alpha .
\]
The lower update and trained lower feature vector are exactly
\[
 \alpha_2=\alpha+\eta^2\sum_b r_{1,b}g(z_b)P_b x_b,\qquad H'=\phi(X\alpha_2).
\]
These formulas preserve reuse of each forward call when computing the transpose. The fixed-program limit for these smooth instructions and the Gaussian response rule are given in [Chapter 2](../../docs/02-gaussian-reuse.qmd#thm-mfp-finite-derivative-program) and [Chapter 3](../../docs/03-local-population.qmd#sec-docs-global-nonlinear-l2953).

For the next forward call define the lower moments
\[
 C=\mathbb E[H'H^\top],\qquad T=CQ^{-1},\qquad
 Q_\perp=\mathbb E[(H'-TH)(H'-TH)^\top].
\]
The Gaussian source for \(W_0H'\) has covariance \(\mathbb E[H'H'^\top]\) and cross covariance \(C\) with \(Y\). Gaussian regression writes it as \(TY+\zeta\), with \(\zeta\sim N(0,Q_\perp)\) independent of \(Y\). The transpose inputs \(\{U_b\}\) also contribute to the actual forward product. Their response coefficients are \(\mathbb E[\partial H'_a/\partial\Gamma_b]\), with all population moments fixed. Differentiating \(\alpha_2\) gives the first term below. Applying the trained update \(W_2-W_0=\eta^2\sum_b r_{1,b}U_b\otimes H_b\) gives the second, where \((U_b\otimes H_b)h=U_b\mathbb E[H_bh]\). In matrix form the trained upper field is
\[
 \begin{aligned}
 L_{ab}^{\rm reuse}&=\eta^2r_{1,b}G_{ab}\mathbb E[g((X\alpha_2)_a)g(z_b)],\\
 L_{ab}^{\rm train}&=\eta^2r_{1,b} C_{ab},\\
 Y_2&=TY+\zeta+(L^{\rm reuse}+L^{\rm train})U,\qquad V_2=\phi(Y_2).
 \end{aligned}
\]
Since node 1 still uses \(V\), its simultaneous update gives \(w_2=\eta(d+r_1)^\top V\). The required population prediction and readout Gram are \(f_2=\mathbb E[w_2V_2]\) and \(K_2=\mathbb E[V_2V_2^\top]\). The variant obtained by setting \(L^{\rm reuse}=0\) while retaining the joint Gaussian history and learned matrix increment gives a specific test of omitting the transpose response.

## Two different small-step scales

Define \(\ell_a=g(z_a)\sum_b G_{ab}d_b g(z_b)P_b\). Then \((H'-H)/\eta^2\to\ell\) in mean square. Indeed \(r_1\to d\), \(g\) is bounded, and the difference quotient is dominated by a finite linear combination of \(|P_b|\). Orthogonal projection onto the initial lower features therefore gives
\[
 Q_\perp/\eta^4\ \longrightarrow\
 \mathbb E[(\ell-\mathbb E[\ell H^\top]Q^{-1}H)
           (\ell-\mathbb E[\ell H^\top]Q^{-1}H)^\top].
\]
This matrix is positive definite. A linear combination with zero innovation would have zero conditional variance given \(\alpha\). The independent Gaussian part of \(P\), together with \(R\succ0\) and \(d_b g(z_b)\ne0\), would give \(G\operatorname{diag}(g(z))c=0\) for every \(\alpha\) by continuity. At \(\alpha=0\), \(\ker G=\operatorname{span}\{d\}\) forces \(c\) proportional to \(d\). At \(\alpha=(1,0)^\top\) the three gates differ, which rules out each nonzero multiple. The eigenvalues of this limiting matrix are approximately \((0.151516,0.416249,1.093292)\).

The leading hard-direction readout Gram change has order \(\eta^2\). To see where it comes from, expand \(d^\top\phi(Y_2)\) to first order about \(Y\) in the exact law above. The train term contributes \(2\eta^2 C_W\), with \(C_W=d^\top(Q\odot R)d\). Here \(\odot\) is the entrywise product. The centered independent \(\zeta\) contributes zero to the linear term. The projection term \((T-I)Y\), paired with \(U\), yields \(2\eta^2 C_{\rm mean}\) by the identity \(\mathbb E[YU^\top]=QB\). The reuse term yields \(2\eta^2 C_{\rm noise}\) by \(\mathbb E[UU^\top]=R\). Explicitly, for \(l=g(z)\), \(m=B^\top H\),
\[
 \begin{aligned}
 C_{\rm mean}&=d^\top\!\left(G\odot\mathbb E[(l\odot m)(l\odot m)^\top]\right)d,\\
 C_{\rm noise}&=d^\top\!\left(G\odot R\odot\mathbb E[ll^\top]\right)d,\\
 d^\top K_2d&=d^\top Kd+2\eta^2(C_W+C_{\rm mean}+C_{\rm noise})+o(\eta^2).
 \end{aligned}
\]
The Taylor remainders are \(o(\eta^2)\) after expectation since the field increments are \(O(\eta^2)\) in every fixed finite moment. The numerical coefficients are \(d^\top Kd\simeq0.58681218\), \(C_W\simeq0.574815\), \(C_{\rm mean}\simeq1.082147\), and \(C_{\rm noise}\simeq1.323452\). Removing \(L^{\rm reuse}\) loses the \(C_{\rm noise}\) contribution even to this leading change.

## Numerical evaluations

The table reports the raw label-direction Gram \(d^\top K_2d\). Divide by \(\|d\|^2=50\) for the unit-direction gain. The last column records the forward Gaussian variance conditional on its initial Gaussian sources.

| \(h\) | \(f_{2,1}\) | \(f_{2,2}\) | \(f_{2,3}\) | \(d^\top K_2d\) | With reuse term removed | \(\operatorname{tr}Q_\perp\) |
|---:|---:|---:|---:|---:|---:|---:|
| 0.03 | .00188492 | .00152553 | −.00235209 | .5891990 | .5881389 | \(2.6553\,10^{-7}\) |
| 0.06 | .00378439 | .00307240 | −.00473432 | .5963918 | .5921346 | \(4.2425\,10^{-6}\) |
| 0.12 | .00769554 | .00630981 | −.00971003 | .6256548 | .6083529 | \(6.7551\,10^{-5}\) |
| 0.25 | .01724343 | .01462608 | −.02239504 | .7645339 | .6846824 | .0012451 |
| 0.50 | .04340609 | .03925495 | −.05864827 | 1.3661900 | 1.0113523 | .0179996 |

The evaluator uses tensor-product Gauss–Hermite quadrature of order 99 in two and three dimensions at initialization. After initialization it uses four fixed-seed scrambled Sobol replicates of \(2^{18}\) points separately for the lower and upper integrals. It regresses \(H'-H\) on \(H\) and estimates the changes from the initial prediction contractions and Gram to reduce cancellation and integration noise. The largest replicate range of \(d^\top K_2d\) through \(h=.12\) is \(2.31\,10^{-5}\). These numbers are quadrature estimates. Replicate ranges measure numerical sensitivity and supply no deterministic error enclosure. The law and small-step orders above are analytic statements at node 2; reaching a fitting region later requires separate trajectory control.

From the repository root, regenerate the [per-replicate values](../../data/generated/euler-three-escape/triplet-two-steps/replicates.csv), [summaries](../../data/generated/euler-three-escape/triplet-two-steps/summary.csv), and [initial moments and run settings](../../data/generated/euler-three-escape/triplet-two-steps/initial_and_run.json) with the [evaluator](triplet_two_steps.py).

~~~sh
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python studies/euler-three-escape/triplet_two_steps.py
~~~
