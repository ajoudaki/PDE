# A single reference polygon for the triplet overlap test

This is a sufficient a posteriori test. All the data needed by the test belong to one reference program on a fixed finite grid. Its scalar inequalities have not been numerically certified on the triplet. The estimate keeps the negative prediction square in the comparison of gradients. Consequently its leading state amplification depends on the residual along the reference.

Use the three unit inputs and the label vector \(y=(3,4,-5)^\top\) of [the window test](triplet_window.md). Write \(H_i=\tanh(Ax_i)\), \(V_i=\tanh(WH_i)\), \(g(z)=1-\tanh^2 z\), \(b_i=w g(WH_i)\), \(c_i=W^*b_i\), \(f_i=\langle w,V_i\rangle\) and \(r=y-f\). Lower and upper row inner products are normalized by width or are expectations on the corresponding population spaces. Work in the training metric, with row RMS norms on \(A,w\) and the Frobenius norm on the trained middle increment. On the population carrier this last norm is the Hilbert–Schmidt norm of the integral operator increment. The initialized action itself needs only an operator norm bound. Write \(J=Df\) for the three gradient rows on lines between states and \(F=(2/3)J^*r\) for the physical Euler velocity. The argument needs line differentiation only. Bounded gates and dominated convergence give the line derivatives in the population by first holding the direction fixed. In particular the gate derivative of a forward feature acts on its fixed \(L^2\) preactivation direction.

## A modulus from one reference node

Use a bar for a reference state and \(d\) for the training-metric distance to a comparison state on the same carrier. Choose bounds \(B\) on the operator norm of all middle actions along the segment and \(M\) on the reference readout supremum. Put \(P=1+B\), \(l=4/(3\sqrt3)\), and \(C_b=1+MlP\), where \(l=\sup |g'|\). For each reference lower backward field set

\[
 \chi_i(d)^2=\inf_{\lambda\ge0}\left[
  \lambda l^2d^2+\mathbb E(\bar c_i^2-\lambda)_+\right].
\]

Any one choice of \(\lambda\) gives an upper bound. Indeed for \(q=|g(Ax_i)-g(\bar A x_i)|^2\) we have \(0\le q\le1\) and \(\mathbb E q\le l^2d^2\). Thus \(\mathbb E[\bar c_i^2 q]\le \lambda l^2d^2+\mathbb E(\bar c_i^2-\lambda)_+\). This retains the actual distribution of each reference field. The comparison field needs no cutoff or moment beyond its RMS bound.

There is also a scalar Gaussian upper bound at every node of any one fixed reference Euler program. For a reference node \(k\), the [exact transpose response formula](../../docs/03-local-population.qmd#eq-docs-global-nonlinear-l3049) writes \(\bar c_i=\eta_{i,k}+\sum_{b,s\le k}D_{ik,bs}H_{b,s}\), where \(\eta_{i,k}\) is centered Gaussian of variance \(\mathbb E\bar b_i^2\) and the \(D_{ik,bs}\) are the deterministic derivative and trained-memory coefficients of the program. Each lower feature has absolute value at most one. With \(A_i=\sum_{b,s}|D_{ik,bs}|\), \(\sigma_i=\|\bar b_i\|_2\), and \(Z\sim N(0,1)\), we have

\[
 \mathbb E(\bar c_i^2-\lambda)_+
 \le \mathbb E\left[((A_i+\sigma_i|Z|)^2-\lambda)_+\right].
\]

The coefficients are finite at every fixed node by finite differentiation of the smooth recursions with Gaussian roots and bounded gates and gate derivatives. The bound uses a single absolute Gaussian marginal and permits dependence of the other terms on the reverse history. No uniform control of these absolute coefficient sums as the *reference* grid is refined follows from this formula.

Let

\[
 \omega(d)^2=\sum_{i=1}^3\left[
 ((B C_b+M)d+\chi_i(d))^2+
 ((C_b+M)d)^2+P^2d^2\right].
\]

Then \(\|J(\theta)-J(\bar\theta)\|_{\rm op}\le\omega(d)\) everywhere within the specified radius. To see this, the changes of \(H_i,WH_i,V_i,b_i,c_i\) in RMS are bounded respectively by \(d,Pd,Pd,C_b d,(B C_b+M)d\). In the fourth bound expand the readout first and multiply the gate difference by the *reference* readout. In the fifth insert the reference \(b_i\) in the changed-adjoint term. The three blocks of gradient row \(i\) are \(g(Ax_i)c_i\otimes x_i, b_i\otimes H_i,V_i\). In the first block the changed gate is multiplied by \(\bar c_i\), as estimated above. In the middle block \(\|H_i\|_2\le1\) and \(\|\bar b_i\|_2\le M\). Summing the squared bounds of the three rows proves the assertion.

For \(v=\theta-\bar\theta\), \(p=f(\theta)-f(\bar\theta)\), integration along the segment bounds \(\|p-J(\theta)v\|\le2d\omega(d)\). The signed comparison is

\[
\begin{aligned}
 \tfrac32\langle v,F(\theta)-F(\bar\theta)\rangle
 &=\bar r^\top(J(\theta)-J(\bar\theta))v
      -\|p\|^2+p^\top(p-J(\theta)v)\\
 &\le \|\bar r\|d\omega(d)+d^2\omega(d)^2 .
\end{aligned}
\]

The last two terms in the identity sum to at most \(\|p-J(\theta)v\|^2/4\). In particular a large positive tangent eigenvalue does not enter as an expanding linear coefficient in this inequality. If \(J_0\) bounds the operator norm of all segment Jacobians, the unsigned velocity difference is also bounded by \((2/3)(J_0^2d+\|\bar r\|\omega(d))\), by expanding \(J(\theta)^*r(\theta)-J(\bar\theta)^*\bar r\). With a row RMS bound \(m\) on the segment readouts one may use \(J_0^2=3(1+m^2+B^2m^2)\).

## A scalar test on a finite grid

Fix a reference parameter polygon \(\bar\theta(t)\) from the same Gaussian initialization up to a time strictly larger than 18. Let its nodes be \(t_j\), and let \(v_j\) be its assigned velocity on \([t_j,t_{j+1}]\). At its left node compute or enclose

\[
 r_j=y-f(\bar\theta(t_j)),\qquad
 e_j=\|F(\bar\theta(t_j))-v_j\|,\qquad
 \omega_j(\cdot)
\]

as above. For an exact reference Euler program \(e_j=0\). The grid used for checking may freely subdivide its interpolation segments, in which case the defect is recomputed for the original assigned velocity. The reference may therefore use different grids for evolving and checking it.

Choose a positive continuous, piecewise \(C^1\) radius \(u(t)\) and bounds \(B,M,m\) valid on the proposed tubes about the left nodes. On interval \(j\) put \(a=\|v_j\|(t-t_j)\) and \(x=u(t)+a\). Bounds valid out to \(x+\delta\) for some \(\delta>0\) suffice. In particular one can add \(x+\delta\) to the node middle norm and node readout RMS to obtain \(B,m\). Require the following strict inequality, with a uniform positive margin on the one-sided closed pieces,

\[
 u u' >
 \tfrac23\left[
  \|r_j\| x\omega_j(x)+x^2\omega_j(x)^2+
  a\big(J_0^2x+\|r_j\|\omega_j(x)\big)
 \right]+u e_j .                                                    \tag{1}
\]

Every sufficiently fine original population Euler trajectory then lies within \(u(t)\) of the polygon on this physical interval. To prove this, fix any sequence of fine steps tending to zero and realize its fixed programs together with the reference on a common initialized carrier. This construction uses countably many jointly generated queries and bounded forward and adjoint actions, as in [Chapter 3](../../docs/03-local-population.qmd#sec-docs-global-nonlinear-l4230). Alternatively jointly take the separate width limit for any reference/fine pair. Real steps present no restriction in the countable sequence construction. A finite-program test uses joint contractions including any fixed continuous cutoff above. The proof does not pass a growing program directly through a width limit.

Linearly interpolate the raw fine parameters. Their speeds have a bound \(V_T\) independent of the fine step on a compact finite interval, as in [the window test](triplet_window.md). Let \(D\) be the distance between the interpolants and let \(v\) be the difference between their preceding node states, one on each grid. Its distance from the interpolant difference is at most \(a_h=a+V_T h\). Thus \(\|v\|\le D+a_h\). The derivative of \(D^2/2\) is bounded by the sum of the signed comparison applied to \(v\), \(a_h\) times the unsigned velocity difference, and \(D e_j\). These terms give exactly the right side of (1) with \(a,x,u\) replaced by \(a_h,D+a_h,D\). At first contact with \(u\) the strict upper derivative comparison forbids crossing. The added \(V_T h\) is absorbed by the uniform slack, since each \(\chi_i\) is continuous at positive radii (its square is finite and concave as a function of \(d^2>0\)). The initial distance is zero. This proves the tube bound even when some fine lower backward rows concentrate.

There is a qualitative continuous-reference consequence with a weaker, time-integrated tail premise. Suppose an initialized strong solution on the common carrier is already given on \([0,T]\), with bounded middle norm and readout supremum. Suppose at almost every time each of its three reverse fields satisfies \(|\bar c_i(t)|\le A(t)+\sigma |Z_i(t)|\) with \(Z_i(t)\) marginally standard normal, fixed finite \(\sigma\), and measurable \(A(t)\ge0\) satisfying

\[
 \int_0^T \|\bar r(t)\| A(t)\,dt<\infty .
\]

Then all vanishing Euler meshes converge uniformly in the training metric to this solution. To verify the claim, if \(0\le q\le1\) and \(\mathbb E q\le s^2\le1\), Hölder gives \(\mathbb E[Z_i^2 q]\le C p\, s^{2(1-1/p)}\) for \(p\ge2\), using the Gaussian \(2p\)-moment. Choosing \(p=\max(2,\log(1/s^2))\) bounds the norm of \(\bar c_i\sqrt q\) by \(s[A(t)+C\sigma\sqrt{\log(e/s)}]\). Apply this with the squared gate difference and \(s=ld\). Thus, for small positive distances, the Jacobian change admits the bound \(C d[1+A(t)+\sqrt{\log(e/d)}]\) and independently the uniform bound \(2J_0\). On a uniform finite-time ball take \(x^2\omega(x)^2\le 4J_0^2 x^2\) in the signed estimate.

For rigor at zero distance, the scalar distances of the fine polygon from the reference are uniformly Lipschitz by their speed bounds. Extract any uniformly convergent subsequence, with limit \(D\). Use the signed estimate between the preceding fine state and the reference at the current time, at distance at most the interpolant distance plus \(V_T h\). Their difference from the interpolant difference contributes at most \(O_T(h)\) to the derivative of squared distance, since both velocities are bounded. Integrate and pass to the limit using the uniform Jacobian bound and the integrable residual-weighted coefficient. Up to the first positive small radius, \(Y=D^2\) satisfies

\[
 Y(t)\le C\int_0^t[1+\|\bar r(s)\|(1+A(s))]\,
       Y(s)[1+\sqrt{\log(e/Y(s))}]\,ds ,
 \qquad Y(0)=0 .
\]

The reciprocal of \(Y[1+\sqrt{\log(e/Y)}]\) has divergent integral at zero, by the substitution \(v=\log(e/Y)\). Scalar Osgood comparison forces \(D=0\) through the whole interval. Every subsequence therefore has just this uniform scalar limit. Existence of a reference through time 18 with the stated tail premise and the overlap margins remains open.

## Transfer to the snapshot

The cross-overlap in the [inverse-free test](triplet_window.md) is the sum of the readout and middle cross-Gram blocks

\[
 C(i,j)=\langle V_{*,i},V_j\rangle+
      \langle b_{*,i},b_j\rangle\langle H_{*,i},H_j\rangle .
\]

Use global bounds \(P,C_b\) as above for comparisons with the polygon at the same physical time, and \(m\) on the RMS of all readouts. For these \(C_b\) bounds take \(M\) as the polygon's readout supremum, bounded on each segment by its endpoints. Put \(K=P+m C_b+m^2\). If the errors at current time and snapshot time are \(d_t,d_*\), each entry of \(C\) changes by at most \(K(d_t+d_*)\). Indeed the readout factors have norms at most one, the backward factors at most \(m\), and the lower feature factors at most one. Apply Cauchy–Schwarz separately in each inner product. The snapshot self-Gram therefore has entry errors at most \(2K d_*\). Since a three-by-three matrix with entries bounded by \(q\) has operator norm at most \(3q\), the error in the least eigenvalue of \(L=C+C^\top-C(*,*)\) is bounded by \(6K(d_t+2d_*)\). For the readout-only matrix \(L_V\), replace \(K\) by \(P\).

Let the barred versions use the reference snapshot at 2.4. The reference polygon and its three forward and upper backward fields are continuous in RMS. Thus replacing 2.4 by its nearest fine node produces a discrepancy tending to zero uniformly in the time argument of the overlaps. The fine endpoint nearest above 18 is handled likewise. The tube and a Riemann sum on the fixed continuous reference now give sufficient, reference-only inequalities

\[
\begin{aligned}
 \int_4^{18}\!\left[\lambda_{\min}(\bar L(t))-
          6K\{u(t)+2u(2.4)\}\right]dt&\ge10.5,\\
 \lambda_{\min}(\bar L_V(18))-6P\{u(18)+2u(2.4)\}&\ge0.20 .
\end{aligned}
\]

Together with (1) these imply the population window criterion and hence the desired fitting conclusion. The reference overlaps need only be integrated to deterministic accuracy with adequate margins, using their time Lipschitz bounds or validated subdivisions.

## The radius test fails for canonical Euler reference steps from 0.005 to 0.12

Take the reference to be the exact width-first Euler program with constant physical step \(\Delta\), interpolated linearly in the raw parameters. The following obstruction holds for **every finite subdivision** of its Euler segments used to check (1), including the original grid. It uses no measurements of the later path.

At each reference state \(B\ge1\). Indeed the initialized middle action is an isometry on the infinite-dimensional subspace of square-integrable functions of the initial lower Gaussian row alone. For finitely many bounded such functions their joint forward outputs are centered Gaussian with their input Gram by the initial forward rule. Taking closures gives the isometry assertion. Each reference middle increment, including at an interpolated time, has finite rank because it is a finite sum of rank-one updates. The kernel of that increment contains a unit vector in the indicated subspace. On it the trained middle action still has norm one. Thus every allowable \(P\) is at least two. As \(C_b\ge1\) and \(M\ge0\), the displayed modulus satisfies \(\omega_j(x)\ge\sqrt{18}\,x\). Write \(c=2\sqrt{18}/3>2.8\). Inequality (1) forces

\[
 u'\ge e_j+c\|r_j\|(u+a)^2/u
 \ge e_j+c\|r_j\|u,\qquad
 u'\ge e_j+4c\|r_j\|a .                                      \tag{2}
\]

The readout-only reference lower matrix is at most the true reference readout Gram, whose diagonal entries are at most one. Hence its least eigenvalue is at most one. For the endpoint test above to pass, positivity of the radius and \(P\ge2\) require

\[
 u(18)\le U:=\frac{1-.20}{12}=\frac1{15}.
\]

Now consider the compulsory initial defect. Write \(K=\mathbb E[V_0V_0^\top]\) using the three values at one upper row as a column, and \(q=y^\top V_0\). For any three-vector \(p\) let \(\xi[p]\) be the hidden gradient of \(p^\top f\) at the two initialized layers and auxiliary readout \(q\). The [hidden-gradient identity](overlap_entry.md) and the [certified Gaussian integrals](overlap_gaussian.md) give \(\|\xi[y]\|^2>2.9803\) and \(.5868<y^\top Ky<.5869\). The initialized operator norm admits the upper bound 4 by the Gaussian-net estimate of [the window test](triplet_window.md). The three middle gradient rows with readout \(q\) each have norm at most \(\|q\|_2\), and the three lower rows each have norm at most \(4\|q\|_2\). Since \(K\) is positive semidefinite with trace at most three,

\[
 \|\xi[Ky]\|\le\sqrt{51}\|q\|_2\|Ky\|
 \le\sqrt{153}\,y^\top Ky<7.27 .
\]

On the entire first original segment the hidden layers stay initialized, \(\bar w(t)=(2t/3)q\), and \(\bar r(t)=(I-2tK/3)y\). For any checking point \(s\) on this segment its assigned velocity has zero hidden component, whereas the true hidden velocity there is

\[
 (4s/9)\big(\xi[y]-(2s/3)\xi[Ky]\big).
\]

For \(0\le s\le\Delta\le.12\) the preceding norm bounds yield \(e_j\ge .48s\). Also \(\|v_0\|=(2/3)\|q\|_2>.50\), where \(v_0\) is the velocity assigned on the whole first original segment. Every validation node on that segment satisfies \((1-2\Delta)\|y\|\le\|r_j\|\le\|y\|\) by the spectrum of \(K\). Thus on any of its checking subintervals starting at \(s\), the last bound in (2), with \(a=(t-s)\|v_0\|\), gives \(u'(t)\ge .48s+.48(t-s)=.48t\). It follows that \(u(\Delta)\ge.24\Delta^2\).

To propagate this error use the residuals at the **validation nodes themselves**. Write \(I(t)=\int_0^t\|r_{j(v)}\|\,dv\) where \(j(v)\) is the preceding checking node. By (2) and the assumed endpoint bound, \(\int_0^{18}e_{j(v)}\,dv\le U\). At each checking node the assigned readout velocity obeys

\[
 \|(v_j)_w\|_2\le(2/\sqrt3)\|r_j\|+e_j ,
\]

because each feature column has RMS at most one. Integration from zero bounds the reference readout RMS by \(2I(t)/\sqrt3+U\), even inside original Euler segments. At the preceding node the prediction norm is at most \(\sqrt3\) times the readout RMS. Since \(I\) is nondecreasing, this proves \(I'(t)\ge \|y\|-2I(t)-\sqrt3U\) almost everywhere. Integration gives

\[
 I(18)\ge \tfrac12(\sqrt{50}-\sqrt3/15)(1-e^{-36})>3.47 .
\]

The first segment contributes at most \(\Delta\sqrt{50}\). Integrating the first growth bound of (2) from \(\Delta\) to 18 therefore yields

\[
 u(18)\ge .24\Delta^2\exp\!\big[2.8(3.47-7.08\Delta)\big].
\]

The logarithm of the right side is concave in \(\Delta\), so its minimum on \([.005,.12]\) occurs at an endpoint. The values there exceed .089 and 5.2 respectively, both above \(U=1/15\). This contradicts the readout endpoint test. In particular the reference steps .03, .06 and .12 all fail even with arbitrarily fine validation subdivisions. This obstruction concerns the specified isotropic Jacobian modulus, radius barrier, and overlap-transfer allowance used together. It leaves finer reference steps, higher-order reference paths and directional overlap propagation open. It gives no counterexample to fitting on the original trajectory.
