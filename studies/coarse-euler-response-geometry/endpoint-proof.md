# Conditional endpoint integration at step 24

For the original unit-scale Euler trajectory the last two Gaussian innovations can be replaced jointly by a correction on the step-23 prefix. If both specified projection residuals are at most \(0.008\), the deterministic Euclidean error at step 24 is below \(0.00958\). A second rule, valid at every value of the prefix moments, computes both innovations by one-dimensional quadrature with total endpoint error below \(4\cdot10^{-9}\) when the prefix expectations are exact. The original radius \(0.478\) still requires a population enclosure on the prefix.

## Decision fixed before the calculation

Use the original unit labels, step \(d=3/20\), and step-24 endpoint. Condition through the forward query at step 23. Replace both remaining Gaussian blocks by a prediction computed on this prefix, keeping the signed response of the same Gaussian matrix queried first backward and then forward. Test the analytic error majorant on the two archived full Gaussian designs and compare the corrected prediction with their archived endpoints. Record the backward and forward residual norms in the old query spaces. The feasibility cutoff for this last update is 0.01 in Euclidean prediction norm at both designs. Require reproduction of the prefix predictions within \(10^{-8}\), orthogonality and adjoint errors below \(10^{-8}\), and a repeat of the calculation. The finite designs can test the budget. A proof for the original endpoint needs bounds under the Gaussian laws. Also derive a uniform deterministic quadrature error for both eliminated blocks assuming exact prefix integrals, so that the cost and error of this last integration are explicit even if its residuals cannot be enclosed. Stop after this comparison.

## A signed correction on the prefix

Write \(K=24\), \(k=23\), \(f=\tanh\), \(X=[e_1,e_2,(3/5,4/5)^\top]\), and \(y=(3,4,-5)^\top\). Use one source probability space for a first-layer row and one target probability space for a second-layer row. The source preactivation and activation at step \(i\) are \(p_i\) and \(q_i=f(p_i)\). The target preactivation and activation are \(h_i\) and \(v_i=f(h_i)\). The scalar readout is \(w_i\), the residual is \(r_i=y-\mathbb E[w_i v_i^\top]\), and the backward query row is \(b_i=w_i r_i^\top\odot f'(h_i)\). For a block of three scalar functions, its operator norm is the norm of the map from \(\mathbb R^3\) to its \(L^2\) row space given by forming their linear combination. Stars denote the adjoint between these Hilbert spaces. Initially the two input weights of a source row are independent standard normals, the middle matrix has independent centered Gaussian entries of variance \(1/n\) at width \(n\), independent of the input weights, and \(w_0=0\). All estimates below are at the width-first fixed-step limit identified by [the Gaussian history construction](tp_history.md).

At the end of the forward query at \(k\), let \(P\) project onto all revealed source query columns and let \(Q\) project onto all previously revealed target query columns. The unrevealed target part of the last backward block is \(B=(I-Q)b_k\). Write \(\bar W_0\) for the two-sided conditional mean of the initial middle matrix given this prefix, and set
\[
 T=\bar W_0+d\sum_{i=0}^{k} b_iq_i^*,\qquad
 \bar u_k=\bar W_0^* b_k+d\sum_{i<k} q_i b_i^* b_k .
\]
Thus \(T\) includes the last trained rank increment. For each \(j=1,2,3\), define the source-dependent column \((\ell_j)_i=f'(p_{k,i})(X^\top X)_{ij}\), a source scalar \(m_j=p_{k,j}+d\bar u_k\ell_j\), and a nonnegative variance
\[
 s_j^2=d^2\ell_j^\top B^*B\,\ell_j .
\]
The row \(w=w_{24}=w_k+d v_k r_k\) is already available on the target prefix. For a scalar standard normal \(Z\), define \(M_j=\mathbb E_Z f(m_j+s_j Z)\) and \(H_j=\mathbb E_Z f'(m_j+s_j Z)\). Gaussian conditioning and integration by parts give the exact endpoint
\[
 \begin{aligned}
 \mu_j&=T M_j+d B\,\mathbb E[\ell_j H_j],\\
 t_j&=1-\mathbb E H_j-\|P M_j\|_2^2,\\
 F_{24,j}&=\mathbb E\!\left[w\,\mathbb E_Z f(\mu_j+\sqrt{t_j}Z)\right].
 \end{aligned}
\]
Indeed the conditional backward query adds one centered Gaussian row with covariance \(B^*B\) to \(\bar u_k\). Its cross moment with \(q_{24,j}\) is \(d B^*B\,\mathbb E[\ell_j H_j]\). Multiplication by the adjoint conditional-mean coefficients gives the term with \(B\), including at a singular covariance because \(B\) vanishes on the kernel of \(B^*B\). Old source columns pair with the conditional mean \(M_j\), and \(f^2=1-f'\) gives the displayed variance of the forward residual. These are the joint last-update formulas from [the endpoint history](step24-witness.md).

Define a prefix prediction by
\[
 \hat q_j=f(m_j),\qquad
 F^\star_j=\mathbb E\!\left[w f\!\left(T\hat q_j+
                         d B\,\mathbb E[\ell_j f'(m_j)]\right)\right].
\]
It retains the drift linear in \(B\) produced by querying the same Gaussian matrix in the two directions. It uses the old source and target variables throughout. Let \(a_j=\|(I-P)\hat q_j\|_2\), \(b=\|B\|_{\rm op}\), and \(c=2/(3\sqrt3)=\|f''\|_\infty/2\). Put \(e_j=c\|s_j^2\|_2\). Then
\[
 |F_{24,j}-F^\star_j|
 \le \|w\|_2\left\{\|T\|_{\rm op} e_j+
           d\sqrt2\, b\,\mathbb E s_j^2+
           c\left[(a_j+e_j)^2+\mathbb E s_j^2\right]\right\}.       \tag{1}
\]
To prove this, Taylor-expand each scalar Gaussian expectation about its conditional mean. The first-order term integrates to zero. Since \(\|f'''\|_\infty\le2\), the pointwise errors satisfy \(|M_j-\hat q_j|\le c s_j^2\) and \(|H_j-f'(m_j)|\le s_j^2\). Here \(f'''=-2(1-f^2)(1-3f^2)\), whose absolute maximum on the real line is 2. The column bound \(\|\ell_j\|\le\sqrt 2\) follows from \(0\le(X^\top X)^2\le 2X^\top X\) and \((X^\top X)_{jj}=1\). These inequalities give the first two charges in (1) by the Lipschitz continuity of \(f\) and Cauchy–Schwarz. The forward variance equals
\[
 t_j=\|(I-P)M_j\|_2^2+
          \mathbb E[\operatorname{Var}_Z f(m_j+s_jZ)] .
\]
The two summands are at most \((a_j+e_j)^2\) and \(\mathbb E s_j^2\), respectively. For the latter use \(f(m_j)\) as a trial for the conditional mean and the unit Lipschitz bound. The last scalar Gaussian smoothing therefore costs at most \(c\mathbb E|w|\,t_j\), which proves (1).

Universal bounds at this horizon are \(\|T\|_{\rm op}<430\), \(\|w_i\|_2<11\) for \(0\le i\le K\), and \(b<300\). To check them, \(\|v_i\|_{\rm op}\le\sqrt3\), so the readout update obeys
\[
 \|w_{i+1}\|_2^2-\|w_i\|_2^2
 \le d[2y^\top r_i-(2-3d)\|r_i\|^2]
 \le d\|y\|^2/(2-3d).
\]
Write \(S=\sum_{i<K}\|r_i\|^2\). Summing the first inequality and using the nonnegativity of the left endpoint norm gives \((2-3d)S\le2\sqrt{K\|y\|^2S}\), hence \(S<1998\). Summing the squared readout bounds gives \(\sum_{i<K}\|w_i\|_2^2<1336\). Also \(\|b_i\|_{\rm op}\le\|w_i\|_2\|r_i\|\), \(\|q_i\|_{\rm op}\le\sqrt3\). The conditional mean is \(W_0P+QW_0(I-P)\) and has norm at most \(\sqrt2\|W_0\|_{\rm op}\) by orthogonality of \(P\) and \(I-P\) on the input. The Gaussian matrix norm has upper limit 2 in probability by the comparison in [the step-three proof](step24-witness.md). Applying the finite-width inequalities and taking the fixed-step limit yields \(\|T\|_{\rm op}\le 2\sqrt2+d\sqrt{3(1998)(1336)}<430\) on the prefix row functions. This last passage only uses the operator estimate on those functions to which \(T\) is applied. They are bounded functions of the old Gaussian rows, so the same conditional transcript coupling and convergence of finite-rank products as for the history applies. Finally \(\|b_k\|_{\rm op}\le11(\sqrt{50}+11\sqrt3)<300\).

In (1), \(s_j^2\le 2d^2 b^2\). If \(b\le0.008\) and \(\max_j a_j\le0.008\), substitution and multiplication by \(\sqrt3\) give \(\|F_{24}-F^\star\|<0.00958\). Replacing both ceilings by \(0.05\) gives \(0.374\). Thus it would suffice to certify the former residual ceilings and enclose this one prefix prediction within \(0.4684\) of the original archived center.

## A uniform bound for both scalar integrations

A single rule approximates \(S(m,\sigma)=\mathbb E_Z f(m+\sigma Z)\) and \(H(m,\sigma)=\mathbb E_Z f'(m+\sigma Z)\) to absolute error \(\epsilon=4\cdot10^{-13}\), uniformly for real \(m\) and \(\sigma\ge0\). It uses at most 1,024 real nodes. In this error statement all weights, functions and evaluations are exact real numbers; interval rounding can be budgeted separately in an implementation.

* For \(0\le\sigma\le1\), integrate \(f(m+\sigma z)\phi(z)\) and \(f'(m+\sigma z)\phi(z)\) on \([-8,8]\), where \(\phi\) is the standard normal density.
* For \(\sigma>1\), write \(g(u)=f'(u)/2\), a probability density, and let \(\Phi\) denote the standard normal distribution function. Integrate \(g(u)[2\Phi((m-u)/\sigma)-1]\) and \(2g(u)\phi((m-u)/\sigma)/\sigma\) on \([-16,16]\). The first identity follows by writing \(f(x)=2\int_{-\infty}^x g(u)\,du-1\) and exchanging the integrals. Differentiating in \(m\) under that integral gives the second.

In either case use 8-point Gauss–Legendre on panels of length \(1/4\). On any complex disk of radius \(1/2\) around a real point the integrands have modulus below 2. For the thin Gaussian this uses \(|\tanh(x+iy)|\le1\) for \(|y|\le1/2\), \(|f'(x+iy)|\le\sec^2(1/2)<1.30\), and \(|\phi(x+iy)|\le e^{1/8}/\sqrt{2\pi}\). In the second rule the complex argument of \(\Phi\) has imaginary part of modulus at most \(1/2\), so integrating vertically from the real axis gives \(|2\Phi(x+iy)-1|\le1+e^{1/8}/\sqrt{2\pi}\). The discarded tails cost at most \(2\phi(8)/8\) in the first rule and \(1-\tanh16<2e^{-32}\) in the second. In the latter estimate \(|2\Phi-1|\le1\) on the real line and \(2\phi/\sigma\le1\). The exact real Gauss remainder follows by Hermite interpolation at its eight nodes. The squared monic node polynomial on a panel of length \(l\) has integral \(l^{17}/[17\binom{16}{8}^2]\). Cauchy's estimate bounds the sixteenth derivative divided by \(16!\) by \(2(1/2)^{-16}\). Summing over a length at most 32 and adding the larger tail gives the bound
\[
 \frac{64\,2^{-16}}{17\binom{16}{8}^2}+2e^{-32}<4\cdot10^{-13}.
\]

Apply this rule first at \((m_j,s_j)\), clipping its approximations of \(M_j\) and \(H_j\) to \([-1,1]\) and \([0,1]\). The mean-preactivation error has \(L^2\) norm at most \((430+d\sqrt2\,300)\epsilon\). Clipping the resulting forward variance to \([0,1]\) leaves a variance error at most \(3\epsilon\), since \(\|P M_j\|_2,\|P\widetilde M_j\|_2\le1\). A change of variance by \(v\ge0\) in a scalar Gaussian convolution changes \(S\) by at most \(cv\). Indeed one can add an independent centered Gaussian of variance \(v\) to the smaller-variance input and expand \(f\) to first order there. The same quadrature rule evaluates the final convolution within \(\epsilon\). With every other prefix expectation exact, the total Euclidean endpoint discrepancy is therefore bounded by
\[
 11\sqrt3\,\{430+d\sqrt2\,300+3c+1\}\epsilon <4\cdot 10^{-9}.
\]
This gives an absolute integration allowance for the whole last hidden update, including the shared-matrix drift and forward variance. In particular the original test can instead be completed by enclosing **one vector expectation on the prefix**, with absolute error at most \(0.47799999\) about the original numerical center, for this fixed quadrature rule. This sufficient test has no small-pivot condition at the last update.

## Calculation on the archived prefixes

| Points per row law | Backward residual \(b\) | Largest forward residual \(a_j\) | Euclidean majorant from (1) | Distance of \(F^\star\) to the full design |
|---:|---:|---:|---:|---:|
| 32,768 | \(9.88\cdot10^{-5}\) | \(3.23\cdot10^{-6}\) | \(8.62\cdot10^{-8}\) | \(9.47\cdot10^{-9}\) |
| 65,536 | \(9.49\cdot10^{-5}\) | \(3.38\cdot10^{-6}\) | \(8.19\cdot10^{-8}\) | \(2.11\cdot10^{-9}\) |

The table rounds upward. Prefix reproduction, orthogonality and adjoint defects were below \(1.9\cdot10^{-14}\); both evaluations of the design integrals passed the \(0.01\) feasibility cutoff. The Gaussian integration by parts used in (1) concerns the population measure. Substitution of finite-design moments evaluates the majorant formula on those points. It does not enclose the population moments on its right. The corrected computation at the larger design still uses 69 forward and 66 backward earlier query directions. The deterministic error of the corrected prediction on that earlier prefix remains open.

The [program](endpoint-proof.py) produced these [results](../../data/generated/coarse-euler-response-geometry/endpoint-proof-a.json) and a [fresh repeat](../../data/generated/coarse-euler-response-geometry/endpoint-proof-b.json). From the checkout root use a fresh output file for each run.

~~~sh
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B \
    studies/coarse-euler-response-geometry/endpoint-proof.py /tmp/endpoint-proof.json
~~~

