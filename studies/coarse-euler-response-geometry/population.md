# Two early population updates

## Numerical scope frozen before evaluation

The initial kernel uses the three fixed unit inputs and two nested Gaussian expectations. The exploratory calculation uses at most 100 Hermite nodes per independent dimension. The independent deterministic enclosure uses a tensor quadrature on a fixed truncated square, analytic derivative and tail bounds, and outward arithmetic. The quadrature budget is 1,024 intervals per dimension and a maximum of 60 seconds per kernel entry. The optional second-step calculation uses the same data and effective step d = 1.2. Limit it to at most eight scrambled Sobol estimates of at most 65,536 points each for each low-dimensional expectation. Only deterministic enclosures and proven limits support mathematical claims.

## One Euler step at infinite width

The three columns of $X$ are $e_1,e_2,(3/5,4/5)^\top$, and $y=(3,4,-5)^\top$. At width $n$, write $Q=\tanh(AX)$, $H=WQ$, $V=\tanh H$, and $F=V^\top w/n$. All activation functions act entrywise. Initially $A_{ij}\sim N(0,1)$, $W_{ij}\sim N(0,1/n)$ independently, and $w=0$. For physical step $h$, let $d=2h/3$. Simultaneous Euler descent on $L=\|F-y\|^2/3$ with mobilities $n,1,n$ in $A,W,w$ gives the exact first-step readout $w_1=dVy$. Both hidden layers stay at initialization for this update because their gradients contain $w$. Thus $F_1=dV^\top Vy/n$.

Let $a\sim N(0,I_2)$ be a row, $q=\tanh(aX)$, $T=\mathbb E[q^\top q]$. Let $H_0\sim N(0,T)$ be a row, $v=\tanh H_0$, $G=\mathbb E[v^\top v]$. As $n\to\infty$, the rows of $Q$ are independent with $Q^\top Q/n\to T$ by the law of large numbers. Conditional on $A$, the rows of $H$ are independent centered Gaussian with covariance $Q^\top Q/n$. Each empirical covariance entry of $V$ differs from its conditional mean by a term with variance at most $1/n$. The conditional mean tends to its population value by continuity of the covariance square root and bounded convergence of the Gaussian integral. Consequently $F_1\to dGy$ in probability at each fixed $d$.

The table gives deterministic enclosures for the population Gram entries. All three diagonal entries coincide. Entry $12$ vanishes by independence and oddness.

| Matrix | Common diagonal | Entry $13$ | Entry $23$ |
|---|---:|---:|---:|
| $T$ | [0.3942944903, 0.3942944905] | [0.2252221534, 0.2252221536] | [0.3063267363, 0.3063267365] |
| $G$ | [0.2364504104, 0.2364504106] | [0.1324533318, 0.1324533322] | [0.1815527094, 0.1815527098] |

Set $\alpha=y^\top Gy/50$, $\beta=\|Gy\|^2/50$, where $50=\|y\|^2$. The population first-step loss fraction is $1-2\alpha d+\beta d^2$, with $0.0117362433<\alpha<0.0117362440$ and $0.00014214676<\beta<0.00014214679$. For level $c$, the two boundaries are $d_\pm=(\alpha\pm\sqrt{\alpha^2-\beta(1-c)})/\beta$. The fraction is at most $c$ on their closed interval.

| $c$ | Certified lower boundary $d_-$ | Certified upper boundary $d_+$ |
|---|---:|---:|
| $0.64$ | [17.109967, 17.109981] | [148.018535, 148.018563] |
| $1/3$ | [36.446257, 36.446279] | [128.682240, 128.682270] |

For example, the population first-step fraction is in [0.58740895, 0.58740899] at $d=20$, [0.28853531, 0.28853540] at $d=40$, and [6.7514628, 6.7514646] at $d=300$. A one-step hit in these intervals can occur entirely through readout training. At $d=1.2$ the fraction is in [0.9720377059, 0.9720377075].

### Deterministic enclosure

For common variance $s>0$ and covariance $t\ge0$, take independent standard normals $U,Z$ and evaluate
$$
 \mathbb E\left[\tanh(\sqrt s\,U)\,
 \tanh\left(\frac{t}{\sqrt s}U+\sqrt{s-t^2/s}\,Z\right)\right].
$$
First use $s=1$ with $t=1,3/5,4/5$ to obtain $T$, then use the corresponding entries of $T$ to obtain $G$. Handle $t=s$ by identical arguments of the two activations. The program bounds each integral on $[-8,8]^2$, using 32 panels per axis and eight-point Gauss–Legendre integration on each panel. The omitted mass is at most $4e^{-32}/(8\sqrt{2\pi})<3\cdot10^{-15}$, by bounding each Gaussian tail integral by its first absolute moment divided by eight.

Here are the constants in the discretization bound. Holding one coordinate real and moving the other in a complex disk of radius $3/4$, each activation argument has imaginary part at most $3/4$, since both Gaussian standard deviations and their individual coefficients are at most one. On this strip $|\tanh z|\le1$, by the identity $|\tanh(x+iy)|^2=(\sinh^2 x+\sin^2 y)/(\sinh^2 x+\cos^2 y)$. The complex Gaussian density product has modulus at most $e^{(3/4)^2/2}/(2\pi)<0.22$. Cauchy's derivative estimate therefore gives $|\partial^{16} f|/16!\le0.22(4/3)^{16}$ for the integrand with both densities.

On a panel of length $l=1/2$ with eight Gauss nodes, the rule integrates all polynomials of degree at most 15. Indeed, splitting a polynomial by the degree-eight Legendre polynomial gives a remainder of degree at most seven and an orthogonal multiple of the Legendre polynomial. The weights integrate the remainder by Lagrange interpolation. The squared monic Legendre polynomial on this panel has integral $l^{17}/[17\binom{16}{8}^{2}]$, from its leading coefficient and squared norm, equivalently by integrating its explicit square. The Hermite interpolant matching the values and first derivatives at the eight nodes has degree at most 15. Its pointwise error is bounded by the squared monic polynomial times $\sup|\partial^{16}f|/16!$, by repeated Rolle's theorem. The tensor-product error follows by adding the errors from each coordinate and using positive weights that sum to their panel lengths. On the whole square the bound is
$$
 2\cdot16^2\cdot0.22\,(2/3)^{16}/[17\tbinom{16}{8}^{2}]
 <6.10\cdot10^{-11}.
$$
The program adds $6.2\cdot10^{-11}$ on each side for discretization and tail error together. It encloses the nodes by rational bisection of the explicit Legendre polynomial, computes the weights by integrating the cardinal polynomials, encloses $\pi$ by the alternating arctangent series, and uses outward decimal arithmetic, including exponential and square root. Input intervals from the first integral pass through every node calculation of the second. The complete intervals and the reproduced roots are in `data/generated/coarse-euler-response-geometry/population-check/certificate.json`.

## First update with trained hidden layers

The second overall step moves all three layers using the pre-step residual $r=y-F_1$. The following population formula holds for fixed $d\ne0$ with all components of $r=y-dGy$ nonzero, including $d=1.2$. Rows follow the orientation of network activations. Using the $H_0,v$ above, define the scalar readout $w_1=dvy$, the three-component backpropagated row $b=w_1r^\top\odot(1-v^2)$, and $D=\mathbb E[b^\top b]$, $S=\mathbb E[H_0^\top b]$. Here $\odot$ and squares of activation rows act componentwise.

Draw $a\sim N(0,I_2)$ and $\xi\sim N(0,D)$ independently, let $p=aX$, $q=\tanh p$, and set
$$
 u=qT^{-1}S+\xi,\qquad
 q_2=\tanh\bigl(p+d[(1-q^2)\odot u]X^\top X\bigr).
$$
The joint input-layer moments needed at the top layer are
$$
 C=\mathbb E[q^\top q_2],\quad E=\mathbb E[\xi^\top q_2],\quad
 \Omega=\mathbb E[q_2^\top q_2]-C^\top T^{-1}C .
$$
With a row $\zeta\sim N(0,\Omega)$ independent of $H_0$, the trained second-step population prediction, in the column convention, is
$$
 H_2=H_0T^{-1}C+b(D^{-1}E+dC)+\zeta,\qquad
 F_2=\mathbb E[(w_1+dvr)\,\tanh(H_2)^\top].
$$

The inverse of $T$ exists. A vanishing linear combination of the three functions $\tanh s,\tanh t,\tanh((3s+4t)/5)$ under a full-support normal vanishes identically by continuity. Its mixed derivative forces the third coefficient to vanish, and varying $s,t$ separately forces the other two to vanish. Thus $H_0$ has full support. Similarly, if a linear combination of components of $b$ vanishes, then on the nonempty open set where $w_1\ne0$ it gives a vanishing linear combination of $r_j\operatorname{sech}^2(H_{0j})$. Differentiating in each coordinate at points where that coordinate is nonzero forces each coefficient to vanish. Hence $D$ is positive definite for the stated residuals. The matrix $\Omega$ is the Gram matrix of the residual $q_2-qT^{-1}C$.

### Conditioning argument for the limit

Start at finite width with the above $Q,H,V$, $w_1=dVy$, $r_n=y-dV^\top Vy/n$. Write $B=(w_1r_n^\top)\odot(1-V^2)$, $U=W^\top B$, and $Q_2=\tanh(AX+d[(1-Q^2)\odot U]X^\top X)$. The top preactivation after the second step is exactly $WQ_2+dB Q^\top Q_2/n$. Set $T_n=Q^\top Q/n$, $D_n=B^\top B/n$, $S_n=H^\top B/n$. Conditional on $A$, $H$ has the law of independent standard Gaussian rows multiplied by $T_n^{1/2}$. Coupling in this way gives convergence of $S_n,D_n,r_n$ to $S,D,r$. Indeed, replacing $T_n^{1/2}$ by $T^{1/2}$ changes $H$ by a quantity tending to zero in Frobenius norm divided by $\sqrt n$. The activations and derivatives are bounded Lipschitz functions, all finite-width readouts and residuals in this step are bounded, and Cauchy–Schwarz controls the linear factor in $S_n$. The remaining empirical moments converge by the law of large numbers. All subsequent limits here are in probability. The inverses in the finite calculation consequently exist with probability tending to one.

Denote by $P_Q,P_B$ the orthogonal projections onto the columns of $Q,B$, and by $P^\perp=I-P$ their complements. Conditioning on $A,H$ fixes $WP_Q=HT_n^{-1}Q^\top/n$. Independent Gaussian coordinates on the perpendicular column space give
$$
 U=QT_n^{-1}S_n+P_Q^\perp Z_D,
$$
in conditional law, where the rows of $Z_D$ are fresh $N(0,D_n)$. To then condition on $U$, decompose the remaining Gaussian matrix on the left into the ranges of $P_B$ and $P_B^\perp$. The constraints fix the $P_B$ part, since $B^\top W P_Q^\perp=U^\top P_Q^\perp$. The remaining independent block has the conditional law $P_B^\perp W'P_Q^\perp$ for a fresh matrix $W'$ of independent $N(0,1/n)$ entries. Multiplying by $Q_2$ therefore yields
$$
 WQ_2=HT_n^{-1}C_n+BD_n^{-1}E_n+
 P_B^\perp W'P_Q^\perp Q_2,
 \quad C_n=Q^\top Q_2/n,\quad E_n=U^\top P_Q^\perp Q_2/n
$$
in conditional law.

The rank-three projections give a direct passage to the population formula. Given $A,H$, the expected squared Frobenius norm of $P_QZ_D$ is $\operatorname{rank}(P_Q)\operatorname{tr}(D_n)$, uniformly bounded. Dropping this term makes an $o_{\mathbb P}(1)$ error in Frobenius norm divided by $\sqrt n$. Couple the remaining noise by $Z_D=Z D_n^{1/2}$ with fresh independent standard Gaussian rows. Replacing $D_n,S_n,T_n$ by their limits gives the same vanishing error. Since the updated activation is Lipschitz in $U$, $Q_2$ is close in this norm to independent rows $q_2$ built from the rows of $A,Z$. Thus $C_n\to C$, $Q_2^\top Q_2/n\to\mathbb E[q_2^\top q_2]$, and $E_n=Z_D^\top P_Q^\perp Q_2/n\to E$, by Cauchy–Schwarz and the law of large numbers. Conditional on the constraints, the independent rows of $W'P_Q^\perp Q_2$ have covariance $Q_2^\top P_Q^\perp Q_2/n\to\Omega$. Dropping their $P_B$ projection likewise costs $o_{\mathbb P}(1)$ in normalized Frobenius norm. Coupling again through the covariance square root produces the independent Gaussian innovation $\zeta$. Substitution in the exact preactivation and readout update, followed by averaging bounded activations, yields convergence of the two-step prediction to the displayed $F_2$.

### Numerical endpoint at $d=1.2$

At effective step $d=1.2$, or physical step $h=1.8$, the eight independently scrambled estimates of the population formula give mean prediction $(0.19194,0.12898,-0.07076)^\top$ and mean $L_2/L_0=0.9433481$. Replicate loss estimates range from 0.9431191 to 0.9435138. Each replicate uses three independent scrambled Sobol designs with 65,536 points for the $H_0$, $(a,\xi)$, and final $H_0$ expectations. Each output coordinate integrates its independent scalar Gaussian innovation by 35-point Gauss–Hermite quadrature. The reported spread measures variation between scrambles and carries no rigorous integration error guarantee. Individual outputs are in `data/generated/coarse-euler-response-geometry/population-check/two-step.json`.

Reproduce from the checkout root with `OPENBLAS_NUM_THREADS=1 python studies/coarse-euler-response-geometry/population_check.py certificate`, then repeat with `two-step` in place of `certificate`.
