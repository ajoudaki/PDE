# Full-history Gaussian cell integration for the last signed feature moment

The target is the original population moment (G=\mathbb E[v_{23}^{\top}v_{24}]) at effective simultaneous step (d=3/20), compared with the rational matrix (C_{23}) in [the signed endpoint test](entry-block.md). Test the deterministic product integration that replaces every independent scalar Gaussian by its conditional mean on a fixed finite partition. Include the input Gaussian pair, every forward and transpose innovation, and the feedback of all preceding moment errors. The numerical target for the integration error is (0.0006) in operator norm. Success for the actual signed block additionally requires (\|G-C_{23}\|_{\rm op}\le0.0144). A bound relative to an unevaluated sum leaves the second test open.

Use exact integer/rational checks on the constants and report the size of the specified tensor product. Stop if even the initial product is beyond direct evaluation. The comparison must cover zero pivots. It can use the previously established fixed-operator and covariance-response formulas. No sampled prefix moments enter it.

## A simultaneous coupling for a full product rule

Use first-layer weights initially \(a\sim N(0,I_2)\), input matrix \(X=[e_1,e_2,(3/5,4/5)^\top]\), target \(y=(3,4,-5)^\top\), independent Gaussian middle initialization and zero readout. Write \(p_k,q_k=\tanh p_k\) for the first preactivation and activation, \(h_k,v_k=\tanh h_k\) for those of the second layer, \(w_k\) for the scalar readout and \(r_k=y-\mathbb E[w_kv_k^\top]\). Set \(b_k=w_kr_k^\top\odot(1-v_k^2)\). Source and target rows belong to their respective Gaussian \(L^2\) spaces. The [fixed matrix representation](entry-alternative.md) is \(\mathcal W=S+T^*\), where \(S\) and \(T\) send each orthonormal family on one space to independent standard Gaussian coordinates on the other. The image of \(T\) is independent of \(a\). Thus \(\|\mathcal W\|,\|\mathcal W^*\|\le2\). The exact updates for \(k<24\) are
\[
\begin{aligned}
h_k&=\mathcal Wq_k+d\sum_{i<k} b_i\,\mathbb E[q_i^\top q_k],&
w_{k+1}&=w_k+dv_kr_k,\\
u_k&=\mathcal W^*b_k+d\sum_{i<k}q_i\,\mathbb E[b_i^\top b_k],&
p_{k+1}&=p_k+d\{(1-q_k^2)\odot u_k\}X^\top X .
\end{aligned}
\]
The first line defining \(h_k\) also applies at the endpoint.

Choose a finite partition of the real line into intervals of strictly positive standard Gaussian mass. For \(Z\sim N(0,1)\), let \(z(Z)=\mathbb E[Z\mid\text{interval containing }Z]\) and \(\sigma^2=\mathbb E[(Z-z(Z))^2]\). Form a finite trajectory, denoted by hats, with \(a\) replaced coordinatewise by \(z(a)\). Use the [two history queries](tp_history.md), drawing each fresh innovation independently from the discrete law of \(z(Z)\) with its actual variance \(1-\sigma^2\). Use the exact interval probabilities for all inner products. A zero pivot reuses the available span. This definition uses finite sums and accounts for interactions across the complete horizon.

At a forward call, let \(e_l\) be the orthonormal forward inputs obtained on the finite law, including the new directions at that call, and let \(g_m\) be the preceding orthonormal transpose inputs. Lift the finite arrays into the fixed Gaussian spaces. To give the finite target row each of its successive innovations use \(z(Se_l)\), and on the source use \(z(Tg_m)\). The \(e_l,g_m\) are deterministic elements of their respective \(L^2\) spaces. Orthogonality makes each new Gaussian independent of the old Gaussian coordinates on that space. Induction therefore gives the prescribed finite product law.

For a finite forward input \(x=\sum_l c_l e_l\), its exact fixed-operator image in this coupling and the finite query return satisfy
\[
 \mathcal W x-\widehat{\mathcal W}x
    =\sum_l c_l[Se_l-z(Se_l)],\qquad
 \|\mathcal W x-\widehat{\mathcal W}x\|_2=\sigma\|x\|_2. \tag{1}
\]
To verify the returning term, \(x\) depends on \(z(a)\) and the preceding \(z(Tg_m)\). For \(g\) orthogonal to all such \(g_m\), \(Tg\) is centered and independent of those arguments. Thus \(T^*x\) lies in their span and its coefficient at \(g_m\) is \(\langle x,Tg_m\rangle=\langle x,z(Tg_m)\rangle\). On a *new* \(e_l\) this is exactly the opposite-image coefficient in the finite query, because all returning terms in the old transpose image belong to earlier forward directions. On earlier \(e_l\), coefficients at later \(g_m\) vanish by independence from the unrevealed Gaussians. This proves (1) by chronological induction, with the same argument interchanging source and target at a transpose call. Only positive pivots introduce directions. The scalar cell residuals on the right of (1) are independent, centered and have variance \(\sigma^2\). Their conditional mean given the finite opposite row is also zero.

For example, at a fixed finite preactivation \(\hat h\), adding just the query residual \(L\) on the right of (1) changes an average against a bounded finite-row weight \(c\) by at most \(\frac12\|\tanh''\|_\infty\|c\|_\infty\sigma^2\|x\|_2^2\). Expand \(\tanh(\hat h+L)\) at \(\hat h\) and condition on the finite row to remove the first derivative. The full-history bound below also covers the changes of the query inputs. For those changes it uses the stronger row metric \(\|\cdot\|_2\).

## Bounds uniform in the trained law

At every finite rule and for the population, \(\|w_k\|_2<11\) and \(d(\sum_{i<24}\|r_i\|^2)^{1/2}<6.71\) by the [readout energy inequality](entry-block.md). Consequently \(\|w_k\|_\infty\le\sqrt{3\cdot24}\,6.71<57\), \(|r_{k,j}|<27\) and \(\|b_{k,j}\|_\infty<1600\). All activations have absolute value at most one.

The source product in \(p_{k+1}\) pairs a perturbed gate with an unbounded transpose image. The [covariance-response representation](step24-witness.md) supplies a distribution-free drift estimate for the original law,
\[
 u_{k,j}=\xi_{k,j}+s_{k,j},\qquad
 \xi_{k,j}\text{ centered Gaussian},\quad
 \|\xi_{k,j}\|_2\le1600,\qquad
 |s_{k,j}|\le 10^{10^{14}}/2. \tag{2}
\]
Here \(\xi\) has covariances \(\mathbb E[b_i^\top b_j]\) and the target Gaussian \(\eta\) in the same representation has covariances \(\mathbb E[q_i^\top q_j]\). In particular \(h_k\) equals \(\eta_k\) plus preceding \(b_i\) multiplied by matrices with entries \(\mathbb E[\partial_{\xi_i}q_k]+d\mathbb E[q_i^\top q_k]\), in the component convention of that derivation. The coefficients of \(q_i\) in \(s_k\) have entries \(\mathbb E[\partial_{\eta_i} b_k]\) and, for \(i<k\), the additional \(d\mathbb E[b_i^\top b_k]\). The bound on \(s_k\) applies even when lifted to a different realization: the joint law of \(u_k\) is the same, so for each component its tail past an absolute threshold has the bound deduced from this decomposition. No independence between \(s_k\) and \(\xi_k\) is needed.

For details of (2), put \(A=1+\max_{k<24,j}|\xi_{k,j}|\). By the triangle inequality \(\|A\|_{24}\le 1+72\cdot1600\sqrt{24}<10^6\), using \(\mathbb E|N(0,1)|^{24}=23!!\le 24^{12}\). Hence \(\mathbb E A^k<10^{200}\) for \(k\le24\). Let \(M_0=1\) and \(M_{k+1}=10^{211}M_k^3\). At the start of step \(k\), each scalar derivative of \(p_i\) with respect to any source Gaussian is bounded by \(M_k A^i\) for \(i\le k\), and each derivative of a preceding \(b_i\), or of \(w_k\), with respect to a target Gaussian is bounded by \(M_k\). These are ordinary coordinate derivatives of the row formulas at fixed coefficients, including the extensions used at singular covariance. The initial derivatives are zero. Each forward coefficient at this step is at most \(2\cdot10^{200}M_k\), by \(|\tanh'|\le1\). There are at most 72 scalar products in a drift coordinate. Thus
\[
 |\partial_{\eta}h_k|\le 200\cdot10^{200}M_k^2,\quad
 |\partial_{\eta}b_k|\le27(M_k+57\cdot200\cdot10^{200}M_k^2).
\]
The new \(w\) derivative costs at most \(M_k+3d(27)200\cdot10^{200}M_k^2\). Including the trained increment gives \(N_k=10^{207}M_k^2\) as an upper bound on each reverse coefficient. Thus \( |s_{k,j}|\le75N_k\), \( |u_{k,j}|\le 76N_k A\), and \( |\partial_{\xi}u_{k,j}|\le 1+75N_k M_k A^k\). Differentiating the source update and using \(|\tanh''|\le1\), \(|(X^\top X)_{ij}|\le1\), bounds each new derivative by \(1000N_k M_k A^{k+1}\). These bounds close the induction. Finally \(\log_{10}M_k=211(3^k-1)/2\); at \(k\le23\), \(75N_k<10^{10^{14}}/2\).

## An explicit full-history accuracy, and its cost

Set \(B=10^{16}\), \(R=10^{13}\), \(M=10^{10^{14}}\), \(\delta=10^{-B}\). Subdivide \([-R,R]\) into panels of length \(10^{-B-1}\) and use the two half-lines as end panels. For this rule \(\sigma\le\delta\). Indeed, the conditional mean minimizes squared error, so on the finite panels one may compare with a midpoint and on the tails with zero. For a standard normal \(Z\) with density \(\phi\),
\[
 \mathbb E[Z^2\mathbf1_{\{|Z|>t\}}]\le 2(t+1/t)\phi(t)
\]
by one integration by parts. The same tail estimate at \(t=R/1600\) gives \(\|\xi_{k,j}\mathbf1_{|\xi_{k,j}|>R}\|_2<\delta/2\). For instance \(t>10^9\), so using \(e^{-x}\le10^{-x/3}\) the RMS exponential factor is at most \(10^{-10^{18}/12}\); the prefactor \(1600\sqrt{2(t+1/t)}\) here is below \(10^9\). Therefore (2) gives \(\|(|u_{k,j}|-M)_+\|_2<\delta\).

Let \(E_k\) bound the largest RMS discrepancy of any already formed scalar row, including \(p_k,w_k\), and the absolute discrepancies of earlier predictions and residuals. Take \(E_0=\delta\) because the two independent initial cell errors have common variance \(\sigma^2\) and each column of \(X\) has norm one. We can use \(E_{k+1}=2M E_k\) at every step. The following charges give the details; each is for a single output component and \(E=E_k\ge\delta\).

* The error of \(q_k\) is at most \(E\). For the initial-matrix part of \(h_k\), insert \(\mathcal W\hat q_k\) and use (1), at a cost \(2E+\delta\). A trained scalar summand \(b_{i,m}\mathbb E[q_{i,m}q_{k,j}]\) costs at most \((1+2\cdot1600)E\). Thus both \(h_k,v_k\) have error bounded by \(4\cdot10^4 E\).
* Each prediction and residual component costs at most \((1+57\cdot4\cdot10^4)E<3\cdot10^6 E\). The new \(b_k\) costs at most \([27+57(3\cdot10^6+27\cdot4\cdot10^4)]E<3\cdot10^8 E\), using \(|(\tanh')'|\le1\). The new \(w\) costs at most \([1+3d(3\cdot10^6+27\cdot4\cdot10^4)]E<3\cdot10^6E\).
* For \(u_k\), the matrix part costs at most \(2(3\cdot10^8)E+1600\delta\). One trained summand costs at most \([1600^2+1600(1+3\cdot10^8)]E\). Including at most \(72d\) times the latter gives an error below \(10^{13}E\).
* For the source update, the gate difference is bounded by one pointwise and by \(E\) in RMS. Its product with the original \(u_{k,j}\) has RMS at most \(ME+\delta\) by clipping \(u_{k,j}\) at \(M\). This comparison works in the fixed-operator coupling since it only uses the marginal bound (2) on the true row. Therefore \(p_{k+1}\) costs at most \(E+3d(10^{13}E+ME+\delta)<2ME\).

The last step requires only \(h_{24},v_{24}\). Denote by \(\widehat G=\mathbb E[\hat v_{23}^\top\hat v_{24}]\) the exact finite sum. Every entry differs from \(G\) by at most \(2E_{25}\), by boundedness of both features and Cauchy–Schwarz. It follows that
\[
 \|G-\widehat G\|_{\rm op}\le 6(2M)^{25}\delta<0.0006. \tag{3}
\]
This is an unconditional discretization bound for the original moment over the **entire** trained history. Under a given finite rule a sharper, computable comparison uses its actual row norms and clips \(\hat u_{k,j}\) instead of \(u_{k,j}\). For any \(L>0\), the gate product error is then bounded by the \(u\) error plus \(L\|p_{k,j}-\hat p_{k,j}\|_2+\|(|\hat u_{k,j}|-L)_+\|_2\), where the tail is a finite sum.

The same rule also controls the endpoint directly. The prediction line at \(k=24\) gives \(\|F_{24}-\widehat F_{24}\|\le\sqrt3 E_{25}\). For the 24-block test let \(G_{ij}=\mathbb E[v_i^\top v_j]\) and \(D_i=G_{i,24}-d\sum_{j=i+1}^{23}G_{ij}C_j-C_i\). Every \(G_{ij}\) has the same \(6E_{25}\) error bound. The absolute entries of the [fixed matrices](../../data/generated/coarse-euler-response-geometry/entry-adjoint-zero.json) are at most \(7880/10000<1\), hence \(\|C_j\|_{\rm op}\le3\). Stacking the blocks vertically gives \(\|D-\widehat D\|_{\rm op}\le 6\sqrt{24}(1+24d\cdot3)E_{25}<348 E_{25}\). All three tests depend on the same finite population trajectory.

The explicit rule has \(2\cdot10^{B+14}+2\) atoms **per scalar**. Even its initial two-coordinate product has more than \(10^{2\cdot10^{16}}\) cells. The finite sum was not evaluated. A certified \(\|\widehat G-C_{23}\|_{\rm op}\le0.0138\), including arithmetic error, would give the requested \(0.0144\) block tolerance by (3). The two existing sampled designs do not evaluate this rule. The large count is a cost of the particular a priori propagation and product partition; it gives no lower bound for signed or adaptive cubature in general. The original block's value and the step-24 entry inequality remain open.

Run `python3 -B studies/coarse-euler-response-geometry/late-cert-nov23.py` from the checkout root for the [integer and rational checks](../../data/generated/coarse-euler-response-geometry/late-cert-nov23/constants.json). The logarithmic upper bound on (3) there uses \(6<10\) and \(2<10\). All reported inequalities use analytic tail bounds and exact arithmetic. There is no floating-point estimate of a trained Gaussian moment in this calculation.

## Concrete original cross-time block, design before integration

On the same trajectory compute \(G_{02}=\mathbb E[v_0^\top v_2]\), the first cross-time top feature block affected by a nonzero hidden update. Use the established two-step enclosed Gaussian coefficients and final three-dimensional Gaussian integration. Freeze a center by rounding each answer to \(10^{-5}\) and certify its operator-norm error using entrywise outward bounds. The target tolerance is \(0.001\); also report whether \(y^\top(G_{02}-G_{00})y>0\) is proved by a direct signed integral and what it implies for \(\|v_2y\|_2^2\). Require the existing per-coordinate complex strip and positivity checks to hold and a second run with unchanged input to give identical output. A bound above tolerance or an interval containing zero leaves the respective test open. Stop after computing the full matrix, the signed contrast, and those checks.

### Enclosed original trained features

The first trained cross-time kernel satisfies
\[
 \left\|G_{02}-B_{02}\right\|_{\rm op}<0.00049148,\qquad
 B_{02}=10^{-5}\begin{pmatrix}
 23765&-207&13251\\
 -174&23694&18060\\
 13098&17977&23713
 \end{pmatrix}.
\]
It is asymmetric: the true entries \((1,3)\) and \((3,1)\) differ by more than \(0.0012083\), using the individual outward intervals. Its signed change along the training target satisfies
\[
 0.06179392<y^\top(G_{02}-G_{00})y<0.06968490.
\]
In particular, the squared norm of the target combination of top features grows by more than \(21\%\) at the first hidden update. Writing \(V_i c=v_i c\) for the scalar row obtained from \(c\in\mathbb R^3\), one has
\[
 \|V_2 y\|_2^2
 =\|V_0y\|_2^2+2y^\top(G_{02}-G_{00})y+\|(V_2-V_0)y\|_2^2
 >0.7104000 .
\]
The initial squared norm is below \(0.58681221\); the final strict numerical lower bound uses the unrounded enclosing interval for the first two terms.

There is a same-time consequence. Let \(a=(0.039244)^2\) using the [certified feature displacement](entry-block.md). Since \(0\preceq (V_2-V_0)^*(V_2-V_0)\preceq aI\), its operator distance from \(aI/2\) is at most \(a/2\). Expanding this square gives
\[
 \big\|G_{22}-(B_{02}+B_{02}^\top-G_{00}+aI/2)\big\|_{\rm op}
    <2(0.00049148)+a/2<0.001754.
\]
The off-diagonal \((1,2)\) entry of the square has absolute value at most \(a/2\). The initial Gram has \((G_{00})_{12}=0\), since the first two preactivations are independent centered Gaussians and \(\tanh\) is odd. The individual upper bounds \((G_{02})_{12}<-0.00191739,\ (G_{02})_{21}<-0.00159679\) therefore give \((G_{22})_{12}<-0.00274\). These are properties of the true trained population law at step two.

### Deterministic integration

In the notation of [the two-step coefficient proof](trained-proof.md), \(H\) is Gaussian with the initial first-layer Gram as covariance, \(v_0=\tanh H\), \(r_1=y-dG_{00}y\), and \(b_j=d(v_0y)r_{1,j}\tanh'(H_j)\). The program there encloses the regression coefficients \(t_j,k_j\) and marginal innovation variances \(\nu_j\). Given \(H\), the second trained feature has marginal law \(\tanh(\mu_j+\sqrt{\nu_j}Z)\) with \(Z\sim N(0,1)\), \(\mu_j=H_j+Ht_j+bk_j\). Thus the desired \((i,j)\) entry uses the integral of \(v_{0,i}\tanh\mu_j\), with deterministic smoothing error bounded by \(0.4\sqrt{(G_{00})_{ii}}\nu_j\), using the centered Gaussian, \(\|\tanh''\|_\infty<0.8\), and Cauchy–Schwarz. Directly integrating \((v_0y)\,\sum_j y_j(\tanh\mu_j-v_{0,j})\) gives the signed contrast with smoothing error at most \(0.4\sqrt{y^\top G_{00}y}\sum_j|y_j|\nu_j\). There is no independence assumption between the three final features.

The executable uses the original coefficient-generation source unchanged, up to its last coefficient, and the same eight-point Gauss–Legendre integrator in three standard normal coordinates. For its final integral the complex radius is \(3/8\) and the panel length is \(1/2\) on \([-8,8]\). The previously proved strip bounds \(|v_{0,i}|\le1,\ |\tanh\mu_j|\le7\) give integrand moduli at most \(7\) and \(12^2(7+1)=1152\) for the matrix entries and direct contrast, respectively. Scaling the existing \(3\cdot 10^{-5}\) allowance at modulus \(26\) proves the respective allowances \(10^{-5}\) and \(0.0014\), including the Gaussian tails. Both integrands are even under joint reflection. Interval balls incorporate coefficient uncertainty, smoothing, these integration allowances and binary64 rounding under the assumptions in the original proof. The Frobenius norm of the nine largest coordinatewise distances from the rounded integer center bounds the operator norm.

From the checkout root run

~~~sh
python3 -B studies/coarse-euler-response-geometry/late-cert-nov23.py --first-trained-block
~~~

The [first run](../../data/generated/coarse-euler-response-geometry/late-cert-nov23/early-block.log) records all nine intervals and the contracted moment. An independently rebuilt [repeat](../../data/generated/coarse-euler-response-geometry/late-cert-nov23/early-block-repeat.log) returned byte-identical output. The bounds concern the original \(d=3/20\) Euler trajectory through its first trained block. The intervening steps through 24 remain to be enclosed.

### What the rowwise cell estimate would charge on this block

One can compare methods on this same signed block while granting the original \(q_2,v_0\), the trained rank increment and the returning term \(T^*q_2\) exactly. Apply the scalar cell rule only to the full Gaussian part \(S q_{2,j}\) of the last forward call in its orthonormal forward coordinates. The RMS discrepancy for this operation equals \(\sigma\|q_{2,j}\|_2\) by isometry and independence. The specified row-norm certificate passes it through the unit Lipschitz activation and Cauchy–Schwarz with \(v_{0,i}\). Thus the expression it charges in entry \((i,j)\) is \(\sigma\|q_{2,j}\|_2\|v_{0,i}\|_2\), regardless of the actual signed cancellation. The [second-node source estimates](signed-four.cpp) give \(\|q_2-q_0\|_F\le0.030194\), and the enclosed initial diagonal Grams give \(\|q_{0,j}\|_2>0.627\), \(\|v_{0,i}\|_2>0.486\). The charge is consequently greater than \(0.29\sigma\) in each entry, or \(0.87\sigma\) for this Frobenius error certificate.

Every interval rule with \(m\) scalar cells obeys \(\sigma>0.4/m\). In fact, let the intersections of the cells with \([-1,1]\) have lengths \(l_i\). For any cell representative \(c\), \(\int_{\rm intersection}(x-c)^2\,dx\ge l_i^3/12\) by centering the quadratic at the interval midpoint. The Gaussian density on \([-1,1]\) exceeds \(0.24\), and \(\sum_i l_i^3\ge (\sum_i l_i)^3/m^2=8/m^2\). Hence \(\sigma^2>0.16/m^2\). The norm-based certificate at this single forward call already requires at least 349 cells per scalar for the \(0.001\) test, or 25 for \(0.0144\). This lower bound is specific to re-quantizing the full Gaussian part and passing its RMS through the gate. Conditional integration of only the fresh independent component, as in the evaluated proof above, avoids that charge.

## Persistence at the next trained state

The target feature signal also exceeds its initial value at node three:
\[
                 \|V_3y\|_2^2>0.5929>1.01\,\|V_0y\|_2^2 .
\]
The step-two lower bound above is \(0.7104000\). The new bounds compare each trained state with initialization. They do not order nodes two and three.

Write \(f=\tanh,\ H=H_0,\ z=H_2-H,\ e=H_3-H_2-2z,\ \Delta V=V_3-V_2\). The [signed secant enclosure](signed-four.md) gives \(\|z\|_F<0.039244,\ \|z^{\odot2}\|_F<0.001897,\ \|e\|_F<0.095592\), where \(\|\cdot\|_F\) sums squared column RMS norms before taking the square root. Let \(b_j=w_2 r_{2,j} f'(H_{2,j})\). The proof of [positive directional progress](analytic-fit-nov23.md) gives an exact tangent contribution \(\langle b,H_3-H_2\rangle_F\) and a bound for the nonlinear top remainder. We refine both estimates.

First, for the initial transpose \(U=W_0^*b_1\), the RMS block norm of \((|U|-1.75)_+\) is below \(0.030310\). The deterministic integration is described below. In the rational tangent bound of the directional proof, replace its upper estimate \(0.067935(1.55/1.75)^2\) of this same excess by \(0.030310\). All other charges stay as computed there. In detail the earlier lower-bound expression \(0.0055146071\), rounded down, increases by
\[
   2[0.067935(1.55/1.75)^2-0.030310]\,[2(0.77)(0.003176)+0.032754].
\]
Consequently \(\langle b,H_3-H_2\rangle_F>0.007244\).

Second, with \(R(h,t)=f(h+t)-f(h)-f'(h)t\), expand
\[
 R(H+z,2z+e)=R(H+z,2z)
       +[f'(H+3z)-f'(H+z)]e+R(H+3z,e)
\]
componentwise. Keep the sign of the first expectation against \(w_2r_2^\top\). For one component with \(t=z_j,\ h=H_j\), integrations of \(f''\) or \(f^{(4)}\) along the segment give
\[
\begin{aligned}
 |R(h+t,2t)-2f''(h)t^2-\tfrac{10}{3}f'''(h)t^3|
     &\le 3(6.2)|t|^4,\\
 |f'(h+3t)-f'(h+t)-2f''(h)t-4f'''(h)t^2|
     &\le \tfrac{26}{6}(6.2)|t|^3.
\end{aligned}
\]
For the first inequality integrate \((3-s)f''(h+st)t^2\) over \(1\le s\le3\) and expand around \(h\). For the second integrate \(f''(h+st)t\) over the same segment. Indeed \(|f^{(4)}|=|8 f(1-f^2)(2-3f^2)|<6.2\).

Set \(c_j=w_2r_{2,j}\) and in the following expectations let \(f'',f'''\) act at \(H_j\). The four enclosed integrals used are
\[
\begin{aligned}
 I &= \sum_j\mathbb E[c_j(2f''z_j^2+\tfrac{10}{3}f'''z_j^3)]
       >-0.00086039,\\
 J &= \sum_j\mathbb E[c_j^2(2f''z_j+4f'''z_j^2)^2]<0.00389686,\\
 K_4&=\sum_j\mathbb E[c_j^2z_j^4]<0.000012201,\qquad
 K_6=\sum_j\mathbb E[c_j^2z_j^6]<0.000000182 .
\end{aligned}
\]
The first remainder thus contributes at least \(I-18.6\sqrt{K_4}\,\|z^{\odot2}\|_F\), by Cauchy–Schwarz in components and neuron rows. The second contributes at least \(-(\sqrt J+(26/6)(6.2)\sqrt{K_6})\|e\|_F\). For the last term retain the directional proof's clipping only on \(R(H+3z,e)\). Its absolute cost is at most
\[
  (0.77/2)(5)(0.764)\,\|e\|_F^2
       +7.072(2)(0.002338)\,\|e\|_F<0.016601 ,
\]
since \(\|(|w_2|-0.764)_+\|_2<2(0.002338)\), \(\max_j|r_{2,j}|<5\) and \(|R(h,t)|\le\min(0.77 t^2/2,|t|)\). Combining the tangent and all three remainders yields
\[
                    \langle w_2,\Delta V r_2\rangle >-0.01741 .
\]

To recover the target direction with a small charge, write \(s=F_2-0.0039y\), so \(r_2=0.9961y-s\). The enclosed \(F_2\) gives \(\|s\|<0.00467\) and \(y^\top F_2>0.1944668\). Thus
\[
 \langle w_2,V_3y\rangle
 >0.1944668-\frac{0.01741+
        (0.229603)[2(0.039244)+0.095592](0.00467)}{0.9961}
 >0.17680 .
\]
Division by \(\|w_2\|_2<0.229603\) and squaring gives the claimed \(0.5929\). The [original directional decomposition](analytic-fit-nov23.md) now gives \(r_2^\top(F_3-F_2)>0.1067460-1.5(0.01741)-0.012136>0.06848\), and \(L_3/L_0<0.98959\) using \(\|F_3-F_2\|<0.066\).

At the next update \(\|F_3\|<0.093,\ \|V_3\|_{\rm op}<0.894\) by the third-node profile radius and \(\|H_3-H_0\|_F\le 3\|z\|_F+\|e\|_F\). Hence \(d\|V_3r_3\|_2^2>0.15(0.77-0.894\cdot0.093)^2>0.07076\). The actual directional prediction gain is this quantity plus \(\langle w_4,(V_4-V_3)r_3\rangle\). A signed lower bound \(-0.07076\) for the latter would give positive total directional gain. The current enclosure concerns only its readout summand.

### Numerical validity of the two added integrations

For \(I,J,K_4,K_6\), the exact conditional Gaussian moments of \(z_j\) at \(H\) are used through degree six, with mean \(m_j=Ht_j+b_1k_j\) and variance \(\nu_j\) from [the two-step certificate](trained-proof.md). Multiply the polynomials above and use the corresponding Gaussian moments before integrating \(H\). The final rule has 48 panels per axis on \([-8,8]\) and complex radius 1. The [previous strip bounds](step24-witness.md) give \(|m_j|<6,\ |w_2|\le3.6,\ |\nu_j|<0.01,\ |f(H_j)|\le1\); thus \(|f''(H_j)|\le4,\ |f'''(H_j)|\le16\). Substitution in the four moment polynomials bounds their respective moduli by \(7\cdot10^5,\ 6\cdot10^9,\ 1.3\cdot10^6,\ 4.7\cdot10^7\). The earlier analytic eight-point panel bound multiplies each by less than \(2.617\cdot10^{-16}\).

On the real omitted tail put \(A=\max|Z_i|>8\) for the three independent target Gaussian coordinates. The [previous tail estimate](step24-witness.md) is \(|m_j|<0.51A\), so the conditional \(L^6\) norm of \(z_j\) is below \(0.54A\). Using the real derivative bounds, absolute tail integrands are at most \(65A^3,6000A^4,83A^4,25A^6\) respectively. Bound \(\mathbb E[A^k\mathbf1_{A>8}]\) by six times the one-coordinate Gaussian integral of \(x^k\) from 8 to infinity. Integration by parts then gives combined tail and panel allowances \(10^{-7},4\cdot10^{-6},4\cdot10^{-9},6\cdot10^{-8}\). These are added to the [ball integration output](../../data/generated/coarse-euler-response-geometry/late-cert-nov23/node-three-curvature.log) before square roots or sign conclusions.

For the transpose tail, condition on \(a\sim N(0,I_2)\): \(U_j\) is normal with mean \((\tanh(aX)M)_j\) and variance \(C_{jj}<0.22\), using the original backward derivative and covariance matrices \(M,C\). For the even convex function \(g(u)=(|u|-1.75)_+^2\), \(\mathbb E g(m+\sigma Z)\) increases in \(|m|\) by even convexity and in \(\sigma\) by adding an independent Gaussian and using Jensen. On each of \(1024^2\) outer cells of \([-8,8]^2\), interval-evaluate the mean and round its absolute upper bound up to the next multiple of \(0.001\). For each such grid point through \(6.001\) and each upper standard deviation, precompute a 256-panel upper sum of \(g\) in the single conditional Gaussian. Each interval integral is bounded by the product of its length, the largest density and the largest enclosed value. Charge \(10^{-12}\) for each inner omitted tail by integrating \((6.001+0.47|Z|)^2\) on \(|Z|>8\). Charge \(10^{-12}\) outside the two-dimensional outer domain since \(\mathbb E U_j^2\le 36.22\). The [result](../../data/generated/coarse-euler-response-geometry/late-cert-nov23/node-three-tail.log) encloses the upper sum. Its upper endpoint gives the rigorous RMS bound used above.

Independently compiling and running both integrals reproduced the [curvature output](../../data/generated/coarse-euler-response-geometry/late-cert-nov23/node-three-curvature-repeat.log) and the [transpose output](../../data/generated/coarse-euler-response-geometry/late-cert-nov23/node-three-tail-repeat.log) byte for byte. The compiler and ball-arithmetic assumptions are those in the two-step proof.

<details>
<summary>Exact integration bodies and reproduction command</summary>

Signed curvature moments

~~~cpp
 const V rstep = {Ball(3.)-Ball(.015252695,.000082156),
                  Ball(4.)-Ball(.012843115,.000091026),
                  Ball(-5.)-Ball(-.019691860,.000102491)};
 auto sig = integrate<4,3>(48,[&](V z) {
     V h=top(z), v0{}, b{};
     for(int i=0;i<3;i++)v0[i]=th(h[i]);
     Ball w1=d*dot(v0,y), w2=d*dot(v0,yr);
     for(int i=0;i<3;i++)b[i]=w1*r[i]*(1.-v0[i]*v0[i]);
     array<Ball,4> out{};
     for(int j=0;j<3;j++) {
         Ball m;
         for(int i=0;i<3;i++)m=m+h[i]*tc[i][j]+b[i]*coef[i][j];
         Ball m2=m*m, nu=var[j], wr=w2*rstep[j], wr2=wr*wr;
         Ball mom2=m2+nu, mom3=m*(m2+3.*nu);
         Ball mom4=m2*m2+6.*nu*m2+3.*nu*nu;
         Ball mom6=m2*m2*m2+15.*m2*m2*nu+45.*m2*nu*nu+15.*nu*nu*nu;
         Ball f2=-2.*v0[j]*(1.-v0[j]*v0[j]);
         Ball f3=-2.*(1.-v0[j]*v0[j])*(1.-3.*v0[j]*v0[j]);
         out[0]=out[0]+wr*(2.*f2*mom2+(Ball(10)/3.)*f3*mom3);
         out[1]=out[1]+wr2*(4.*f2*f2*mom2+16.*f2*f3*mom3+16.*f3*f3*mom4);
         out[2]=out[2]+wr2*mom4;
         out[3]=out[3]+wr2*mom6;
     }
     return out;
 });
 for(auto z:sig) show("raw",z);
}
~~~

Transpose excess

~~~cpp
 const int na=1024, nz=256, nm=6002;
 const double ha=16./na,hz=16./nz;
 auto masses=[](int size) {
     std::vector<Ball> result;
     for(int i=0;i<size;i++){
         double width=16./size, center=-8.+(i+.5)*width;
         double near=std::max(0.,std::abs(center)-width/2.);
         result.push_back(Ball(expneg(near*near/2.),1e-12)*Ball(.3989422804014327,1e-15)*width);
     }
     return result;
 };
 auto am=masses(na),zm=masses(nz);
 std::vector<Ball> axis(na);
 for(int i=0;i<na;i++)axis[i]=th(Ball(-8.+(i+.5)*ha,ha/2.));
 std::array<std::vector<double>,3> table;
 for(int j=0;j<3;j++){
     Ball sd(root(D[j][j]).hi());
     for(int k=0;k<nm;k++){
         Ball tail;
         for(int i=0;i<nz;i++){
             Ball val=Ball(k)/1000.+sd*Ball(-8.+(i+.5)*hz,hz/2.);
             Ball excess(std::max(0.,(Ball(val.mag())-1.75).hi()));
             tail=tail+zm[i]*excess*excess;
         }
         table[j].push_back((tail+Ball(0.,1e-12)).hi());
     }
 }
 Ball tail;
 for(int i=0;i<na/2;i++){
     Ball line;
     for(int j=0;j<na;j++){
         V source={axis[i],axis[j],th(x6*Ball(-8.+(i+.5)*ha,ha/2.)+
                                       x8*Ball(-8.+(j+.5)*ha,ha/2.))};
         Ball total;
         for(int k=0;k<3;k++){
             Ball mu;
             for(int n=0;n<3;n++)mu=mu+source[n]*A[n][k];
             int key=std::ceil((Ball(mu.mag())*1000.).hi());
             assert(key>=0 && key<nm);
             total=total+table[k][key];
         }
         line=line+am[j]*total;
     }
     tail=tail+2.*am[i]*line;
 }
 show("transpose tail",root(tail+Ball(0.,1e-12)));
}
~~~

From the checkout root run

~~~sh
python3 - <<'REPLAY'
from pathlib import Path
import subprocess
import tempfile
study = Path("studies/coarse-euler-response-geometry")
text = (study / "late-cert-nov23.md").read_text()
bodies = [part.split("~~~", 1)[0] for part in text.split("~~~cpp\n")[1:]]
source = (study / "trained_certificate.cpp").read_text()
markers = ('    show("max allowed readout RMS"', '    auto lower=integrate<21,2>')
assert len(bodies) == len(markers)
with tempfile.TemporaryDirectory() as temp:
    for i, (body, marker) in enumerate(zip(bodies, markers)):
        assert source.count(marker) == 1
        cpp, binary = Path(temp) / f"proof{i}.cpp", Path(temp) / f"proof{i}"
        cpp.write_text(source.split(marker)[0] + body)
        subprocess.run(["g++", "-O3", "-std=c++17", "-ffp-contract=off", str(cpp), "-o", str(binary)], check=True)
        subprocess.run([str(binary)], check=True)
REPLAY
~~~

</details>
