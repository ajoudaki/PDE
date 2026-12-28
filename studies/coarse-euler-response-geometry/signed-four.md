# Signed readout correlations at the fourth population node

## Design before the calculation

Use the initial Gaussian network, the simultaneous updates at effective step
$d=3/20$, and the rational prediction profile in the step-24 witness.
At node four compare the trial readout with a function of the initial top
Gaussian, built from the signed conditional mean of the second-node
preactivation increment. Compute its signed prediction and squared norm,
and bound the remaining fields through the certified moments at nodes two
and three. Compare the resulting fourth-node Euclidean defect majorant with
both the old sufficient bound 0.131 and its contribution after multiplying
by the readout transfer to the endpoint. A larger majorant only limits this
particular estimate. Use deterministic ball quadrature on the original
three-dimensional domain and the same source integration as the two-step
certificate. Repeat the run once. Stop after checking the bounds and any
arithmetic or discretization corrections on these same integrals.

## Population result

For the original simultaneous updates, the third-node profile defect has norm
below **0.04127**. At the fourth node the actual scalar readout satisfies
**$\|w_4\|_2<0.6312$**. There is also an explicit coupled trial readout
$A_4$ with $\|w_4-A_4\|_2<0.1192$. Its construction uses population
moments through node two. These estimates leave the trained feature
at node four undetermined.

Use $p_i=A_iX$, $Q_i=\tanh(p_i)$, $H_i=W_iQ_i$, $V_i=\tanh(H_i)$,
$F_i=V_i^*w_i$, $r_i=y-F_i$, and $B_i=w_i r_i^\top\odot f'(H_i)$,
where $f=\tanh$, $y=(3,4,-5)^\top$, and $X$ has columns
$e_1,e_2,(3/5,4/5)^\top$. The neuron inner product at width $n$ is
normalized by $n$ and becomes expectation in the fixed-step limit.
An adjoint of a column block uses this inner product. A block subscript
$F$ denotes the square root of the sum of column mean squares and
$\|\cdot\|_2$ is scalar RMS on neuron rows or Euclidean norm on data vectors.
Let $f_i$ denote the fixed rounded trial outputs in the
[step-24 witness](step24-witness.md), with $f_0=0$.
Write $\bar r_i=y-f_i$, $a_k=d\sum_{i<k}V_i\bar r_i$ and
$D_k=V_k^*a_k-f_k$. At initialization $w_0=0$, $V_1=V_0$ and $Q_1=Q_0$.

### A joint Gaussian approximation with an explicit coupling error

Write $p=p_0$, $q=Q_0$, $H=H_0$, $v=V_0$ and $B=B_1$ for population
rows. Put $K=X^\top X$, $T=\mathbb E[q^\top q]$, $C=\mathbb E[B^\top B]$
and $M_{ij}=\mathbb E[\partial B_j/\partial H_i]$.
The initial transpose response is $U=qM+\xi$, where $\xi$ has Gaussian
law $N(0,C)$ independent of $p=aX$, $a\sim N(0,I_2)$. The first actual
changes of the hidden layers are
\[
 s=p_2-p=d(f'(p)\odot U)K,\qquad \delta q=f(p+s)-q,\qquad z=H_2-H.
\]
Define $t=T^{-1}\mathbb E[q^\top\delta q]$. Conditional on
$H\sim N(0,T)$ the row $z$ is $m+\zeta$. Its conditional mean is
$m_j=Ht_{:j}+Bk_j$, with
\[
 (\ell_j)_i=f'(p_i)K_{ij},\qquad
 k_j=d\{\mathbb E[q^\top Q_{2,j}]+\mathbb E[\ell_j f'(p_j+s_j)]\}.
\]
Its centered Gaussian part is independent of $H$ and has covariance
equal to the Gram matrix of the three columns of $\delta q-qt$.
This is the joint conditioning identity in the
[two-step derivation](population.md).

Use a centered Gaussian linear map on the span of the six scalar source
columns in $\delta q-qt$ and $\phi=f'(p)\odot s-qt$. Construct it by
sending any orthonormal basis to independent standard Gaussian variables,
also independent of $H$. On the first three columns its image has the
required law of $\zeta$. On the latter three call its image $\zeta^*$.
One may extend the actual future trajectory by drawing this joint Gaussian conditionally on its already present first image. This preserves its joint law with every later update. The construction preserves all squared norms, so with $z^*=m+\zeta^*$,
\[
 \|z-z^*\|_F\le \tfrac L2\|s^{\odot2}\|_F,\qquad L=0.77>\sup|f''|.
\]
Indeed the difference of the source rows is exactly the first-order
Taylor remainder for $f(p+s)$. Set $\Lambda=f'(H)\odot z^*$. Another
Taylor expansion gives
\[
 \|V_2-v-\Lambda\|_F\le
 \epsilon=\tfrac L2(\|s^{\odot2}\|_F+\|z^{\odot2}\|_F)<0.001954.
\]
The covariance $\Gamma=\mathbb E[\phi^\top\phi]$ is a signed
three-by-three matrix. Conditional on $a$, $s$ is affine Gaussian, so
its entries use only two-dimensional integration. Conditional on $H$,
$\Lambda$ has mean $f'(H)\odot m$ and covariance with entries
$f'(H_i)f'(H_j)\Gamma_{ij}$. In particular products involving
different examples retain all three off-diagonal correlations.

### The third hidden update

Write $E=B_2-2B$ and $S_3=p_3-p-3s$. The Taylor expansion of $f'$ at
$H$ gives, with $\|f'''\|_\infty\le2$,
\[
 \|E\|_F\le
 \| (w_2r_2^\top-2w_1 r_1^\top)\odot f'(H)
       +w_2 r_2^\top\odot f''(H)\odot z\|_F
 +\|w_2 r_2^\top\odot z^{\odot2}\|_F <0.03214.
\]
Here $w_1=dvy$ and $w_2=dv(y+r_1)$. The exact conditional first,
second and fourth moments of each $z_j$ follow from its mean $m_j$ and
variance $\nu_j=\|\delta q_j-qt_{:j}\|_2^2$.
At the input layer use the corresponding bound
\[
 \|[(f'(p+s)-f'(p))\odot U]K\|_F
 \le \|[f''(p)\odot s\odot U]K\|_F
       +2\|s^{\odot2}\odot U\|_F <0.03560.
\]
The first term takes the square after multiplication by $K$. Conditional
on $a$, the joint vector $(s,U)$ is Gaussian. The product
$\mathbb E[s_iU_i s_jU_j\mid a]$ uses the three Gaussian pairings after
centering, and the second norm uses $\mathbb E[s_j^4U_j^2\mid a]$.
In the latter formula, if $\mu,\sigma^2$ are the conditional mean and
variance of $s_j$, $n$ is the mean of $U_j$, and $c$ is their covariance,
the moment is
\[
 (n^2+C_{jj})\mathbb E[s_j^4\mid a]+8nc\mathbb E[s_j^3\mid a]
                     +12c^2(\mu^2+\sigma^2).
\]
This follows by two Gaussian integrations by parts.

Let $P_3,Q_3^{\rm err},H_3^{\rm err}$ bound the RMS norms of
$S_3,\ Q_3-q-3\delta q,\ H_3-H-3z$. The source update and rank terms
in the [third-node certificate](step24-witness.md) give
\[
 \begin{aligned}
 P_3&=2d(0.03560)+4d\|E\|_F+2d^2J+2d^2\|q\|_{\rm op}\|B\|_F\|E\|_F,\\
 Q_3^{\rm err}&=P_3+3L\|s^{\odot2}\|_F.
 \end{aligned}
\]
Here $J<0.044077$ is that certificate's bound on
$\|[f'(p_2)\odot(qC)]K\|_F$. In the target update replace the product
of the marginal norms enclosing $\|Bq^*\|_{\rm op}$ by
$\sqrt{\operatorname{tr}(CT)}$. This is the Hilbert–Schmidt norm of
the operator $Bq^*$ between the neuron spaces. Directly expanding
$W_3Q_3-H-3z$ gives
\[
 H_3^{\rm err} =
 2Q_3^{\rm err}+3d\sqrt{\operatorname{tr}(CT)}
             (Q_3^{\rm err}+2\|\delta q\|_F)
 +d\{\|E\|_F(\|q\|_{\rm op}+\|\delta q\|_F)
      +2\|B\|_F\|\delta q\|_F\}
          (\|q\|_{\rm op}+3\|\delta q\|_F+Q_3^{\rm err}).
\]
The code keeps the unrounded terms in these expressions and obtains
$P_3<0.032754$ and $H_3^{\rm err}<0.095592$.

### Signed readout bounds

Define the two scalar trial readouts
\[
 A_3=d\{v(3y-f_1-f_2)+\Lambda\bar r_2\},\qquad
 A_4=d\{v(4y-f_1-f_2-f_3)+\Lambda(\bar r_2+3\bar r_3)\}.
\]
All products and norms in $A_i$ keep the signed covariances in $\Gamma$.
Lipschitz continuity of $f$ and Taylor expansion at $H$ show that
$\|V_3-v-3\Lambda\|_F$ is at most
$H_3^{\rm err}+(9L/2)\|z^{\odot2}\|_F+(3L/2)\|s^{\odot2}\|_F$.
Since $\|a_3-A_3\|_2\le d\|\bar r_2\|\epsilon$, expanding around
$(v+3\Lambda)^*A_3$ proves
\[
 \|D_3\|\le \|(v+3\Lambda)^*A_3-f_3\|
    +\|V_3-v-3\Lambda\|_F\|A_3\|_2
    +\|V_3\|_{\rm op}d\|\bar r_2\|\epsilon <0.04127.
\]
At node four the same expansion and
$\|V_3-3V_2+2v\|_F\le H_3^{\rm err}+3L\|z^{\odot2}\|_F$ imply
\[
 \|a_4-A_4\|_2\le d\{\|\bar r_2+3\bar r_3\|\epsilon+
        \|\bar r_3\|(H_3^{\rm err}+3L\|z^{\odot2}\|_F)\}<0.113508 .
\]
The Gaussian integral gives $\|A_4\|_2<0.511985$.
The previous bounds $\|F_1-f_1\|<0.000038$ and
$\|F_2-f_2\|<0.000218$ imply
$\|F_3-f_3\|\le\|D_3\|+3d(0.000038+0.000218)$.
Finally
\[
 \|w_4-A_4\|_2 \le \|a_4-A_4\|_2+
 d\sum_{i=1}^3\|V_i\|_{\rm op}\|F_i-f_i\| <0.1192.
\]
In the sum, bound $\|V_2\|_{\rm op}$ by $\|v\|_{\rm op}+\|z\|_F$ and
$\|V_3\|_{\rm op}$ by $\|v\|_{\rm op}+3\|z\|_F+H_3^{\rm err}$.
Keeping the enclosures throughout gives $\|w_4\|_2<0.6312$.

Using $\|a_4-2w_2\|_2\le\|A_4-2w_2\|_2+\|a_4-A_4\|_2$ gives an
upper bound of **0.179732**, improving the earlier 0.33272.
Evaluating the three-vector $v^*(A_4-2w_2)$ before taking the norm
also gives **$\|v^*(a_4-2w_2)\|<0.087077$**. The signed projection at
the extrapolated fourth feature satisfies
$\|(v+6\Lambda)^*A_4-f_4\|<0.008205$. Its difference from the actual
fourth feature produces the principal remaining error.

### The fourth feature and its effect on the endpoint argument

The same extrapolation expanded to the next backward update is too
coarse. Here are the bounds implemented so the location of the loss is
explicit. Use a weight threshold $t_w=0.26$ and a transpose threshold
$t_u=1.55$. For a real random variable $Z$ set
$T(Z,t)=4\sqrt{\mathbb E Z^6}/(27t^2)$. Pointwise maximization gives
$\|(|Z|-t)_+\|_2\le T(Z,t)$. In a product with a difference of
two real $f'$ values one may therefore use $t$ times the Lipschitz
bound and $T(Z,t)$ times the uniform difference bound one.

For brevity let $e_i=\|B_i-iB\|_F$, $q=\|Q_0\|_{\rm op}$ in the
following scalar estimates only, $b=\|B\|_F$, and $\delta=\|\delta q\|_F$.
Set $q_i^{\rm op}=q+\binom i2\delta+Q_i^{\rm err}$ for $i=3,4$ and
$q_2^{\rm op}=q+\delta$. From $w_3=w_2+dV_2r_2$, the trial
$d\{\Lambda r_2-v(F_1+F_2)\}$ approximates $w_3-3w_1$ within
$d\|r_2\|\epsilon$. Its enclosing RMS bound is $0.018454$ including
this remainder. Splitting $B_3-3B$ by the readout, residual and
derivative changes gives
\[
 e_3\le\|r_3\|\|w_3-3w_1\|_2+3\|w_1\|_2\|r_3-r_1\|
 +3\left\{3L\|w_1z\odot r_1^\top\|_F
       +5t_w L H_3^{\rm err}+\|r_1\|T(w_1,t_w)\right\}.
\]
The bound is $0.89999$; its uncertainty feeds directly into the next
transpose update. The factor five bounds $\max_j|r_{1,j}|$.
The other product in that update satisfies
\[
 g_3:=\|[f'(p_3)-f'(p)]\odot U\|_F
 \le 3L\|s\odot U\|_F+t_uLP_3+
       \left(\sum_j T(U_j,t_u)^2\right)^{1/2}.
\]
In the trained matrix term use
$j_3=J+2L\max_j\sum_i|C_{ij}|(3\|s\|_F+P_3)$, which bounds
$\|[f'(p_3)\odot(Q_0 C)]K\|_F$ by comparison with $p$. In that
comparison $J$ also bounds the initial signed term by its original
definition. Expanding $W_3^* B_3=W_0^*B_3+
d(Q_0B^*B_3+Q_2B_2^*B_3)$ around $3U+9dQ_0C$ gives
\[
 \begin{aligned}
 P_4={}&P_3+2d(3g_3+2e_3)+9d^2j_3\\
       &+2d^2\{qbe_3+q_2^{\rm op}e_2(3b+e_3)
                    +2q_2^{\rm op}be_3+6\delta b^2\},\\
 Q_4^{\rm err}={}&P_4+15L\|s^{\odot2}\|_F,\\
 H_4^{\rm err}={}&2Q_4^{\rm err}
   +6d\sqrt{\operatorname{tr}(CT)}(Q_4^{\rm err}+5\delta)\\
   &+d\{e_2q_2^{\rm op}+2b\delta+e_3q_3^{\rm op}
                    +3b(3\delta+Q_3^{\rm err})\}q_4^{\rm op}.
 \end{aligned}
\]
The last line expands $W_4Q_4-H-6z$, separating all $6dBQ_0^*$ rank
terms. In the displayed continuation the program keeps the previously
valid $e_2<0.045652$. Thus
$\|V_4-v-6\Lambda\|_F\le H_4^{\rm err}+18L\|z^{\odot2}\|_F+
3L\|s^{\odot2}\|_F<2.298$. Pairing this error with $A_4$ yields a
fourth-defect majorant of 1.381. This is a limitation of the enclosure.

One can impose $|V_{4,j}|\le1$ directly. For $x\ge0$ the polynomial
\[
 P(x)=59/343+(2211/1372)x-(425/343)x^2+(625/1372)x^3
\]
majorizes $\sqrt{x}$. It is the cubic interpolating the value and
derivative of $\sqrt{x}$ at $x=4/25,1$. The fourth derivative of the
square root is negative for $x>0$, so the Hermite remainder has
nonpositive sign. Continuity handles zero. Consequently
\[
 |(D_4)_j|\le \mathbb E P(A_4^2)+\|a_4-A_4\|_2+|f_{4,j}|.
\]
The signed conditional Gaussian moments through degree six give
**$\|D_4\|<1.111$**. An isolated defect at step four enters the readout
difference with gain at most $d\|V_4\|_{\rm op}$, all subsequent
factors $I-dV_iV_i^*$ have norm at most one, and the final readout
has gain at most $\sqrt3$. This estimate therefore assigns up to
$3d(1.111)$ to that defect alone. The original radius is $0.478$.
These bounds permit no conclusion about whether the actual fourth
defect, or the actual terminal loss, is large.

### Numerical enclosure and reproduction

The [program](signed-four.cpp) uses the center-radius arithmetic, Gaussian
factorization, analytically bounded polynomial scalar convolution and
Gauss–Legendre rules of the [trained proof](trained-proof.md). It assumes
IEEE binary64 round-to-nearest with gradual underflow, correctly rounded
basic arithmetic and square roots, and compilation without contraction or
reassociation. Each ball operation inflates its result as specified in
that proof. The inherited enclosures for $T,G,C,M,t,k_j,\nu_j$ and the
third-node norm inputs include their respective quadrature, Taylor and
tail errors. The code asserts $\nu_j<0.01$ and $|\Gamma_{ij}|<0.01$.
All new integrands are even under simultaneous coordinate reflection.

For the new source integrands, use two Gaussian dimensions, complex
one-coordinate radius $1/4$ and panel length $1/16$. For any column,
conditional mean and standard covariance bounds on that strip are
$|\mathbb E U_j|<6$, $|\mathbb E s_j|<2.31$,
$|\operatorname{Cov}(U_i,U_j)|<0.22$,
$|\operatorname{Cov}(s_i,s_j)|<0.033$ and
$|\operatorname{Cov}(s_i,U_j)|<0.085$. They follow directly from
$|f(p_i)|\le1$, $|f'(p_i)|<1.066$ and the coefficient bounds in the
trained proof. The Wick expressions in the program then have modulus
below $10^5$, including the signed squared source-gate integrand.
For example each of its nine terms has magnitude at most
$4(1.066)^2(2)[(2.31\cdot6+0.085)^2+
2.31^2(0.22)+2(2.31)(6)(0.085)+36(0.033)+0.033(0.22)+0.085^2]$.
The same majorant applies on all real tails. Inserting it in the
two-dimensional quadrature bound of the trained proof gives total error
below $10^{-9}$. The code uses $10^{-8}$ for the sixth moments of $U$.

For the new target integrands the dimension is three, complex radius
one and panel length $1/2$. The prefactor multiplying a complex cube
majorant in the inherited quadrature bound is less than
$1.72\cdot10^{-13}$. Use $|\operatorname{Im}H_j|<0.63$,
$|f(H_j)|\le1$, $|f'(H_j)|<1.54$, $|H_j|<9.4$,
$|w_1|\le1.8$, and $|w_2|<3.6$. Also
$|m_j|<0.94+1.8(1.54)(1.4)<4.83$. For the conditional mean $a$ and
conditional variance $b$ of $A_4$ this gives $|a|<62$ and
$|b|<0.01[0.15(1.54)(48)]^2<1.24$. Both estimates use the absolute
column sums of the fixed residual data. The polynomial expectation in
the saturation bound is below $3\cdot10^{10}$ on this cube by
$\mathbb E[A_4^6\mid H]=a^6+15a^4b+45a^2b^2+15b^3$ and the
corresponding expressions in degrees two and four. The two squared
norms for $e_2$ are bounded by $4.5\cdot10^5$ each. For the second
one, for example, use $3.6^2(50)(4.83^4+0.06(4.83)^2+0.0003)$.
The other target integrands have modulus below $10^5$, with the smaller
bounds $80$ for $\mathbb E[w_1^2z_j^2\mid H]$ and $35$ for $w_1^6$.

On the real tail where $Z_{\max}$, the maximum magnitude of the three
standard normal coordinates, exceeds eight, the previous proof gives
$|m_j|\le0.51Z_{\max}$. Thus $|a|<4.6Z_{\max}$ and the degree-six
polynomial integrand is bounded by $2(4.6Z_{\max})^6$. Integration
by parts gives
$\mathbb E[Z_{\max}^6\mathbf1_{Z_{\max}>8}]<1.075\cdot10^{-9}$
and the fourth-moment bound $1.627\cdot10^{-11}$. The integrands for
$e_2$ have tail magnitude below $500Z_{\max}^4$, and all the other
quadratic target expressions below $10^3 Z_{\max}^2$. For $w_1^6$
the tail bound remains $35$ and for $w_1^2(m_j^2+\nu_j)$ it is
$Z_{\max}^2$. These estimates justify the implemented total allowances
$0.01$ for the cubic polynomial expectation, $10^{-7}$ for the $e_2$
integrands, $10^{-10}$ for $w_1^6$, $10^{-8}$ for the $w_1^2$ and
$w_1^2(m_j^2+\nu_j)$ moments, and $10^{-6}$ for the other target
expressions. All numerical inequalities concern the original fixed-step
population limit; the coupling is used only to form comparison bounds.

From the checkout root run

~~~sh
g++ -std=c++17 -O3 -ffp-contract=off studies/coarse-euler-response-geometry/signed-four.cpp -o /tmp/pde-signed-four
/tmp/pde-signed-four
~~~

The [enclosed output](../../data/generated/coarse-euler-response-geometry/signed-four.log)
and [repeat](../../data/generated/coarse-euler-response-geometry/signed-four-repeat.log)
agree byte for byte. Intervals printed for majorants contain their
evaluated values. Only their upper endpoints are asserted as bounds
for the underlying errors.
