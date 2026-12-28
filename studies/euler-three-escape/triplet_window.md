# A finite-window test for population fitting on the original triplet

Take unit inputs \(x_1=e_1,\ x_2=e_2,\ x_3=(3e_1+4e_2)/5\), and let the target vector be \(y=(3,4,-5)^\top\). Both hidden layers use tanh. Write \(X=[x_1,x_2,x_3]\), \(H=\tanh(AX)\), \(V=\tanh(WH)\), and \(f=V^\top w/n\). Initially the entries of \(A,W\) are independent centered Gaussians with variances \(1,1/n\), respectively, and \(w=0\). Use unhalved mean square loss \(E=\|r\|_2^2/3\), where \(r=y-f\), and simultaneous gradient steps of physical size \(h\) in the metric \(\|\Delta A\|_F^2/n+\|\Delta W\|_F^2+\|\Delta w\|_2^2/n\). Thus the updates are \(\Delta\theta=(2h/3)J^*r\) with \(J=Df\) and its metric adjoint. Every population node below is the separate width limit at fixed \(h,k\).

For sample \(i\) put \(b_i=w\odot(1-V_i^2)\), where \(V_i\) is column \(i\) of \(V\). The readout Gram \(G\) and the readout-plus-middle tangent \(U\) are
\[
 G=V^\top V/n,\qquad U=G+(H^\top H/n)\odot(b^\top b/n).
\]
Here \(b\) has columns \(b_i\) and \(\odot\) denotes entrywise multiplication. The additional term measures how much the trainable middle layer can change each combination of the three predictions. Both matrices have fixed-size population descriptions by Gaussian conditioning. There are two independently sufficient routes below.

### One measured state suffices

**Entrance theorem.** At an arbitrary trained node let \(d=\|r\|_2\), choose \(B\ge\|W\|_{\rm op}\), and write \(\mu=\sqrt{\lambda_{\min}(G)}\). For bounded entry readout supremum, the strict inequality
\[
 \boxed{\quad d\,\sqrt{3+2B^2}<\mu^2\quad}                                      \tag{1}
\]
guarantees exponential fitting for all sufficiently small subsequent constant steps. The constants are width-independent given common bounds on the entry norms, \(d\), and a strict uniform margin (and uniform positive \(\mu\)). There is no prescribed small-readout threshold or required measurement of a high backward-field moment. The step ceiling itself can depend on the readout bound. Zero residual stays zero. Compared to the [earlier full-Jacobian test](original_certificate.md), the distinction is that changes in the readout consume loss but cannot move the readout features; we only charge movement of the two hidden layers against a loss budget.

Here is a proof accounting for discrete Euler and possible concentration of individual lower backward coordinates. Denote \(L=\sqrt{3+2B^2}\). Choose \(0<S<\mu/L\) such that \(2\mu S-LS^2>d\), and put \(m=\mu-LS>0\). Write the raw update as \(\delta J^*e\) where \(e=r/\|r\|\), \(\delta=(2h/3)\|r\|\). Stop at small residual \(\varepsilon_0>0\) or first accumulated \(\Gamma=\sum\delta\ge\Gamma_*\), with \(\Gamma_*>4(d+1)/m^2\). Through this stopped prefix the readout supremum and the middle operator norm are bounded in terms of their starting bounds and \(\Gamma_*+1\), directly from the rank-one updates. A step overshoots by at most one for sufficiently small \(h\), since all departing quantities are bounded. Choose \(\varepsilon_0\) small enough that the existing [terminal fitting theorem](scale_capture.md) applies at those enlarged bounds. This choice is independent of width. Above that threshold \(\delta\ge2h\varepsilon_0/3\), so the stopped prefix is finite with uniformly bounded physical duration.

Use the fixed lower-row projection from the [projected segment proof](scale_capture.md) over the entire stopped prefix. That proof uses a unit cumulative interval only to keep uniform norm and increment bounds. The same bounds on any fixed \(\Gamma_*+1\) follow by summing the increments for \(w,W,H,V,b,c_i=W^\top b_i\). A cutoff \(R\) excludes all lower indices on which any \(|c_i|\) exceeds \(R\) on any departing node. The RMS of the componentwise maxima is bounded by initial RMS plus total variation in RMS. Thus the excluded fraction is \(O(R^{-2})\). Let \(P\) keep the other indices and \(Q(A,W,w)=(PA,WP,w)\). Evaluate \(f^P=f(Q\theta)\) along the actual iterates. Its residual differs from \(r\) by \(O(R^{-1})\) and its derivative \(J_P=D(f\circ Q)\) satisfies
\[
 \|J_P^*-QJ^*\|_{\rm op}=O(R^{-1}),\qquad
 \Delta f^P=\delta J_PQJ^*e+O(R\delta^2).
\]
These follow by the projected Taylor expansion in the cited proof. The retained preactivation increment is \(O(R\delta)\) pointwise and \(O(\delta)\) in RMS. The upper Taylor remainder pairs with a bounded readout. These estimates hold for partial final steps along the raw line segment as well. Constants in this paragraph can depend on \(\Gamma_*\) and the entry bounds.

Record only the hidden projected arc length \(u\), whose increment on a step is \(\delta\|(QJ^*e)_{\rm hidden}\|\). The readout singular value at projected states with length \(u\) is at least \(\mu-O(R^{-1})-Lu\). Indeed projection at entry changes \(V/\sqrt n\) by \(O(R^{-1})\) in Frobenius norm. From entry to a later projected state, expand the upper preactivation difference as
\[
 (W'-W)PH'+WP(H'-H).
\]
The corresponding normalized Frobenius norms are bounded by \(\sqrt3\|(W'-W)P\|_F\) and \(B\sqrt2\|P(A'-A)\|_F/\sqrt n\). The second bound uses \(\lambda_{\max}(XX^\top)=2\). Tanh contraction and Cauchy–Schwarz give \(Lu\). Only the entry value of \(B\) is used in this calculation.

On departing nodes \(\|r\|\ge\varepsilon_0\), so the directions of the true and projected residual differ by \(O(1/(R\varepsilon_0))\). The norm expansion for the projected residual then gives a drop of at least
\[
 \delta\big[\|J_P^*e\|^2-\xi\big],\qquad
 \xi=O_{\varepsilon_0,\Gamma_*}(R^{-1}+Rh+h).
\]
This uses \(\|\Delta f^P\|=O(\delta)\), so the squared-norm Taylor remainder for the residual norm is \(O(\delta^2/\varepsilon_0)\). The readout part of \(J_P^*e\) has norm at least the projected readout singular value. The square of the total norm is therefore at least twice that singular value times \(\|(J_P^*e)_{\rm hidden}\|\), by the arithmetic–geometric mean inequality. The latter hidden norm differs from the one used for \(u\) by \(O(R^{-1})\). Until \(u=S\), summing the projected residual drops and converting the two endpoints back to the actual residual bounds the total drop from below by
\[
 \int_0^u 2(\mu-Lv)\,dv-o(1).
\]
The left-endpoint sum dominates this integral. The error is arbitrarily small by choosing \(R\) large, then \(h\) small, since \(\Gamma\le\Gamma_*+1\). At a first contact with \(S\) include the appropriate partial final step. This contact contradicts \(2\mu S-LS^2>d\). Throughout the prefix the total squared gradient in direction \(e\) is independently at least \((m-O(R^{-1}))^2\) at the projected states. Consequently \(\Gamma\) cannot reach \(\Gamma_*\) before small residual either, even if all hidden velocities become zero. The small-residual exit invokes the terminal theorem. Strict common bounds make all choices uniform, and the finite-program theorem transfers a strict population entrance to every separately fixed later node.

### A proof that only requires moderate-precision Gram estimates

Let \(k_T=\lceil T/h\rceil\). On the initialized population program the following pair of finite-horizon inequalities suffices for unconditional fitting at \(s=1\):
\[
 \liminf_{h\downarrow0}
 h\sum_{k=k_4}^{k_{18}-1}\lambda_{\min}(U_k)\ \ge 12.6,\qquad
 \liminf_{h\downarrow0}\lambda_{\min}(G_{k_{18}})\ \ge 0.10 .              \tag{2}
\]
For example, \(U_k\succeq0.9 I\) on the indicated interval would give the first inequality. The simulation test used the more demanding \(G_{k_{18}}\succeq0.25 I\). A direct alternative to (2) is a strict population enclosure \(\|r_{k_{12}}\|\le0.006,\ \lambda_{\min}(G_{k_{12}})\ge0.25\) for all sufficiently small \(h\). Both alternatives refer to programs initialized with their own step \(h\).

To prove the implication, fix \(T\) finite. On \([0,T+1]\) the actual iterates have deterministic width-independent bounds for the readout supremum, residual, middle operator norm, and RMS velocities on an initial event \(\|W_{\rm init}\|_{\rm op}\le8\) of probability tending to one. This follows first from the discrete scalar Grönwall bound \(\|r\|\le\|y\|+\sqrt3\|w\|_\infty\), then from the updates. With one projection over this whole horizon, the same Taylor estimates as above, now without dividing by the residual norm, give on every step
\[
 E^P_{k+1}\le E^P_k-\tfrac49h\,r_k^\top U_k r_k+
                              C_T h(R^{-1}+Rh).
\]
Here \(E^P=\|y-f^P\|^2/3\) differs from \(E\) by \(O_T(1/R)\). In expanding the squared loss, the readout and middle terms are the full squared block gradients up to \(O_T(1/R)\). In particular, the removed middle columns cost \(O_T(1/R)\) in the Frobenius norm of the normalized gradient since the deleted lower features have bounded entries. The linear retained lower term is a nonnegative squared gradient. This establishes the inequality for arbitrary input residual directions.

First, retaining just the middle square and using \(\|\Delta W/h\|_F^2=(4/9)r^\top(U-G)r\), one obtains by summation and Cauchy–Schwarz
\[
 \|W_{k_T}-W_{\rm init}\|_F\le\sqrt{T\,50/3}+o(1),\qquad
 E_{k_4}\le 50/3+o(1).
\]
The little-oh here and below is uniform on the initial event as \(h\downarrow0\); take \(R=h^{-1/2}\). The deterministic event is used only for the initial norm. The trained Frobenius displacement is itself a finite-program observable at fixed \(h,k\), being the norm of a finite sum of rank-one increments. Second, on the test interval the displayed loss inequality implies
\[
 E^P_{k+1}\le\big(1-\tfrac43 h\lambda_{\min}(U_k)\big)E^P_k+
                              C_T h(R^{-1}+Rh).
\]
The factors are in \([0,1]\) for sufficiently small \(h\) by the uniform finite-horizon bounds. At fixed \(h\) the finitely many empirical Gram eigenvalues converge jointly to their deterministic population values; the projected loss need not be a population observable, since the two actual endpoint losses differ from the projected ones by \(O_T(1/R)\). Iterating, passing to the fixed-program limit, and then using (2) gives
\[
 \limsup_{h\downarrow0}\|r_{k_{18}}\|\le \sqrt{50}\,\exp[-(2/3)12.6]
 <0.00160 .
\]
At time 18 we may take \(B=26\) since \(8+\sqrt{300}<26\); at time 12 we may take \(B=22.2\). Thus the right residual thresholds in (1) exceed \(0.10/\sqrt{3+2(26)^2}>0.00271\) and \(0.25/\sqrt{3+2(22.2)^2}>0.00794\), respectively. This leaves strict slack in both alternatives, supplies common entry bounds for fine meshes and proves the implication with the original all-later-step quantifiers. Neither alternative requires fitting a limiting flow before applying the discrete theorem.

### Results from direct simulation and Gaussian conditioning

Nine different width, seed and step choices were run through time 18 at widths 512, 1024, 2048 and 4096, then rerun. The smallest eigenvalue of \(U_k\) at **every** tested Euler node from physical time 4 to 18 was at least 1.1952. The endpoint smallest eigenvalue of \(G\) was between 0.2905 and 0.3307. At time 12 residual norms were between 0.000557 and 0.000765, while the matched frozen-feature network retained 80.8%–84.4% of initial loss. The first sampled passes of (1), using \(8+\|W-W_{\rm init}\|_F\), occurred between times 8.04 and 8.28. The earlier full-Jacobian numerical radius search first passed between 16.20 and 16.56. These are floating-point evaluations on realized states. The theorem allows a further decrease of the future step at entry.

Two tests distinguish the source of difficulty. In every run the weakest readout eigenvalue decreased after an earlier maximum, by 0.0436–0.0694 from peak to endpoint, even as the remaining loss became small. At width 4096 the maximum was 0.3574 and the terminal value was 0.2906. Monotone growth fails as a necessary diagnostic for these realized trajectories. The normalized residual overlap with the initial target fell to about 0.80. Exact collinearity is already excluded by the initialized population Gram: its positive off-diagonals \(\kappa(3/5),\kappa(4/5)\) obey \(\kappa(3/5)/(3/5)<\kappa(4/5)/(4/5)\), by the strictly positive cubic and nonnegative higher odd Hermite coefficients. Thus the first two coordinate ratios of the initial gain disagree. The negative finding on monotonicity is empirical; this rotation at the first step is exact.

At the second node, conditioning on the initial forward products and their transpose reuse gives an exact Gaussian reference for the first feature change. For unit label direction \(y/\sqrt{50}\), \(h=0.03\), cubature estimates the change of the readout Gram in this direction at \(0.00004774\); the measured paired change at width 4096 was \(0.00004819\). Omitting the transpose response loses a strictly positive term at order \(h^2\), roughly 44% of the leading gain by Gaussian integration. This is a structural failure of that closure already in the population equations. [Exact program, coefficients and numerical integration](triplet_two_steps.md)

Comparing raw parameter tubes has a different problem. At \(n=1024\), seed 51, the actual training-metric distances at time 12 for the paired steps \(0.12/0.06,\ 0.06/0.03,\ 0.03/0.015\) were 0.2250, 0.1509 and 0.0622. Corresponding prediction distances were \(9.18\,10^{-5},3.73\,10^{-5},2.17\,10^{-5}\). For a reference endpoint of residual \(d\), singular value \(\mu\) and entry matrix bound \(B\), a sufficient raw-state radius for the time-12 test is
\[
 \min\left\{\frac{\mu-0.5}{L},\
 \frac{0.006-d}{\sqrt{3+\|w\|_{2,n}^2 L^2}}\right\},\qquad L=\sqrt{3+2B^2},
\]
where \(\|w\|_{2,n}=\|w\|_2/\sqrt n\). The two-state feature comparison above and expansion of the readout using the new bounded features give this formula. Its values were all about \(5.2\,10^{-5}\), outside the observed raw-state distances by factors exceeding 1,100. Even summing just the norms of the local one-step/two-half-step defects along the coarse trajectory gave 0.2327, 0.1163 and 0.0581. On these meshes an isotropic enclosure centered at the coarse trajectory with this sufficient radius cannot contain even the computed half-step endpoint. This leaves open directional enclosure, higher-order reference curves and direct Gram validation.

[All nine runs and replay checks](../../data/generated/euler-three-escape/triplet-wide-replay/summary.csv) · [Loss and Gram trajectories](../../data/generated/euler-three-escape/triplet-wide-replay/trajectory.pdf) · [Paired local and endpoint errors](../../data/generated/euler-three-escape/triplet-wide-1/mesh.csv)

### An earlier trained state as a witness for later progress

A test that modifies training can give nearly identical fitted outputs even if it misses the geometry. On three paired runs we retained three forward and three reverse directions of the initial middle matrix, with the exact learned rank increments. This gave time-12 prediction errors below \(5.88\,10^{-5}\), yet the worst prediction differences up to time 18 were 0.135–0.223. On the window the sum of the local one-sided matrix errors, \(h\sum[-\lambda_{\min}(U^{\rm actual}_k-U^{\rm approx}_k)]_+\), was 3.14–7.31. Allowing adaptive RMS projection thresholds of 0.02 and 0.005 needed respectively 32–34 and 50–54 forward directions, and 72–82 and 97–126 reverse directions. The small endpoint prediction error alone gives no reliable bound on these intermediate contractions. [Paired raw measurements](../../data/generated/euler-three-escape/triplet-history-1/gram-pair-1024-51-0.03.csv)

Instead, train the original network exactly. Fix a space of lower-row observables and a space of upper-row observables. Their orthogonal projections in normalized row inner product are denoted by \(P,Q\). Form
\[
 G^w=V^\top Q V/n,\qquad
 U^w=G^w+(H^\top P H/n)\odot(b^\top Qb/n).
\]
In the width limit, normalized row inner products become expectations on their respective row spaces. At every node \(G^w\preceq G\) and \(U^w\preceq U\). For the middle term, its three columns before taking a Gram are the tensor products \(b_i\otimes H_i\) in the product of the normalized row spaces. Their projections are \((Qb_i)\otimes(PH_i)\). Orthogonal projection decreases squared norm for every linear combination of the three columns. Thus every large unobserved component is allowed. Projections are used exclusively for measuring actual trajectories.

For the lower space we tried linear functions and odd polynomials of degree at most three in the two initial first-layer Gaussian coordinates and the three Gaussian innovations from the [first transpose call](triplet_two_steps.md). For the upper space the roots are the three initial upper preactivations. We then added the three lower features and the three upper features and three upper backward fields from the single node nearest physical time 2.4. We used the same actual trajectories for all three choices. The measured dimensions for lower/upper were 5/3, 40/13 and 43/19 respectively.

| Observable space | Integrated smallest eigenvalue of \(U^w\) from 4 to 18 | Smallest eigenvalue of \(G^w\) at 18 | Joint fitting-test ratio |
|---|---:|---:|---:|
| Linear initialization observables | 7.58–7.97 | 0.125–0.162 | 0.080–0.126 |
| Cubic initialization observables | 9.57–10.15 | 0.148–0.187 | 0.356–0.623 |
| Cubics plus the time-2.4 fields | 15.07–15.72 | 0.257–0.289 | 25.59–35.00 |

The table covers four width/seed/step combinations, 1024/51/0.12, 1024/51/0.03, 2048/117/0.03 and 4096/51/0.03. The ratio is \(v\exp(2a/3)/(\sqrt{50}\sqrt{3+2(26)^2})\), with \(a\) the integrated gain and \(v\) the endpoint readout eigenvalue. A population lower limit strictly above one suffices by the same proof as (2). Both initial-only tests miss this combined threshold even allowing the trade between the two quantities. With the extra snapshot the pointwise lowest observed \(U^w\) eigenvalue over all four runs was 1.06285, and hence exceeded the candidate floor 0.9 even at its weakest node. The evidence identifies *when* useful directions have already formed. It does not establish that a particular observable space is necessary. [Width-4096 measurements](../../data/generated/euler-three-escape/triplet-history-1/witness-4096-51-0.03.csv)

A route to a certified lower bound uses raw mixed moments. For a column of witness functions \(p\) and a column of three actual fields \(F\), write \(M=\mathbb E[pp^\top]\) and \(C=\mathbb E[pF^\top]\). The rank-stable matrix \(C^\top(M+\rho I)^{-1}C\), for any fixed \(\rho>0\), is positive semidefinite and at most the projected Gram. Indeed \(C\) vanishes in the null directions of \(M\), and on its range the ridge inverse is at most its ordinary inverse. Alternatively the inequality \(\mathbb E[(F-T^\top p)(F-T^\top p)^\top]\succeq0\) provides a lower bound for a fixed coefficient matrix \(T\) without inversion. Such a bound may be indefinite, so apply it directly to the full middle tensor-product columns before adding the readout bound. The unregularized table uses sample SVDs only to identify projections; a uniform population proof must bound actual moments in specified coordinates, including any chosen regularization. One may take raw lower roots \((A_0,H_0,W_0^\top b^0)\), where \(b^0_i=(y^\top V_0)(1-V_{0,i}^2)\) at each upper row, to include the innovation bank without inverting the empirical lower feature Gram. Its linear and cubic polynomial span contains the one used in the test.

For an orthonormal witness basis, assemble a three-column matrix from the upper feature coefficient columns and the tensor products of lower feature and upper backward coefficient columns in a direct sum. Its smallest singular value is \(\sqrt{\lambda_{\min}(U^w)}\). An operator-norm enclosure for this matrix therefore controls the least singular value directly. As a scale comparison, the observed worst singular-value margins above \(\sqrt{0.9}\) on the window and above \(\sqrt{0.10}\) in the endpoint readout were 0.0822 and 0.1908. They quantify the error an eventual *population* reference with the same margins could tolerate. The data alone supply no transfer of these margins across widths or meshes.

### Six directions at one snapshot give a smaller test

The preceding comparison prompted an ablation at the same times, widths and step sizes. Discard all polynomial witnesses. At the node nearest \(2.4/h\), save three readout feature columns \(V_{*,i}\) and three middle-gradient columns \(b_{*,i}\otimes H_{*,i}\). These are the gradients of the three individual predictions, before multiplying them by the residual. A tensor product here has the inner product of its factors multiplied. Use \(\langle u,v\rangle=n^{-1}u^\top v\) on rows, or the corresponding row-law expectation in the population.

Define the overlap matrices with current columns by
\[
 C_V(i,j)=\langle V_{*,i},V_j\rangle,\qquad
 C_M(i,j)=\langle b_{*,i},b_j\rangle\langle H_{*,i},H_j\rangle.
\]
Write \(S_V,S_M\) for their values at the snapshot. With \(\rho=0.001\) fixed, put
\[
 R=C_V^\top(S_V+\rho I)^{-1}C_V,\qquad
 D=R+C_M^\top(S_M+\rho I)^{-1}C_M .
\]
The ridge argument proves \(R\preceq G\), \(D\preceq U\) for every width and on every separately fixed Gaussian population program, including rank-deficient snapshots. As a result (2) still implies fitting if \(U,G\) on its left are replaced by \(D,R\). All contractions in these two lower bounds use only overlaps between the same snapshot and the actual current fields. The rest of the Gaussian conditioning history is still present in the evolution that generates those fields.

| Width | Seed | Step | Smallest window eigenvalue of \(D\) | Integrated eigenvalue | Endpoint eigenvalue of \(R\) |
|---:|---:|---:|---:|---:|---:|
| 1024 | 51 | .03 | 1.0368 | 14.7812 | .2594 |
| 1024 | 51 | .12 | 1.0005 | 14.2086 | .2580 |
| 2048 | 117 | .03 | 1.0305 | 14.7055 | .2352 |
| 4096 | 51 | .03 | 1.0502 | 14.9717 | .2296 |

For reference, an integrated value of 12.6 together with an endpoint value of .10 suffices in the small-step population lower limits. Regressing on only the six actual columns at 2.4 passes both tests in every finite-width trial. At width 4096 the residual norm at time 2.4 was still 4.2797, starting from \(\sqrt{50}\). These directions appeared while most of the initial residual norm was still present. The larger upper/lower snapshot spans and the unregularized comparison are in the [complete numerical results](../../data/generated/euler-three-escape/triplet-anchor/summary.csv). All nodes in each finite-width comparison were also checked for the matrix lower-bound order.

An elementary time estimate explains one aspect of certifiability. For all sufficiently small steps and on the bounded initial middle-norm event, all \(H_i,V_i,b_i\) have bounded normalized norm and consecutive increments of normalized norm at most \(C_T h\) on any fixed physical interval \([0,T]\). This follows from the finite-horizon norm estimates in the proof of (2), without bounding the largest individual lower backward coordinate. For a fixed snapshot on each trajectory, Cauchy–Schwarz gives \(O_T(h)\) single-step changes in every overlap. The two fixed snapshot inverses have operator norm at most \(1/\rho\). The matrix \(D\) and its least eigenvalue therefore vary by at most \(C_{T,\rho}h\) per step, uniformly in width. These bounds transfer to every fixed finite program. Thus a population enclosure of the overlaps on a physical-time grid, uniform in the training step and with adequate margins including interpolation error, could certify the integral. This time regularity alone does not compare two independently evolved step sizes. Taking the eigenvalue after time averaging would generally give the wrong inequality.

### An inverse-free sufficient inequality

There is a simpler version on exactly the same six directions. For each of the two blocks, replace its projected Gram by \(C+C^\top-S\). The true block Gram minus this matrix is the Gram of the three differences between the current and the snapshot gradient columns, so it is positive semidefinite. Write
\[
 L_V=C_V+C_V^\top-S_V,\qquad
 L=L_V+C_M+C_M^\top-S_M .
\]
Only three ordinary \(3\times3\) arrays of cross moments vary with time (upper features, lower features and upper backward fields). This test uses their actual values and never inverts a matrix. Negative eigenvalues of the lower bounds are allowed; using their signed values for the integral is conservative.

The following elementary improvement in the canonical starting bound makes the criterion especially easy to state. With probability tending to one the initial Gaussian \(W\) has operator norm at most 4. Indeed a quarter-net of the unit sphere of cardinality at most \(9^n\) is obtained by the usual disjoint-ball packing argument. For each unit vector \(u\), the variable \(n\|W u\|^2\) has the chi-square law with \(n\) degrees of freedom. Its exponential moment \((1-2t)^{-n/2}\), optimized over \(t>0\), gives \(\Pr(\|Wu\|>3)\le \exp[-n(8-\log9)/2]\). Union over the net gives exponential decay, since \((8-\log9)/2>\log9\). Approximating the maximizing unit vector by a net point then yields \(\|W\|_{\rm op}\le3/(1-1/4)=4\). The energy bound above therefore permits \(B=21.4\) at time 18 because \(4+\sqrt{300}<21.4\).

**Sufficient conjecture on the original initialized trajectory at scale one.** In the width-first population programs, with the snapshot nearest time 2.4, it suffices to prove
\[
 \liminf_{h\downarrow0} h\sum_{k=k_4}^{k_{18}-1}\lambda_{\min}(L_k)\ \ge 10.5,
 \qquad
 \liminf_{h\downarrow0}\lambda_{\min}(L_{V,k_{18}})\ \ge .20 .              \tag{3}
\]
Indeed the true integrated gain is at least the first quantity and the true endpoint readout Gram dominates the second. The preceding finite-window estimate gives \(\limsup\|r_{k_{18}}\|\le\sqrt{50}\,e^{-7}<0.00645\), while \(.20/\sqrt{3+2(21.4)^2}>0.00659\). The strict margin in (1) now gives width-independent exponential fitting for every sufficiently small step after entry, including continuation with the same step. For each accuracy this supplies a common fitting time for all such steps.

On the four trajectories in the preceding table, in the same order, the signed integrated eigenvalues were 11.3668, 10.7468, 11.0526 and 11.4934. The respective endpoint eigenvalues were .2504, .2459, .2242 and .2197. A pointwise floor of .75 is *unnecessary*; the .12 trajectory fell to .7354 and still cleared the integrated target. All four also passed the joint ratio using the original, looser bound of 26. None reached integrated value 12.6 using this inverse-free test. The stronger regularized projection provides a fallback if the simpler form is too close to its threshold in the actual population. All these lower bounds use the original training dynamics and the same prespecified checkpoint; the inequalities (3) are targets informed by the experiment. [All measured inverse-free margins](../../data/generated/euler-three-escape/triplet-anchor-replay/identity.csv)

### What remains open

Neither high width nor numerical integration provides a certified uniform population lower bound in (2) or (3). Each matrix entry is a normalized contraction of a fixed finite tensor program, but the number of steps to time 18 grows as \(h\) decreases. A proof still needs an enclosure that controls the Gaussian response history over this finite physical interval or a trajectory inequality that supplies the same integrated margin. The [two-step calculation](triplet_two_steps.md) is a rigorous starting point for such an enclosure; it supplies no error bound at later physical times.
