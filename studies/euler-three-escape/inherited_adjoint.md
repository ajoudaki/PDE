# A finite-horizon bound on inherited lower errors in the three predictions

Consider the initialized scale-one triplet with unit inputs \(x_1=e_1,
x_2=e_2,x_3=(3e_1+4e_2)/5\), labels \(y=(3,4,-5)^\top\),
activation \(\phi=\tanh\), and physical velocity factor \(a=2/3\).
Write \(g=\phi'\), \(l=\sup|g'|=4/(3\sqrt3)\). On the lower and upper row probability spaces the fields are

\[
 H_i=\phi(A\cdot x_i),\quad Z_i=WH_i,\quad V_i=\phi(Z_i),\quad
 b_i=w g(Z_i),\quad c_i=W^*b_i,\quad f_i=\langle w,V_i\rangle,\quad r_i=y_i-f_i .
\]

The lower weight \(A\) is a planar row, \(w\) is the scalar readout and \(W=W_0+D\) acts from lower to upper row fields. The initial middle action \(W_0\) is Gaussian, \(D(0)=0\), and \(w(0)=0\). Brackets and unmarked row norms refer to expectation and RMS on the relevant rows. The middle increment uses the Hilbert–Schmidt norm. Fix one finite reference polygon up to physical time \(T\), with the same initialization. Freeze its fields and residuals at the preceding checking node \(j=j(t)\) and denote them by bars. Evaluate all barred fields with the original lifted middle action. A checking grid can subdivide the polygon. Denote its assigned readout and middle velocities by \(v_{w,j},v_{D,j}\).

Every sequence of width-first Euler programs with steps tending to zero has a subsequence realized by a strong solution on a larger carrier, with uniform convergence of its predictions and feature overlaps. The initial middle action and its adjoint restrict there to the original actions on the embedded row spaces. One can include the finite reference when choosing these spaces. Thus its fields and their laws are identical in every such comparison. The following bounds apply to every realized solution and hence give uniform limiting enclosures for the Euler observables. [Subsequential realization and operator restrictions](overlap_limit.md)

## A planar row equation over the entire checking grid

For each lower reference row define the three piecewise constant coefficients \(p_i(t)=a\bar r_i\bar c_i\). For a time-dependent real control \(u=(u_1,u_2,u_3)\) of finite squared integral, solve the ordinary planar equation from the initialized row \(A_0\),

\[
 \dot z=\sum_{i=1}^3(p_i(t)+u_i(t))g(z\cdot x_i)x_i,
 \qquad z(0)=A_0.                                                   \tag{1}
\]

For each row its right side has integrable size and integrable Lipschitz constant in \(z\), giving a unique absolutely continuous solution. Taking \(u_i=a r_i c_i-p_i\) recovers the actual lower row for almost every row and every time by the strong lower evolution and Fubini. This control can depend on the extra variables of the larger carrier. Only its expected energy \(\mathbb E\int_0^t|u(s)|^2ds\) will enter the estimate.

For any bounded terminal function \(\Phi(z)\) specified by a reference row, let, at a proposed nonnegative control budget \(b\),

\[
 {\cal B}_t(\Phi,b)=\inf_{\lambda>0}\left\{\lambda b+
  \mathbb E\sup_{u\in L^2([0,t];\mathbb R^3)}
  \left[\Phi(z_u(t))-\lambda\int_0^t |u|^2ds\right]\right\}.        \tag{2}
\]

The supremum is taken separately at each reference row. For the continuous terminal functions used here the supremum equals the one on a countable dense subset of controls, by continuous dependence for each fixed row. If the actual expected control energy is at most \(b\), its expected terminal score is at most (2). Indeed the row supremum bounds that row's penalized score even conditional on the extra variables. Integrate and add back the energy. Any single positive \(\lambda\) suffices for an upper bound. Control and initial lower row are carried through all checking intervals in (1).

At each time let \(s_i(z)=\phi(z\cdot x_i)-\bar H_i\). Use the following nonnegative bounds on RMS feature error and absolute signed pairing respectively,

\[
 h_i^2={\cal B}_t(s_i^2,b),\qquad
 m_i=\max_{\pm}{\cal B}_t(\pm\bar c_i s_i,b).
                                                                    \tag{3}
\]

The terminal score in the second formula is bounded by \(2|\bar c_i|\) on each row, an integrable variable. The first score is bounded by four. Both right sides may be replaced by larger verified bounds. The second controls the direct contribution of the lower features to prediction \(i\) irrespective of where in the history the lower differences arose.

A simpler explicit estimate is available for this second score. Write \(z_0\) for (1) with zero control. Set

\[
 k_t=\left(3\int_0^t\exp\left[2l\int_s^t\sum_i|p_i(v)|dv\right]ds\right)^{1/2}.
\]

Comparison against \(z_0\) freezes the homogeneous coefficient at \(p\), since the remaining forcing is \(\sum_i u_i g(z_u\cdot x_i)x_i\), of size at most \(\sqrt3|u|\). Grönwall's inequality and Cauchy–Schwarz give \(|z_u(t)-z_0(t)|\le k_t(\int_0^t |u|^2)^{1/2}\). Therefore the actual prediction pairing obeys

\[
 |\mathbb E[\bar c_i(H_i-\bar H_i)]|
 \le |\mathbb E[\bar c_i s_i(z_0(t))]|+\|\bar c_i k_t\|_2\sqrt b . \tag{4}
\]

This gives a linear gain in the RMS coefficient error over the whole history. For exact finite Euler reference nodes each \(\bar c_i\) is bounded in absolute value by a deterministic constant plus the absolute value of a Gaussian with finite variance, by the finite transpose response representation in the [reference-node modulus](overlap_mesh.md). The finite sum defining the logarithmic bound on \(k_t\) consequently has exponential moments of every order, by Hölder even for dependent nodes. Thus (4) has a finite, reference-only constant. Its size can be large. There is also an explicit upper bound for \(h_i\). At \(k_t=0\) define the positive part below to be zero.
\[
 h_i\ \le\ \|s_i(z_0(t))\|_2+
 \left(\inf_{\lambda>0}\{\lambda b+
             4\mathbb E(1-\lambda/k_t^2)_+\}\right)^{1/2} .
\]
Here and in (4) either formula gives an alternative valid allowance for the actual error in (3). For a row of control energy \(v\) the squared gate difference from \(z_0\) is at most \(\min(4,k_t^2 v)\). Subtract \(\lambda v\), maximize over \(v\ge0\), then take expectations and apply the triangle inequality. These formulas allow the tests below to be evaluated without optimizing over controlled paths.

## Closing the estimate using reference data

Let \(A_w,A_D\) be bounds on the readout RMS and middle Hilbert–Schmidt distances to the *left checking node*. Let \(B=\|\bar W\|_{\rm op}+A_D\), or use any certified upper bound for this expression. For each sample put

\[
 z_i=A_D+B h_i,\qquad d_i=A_w+l\|\bar w\|_\infty z_i,\qquad
 n_i=B d_i+\|\bar b_i\|_2 A_D .
\]

They bound the RMS differences of \(Z_i,b_i,c_i\) in turn. To check them, expand \(WH_i-\bar W\bar H_i=(W-\bar W)\bar H_i+W(H_i-\bar H_i)\), expand the readout first in \(b_i\), and expand the reverse action using \(W^*(b_i-\bar b_i)+(W-\bar W)^*\bar b_i\). Taylor expansion of the upper tanh in the scalar prediction gives

\[
 |f_i-\bar f_i|\le P_i:=\|\bar V_i\|_2 A_w+
 \|\bar b_i\|_2\|\bar H_i\|_2 A_D+m_i+
 A_w z_i+\tfrac l2\|\bar w\|_\infty z_i^2+\|\bar b_i\|_2 A_D h_i.       \tag{5}
\]

In fact the three linear terms before absolute bounding are \(\langle w-\bar w,\bar V_i\rangle\), \(\langle\bar b_i,(W-\bar W)\bar H_i\rangle\), and \(\langle\bar c_i,H_i-\bar H_i\rangle\). The mixed product with the changed readout costs \(A_w z_i\), and the mixed middle and lower term costs \(\|\bar b_i\|_2 A_D h_i\). One can also take the minimum with the elementary prediction bound \(A_w+\|\bar w\|_2\min(2,z_i)\).

Use positive continuous piecewise differentiable barriers \(e_w,e_D,b\), initialized strictly above zero. On the interval starting at \(t_j\), take \(A_w=e_w+(t-t_j)\|v_{w,j}\|_2\), \(A_D=e_D+(t-t_j)\|v_{D,j}\|_{\rm HS}\). Let \(F_{w,j}=a\sum_i\bar r_i\bar V_i\) and \(F_{D,j}=a\sum_i\bar r_i\bar b_i\otimes\bar H_i\), where \((b\otimes H)v=b\langle H,v\rangle\). A sufficient test is that, on every checking interval, the three barriers satisfy with strict uniform slack

\[
\begin{aligned}
 e_w'&>\|F_{w,j}-v_{w,j}\|_2+
   a\sum_i[P_i+|\bar r_i|\min(2,z_i)],\\
 e_D'&>\|F_{D,j}-v_{D,j}\|_{\rm HS}+
  a\sum_i[P_i(\|\bar w\|_2+A_w)+|\bar r_i|(d_i+\|\bar b_i\|_2h_i)],\\
 b'&>a^2\sum_i[P_i\|\bar c_i\|_2+(|\bar r_i|+P_i)n_i]^2 .              \tag{6}
\end{aligned}
\]

The actual distances to the readout and middle *polygon*, together with the accumulated control energy, cannot cross these barriers. Up to first contact (2) and (3) bound the lower feature discrepancies. The forward, transpose, and prediction estimates therefore apply. The first two right sides in (6) bound the speeds of the two parameter differences, by expanding each residual difference against the actual feature and each remaining feature difference against the reference residual. For the energy derivative use \(u_i=a[(r_i-\bar r_i)\bar c_i+r_i(c_i-\bar c_i)]\) in RMS. Integrating the strict margins up to the first possible contact rules it out. At checking times either adjacent one-sided convention works when used consistently. Limits measured at a prescribed reference endpoint can use its exact terminal fields in (3) and (5), with \(A_w=e_w,A_D=e_D\).

## A contractive adjoint for the three predictions

The first two lines of (6) can be replaced by a finite-rank propagator that keeps the sign of the residual feedback. Work on the upper parameter Hilbert space of pairs \(U=(w,D)\) with the sum-of-squares metric. At the preceding checking node write
\[
 j_i=(\bar V_i,\bar b_i\otimes\bar H_i),\quad
 J_j v=(\langle j_i,v\rangle)_{i=1}^3,\quad
 K_j=a J_j^*J_j .
\]
Thus \(j_i\) is the derivative row of prediction \(i\) in these two parameter blocks. Let \(\delta(t)=U(t)-\bar U_{\rm poly}(t)\), and \(d_j(t)=\bar U_{\rm poly}(t)-\bar U_j\), a known linear interpolation displacement. The exact prediction difference on the interval is
\[
 f_i-\bar f_i=\langle j_i,\delta+d_j\rangle+
   s_i^{\rm low}+R_i,\qquad s_i^{\rm low}=\langle\bar c_i,H_i-\bar H_i\rangle .
\]
We have \(|s_i^{\rm low}|\le m_i\) and
\[
 |R_i|\le q_i:=A_w z_i+\tfrac l2\|\bar w\|_\infty z_i^2
                      +\|\bar b_i\|_2A_Dh_i
\]
by the expansion proving (5). The current upper gradient row differs from \(j_i\) by \(\eta_i=(V_i-\bar V_i,b_i\otimes H_i-\bar b_i\otimes\bar H_i)\), with \(\|\eta_i\|\le k_i:=[\min(2,z_i)^2+(d_i+\|\bar b_i\|_2h_i)^2]^{1/2}\). Substitution into the actual upper evolution gives the identity
\[
 \dot\delta=-K_j\delta+\ell_j(t)
      +a\sum_i\{r_i\eta_i-(s_i^{\rm low}+R_i)j_i\},\qquad
 \ell_j(t)=aJ_j^*\bar r-(v_{w,j},v_{D,j})-K_jd_j(t).               \tag{7}
\]
Indeed the residual difference multiplying the reference gradient is exactly the negative of the displayed prediction difference. This produces the positive semidefinite \(K_j\) with the negative sign.

Let \(S(t,s)\) be the ordered product of the contractions \(\exp(-\Delta t K_j)\) between times \(s\) and \(t\). It acts as the identity on the orthogonal complement of all reference gradient rows. Actions on their span are computable from their cross-node Gram matrices. Set \(L(t)=\int_0^t S(t,s)\ell_{j(s)}(s)ds\), which also uses only reference data. For any terminal upper test \(\xi\) let \(v(s)=S(t,s)^*\xi\). Equation (7), \(\delta(0)=0\), and variation of constants give
\[
 |\langle \xi,\delta(t)-L(t)\rangle|\le I_t(\xi):=
 a\int_0^t\sum_i\left[
  (|\bar r_i|+P_i)k_i\|v(s)\|
        +(m_i+q_i)|\langle v(s),j_i\rangle|
 \right]ds .                                                       \tag{8}
\]
The barred fields inside the integral are those of the interval containing \(s\). The weak lower error enters with the specific transported coefficient \(\langle v(s),j_i\rangle\), including its attenuation through later intervals. The unknown \(\eta_i\) is bounded in norm.

For a standalone sufficient test, prescribe positive continuous barriers \(e,b\) for the upper pair distance and accumulated control energy, and positive one-sided piecewise continuous budgets \(P_i(t)\) for the three absolute prediction errors. Start \(e,b\) strictly above zero. Compute \(A_w=e+\|(d_j)_w\|_2\), \(A_D=e+\|(d_j)_D\|_{\rm HS}\), then (2), (3), \(z_i,d_i,n_i,q_i,k_i\) from these budgets. Require the last inequality of (6), and require with uniform positive margins
\[
\begin{aligned}
 e(t)&>\|L(t)\|+a\int_0^t\sum_i
       [(|\bar r_i|+P_i)k_i+(m_i+q_i)\|j_i\|]\,ds,\\
 P_i(t)&>|\langle j_i,L(t)+d_j(t)\rangle|
                      +I_t(j_i)+m_i(t)+q_i(t).                     \tag{9}
\end{aligned}
\]
In the second line the terminal \(j_i\) is taken at \(j(t)\). The first inequality follows as an upper estimate for the actual norm by \(\|S\|\le1\). The second follows as an upper estimate for the actual prediction by (8). For the bootstrap, prior validity of the budgets controls the integrals up to a first contact time, including all previous intervals. Continuity of the true pair and energy bounds gives the current \(h_i,m_i\) by (2), with no assumption on the current prediction. Equations (7) and (8) now bound that prediction from preceding times. The strict margins preclude first contact. At a checking node with a jump in the prediction budget or in its reference prediction, apply the second inequality with its incoming or outgoing reference fields, as appropriate. The bound for the current observation remains valid there by the same argument. This proves (9) directly across the entire grid. Enlarging the carrier adds only directions on which the same known finite-rank propagators act by the identity outside the reference span.

### A weak bound for the remaining adjoint pairing

For each of the three terminal tests in (9), the transported \(v(s)=(\alpha,\Lambda)\) is a known linear combination of reference gradient rows. Its readout component \(\alpha\) is bounded, and \(\Lambda\) is a sum of outer products of bounded reference fields. The first term in (8) can therefore use a weak estimate for \(\langle v(s),\eta_i\rangle\), in place of \(k_i\|v(s)\|\). At node \(j(s)\) let \(B_i=\Lambda\bar H_i\) and define the upper field
\[
 t_i=\alpha g(\bar Z_i)+B_i\bar w g'(\bar Z_i).
\]
Expanding each upper gate once gives
\[
\begin{aligned}
 \langle v,\eta_i\rangle={}&
 \langle B_i g(\bar Z_i),w-\bar w\rangle+
 \langle t_i\otimes\bar H_i,W-\bar W\rangle_{\rm HS}\\
 &+\langle \bar W^*t_i+\Lambda^*\bar b_i,H_i-\bar H_i\rangle+E_i,\\
 |E_i|\le{}&
 \tfrac12(l\|\alpha\|_\infty+\|g''\|_\infty\|B_i\bar w\|_\infty)z_i^2+
 l\|B_i\|_\infty A_w z_i+\|t_i\|_2 A_D h_i+
 \|\Lambda\|_{\rm op} h_i d_i .
\end{aligned}                                                       \tag{10}
\]
For verification the middle gradient pairing is
\(\langle B_i,b_i-\bar b_i\rangle+
\langle\Lambda^*\bar b_i,H_i-\bar H_i\rangle+
\langle\Lambda(H_i-\bar H_i),b_i-\bar b_i\rangle\).
Taylor expand \(g\) in the first term, and expand \(\phi\) in the readout pairing. Their preactivation linear terms add to \(\langle t_i,Z_i-\bar Z_i\rangle\). Splitting this as in (5) gives (10).

The first two terms are bounded by their respective coefficient norms times \(A_w,A_D\). The third uses (2)–(4) with weight \(\bar W^*t_i+\Lambda^*\bar b_i\) in place of \(\bar c_i\). This weight depends linearly on the transported test \(v(s)\). For each fixed checking node its reference multiplications can therefore all be generated by finitely many transpose queries on a basis of the reference gradient span. The resulting coefficients have finite moments of every order by finite Gaussian conditioning. Hölder and the exponential moments of the finite sum of \(|p_i|\) justify (4). Consequently every term linear in a lower feature difference in the three output bounds in (8) admits a weak historical estimate. The RMS feature error still occurs in the quadratic remainder and in validation of control energy and the full upper pair distance.

## An unbounded RMS gain on the second interval

For an exact Euler reference with sufficiently small first step \(\Delta>0\) and any fixed positive length of its second interval, there is **no finite constant** \(C\) such that all row-dependent controls supported in that second interval satisfy
\[
 \|\phi(z_u(t)\cdot x_2)-\phi(z_0(t)\cdot x_2)\|_2
 \le C\left(\mathbb E\int_0^t |u|^2 ds\right)^{1/2}                     \tag{11}
\]
at the end \(t\) of that interval. This concerns the control class used to enclose the actual perturbation. The actual perturbation is one particular member.

On the first interval \(p=0\), so both lower paths start the second interval at \(A_0\). Write \(Z\) for the initialized upper preactivation triple and \(q=\sum_i y_i\phi(Z_i)\). The second-interval coefficient \(p_i\) is a nonzero deterministic multiple of \(W_0^*(qg(Z_i))\), since \(w_1=a\Delta q\) and the three residuals approach the three nonzero labels as \(\Delta\downarrow0\). Conditional on \(A_0\), the latter triple has a deterministic mean and an independent Gaussian term with covariance \(\mathbb E[q^2g(Z_i)g(Z_j)]_{ij}\), by the [first transpose formula](overlap_dual.md). This matrix is positive definite. The initial \(Z\) has full support by linear independence of its three initial lower features. If a linear combination \(q\sum_i d_i g(Z_i)\) vanished, continuity makes it vanish everywhere. The analytic \(q\) is nonzero on a dense open set, hence \(\sum_i d_i g(Z_i)=0\) everywhere. Varying the coordinates separately gives each \(d_i=0\). It follows that every neighborhood of every prescribed pair \((A_0,p)\in\mathbb R^2\times\mathbb R^3\) has positive lower-row probability.

Fix \(z_*=(1,0)\), and take
\[
 p_*=\big(3/g(1),\,4/g(0),\,-5/g(3/5)\big).
\]
The unforced drift at \(z_*\) vanishes for any \(p=M p_*\), by \(3x_1+4x_2-5x_3=0\). Its derivative there is \(M\) times the symmetric matrix
\[
 -6\tanh(1)\,x_1x_1^\top+10\tanh(3/5)\,x_3x_3^\top .
\]
The determinant is strictly negative because \(x_1,x_3\) are linearly independent. Its off-diagonal entry is nonzero. Let \(\gamma>0\) be its positive eigenvalue and \(v\) a unit eigenvector. In particular \(v\cdot x_2\ne0\). Choose a fixed vector \(d\in\mathbb R^3\) such that \(\sum_i d_i g(z_*\cdot x_i)x_i=v\), possible using \(x_1,x_2\). For start \(A_0=z_*\), coefficients \(p=M p_*\), and constant second-interval control \(u=\varepsilon d\), the \(\varepsilon\)-derivative of the second endpoint feature at zero is
\[
 g(0)(v\cdot x_2)\frac{\exp(M\gamma \tau)-1}{M\gamma},
\]
where \(\tau>0\) is the interval length. This follows by integrating the constant linearized equation forced in direction \(v\).

The magnitude tends to infinity with \(M\). The endpoint derivative is continuous in the initial row and coefficients by the smooth finite-dimensional ordinary differential equation. Thus for each prescribed gain one can choose \(M\) and a bounded neighborhood of \((z_*,Mp_*)\) of positive probability where the derivative has magnitude greater than that gain times \(\sqrt{\tau}|d|\). Restrict the control to this neighborhood, so the factor from its probability occurs in both sides of (11). Dividing (11) by \(|\varepsilon|\) and taking the lower limit, Fatou's lemma rules out the proposed constant. This accounts for the different behavior of the weak and strong lower quantities already on a canonical reference. It leaves the energy distribution of the particular errors from the trained network open.

The growth of the worst-case gain has matching orders on a logarithmic scale. Let \(D_t(e)\) be the supremum of the RMS endpoint change of feature 2 over all row-dependent controls of expected energy at most \(e^2\), relative to zero control. On the two intervals just considered one may restrict the controls to the second interval. For constants \(c,C>0\) depending on this fixed reference and interval, all sufficiently small \(e>0\) satisfy
\[
 e\exp(c\sqrt{\log(1/e)})\le D_t(e)
 \le e\exp(C\sqrt{\log(1/e)}).                                    \tag{12}
\]
The upper bound also holds at any fixed endpoint of a finite Euler reference. Indeed the finite absolute Gaussian sum controlling \(\log k_t\) gives \(\|k_t\|_p\le \exp(C_0(1+p))\) for \(p\ge1\), by the Gaussian exponential moment and Hölder. For energy \(v\) at a row and \(0<\alpha<1\), bound \(\min(2,k_t\sqrt v)\le 2^{1-\alpha}k_t^\alpha v^{\alpha/2}\). Hölder gives an RMS bound of \(2^{1-\alpha}\|k_t\|_{2\alpha/(1-\alpha)}^\alpha e^\alpha\). Choose \(1-\alpha=(\log(1/e))^{-1/2}\) to obtain the upper bound.

For the lower bound there is a constant \(C_1\) so that all second derivatives of the endpoint feature in \((A_0,p,\varepsilon)\) have magnitude at most \(\exp(C_1M)\) for \(|p-Mp_*|\le1,\ |\varepsilon|\le1,\ M\ge1\), after increasing \(C_1\). To see this, all first and second spatial derivatives of the drift are bounded by \(C(M+1)\), the coefficient derivatives and their first spatial derivatives are bounded by \(C\), and dependence on \((p,\varepsilon)\) is affine. The first variation solves a linear equation with coefficient at most \(C(M+1)\), bounded initial derivative and bounded forcing. Its norm is at most \(\exp(C'(M+1))\). In the second variation the forcing is bounded by \(C(M+1)\) times one plus the square of that first bound. The same integration and the bounded derivatives of \(\phi\) give the claim.

Take a product neighborhood \(E_M\) of radii \(\exp(-2C_1 M)\) around \(z_*,Mp_*\). Throughout this set and for \(|\varepsilon|\le \exp(-2C_1 M)\), the control derivative differs from its center value at zero by a quantity tending uniformly to zero. Its sign is constant and its magnitude is at least \(\exp(\gamma\tau M/2)\) for large \(M\). The conditional Gaussian law of \(p\) has fixed positive-definite covariance and a mean bounded for \(A_0\) near \(z_*\), since its three mean terms are finite linear combinations of bounded initial lower features. The joint density is consequently bounded below on \(E_M\) by \(\exp(-C_2 M^2)\) for large \(M\). The five-dimensional volume of \(E_M\) decreases only as \(\exp(-C_3 M)\). In particular \(\mathbb P(E_M)\ge\exp(-C_4 M^2)\).

For any sufficiently small \(e\), choose \(M=\kappa\sqrt{\log(1/e)}\) with fixed \(\kappa>0\) so small that \(C_4\kappa^2/2<1/2\). Choose the constant control amplitude on \(E_M\) to be \(\varepsilon=e/(|d|\sqrt{\tau\,\mathbb P(E_M)})\), and zero off this set. The mass bound ensures \(\varepsilon\le \exp(-2C_1M)\) for all sufficiently small \(e\). Integrating the lower derivative bound in the amplitude gives RMS endpoint change at least \(e\exp(\gamma\tau M/2)/(|d|\sqrt\tau)\). Decreasing \(c\) yields (12). In particular \(\int_0^\epsilon de/D_t(e)<\infty\), by setting \(v=\sqrt{\log(1/e)}\) in the integral. A propagation proof using only the size of an arbitrary coefficient control over this fixed interval cannot obtain a strong RMS modulus with divergent reciprocal integral. Signed output pairings satisfy the linear bound (4).

## Finite validation and the remaining margin

Everything in (2) can in principle be bounded by finite calculations on a finite Gaussian reference. For fixed \(\lambda>0\), restricting to controls of energy at most \(2\|\Phi\|_\infty/\lambda\) leaves the row supremum unchanged, since zero control is feasible. Truncate the finite Gaussian roots to a box. Outside the box the upper contribution is bounded by integrating \(4\) or \(2|\bar c_i|\) there. On the box, coefficients and energy bounds are uniformly bounded. On a partition respecting coefficient jumps, replace each control by its cell average. The integral of the squared control decreases. On a cell of length \(\delta\), both paths have the same frozen-at-start Euler increment when started at the same point. Its error in either path is at most \(C(\int_{\rm cell} (|p|+|u|))^2\), by the Lipschitz bound of the three gated vector fields. The sum is \(O(\delta_{\max})\) by Cauchy–Schwarz and the energy bound. Propagating these local differences multiplies that error by at most \(\exp(C\int (|p|+|u|))\), uniformly finite on the box. Terminal scores are uniformly Lipschitz there. The piecewise constant control search now ranges over a finite-dimensional compact ellipsoid, and interval upper bounds on refining box covers converge by continuity. This proves deterministic approximability for a given fixed-node score and reference with computably enclosed coefficients. Continuous-time validation of (6) or (9) also needs allowances over each checking cell. For example the terminal displacement over a cell of length \(\delta\) is bounded by \(C(\delta\sup|p|+\sqrt{\delta\int |u|^2})\) on the truncated box. The number of quadrature and control variables can make these tests costly.

At time 12 the prediction and readout entrance test follows if \(\|y-\bar f\|+(\sum_i P_i^2)^{1/2}\le .006\) and \(\sqrt{\lambda_{\min}(\bar G)}-(\sum_i\min(2,z_i)^2)^{1/2}\ge .5\), with \(\bar G_{ij}=\langle\bar V_i,\bar V_j\rangle\). Strict slack absorbs the subsequential passage to all sufficiently small meshes. The singular-value bound uses the norm of the three-column feature error. [Population fitting criterion](triplet_window.md)

Equations (2)–(9) give a nonperturbative way to propagate inherited errors and three distinct signed lower contributions, with fixed reference dimension as the actual Euler mesh is refined. They do not supply a numerical enclosure through the rapid change near time 2. The feedback still charges the lower *RMS* error \(h_i\) for the next upper and reverse drives, even when the signed output error in (4) is small. Whether the contractive test has a fitting margin for a tractable triplet reference remains open.
