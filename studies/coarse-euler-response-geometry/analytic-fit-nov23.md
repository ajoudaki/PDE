# The first one-percent loss decrease occurs at the third update

Take the three inputs as the columns of $X=[e_1,e_2,(3/5,4/5)^\top]$, labels
$y=(3,4,-5)^\top$, two trained tanh layers, canonical Gaussian initialization,
zero readout and simultaneous effective Euler step $d=3/20$. In the width-first
population limit, let $F_k$ be the prediction, $r_k=y-F_k$ the residual and
$L_k/L_0=\|r_k\|^2/50$ the loss fraction. Then
$$
 r_2^\top(F_3-F_2)>0.06144,\qquad L_3/L_0<0.98987 .
$$
The [initial Gram enclosure](population.md) gives $L_1/L_0>0.996$ and the
[trained two-step enclosure](trained-proof.md) gives
$0.99214737\le L_2/L_0\le0.99223686$. Thus node three is the first loss
decrease greater than one percent of $L_0$. The separate terminal target
$L_{24}/L_0<0.01$ remains open.

Write $f=\tanh$, $p_i=A_iX$, $Q_i=f(p_i)$, $H_i=W_iQ_i$, $V_i=f(H_i)$
and $F_i=V_i^*w_i$. A neuron inner product uses the normalized sum at finite
width and expectation in the width limit. The block norm $\|\cdot\|_F$ sums
squared column RMS norms. The middle-layer updates $B_iQ_i^*$ are operators
between the two normalized neuron spaces, with Hilbert–Schmidt norm denoted by
$\|\cdot\|_{\rm HS}$. Use $B_i=w_ir_i^\top\odot f'(H_i)$, $B=B_2$,
$Y=W_2^*B$ and $r=r_2$. The identities below hold at finite width and pass
through the fixed-time limit as in the [third-node certificate](step24-witness.md).
A plain $\Delta$ denotes the change from node two to three. A subscript 1
on a change denotes the change from node one to two. Since $w_0=0$, both
hidden layers at nodes zero and one coincide.

## Testing the hidden gradient against the previous update

Keep $w_2,r$ fixed and consider the scalar
$\Phi(A,W)=\mathbb E[w_2\tanh(W\tanh(AX))r]$.
Its two gradients at node two are
$$
 G_A=(Y\odot f'(p_2))X^\top,\qquad G_W=BQ_2^* .
$$
The actual increments are $\Delta A=dG_A$, $\Delta W=dG_W$.
The observed change of this same scalar over the *preceding* hidden update is
$$
 \phi=\Phi(A_2,W_2)-\Phi(A_1,W_1)=r^\top(F_2-V_0^*w_2)>0.0185071.
$$
Indeed $V_0^*w_2=dG(2y-F_1)$ for the enclosed initial Gram $G=V_0^*V_0$
and $F_1=dGy$. These quantities and the enclosed three coordinates of
$F_2$ give the claimed lower bound by interval multiplication.

Set $s=p_2-p_1$, $z=H_2-H_1$, $U=W_0^*B_1$, and $L=0.77>\sup|f''|$.
Write $M_z=(\sum_j r_j^2\mathbb E[w_2^2z_j^2])^{1/2}$. Then
$$
\begin{aligned}
 |\phi-\langle G_A,\Delta_1 A\rangle_F-\langle G_W,\Delta_1 W\rangle_{\rm HS}|
 \le{}&\tfrac L2 M_z\|z\|_F
  +d\|B_1Q_0^*\|_{\rm HS}\|B\|_F\|Q_2-Q_0\|_F\\
 &+\tfrac L2\{2\|U\odot s\|_F\|s\|_F+
                     \|Y-2U\|_F\|s^{\odot2}\|_F\}<0.003131 .
\end{aligned}
$$
For the first term expand $V_1$ backwards about $H_2$. Next use
$z=W_2(Q_2-Q_0)+(\Delta_1W)Q_0$. Replacing the last $Q_0$ by $Q_2$
produces the second term since $\Delta_1W=dB_1Q_0^*$. Finally expand $Q_0$
backwards about $p_2$, pair its remainder with $Y=2U+(Y-2U)$, and apply
Cauchy–Schwarz. The [third-node](step24-witness.md) and
[signed moment](signed-four.md) proofs give
$$
\begin{gathered}
 \|B_1\|_F<0.638104,\quad \|B-2B_1\|_F<0.032134,\quad
 \|Q_0\|_{\rm op}<0.881,\quad \|Q_2-Q_0\|_F<0.030194,\\
 \|s^{\odot2}\|_F<0.003176,\quad L\|U\odot s\|_F<0.029240,\quad
 \|z\|_F<0.039244,\quad \|z^{\odot2}\|_F<0.001897 .
\end{gathered}
$$
From $W_2=W_0+dB_1Q_0^*$ and $\|W_0\|_{\rm op}\le2$ in the width limit,
$\|Y-2U\|_F\le2\|B-2B_1\|_F+d\|Q_0\|_{\rm op}\|B_1\|_F\|B\|_F$.
Also $\|s\|_F\le\sqrt2\|\Delta_1 A\|_F$ since $\|X\|_{\rm op}^2=2$.
The earlier signed proof bounds
$(\sum_j r_{1,j}^2\mathbb E[w_1^2z_j^2])^{1/2}<0.026158$.
Since $|r_j|<|r_{1,j}|$ and $\|w_2-2w_1\|_\infty\le d\|F_1\|_1<0.004$,
we have $M_z\le2(0.026158)+0.004(5)(0.039244)$.
The integration below gives
$\|\Delta_1 A\|_F<0.034842$, $\|B_1Q_0^*\|_{\rm HS}<0.113573$.
Cauchy–Schwarz in the product of the two parameter spaces now gives
$$
 d(\|G_A\|_F^2+\|G_W\|_{\rm HS}^2)
 \ \ge\ d\frac{(\phi-0.003131)^2}
 {\|\Delta_1 A\|_F^2+d^2\|B_1Q_0^*\|_{\rm HS}^2}>0.02357 .
$$

## How much hidden progress survives the finite Euler update

Let $R(x,t)=f(x+t)-f(x)-f'(x)t$. Since $0\le f'\le1$, the remainder is
one-Lipschitz in $t$ and $|R(x,t)|\le L t^2/2$.
Expansion of $H_3-H_2=W_2\Delta Q+d B Q_2^*Q_3$ gives
$$
 \langle B,\Delta H\rangle_F
 =d(\|G_A\|_F^2+\|G_W\|_{\rm HS}^2)
 +\langle Y,R(p_2,\Delta p)\rangle_F
 +d\langle G_W,B(\Delta Q)^*\rangle_{\rm HS}.
$$
The signed proof gives $\|\Delta p-2s\|_F<0.032754$, hence
$\|R(p_2,\Delta p)\|_F\le 2L\|s^{\odot2}\|_F+0.032754$.
It also gives $\|\Delta Q\|_F\le2(0.030194)+0.032754+3L(0.003176)$.

For the first remainder, clip $Y$ at a threshold $t$ componentwise.
Use the fixed upper bounds $b_1=0.638104$ and $b=2b_1+0.032134$.
The term $dQ_0B_1^*B$ in $Y$ has each component bounded pointwise by
$d\sqrt3b_1b$. Set $t=3.5+d(1.733)b_1b$ and $\rho=Ldt<1$.
The RMS block norm of the excess $(|Y|-t)_+$ is bounded by
$$
 E=2(0.032134)+2(0.067935)(1.55/1.75)^2 .
$$
Indeed $Y=2U+W_0^*(B-2B_1)+dQ_0B_1^*B$. The signed proof's sixth moment
bound for the excess of $|U|$ at threshold 1.55 scales as the inverse
square of the threshold. Using $\Delta p=dG_AX$ charges at most
$d\rho\|G_A\|_F^2+E\|R(p_2,\Delta p)\|_F$ for the first remainder.
For the second use $ab\le\rho a^2+b^2/(4\rho)$ with $a=\|G_W\|_{\rm HS}$
and $b$ there equal to $\|B(\Delta Q)^*\|_{\rm HS}$. Together the two
charges leave
$$
 \langle B,\Delta H\rangle_F \ge
 d(1-\rho)(\|G_A\|_F^2+\|G_W\|_{\rm HS}^2)
 -E\|R(p_2,\Delta p)\|_F-\frac{d b^2\|\Delta Q\|_F^2}{4\rho}
 >0.005514 .
$$

Put $e=\Delta H-2z$, with $\|e\|_F<0.095592$ from the signed proof.
The scalar expansion first by $2z$ and then by $e$ gives
$|R(h,2z+e)|\le2Lz^2+2L|ze|+\min(Le^2/2,|e|)$.
The integration below bounds $\|(|w_1|-0.38)_+\|_2<0.002338$.
Thus $\|(|w_2|-0.764)_+\|_2<2(0.002338)$, using
$\|w_2-2w_1\|_\infty<0.004$. Applying the quadratic remainder bound
below this threshold and the linear bound on the excess, one gets
$$
 |\mathbb E[w_2(\Delta V)r]-\langle B,\Delta H\rangle_F|
 \le 2LM_z(\|z\|_F+\|e\|_F)
 +\tfrac L2(5)(0.764)\|e\|_F^2
 +7.072(2)(0.002338)\|e\|_F <0.027627.
$$

## Combining both hidden layers with the actual readout

The exact prediction update splits as
$$
 r^\top\Delta F
 =d\|V_2r\|_2^2+\tfrac32\mathbb E[w_2(\Delta V)r]
   +\mathbb E[(w_3-\tfrac32w_2)(\Delta V)r].
$$
The first term exceeds $0.1067460$, since $F_2^\top r>0.19369$,
$F_2^\top r=\langle w_2,V_2r\rangle$ and $\|w_2\|_2<0.229603$,
using the unrounded intervals. For the last term write
$a=(V_2-V_0)r$, $c=dV_0(F_1/2-F_2)$ and $u=(V_3-3V_2+2V_0)r$.
Then $w_3-3w_2/2=da+c$ and $(\Delta V)r=2a+u$. Completing the square
in $2\|a\|_2^2+\langle a,u\rangle$ gives the lower bound
$$
 \mathbb E[(w_3-\tfrac32w_2)(\Delta V)r]
 \ge -d\|u\|_2^2/8-\|c\|_2\|r\|(2\|z\|_F+\|e\|_F)>-0.012136 .
$$
Here $\|u\|_2\le\|r\|(\|e\|_F+3L\|z^{\odot2}\|_F)$ by the signed
third-node proof. The initial Gram gives $\|V_0\|_{\rm op}<0.68$,
and the two prediction enclosures give $\|F_2-F_1/2\|<0.022$.

The resulting lower bound on $r^\top\Delta F$ exceeds $0.06144$.
The two certified prediction profile centers differ by
$(0.0103,0.011,-0.018)^\top$, with second-node radius $0.000218$ and
third-node radius at most $0.04127+3d(0.000038+0.000218)$. Therefore
$\|\Delta F\|<0.066$. Substitution in
$L_3/L_0=L_2/L_0-(2r^\top\Delta F-\|\Delta F\|^2)/50$ gives the
stated upper bound. The higher-step hidden remainders that would control
loss near one percent are still unenclosed.

## Integrals and reproduction

The [enclosure program](analytic-fit-nov23.cpp) uses the quadrature, elementary
ball arithmetic and IEEE binary64 assumptions of the [trained proof](trained-proof.md).
Write $C=\mathbb E[B_1^\top B_1]$, $T=\mathbb E[Q_0^\top Q_0]$ and
$M_{ij}=\mathbb E[\partial (B_1)_j/\partial H_{0,i}]$. The existing
three-dimensional integration encloses $C,M$ with its original $5\,10^{-6}$
entry allowances. Then $\|B_1Q_0^*\|_{\rm HS}^2=\operatorname{tr}(CT)$.
Conditional on the initial lower row, $U$ has mean $\mu=Q_0 M$ and
covariance $C$. For $c_i=f'(p_{0,i})$, the squared norm of
$\Delta_1A=d(U\odot f'(p_0))X^\top$ integrates
$d^2\sum_{ij}(X^\top X)_{ij}c_ic_j(\mu_i\mu_j+C_{ij})$.
This even integrand has modulus below $10^5$ on the one-coordinate
complex strip of radius $1/4$ and on the real tails, using the bounds
$|c_i|<1.066$, $|\mu_i|<6$, $|C_{ij}|<0.22$ of the signed proof.
Its two-dimensional rule with panel length $1/16$ and allowance $10^{-9}$
therefore applies directly.

For the initial readout tail, write $s_0=\sqrt{T_{11}}$,
$a=T_{13}/s_0$, $b=T_{23}/s_0$, $c=\sqrt{T_{11}-a^2-b^2}$.
For independent standard normal coordinates $(x,y',z')$, the readout is
$d[3f(s_0x)+4f(s_0y')-5f(ax+by'+cz')]$. The sum of the three coordinate
derivative bounds is at most
$d[\max(3s_0,5a)+\max(4s_0,5b)+5c]<0.8$ since all coefficients are
positive and $0\le f'\le1$. On each cube of side $1/16$, add $0.025$
to the absolute midpoint value before thresholding. Bound the mass by
the product of each coordinate interval's length and its largest normal
density. Sum the squared threshold excess times these masses on
$[-8,8]^3$, using simultaneous reflection. Outside this cube the squared
excess is at most $1.8^2$, so the tail contributes at most
$1.8^2(6e^{-32})/(8\sqrt{2\pi})<2\,10^{-14}$. The upper sum gives
an RMS bound of $0.002337349$. Its printed interval encloses the
upper sum, not the true RMS.

The [rational checker](analytic-fit-nov23.py) propagates all displayed
inequalities from the outward rounded inputs. The [run output](../../data/generated/coarse-euler-response-geometry/analytic-fit-nov23.log)
records a final upper bound of $0.98986625$. From the repository root run

~~~sh
study=studies/coarse-euler-response-geometry
g++ -std=c++17 -O3 -ffp-contract=off "$study/analytic-fit-nov23.cpp" -o /tmp/pde-analytic-fit-nov23
/tmp/pde-analytic-fit-nov23
python3 -B "$study/analytic-fit-nov23.py"
~~~

## Can a different fixed step size reach one percent in one or two updates?

Let $z=Gy$ for the initial top Gram $G$ and put
$\alpha=y^\top z/50$, $\beta=z^\top z/50$. Since $F_1=dz$, the exact
one-step loss minimum over all positive effective step sizes is
$$
 \min_{d>0}L_1/L_0=1-\alpha^2/\beta\in(0.03100561,0.03100582),
 \qquad d_{\min}=\alpha/\beta\in(82.56425,82.56428).
$$
Completing the square proves the minimum. The numerical bounds follow from
the [outward Gram enclosures](population.md). Thus no one-step witness can
reach one percent remaining loss for these inputs and unit-scale labels.

Two simultaneous updates also cannot reach the level for $0<d\le2.85$.
The hidden weights are unchanged at the first update, so the actual scalar
readout at the second is $w_2=d V_0(2y-dz)$, regardless of the second hidden
update. It follows that
$$
 \|w_2\|_2^2=200\alpha d^2-200\beta d^3+(z^\top Gz)d^4 .
$$
This polynomial increases through $d=2.85$, since $z^\top Gz\ge0$ and
$8\alpha-12(2.85)\beta>0$. Evaluating its upper bound at $2.85$ gives
$\|w_2\|_2<4.292$ throughout the interval. Each coordinate of $F_2$ is
bounded in magnitude by this norm. Consequently the squared residual on
the third label $-5$ alone exceeds $(5-4.292)^2>1/2$. The
[exact-arithmetic check](analytic-fit-nov23.twostep.py) uses the outward
$z$ and $G$ intervals including the signs of their cross terms.

A separate diagnostic evaluated the [trained two-step Gaussian formula](population.md).
An 8,192-point design was used in a bounded scalar search between $c$ and
$4c$, where $c=(5-1/\sqrt2)/(2\|V_0y\|_2)\approx2.802$ is the scale
at which an initial-direction readout of magnitude $2d\|V_0y\|_2$ could
first reach the third target coordinate within tolerance. Two held-out
65,536-point designs gave loss fractions 1.0557 and 1.0597 at the selected
step $d=2.81148$. At the one-step minimizing scale $d\approx82.5643$ they
gave 127.62 and 126.93, and at twice that scale they gave 21.98 and
21.90. These targeted evaluations supply no successful two-step candidate.
They do not give a uniform enclosure for $d>2.85$. The original
small-variance two-step proof at $d=0.15$ does not supply error control at
these large steps. The [check and diagnostic](analytic-fit-nov23.twostep.py)
and [output](../../data/generated/coarse-euler-response-geometry/analytic-fit-nov23.twostep.log)
record the step choices and quadratures. Run with
`OPENBLAS_NUM_THREADS=1 python3 -B studies/coarse-euler-response-geometry/analytic-fit-nov23.twostep.py`.
