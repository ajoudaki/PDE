# Quantitative historical geometry for finite population Euler steps

Status: exact algebraic invariants and comparator identities; the requested
unconditional fitting theorem remains open. No experiment, continuous-time
limit, or frozen-feature replacement is used. The supervisor supplied only the
model and finite polynomial Gaussian-program theorem in the assignment. Required
process and presentation skills were read; no other study, maintained scientific
chapter, or external scientific source was consulted. After the initial
historical invariant was reported, the supervisor supplied the comparator-regret
idea and requested the comparator-increment and one-sided-sign checks below.
The supervisor subsequently supplied the candidate reachable contraction in
Section 7; its constants were independently rederived here from the updates.

## 1. Model and claim boundary

There are three unit inputs \(x_a\in\mathbb R^3\), no two parallel or
antiparallel, and fixed labels \(y\in\mathbb R^3\). At width \(n\),
\(A_k\in\mathbb R^{n\times3}\), \(W_k\in\mathbb R^{n\times n}\),
and \(w_k\in\mathbb R^n\), with forward pass

\[
 z_{a,k}=A_kx_a,\qquad u_{a,k}=\phi(z_{a,k}),\qquad
 v_{a,k}=W_ku_{a,k},\qquad H_{a,k}=\phi(v_{a,k}),\qquad
 f_{a,k}=n^{-1}w_k^\top H_{a,k},\qquad \phi(t)=t^2/\sqrt3.
\]

The residual is \(r_{a,k}=f_{a,k}-y_a\), and
\(L_k=\frac13\sum_a r_{a,k}^2\). Initialization is as in the assignment:
independent Gaussian entries of \(A_0\) have variance one, those of \(W_0\)
have variance \(1/n\), and \(w_0=0\). Let \(\tau=2h/3\). Simultaneous
Euler updates with mobilities \((n,1,n)\) are

\[
\begin{aligned}
 w_{k+1}&=w_k-\tau\sum_a r_{a,k}H_{a,k},\\
 W_{k+1}&=W_k-\frac{\tau}{n}\sum_a r_{a,k}p_{a,k}u_{a,k}^\top,
 &p_{a,k}&=w_k\odot\phi'(v_{a,k}),\\
 A_{k+1}&=A_k-\tau\sum_a r_{a,k}
   \bigl(\phi'(z_{a,k})\odot b_{a,k}\bigr)x_a^\top,
 &b_{a,k}&=W_k^\top p_{a,k}.
\end{aligned}
\]

Every statement below concerns the width-first population limit for a separately
fixed finite \(h>0\) and finite number of steps. The supplied polynomial-program
theorem identifies finite joint moments with the correctly conditioned Gaussian
source construction. It does not supply a bound uniform in the step count.
After taking this limit, the same neuron-level symbols denote their scalar
population coordinates, and \(u_k=(u_{a,k})_{a=1}^3\),
\(H_k=(H_{a,k})_{a=1}^3\). Norms of population random variables are
\(L^2\) norms. In the row representation below, \(A_k(\eta,\zeta)\)
denotes a single population first-layer row, as a vector in \(\mathbb R^3\).

The target is the existence, for each admissible \((x,y)\), of finite \(h,K\),
independent of width, with \(L_K\le L_0/2\). The arguments below do not prove
that target. If \(y=0\), the target is immediate at initialization; the
nontrivial statements concern \(y\ne0\).

## 2. A quantitative invariant of the entire first-layer history

Fix a horizon \(K\). Write all reverse Gaussian sources used before step \(K\)
as linear functions of a standard Gaussian vector \(\zeta\), independent of
the initial row \(\eta\sim N(0,I_3)\). This includes singular source
covariances: a rectangular covariance factor is sufficient. There are at most
\(3K\) such source coordinates. The supplied representation is

\[
 b_{a,k}=T_{a,k}+\sum_{s\le k,b}\Lambda_{ak,bs}u_{b,s},
\]

with deterministic coefficients. When \(\zeta=0\), every \(T_{a,k}\)
vanishes. Induction in the row update then gives the exact Taylor identities

\[
 A_k(\eta,0)=\eta+O(|\eta|^3),\qquad
 u_{a,k}(\eta,0)=\frac{(x_a^\top\eta)^2}{\sqrt3}+O(|\eta|^4).
 \tag{2.1}
\]

Indeed, the induction hypothesis makes each \(u_{b,s}\) quadratic to lowest
order, hence \(b_{a,k}(\eta,0)\) quadratic to lowest order. Multiplication by
\(\phi'(z_{a,k})\), which is linear to lowest order, changes only cubic and
higher terms of the row. This argument uses all stored memories, without
discarding their signs or replacing the Gaussian sources.

Here is an explicit bounded form of Taylor-coefficient extraction. Let
\(\mathcal P_{D,d}\) denote the real polynomials of degree at most \(D\)
in \(d\) independent standard Gaussian variables. For \(\ell\le d\), put

\[
 \mathcal B_\ell(P)_{ij}=\tfrac12\partial_i\partial_j P(0),
 \quad 1\le i,j\le\ell,
\]

and define the finite constant

\[
 C_\ell(D,d)^2=\frac14\sum_{i,j\le\ell}
   \sum_{|\alpha|\le D}
   \left|\left.\partial_i\partial_j
      \frac{\operatorname{He}_\alpha(z)}{\sqrt{\alpha!}}
      \right|_{z=0}\right|^2.
 \tag{2.2}
\]

In (2.2), the derivative is taken before evaluation at zero;
\(\operatorname{He}_\alpha\) are the probabilists' product Hermite
polynomials. Their normalized versions form an orthonormal basis of
\(\mathcal P_{D,d}\). Expanding \(P\) in that basis and applying
Cauchy–Schwarz to each matrix entry proves

\[
 \|\mathcal B_\ell(P)\|_F^2
 \le C_\ell(D,d)^2\,\mathbb E[P^2].
 \tag{2.3}
\]

For completeness, if \(N=\lfloor D/2\rfloor\ge1\), the sum has the explicit
form

\[
 C_\ell(D,d)^2=\frac\ell4\left[
 (\ell+1)\frac{(d/2+3)_{N-1}}{(N-1)!}
 +\mathbf1_{N\ge2}\frac{(d/2+3)_{N-2}}{(N-2)!}\right],
 \tag{2.4}
\]

where \((a)_j=a(a+1)\cdots(a+j-1)\) and \((a)_0=1\). To check (2.4),
use \(\operatorname{He}_{2m}(0)^2/(2m)!=\binom{2m}{m}/4^m\), whose
generating function is \((1-t)^{-1/2}\). The generating functions for a
diagonal second derivative and an ordered off-diagonal second derivative are,
respectively, \(t(2+t)(1-t)^{-d/2-2}\) and
\(t(1-t)^{-d/2-2}\). Sum over the \(\ell\) diagonal and
\(\ell(\ell-1)\) off-diagonal entries, then sum coefficients up to \(N\).

Set

\[
 R_{ab}=x_a^\top x_b,\qquad
 \delta_X=\lambda_{\min}(R\odot R)>0.
\]

The positivity assertion needs only the stated pairwise geometry. A linear
dependence among the three matrices \(x_ax_a^\top\) must have coefficients
of both signs. One side then has one rank-one summand. If the other side has
two nonzero summands, their nonparallel directions give rank two; if it has
one, the two input directions are parallel. Both contradict the assumptions.
Thus the three matrices are linearly independent, and their Frobenius Gram
matrix \(R\odot R\) is positive definite.

Let \(F\) be the vector containing all \(u_{a,s}\), \(0\le s\le K\), and
let \(M\) map a vector of history coefficients to its three sums over time:
\((Mc)_a=\sum_{s=0}^Kc_{a,s}\). Let
\(U_{\le K}=\mathbb E[FF^\top]\). For any such coefficient vector,
(2.1)–(2.3) give

\[
 c^\top U_{\le K}c
 \ge \frac{\delta_X}{3C_3(D_-,d_-)^2}\,\|Mc\|_2^2,
 \qquad
 U_{\le K}\succeq\beta_K M^\top M,
 \quad
 \beta_K=\frac{\delta_X}{3C_3(D_-,d_-)^2}.
 \tag{2.5}
\]

Valid coarse choices are \(d_-=3+3K\) and \(D_-=2\cdot3^K\).
The degree bound follows from the row recursion: if the previous maximum row
degree is \(d\ge1\), the next is at most \(3d\). All coefficient values,
residuals, and source covariances are absent from (2.5). In particular,
\(\mathbb E[u_k u_k^\top]\succeq\beta_K I_3\) for every \(k\le K\).

This is stronger than separate strict positivity: it controls arbitrary linear
combinations of the complete history, modulo combinations whose coefficients
sum to zero for each sample.

## 3. Common duals, Schur complements, and top-layer comparators

There are minimum-norm bottom-history dual functions

\[
 \psi=M U_{\le K}^{\dagger}F,
 \qquad \mathbb E[u_{a,s}\psi_b]=\delta_{ab},
 \qquad D_{\rm dual}=\mathbb E[\psi\psi^\top]
       =M U_{\le K}^{\dagger}M^\top.
 \tag{3.1}
\]

Here and below a dagger denotes the Moore–Penrose inverse.
Equation (2.5) implies \(\ker U_{\le K}\subseteq\ker M\), so the constraints
in (3.1) are consistent. Equivalently, apply the bounded Taylor functional to
the span of \(F\) and take its finite-dimensional Riesz representative.
Its norm bound gives

\[
 D_{\rm dual}\preceq\beta_K^{-1}I_3.
 \tag{3.2}
\]

Represent all forward Gaussian sources as
\(G_{a,s}=\ell_{a,s}^\top\xi\), for a standard Gaussian \(\xi\), with
\(\ell_{a,s}^\top\ell_{b,t}=\mathbb E[u_{a,s}u_{b,t}]\). The isometry
between these two finite spans sends \(\psi_b\) to a vector \(q_b\) satisfying

\[
 q_b^\top\ell_{a,s}=\delta_{ab},\qquad
 q_b^\top q_c=(D_{\rm dual})_{bc}.
 \tag{3.3}
\]

The forward history representation and \(w_0=0\) give a second exact Taylor
identity:

\[
 v_{a,s}(\xi)=\ell_{a,s}^\top\xi+O(|\xi|^3),\qquad
 H_{a,s}(\xi)=\frac{(\ell_{a,s}^\top\xi)^2}{\sqrt3}
                 +O(|\xi|^4).
 \tag{3.4}
\]

For induction, \(w_s\) starts at degree at least two, so each
\(p_{a,s}=w_s\phi'(v_{a,s})\) starts at degree at least three. Thus learned
forward memories do not change the linear Taylor term of \(v\).

On the finite polynomial space containing all \(H_{a,s}\), define

\[
 \mathcal F_y(P)=\sqrt3\sum_b y_b\,
       q_b^\top\bigl(\tfrac12\nabla^2P(0)\bigr)q_b.
 \tag{3.5}
\]

Equations (3.3)–(3.4) prove \(\mathcal F_y(H_{a,s})=y_a\) for every
sample and every stored time. The finite-dimensional Riesz representative
\(g_K\) of this functional is therefore a common readout comparator:

\[
 \mathbb E[g_KH_{a,s}]=y_a\quad(s\le K).
 \tag{3.6}
\]

Rotate the Gaussian coordinates so that the span of the three \(q_b\) lies
in its first three coordinates. Formula (2.3) and
\(\|\sum_b y_bq_bq_b^\top\|_F
 \le\lambda_{\max}(D_{\rm dual})\|y\|_2\) give the explicit estimate

\[
 \|g_K\|_2^2
 \le3C_3(D_+,d_+)^2\beta_K^{-2}\|y\|_2^2,
 \qquad d_+\le3(K+1),\quad D_+\le2\cdot3^K.
 \tag{3.7}
\]

The degree bounds are deliberately coarse. The top-degree recurrence can be
sharpened, but that does not remove the growing-horizon problem. Formula (3.7)
also proves a complete-history top Gram bound, and in particular

\[
 Q_s:=\mathbb E[H_sH_s^\top]
 \succeq\frac{\beta_K^2}{3C_3(D_+,d_+)^2}I_3
 \qquad(s\le K).
 \tag{3.8}
\]

The comparator is a proof witness, not an altered training rule. Its
construction is allowed to inspect the finite trajectory for the purpose of
an inequality, but an existence proof for a successful \((h,K)\) still needs
an adequate quantitative bound on its norm.

The exact cost of extending minimum-norm duals has a useful Schur formula.
Suppose old features have Gram matrix \(U\), old dual covariance
\(D=M U^\dagger M^\top\), and three appended features have cross Gram
\(C\) and own Gram \(Q\). Put

\[
 S=Q-C^\top U^\dagger C,\qquad
 B=C^\top U^\dagger M^\top.
\]

Then consistency of the extended constraints gives
\(\operatorname{ran}(I-B)\subseteq\operatorname{ran}S\), and

\[
 D_{\rm new}=D+(I-B)^\top S^\dagger(I-B).
 \tag{3.9}
\]

To verify this even when matrices are singular, subtract from the appended
features their orthogonal projections on the old span. Their covariance is
\(S\); their pairing with every old dual is zero. Add to the old duals the
minimum-norm linear combination of these innovations realizing mismatch
\(I-B\). The two terms are orthogonal, giving (3.9). The same formula applies
to top-feature duals and, after contraction with \(y\), to the squared norm
of the minimum-norm common target comparator. The increment is nonnegative;
the identity alone supplies no upper bound on it.

## 4. Exact readout regret and its two quantitative gaps

For a fixed common comparator satisfying (3.6), the population readout update
has the exact identity

\[
 \|w_{s+1}-g_K\|_2^2
 =\|w_s-g_K\|_2^2-2\tau\|r_s\|_2^2
                  +\tau^2r_s^\top Q_s r_s.
 \tag{4.1}
\]

This follows by expanding the square and using
\(\mathbb E[(w_s-g_K)H_{a,s}]=f_{a,s}-y_a=r_{a,s}\).
Consequently, if \(\tau\lambda_{\max}(Q_s)\le1\) through the horizon,

\[
 \tau\sum_{s<K}\|r_s\|_2^2\le\|g_K\|_2^2.
 \tag{4.2}
\]

Neither missing estimate can be omitted: the hypotheses given in the assignment
do not bound \(\lambda_{\max}(Q_s)\) uniformly over a growing horizon, and
the explicit norm bound (3.7) grows rapidly with \(K\). It does not establish
\(\|g_K\|_2^2<\tfrac12\tau K\|y\|_2^2\), which would force one of the
residual norms below its desired threshold. Finite moments for each fixed
\((h,K)\) do not imply either required inequality for some successful choice.

## 5. The exact-comparator increment is not an Euler-size error

There is a direct obstruction to charging each increment (3.9) to a term of
order \(h\|r_s\|_2^2\). Let \(U=\mathbb E[u_0u_0^\top]\) and
\(Q_0=\mathbb E[H_0H_0^\top]\). Gaussian fourth moments give

\[
 U_{ab}=\frac{1+2R_{ab}^2}{3},\qquad
 (Q_0)_{ab}=\frac{1+2U_{ab}^2}{3}.
 \tag{5.1}
\]

Choose a nonzero eigenlabel \(Q_0y=\lambda y\). The minimum-norm initial
comparator and first readout slope are

\[
 g_0=\lambda^{-1}\sum_a y_aH_{a,0},\qquad
 \bar w=\frac23\sum_a y_aH_{a,0}=\frac{2\lambda}{3}g_0,
 \qquad w_1=h\bar w.
\]

Because the initialization readout vanishes, \(H_1=H_0\) exactly. At the
second update, hidden parameters first move, and their finite polynomial
expansion gives

\[
 H_{a,2}=H_{a,0}+h^2D_a+O_{L^2}(h^3).
 \tag{5.2}
\]

The meaning of \(D\) is explicit: evaluate the hidden parameter gradients at
\((A_0,W_0)\) using the readout \(\bar w\), holding those readout values
fixed during hidden-weight differentiation, and move these parameters in the
direction \(\frac23\sum_b y_b\nabla_{\rm hidden}f_b\) with their stated
mobilities, and differentiate the features in that direction. Formula (5.2)
can also be obtained directly by substitution into the Euler updates.
There is no time-limit assertion here: step count two is fixed, all expressions
are finite polynomials in \(h\), and joint coefficient moments are covered by
the supplied finite-program theorem.

Let \(K_{\rm hidden}(\bar w)\) be the corresponding population hidden
tangent Gram matrix. Explicitly, with
\(\bar p_a=\bar w\phi'(G_{a,0})\) and
\(Z_a=x_a^\top\eta\), and
\(\bar b_a=W_0^\top\bar p_a\) interpreted through the supplied population
construction,

\[
 (K_{\rm hidden})_{ab}
 =U_{ab}\mathbb E[\bar p_a\bar p_b]
  +R_{ab}\mathbb E[\phi'(Z_a)\phi'(Z_b)\bar b_a\bar b_b].
\]

The chain rule gives

\[
 \mathbb E[\bar wD_a]
 =\frac23\sum_b(K_{\rm hidden}(\bar w))_{ab}y_b,
 \qquad
 m:=\sum_a y_a\mathbb E[g_0D_a]
 =\lambda^{-1}y^\top K_{\rm hidden}(\bar w)y>0.
 \tag{5.3}
\]

The strict inequality does not require the first-layer contribution. The
second-hidden-matrix contribution is

\[
 K^W_{ab}=U_{ab}\,\mathbb E[\bar p_a\bar p_b],
 \qquad\bar p_a=\bar w\phi'(G_{a,0}).
\]

Here \(U\succ0\), and each \(\mathbb E[\bar p_a^2]>0\): the product of
the nonzero readout polynomial and a nondegenerate Gaussian coordinate cannot
vanish identically. The Schur product identity implies
\(K^W\succeq\lambda_{\min}(U)
\operatorname{diag}(\mathbb E\bar p_a^2)\succ0\). The first-layer term is
another Gram matrix, hence positive semidefinite.

Let \(g_{\rm new}\) be the minimum-norm comparator satisfying both the
initial and step-two constraints. Its increment \(d=g_{\rm new}-g_0\) is
orthogonal to the initial feature span. Therefore

\[
 \|g_{\rm new}\|_2^2-\|g_0\|_2^2=\|d\|_2^2
 \ge
 \frac{\left|\mathbb E\left[g_0\sum_a y_a(H_{a,2}-H_{a,0})\right]\right|^2}
 {\mathbb E\left[\left(\sum_a y_a(H_{a,2}-H_{a,0})\right)^2\right]}.
\]

Using (5.2)–(5.3) yields

\[
 \liminf_{h\downarrow0}
  \bigl(\|g_{\rm new}\|_2^2-\|g_0\|_2^2\bigr)
 \ge\frac{m^2}{\mathbb E[(\sum_a y_aD_a)^2]}>0.
 \tag{5.4}
\]

The denominator is finite and positive because its pairing with \(g_0\) is
\(m>0\). A concrete admissible example is \(x_a=e_a\),
\(y=(1,1,1)\), for which \(\lambda=49/27\).

Thus an upper bound on this comparator increment by
\(C h\|r_s\|_2^2\), with \(C\) independent of small \(h\), is false.
The mismatch is of order \(h^2\), but the innovation covariance is of order
\(h^4\); inversion cancels the small factor. This defeats that proposed
absorption estimate. It is not a counterexample to fitting.

## 6. A fixed one-sided comparator avoids that cost, but its sign is open

For the fixed initial comparator
\(g_0=\sum_a(Q_0^{-1}y)_aH_{a,0}\), set
\(m_{a,s}=\mathbb E[g_0H_{a,s}]\). The exact alternative to (4.1) is

\[
 \|w_{s+1}-g_0\|_2^2
 =\|w_s-g_0\|_2^2-2\tau\|r_s\|_2^2
  +2\tau r_s^\top(m_s-y)+\tau^2r_s^\top Q_s r_s.
 \tag{6.1}
\]

The sufficient one-sided condition is
\(r_s^\top(m_s-y)\le0\); exact interpolation at every time is stronger
than needed. For the eigenlabels in Section 5, the leading first-motion term
is favorable, since \(r_2=-y+O(h)\) and
\(y^\top(m_2-y)=h^2m+O(h^3)\), with \(m>0\).

For arbitrary labels the same calculation produces a mixed, rather than
same-readout, tangent pairing. Write \(c=Q_0^{-1}y\),
\(g_0=\sum_a c_aH_{a,0}\), and
\(\bar w=\frac23\sum_a y_aH_{a,0}\). The matrix-layer pairing is
\((K_{\rm cross}^W)_{ab}=U_{ab}
\mathbb E[g_0\bar w\phi'(G_{a,0})\phi'(G_{b,0})]\), and satisfies

\[
 y^\top K_{\rm cross}^W(g_0,\bar w)y
 =\frac43\mathbb E\left[
   g_0\bar w\,(y\odot G_0)^\top U(y\odot G_0)\right].
 \tag{6.2}
\]

The quadratic factor is nonnegative. The product \(g_0\bar w\) need not
have one sign. For example, with \(x_a=e_a\) and \(y=(1,0,0)\),

\[
 c=\left(\frac{513}{392},-\frac{297}{784},-\frac{297}{784}\right).
\]

Consequently \(g_0\bar w<0\) on a positive-Gaussian-measure set where
\(G_1\ne0\) is small and \(G_2^2+G_3^2\) is large. This observation
does not prove that the expectation (6.2) is negative; it identifies the
missing step in a pointwise-positivity argument. Positive semidefiniteness of
same-readout tangent Grams does not establish the sign of this mixed pairing.
Even a favorable sign at the first feature-motion step would leave later
residual rotation and the quadratic Euler correction in (6.1) uncontrolled.

## 7. A reachable first-layer Gram contraction

The absence of a monotone-Gram argument is not merely an issue with the coarse
Taylor bound. Take \(x_a=e_a\) and \(y=(1,-3,0)\). At initialization the
three first-layer coordinates \(Z_a\) are independent standard Gaussians.
Write \(S_y=\sum_b y_b\), and retain \(U\) from (5.1), with diagonal one
and off-diagonal \(1/3\). The first nonzero backward vector has the exact
population representation

\[
 b_{a,1}=T_{a,1}+\frac{2\tau}{3}
      \left(S_yu_{a,0}+2\sum_b y_bU_{ab}u_{b,0}\right).
 \tag{7.1}
\]

This coefficient follows directly by differentiating
\(p_{a,1}=(2\tau/3)G_a\sum_b y_bG_b^2\) with respect to each initial
forward Gaussian source and taking its expectation. The root \(Z\) is
independent of the centered reverse source \(T_1\), whose covariance is of
order \(\tau^2\).

The orthogonal input geometry makes the root-coordinate update diagonal in
the sample index. As \(r_{a,1}=-y_a+O(\tau)\), its deterministic
order-\(\tau^2\) term is

\[
 z_{a,2}-Z_a
 =\frac{4\tau^2}{9}y_aZ_a
       \left(S_yZ_a^2+2\sum_b y_bU_{ab}Z_b^2\right)
   +\frac{2\tau}{\sqrt3}y_aZ_aT_{a,1}+O_{L^p}(\tau^3)
 \tag{7.2}
\]

for each fixed finite \(p\). The displayed reverse-source term has mean-zero
pairing with every function of \(Z\), so its first contribution to the fourth
moment is order \(\tau^4\). Since
\(\mathbb E Z_a^6=15\) and
\(\mathbb E Z_a^4Z_b^2=3\) for \(a\ne b\), expansion of
\(\mathbb E[u_{a,2}^2]=\frac13\mathbb E[z_{a,2}^4]\) gives

\[
 \mathbb E[u_{a,2}^2]
 =1+\frac{16\tau^2}{27}y_a(17S_y+28y_a)+O(\tau^3).
 \tag{7.3}
\]

For the chosen labels, \(S_y=-2\), hence

\[
 \mathbb E[u_{1,2}^2]
 =1-\frac{32}{9}\tau^2+O(\tau^3)
 =1-\frac{128}{81}h^2+O(h^3).
\]

Thus the first-layer current Gram is not Loewner-monotone along the actual
population Euler trajectory, even at the first feature-motion step. This
counterexample concerns monotonicity only; it neither disproves a weaker
uniform lower bound nor disproves fitting or the one-sided comparator sign.

The highest-leverage remaining estimate for this route is a bound on
the accumulated one-sided comparator violation together with the actual Euler
correction, strong enough to force finite loss reduction. The historical
invariants, exact Schur formula, and finite-moment theorem do not presently give
that bound. The universal half-loss theorem and its stronger target remain
unproved by this route.
