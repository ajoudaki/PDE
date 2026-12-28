# A fixed Gaussian operator for the 24-step entry calculation

## Numerical test fixed before evaluation

Use the original unit-scale Gaussian initialization, simultaneous trained updates and effective step \(3/20\). Test whether one-dimensional Hermite coefficients suffice to verify both the first prediction and a nonzero returning component of the first trained transpose response. Use odd degrees up to 25, a midpoint mesh of spacing at most \(1/1024\) on \([-12,12]\), and analytic bounds on the quadrature and Hermite tails. The first prediction must have joint Euclidean interval width below \(0.0002\), and the Frobenius RMS of the returning component must have a strictly positive certified lower bound. The comparable degree-one projection must give zero initial readout increment. Retain failed bounds. Run twice with unchanged inputs and compare outputs. The test stops after these calculations. Its numerical claim concerns the initial forward and first trained transpose calls. The operator representation and polynomial verification procedure will be derived for arbitrary fixed horizon.

## One bounded operator realizes the entire initialized matrix history

Let \(X=[e_1,e_2,(3/5,4/5)^\top]\), \(y=(3,4,-5)^\top\), \(f=\tanh\) and \(d=3/20\). In the width-first population limit the initial matrix and its transpose can be represented as a single adjoint pair of bounded operators between two fixed real \(L^2\) spaces. This allows signed addition of responses produced at different times, including at a zero query pivot.

Construct the spaces using independent standard Gaussian coordinates. Begin on the source space with two coordinates \(a_1,a_2\) for the first preactivation. On each space form the normalized products of probabilists' Hermite polynomials in the coordinates constructed so far, including the constant 1. For each distinct source basis monomial \(e\), introduce a target standard Gaussian coordinate \(Z_e\). For each distinct target monomial \(g\), introduce a new source Gaussian coordinate \(Y_g\), independent also of \(a_1,a_2\). At each stage retain the earlier coordinates and indices. Iterate countably many times, and take the spaces \(H_s,H_t\) of square-integrable functions of their respective coordinates. Every finite monomial occurs at a finite stage. The resulting monomials are complete because finite-coordinate cylinder functions are dense and the Hermites are complete for a finite Gaussian product.

Define isometries \(S:H_s\to H_t,\ T:H_t\to H_s\) by \(Se=Z_e\) and \(Tg=Y_g\), extended linearly and continuously. The images form centered jointly Gaussian families, with \(\mathbb E[(Sx)(Sx')]=\langle x,x'\rangle\) and the same identity for \(T\). Put
\[
                   \mathcal W=S+T^*,\qquad \mathcal W^*=T+S^* .
\]
Here \(^*\) denotes the Hilbert space adjoint. Both operators have norm at most 2. For a finite source Hermite polynomial \(x\), \(Sx\) replaces every basis monomial by its single target coordinate. \(T^*x\) selects the coefficients of the single coordinates \(Y_g\) and restores the target monomials \(g\). The analogous rules give \(\mathcal W^*\) on target polynomials. In particular the adjoint includes information returning through earlier queries.

Use these fixed operators columnwise in the row recursion. With \(p_0=(a_1,a_2)X,\ w_0=0\), define
\[
\begin{aligned}
 q_k&=f(p_k),&
 h_k&=\mathcal W q_k+d\sum_{i<k} b_i\,\mathbb E[q_i^\top q_k],&
 v_k&=f(h_k),\\
 F_k&=\mathbb E[w_kv_k^\top],&
 r_k&=y-F_k,&
 b_k&=(w_kr_k^\top)\odot f'(h_k),\\
 u_k&=\mathcal W^* b_k+d\sum_{i<k}q_i\,\mathbb E[b_i^\top b_k],&
 p_{k+1}&=p_k+d\{f'(p_k)\odot u_k\}X^\top X,&
 w_{k+1}&=w_k+dv_k r_k .
\end{aligned}
\]
The source and target rows are functions on separate spaces. Their moments and hence the functions serving as queries are deterministic.

To identify the law, induct on the successive scalar queries. Every source query \(x\) at that point is measurable with respect to \(a_1,a_2\) and the Gaussian family \(Tb\) of preceding transpose inputs \(b\). Indeed the signed part of each transpose image is in the span of the forward inputs then known. More explicitly, for a target input \(c\) orthogonal to all preceding \(b\), the centered Gaussian \(Tc\) is independent of these arguments of \(x\). Therefore \(\langle T^*x,c\rangle=\langle x,Tc\rangle=0\), so \(T^*x\) belongs to the span of the preceding \(b\). The same argument for a target query puts its \(S^*\) image in the span of the preceding source inputs. This proves the measurability induction starting with \(p_0,w_0\).

If \(e\) is the normalized residual of \(x\) against all earlier forward inputs, then \(Se\) is a standard Gaussian independent of the previously revealed target variables. For each old normalized transpose direction \(g\),
\[
 \langle g,T^*e\rangle=\langle Tg,e\rangle
                       =\langle\mathcal W^*g,e\rangle,
\]
because \(S^*g\) lies in the earlier forward span. Thus \(\mathcal W e\) is precisely a fresh Gaussian plus the old transpose directions with the coefficients fixed by adjointness. If the residual is zero, linearity gives exactly the old-span image. The reverse verification is identical with \(S,T\) interchanged. This proves agreement with both query rules of the [fixed-horizon identification](tp_history.md), including singular spans. No matrix operator convergence in width is needed. This construction concerns the row observables at each fixed horizon.

## A multivariate polynomial trial with only scalar integrations

For any finite trial made of polynomial rows with finite coordinate support, the fixed operators, sums, products and inner products in these equations are computable by finite Hermite coefficient arithmetic. Equivalently one can convert ordinary monomials and take products of univariate Gaussian moments. In particular, estimate the error of the *combined* polynomial representing any proposed feature contraction. Terms sharing a coefficient retain their sign until their discrepancy is squared.

An explicit means to certify every nonlinear trial discrepancy is as follows. Suppose \(P,U,C\) are polynomials on finitely many independent Gaussian coordinates and \(g\) is \(f\) or \(f'\). To bound \(\|C-g(P)U\|_2\), choose a coordinate cube \(D=[-A,A]^m\) and bound \(|P|\le M\) on \(D\) by absolute polynomial coefficients. Approximate \(g\) on \([-M,M]\) by a scalar polynomial \(B\) within \(\epsilon\). For example the Bernstein polynomial of order \(n\) there has error at most \(M\operatorname{Lip}(g)/\sqrt n\), by its binomial expectation and variance. Scalar function values at the nodes may be outward enclosed to additional prescribed precision. With \(B_0=\sup |g|\le1\) a valid error bound is
\[
 \bigg(\int_D(C-B(P)U)^2\bigg)^{1/2}
 +\epsilon\|U\|_2
 +\bigg(\int_{D^c}C^2\bigg)^{1/2}
 + B_0\bigg(\int_{D^c}U^2\bigg)^{1/2}.
\]
All integrals use the standard Gaussian measure. Each on-cube monomial integral factors into scalar truncated moments, and the complementary polynomial integrals are the full moments minus the on-cube values. The scalar moments follow by integration by parts from Gaussian mass and density at the endpoints. For fixed polynomials the two tail terms tend to zero as \(A\) increases. After selecting a cube one can refine \(B\) and arithmetic precision arbitrarily. This gives an upper bound arbitrarily close to the actual local norm, since the true residual on the selected cube changes by at most \(\epsilon\|U\|_2\). Monomial counts and needed precision can still be very large.

Here is how to propagate the verification through training. Write \(e_p,e_u\) for enclosures of \(\|p-P\|_2,\|u-U\|_2\). For a scalar product in a gate and any \(R>0\),
\[
 \|g(p)u-C\|_2
 \le B_0 e_u+\operatorname{Lip}(g)R e_p+
      2B_0\|(|U|-R)_+\|_2+\|g(P)U-C\|_2 .
\]
This follows by inserting \(g(p)U\) and splitting the size of \(U\) at \(R\). The tail norm can itself be enclosed by the same cube argument applied to the scalar Lipschitz function \(t\mapsto (|t|-R)_+\), which is bounded by \(|t|\) outside the cube. This permits unbounded trial polynomials in a gate. Standalone gates use their Lipschitz constant directly. All query errors propagate with factor at most 2. For an inner product of rows \(u,v\) with trials \(U,V\), the error is at most \(e_u\|V\|_2+e_v\|U\|_2+e_ue_v\). Ordinary interval arithmetic suffices for the scalar residuals and trained rank increments. A direct endpoint test is the Euclidean distance from \(y\) to the trial \(\widehat F_{24}\) plus its certified prediction error, with threshold \(1/\sqrt2\).

For fixed finite horizon the resulting family of certificates can reach arbitrary positive accuracy in principle. To see this, take sequences of rational finite Hermite polynomials approximating *each exact row* in \(L^2\), possible by density. The auxiliary linear predictions track because the operators are bounded. If \(P_n\to p,\ U_n\to u\) in \(L^2\), then \(g(P_n)U_n\to g(p)u\) in \(L^2\) by the last split and truncation of \(u\). More precisely, \(\|(|U_n|-R)_+\|_2\le\|U_n-u\|_2+\|(|u|-R)_+\|_2\). For fixed \(R\) the propagated \(R e_p\) tends to zero by induction, and then \(R\) can tend to infinity. Thus taking the infimum over rational cutoffs makes the upper bounds tend to zero too. For an algorithm, enumerate rational finite trial rows, cutoffs, cubical truncations and scalar approximation orders, refining rational enclosures. This existence argument does not supply an economical degree or support at step 24. The computational advantage over the earlier existence proof is that all multidimensional integrations of general row functions have been eliminated. The remaining cost is sparse polynomial construction, coefficient growth and stability of the propagated errors.

## Benchmark of the first return through the trained transpose

Let \(C_{ij}=\mathbb E[q_{0,i}q_{0,j}]\) and \(\sigma^2=C_{jj}\), common to all three unit inputs. Since \(q_0\) depends only on the two original coordinates, \(h_{0,j}=Sq_{0,j}\), a Gaussian row with covariance \(C\). Write \(H_m(z)=\mathrm{He}_m(z)/\sqrt{m!}\) for normalized Hermites, \(Z\sim N(0,1)\), and
\[
 c_m(t)=\mathbb E[f(tZ)H_m(Z)],\qquad
 K_t(r)=\sum_{m\ {\rm odd}}c_m(t)^2r^m .
\]
The generating function of the Hermites gives \(\mathbb E[H_m(Z)H_\ell(Z')]=\mathbf1_{m=\ell}r^m\) for a Gaussian pair of correlation \(r\). Therefore for input columns \(x_i\),
\[
 C_{ij}=K_1(x_i^\top x_j),\qquad
 F_{1,j}=d\sum_i y_i K_\sigma(C_{ij}/\sigma^2).
\]
Limiting both nonlinearities to first-order Hermite projections would make every final feature a linear function of \(x_i\), with common scalar coefficients across inputs. Since \(Xy=0\), their first readout increment would vanish. Actual higher coefficients generate an initial contrast.

At the first nonzero transpose query,
\[
 b_{1,j}=d\, r_{1,j} f'(h_{0,j})\sum_i y_i f(h_{0,i}).
\]
The returning part is \(S^* b_{1,j}\) and its pairing with \(q_{0,j}\) is
\[
 m_j=d\,r_{1,j}\sum_i y_i\,
       \mathbb E[k(h_{0,j})f(h_{0,i})],
 \qquad k(x)=x f'(x).
\]
Since \(\|q_{0,j}\|_2=\sigma\), the Frobenius RMS of \(S^*b_1\) is at least \(\|m\|_2/\sigma\). The mixed averages obey the same Hermite expansion with coefficients \(\mathbb E[k(\sigma Z)H_m(Z)]c_m(\sigma)\). On a diagonal use the scalar expectation directly. For each nonnegative off-diagonal correlation \(r<1\), the degree-25 remainder in \(K_t\) lies in \([0,r^{27}E_t]\), where \(E_t=\mathbb E[f(tZ)^2]-\sum_{m\le25}c_m(t)^2\). The mixed remainder has magnitude at most \(r^{27}\sqrt{E_\sigma}/2\) by Cauchy–Schwarz and \(|x|\operatorname{sech}^2 x\le1/2\), using \(\cosh^2 x\ge1+x^2\).

For the numerical bounds, let \(T\) be a scalar function with \(\|T\|_\infty,\|T'\|_\infty,\|T''\|_\infty\) bounded by \(B,L,D_2\). For a Hermite coefficient of \(T(tZ)\), \(0<t\le1\), truncation past \(|Z|=12\) costs at most \(B\sqrt{2\phi(12)/12}\), by Cauchy–Schwarz and a Gaussian tail bound, with \(\phi\) the standard Gaussian density. On each midpoint panel of width \(h\) the absolute integral error is at most \(h^2/8\) times the integral of the absolute second derivative there. Integrate the Taylor remainder about the midpoint to see this, using the cancellation of the linear term. The full discretization contribution is at most
\[
 \frac{h^2}{8}\{D_2+2L\sqrt{m+1}+B\sqrt{(m+1)(m+2)}\},
\]
by \((\mathrm{He}_m\phi)'=-\mathrm{He}_{m+1}\phi\) and \(\|H_m\|_2=1\). Uncertainty \(\delta\) in \(t\) contributes at most \(L\delta\) by \(\mathbb E[|Z H_m(Z)|]\le1\). The code uses bounds \((1,1,2)\) for \(f\), \((1,2,7)\) for \(k\), \((1,2,6)\) for \(f^2\) and \((1,3,12)\) for \(kf\). Indeed \(g=f'=1-f^2\) obeys \(g'=-2fg\), \(g''=4f^2g-2g^2\); inserting these in \((xg)'\) and \((xg)''\) gives the bounds above. The rule uses only even integrands after multiplication by the appropriate Hermites.

The first prediction intervals have combined Euclidean diameter below **0.00001522**. The signed pairings \(m_1,m_2,m_3\) respectively lie in \([0.0204043,0.0204290]\), \([0.0223122,0.0223664]\), \([0.0427212,0.0428000]\). In particular
\[
                         \|S^*b_1\|_F>0.0833503 .
\]
Both predeclared tests passed, and the two raw outputs agreed byte-for-byte. The [implementation](entry-alternative.py) uses Python decimal interval endpoints with precision 42, expanding rounded elementary operations outward. See the [first result](../../data/generated/coarse-euler-response-geometry/entry-alternative/first.json) and [repeat](../../data/generated/coarse-euler-response-geometry/entry-alternative/repeat.json). Run from the checkout root with

~~~sh
python3 -B studies/coarse-euler-response-geometry/entry-alternative.py
~~~

The numerical bound certifies that the trained transpose already returns a nonzero component on the original source features. The following full-horizon test measures the cost of limiting both the degree and the number of later Gaussian coordinates.

## Full-horizon feasibility test fixed before generating its trials

Project all row functions to odd Hermites of total degree at most three. Retain the three forward Gaussian directions generated by the projected initial features and the three returning Gaussian directions generated by the first projected trained transpose block. Keep all trained matrix increments. Project using tensor Gauss–Hermite rules on just the five retained source and three retained target coordinates, with orders 7 and 9, one complete 24-step trial each. Require both anchor blocks to have QR diagonals above \(10^{-6}\) and projection of a polynomial basis to reproduce that basis to \(10^{-9}\) for interpretability. An endpoint difference over \(0.15\) flags numerical resolution dependence.

Freeze endpoint polynomial coefficients to multiples of \(10^{-8}\). For each trial, test whether the part of the last forward query outside the retained target Gaussian coordinates alone exhausts the triangle-inequality budget in the preceding norm-propagation procedure, granting all previous errors and the last activation projection exactness for free. A strict failure excludes this certificate for the given rational trial regardless of the accuracy of its generating quadrature. A pass leaves the earlier errors to be checked. The rigorous obstruction and trial center are reported separately. Stop after both designs and exact rational evaluations without fitting another basis or changing the cutoffs.

### A rigorous obstruction for both cubic trials

The trial rows use 40 source basis functions and 13 target basis functions. Specifically, orthonormalize the cubic projections of the three initial source features to obtain \(\varphi_1,\varphi_2,\varphi_3\), functions only of the original pair \(a\), and use three target coordinates \(Z_i=S\varphi_i\). Orthonormalize the first trained target transpose block to obtain \(g_1,g_2,g_3\), functions of \(Z\), and include three source coordinates \(Y_i=Tg_i\). These operations specify the coordinate spaces; the test below holds for *any* orthonormal \(\varphi_i,g_i\) with the indicated dependence. The retained forward operator on any source trial \(q\) is
\[
   \sum_i Z_i\langle\varphi_i,q\rangle+
   \sum_i g_i\langle Y_i,q\rangle .
\]
The reverse trial uses its adjoint. The Gaussian designs generated two candidate trajectories from the initialized training rule using the specified projections. The numerical basis reproduction defects were below \(1.6\times10^{-15}\), and the minimum diagonal in either anchor QR exceeded \(0.0492\).

Let \(\hat q_j,\hat v_j,\hat w\) denote the rounded polynomials at node 24, with coefficients divided by \(10^8\) in the normalized Hermite basis. Their trial center is the exact three-vector \(\hat F=(\langle\hat w,\hat v_j\rangle)_j\). Denote by \(q_j^{Y}=\hat q_j-\mathbb E[\hat q_j\mid a]\) the sum of terms involving at least one \(Y\) coordinate. It is orthogonal to each \(\varphi_i\). Thus \(Sq_j^{Y}\) is a discarded Gaussian independent of \(Z\) and with RMS \(\|q_j^{Y}\|_2\). The other omitted first-chaos component, from the part depending only on \(a\), is orthogonal to \(Sq_j^{Y}\) by the isometry. The returning term \(T^*\hat q_j\) and all the trained forward increments are functions of \(Z\). In consequence, even with all earlier discrepancies set to zero, any terminal trial preactivation depending only on \(Z\) incurs at least \(\|q_j^{Y}\|_2\) in the forward-query discrepancy on \(\hat q_j\). The procedure above propagates this by the unit activation Lipschitz constant and then by \(\|\hat w\|_2\) at the readout. Its resulting *upper-bound expression* has an unavoidable term at least
\[
                 \|\hat w\|_2\left(\sum_j\|q_j^Y\|_2^2\right)^{1/2}.
\]
This is a lower bound on what this particular certificate charges. A direct signed Gaussian average may charge much less at the true endpoint.

| Quadrature order used to generate coefficients | Rounded trial residual norm | Three discarded source RMS norms, rounded down | Minimum resulting charge at readout |
|---:|---:|---|---:|
| 7 | \(8.28270562\) to \(8.28270563\) | \(0.43476837,\ 0.50626723,\ 0.65128985\) | \(>4.68134620\) |
| 9 | \(7.69182254\) to \(7.69182255\) | \(0.29741598,\ 0.40983254,\ 0.51875764\) | \(>3.64665740\) |

All table bounds follow from integer arithmetic on the saved coefficients. Squared residuals have denominator \(10^{32}\), as does the squared readout charge. In particular the last omitted Gaussian's charge already exceeds the whole \(1/\sqrt2\) allowance more than fivefold for either trial, independently of the poor centers. The endpoint centers generated at the two orders differed by \(0.94891\), failing the \(0.15\) resolution gate. Consequently the computed trajectories do not determine the endpoint of exact cubic Galerkin projection at the population measure. The integer calculation does exclude the two specific polynomial trials in the table and quantifies a concrete obstruction to this selected support and norm estimate at their terminal states.

The concrete trial also yields a rank requirement. Put \(A_{ij}=\|\hat w\|_2^2\langle q_i^Y,q_j^Y\rangle\). For any \(r\) additional target Gaussian coordinates the mean-square cost from the frozen missing source block is at least the sum of the \(3-r\) smallest eigenvalues of \(A\). Indeed conditioning a Gaussian on linear Gaussian observations gives its orthogonal projection onto their span. For the Hilbert space map whose three columns are the missing Gaussian signals, projecting away \(r\) directions can remove at most the sum of the \(r\) largest squared singular values. This follows by diagonalizing its covariance and using the diagonal entries of a rank-\(r\) projection, which lie in \([0,1]\) and sum to \(r\). The other unretained Gaussian signals from pure \(a\)-monomials are orthogonal to this block and add a positive semidefinite Gram, so the same lower bound holds for the full Gaussian signal even if the new coordinates mix both blocks.

In the order-7 trial the leading \(2\)-by-\(2\) principal block of \(A-1.90I\) is positive definite, so at least two eigenvalues of \(A\) exceed \(1.90\). Even the best single added coordinate leaves a charge above \(\sqrt{1.90}>1.37\). In the order-9 trial \(A-0.74I\) is positive definite on all three columns. **Even the best two added Gaussian coordinates leave a charge above \(\sqrt{0.74}>0.86\)**, already exceeding \(1/\sqrt2\). The [integer principal minors](../../data/generated/coarse-euler-response-geometry/entry-alternative/cubic-rank.json) verify both strict inequalities. These are necessary conditions at the frozen step-24 queries. Enlarging the space and retraining changes those queries.

At degree one the exactly projected trajectory has \(F_k=0\) for every \(k\le24\). The initial projected readout increment vanishes by \(Xy=0\), so the first readout is zero. Hence the first trained transpose block and both hidden updates vanish, and the same argument repeats at the next step. The terminal trial residual is exactly \(\sqrt{50}\). At cubic degree the trajectories develop nonzero readouts, but the terminal calculations above do not certify one-percent entry. The general fixed-operator reduction remains available with more Gaussian directions or a signed endpoint error estimate.

The [trial generator and integer check](entry-alternative-cubic.py) save the 25 trial predictions, anchor checks and integer coefficients in the [complete output](../../data/generated/coarse-euler-response-geometry/entry-alternative/cubic.json). Reproduce to a fresh output filename:

~~~sh
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B \
  studies/coarse-euler-response-geometry/entry-alternative-cubic.py /tmp/pde-cubic-entry.json
~~~
