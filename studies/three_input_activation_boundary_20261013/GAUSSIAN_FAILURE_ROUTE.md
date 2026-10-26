# Gaussian attraction route: exact landscape witness and unresolved basin bound

This route does **not** establish the requested Gaussian-initialized failure or subexponential fitting theorem. It establishes an admissible analytic activation pair with a positive initial population feature-Gram gap, finite-parameter representability, almost-sure initial strict loss decrease and motion in both hidden layers, and explicit positive-loss local minima. The missing implication is attraction to one of those minima with probability bounded away from zero as width tends to infinity. A fixed favorable initialization neighborhood does not establish that implication.

The scientific inputs were the scoped assignment and `docs/notation.qmd`. No experiments, external retrieval, other studies, or Git operations were used.

## Contract and exact flow

There are three fixed inputs, collected as columns of \(X\in\mathbb R^{d\times3}\), and fixed labels \(y\in\mathbb R^3\). For width \(n\), the trainable parameters are \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). The assignment's forward pass and loss are

\[
Q=AX,\qquad U=\phi_1(Q),\qquad Z=WU,\qquad H=\phi_2(Z),
\qquad f=H^\top w/n,\qquad r=f-y,\qquad
\mathcal L=\|r\|_2^2/3.
\]

Activations act entrywise. The letters \(U,H\) retain the assignment's finite matrix notation; they do not denote population random variables in the formulas below. The absence of \(1/\sqrt d\) in \(AX\) also follows the assignment. Initial entries of \(A\) are independent standard Gaussians, those of \(W\) are independent \(N(0,1/n)\), the two matrices are independent, and \(w(0)=0\) exactly. Mobilities are \((n,1,n)\).

For sample \(a\), define the backward vectors

\[
D_a=w\odot\phi_2'(Z_a),\qquad
B_a=\phi_1'(Q_a)\odot W^\top D_a.
\]

Differentiating the loss and applying the specified mobilities gives

\[
\begin{aligned}
\dot w&=-\frac23Hr,\\
\dot W&=-\frac{2}{3n}\sum_{a=1}^3r_aD_aU_a^\top,\\
\dot A&=-\frac23\sum_{a=1}^3r_aB_ax_a^\top.
\end{aligned}
\]

In particular,

\[
\dot f=-\frac23Kr,
\qquad
K_{ab}=\frac{H_a^\top H_b}{n}
+\frac{(U_a^\top U_b)(D_a^\top D_b)}{n^2}
+\frac{x_a^\top x_b}{n}B_a^\top B_b,
\qquad
\dot{\mathcal L}=-\frac49r^\top Kr.
\]

Every summand of \(K\) is a Gram matrix. For example, the middle term is the Gram of \(D_aU_a^\top/n\) under the Frobenius inner product. Thus \(K\) is positive semidefinite and \(K\succeq H^\top H/n\). Another useful identity is

\[
\frac{d}{dt}\frac{\|w\|_2^2}{n}
=-\frac43 f^\top r
=\frac43(y^\top f-\|f\|_2^2).
\]

At the specified zero-readout initialization, \(\dot A(0)=\dot W(0)=0\). This does not imply frozen hidden features: their first potentially nonzero motion occurs at second order. With a subscript \(0\) denoting initialization,

\[
\begin{aligned}
\dot w_0&=\frac23H_0y,\\
\ddot W_0&=\frac{4}{9n}
\bigl[((H_0y)\mathbf1^\top)\odot\phi_2'(Z_0)\bigr]
\operatorname{diag}(y)U_0^\top,\\
\ddot A_0&=\frac49
\left\{\phi_1'(Q_0)\odot
W_0^\top\bigl[((H_0y)\mathbf1^\top)\odot\phi_2'(Z_0)\bigr]\right\}
\operatorname{diag}(y)X^\top.
\end{aligned}
\]

Here \(\mathbf1\in\mathbb R^3\) is the vector of ones. Consequently

\[
\ddot U_0=\phi_1'(Q_0)\odot(\ddot A_0X),\qquad
\ddot H_0=\phi_2'(Z_0)\odot(\ddot W_0U_0+W_0\ddot U_0).
\]

## An explicit analytic landscape witness

Take \(d=3\), \(x_a=e_a\),

\[
\phi_1(z)=\phi_2(z)=2+\sin z,
\qquad y=(4,1,1)^\top.
\]

The inputs are unit vectors with no equal or opposite pairs. Both activations are nonlinear, real analytic, and bounded on the real line. On every fixed complex strip \(|\operatorname{Im}z|\le\rho\), the activation and each derivative are bounded uniformly in \(\operatorname{Re}z\); indeed the derivatives cycle between \(\pm\sin z\) and \(\pm\cos z\). This is stronger than the requested real \(C^\infty\) regularity and at-most-linear growth.

### Positive initial population Gram gap

Let \(g\sim N(0,1)\) and define

\[
v=\mathbb E\sin^2g=\frac{1-e^{-2}}2>0,
\qquad s=4+v.
\]

The three coordinates of each initial first-layer preactivation row are independent standard Gaussians. The first-feature second-moment matrix is therefore

\[
\mathbb E[U_{i,:}^\top U_{i,:}]=4\mathbf1\mathbf1^\top+vI_3.
\]

Conditional on \(U_0\), the rows of \(Z_0=W_0U_0\) are independent centered Gaussian vectors with covariance \(U_0^\top U_0/n\). The latter covariance converges in probability to the displayed positive-definite matrix, by the ordinary law of large numbers applied to its nine bounded entries.

For a centered Gaussian vector with diagonal covariance \(s\) and off-diagonal covariance \(4\), symmetry gives \(\mathbb E\sin Z_a=0\). The identity \(2\sin u\sin v=\cos(u-v)-\cos(u+v)\), together with \(\mathbb E\cos N(0,\sigma^2)=e^{-\sigma^2/2}\), gives

\[
\mathbb E\sin Z_a\sin Z_b=
\begin{cases}
(1-e^{-2s})/2,&a=b,\\
e^{-s}\sinh4,&a\ne b.
\end{cases}
\]

Thus the initial population \(H\)-Gram matrix has diagonal \(4+e^{-s}\sinh s\), off-diagonal \(4+e^{-s}\sinh4\), and smallest eigenvalue

\[
\lambda_{\min}
=e^{-s}(\sinh s-\sinh4)>0.
\]

The normalized finite Gram converges to this matrix in probability. To verify the remaining sampling step, each conditional row product \(H_{ia}H_{ib}\) is bounded by nine, so its conditional sample-mean variance is at most \(81/n\). The conditional expectation is a continuous function of the covariance, as follows either from the explicit Gaussian cosine formulas or bounded convergence.

### Finite-parameter representability

At width three let

\[
V=\begin{pmatrix}3&1&1\\1&3&1\\1&1&3\end{pmatrix}
=2I_3+\mathbf1\mathbf1^\top.
\]

Choose \(A\) with diagonal entries \(\pi/2\) and off-diagonal entries \(-\pi/2\). Then \(U=V\). Choose \(Z\) with the same diagonal and off-diagonal entries and set \(W=ZV^{-1}\). This realizes \(H=V\). Since

\[
V^{-1}=\frac12I_3-\frac1{10}\mathbf1\mathbf1^\top,
\]

the finite readout

\[
w=3V^{-1}y=(21/5,-3/10,-3/10)^\top
\]

satisfies \(H^\top w/3=y\). Therefore positive loss in the construction below is not a capacity obstruction. The same representation embeds at every width \(n\ge3\): use the first three rows of \(U\) equal to \(V\), choose the first three rows of \(W\) using only those three columns, set the remaining readouts to zero, and scale the first three readouts by \(n/3\).

### Genuine positive-loss local minima

Define

\[
c=(3,1,1)^\top,\qquad
f_*=\frac{14}{11}c,
\qquad r_*=f_*-y=\frac1{11}(-2,3,3)^\top.
\]

Then \(r_*^\top c=0\) and \(\|r_*\|_2^2/3=2/33\). For every vector \(h\in[1,3]^3\),

\[
r_*^\top h=\frac{-2h_1+3h_2+3h_3}{11}\ge0,
\]

with equality only when \(h=c\). Hence every network state with \(w_i\ge0\) satisfies \(r_*^\top f\ge0\). Since \(r_*^\top f_*=0\),

\[
\mathcal L(f)-\mathcal L(f_*)
=\frac23r_*^\top(f-f_*)+\frac13\|f-f_*\|_2^2\ge0.
\]

For each \(n\ge3\), choose a first-feature matrix of rank three, and choose \(W\) so that every second-layer preactivation row equals \((\pi/2,-\pi/2,-\pi/2)\). This is possible because the map \(b\mapsto b^\top U\) from \(\mathbb R^n\) onto \(\mathbb R^3\) is surjective. Set every readout to \(w_i=14/11\). Then every feature row is \(c^\top\), the prediction is \(f_*\), and the loss is \(2/33\).

This is an actual local minimum in the full parameter space. A sufficiently small open parameter neighborhood preserves strict positivity of all readouts, and the preceding inequality holds everywhere in that neighborhood, regardless of changes to either hidden layer. It is generally a non-strict local minimum because redistributing positive readouts without changing their sum preserves the prediction. The hidden gradients vanish because \(\phi_2'(Z)=0\), and the readout gradient vanishes because \(r_*^\top c=0\).

### Initial strict decrease and movement of both hidden layers

At every fixed width \(n\ge3\), the initial matrix \(H_0\) has column rank three almost surely. For completeness, the determinant of its first three rows is a real analytic function of \((A_0,W_0)\). The representability construction above supplies a point at which that determinant is nonzero. A nonzero real analytic function on Euclidean space has a zero set of Lebesgue measure zero; this follows by applying the isolated-zero property in one dimension and induction with Fubini to the first nonzero derivative in the remaining coordinates. The jointly Gaussian initial matrices have a density, so they avoid this zero set almost surely. Consequently

\[
\dot{\mathcal L}(0)=-\frac4{9n}\|H_0y\|_2^2<0
\]

almost surely.

The same argument proves \(\ddot U_0\ne0\) and \(\ddot H_0\ne0\) almost surely. Here is an explicit point showing that a component of each analytic acceleration is not identically zero. Set \(A_0=0\) and \(W_0=\varepsilon I_n\), with \(0<\varepsilon<\pi/4\). Then every entry of \(U_0\) is two, every entry of \(Z_0\) is \(2\varepsilon\), and both \(h=2+\sin(2\varepsilon)\) and \(q=\cos(2\varepsilon)\) are positive. Substitution into the acceleration formulas gives

\[
(\ddot U_0)_{ia}=\frac83\varepsilon hq\,y_a>0,
\qquad
(\ddot W_0)_{ij}=\frac{32hq}{n}>0.
\]

It follows that every entry of \(\ddot W_0U_0+W_0\ddot U_0\) is positive, and multiplication by \(q\) gives \(\ddot H_0\ne0\). Thus both hidden feature matrices move for all sufficiently small positive times almost surely, even though their first time derivatives vanish at initialization.

The flow exists globally in this example. Loss monotonicity bounds \(\|r(t)\|_2\). Since \(H,U\) and both activation derivatives are bounded, \(\|\dot w\|_2\le C\sqrt n\), \(\|\dot W\|_F\le C\|w\|_2/\sqrt n\), and \(\|\dot A\|_F\le C\|W\|_{\mathrm{op}}\|w\|_2\), with constants depending only on the fixed data. Successive integration bounds all parameters on every finite interval, excluding finite-time escape. Therefore \(\mathcal L_\infty\) exists, but this argument does not determine its value from Gaussian initialization.

## Why the Gaussian basin argument remains open

The local-minimum construction proves only that a bad basin is possible in parameter space. The initialization in the assignment lies exactly on the subspace \(w=0\), and its hidden parameters have a Gaussian law whose dimension increases with width. None of the preceding inequalities shows that the trajectory enters the region where all readouts remain positive and all features approach \(c\).

There are two concrete obstructions to a simple saturation proof.

First, the Gaussian initial second-layer preactivation distribution has full support in \(\mathbb R^3\), because its limiting covariance \(4\mathbf1\mathbf1^\top+vI_3\) is positive definite. For any fixed nonempty open neighborhood \(O\) of any undesired feature pattern, the limiting probability \(p\) of \(Z_{i,:}\in O\) is strictly positive. Conditional on \(U_0\), row independence gives

\[
\mathbb P\{Z_{i,:}\notin O\text{ for every }i\mid U_0\}
=(1-p_n(U_0))^n,
\]

where \(p_n(U_0)\to p>0\) in probability. Therefore the unconditional probability that no neuron occupies \(O\) tends to zero. More explicitly, it is at most

\[
\mathbb P\{p_n(U_0)<p/2\}+e^{-np/2}.
\]

Thus making an undesired initial region extremely unlikely by a fixed label magnitude or fixed activation constant still leaves a fixed positive population fraction. Requiring every neuron to start in a favorable fixed region cannot prove the required nonvanishing success probability as \(n\to\infty\).

Second, the opposite extremal feature vector \(d=(1,3,3)^\top\) satisfies

\[
r_*^\top d=16/11>0.
\]

A neuron whose features remain near \(d\) while the residual remains near \(r_*\) has strictly negative readout velocity. For example, continuity supplies neighborhoods on which \(H_{i,:}r\ge8/11\), and throughout such a time interval

\[
\dot w_i\le-16/33.
\]

If the interval is longer than \(33w_i(t_0)/16\), a positive readout crosses zero. Signed readouts are exactly what permits the finite representation of the target. This calculation does not prove that such a persistent neuron exists along the full trained trajectory; it identifies the escape mechanism that a valid attraction proof must exclude or neutralize.

The distinction from a frozen first layer is material. Even if a row has \(\phi_2'(Z_{i,:})=0\) at an instant, its preactivation can move because

\[
\dot Z_{i,:}=\dot W_{i,:}U+W_{i,:}\dot U.
\]

The first term vanishes at a fully critical row, but the second need not. Consequently a critical pattern is not an invariant row state of the requested deep network. One cannot transfer either a favorable saturation argument or an unfavorable persistent-seed argument from a model with frozen \(U\) without controlling this term.

## Claim status and decisive missing step

The analytic pair, initial population gap, finite representation, explicit positive-loss local minima, almost-sure strict initial decrease, and almost-sure motion of both hidden feature matrices are established above. Gaussian attraction to those minima, positive limiting loss with a width-uniform lower probability, and genuine subexponential fitting are all **open in this route**.

The smallest missing implication is a width-uniform dynamical statement about the readout signs and feature patterns: one must show that a Gaussian-initialized trajectory enters an invariant neighborhood of the positive-readout minima, or else quantify a different mechanism that forces a nonzero limiting residual. The full-support calculation rules out proving this by excluding every unfavorable initial neuron. It does not rule out dynamical removal of those neurons or a different construction.

Recommended route status: **blocked at the Gaussian basin bound**, with a complete analytic landscape witness retained. Reopen only with a new invariant controlling the readout sign changes or a mechanism controlling the coupled term \(W\dot U\). A large fixed label, a narrow favorable initialization window, or a stationary-point calculation alone does not close the gap.

## Follow-up: a sign-changing polynomial obstruction to isotropic collapse

After the independent first round, the supervisor authorized within-study cross-pollination and redirected this route toward first-layer collapse and jointly linear activation regions. The statements in this and the following sections are new theoretical deductions under that direction; they do not import another route's unproved conclusions.

The following lemma uses precisely the three-input geometry.

**Lemma.** Let \(x_1,x_2,x_3\) be distinct unit vectors with no opposite pair, and let \(r\in\mathbb R^3\setminus\{0\}\) satisfy \(r_1+r_2+r_3=0\). For every integer \(k\ge1\), the polynomial

\[
P_k(v)=\sum_{a=1}^3r_a(v^\top x_a)^k,
\qquad v\in\mathbb R^d,
\]

is nonzero and takes both positive and negative values.

To prove nonvanishing for odd \(k\), apply the Euclidean Laplacian in \(v\) exactly \((k-1)/2\) times. Since \(\|x_a\|_2=1\), the result is a strictly positive numerical constant times \(v^\top\sum_a r_ax_a\). The three vectors \(x_a\) are affinely independent: otherwise one of them would be a nontrivial convex combination of the other two after normalizing the coefficients of an affine dependence. Strict convexity of the Euclidean unit ball would give that vector norm strictly less than one. Thus \(\sum_a r_a=0\) and \(\sum_a r_ax_a=0\) imply \(r=0\), a contradiction.

For even \(k\), apply the Laplacian \((k-2)/2\) times. Vanishing would imply

\[
\sum_a r_ax_ax_a^\top=0.
\]

The three rank-one matrices \(x_ax_a^\top\) are also affinely independent. To see this, an affine dependence would express one of them as a nontrivial convex combination of the other two. For any vector orthogonal to the first matrix's range, its quadratic form would be zero in that convex combination, forcing it to be orthogonal to the other two ranges. Those ranges would therefore coincide, contradicting the absence of equal or opposite input pairs. This proves nonvanishing for even \(k\) as well.

Finally let \(g\sim N(0,I_d)\). Each scalar \(g^\top x_a\) is standard Gaussian. Hence \(\mathbb E P_k(g)=0\), using the vanishing odd Gaussian moments for odd \(k\) and \(\sum_a r_a=0\) for even \(k\). A nonzero continuous polynomial that were everywhere nonnegative would have strictly positive Gaussian expectation, because the Gaussian law assigns positive mass to every nonempty open set. The same argument excludes an everywhere nonpositive polynomial. This proves the lemma.

Here is its exact implication for an analytic collapse point. Suppose \(A_*=0\), the prediction is \(f_*=s\mathbf1\), and the nonzero residual obeys \(r_*^\top\mathbf1=0\). The residual condition follows from readout stationarity whenever at least one common feature value \(H_{i1}=H_{i2}=H_{i3}\) is nonzero. Keep \(W_*,w_*\) fixed. For \(b\in\mathbb R^n\), define the analytic scalar response

\[
F_b(t)=\frac1n w_*^\top
\phi_2\bigl(W_*\phi_1(tb)\bigr).
\]

If some \(F_b\) is nonconstant near zero, write its first nonconstant Taylor term as \(F_b(t)=s+ct^k+O(t^{k+1})\), with \(c\ne0\) and \(k\ge1\). Under the rank-one perturbation \(A=\varepsilon bv^\top\),

\[
\mathcal L(A,W_*,w_*)-\mathcal L(A_*,W_*,w_*)
=\frac23c\varepsilon^kP_k(v)
+O(\varepsilon^{k+1})+O(\varepsilon^{2k}).
\]

Choose \(v\) so that \(cP_k(v)<0\), using the lemma. For all sufficiently small positive \(\varepsilon\), the loss decreases. Therefore such a collapse point is not a local minimum. This conclusion is conditional on a nonconstant fixed-\((W_*,w_*)\) scalar response and the zero-sum residual; it does not cover exact cancellations making every \(F_b\) constant, a collapse at a nonzero matrix, or a nonanalytic function flat to every order.

In the particularly simple case of a leading quadratic response, the relevant matrix is \(\sum_a r_{*,a}x_ax_a^\top\). It is nonzero by the proof above and has trace zero, so it has both positive and negative eigenvalues. That gives an indefinite Hessian. For higher-order responses the lemma proves failure of local minimality, **not** by itself a zero-measure basin theorem: a separate dynamical argument would still be required to exclude convergence to a degenerate non-minimum.

## Follow-up: an explicit smooth jointly linear bad region

This construction belongs to the broader \(C^\infty\), at-most-linear-growth class. It cannot belong to the non-affine analytic class: a real analytic function equal to the identity on an open interval equals the identity on the entire connected real line.

Fix \(0<\theta<\pi/2\), put \(c=\cos\theta\), \(s=\sin\theta\), and use

\[
x_1=(c,-s)^\top,\qquad x_2=(1,0)^\top,
\qquad x_3=(c,s)^\top,\qquad y=(1,1,1)^\top.
\]

These are three unit inputs with no equal or opposite pair. Fix \(\delta>0\). Define

\[
\rho(t)=\begin{cases}e^{-1/t},&t>0,\\0,&t\le0,\end{cases}
\qquad
\chi(t)=\frac{\rho(t)}{\rho(t)+\rho(1-t)},
\qquad \phi(t)=t\chi(t/\delta),
\]

and take \(\phi_1=\phi_2=\phi\). The denominator in \(\chi\) is everywhere positive. The function \(\phi\) is \(C^\infty\), vanishes for \(t\le0\), and equals \(t\) for \(t\ge\delta\). It is nonlinear, has at most linear growth, and has bounded derivatives of every positive order. Its second and higher derivatives have compact support in \([0,\delta]\).

On the open parameter region where all entries of \(AX\) and \(WAX\) exceed \(\delta\), both activations are exactly linear on the training data. Consequently

\[
f=X^\top A^\top W^\top w/n\in\operatorname{range}(X^\top).
\]

The least-squares fit in that two-dimensional prediction subspace has no antisymmetric component and equals

\[
f_*=\beta(c,1,c)^\top,
\qquad \beta=\frac{2c+1}{2c^2+1}.
\]

Indeed the other basis vector of \(\operatorname{range}(X^\top)\) is \((-s,0,s)^\top\), which is orthogonal both to \(y\) and to \((c,1,c)^\top\). Direct substitution gives

\[
r_*=rac{1-c}{2c^2+1}(-1,2c,-1)^\top,
\qquad Xr_*=0,
\qquad \mathcal L(f_*)=
\frac{2(1-c)^2}{3(2c^2+1)}>0.
\]

The corresponding local minima exist at every width. Choose every row of \(A\) equal to \((K,0)\), with \(Kc>\delta\). Choose \(W\) with every row sum equal to \(S>0\), with \(SKc>\delta\), and set each readout to \(\beta/(SK)\). This realizes \(f_*\), strictly inside the open region of linear activations. Every sufficiently small parameter perturbation stays in this region and has prediction in \(\operatorname{range}(X^\top)\). Since \(f_*\) is the orthogonal projection of \(y\) onto that subspace, all such perturbations have loss at least \(\mathcal L(f_*)\). Thus these are local minima of the full nonlinear model.

The full model can nevertheless fit the three labels. To verify this and its initial population gap without invoking a general universality result, construct three first-layer feature rows. A vector \(a_L\) can be chosen with \(a_L^\top x_1>\delta\), \(a_L^\top x_2<0\), and \(a_L^\top x_3<0\): take its first coordinate negative and its second coordinate sufficiently negative, then scale it. Its feature row is supported only on the first sample. A reflected vector \(a_R\) gives a row supported only on the third sample. A vector \(a_C=(K,0)\), with \(Kc>\delta\), gives the row \(K(c,1,c)\). These three rows form an invertible matrix \(V\), because the first two isolate the outer samples and the third has nonzero middle entry.

At width three choose \(A\) with those rows, so \(U=V\). Choose a second preactivation matrix with diagonal entries \(M>\delta\) and off-diagonal entries \(-1\), and set \(W=ZV^{-1}\). Then \(H=MI_3\), and \(w=3y/M\) fits exactly.

For the initial population gap, the three strict sign patterns above persist in open neighborhoods of \(a_L,a_R,a_C\), each of positive Gaussian probability. If a coefficient vector \(q\in\mathbb R^3\) satisfied \(q^\top\phi(A_{i,:}X)=0\) almost surely, continuity and the full support of the Gaussian row law would imply it at all three displayed rows. Invertibility of \(V\) forces \(q=0\). Hence the first-feature second-moment matrix is positive definite. The initial second-layer preactivation row then has a full-support Gaussian limit. If \(q^\top\phi(Z)=0\) almost surely under that law, continuity makes it true for every \(Z\in\mathbb R^3\); choosing one coordinate above \(\delta\) and the other two negative forces the corresponding coefficient of \(q\) to vanish. The population \(H\)-Gram is therefore positive definite as well. All required second moments are finite because \(\phi\) has at most linear growth.

This establishes the geometric bad region, representability, and positive initial population gap. It does **not** prove that canonical Gaussian training reaches that region. Requiring every initial row of \(A\) to lie in one favorable fixed cone has probability \(p^n\) for a fixed \(p<1\). A valid proof instead needs collective alignment of the active rows and permanent deactivation, or equally strong control, of every remaining nonlinear row. A condition requiring all initial incoming norms to be at most a fixed \(R\) also fails uniformly in width, since \(\mathbb P\{\max_i\|A_{i,:}\|_2\le R\}=\mathbb P\{\|g\|_2\le R\}^n\to0\). Making \(R\) a large fixed function of the fixed label magnitude does not change this conclusion.

## Follow-up: why a small signed tail can destabilize a quadratic collapse

A polynomial surrogate helps identify one additional obstruction, but is not itself an admissible witness. Take temporarily \(\phi_1(t)=t\) and \(\phi_2(t)=t^2\). Define

\[
T=W^\top\operatorname{diag}(w)W,\qquad
S=A^\top T A/n,\qquad
R=\sum_{a=1}^3r_ax_ax_a^\top.
\]

Then \(f_a=x_a^\top Sx_a\). If all readouts are nonnegative, \(T\) and \(S\) are positive semidefinite. One might try to trap training at the best fit in this positive-semidefinite cone by letting \(A\) lose an input direction.

However, if \(W\) is invertible and any \(w_i<0\), there exists \(q\in\mathbb R^n\) with \(q^\top Tq<0\): take \(q=W^{-1}e_i\). This is an exact congruence argument, independent of how small the negative fraction is. Suppose a unit vector \(v\) lies in the collapsed input direction \(Av=0\), has \(v^\top Rv>0\), and also satisfies the first-variation cancellation \(A^\top Tq=0\). Under \(A\mapsto A+\varepsilon qv^\top\), the first-order variation of \(S\) vanishes and

\[
S(\varepsilon)-S(0)
=\frac{\varepsilon^2}{n}(q^\top Tq)vv^\top.
\]

Thus

\[
\mathcal L(\varepsilon)-\mathcal L(0)
=\frac{2\varepsilon^2}{3n}(q^\top Tq)(v^\top Rv)
+O(\varepsilon^4)<0
\]

for sufficiently small nonzero \(\varepsilon\). The stated cancellation is essential; without it an additional nonnegative squared first-variation term enters the Hessian and must be checked. In particular, this obstruction applies whenever the negative direction can be chosen \(T\)-orthogonal to the current columns of \(A\), including a negative spectral subspace orthogonal to those columns. Therefore robustness to a small negative-readout population cannot be inferred merely from its small mass: the accessible negative directions and the first-variation term must be analyzed.

The quadratic model also violates the activation growth and nonlinearity requirements, and no closure, Gaussian attraction theorem, or stability-under-truncation result has been established here. Smooth truncation would be an additional theorem-strength step, not a routine transfer.

## Final mechanism round: nonnegative gating and conditional polynomial decay

The supervisor supplied a new within-study candidate for audit: \(X=I_3\), \(y=Ye_3\) with fixed \(Y>0\), and \(\phi_1=\phi_2=\tanh^2\). The activation is nonlinear, bounded, and analytic with bounded derivatives on every closed complex strip strictly inside \(|\operatorname{Im}z|<\pi/2\). The following local rate statement is proved, but its Gaussian-entry hypotheses are not.

Let \(a=A_{:,1}\) denote the first-sample column of the first matrix, and define

\[
B=W^\top\operatorname{diag}(w)W.
\]

Call \(B\) strictly copositive with margin \(\beta>0\) when

\[
u^\top Bu\ge\beta\|u\|_2^2
\quad\text{for every }u\in[0,\infty)^n.
\]

Mixed readout signs do not contradict this condition. The relevant first features are always nonnegative, so positive definiteness on all of \(\mathbb R^n\) is stronger than needed.

Fix a width \(n\). Suppose that after a time \(t_0\), the pair \((W(t),w(t))\) stays in a fixed compact set and every corresponding \(B(t)\) has the same strictly positive copositivity margin \(\beta\). Then there is a radius \(\varepsilon>0\), depending on that set, \(n\), and \(\beta\), such that every trajectory with \(0<\|a(t_0)\|_2<\varepsilon\) has

\[
\|a(t)\|_2^2\asymp(1+t-t_0)^{-1/3},\qquad
f_1(t)^2\asymp(1+t-t_0)^{-4/3}.
\]

The comparison constants may depend on the stated set and the starting point. This is a conditional finite-width statement; no uniform-in-width entry probability is asserted.

Here is the proof. Write \(u=a\odot a\). The expansion \(\tanh^2 z=z^2+O(z^4)\) gives, uniformly over the compact parameter set,

\[
f_1(a,W,w)=\frac1n u^\top Bu+O(\|a\|_2^6),
\qquad
a^\top\nabla_a f_1=\frac4n u^\top Bu+O(\|a\|_2^6).
\]

The second formula follows either by differentiating the uniform analytic expansion or by Euler's identity on its leading homogeneous polynomial of degree four. Copositivity, boundedness of \(B\), and

\[
\frac{\|a\|_2^4}{n}\le\|a\odot a\|_2^2\le\|a\|_2^4
\]

show that, after decreasing \(\varepsilon\) if necessary, there are constants \(0<c<C<\infty\) such that

\[
c\|a\|_2^4\le f_1\le C\|a\|_2^4,
\qquad
c\|a\|_2^4\le a^\top\nabla_a f_1\le C\|a\|_2^4.
\]

Since \(X=I_3\), the first column of \(A\) affects only the first prediction. Its target is zero. The exact mobility-\(n\) gradient flow therefore gives

\[
\dot a=-\frac{2n}{3}f_1\nabla_a f_1,
\qquad
\frac{d}{dt}\|a\|_2^2=-\frac{4n}{3}f_1a^\top\nabla_a f_1.
\]

Putting \(q=\|a\|_2^2\), the preceding estimates imply

\[
-C_1q^4\le\dot q\le-c_1q^4
\]

for positive constants \(c_1,C_1\). In particular, the small-radius condition is preserved, and a positive \(q\) cannot reach zero at finite time. Differentiating \(q^{-3}\) and integrating yields

\[
q(t_0)^{-3}+3c_1(t-t_0)
\le q(t)^{-3}
\le q(t_0)^{-3}+3C_1(t-t_0).
\]

The claimed powers follow, including the two-sided bound on \(f_1^2\). Thus under these hypotheses the total loss cannot decay exponentially. If all three residuals converge to zero, this would give genuine subexponential fitting; if the total limiting loss were positive, it would instead give the other permitted failure outcome. The missing Gaussian-entry statement is essential in either case.

Two exact initialization identities constrain a possible proof of that entry. Let \(G=H_0^\top H_0/n\). Since both hidden velocities vanish at zero readout,

\[
\dot w_i(0)=\frac{2Y}{3}H_{i3,0},\qquad
\ddot w_i(0)=-\frac{4Y}{9}\sum_{a=1}^3H_{ia,0}G_{a3},
\]

and

\[
\dot B(0)=\frac{2Y}{3}W_0^\top
\operatorname{diag}(H_{:3,0})W_0.
\]

At every fixed finite width this last matrix is positive definite almost surely: the Gaussian square matrix \(W_0\) is invertible almost surely, and each \(H_{i3,0}=\tanh^2(Z_{i3,0})\) is strictly positive almost surely. Thus \(B\) initially enters the positive-definite cone. However, this does not give a width-independent time interval or a later invariant region. Rows with \(H_{i3,0}\) close to zero have an arbitrarily small positive readout slope while the contributions from \(H_{i1,0}\) and \(H_{i2,0}\) can give appreciable negative curvature. These Taylor identities alone do not prove that a sign change occurs, because later hidden motion also matters, but they invalidate an argument that uses only the initial positivity of \(\dot w\).

There is a precise sufficient estimate for copositivity. Let \(W_+\) have rows \(\sqrt{w_i}W_{i,:}\) for \(w_i>0\), and let \(W_-\) have rows \(\sqrt{-w_i}W_{i,:}\) for \(w_i<0\). Then

\[
B=W_+^\top W_+-W_-^\top W_-.
\]

Consequently

\[
\inf_{\substack{u\ge0\\\|u\|_2=1}}\|W_+u\|_2^2
>\|W_-\|_{\mathrm{op}}^2
\]

implies strict copositivity. This bound explains how a negative-readout population might be harmless on the nonnegative feature cone, but no all-time estimates of either side have been proved for canonical Gaussian training. Compactness of \((W,w)\), entry into the small first-column region, and preservation of a positive copositivity margin remain separate unresolved obligations. The conditional rate theorem must not be reported as a Gaussian counterexample.
