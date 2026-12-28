# Arbitrarily slow, ultimately successful fitting at fixed sample count

For \(0<c<1\), set \(a=\sqrt{(1-c^2)/3}\), \(b=\sqrt2\,a\). Let \(x_1,\ldots,x_4\) be the four sign variations of \((a,b,c)\) in which the signs multiply to \(+1\). All targets are \(s>0\). These unit inputs sum to zero, hence the target is orthogonal to every homogeneous linear prediction. The sign matrices form a transitive orthogonal group, so the [population Euler theorem](theorem.md) proves all-scale fitting for each \(c>0\). At \(c=0\) the inputs come in antipodal pairs carrying the same positive target. Equivalently, reversing one input and its target in each such pair produces two pairs of nearby inputs with opposite targets and pair separation \(2c\). For generic \(c\) the three pair angles from a given vertex differ.

**The initial signal vanishes quadratically.** For \(g\sim N(0,I_3)\), let \(H_i=\tanh(g^\top x_i)\) and let \(Z\) be centered Gaussian with covariance \(\mathbb E[HH^\top]\). For bars denoting averages over the four samples, \(\beta(c)=\mathbb E[(\overline{\tanh Z})^2]\). Pair indices \(i,j\) that differ in the signs of the first two coordinates. By oddness and the Lipschitz constant one,
\[
 \mathbb E[(H_i+H_j)^2]\le\mathbb E[(g^\top(x_i+x_j))^2]=4c^2 .
\]
The left side equals \(\mathbb E[(Z_i+Z_j)^2]\); the same odd Lipschitz bound applies to \(\tanh Z_i+\tanh Z_j\). The triangle inequality in \(L^2\) consequently gives \(\beta(c)\le c^2\).

For the other direction all \(Z_i\) have the same variance \(t=\mathbb E[\tanh^2(G)]>0\), where \(G\sim N(0,1)\). Set \(\kappa=\mathbb E[\tanh'(\sqrt t G)]>0\). Scalar Gaussian integration by parts gives \(\mathbb E[(\tanh Z_i)Z_j]=\kappa\mathbb E[Z_i Z_j]\). Projecting onto the span of the Gaussian coordinates therefore gives
\[
 \beta(c)\ge\kappa^2\,\mathbb E[\bar Z^2]=\kappa^2\,\mathbb E[\bar H^2].
\]
By Cauchy–Schwarz with the unit-variance test \(g_1g_2g_3\) and integration by parts in the three independent coordinates,
\[
 \mathbb E[\bar H^2]\ge\big(\mathbb E[\bar H g_1g_2g_3]\big)^2
       =a^2 b^2 c^2\big(\mathbb E[\tanh'''(G)]\big)^2.
\]
Every input has coordinate product \(abc\), and its Gaussian preactivation has variance one. A second-order Gaussian integration by parts gives \(\mathbb E[\tanh'''(G)]=\operatorname{Cov}(G^2,\operatorname{sech}^2G)<0\). The sign follows by taking two independent copies and multiplying the differences of the strictly increasing and strictly decreasing functions of \(|G|\). All derivatives used are bounded. Thus \(\beta(c)=\Theta(c^2)\) as \(c\downarrow0\). This establishes how the initial learning signal scales, without identifying the asymptotic fitting time with its reciprocal.

**No common finite half-loss time.** This conclusion applies even to the actual finite-width vector updates before taking the population limit. Let \(P_j=\|w_j\|_\infty,\ M_j=\|W_j\|_{\rm op},\ U_j=\|A_j\|_F/\sqrt n\), and \(\lambda_j=2h(s+P_j)\). Both tanhs and their derivatives have magnitude at most one. Differentiating the exact network for unhalved mean squared error bounds the absolute increments of these three norms, respectively, by \(\lambda_j,\lambda_j P_j,\lambda_j P_j M_j\). In detail, each middle increment is a mean of outer products of the gated readout with the lower feature, divided by width; each first-weight increment is a mean of outer products of the gated transpose field with a unit input. Each coordinate residual is at most \(s+P_j\). Hence for \(kh\le T\),
\[
 P_k\le P_*:=s(e^{2T}-1),\qquad
 \sum_{j<k}\lambda_j\le P_*,\qquad
 M_k\le M_0+P_*^2,\quad U_k\le U_0+P_*^2(M_0+P_*^2).
\]
The bound on the sum follows by substituting \(P_j\le s((1+2h)^j-1)\) in its definition. With probability tending to one \(M_0\le10\) and \(U_0\le3\) by the Gaussian operator bound and the law of large numbers. Therefore the input Lipschitz constant of the predictor through time \(T\) is at most \(D(s,T)=P_*(10+P_*^2)[3+P_*^2(10+P_*^2)]\). Indeed the readout operation contributes \(\|w_k\|_2/n\), the first map contributes at most \(\|A_k\|_F\), and the middle map contributes \(M_k\). Oddness and \(\|x_i+x_j\|=2c\) in the chosen pairs now give \(|\overline{F_k}|\le cD(s,T)\). To have loss at most \(s^2/2\), Jensen's inequality requires \(\overline{F_k}\ge s(1-1/\sqrt2)\). For every fixed \(T\), this fails for all sufficiently small \(c>0\), uniformly over \(h,k\) with \(kh\le T\) on the stated initialization event. Passage to each fixed population step preserves the conclusion with strict slack.

Thus some compatible four-input configurations provably need arbitrarily long physical time, even though each one eventually fits. This family separates delayed learning due to geometric near-incompatibility from a positive limiting loss. No claim is made that these bounds give the sharp time dependence on \(c\).
