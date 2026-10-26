# One analytic activation with a hierarchy of vanishing-loss traps

Status: internally derived partial result. This constructs infinitely many positive-loss attracting manifolds for one fixed admissible problem, with losses tending to zero. Every such manifold has a positive-probability basin from the exact zero-readout initialization plane at every fixed width. No probability lower bound uniform in width is proved.

The scientific inputs were the supervisor's problem statement and this route's fixed-width derivation. No other study, repository scientific source, or external literature was consulted. The model, mobilities, and notation are those explicitly defined in [fixed_width_traps.md](fixed_width_traps.md).

## Fixed activation, inputs, and labels

Use

\[
x_a=e_a,\qquad \phi_1(z)=\tanh z,\qquad
\phi_2(z)=3+\alpha(z)\cos z,\qquad
\alpha(z)=1-\frac{1}{2(1+z^2)},\qquad
y=(1,1,2)^\top.
\]

For real \(z\), \(1/2\le\alpha(z)<1\), so \(2<\phi_2(z)<4\). Both activations are nonlinear and holomorphic on the common strip \(|\operatorname{Im}z|<1/2\). The poles of \(\alpha\) are \(\pm i\), and those of \(\tanh\) are \(i\pi(j+1/2)\), so neither function has a pole in the closed strip of height \(1/2\).

Their first derivatives are bounded on that strip. For \(z=x+it\),

\[
|\cosh z|^2=\sinh^2x+\cos^2t\ge\cos^2(1/2),
\]

which bounds \(\phi_1'(z)=\operatorname{sech}^2z\). The rational functions \(\alpha\) and \(\alpha'\) have no poles in the closed strip and tend uniformly to \(1\) and \(0\), respectively, as \(|x|\to\infty\). They are therefore bounded there. Boundedness of \(\sin z\) and \(\cos z\) on a horizontal strip then bounds

\[
\phi_2'(z)=\alpha'(z)\cos z-\alpha(z)\sin z.
\]

## Infinitely many nondegenerate extrema

For positive real \(z\),

\[
\alpha(z)\to1,\qquad
\alpha'(z)=\frac{z}{(1+z^2)^2}\to0,\qquad
\alpha''(z)=\frac{1-3z^2}{(1+z^2)^3}\to0.
\]

For an integer \(j\), let

\[
I_j=(j\pi-\pi/4,j\pi+\pi/4),\qquad z=j\pi+u.
\]

On this interval,

\[
\begin{aligned}
\phi_2'(z)
&=(-1)^j[\alpha'(z)\cos u-\alpha(z)\sin u],\\
\phi_2''(z)
&=(-1)^j[(\alpha''(z)-\alpha(z))\cos u-2\alpha'(z)\sin u].
\end{aligned}
\]

For all sufficiently large \(j\), the bracket in the second line is strictly negative throughout \(I_j\). Indeed it converges uniformly, for \(|u|\le\pi/4\), to \(-\cos u\le-1/\sqrt2\). The bracket in the first line is positive at \(u=-\pi/4\) and negative at \(u=\pi/4\) for those same large \(j\). The intermediate value theorem and the fixed sign of \(\phi_2''\) therefore give exactly one critical point \(c_j\in I_j\). It is nondegenerate, a local maximum for even \(j\), and a local minimum for odd \(j\).

The critical-point equation gives

\[
\tan(c_j-j\pi)=\frac{\alpha'(c_j)}{\alpha(c_j)}\longrightarrow0.
\]

Since \(c_j-j\pi\in(-\pi/4,\pi/4)\), it follows that \(c_j-j\pi\to0\). For all sufficiently large integers \(k\), define

\[
a_k=c_{2k},\qquad b_k=c_{2k+1},\qquad
M_k=\phi_2(a_k),\qquad m_k=\phi_2(b_k).
\]

Then

\[
2<m_k<3<M_k<4,\qquad m_k\to2,\qquad M_k\to4,
\]

and \(\phi_2''(b_k)>0\), \(\phi_2''(a_k)<0\).

## Positive-loss attracting manifolds

Fix any such \(k\) and any width \(n\ge3\). Set

\[
v_k=(m_k,m_k,M_k)^\top,\quad
D_k=\|v_k\|^2=2m_k^2+M_k^2,\quad
\delta_k=2m_k-M_k>0,\quad
s_k=\frac{v_k^\top y}{D_k}=\frac{2(m_k+M_k)}{D_k}>0.
\]

Choose \(A\) so that \(H_1\) has rank three, set every row of \(Z=WH_1\) to \((b_k,b_k,a_k)\), and choose positive readouts with mean \(s_k\). The output and residual are

\[
f=s_kv_k,\qquad
r_k=f-y
=\frac{\delta_k}{D_k}(M_k,M_k,-2m_k)^\top.
\]

In particular \(r_k^\top v_k=0\), the first two residual coordinates are positive, and the third is negative. The loss is

\[
L_k=\frac13\|r_k\|^2
=\frac{2(2m_k-M_k)^2}{3(2m_k^2+M_k^2)}>0,
\qquad L_k\longrightarrow0.
\]

There are infinitely many distinct such loss values; if needed, select a subsequence that decreases strictly to zero.

These points are local minima. In a sufficiently small neighborhood of the chosen extrema, the first two feature coordinates are at least \(m_k\), and the third is at most \(M_k\). The residual signs above consequently give \(r_k^\top h_i^{(2)}\ge r_k^\top v_k=0\). With positive readouts, \(r_k^\top f\ge0\), so

\[
L-L_k
=\frac23r_k^\top(f-s_kv_k)+\frac13\|f-s_kv_k\|^2
\ge0.
\]

The minima form the local smooth manifold

\[
\mathcal M_{n,k}
=\{Z_i=(b_k,b_k,a_k),\ n^{-1}\textstyle\sum_iw_i=s_k,\ w_i>0\}.
\]

As in the fixed-width note, rank three of \(H_1\) provides independent local \(Z\) coordinates. The changed Hessian is

\[
\begin{aligned}
D^2L[\delta Z,\delta w]^2
={}&\frac23D_k\left(\frac1n\sum_i\delta w_i\right)^2\\
&+\frac{2}{3n}\sum_iw_i\left[
r_{k,1}\phi_2''(b_k)(\delta Z_{i1})^2
+r_{k,2}\phi_2''(b_k)(\delta Z_{i2})^2
+r_{k,3}\phi_2''(a_k)(\delta Z_{i3})^2
\right].
\end{aligned}
\]

Every displayed coefficient of a squared normal coordinate is strictly positive. The Hessian kernel is exactly the tangent space to \(\mathcal M_{n,k}\). The elementary Taylor, energy, and trajectory-length argument in the fixed-width note therefore applies, with constants now depending on both \(n\) and \(k\): each specified minimum has an open neighborhood whose trajectories converge to \(\mathcal M_{n,k}\). The argument requires positivity for each fixed pair \((n,k)\), which the formulas prove; it supplies no positive lower bound as \(k\to\infty\).

## Exact zero readout, strict descent, and both hidden features moving

Use the concrete rank-three \(A_*\) from the fixed-width note: its first three rows are \(\operatorname{arctanh}(1/2)e_a^\top\), and all others are zero. Thus the first three rows of \(H_{1,*}\) form \(\tfrac12I_3\). Set every row of \(W_*\) to have first three entries \((2b_k,2b_k,2a_k)\), with remaining entries zero. This gives the required \(Z\).

With exact initial \(w=0\), the hidden layers remain fixed because \(\phi_2'\) vanishes at the chosen extrema. Every readout then obeys

\[
\dot w_i=\frac23D_k(s_k-\bar w),\qquad
w_i(t)=s_k\bigl(1-e^{-2D_kt/3}\bigr).
\]

This trajectory converges to \(\mathcal M_{n,k}\). Finite-time continuity of the solution map pulls an attracting neighborhood back to a nonempty open set of initial \((A,W)\) on the exact plane \(w=0\). The Gaussian density is strictly positive everywhere, so the event has positive probability for every fixed \((n,k)\).

Strict initial descent holds for all hidden initializations:

\[
\dot L(0)=-\frac{4}{9n}\|H_2(0)y\|^2<0,
\]

because every feature and label is positive.

For actual feature motion, perturb only \(W_{11}\) by \(2\varepsilon\). This changes only \(Z_{11}\), to \(b_k+\varepsilon\). Since \(\phi_2''(b_k)>0\), sufficiently small nonzero \(\varepsilon\) gives \(d=\phi_2'(b_k+\varepsilon)\ne0\). Let \(c=\dot w(0)=\tfrac23H_2(0)y\), whose components are positive. Exactly as derived in the fixed-width note, and using \(y_1=1\),

\[
\ddot H_{1,j1}(0)=\frac23c_1d\,\phi_1'(A_{j1})^2W_{1j},
\]

and

\[
\ddot H_{2,11}(0)
=\frac23c_1d^2\left[
\frac{\|h_1^{(1)}\|^2}{n}
+\sum_jW_{1j}^2\phi_1'(A_{j1})^2
\right]>0.
\]

Row one of \(W\) is nonzero, and \(\phi_1'>0\) on the real line, so \(\ddot H_1(0)\ne0\) as well. The perturbation can be made inside the open attraction basin. Nonvanishing of both feature accelerations persists on a smaller nonempty open set, again of positive Gaussian probability.

## Strict covariance positivity and realizability

The first-layer recursive Gaussian covariance is again \(Q_1=qI_3\), where \(q=\mathbb E[\tanh^2G]>0\) for \(G\sim N(0,1)\). For independent \(Z_a\sim N(0,q)\),

\[
Q_2=\operatorname{Var}(\phi_2(Z_1))I_3
+\mathbb E[\phi_2(Z_1)]^2\mathbf1\mathbf1^\top\succ0.
\]

The variance is strictly positive because \(\phi_2\) is continuous and nonconstant and the Gaussian density is positive on every interval.

For realizability at any width \(n\ge3\), choose a rank-three \(H_1\) and choose three feature rows with value \(M_k\) on their respective diagonal coordinate and \(m_k\) on the other two coordinates. The required preactivations use \(a_k,b_k\), and rank three permits solving for the corresponding rows of \(W\). Their feature matrix is

\[
B_k=(M_k-m_k)I_3+m_k\mathbf1\mathbf1^\top.
\]

Its eigenvalues are \(M_k-m_k>0\) and \(M_k+2m_k>0\), so it is invertible. Taking the first three readouts to be \(nB_k^{-1}y\) and all others zero realizes \(f=y\) exactly.

## The unresolved probability quantifier

What is proved is

\[
\text{for every fixed }n\ge3\text{ and every sufficiently large }k,
\quad
\mathbb P\bigl(L(\infty)=L_k>0,\ \ddot H_1(0)\ne0,\ \ddot H_2(0)\ne0\bigr)>0.
\]

The required conjecture instead asks for a single fixed admissible problem with

\[
\liminf_{n\to\infty}\mathbb P(L(\infty)>0)>0.
\]

The former statement does not imply the latter. Even countably many positive-probability basins can have a total probability tending to zero with \(n\). No lower bound on the union of the actual attraction basins is available here.

There is a precise obstruction to obtaining that lower bound merely by summing the evident neighborhoods where all rows start near one common well. Let

\[
C_k=I_{2k+1}\times I_{2k+1}\times I_{2k}\subset\mathbb R^3.
\]

These boxes are pairwise disjoint. Conditional on \(A\), the rows of the initial \(Z=WH_1\) are independent centered Gaussian vectors with covariance \(Q_{1,n}=H_1^\top H_1/n\). Let \(p_k(A)\) be the probability of one row belonging to \(C_k\). Then

\[
\mathbb P(\text{all rows belong to some common }C_k\mid A)
=\sum_kp_k(A)^n.
\]

On \((Q_{1,n})_{11}\ge q/2\), projecting to the first coordinate bounds every \(p_k(A)\) by

\[
\rho=\mathbb P\bigl(|N(0,q/2)|\le\pi/4\bigr)<1,
\]

because each first-coordinate interval has length \(\pi/2\), and the centered interval maximizes the mass of a Gaussian interval of that length. Disjointness gives \(\sum_kp_k(A)\le1\), so

\[
\sum_kp_k(A)^n\le\rho^{n-1}.
\]

Finally, \((Q_{1,n})_{11}\) is the mean of \(n\) independent bounded variables \(\tanh^2G_i\), each with mean \(q\). Chebyshev's inequality gives

\[
\mathbb P((Q_{1,n})_{11}<q/2)\le\frac{4}{nq^2},
\]

and consequently

\[
\mathbb P(\text{all rows start in some common }C_k)
\le\rho^{n-1}+\frac{4}{nq^2}\longrightarrow0.
\]

The initial neighborhoods used in the local proofs can be shrunk to this common-box event. Thus simply summing those particular neighborhood events cannot prove the conjecture. This is not an upper bound on the full failure probability: attraction basins might include initial configurations spanning many wells, and no argument here controls those configurations or the coupled first-layer dynamics.

The hierarchy therefore establishes the logical compatibility of analytic activations, exact zero readout, and arbitrarily small positive finite-width limiting losses. It leaves open the essential dynamical and probabilistic step needed to make those failures occur with a probability bounded below as width grows.
