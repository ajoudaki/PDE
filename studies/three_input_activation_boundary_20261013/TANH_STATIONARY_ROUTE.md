# Three-input tanh: finite stationary points and escape to infinity

This route does **not** establish the requested high-probability fitting theorem or a canonical positive-probability failure event. It proves a reduction of the finite-limit obstruction, a strict-saddle result when the input matrix has rank three, and exclusion of finite bad local minima with rank-two features for rank-two inputs. The remaining possible bad-local-minimum branch is narrowed to identical first-layer feature rows up to sign, with three distinct nonzero coordinate magnitudes. Noncompact approximate stationary sequences with positive loss exist even with full-rank first-layer features. The constructions below are not claims about events under Gaussian initialization.

The proof and research guidance used here is `solve-math-rigorously`, `investigate-conjectures` with its research-contract, adversarial-audit and proof-search references, and `explain-with-canonical-notation` with its neural-network reference. The initial repository input read for this scoped route was `docs/notation.qmd`. The explicitly authorized follow-up in Section 6 also read and checked the geometric lemma in this study's `TANH_GLOBAL_ROUTE.md`. No numerical computation, other study, or external theorem about gradient-flow convergence was used.

## Exact problem and notation

Let \(X=[x_1,x_2,x_3]\in\mathbb R^{d\times3}\), where the columns have Euclidean norm one and no pair is parallel or antiparallel. Thus \(\operatorname{rank}X\) is two or three. For width \(n\), retain the assignment's finite matrices and readout,

\[
A\in\mathbb R^{n\times d},\qquad W\in\mathbb R^{n\times n},
\qquad w\in\mathbb R^n,
\]

\[
U=\tanh(AX),\qquad Z=WU,\qquad H=\tanh Z,
\qquad f=\frac{H^\top w}{n},\qquad r=f-y,
\qquad \mathcal L=\frac{\lVert r\rVert_2^2}{3}.
\]

Activations act entrywise; \(a_j^\top\) denotes row \(j\) of \(A\). The matrix \(A\) includes the assignment's entire first-layer input scaling, and \(\mathcal L\) is its loss denoted \(L\). Initially, the entries of \(A\) are independent \(\mathcal N(0,1)\), those of \(W\) are independent \(\mathcal N(0,1/n)\), and the stored readout is exactly \(w(0)=0\). The blocks are independent. The prescribed mobilities \((n,1,n)\) give

\[
\begin{aligned}
\dot w&=-\frac23Hr,\\
\dot W&=-\frac{2}{3n}\sum_{a=1}^3r_a
  \bigl(w\odot\operatorname{sech}^2 Z_a\bigr)U_a^\top,\\
\dot A&=-\frac23\sum_{a=1}^3r_a
 \left[\operatorname{sech}^2(Ax_a)\odot
 W^\top\bigl(w\odot\operatorname{sech}^2Z_a\bigr)\right]x_a^\top.
\end{aligned}
\]

The target is fitting every fixed \(y\), with probability tending to one as \(n\to\infty\), preferably with a positive exponential rate depending on the data but not on width. A failure witness would have to concern an actual trajectory from this initialization, with probability having positive limit inferior. None of the parameter constructions below satisfies that probability requirement.

## 1. Initialization, dissipation, and finite accumulation points

For \(n\ge3\), both \(U(0)\) and \(H(0)\) have column rank three almost surely. Here is a proof that includes rank-two inputs.

The three scalar functions \(a\mapsto\tanh(a^\top x_b)\) are linearly independent. Indeed, an identically zero combination with coefficients \(q_b\) would have zero third derivative at the origin, hence

\[
\sum_{b=1}^3q_b x_b^{\otimes3}=0.
\]

For each fixed \(i\), choose linear functionals \(\ell_j\), one for each \(j\ne i\), such that \(\ell_j(x_j)=0\) and \(\ell_j(x_i)\ne0\). Such functionals exist because the two corresponding inputs are not proportional. Pair the tensor identity with the cubic polynomial

\[
z\longmapsto (x_i^\top z)\prod_{j\ne i}\ell_j(z).
\]

Only its value at \(x_i\) is nonzero, so \(q_i=0\). This proves the independence. Consequently the vectors \(\tanh(a^\top X)\) span \(\mathbb R^3\). Some three such vectors have nonzero determinant; the determinant formed from the first three independent Gaussian rows of \(A\) is therefore a nonzero real-analytic function and is almost surely nonzero.

For completeness, a nonzero real-analytic function on \(\mathbb R^k\) has a Lebesgue-null zero set: induct on \(k\), choose a fixed last coordinate for which the remaining analytic slice is nonzero, and apply the induction hypothesis to that slice and the one-dimensional isolated-zero property to almost every line, followed by Fubini. Gaussian laws have densities, so the same null-set conclusion applies here.

Conditional on a full-rank \(U\), each initial row of \(Z\) is an independent Gaussian vector with positive-definite covariance \(U^\top U/n\). Entrywise tanh is a smooth bijection from \(\mathbb R^3\) onto \((-1,1)^3\) with everywhere positive derivative. Thus each row of \(H\) has a density on that cube; the first three rows have nonzero determinant almost surely.

The exact loss identity is

\[
\frac{d\mathcal L}{dt}
=-\frac{\lVert\dot A\rVert_F^2}{n}
 -\lVert\dot W\rVert_F^2
 -\frac{\lVert\dot w\rVert_2^2}{n}.
\tag{1}
\]

In particular, for \(y\ne0\), almost surely

\[
\mathcal L(0)=\frac{\lVert y\rVert_2^2}{3},\qquad
\dot{\mathcal L}(0)=-\frac{4}{9n}\lVert H(0)y\rVert_2^2<0.
\tag{2}
\]

Solutions exist for every finite physical time. To see this without assuming bounded trajectories, use the scaled Euclidean state \((A/\sqrt n,W,w/\sqrt n)\). By (1), its squared speed has integral at most \(\mathcal L(0)\). Cauchy–Schwarz bounds its displacement on \([0,T]\) by \(\sqrt{T\mathcal L(0)}\). The analytic vector field therefore cannot have finite-time escape. This estimate allows growth as \(T\to\infty\); it is not an all-time boundedness theorem.

Every finite accumulation point of a trajectory is stationary. In fact, if \(t_k\to\infty\) and the parameters at \(t_k\) converge to a finite state, continuity of the local flow implies convergence of the trajectories over a fixed short interval after \(t_k\). Since the decreasing loss has a limit, the trajectory starting at the accumulation point has constant loss over that short interval. Equation (1) forces every block velocity there, in particular at its initial state, to vanish.

## 2. What finite stationarity forces

At a stationary point,

\[
Hr=0,\qquad
w_i\,U\bigl(r\odot\operatorname{sech}^2 Z_i\bigr)=0
\quad(1\le i\le n),
\tag{3}
\]

where \(Z_i\in\mathbb R^3\) denotes row \(i\), written as a column inside the product. These are respectively readout and hidden-matrix stationarity.

If \(\operatorname{rank}U=3\) and \(r\ne0\), equation (3) forces every \(w_i=0\), because finite tanh preactivations have strictly positive derivatives. Hence \(f=0\), and this stationary point has loss \(\lVert y\rVert_2^2/3\).

On the probability-one initialization event above, (2) and monotonicity show that the limiting loss is strictly less than \(\lVert y\rVert_2^2/3\). Therefore any finite nonfitting accumulation point must satisfy

\[
\operatorname{rank}U\le2,\qquad f\ne0,\qquad w\ne0.
\tag{4}
\]

This eliminates full-rank nonfitting finite limits without invoking a generic saddle-avoidance theorem. It does not prove that feature rank stays uniformly separated from degeneracy.

At any stationary point, \(f^\top r=w^\top Hr/n=0\). Thus

\[
\lVert y\rVert_2^2=\lVert f\rVert_2^2+\lVert r\rVert_2^2.
\tag{5}
\]

Consequently nonfitting stationary points with nonzero prediction can have loss strictly below the initial loss. The next two sections distinguish their absence from their instability.

## 3. Strict saddles when the input matrix has rank three

Suppose \(\operatorname{rank}X=3\), \(n\ge3\), and a finite stationary point satisfies \(r\ne0\) and \(w\ne0\). It is a strict saddle of \(\mathcal L\).

By (3), its feature matrix has rank at most two. Choose \(i\) with \(w_i\ne0\), and put

\[
q=r\odot\operatorname{sech}^2Z_i\ne0.
\]

Choose \(b\in\ker U^\top\setminus\{0\}\), which exists because \(n>\operatorname{rank}U\). The variation \(\delta W=e_i b^\top\), with all other blocks fixed, leaves \(Z\) and hence the loss exactly unchanged. Its pure Hessian quadratic form is zero.

Independently, choose a first-layer variation producing

\[
\delta U=bq^\top.
\]

It is realizable: in row \(j\), prescribe

\[
\delta a_j^\top x_a
=\frac{b_jq_a}{\operatorname{sech}^2(a_j^\top x_a)}
\quad(a=1,2,3).
\]

The denominators are positive and the map \(\delta a_j\mapsto X^\top\delta a_j\) is onto because \(X\) has rank three. The mixed preactivation variation is

\[
\delta W\,\delta U=\lVert b\rVert_2^2e_iq^\top.
\]

Since the pure \(\delta W\) first variation of the predictions vanishes, the mixed Hessian of the loss is exactly

\[
\frac{2w_i}{3n}\lVert b\rVert_2^2
 \sum_{a=1}^3r_a\operatorname{sech}^2Z_{ia}\,q_a
=\frac{2w_i}{3n}\lVert b\rVert_2^2\lVert q\rVert_2^2\ne0.
\tag{6}
\]

A quadratic form with a zero diagonal entry and a nonzero mixed entry has a negative direction: evaluate it on \(\delta W+\varepsilon\delta A\), where the leading term is twice \(\varepsilon\) times (6), and choose the sign and then sufficiently small magnitude of \(\varepsilon\). This proves the claim.

For rank-two inputs, the prescribed three first-preactivation variations need not be realizable. Thus this proof does not classify all admissible bad stationary points. Even in rank three, the strict-saddle statement by itself does not establish avoidance from the singular initialization law supported on \(w=0\), nor does it control unbounded trajectories.

## 4. Rank-two geometry permits nonfitting stationary points below initial loss

The following exact family exists for every \(n\ge2\). Fix

\[
0<\theta<\frac\pi2,\qquad s,b,\tau,\kappa>0,
\]

and take the admissible unit inputs

\[
x_1=(\cos\theta,\sin\theta),\quad
x_2=(\cos\theta,-\sin\theta),\quad x_3=(1,0).
\]

Set every row of \(A\) equal to \((0,s/\sin\theta)\), every entry of \(W\) equal to \(b/(n\tanh s)\), and every entry of \(w\) equal to \(\tau/\tanh b\). Then every row of the forward matrices is respectively

\[
U_i=(\tanh s,-\tanh s,0),\quad
Z_i=(b,-b,0),\quad H_i=(\tanh b,-\tanh b,0),
\]

and \(f=(\tau,-\tau,0)\). Define

\[
\rho=\kappa\cosh^2s\cosh^2b,\qquad
r=(\rho,\rho,-2\kappa\cos\theta),\qquad y=f-r.
\tag{7}
\]

The readout velocity vanishes because every row of \(H\) is antisymmetric in the first two sample coordinates, whereas those coordinates of \(r\) agree. The hidden-matrix velocity vanishes for the same reason applied to \(U\) and \(r\odot\operatorname{sech}^2 Z_i\). For the first-layer velocity, the sample-dependent factors reduce to

\[
\begin{aligned}
&\sum_{a=1}^3 r_a\operatorname{sech}^2Z_{ia}
 \operatorname{sech}^2(a_j^\top x_a)x_a\\
&\hspace{2em}=\kappa(x_1+x_2-2\cos\theta\,x_3)=0.
\end{aligned}
\]

All other factors are common scalars, so \(\dot A=0\) as well. This is a nonfitting stationary point, with

\[
\mathcal L_*=
\frac{2\rho^2+4\kappa^2\cos^2\theta}{3}
=\frac{\lVert y\rVert_2^2}{3}-\frac{2\tau^2}{3}.
\tag{8}
\]

It is a strict saddle. To verify this directly, choose real numbers \(d_j\), not all zero, with \(\sum_jd_j=0\), and vary only the first-layer rows as \(\delta a_j=d_jv\), where \(v=(v_1,v_2)\in\mathbb R^2\). The first variation of \(Z\), and hence that of \(f\), is zero. Using \(\tanh''s=-2\tanh s\operatorname{sech}^2s\), the second variation satisfies

\[
r^\top f''(0)
=-\frac{8\kappa\tau b}{n\tanh b}
 \left(\sum_jd_j^2\right)\cos\theta\sin\theta\,v_1v_2.
\]

Indeed, the only nonzero residual-weighted second-derivative terms are proportional to

\[
-2\kappa\tanh s\left[(v^\top x_1)^2-(v^\top x_2)^2\right]
=-8\kappa\tanh s\cos\theta\sin\theta\,v_1v_2.
\]

Because \(f'(0)=0\),

\[
\mathcal L''(0)=\frac23r^\top f''(0)<0
\quad\text{whenever }v_1v_2>0.
\tag{9}
\]

This family refutes a claim that admissible three-input tanh geometry excludes all finite nonfitting stationary points, including those below canonical initial loss. It does not refute fitting from the prescribed Gaussian initialization. The family is manufactured, and its displayed negative curvature gives no positive-probability basin of attraction.

## 5. Saturation creates noncompact approximate stationary sequences

Fix any nonzero label vector \(y\) and any finite \(A\) for which \(U=\tanh(AX)\) has rank three. Such \(A\) exist for every admissible triple, by Section 1. Choose a sign vector \(p\in\{\pm1\}^3\) satisfying

\[
0<|p^\top y|<\sqrt3\lVert y\rVert_2,
\qquad \alpha=\frac{p^\top y}{3}.
\tag{10}
\]

One can first take the signs of the nonzero coordinates of \(y\). This has a positive dot product and satisfies the strict upper inequality unless \(y\) is parallel to that sign vector. In that exceptional case, flipping one of the three signs makes the dot product nonzero and the upper inequality strict.

Define

\[
v=U(U^\top U)^{-1}p,\qquad
w_R=\alpha\mathbf1_n,\qquad
W_R=I_n+R\mathbf1_nv^\top,
\qquad R\longrightarrow\infty.
\tag{11}
\]

Here \(U^\top v=p\), so

\[
Z_R=U+R\mathbf1_np^\top.
\]

Since every entry of \(U\) has magnitude below one,

\[
H_R=\mathbf1_np^\top+O(e^{-2R}),\qquad
\operatorname{sech}^2Z_R=O(e^{-2R})
\tag{12}
\]

entrywise, with constants depending on the fixed parameters. Therefore

\[
f_R=\alpha p+O(e^{-2R}),\qquad
r_R\longrightarrow r_\infty=\alpha p-y\ne0,
\qquad p^\top r_\infty=0,
\]

and

\[
\mathcal L_R\longrightarrow
\frac{\lVert y\rVert_2^2}{3}-\alpha^2
\in\left(0,\frac{\lVert y\rVert_2^2}{3}\right).
\tag{13}
\]

Evaluate the exact canonical vector field at these states. The readout velocity is \(O(e^{-2R})\): its potentially nondecaying part is proportional to \(p^\top r_\infty=0\). The hidden-matrix velocity is \(O(e^{-2R})\), due to its second-layer derivative factor. The first-layer velocity is \(O(Re^{-2R})\), since \(\lVert W_R\rVert=O(R)\) and it has the same derivative factor. These estimates hold in the ordinary finite-dimensional norms for each fixed \(n\). Thus all three velocities vanish along (11), while the loss tends to the strictly positive value (13).

The first-layer feature matrix stays fixed and full-rank. Moreover,

\[
\det W_R=1+R\,v^\top\mathbf1_n,
\]

so \(W_R\) is invertible except at at most one value of \(R\). The parameter sequence is unbounded because \(v\ne0\). For sufficiently large \(R\), its loss is strictly below the canonical initial loss.

In particular, no positive constant can make a Polyak–Łojasiewicz-type estimate

\[
\frac{\lVert\dot A\rVert_F^2}{n}
+\lVert\dot W\rVert_F^2
+\frac{\lVert\dot w\rVert_2^2}{n}
\ge c\mathcal L
\tag{14}
\]

hold on the entire sublevel \(\mathcal L\le\lVert y\rVert_2^2/3\). This failure occurs for every fixed nonzero \(y\), without changing the architecture or mobilities. It rules out that global inequality, not a comparable estimate restricted to states reached by the canonical initialization.

The curve (11) is **not** a gradient-flow solution. No assertion has been proved that its neighborhood is reached with positive probability, or that any canonical trajectory converges to its positive-loss asymptote.

## 6. Follow-up: rank-two inputs and finite local minima

This section assumes \(\operatorname{rank}X=2\), \(n\ge3\), \(r\ne0\), and \(f\ne0\) at the stationary point under discussion. The last condition is necessary for a finite nonfitting limit below the canonical initial loss. The conclusions are statements about finite parameter points, not convergence of the canonical flow.

The additional result is:

* A point with \(\operatorname{rank}U=2\) cannot be a local minimum.
* A point with \(\operatorname{rank}U=1\) cannot be a local minimum if exactly one feature row is nonzero, or if the surviving common feature vector has a zero coordinate.
* Any remaining nonfitting local minimum would have every feature row equal to \(u^\top\) or \(-u^\top\), where all three coordinates of \(u\) are nonzero and their absolute values are pairwise distinct. Its residual-weighted derivative matrix, defined below, must have rank one.

The final branch is not classified here. In particular, the argument does not establish that all finite bad points have negative curvature.

### 6.1 Scalar geometry used in the proof

For every \(v\in\mathbb R^3\setminus\{0\}\), define

\[
g_v(a)=v^\top\tanh(X^\top a).
\]

This function has no local maximum or local minimum. At a critical point with nonzero projection onto the input span, its Hessian restricted to that span is indefinite. Here is the geometric argument, recorded to make the use of the lemma self-contained.

After changing input signs and the matching coefficients, write
\[
x_3=\alpha x_1+\beta x_2,\qquad
\alpha,\beta>0,\qquad |\alpha-\beta|<1<\alpha+\beta.
\]
The inequalities follow from the strict triangle and reverse triangle inequalities for nonparallel unit vectors. Put \(z_a=a^\top x_a\). At a critical point,
\[
\bigl(v_1\operatorname{sech}^2z_1,
v_2\operatorname{sech}^2z_2,
v_3\operatorname{sech}^2z_3\bigr)
=\lambda(\alpha,\beta,-1),\qquad \lambda\ne0.
\]
The Hessian is \(-2\lambda\) times
\[
M=\alpha\tanh z_1\,x_1x_1^\top
+\beta\tanh z_2\,x_2x_2^\top
-\tanh z_3\,x_3x_3^\top.
\]
Congruence by the invertible matrix with columns \(x_1,x_2\) reduces the sign of its determinant to the sign of
\[
\tanh z_1\tanh z_2-
\tanh(\alpha z_1+\beta z_2)
(\beta\tanh z_1+\alpha\tanh z_2).                 \tag{15}
\]
This is negative whenever \((z_1,z_2)\ne(0,0)\). If one coordinate vanishes, the assertion follows from the signs of tanh. For two coordinates of the same sign, take \(z_1=u,z_2=v>0\), let \(q=\alpha u+\beta v\), and \(s=\alpha+\beta>1\). Positivity, decrease, and convexity of coth give
\[
\alpha\coth u+\beta\coth v
\ge s\coth(q/s)>\coth q.
\]
Dividing (15) by \(\tanh u\tanh v\) proves its negativity.

For opposite signs, take \(z_1=u>0,z_2=-v<0\), and define
\[
q=\alpha u-\beta v,\qquad p=\alpha\coth u-\beta\coth v.
\]
The same quotient is \(-1+p\tanh q\). If \(pq\le0\), it is negative. Otherwise exchange the two terms if necessary to arrange \(p,q>0\). These inequalities imply \(\alpha>\beta\); setting \(\delta=\alpha-\beta\in(0,1)\), convexity applied to
\[
u=\frac{\delta}{\alpha}\frac q\delta+\frac{\beta}{\alpha}v
\]
gives
\[
p\le\delta\coth(q/\delta)<\coth q.
\]
Thus \(p\tanh q<1\). This proves indefiniteness at nonzero projection. At zero projection, \(g_v\) is odd and is not identically zero on any neighborhood, by the linear-independence proof in Section 1. An odd nonzero analytic function cannot have a local extremum at the origin. The asserted no-extremum property follows.

We also use the elementary consequence of the strict triangle inequalities that a nonzero feature vector \(\tanh(X^\top a)\) cannot have all three coordinate magnitudes equal. Otherwise \(X^\top a=t p\) for a nonzero real \(t\) and \(p\in\{\pm1\}^3\), forcing \(\alpha p_1+\beta p_2-p_3=0\), in contradiction with those inequalities.

### 6.2 A mixed-Hessian test

Define the matrix \(C\in\mathbb R^{n\times3}\) by
\[
C_{ia}=w_i r_a\operatorname{sech}^2Z_{ia}.
\]
It is nonzero because \(w\ne0\), \(r\ne0\), and all derivatives are positive. Hidden-matrix stationarity is
\[
CU^\top=0.                                            \tag{16}
\]
Let the attainable first variation of feature row \(j\) be the two-dimensional plane
\[
\mathcal T_j=
\left\{\operatorname{sech}^2(X^\top a_j)\odot X^\top h:
h\in\operatorname{span}\{x_1,x_2,x_3\}\right\}
\subset\mathbb R^3.
\]

For \(b\in\ker U^\top\) and \(\eta\in\mathbb R^n\), the variation
\(\delta W=\eta b^\top\) leaves \(Z\), and hence the loss, exactly unchanged. Its mixed loss Hessian with a variation of row \(j\) having \(\delta u_j\in\mathcal T_j\) is
\[
\frac{2}{3n}\,b_j\,\eta^\top C\,\delta u_j.           \tag{17}
\]
As in Section 3, a nonzero mixed entry paired with the zero pure \(\delta W\) quadratic form yields negative curvature. Consequently a positive-semidefinite Hessian must satisfy
\[
C\mathcal T_j=0
\quad\text{for every }j\text{ with }e_j\notin\operatorname{col}U.
\tag{18}
\]
Indeed, \(e_j\notin\operatorname{col}U\) is equivalent to the existence of a vector \(b\in\ker U^\top\) with \(b_j\ne0\).

### 6.3 Rank-two feature matrices have no bad local minima

Suppose \(\operatorname{rank}U=2\). Let \(v\ne0\) span \(\ker U\). Equation (16) gives a nonzero vector \(\xi\in\mathbb R^n\) such that
\[
C=\xi v^\top,\qquad \beta=W^\top\xi.
\tag{19}
\]

First suppose \(\beta_j\ne0\). Vary only \(a_j\), replacing it by \(a'_j\), and let \(U'\) be the resulting feature matrix. Write \(P\) for the orthogonal projection onto \(v^\perp=\operatorname{row}U\). For a sufficiently small change, \(U'P\) still has row rank two. There is a matrix \(W'\), depending smoothly on \(a'_j\) and tending to \(W\), with
\[
W'U'P=Z.
\tag{20}
\]
To construct it, choose two rows of \(U\) that form a basis of \(v^\perp\); their projected updated rows remain a basis. Express the rowwise error \(Z-WU'P\) in this basis and add its coefficients to the corresponding two columns of \(W\). The error and hence the correction tend to zero.

Since all unchanged feature rows annihilate \(v\), equations (20) and \(Uv=0\) give the exact formula
\[
W'U'=Z+
\frac{g_v(a'_j)}{\lVert v\rVert_2^2}\,(W'e_j)v^\top.
\tag{21}
\]
Here \(g_v(a_j)=0\). Keeping the readout fixed, Taylor expansion in the scalar \(g_v(a'_j)\), followed by \(W'\to W\), yields
\[
\mathcal L(A',W',w)-\mathcal L(A,W,w)
=\frac{2}{3n}\beta_j\,g_v(a'_j)
+o\!\left(|g_v(a'_j)|\right).                       \tag{22}
\]
More explicitly, the error is
\(O(|g_v(a'_j)|\,\lVert a'_j-a_j\rVert+|g_v(a'_j)|^2)\).
The scalar lemma gives arbitrarily close \(a'_j\) for which \(g_v(a'_j)\) has the sign opposite to \(\beta_j\). Thus (22) gives strict descent. This also covers a row whose projection is zero; no nonvanishing scalar Hessian was assumed.

It remains to handle \(\beta=0\). Since \(n>2\), choose \(b\in\ker U^\top\setminus\{0\}\), and replace \(W\) by
\[
W_\varepsilon=W+\varepsilon\xi b^\top.
\]
The forward pass, residual, \(C\), and loss remain exactly fixed, but
\[
W_\varepsilon^\top\xi
=\varepsilon\lVert\xi\rVert_2^2b\ne0.
\]
The preceding argument gives nearby descent at this equal-loss point. If the original point were a local minimum, every sufficiently nearby point with the same loss would itself be a local minimum: choose its neighborhood inside the original minimizing neighborhood. This is a contradiction. Hence no such rank-two point is a local minimum, including the degenerate case \(W^\top\xi=0\).

### 6.4 Rank-one feature matrices: necessary structure

Now suppose \(\operatorname{rank}U=1\), and assume for contradiction or classification that the point is a local minimum. At most one index can satisfy \(e_j\in\operatorname{col}U\); such an index exists exactly when it is the only nonzero row of \(U\).

For any remaining index, (18) and \(\dim\mathcal T_j=2\) force \(\operatorname{rank}C=1\). Write
\[
C=\xi v^\top,\qquad \xi\ne0,\quad v\ne0.
\]
For every nonessential row,
\[
g_v(a_j)=0,\qquad \nabla g_v(a_j)=0.                \tag{23}
\]
The first identity follows from (16), and the second from (18).

Fix a nonzero vector \(c_X\in\ker X\). All its coordinates are nonzero, because every pair of input columns is independent. At a critical point in (23), the normal to \(\mathcal T_j\) gives
\[
v_a(1-U_{ja}^2)=\lambda_j(c_X)_a
\quad(a=1,2,3),\qquad \lambda_j\ne0.               \tag{24}
\]

If at least two feature rows are nonzero, every row is nonessential. Write the rows as \(t_j u^\top\) for a fixed nonzero \(u\). Equation (24) implies that all \(t_j^2\) are equal. To check this, if two squared values differed, subtracting their equations would make \(u_a^2\) proportional to \((c_X)_a/v_a\); substituting back would force both this ratio and all \(u_a^2\) to be constant in \(a\). That contradicts the equal-magnitude exclusion in Section 6.1. The same calculation with \(t_j=0\) shows that no row can vanish. Absorbing the common magnitude into \(u\), the necessary form is therefore
\[
U_j=\sigma_j u,\qquad \sigma_j\in\{\pm1\},
\quad 1\le j\le n.                                \tag{25}
\]

The remaining two subsections remove the one-essential-row case and the feature-line subcase of (25).

### 6.5 Exactly one nonzero feature row cannot be a local minimum

Suppose the only nonzero row is \(u^\top\). At all other rows the preactivation projection is zero, so \(\mathcal T_j=\operatorname{row}X=c_X^\perp\). Thus the factorization above can be normalized as
\[
C=\xi c_X^\top,\qquad c_X^\top u=0.
\]
Choose a zero row \(j\). An arbitrarily small loss-preserving change
\(W\mapsto W+\varepsilon\xi e_j^\top\)
can ensure \(\beta_j=(W^\top\xi)_j\ne0\). Such a change is allowed because \(U_j=0\). If a local minimum existed, the nearby equal-loss point would still be a local minimum.

Consider feature vectors for that row of the form
\[
u_j(t)=t u+z(t)c_X.
\tag{26}
\]
They are realizable by first-layer weights precisely when
\[
c_X^\top\operatorname{arctanh}(t u+z c_X)=0.
\tag{27}
\]
The left side is analytic near \((t,z)=(0,0)\), has value zero there, and has \(z\)-derivative \(\lVert c_X\rVert_2^2>0\). The local implicit-function theorem therefore gives a unique analytic \(z(t)\) with \(z(0)=0\). Oddness of (27) and uniqueness imply \(z(-t)=-z(t)\). The vector of inverse hyperbolic tangents belongs to \(\operatorname{row}X\), so a unique first weight in the input span realizes (26).

As in (20), adjust \(W\) smoothly to keep the component of \(Z\) along \(\operatorname{span}\{u\}\) fixed. The new preactivation matrix is exactly
\[
Z'=Z+z(t)(W'e_j)c_X^\top.
\]
Consequently the loss change is
\[
\frac{2}{3n}\beta_j\lVert c_X\rVert_2^2z(t)
+o(|z(t)|).
\tag{28}
\]
If \(z\) is not identically zero near zero, its oddness provides both signs arbitrarily close to zero; (28) gives descent.

If \(z\) is identically zero, (26) stays on the original feature line, and the matrix adjustment preserves the predictions exactly. Choose a small nonzero \(t\). There are now two nonzero feature rows, and the changed row is nonessential. Condition (18), still with the unchanged \(C=\xi c_X^\top\), would require
\[
(c_X)_a\bigl(1-t^2u_a^2\bigr)
\quad\text{to be proportional to }(c_X)_a
\]
for all \(a\). Because all coordinates of \(c_X\) are nonzero, this forces all \(|u_a|\) to be equal, which Section 6.1 excludes. Thus the nearby equal-loss point cannot be a local minimum. This completes both implicit-function branches.

### 6.6 The symmetric feature-line branch is also excluded

Suppose (25) holds and \(u\) has a zero coordinate. In fact its other two coordinates must have equal magnitudes. To see this and identify the other remaining possibility, use (24) and \(g_v(a_j)=0\). For a row \(u\), define
\[
B_a=\frac{(c_X)_a u_a}{1-u_a^2},\qquad
G(s)=\frac{(1-s)\operatorname{arctanh}\sqrt{s}}{\sqrt{s}},
\quad G(0)=1.
\]
The critical-zero and input-dependence conditions become
\[
\sum_aB_a=0,\qquad \sum_a B_aG(u_a^2)=0.
\tag{29}
\]
The function \(G\) is strictly decreasing on \([0,1)\), because
\[
G'(s)=-\int_0^1\frac{1-t^2}{(1-st^2)^2}\,dt<0.
\]
If there are only two distinct positive magnitudes, grouping (29) by magnitude forces the sum of \(B_a\) in each group to vanish. A group consisting of a single nonzero coordinate cannot do so. The alternative in which all three magnitudes are equal has already been excluded. Hence a zero coordinate leaves exactly one equal-magnitude nonzero pair; otherwise all three coordinates are nonzero with pairwise distinct magnitudes.

In the equal-magnitude-pair case, small scalar multiples \((1+\varepsilon)u\) remain realizable first-layer features. The inverse hyperbolic tangent is then a scalar multiple of \(\operatorname{arctanh}u\), since the nonzero coordinates have equal magnitude and the remaining coordinate is zero. Move one feature row along this line and divide the corresponding column of \(W\) by \(1+\varepsilon\). This leaves \(Z\), the loss, and \(C\) exactly fixed.

Every row is still nonessential. At a local minimum, (24) must hold for both an unchanged row and the changed row. The common-magnitude argument leading to (25) rules this out because the two amplitudes now differ. Thus the symmetric feature-line branch cannot contain a local minimum.

### 6.7 What the rank-one reduction does not prove

The unresolved finite branch has
\[
U_j=\sigma_j u,\quad
u_1u_2u_3\ne0,\quad
|u_1|,|u_2|,|u_3|\ \text{pairwise distinct},\quad
C=\xi v^\top,
\]
with every first-layer row a critical zero of \(g_v\). Scalar Hessian indefiniteness does not immediately imply negative network curvature in this branch: varying a row in a direction transverse to \(\operatorname{span}\{u\}\) changes second-layer preactivations that cannot all be canceled by a first-order change of \(W\), since \(W\)-variations act through the one-dimensional row space of \(U\). The composed loss then has additional first-variation-square and second-layer curvature terms.

No sign bound on those additional terms has been proved here. Calling the scalar critical point a saddle, or applying the rank-two normal-direction repair without checking its dimension, would skip this exact obstruction. Conversely, these necessary conditions do not exhibit a bad local minimum.

### 6.8 Three successive scalar identities do not exclude the remaining branch

One possible completion would assert incompatibility of
\[
v^\top u=0,\qquad
c_X^\top\operatorname{arctanh}u=0,\qquad
\sum_a v_a\sinh(2t u_a)=0,
\quad
v_a=\frac{(c_X)_a}{1-u_a^2},\quad t>0.             \tag{30}
\]
These identities are compatible with pairwise distinct nonzero coordinate magnitudes. The following exact construction establishes this without numerical evidence.

Fix \(c\in(1/2,1)\), put \(s=\sqrt{1-c^2}\), and take
\[
x_1=(c,s),\qquad x_2=(c,-s),\qquad x_3=(1,0),
\qquad c_X=(1,1,-2c).
\]
For sufficiently small \(h>0\), choose the first weight
\[
a=\left(h,\frac{1}{2s}
\operatorname{arcosh}
\frac{c\sinh(2h)}{\sinh(2ch)}\right).
\tag{31}
\]
The arcosh argument exceeds one because
\(\sinh(2ch)<c\sinh(2h)\) for \(0<c<1\). With \(z=X^\top a\), the hyperbolic addition formula gives
\[
\sinh(2z_1)+\sinh(2z_2)-2c\sinh(2z_3)=0.
\]
Set \(u=\tanh z\) and \(v=c_X\odot\cosh^2z\). Then
\[
\nabla g_v(a)=Xc_X=0,\qquad
g_v(a)=\tfrac12c_X^\top\sinh(2z)=0.
\]
Moreover, the second coordinate of (31) is \(h/\sqrt3+O(h^3)\), so
\[
z_1=(c+s/\sqrt3)h+O(h^3),\quad
z_2=(c-s/\sqrt3)h+O(h^3),\quad z_3=h.
\]
For \(c\in(1/2,1)\), \(c-s/\sqrt3>0\) and \(c+s/\sqrt3>1\). Thus
\[
0<u_2<u_3<u_1
\]
for sufficiently small positive \(h\).

Write \(B_a=v_a u_a\). The signs in this increasing-magnitude order are positive, negative, positive. They obey (29). In addition to being strictly decreasing, \(G\) is strictly concave:
\[
G''(q)=-2\int_0^1
\frac{t^2(1-t^2)}{(1-qt^2)^3}\,dt<0.
\]
Normalize the two positive \(B_a\)'s to weights summing to one. Equation (29) states that the value of \(G\) at the middle squared magnitude is their weighted average of the endpoint values. Strict concavity and decrease of \(G\) imply that the weighted average of the endpoint squared magnitudes is smaller than the middle one. Equivalently,
\[
\sum_a B_a u_a^2<0.                               \tag{32}
\]

Now consider the continuous function
\[
F(t)=\sum_a v_a\sinh(2t u_a).
\]
Using \(v^\top u=0\) and (32),
\[
F(t)=\frac43t^3\sum_a B_a u_a^2+O(t^5)<0
\]
for small positive \(t\). For large \(t\), the unique largest coordinate \(u_1\), whose coefficient \(v_1\) is positive, dominates the other exponentials. Hence \(F(t)>0\) for all sufficiently large \(t\). The intermediate-value theorem gives \(t_*>0\) with \(F(t_*)=0\), completing (30).

These compatible identities can themselves be realized by a finite bad stationary network. Take every first row equal to (31), set \(W_{ij}=t_*/n\), and set every \(w_i=\gamma\ne0\). Define
\[
r_a=v_a\cosh^2(t_*u_a),\qquad
f_a=\gamma\tanh(t_*u_a),\qquad y=f-r.
\]
Then \(r\odot\operatorname{sech}^2(t_*u)=v\),
\(r^\top\tanh(t_*u)=F(t_*)/2=0\), and
\(\nabla g_v(a)=v^\top u=0\). These identities verify all three stationary equations. Since \(f\ne0\) and \(f^\top r=0\), the stationary loss is strictly below the canonical initial loss.

This particular network is a strict saddle, not a local-minimum counterexample. Choose \(d_j\), not all zero, with \(\sum_jd_j=0\), and vary \(\delta a_j=d_j b\). Its first preactivation variation in the second layer is zero. The loss second variation is
\[
\mathcal L''(0)
=\frac{2\gamma t_*}{3n}\left(\sum_jd_j^2\right)
b^\top\nabla^2g_v(a)b.
\]
The scalar Hessian is indefinite by Section 6.1, so an appropriate \(b\) makes this negative. What the construction rules out is the claimed incompatibility of the scalar identities (30). It leaves the general outer-curvature obstruction in Section 6.7 unresolved.

## Exact remaining bridge

The finite stationary-point route is incomplete in two distinct ways.

1. **Finite degenerate-feature limits.** For rank-three inputs, every nonfitting finite accumulation point compatible with strict initial loss decrease is a strict saddle by Section 3. A probability theorem still has to exclude their attraction under the law supported on \(w(0)=0\). A theorem requiring an absolutely continuous initialization in the full parameter space cannot simply be applied to this singular law. For rank-two inputs, Section 6 excludes local minima with rank-two features and narrows any remaining bad local minimum to the distinct-magnitude rank-one branch stated in Section 6.7. A complete classification, and a canonical-trajectory avoidance argument even for classified saddles, remain open.

2. **Escape to infinity.** Equation (1) proves finite-time existence and finite total squared speed, but neither bounded parameters nor vanishing limiting loss. Section 5 supplies actual states showing why loss-sublevel compactness and a global positive gradient bound are unavailable. One needs a trajectory-specific argument excluding nonfitting saturation or proving fitting despite unbounded parameters. Finite strict-saddle classification would not supply this argument.

Even if both obstructions were excluded qualitatively, a width-independent exponential rate would require an additional quantitative estimate along the canonical trajectories; it does not follow from the existence of a positive initial nonlinear feature Gram.

**Route status:** partial exact reduction, not a completed proof and not a canonical counterexample. The most useful reopening condition is a trajectory-specific invariant or estimate that controls simultaneous feature degeneration and second-layer saturation. A manufactured initialization, a compact-time width limit, or a generic full-space saddle-avoidance citation would not close this gap.
