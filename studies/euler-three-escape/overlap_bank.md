# Testing the original gradient at a trajectory built with finitely many Gaussian queries

Use the scale-one triplet, initialization, loss and physical time of the [window theorem](triplet_window.md). Lower rows contain the planar input weights \(A\). Upper rows contain the scalar readout \(w\). The trained part \(D\) of the middle matrix maps lower to upper rows. The full middle matrix is \(W_0+D\), with \(W_0\) its Gaussian initialization. Inner products of row fields below are population expectations, with separate lower and upper row laws. Write \(g=\tanh'\). For a given middle action \(W\), the three lower columns, three upper columns and residuals are

\[
 H_i=\tanh(Ax_i),\quad Z_i=WH_i,\quad V_i=\tanh Z_i,
 \quad b_i=w g(Z_i),\quad r_i=y_i-\langle w,V_i\rangle .
\]

Dropping the common factor \(2/3\), the negative loss gradient in the three training blocks is

\[
 \sum_i r_i g(Ax_i)(W^*b_i)x_i,\qquad
 \sum_i r_i b_i\otimes H_i,\qquad \sum_i r_i V_i .
\]

Here \(u\otimes v\) maps a row field \(z\) to \(u\langle v,z\rangle\). Take the norms in the lower and upper row blocks in RMS and in the middle block in Hilbert–Schmidt norm. All fixed-program claims first hold the steps and queries fixed while taking width to infinity.

## Restoring the Gaussian matrix

Query \(W_0\) on a finite bank of lower operands and its adjoint on a finite bank of upper operands. Each operand may use earlier queries. Write \(P,Q\) for the orthogonal projections onto the respective operand spans. The resolved action and the remaining block are

\[
 M=W_0P+QW_0(I-P),\qquad R=(I-Q)W_0(I-P).
\]

Use \(M+D\) to train a reference. The following evaluates the **original** model at the same \(A,w,D\), with \(W_0+D\). All three reference parameter blocks must have been computed from resolved queries, lower roots and deterministic expectations. The learned middle increment is a finite sum of resolved upper–lower outer products. This hypothesis holds after training for any fixed number of reference steps. Restoring the matrix at these parameters evaluates a different operation from running the original training from initialization.

Put \(E_i=(I-P)H_i\), and put \(K_{ij}=\langle E_i,E_j\rangle\). Let \(z_i=(M+D)H_i\) denote the reference preactivations. The restored upper fields have the law \(z_i+\zeta_i\), with \(\zeta\sim N(0,K)\) independent of the resolved upper fields. Indeed, conditional finite-dimensional Gaussian matrix regression leaves the independent Gaussian block between the two perpendicular spaces. Projections of a new independent Gaussian vector onto finitely many previously resolved directions have vanishing row RMS in the width limit. The argument applies successively to adapted queries by conditioning at each query. This is the two-sided conditioning rule in the [finite-program equations](../../docs/03-local-population.qmd#sec-docs-global-nonlinear-l2953).

Write \(v_i=\tanh(z_i+\zeta_i)\), \(u_i=w g(z_i+\zeta_i)\), and denote conditional averages over \(\zeta\) with an overbar. The original predictions are \(\langle w,\bar v_i\rangle\) and the original readout Gram is \(\mathbb E[v_i v_j]\). Both have an at-most-quadratic error in the omitted forward RMS, prior to integrating over the resolved roots. For instance \(|\bar v_i-\tanh z_i|\le \|g'\|_\infty K_{ii}/2\) by Taylor's formula and centering. Conditional Jensen gives the lower matrix bound \(\mathbb E[vv^\top]\succeq\mathbb E[\bar v\bar v^\top]\). A two-sided entry error follows by Taylor expanding \(\tanh(z_i+\zeta_i)\tanh(z_j+\zeta_j)\) with its bounded Hessian. This uses only a two-coordinate Gaussian marginal for each Gram entry, even if the bank is large.

For the restored lower backfields \(c_i=(W_0+D)^*u_i\), let

\[
 \beta_i=\mathbb E[w g'(z_i+\zeta_i)],\qquad
 N_{ij}=\mathbb E[u_i u_j]-\langle Q\bar u_i,Q\bar u_j\rangle .
\]

On a lower row their exact joint law is

\[
 c_i=(M+D)^*\bar u_i+\beta_i E_i+\gamma_i,
 \qquad \gamma\sim N(0,N)
\]

with \(\gamma\) independent of the resolved lower fields. To verify the mean, after the forward queries on \(E_i\), regress the residual reverse action on their span. Its inner products there are \(\mathbb E[\zeta_j u_i]=K_{ji}\beta_i\) by Gaussian integration by parts. These are the inner products of \(\beta_i E_i\), including when \(K\) is singular. The only upper directions removed from the fresh reverse covariance are the previously given reverse operands, with projection \(Q u_i=Q\bar u_i\). The additional forward queries constrain the output on the lower span of the \(E_i\), which has fixed finite dimension and does not change the row variance of the independent residual Gaussian. The finite rank, resolved operators \(M,D\) pair \(u_i\) only with resolved upper fields. These facts give the stated formula. In particular deleting the term \(\beta_i E_i\) would lose a return through the same Gaussian matrix.

Substituting these laws into the three velocity blocks gives the exact squared training-norm discrepancy between the original and reference gradient **at the same parameters**. In the bottom block the contribution of the fresh reverse field alone, with the common factor restored, is

\[
 \tfrac49\sum_{ij}r_i r_j N_{ij}(x_i^\top x_j)
            \langle g(Ax_i),g(Ax_j)\rangle,
\]

where \(r\) uses restored predictions. Add the squared RMS of the difference of the lower mean velocities. The upper and middle discrepancies use the first and second moments of \(v,u\) and the reference features. All Gaussian integrals after conditioning are scalar or bivariate for each term. Integrals over the resolved upper and lower populations are still required. [Implementation of all three block formulas](overlap_defect.py)

## A reference that matches the original gradient at selected times

Choose a training mesh \(h\), a finite horizon \(T\), and a set of refresh nodes containing the initial one, with time between consecutive refreshes (and the last uncovered interval) at most \(d\). At each refresh keep the current \(A,w,D\). Query \(W_0H_i\), recompute \(Z_i=(W_0+D)H_i\) and \(b_i=w g(Z_i)\), and query \(W_0^* b_i\) for all three samples. Between refreshes advance the three parameters by ordinary simultaneous Euler using the new conditional mean \(M\) plus the learned \(D\). All old query directions are retained. This is a finite tensor program for every fixed mesh. Each refresh needs at most three forward and three reverse Gaussian directions, regardless of how many steps lie between refreshes.

**Proposition.** At every refresh the full original velocity and predictions agree exactly with those of the refreshed reference at its current parameters. Over all its other nodes up to \(T\), the original velocity evaluated at the reference and the actual reference velocity differ in training norm by at most \(C_T d\). Restoring the original matrix changes each reference prediction and each same-time readout Gram entry by at most \(C_T d^2\). The constants are independent of the training mesh, the number of queries, and the conditioning of the operand Grams. They depend on the data, the horizon and an upper bound for the initialized operator norm.

**Proof.** At a refresh \(H_i\in\operatorname{ran} P\), so \(R H_i=0\). The recomputed \(b_i\in\operatorname{ran} Q\) then gives \(R^*b_i=0\). All three velocity formulas agree, including the lower one. For the interval estimate the resolved action has norm at most \(2\|W_0\|\). At all nodes the reference readout supremum satisfies a scalar discrete Grönwall bound from \(\|\Delta w\|_\infty\le (2h/3)\|r\|_1\) and \(\|r\|_1\le\|y\|_1+3\|w\|_\infty\). Hence the learned middle increment has bounded Hilbert–Schmidt speed by the displayed middle gradient. The total middle operator, the lower RMS speed and the readout speed are bounded on the whole horizon, including across refreshes. Within an interval the same \(M\) is used, and the lower, upper and backward operands \(H_i,V_i,b_i\) have RMS changes at most \(C_T d\) from their refreshed values by the Lipschitz bounds for tanh and \(g\). Thus \(\|(I-P)H_i\|_2,\|(I-Q)b_i\|_2\le C_T d\) for these reference operands.

At the identical \(A,w,D\), restoration alters upper preactivations by \(R H_i\), of RMS at most \(C_T d\), and the same bound holds for the upper features and upper backward operands. The normalized prediction error is at most \(C_T d^2\) by the centered Gaussian formula above, as is the error in the same-time Gram. For the lower backfield subtract the two adjoint actions, splitting off \(R^* b_i\) with the reference \(b_i\) and applying the bounded full operator to the difference in upper operands. Both terms have RMS at most \(C_T d\). The bottom gate \(g(Ax_i)\) is unchanged in this comparison. Substitution in the three velocity formulas gives the result. This proof applies to each finite program and all constants are common. It gives a bound on the error in the velocity along the reference. An estimate on the difference between the resulting trained trajectories requires a further stability argument.

## Training the original loss on the resolved functions

There is a second choice of velocity. Work in the subspace of lower and upper row functions measurable in their respective resolved Gaussian fields. For \(D\) use Hilbert–Schmidt operators between those subspaces, extended by zero on the orthogonal complement. Let \(\Pi\) denote the blockwise orthogonal projection. This projection on whole function spaces differs from the finite projections \(P,Q\) onto the queried operands. Write \(F\) for the original negative gradient at the lifted state \((A,W_0+D,w)\).

The exact projected Euler direction at every finite history is
\[
 \Pi F=\frac23\left(
 \sum_i r_i g(Ax_i)[(M+D)^*\bar u_i+\beta_i E_i]x_i,\quad
 \sum_i r_i\bar u_i\otimes H_i,\quad \sum_i r_i\bar v_i
 \right).
\]
The residuals here use \(\langle w,\bar v_i\rangle\). Conditional expectation onto each row sigma algebra is its orthogonal projection in \(L^2\). The restored-gradient identity above gives the lower block, since only the independent centered \(\gamma\) is removed. The conditioning of the readout block replaces \(v_i\) by \(\bar v_i\). The middle block follows because \(H_i\) is resolved. This proves the formula, and also proves that it differentiates the actual population loss restricted to changes in the resolved parameter spaces. The formula is valid even without any refresh after the initial queries.

To calculate the discarded squared norm, let \(C^v_{ij}=\mathbb E[v_iv_j-\bar v_i\bar v_j]\), \(C^u_{ij}=\mathbb E[u_iu_j-\bar u_i\bar u_j]\), \(J^H_{ij}=\langle H_i,H_j\rangle\), and \(J^g_{ij}=(x_i^\top x_j)\langle g(Ax_i),g(Ax_j)\rangle\). With \(\odot\) denoting entrywise multiplication,
\[
 \|(I-\Pi)F\|^2
 =\tfrac49 r^\top\big(C^v + C^u\odot J^H + N\odot J^g\big)r .
\]
Indeed the three summands are the squared norms of the orthogonal residuals in the readout, middle, and lower blocks, respectively. Thus the reduction in the original instantaneous loss descent rate at that state is exactly this quantity, since \(\langle F,\Pi F\rangle=\|\Pi F\|^2\). On a refresh, \(A,w,D\) and the objective at their lift are unchanged. Nested resolved parameter subspaces capture a nondecreasing fraction of the squared gradient norm at those same parameters. Querying the three \(H_i\) and the recomputed \(b_i\) captures all of it.

The discarded norm is \(O_T(d)\) throughout a projected Euler computation with refresh spacing at most \(d\). The uniform finite-horizon bounds used for the mean-matrix reference still hold. In particular \(\bar v_i\) is bounded by one, \(\bar u_i\) by the readout supremum, and the conditional expectation of the true lower backfield has RMS bounded by that of the true field. Between refreshes the parameters consequently move by at most \(C_T d\) in training norm. Compute the nominal \(b_i=w g((M+D)H_i)\) there. Its distance to its refreshed counterpart in \(Q\) is at most \(C_T d\). The nominal upper and lower features satisfy the same bounds used for the mean-matrix velocity estimate. At this state the nominal gradient is in the resolved parameter subspace. Its difference from the true velocity is \(O_T(d)\) by the same-state proof above, which only uses those feature distances. Orthogonal projection minimizes the distance to \(F\) in that subspace. The missed instantaneous dissipation is therefore \(O_T(d^2)\). This is a local-in-state estimate uniform throughout a finite physical interval. Comparing the dissipation on two *different trained paths* is a remaining step.

The [projected integration](overlap_projected.py) computes the conditional means in the Euler direction by univariate Gauss–Hermite quadrature and checks them against the [pairwise moment calculation](overlap_defect.py). Its normalized residual and readout Gram use the restored full operator at the projected trained parameters.

### A comparison of two trajectories over one interval

Suppose an original Euler computation and a projected computation start at exactly the same resolved parameters at a refresh. Through the following interval of length at most \(d<1\), the RMS difference of the lower features is \(O_T(d/\log(1/d))\) as \(d\downarrow0\), uniform in the number of Euler steps and all prior bank sizes. The readout and the trained middle increment differ in their parameter norms by \(O_T(d^2)\). Pairing a lower feature difference with a uniformly bounded snapshot multiplier also costs \(O_T(d^2)\). This compares the two evolving parameter states on a single interval.

To prove it, let \(z\) be the maximum on the interval of the sum of the RMS lower-feature differences, readout RMS difference, and middle increment Hilbert–Schmidt difference. Use the physical, restored middle matrix to evaluate the two models at each of their parameter states. Then the upper preactivations, upper features, backward operands, residuals and lower backfields differ by \(O_T(z)\) in RMS (Euclidean norm for the residuals), by expansion of the products once and the bounded readout suprema. Comparing the actual velocities adds the \(O_T(d)\) projected-gradient defect at the reference. Thus the two readout and middle parameter differences are bounded by \(C_Td(z+d)\).

Write bars for the reference *restored* fields. The lower equation has one additional term multiplied by the bottom gate difference. Rowwise its magnitude is bounded by \(m_k|\Delta A_k|\), where \(m_k\) is a fixed constant times \(\sum_i |\bar r_{i,k}\bar c_{i,k}|\), and \(\Delta A_k\) is the difference of the actual and reference lower weights. The remaining forcing \(e_k\) obeys \(\|e_k\|_2\le C_T(z+d)\). Let \(S=\{\sum_k h m_k>R\}\) over the whole interval. Each \(m_k\) has RMS bounded by \(C_T\), so \(\mathbb P(S)\le C_Td^2/R^2\). On its complement the scalar recursion \(|\Delta A_{k+1}|\le(1+h m_k)|\Delta A_k|+h|e_k|\), starting at zero, gives a retained RMS bound \(C_Te^R d(z+d)\). The lower feature difference on \(S\) has RMS at most \(2\sqrt{\mathbb P(S)}\) for each input. Together,
\[
 z\le C_T e^R d(z+d)+C_Td/R .
\]
Choosing \(R=\tfrac12\log(1/d)\) and absorbing the first term in \(z\) gives the claimed lower-feature rate. Bounded speeds also directly give \(z=O_T(d)\) and hence the \(O_T(d^2)\) parameter bounds above. For a bounded lower snapshot multiplier use any fixed positive \(R\). The retained weight RMS is \(O_T(d^2)\) and the removed feature contribution to its pairing is \(O_T(\mathbb P(S))=O_T(d^2)\).

At the second refresh the initial lower weights in this proof can already differ. The retained row recursion then includes an extra \(e^R\|\Delta A_{\rm start}\|_2\). The preceding one-interval estimate does not sum over \(O(1/d)\) unmatched intervals. The directions of the outstanding errors, and what they do to the observed predictions and Gram, are the trajectory-stability issue in this calculation.

## What the integration distinguished

The following are floating-point integrations of Gaussian row laws at \(s=1\); none supplies directed enclosures. At physical time 18, omitting every residual matrix direction after the six initial queries gave a reference residual norm of \(2.48\,10^{-6}\) on the .12 pilot. Restoring the matrix at those parameters gave \(0.29478\). Repeatedly enriching the bank from trained states at times \(2.4,8,8,8,8\), each time recomputing the reference from launch, brought the restored residual to \(0.00294\)–\(0.00588\) and the restored Gram minimum eigenvalue to \(0.2809\)–\(0.2871\) across four configurations. Despite these endpoint values, the original and reference velocities at the same earlier parameters differed by about \(0.65\)–\(0.70\) in the observed high-error period on the runs with velocity diagnostics.

With live refreshes, the .03 reference mesh and 4096 integration points gave a measured peak velocity discrepancy of \(0.26924\) for refresh spacing .24 and \(0.05464\) for spacing .12. Both peaks were at physical time 2.16. These include pre-refresh evaluations, before imposing exact matching at that node. The corresponding terminal signed readout eigenvalues were .24074 and .24298. Both runs used the same scramble. There is no deterministic quadrature or between-node error bar for these numbers.

When training the projected original gradient, the .03 mesh with refresh spacing .12 gave original residual norm \(3.34\,10^{-6}\) and minimum readout Gram eigenvalue .31162 at its projected terminal parameters. Its largest measured omitted velocity on the stated monitors, including off-refresh nodes in the first four time units, was .03197 at time 2.13. The fixed six-query projected gradient also drove its own restored residual below \(3\,10^{-6}\) in the two runs, although its omitted velocity reached 1.61–1.64 on the monitors. Thus observing a small residual alone does not check that the projected dynamics have tracked the original. At spacing equal to the step, the projected original-gradient calculation uses every required query. An independent evaluation of the full conditional program on the same .12 grid gave agreement within \(3\,10^{-12}\) on residual norms and readout Gram eigenvalues at their three common monitored nodes.

[Fixed-bank and live diagnostics](../../data/generated/euler-three-escape/overlap-bank/) · [Projected-gradient histories](../../data/generated/euler-three-escape/overlap-projected-offgrid/) · [Same-program oracle](../../data/generated/euler-three-escape/overlap-refresh-oracle/common-program.csv)
