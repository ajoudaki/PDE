# The first hidden update improves the population loss on the thirteen-step mesh

Take the three input columns of $X$ to be $(1,0)^\top,(0,1)^\top,(3/5,4/5)^\top$, and take $y=(3,4,-5)^\top$. The model at width $n$ is $F=V^\top w/n$, where $Q=\tanh(AX)$, $V=\tanh(WQ)$, and the initial entries of $A,W,w$ are independent standard normals, independent $N(0,1/n)$ variables, and zeros respectively. Both hidden layers and the readout follow simultaneous Euler descent on $L=\|F-y\|^2/3$ with mobilities $(n,1,n)$. Fix effective step $d=3/20$, physical step $h=3d/2$, and take width to infinity at two steps.

The two-step **trained** loss fraction $L_2/L_0$ lies in $[0.99214737,0.99223686]$. Holding the two hidden layers fixed and otherwise making the same two updates gives $[0.99297740,0.99297741]$. The first actual hidden update therefore saves at least $0.00074054$ of the initial loss relative to the paired frozen population calculation. The first step agrees in both systems because the initial readout vanishes. This proves a strict early benefit of hidden training on the same mesh that crosses one third at step thirteen in the finite-width experiments. The step-thirteen population loss is open.

## Gaussian integrals for the second update

Use row vectors for the hidden preactivations. For a standard two-dimensional normal row $a$ define $p=aX, q=\tanh p$ and $T=\mathbb E[q^\top q]$. For a centered Gaussian row $H$ of covariance $T$, put $v=\tanh H$, $G=\mathbb E[v^\top v]$, $r=y-dGy$, and write $f(x)=\tanh x$. The scalar readouts at the first two steps are $w_1=dvy$ and $w_2=dv(y+r)$. Put $b_i=w_1 r_i f'(H_i)$, $D=\mathbb E[b^\top b]$. The second-step conditioning formula and its convergence in probability as width tends to infinity at fixed step count are proved in [the population note](population.md). The enclosed $Gy$ there shows $r_i\ne0$ for every $i$ at the present step.

For $1\le i,j\le3$, let $M_{ij}=\mathbb E[\partial b_j/\partial H_i]$. Differentiating gives
\[
 M_{ij}=\mathbb E\left[r_jf'(H_j)
       \{d y_i f'(H_i)-2\mathbf1_{i=j}w_1 f(H_i)\}\right].
\]
Gaussian integration by parts gives $\mathbb E[H^\top b]=TM$. In fact, writing $H=zT^{1/2}$ for a standard Gaussian row $z$, integration of $z_k e^{-z_k^2/2}$ against a smooth function is integration of its derivative against $e^{-z_k^2/2}$. The functions and derivatives here are bounded at fixed real values of the other variables, so the boundary terms vanish. The same argument applies below to the backward Gaussian.

Let $K=X^\top X$ and define the column $(\ell_j)_i=K_{ij}f'(p_i)$. Given $a$, the updated first-layer activation on example $j$ has the distribution of $U_j=f(m_j+\sigma_j Z)$, where $Z$ is a scalar standard normal independent of $a$ and
\[
 m_j=p_j+dqM\ell_j,\qquad \sigma_j^2=d^2\ell_j^\top D\ell_j.
\]
Only one output example at a time is needed. Define the $j$th column $c_j=\mathbb E[q^\top(U_j-q_j)]$, and
\[
 t_j=T^{-1}c_j,\qquad
 v_j^*=\mathbb E[(U_j-q_j)^2]-c_j^\top t_j,\qquad
 k_j=d\big(T_{:j}+c_j+\mathbb E[\ell_j f'(m_j+\sigma_j Z)]\big).
\]
Here $v_j^*\ge0$ is the squared population regression residual for $U_j-q_j$ on $q$. In the conditioning formula, write the backward Gaussian as $\xi\sim N(0,D)$. Before reduction to the scalar $Z$, the argument is $m_j+d\xi\ell_j$. Integration by parts in $\xi$ gives $\mathbb E[\xi^\top U_j]=dD\,\mathbb E[\ell_j f'(m_j+\sigma_j Z)]$, eliminating the inverse backward covariance. Also $\mathbb E[q^\top U_j]=T_{:j}+c_j$. Substituting these two identities into the conditioning formula gives the prediction
\[
 F_{2,j}=\mathbb E\left[w_2 f\big(H_j+Ht_j+bk_j+\sqrt{v_j^*}\,Z'\big)\right],
\]
where $Z'$ is a standard normal independent of $H$. In the frozen calculation $F_2^{\rm fr}=dG(y+r)$.

## Deterministic enclosure

The source [trained_certificate.cpp](trained_certificate.cpp) uses only the enclosed $T,G$ entries in the population note as scientific numerical inputs. It integrates the $H$ moments, then the $a$ moments, then the final three $H$ expectations. Below are the error allowances, including the approximations in the two scalar Gaussian convolutions.

1. For each $j$, $0\le (\ell_j)_i\le K_{ij}$ on real arguments. The quadratic $l^\top D l$ is convex because $D$ is a Gram matrix. Expressing a point of this box as a convex combination of its eight vertices bounds the maximum by the largest vertex value. The program checks all vertices with the enclosed $D$, giving $\sigma_j<0.07$. For either $u=f$ or $u=f'$, the polynomial used for the conditional mean of $u(m+\sigma Z)$ is
   \[
       u(m)+\tfrac{\sigma^2}{2}u''(m)+\tfrac{\sigma^4}{8}u^{(4)}(m)+\tfrac{\sigma^6}{48}u^{(6)}(m).
   \]
   On the complex strip $|\operatorname{Im} z|\le0.75$, $|f(z)|\le1$ and $|f'(z)|\le2$, by the elementary formulas for hyperbolic tangent and cosine. Cauchy's estimate on disks about real arguments bounds the eighth derivative divided by $8!$ by $0.75^{-8}$ and $2(0.75^{-8})$, respectively. Taking the expectation of the order-seven Taylor expansion and using $\mathbb E[Z^8]=105$ gives errors below $6.1\cdot10^{-7}$ and $1.22\cdot10^{-6}$. Polynomial derivatives are generated from $P_0(t)=t, P_{n+1}(t)=(1-t^2)P_n'(t)$. The variance moment uses $\mathbb E[(U_j-q_j)^2\mid a]=1-\mathbb E[f'\mid a]-2q_j\mathbb E[f\mid a]+q_j^2$, with $f,f'$ evaluated at the random argument.
2. At the top, zero mean of $Z'$ and $\sup_{x\in\mathbb R}|f''(x)|=4/(3\sqrt3)<0.8$ bound the cost of replacing the final scalar convolution by $f(H_j+Ht_j+bk_j)$ by $0.4v_j^*\,\mathbb E|w_2|$ in $F_{2,j}$. Cauchy–Schwarz bounds $\mathbb E|w_2|\le d\sqrt{(y+r)^\top G(y+r)}<0.230$. No division by a small innovation variance is needed.

Each remaining Gaussian integral uses independent standard normal coordinates truncated at 8 in absolute value. The rule partitions each axis into equal panels, using eight-point Gauss–Legendre nodes with Gaussian density included in the weights. Here is an explicit common discretization bound. Suppose an observable is bounded by $B$ when one integration coordinate lies within complex distance $R$ of its real axis and all other coordinates remain real in the cube. The one-dimensional density in that coordinate has modulus at most $0.4e^{R^2/2}$. On a panel of length $l$ the Hermite interpolant at the eight nodes has error bounded by the squared monic node polynomial times the sixteenth derivative bound divided by $16!$. Integrating that square yields $l^{17}/[17\binom{16}{8}^2]$, as derived in the population note. Cauchy's estimate and summation over panels therefore bound the one-axis error by
\[
 \frac{16(0.4)e^{R^2/2}B}{17\binom{16}{8}^2}(l/R)^{16}.
\]
For an integral in $m$ dimensions, telescope one coordinate at a time. The other coordinates contribute at most their Gaussian mass of one or their positive quadrature mass, which is bounded by $1.001$ using the same one-axis bound on the constant observable with $R=1$ and $l\le1$. Multiply the displayed bound by $m(1.001)^{m-1}$. The real omitted mass is at most $2m e^{-32}/(8\sqrt{2\pi})$. Every real observable below is bounded throughout the omitted region by the same stated $B$.

| Integrands | Dimension | $R$ | $l$ | $B$ | Per-entry allowance including the tail |
|---|---:|---:|---:|---:|---:|
| $D,M$ | 3 | 1 | 1 | 325 | $5\cdot10^{-6}$ |
| Polynomial integrands for $c_j, d\mathbb E[\ell_j f'],\mathbb E[(U_j-q_j)^2]$ | 2 | $1/16$ | $1/16$ | 8 | $4\cdot10^{-8}$ |
| $\mathbb E[w_2 f(H_j+Ht_j+bk_j)]$ | 3 | $3/8$ | $1/2$ | 26 | $3\cdot10^{-5}$ |

For the first row, each coefficient in the Gaussian factorization of $H$ is at most $\sqrt{T_{11}}<0.63$ in magnitude. Thus one complex coordinate of radius one keeps every $H_i$ in the strip $|\operatorname{Im} H_i|<\pi/4$, so $|v_i|\le1, |f'(H_i)|\le2, |w_1|\le1.8$. Since $|r_i|<5$, this gives $B=325$ from the displayed integrands.

For the second and third rows the following elementary strip bounds are useful. If $|\operatorname{Im} z|\le s<\pi/4$, then
\[
 |\operatorname{Im} f(z)|\le\tan s,\qquad |f'(z)|\le\sec^2s,\qquad
 |\operatorname{Im} f'(z)|\le0.77\tan s\,\sec^2s.
\]
For the last inequality set $t=\tanh(\operatorname{Re} z)$ and $v=\tan(\operatorname{Im} z)$. The imaginary part has modulus $2|t|(1-t^2)|v|(1+v^2)/(1+t^2v^2)^2$, and $2|t|(1-t^2)\le4/(3\sqrt3)<0.77$.

On the second row take $s=1/16$, so every $p_i$ has imaginary part at most $s$. The program verifies $\sum_i|M_{ij}|<6$ and $D_{ii}<0.22$. The column sums of the nonnegative $K$ are at most 2.4. The strip bounds give
\[
 |\operatorname{Im}m_j|\le s+0.15(2.4)(6)(1+0.77)\tan s\,\sec^2s<0.31.
\]
The complex-polynomial extension of $\sigma_j^2$ has modulus at most $(0.15\cdot2.4\sqrt{0.22}\sec^2s)^2<0.03$, since $|D_{ik}|\le\sqrt{D_{ii}D_{kk}}$. On disks of radius 0.45 about these $m_j$, $|f|\le1$ and $|f'|\le2$. Cauchy's bounds in the conditional polynomial give modulus at most $1+x+3x^2+15x^3<1.28$ for $f$ and $2.56$ for $f'$, where $x=0.03/0.45^2$. The largest modulus among the three resulting observables is at most $1+2.56+2(1.28)+1<8$. Adding the conditional-mean approximation errors to the quadrature bounds gives the source allowances $1.1\cdot10^{-6}$ for $c_j$ and the $d\mathbb E[\ell_j f']$ term and $4\cdot10^{-6}$ for the squared difference.

For the last row take $s=0.63(3/8)$. The code verifies $\sum_i|(t_j)_i|<0.1$ and $\sum_i|r_i(k_j)_i|<1.4$. Since $|\operatorname{Im}H_i|\le s$, the imaginary part of $H_j+Ht_j+bk_j$ has magnitude at most
\[
 1.1s+(1.8)(1.4)(1+0.77)\tan s\,\sec^2s < 1.42.
\]
For $|\operatorname{Im} z|\le1.42$, the formula for $|\tanh z|^2$ gives $|\tanh z|\le\max(1,\tan1.42)<7$. Along with $|w_2|<3.6$, this gives $B=26$.

## Arithmetic and reproduction

All real operations in the cubature use enclosing center-radius pairs. The source assumes IEEE binary64 round-to-nearest, gradual underflow, correctly rounded basic arithmetic and square root, and compilation without reassociation or contraction. For each addition, multiplication, reciprocal and square root it uses the elementary real radius bound and adds $10^{-14}(|\text{center}|+\text{radius})+10^{-300}$. This exceeds the accumulated roundoff in these formulas, each of which uses fewer than ten binary operations, each with relative error at most $2^{-53}$ on normal outputs and absolute error at most $2^{-1074}$ on subnormal outputs. The reciprocal and square-root routines use positive separated denominators, with assertions. The tested reciprocal denominators have magnitudes above $0.02$. Output endpoints below are rounded out.

The only exponentials used by the executable are its own real polynomial approximations to $e^{-x}$ on $[0,40]$. On $[-5/8,0]$ the degree-sixteen Taylor remainder is less than $(5/8)^{17}/17!<2\cdot10^{-18}$. The nested evaluation $1+zv/k$ has local absolute roundoff below $5\cdot10^{-16}$ while $|v|\le1.001$, and the error from the previous stage is multiplied by at most $5/8$. The total before squaring is below $1.4\cdot10^{-15}$. Six successive squarings give absolute error below $2\cdot10^{-13}$, using $|a^2-b^2|=|a-b||a+b|$ and the exact intermediate values at most one. For $f(x)$ the program computes $(1-e^{-2|x|})/(1+e^{-2|x|})$ with sign restored, or returns the sign at $|x|\ge20$. The resulting error is below $2\cdot10^{-12}$. The derivative bound $|f'|\le1$ then propagates the input radius. The Gaussian normalizer and root/weight decimal constants are enclosed with spare digits. For example the latter can be verified exactly from the degree-eight Legendre polynomial by rational bisection and integration of the cardinal polynomials, using the rational construction in [population_check.py](population_check.py). Simultaneous reflection leaves every integrated observable invariant, permitting the positive half of the outer Gaussian coordinate.

From the checkout root run

```sh
g++ -std=c++17 -O3 -ffp-contract=off studies/coarse-euler-response-geometry/trained_certificate.cpp -o /tmp/coarse-trained-cert
/tmp/coarse-trained-cert
```

The completed run gave the coordinate enclosures $[0.01517054,0.01533485]$, $[0.01275209,0.01293414]$, and $[-0.01979435,-0.01958937]$. Squaring and summing the enclosed residuals and dividing by 50 gives the trained loss fraction above. Both the computation and the proof concern the deterministic population average obtained after width tends to infinity at a fixed two steps. They do not imply that later feature updates have the same sign.
