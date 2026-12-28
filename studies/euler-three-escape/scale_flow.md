# Two additional label scales on the original width-six box

For each target $s(3,4,-5)$ with $s=1$ or $s=10$, all sufficiently small simultaneous Euler steps fit the labels at every sufficiently late time, uniformly over the same width-six Gaussian initialization box. The box has positive probability under the Gaussian law of the two hidden matrices with a fixed zero readout.

At the terminal time of each validated flow prefix, $c$ denotes the computed parameter center, $E$ bounds its training distance from every exact endpoint, and $\delta$ bounds the residual norm. The lower singular-value bound $\sigma$ holds throughout the ball of radius $\rho=1/500$ about $c$. A positive capture margin $(\rho-E)\sigma-2\delta$ ensures that sufficiently small Euler steps stay in that ball and drive the residual to zero.

| Target scale | Physical time | Metric error upper bound | Residual norm upper bound | Hidden matrix norm $\|W(c)\|_F$ upper bound | $\sigma$ lower bound | Capture margin lower bound |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 16 | $2.309\times10^{-9}$ | $4.141\times10^{-6}$ | 5.133 | 0.0412455 | $7.4209\times10^{-5}$ |
| 10 | 24 | $1.703\times10^{-8}$ | $4.906\times10^{-6}$ | 10.711 | 0.0594104 | $1.09009\times10^{-4}$ |

The scale-one certificate uses 2,688 validated flow steps. The scale-ten certificate uses 120,832. At scale ten the three lower bounds for the leading minors of the shifted Gram matrix exceed $0.7624325$, $0.3724170$ and $0.00491566$. [Scale-one certificate](../../data/generated/euler-three-escape/scale-flow/verify-s1-r0.txt) · [Scale-ten certificate](../../data/generated/euler-three-escape/scale-flow/tight-s10-r2.txt)

## Verification protocol

The two fixed targets are $s(3,4,-5)$ with $s=1,10$. The architecture, training metric, data and Gaussian coordinate box are those of `original_flow.md`. Use `original-flow/initial.txt` unchanged, with its width-six seed 20261123 and zero readout. The starting training-metric radius is $10^{-14}$ in the interval calculation.

For each target, test whether a validated continuous-flow enclosure reaches a ball with a strictly positive Euler capture margin. An approximate fit is only a timing diagnostic. All three Gram minor lower bounds, the singular-value bound and the tail margin must be positive under interval arithmetic. A failed enclosure or a nonpositive margin is inconclusive about training.

A deterministic floating-point pilot may locate candidate times up to 160 in half-MSE time and estimate the conditioning of the endpoint. Use at most four validated schedules per scale and 160,000 validated steps per schedule, stopping each at its first confirmed capture or its cap. Refine the time step if truncation or interval Jacobian overestimation obstructs capture. The certificate may improve the symmetric-Jacobian bound, the tail singular-value threshold and radius, or evaluate the residual in the terminal metric ball by a derivative estimate. All thresholds used for a successful certificate must be verified. Each run uses one thread. No alternate seeds or reduced Gaussian box enter this test. A clean deterministic replay may check a successful certificate.

## Certificate and implication for Euler training

For $x_1=e_1$, $x_2=e_2$, $x_3=(3e_1+4e_2)/5$, let $X=[x_1,x_2,x_3]$. The predictions and residual are

$$
 U=\tanh(AX),\qquad V=\tanh(WU),\qquad f=V^\top w/6,\qquad r=s(3,4,-5)^\top-f .
$$

The two matrices are drawn in row-major order by NumPy's `default_rng(20261123)`, with standard normal $A$ and standard normal $W$ divided by $\sqrt6$. Throughout the box the initial readout is zero, and every initial entry of $A,W$ is within $10^{-15}$ of its stored binary64 value. The training norm satisfies

$$
 \|(\Delta A,\Delta W,\Delta w)\|^2=\|\Delta A\|_F^2/6+\|\Delta W\|_F^2+\|\Delta w\|^2/6 .
$$

The initial metric radius of this coordinate box is at most $\sqrt{38}\,10^{-15}$.

Write $J$ for the derivative of $f$ at the current state and $J^*$ for its adjoint in the training metric. The program encloses the flow $\dot\theta=J^*r/3$ through half-MSE time $\tau$. Its center and terminal error radius are $c,E$. The interval Taylor integration and roundoff checks use the proof in `original_flow.md`. The base verifier also uses that note's original logarithmic norm bound. The scale-ten refinement below tightens the Jacobian and step enclosures. Replacing $y$ by an integer multiple of the target changes the constant coefficient of the residual alone. Time subdivisions are dyadic and exact. The terminal test verifies

$$
 \lambda_{\min}(V(c)^\top V(c)/6)>b^2,\qquad
 \sigma=b-1.733(1+\|W(c)\|_F)\rho>0,\qquad
 (\rho-E)\sigma-2\delta>0 .
$$

Here $\rho=1/500$, $\delta$ bounds the residual norm throughout the terminal error ball, and $b=1/16$ for $s=1$ or $1/10$ for $s=10$. The three positive leading minors of the shifted feature Gram matrix prove the first inequality. For every state at training distance at most $\rho$ from $c$, each column of $U$ changes by at most $\sqrt6\rho$. The decomposition $(W-W(c))U+W(c)(U-U(c))$, column normalization and the 1-Lipschitz property of $\tanh$ bound $\|V-V(c)\|_{\rm op}/\sqrt6$ by $\sqrt3(1+\|W(c)\|_F)\rho$. Consequently $\|J^*r\|\ge\|Vr\|/\sqrt6\ge \sigma\|r\|$ in the ball.

One step for unhalved MSE with mobilities $(6,1,6)$ is $\Delta\theta=aJ^*r$, $a=2h/3$. Smoothness bounds the loss Hessian on a compact enlargement of the ball. For all sufficiently small $a$, every step starting in the ball satisfies $\|r\|^2-\|r_+\|^2\ge a\|J^*r\|^2$. This yields both $\|\Delta\theta\|\le 2(\|r\|-\|r_+\|)/\sigma$ and $\|r_+\|^2\le(1-a\sigma^2)\|r\|^2$, including a stationary zero residual. By the strict slack, summing the displacement bound precludes a first exit for starts sufficiently close to the terminal flow set. Uniform finite-time Euler convergence over the compact initial box puts the mesh states nearest physical time $\tau/2$ into this neighborhood for all sufficiently small $h$. Indeed, bounded first derivatives of the field on a compact enlargement of the finite tube give a uniform $O(h^2)$ one-step defect and a $1+O(h)$ error amplification, hence an $O(h)$ global error up to that time. Bounded velocity accounts for the difference between the selected mesh time and $\tau/2$. The geometric bound gives exponential decay in $kh$ uniformly over the box and small steps. Thus each passing scale admits, for every $\epsilon>0$, common $h_*>0$ and $T<\infty$ such that $\|r_k\|^2/3\le\epsilon$ for every box start, $0<h\le h_*$ and $kh\ge T$.

### Sharper enclosure at scale ten

The original two-sided coordinate box and direct interval Jacobian test lost the enclosure by $\tau=6.343$ at base resolution and $\tau=20.098$ after two halvings. Using the base executable, the invocations were `verify 10 0 48` and `verify 10 2 48`, respectively, with the shared initialization on standard input. Both calculations exited with status 4. These outputs are retained as `verify-s10-r0.txt` and `verify-s10-r2.txt`. The large enclosure radii do not certify an obstruction to Euler fitting.

The tightened variant first computes the same initial step rectangle $B$ and an interval for each velocity coordinate on $B$. During a step of length $d$ every trajectory coordinate belongs to its initial interval plus $[0,d]F_i(B)$, by integrating the coordinate velocity. Their product gives a shifted convex rectangle containing both trajectories, their joining line segment at each time, and the nominal Taylor remainder. The same step argument works on this new rectangle.

Use scaled Euclidean coordinates $\xi=M^{-1/2}\theta$, where $M$ is diagonal with training mobilities $6,1,6$ on the three parameter blocks. Let $g_j=\nabla_\xi f_j$. In these coordinates the symmetric field Jacobian equals

$$
  \frac13\sum_{j=1}^3 \bigl(r_j\nabla_\xi^2 f_j-g_jg_j^\top\bigr).
$$

In the Jacobian-column calculation, the code stores the directional derivative of $f_j$ and sets the first-order coefficient of $r_j$ to zero. This computes the residual-weighted Hessian term directly and encloses every entry of $g_j$. For the stored exact midpoint $g_{j,0}$ of each gradient interval and its vector $d_j=g_j-g_{j,0}$ of deviations, let $R_j^2$ bound $\|d_j\|^2$ by the sum of squared coordinate radii. For every $z$,

$$
 -(z^\top g_j)^2\le -\tfrac{63}{64}(z^\top g_{j,0})^2+63\,R_j^2\|z\|^2.
$$

Indeed $-2ab\le a^2/64+64b^2$ with $a=z^\top g_{j,0}$, $b=z^\top d_j$, and Cauchy–Schwarz bounds $b^2$. Adding the resulting rank-one midpoint matrices and diagonal error to the enclosed Hessian gives a symmetric upper bound throughout the shifted rectangle. The LAPACK factor and interval residual check remain the same. The enclosure and objective use the full simultaneous gradient flow at every nominal and interval Taylor evaluation.

## Reproduction

From the checkout root, create a fresh directory and run the following commands on x86-64 Linux. The verifier requires round-to-nearest binary64, extended precision with a 64-bit significand, gradual underflow and the ordinary LP64 MPFR ABI. The recorded runs used GCC 11.4.0, MPFR 4.1.0 and BLAS/LAPACK 3.10.0. One thread was requested. All exit codes other than zero indicate an incomplete or failed certificate.

~~~sh
out=$(mktemp -d)
study=studies/euler-three-escape
initial=data/generated/euler-three-escape/original-flow/initial.txt
python "$study/original_flow_input.py" > "$out/initial.txt"
cmp "$out/initial.txt" "$initial"
python "$study/scale_flow_source.py" > "$out/verify.cpp"
g++ -std=c++17 -O3 -ffp-contract=off "$out/verify.cpp" \
  -llapack -lblas -l:libmpfr.so.6 -o "$out/verify"
OPENBLAS_NUM_THREADS=1 "$out/verify" 1 0 32 < "$initial" > "$out/s1.txt"
python -B "$study/scale_flow_tight.py" > "$out/tight.cpp"
g++ -std=c++17 -O3 -ffp-contract=off "$out/tight.cpp" \
  -llapack -lblas -l:libmpfr.so.6 -o "$out/tight"
g++ -std=c++17 -O3 -ffp-contract=off -I "$out" "$study/scale_flow_check.cpp" \
  -llapack -lblas -l:libmpfr.so.6 -o "$out/check"
OPENBLAS_NUM_THREADS=1 "$out/check" < "$initial"
OPENBLAS_NUM_THREADS=1 "$out/tight" 10 2 48 < "$initial" > "$out/s10.txt"
~~~

A clean regeneration, recompilation and rerun of both certificates exited zero and reproduced the entire output byte for byte. The SHA-256 digests are `e892bb894435c2e32b7bf6e491f138dcb0b3b4e0dce163948a416118cf6cf85c` at scale one and `a02010505532e0d8ce12776c33b52fe395cea56703060615098ec8d7485757d5` at scale ten. [Replay outputs](../../data/generated/euler-three-escape/scale-flow/replay) · [Source and output hashes](../../data/generated/euler-three-escape/scale-flow/sha256.txt)

The derivative check compares all $54^2$ entries of the direct scaled field Jacobian with its independently assembled residual-Hessian and gradient-product terms, at the initial state and a nonzero-readout test point. The two interval expressions overlapped in all 5,832 comparisons. Python 3.10.12, NumPy 1.26.4 and SciPy 1.13.0 were used for the pilot.

The trajectory arguments give the integer target scale, the number of step halvings, and the terminal half-MSE time. At scale one the base time steps are $2^{-7}$ until $\tau=10$ and $2^{-6}$ thereafter. At scale ten they are $2^{-11}$ until $\tau=2$, $2^{-10}$ until $\tau=7$, and $2^{-9}$ thereafter. The pilot can be reproduced with `OPENBLAS_NUM_THREADS=1 python studies/euler-three-escape/scale_flow_pilot.py 1` and with final argument `10`. Its floating-point times and singular values serve only to select an endpoint and Gram shift.

Recreating the Gaussian center independently from the seed matched all 54 binary64 coordinates in the shared input. The frozen base C++ source has SHA-256 `754578c4a09e38cda4955fbbccd389111fa9fea8a075eea3f9fb503e8f12626f`, the generated variant `9a82148d6325263f48c72116366069fa5146c37ae65a883b5bc8baa2b2e4ccc3`, the tightened variant `eca33b5434e3d0392eca8d7c25a53f336c8ea512536e6822e1b188daec980bd3`, and the shared initial state `96bced2f159c029c5fca68fa072ebfa6351c07c888d3c678e3d9960e4d797b95`. Enclosure traces and the pilot outputs are under [scale-flow](../../data/generated/euler-three-escape/scale-flow).
