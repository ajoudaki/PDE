# Uniform small-step fitting for one ordinary Gaussian realization at width six

Consider $x_1=e_1,\ x_2=e_2,\ x_3=(3e_1+4e_2)/5$ and $y=(12,16,-20)^\top$. For $n=6$, with $X=[x_1,x_2,x_3]$, set $U=\tanh(AX)$, $V=\tanh(WU)$, $f=V^\top w/n$, and $r=y-f$. For parameter increments use

$$
\|\Delta\theta\|^2=\|\Delta A\|_F^2/n+\|\Delta W\|_F^2+\|\Delta w\|_2^2/n .
$$

The initialization center is an ordinary binary64 Gaussian draw from NumPy's $\texttt{default_rng(20261123)}$. It draws the $6\times2$ matrix $A$ first, then divides the next $6\times6$ matrix by $\sqrt6$. The readout is zero. The 54 round-tripping decimal coordinates, in row-major $A,W,w$ order, appear in the generated input. The verifier starts with the extended-precision rounding of $10^{-14}$ as its error radius. In particular it certifies the closed ball of exact radius $9\times10^{-15}$ in the displayed norm. This includes the closed box obtained by perturbing each $A,W$ entry by at most $10^{-15}$ and keeping $w=0$, because its metric radius is at most $\sqrt{12/6+36}\,10^{-15}<9\times10^{-15}$. It also includes the $10^{-400}$ coordinate box used to validate the coarse Euler step.

**Finite-width conclusion.** For this box, every $\epsilon>0$ admits $h_*>0$ and $T<\infty$ such that simultaneous unhalved-MSE Euler training of mobilities $n,1,n$ has $\|r_k\|^2/3\le\epsilon$ for all $0<h\le h_*$ and $kh\ge T$. The same $T,h_*$ work throughout the box. The Gaussian initialization law of $A,W$ gives that box positive probability. The conclusion covers the specified label scale and width.

## Validated gradient flow prefix

Let $J$ denote the derivative of $f$ in the displayed metric. The computation uses half-MSE time $\tau$ and integrates $\dot\theta=F(\theta)=J^*r/3$. Thus $\tau=48$ corresponds to unhalved-MSE time $24$. With $D_U=1-U^2$, $D_V=1-V^2$, and $Q_{ij}=w_i(D_V)_{ij}$, the coordinate equations are

$$
\dot w=Vr/3,\qquad
\dot W=Q\operatorname{diag}(r)U^\top/(3n),\qquad
\dot A=[(W^\top Q)\odot D_U]\operatorname{diag}(r)X^\top/3 .
$$

The verifier advances a nominal center $c$ and an upper bound $E$ on the distance of every exact trajectory from $c$. On each time interval of length $d$, it builds a rectangular box $B$ about $c$. If $m_i=n,1,n$ on the $A,W,w$ blocks respectively, each coordinate radius bounds $\sqrt{m_i} E+d\sup_B |F_i|$. Picard's integral equation and a first-exit argument enclose the trajectory from any initial point in the error ball on this segment. This also encloses the nominal trajectory.

Taylor coefficients are computed by applying convolution to the coordinate equations. For a preactivation $p$ with $u=\tanh p$, coefficient $u_0$ comes from MPFR and $k u_k=\sum_{l=1}^k l p_l(1-u^2)_{k-l}$. Starting the recurrence at $c$ gives the nominal polynomial through degree nine. Starting it on $B$ encloses the tenth derivative divided by $10!$ at any point on the exact nominal path. Taylor's theorem therefore encloses the nominal endpoint coordinatewise, including arithmetic rounding. The midpoint is the new center and the resulting metric radius is $E_{\mathrm{loc}}$.

To transport the incoming error, let $M=\operatorname{diag}(m_i)$. The symmetric part of $M^{-1/2}F'(\theta)M^{1/2}$ controls squared distances in the training norm. The column derivatives are obtained by the same coefficient recurrence at order one with a basis-vector input. Interval evaluation over $B$ encloses the symmetric matrix. Symmetrizing its interval entries and converting each stored midpoint to binary64 produces a symmetric midpoint $H$. Interval row sums of the radii plus the conversion discrepancies give a maximum absolute row-sum uncertainty $\eta$. LAPACK proposes a real $\lambda$ and lower triangular factor $C$ such that $\lambda I-H\approx CC^\top$. The verifier directly bounds the absolute row sums of the residual, including product and summation errors. Hence $\mu=\lambda+\|\lambda I-H-CC^\top\|_\infty+\eta$ is a valid one-sided upper bound. A positive larger magnitude may be used. Integrating the two-solution distance inequality on the convex box gives

$$
E_+\le e^{\mu d} E+E_{\mathrm{loc}} .
$$

The binary steps are $2^{-11}$ through $\tau=3$, $2^{-10}$ through $\tau=7$, and $2^{-8}$ through $\tau=48$. The verifier uses midpoint-radius IEEE extended precision with explicit inflation and MPFR-directed endpoints for $\tanh$ and $\exp$. LAPACK results are certified by the residual check. The published run uses GCC 11.4.0 on Linux x86-64 with gradual underflow, round-to-nearest arithmetic, the LP64 ABI of libmpfr.so.6, and compilation without fast-math or contraction. Compile-time checks require 53 binary64 significand bits and 64 extended-precision significand bits.

## Common absorbing neighborhood for Euler

At the final nominal center $c$, the program verifies that $V(c)^\top V(c)/n-I/100$ has all three leading principal minors positive. Thus $\sigma_{\min}(V(c)/\sqrt n)>1/10$. It also encloses $\delta=\|r(\theta(48))\|$ for every admissible flow trajectory in the terminal ball. For any $\theta$ within training distance $\rho=1/500$ of $c$, each first-feature column moves by at most $\rho$ in normalized Euclidean norm. Expanding $WU-W_cU_c=(W-W_c)U+W_c(U-U_c)$ and applying the Lipschitz bound of $\tanh$ yields

$$
\frac{\|V(\theta)-V(c)\|_{\rm op}}{\sqrt n}
\le \sqrt3 (1+\|W_c\|_F)\rho .
$$

The verifier uses an upper bound on $\sqrt3$ of 1.733 to compute $\sigma$. The run gives $E<1.552\times10^{-8}$, $\delta<2.053\times10^{-6}$, $\|W_c\|_F<8.368$, $\sigma>0.06753$, and $(\rho-E)\sigma-2\delta>1.3095\times10^{-4}$. These strict inequalities give a neighborhood of the terminal flow set on which the same capture test holds for nearby Euler endpoints. Everywhere in the ball,

$$
\|J^*r\|\ge \|Vr\|/\sqrt n\ge \sigma\|r\|.
$$

Write $a=2h/3$ for the unhalved-MSE Euler scale, so $\Delta\theta=aJ^*r$. On a fixed compact enlargement of the ball the squared-loss Hessian and $J^*r$ are uniformly bounded, by smoothness in finite dimension. Taylor's theorem thus gives $\delta^2-\delta_+^2\ge a\|J^*r\|^2$ for all sufficiently small $a$, uniformly at current states in the ball. It follows that

$$
\|\Delta\theta\|\le 2(\delta-\delta_+)/\sigma,\qquad
\delta_+^2\le(1-a\sigma^2)\delta^2 .
$$

Summing the first estimate precludes a first exit whenever the starting distance to $c$ plus $2\delta/\sigma$ is strictly less than $\rho$. The second gives exponential decay in $kh$ with a common rate $2\sigma^2/3$ for squared residual.

Finally, the validated finite-time flow tube for the compact initial box lies in a compact subset of finite-dimensional parameter space. Enlarge it by a fixed positive radius. On the enlargement, the vector field is uniformly bounded and Lipschitz and the local Euler truncation error is $O(h^2)$ uniformly. The discrete Grönwall bound up to the mesh time nearest physical time $24$ is $O(h)$; for sufficiently small $h$ it also prevents exit from the enlargement. Bounded velocity accounts for the at-most-one-step difference between this mesh time and $24$. Every Euler mesh trajectory therefore enters the strict terminal capture neighborhood. Exponential decay then proves the stated all-small-step, all-later-times result.

## Reproduction

From the checkout root on the stated system, run the following commands. The first command regenerates the Gaussian draw and compares its two matrices bit-for-bit against the initialization saved by the coarse Euler screen. The second verifies byte-for-byte agreement with the published verifier input.

~~~sh
python studies/euler-three-escape/original_flow_input.py > /tmp/euler-original-flow-input.txt
cmp /tmp/euler-original-flow-input.txt data/generated/euler-three-escape/original-flow/initial.txt
g++ -std=c++17 -O3 -ffp-contract=off studies/euler-three-escape/original_flow_verify.cpp \
  -llapack -lblas -l:libmpfr.so.6 -o /tmp/euler-original-flow-verify
OPENBLAS_NUM_THREADS=1 /tmp/euler-original-flow-verify 99999 0.001 adaptive \
  < data/generated/euler-three-escape/original-flow/initial.txt
~~~

The generated certificate stores the enclosure trace, three terminal principal-minor lower bounds, residual upper bound, and strict tail margin. The separate floating-point probe scopes the one-sided growth and has no role in the certificate.
