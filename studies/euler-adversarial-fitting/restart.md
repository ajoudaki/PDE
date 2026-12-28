# Slowing down after the upper features saturate

Fix the explicit triple with pairwise inner products \(0.04,0.06,0.08\), labels \(\lambda(1/2,1,3/2)\), and the canonical network of [the three-point theorem](three-plateau.md). Start with three simultaneous Euler steps of physical size \(1/2\). After that checkpoint use any finite list of positive physical steps with sum at most \(T\). Let \(\ell\) denote the population mean squared loss at the endpoint, taking the width limit for each fixed choice of scale and list. For every finite \(T\),
\[
 \lim_{\lambda\to\infty}\ \sup_{\text{finite post-checkpoint lists of total time }\le T}
 \left|\frac{\ell}{\ell_0}-\frac17\right|=0,\qquad \ell_0=\frac76\lambda^2 .
\]
The empty list is included. All prefixes qualify too. The list and its length may depend on \(\lambda\). Thus arbitrarily fine **subsequent** stepping cannot give a recovery time uniform in label scale after this particular initialization prefix. The conjecture allows the step to be chosen sufficiently small from the beginning for each fixed scale.

**Proof.** Start estimates at the second step and append the prescribed third step to the list, so the remaining physical time is at most \(T+1/2\). Use \(\|v\|_n=\|v\|_2/\sqrt n\), and allow constants to depend on \(T\). Write \(q_{k,i}, v_{k,i}, z_{k,i}\) for the trained lower feature, upper feature and upper preactivation at sample \(i\). Put \(a_{k,i}=A_kx_i\), and \(r_{k,i}=y_i-w_k^\top v_{k,i}/n\). We use width-probability bounds, taking width to infinity first at each fixed scale and list, followed by \(\lambda\to\infty\). Every deterministic estimate below is independent of the length of the list.

From bounded features, \(\max_i|r_{k,i}|\le 3\lambda/2+\|w_k\|_\infty\). At step size \(h_k\), the readout increment is bounded in supremum norm by \(2h_k\max_i|r_{k,i}|\). Iterating with \(1+2h_k\le e^{2h_k}\) bounds both norms by \(C_T\lambda\), using the step-two initialization bounds. Each middle matrix increment has operator norm at most \(2h_k\max_i|r_{k,i}|\|w_k\|_\infty\). Hence \(\max_k\|W_k\|_{\rm op}\le C_T\lambda^2\) for \(\lambda\ge1\) on a high-probability event where \(\|W_0\|_{\rm op}\le8\).

The exact first-layer preactivation update has the form
\[
 \Delta a_{k,i}=\sum_b P_{ib}\tanh'(a_{k,b})\odot g_{k,b},\qquad
 g_{k,b}=\tfrac{2h_k}{3}r_{k,b}W_k^\top(w_k\odot\tanh'(z_{k,b})).
\]
Let \(g\) be the lower-row vector summing \(|g_{k,b}|\) componentwise over **all** \(k,b\) from step two in the list. The triangle inequality and the preceding bounds give \(\|g\|_n\le C_T\lambda^4\). The fraction of lower rows with \(g>\lambda^6\) is at most \(C_T/\lambda^4\). Also, the width limiting fraction of rows with any \(|a_{2,i}|\le 2\lambda\) tends to zero, since each scaled step-two preactivation \(a_{2,i}/\lambda^2\) has a limiting distribution without an atom at zero as proved in (4)–(6) of the three-point theorem. Outside these exceptions, while all magnitudes exceed \(\lambda\), their total change after step two is at most \(4e^{-2\lambda}\lambda^6<\lambda\) for large \(\lambda\). This keeps all three large at every node. Boundedness and Lipschitz continuity of tanh give, uniformly in the list,
\[
 \max_{k,i}\|q_{k,i}-q_{2,i}\|_n=o(1),\qquad
 \sum_k \|\Delta q_{k,i}\|_n\le C_T\lambda^4.
\]
The first assertion follows by the small exceptional fraction and the uniform good-row displacement. The second follows directly by summation of the bounds on the raw \(g_{k,b}\).

A uniform-in-time row estimate is needed on the **upper** layer. For \(E_{k,i}=W_0(q_{k,i}-q_{2,i})\), the same two bounds hold, up to the factor 8. Since \(E_{2,i}=0\), telescoping the squares of each coordinate and then applying Cauchy–Schwarz gives
\[
 \frac1n\sum_u \max_k|E_{k,i,u}|^2
 \le 2\max_k\|E_{k,i}\|_n\sum_k\|E_{k+1,i}-E_{k,i}\|_n=o(\lambda^4).
\]
Also \(\|W_0q_{2,i}\|_n\le 8\). Thus for any fixed \(d>0\), except on a vanishing fraction of upper rows, \(\max_{k,i}|(W_0q_{k,i})_u|\le d\lambda^2\). This argument permits a number of steps growing arbitrarily fast with \(\lambda\).

The rank-three part \((W_2-W_0)q_{k,i}\) has exactly the step-two row formula (4) of the three-point theorem with the three overlaps \(\langle q_{0,b},q_{k,i}\rangle_n\) in place of the overlaps at step two. Their discrepancies from step two are uniformly \(o(1)\) by the lower-feature bound. All other coefficients in that formula divided by \(\lambda^2\) are uniformly bounded over rows. The limiting scaled rank-three fields at step two, for all three \(i\), have the same row sign \(\sigma_u=\operatorname{sign}(U_u)\), where \(U_u=\sum_b l_bv_{0,b,u}\) and \(l=(1/2,1,3/2)\). Each limiting field has zero probability of vanishing. Therefore, for any prescribed fraction \(\delta>0\) we can choose \(d>0\) small enough that on at least a fraction \(1-\delta-o(1)\) of rows, simultaneously for all three inputs and all \(k\),
\[
 \sigma_u \big(W_0 q_{k,i}+(W_2-W_0)q_{k,i}\big)_u\ge 2d\lambda^2.
\]
All exceptions can be chosen common to the list. The empirical residual at step one and the finite initial overlap coefficients converge at each fixed \(\lambda\), as in the three-point theorem.

On these rows the remaining trained matrix cannot reverse this margin. Its exact contribution for \(k\ge2\) is
\[
 ((W_k-W_2)q_{k,i})_u
 =\sum_{j=2}^{k-1}\frac{2h_j}{3}\sum_b
       w_{j,u}r_{j,b}\tanh'(z_{j,b,u})\langle q_{j,b},q_{k,i}\rangle_n .
\]
Whenever all earlier fields of this row satisfy \(\sigma_u z_{j,b,u}\ge d\lambda^2\), the absolute value is at most \(C_T\lambda^2 e^{-2d\lambda^2}\). Induction from \(k=2\) gives the same margin throughout. First take \(\lambda\to\infty\), then \(\delta\downarrow0\). We obtain \(\max_{k,i}\|v_{k,i}-\sigma\|_n=o(1)\), with bounds uniform over all these lists.

Finally put \(b_k=\langle w_k/\lambda,\sigma\rangle_n\). Each prediction divided by \(\lambda\) is \(b_k+o(1)\) uniformly by Cauchy–Schwarz. The readout update gives
\[
 b_{k+1}=b_k+2h_k(1-b_k)+h_k o(1),
\]
with uniform error. At the prescribed third step \(h_2=1/2\), hence \(b_3=1+o(1)\). Since \(|1-2h_k|\le e^{2h_k}\), every subsequent \(b_k\) stays \(1+o(1)\) through elapsed time \(T\). Each sample's scaled limiting prediction tends to the mean label one. Squaring the three residuals gives the claimed fraction. To pass to the supremum, select any allegedly violating sequence of scales and finite lists, and at each pair choose widths large enough for the fixed-program limits and the step-two events. All deterministic estimates are uniform on those good initializations. No width limit of an infinite training program is used.

## A waiting time that grows as a power of the label scale

For all subsequent steps at most \(1/2\), the preceding conclusion holds uniformly up to post-checkpoint physical time **\(\lambda^{1/100}\)**. The error in relative loss is \(O(\lambda^{-1/25})\). The exponent is a conservative bound. More generally, the first **two** physical steps can both have any fixed size \(0<h_{\rm in}\le1/2\). For every subsequent list with steps at most \(1/2\) and total time at most \(\lambda^{1/100}\), the relative loss then stays at least \(1/7-O_{h_{\rm in}}(\lambda^{-1/25})\). The label scale can have to be very large if \(h_{\rm in}\) is small. All width limits and supremum conventions are the same as above.

To prove this, use \(T=1+\lambda^{1/100}\) and stop at the first node with \(\max_i|f_{k,i}|/\lambda>3\) after step two, if any. At step two the scaled common prediction tends to \(b_2\) with \(|b_2|\le2\), because \(0<R_b\le l_b\), \(\alpha=2h_{\rm in}/3\le1/3\) and (3) of the three-point theorem bounds the scaled readout by \(\alpha\sum_b(l_b+R_b)\). Through the putative exit node, all increments use pre-exit residuals of magnitude at most \(5\lambda\). Their exact formulas give
\[
 \max_k\|w_k\|_\infty\le C\lambda(1+T),\qquad
 \max_k\|W_k\|_{\rm op}\le C\lambda^2(1+T)^2,\qquad
 \sum_{k,b}\|g_{k,b}\|_n\le C\lambda^4(1+T)^4 .
\]
These constants can depend on the fixed initial step and data. The fraction excluded by the cumulative cutoff \(\lambda^6\) is \(O(\lambda^{-4}(1+T)^8)\).

The step-two lower field at fixed \(\lambda\) has width-limit law \(a_i+sT_i\), \(s=(\alpha\lambda)^2\), with \(T_i\) from (6) of the three-point theorem. Conditional on \(a\), its drift \(T_i\) is Gaussian with standard deviation at least \(c\tanh'(a_i)\). Indeed the noise covariance in (5) is positive definite, \(P_{ii}=1\), and \(R_i>0\). The conditional density bound therefore gives
\[
 \Pr(|a_i+sT_i|\le2\lambda)
 \le C\lambda s^{-1}\mathbb E[\cosh^2(a_i)]=O_{h_{\rm in}}(\lambda^{-1}).
\]
The empirical fraction obeys the corresponding width-limit bound, since the endpoints have zero probability. The same good-row freezing estimate as above yields \(\max_{k,i}\|q_{k,i}-q_{2,i}\|_n=O(\lambda^{-1/2})\) throughout the stopped path. Here and below the stated bounds are in the width limit at each finite list; arbitrarily small finite-width slack is available.

Use upper margin of order \(\lambda^{2-1/10}\). The squared time-maximal estimate now excludes a fraction
\(O(\lambda^{-1/2}(1+T)^4\lambda^{2/10})=O(\lambda^{-0.26})\) at this margin for \(W_0(q_{k,i}-q_{2,i})\). The \(W_0 q_{2,i}\) term excludes only \(O(\lambda^{-3.8})\). For the trained rank-three term the overlaps remain bounded below at step two for large scale, and their changes are \(O(\lambda^{-1/2})\), in absolute value before multiplication by \(s\). Thus (4) and the positive overlaps give a correctly signed field of at least four times the required margin, except possibly where \(|U|\tanh'(Z_1)\le C_{h_{\rm in}}\lambda^{-1/10}\). Its Gaussian probability is \(O_{h_{\rm in}}(\lambda^{-1/10})\). Indeed on \(j\le\|Z\|_\infty<j+1\), \(j\) a nonnegative integer, the condition implies \(|U|\le C e^{2j}\lambda^{-1/10}\). Holding \(Z_2,Z_3\) fixed, the derivative \(\partial U/\partial Z_1=l_1\tanh'(Z_1)\) is at least \(c e^{-2j}\). The permitted slice has length at most \(C e^{4j}\lambda^{-1/10}\), while the Gaussian density is at most \(C e^{-c j^2}\) and the other two coordinates range over area at most \(4(j+1)^2\). Summation proves the bound. The trained overlaps can be bounded below using their values at each finite scale, so no convergence rate for the overlaps is assumed.

On the retained upper rows the already-saturated portion of the later middle updates is bounded by \(C\lambda^2(1+T)^2\exp(-c\lambda^{1.9})\) throughout. Induction closes, giving \(\max_{k,i}\|v_{k,i}-\sigma\|_n=O(\lambda^{-1/20})\) up to and including a putative exit. The readout norm bound then gives \(|f_{k,i}/\lambda-b_k|\le C(1+T)\lambda^{-1/20}=O(\lambda^{-1/25})\). Before exit the readout recurrence is
\[
 b_{k+1}=(1-2h_k)b_k+2h_k\,[1+O(\lambda^{-1/25})].
\]
Here the comparison of \(\langle v_{k,i},\sigma\rangle_n\) with 1 is multiplied only by the bounded pre-exit scaled residual. All weights in this recurrence are nonnegative and sum to one. In particular \(|b_k|\le 2+o(1)\) and the exit cannot occur. After a third step of size \(1/2\), \(b_k=1+O(\lambda^{-1/25})\) at every later node, proving the first assertion. For any other admissible list the scaled prediction is within \(O(\lambda^{-1/25})\) of a common scalar at every node. Orthogonal projection of \(l\) on the constants has squared relative residual \(1/7\), proving the lower bound for general \(h_{\rm in}\). In particular no choice of finer post-checkpoint steps can beat 10% relative loss in this physical window for sufficiently large scales. This includes constant-step training from initialization at any prespecified \(h_{\rm in}\) in the stated interval.
