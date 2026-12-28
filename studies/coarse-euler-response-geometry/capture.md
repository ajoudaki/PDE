# A single-state test for subsequent fitting

## Diagnostic fixed before running trajectories

The question is whether the simultaneous three-block Euler dynamics reach a state from which a width-independent local contraction proves fitting on every subsequent step. Test the original Gaussian initialization and 3:4:5 data at widths 512 and 1024, seed 47, with coupled effective steps 0.075 and 0.15 at each width. Inspect steps 13, 24, 48, 96, 192, 384 and 768. The primary metric is a sufficient contraction-and-radius inequality evaluated from the current state. The matched linearization tests whether the step is stable even if the current tangent matrix stays constant. A passage requires strict contraction and enough radius for all later steps. Failure to pass with a stable linearization leaves the nonlinear neighborhood test inconclusive. A linearized spectral radius at least one rejects this full-dimensional attraction test at that state. Use the exact dense simultaneous update in float64 and check finite values, tangent Gram positive semidefiniteness to absolute tolerance 1e-10, and consistency of the shared saved width-512 nodes through their common horizon to absolute prediction tolerance 1e-8. A result inside 1e-9 of a decision boundary is numerically inconclusive. Report the first scheduled passing state in each run and its margins. Four trajectories, at most 768 updates each, ten minutes on a CPU and no follow-up runs. These tests assess the neighborhood inequality and acceptance of the chosen finite states. The Gaussian population prefix is a separate proof obligation.

## Contraction for the simultaneous update

The three inputs are the unit columns of $X=[e_1,e_2,(3/5,4/5)^\top]$, the label vector is $y=(3,4,-5)^\top$, and both hidden layers have width $n$. Scale the parameter coordinates as $\theta=(A/\sqrt n,W,w/\sqrt n)$, with the product Euclidean norm (Frobenius norm for matrices). Write $F(\theta)\in\mathbb R^3$ for the predictions and $J(\theta)$ for their derivative in these scaled coordinates. The original simultaneous update with effective step $d=2h/3$ is exactly $\theta^+=\theta+dJ(\theta)^\top(y-F(\theta))$.

At a proposed center $\theta_*$ write $S=\|J_*\|_{\rm op}$, where $J_*=J(\theta_*)$, and let $\lambda_-,\lambda_+$ be the extreme eigenvalues of $J_*J_*^\top$, so $S=\sqrt{\lambda_+}$. Choose a radius $R>0$, a maximum effective step $D>0$, and an upper bound $\delta$ on $\|J(\theta)-J_*\|_{\rm op}$ over the closed ball of radius $R$ about $\theta_*$. Define
$$
 \alpha=\min\{\lambda_-,2/D-\lambda_+\}-\delta(2S+\delta).
$$
For any starting state in that ball at distance at most $\eta$ from its center and with residual norm at most $E$, sufficient conditions for fitting under every subsequent sequence of positive steps $d_j\le D$ with divergent sum are
$$
 \alpha>0,\qquad \eta+(S+\delta)E/\alpha<R.
$$
For a constant step $d$ the residual norm after $l$ further updates is at most $(1-d\alpha)^l E$. In particular one can take the starting state itself as the center, put $\eta=0$, and compute $E=\|y-F(\theta_*)\|$.

To prove this, a trial segment entirely in the ball has average derivative $\bar J$. The residual at its endpoint is $(I-d\bar J J(\theta)^\top)e$, where $e=y-F(\theta)$. The spectral theorem gives $\|I-dJ_*J_*^\top\|_{\rm op}\le1-d\min\{\lambda_-,2/D-\lambda_+\}$ for $0<d\le D$. The product error $\|\bar J J(\theta)^\top-J_*J_*^\top\|_{\rm op}$ is at most $\delta(2S+\delta)$ by expanding both factors around $J_*$. Thus $\|e^+\|\le(1-d\alpha)\|e\|$ on a contained segment. The current segment has length at most $d(S+\delta)\|e\|$. Inductively all segments are contained. After the previously established contractions their total length is at most $(S+\delta)(E-\|e\|)/\alpha$, and the new segment uses at most $(S+\delta)\|e\|/\alpha$, since $d\alpha\le1$. This proves containment before invoking the segment contraction. Iterating it yields the asserted constant-step bound or the bound $E\exp(-\alpha\sum_j d_j)$ for varying steps. A smaller step used from the initial Gaussian state gives a different prefix and needs its own entry test.

## A computable derivative bound without a neuron maximum

All unstarred quantities in this paragraph are evaluated at an arbitrary state. For a unit input $x$ define raw neuron columns
$$
 q=\tanh(Ax),\quad z=Wq,\quad v=\tanh z,\quad b=w\odot(1-v^2),\quad u=W^\top b,\quad c=u\odot(1-q^2).
$$
The three blocks of the row of $J$, in the scaled coordinates above, are $cx^\top/\sqrt n$, $bq^\top/n$, and $v/\sqrt n$, identified with vectors through the parameter inner product. Thus $J J^\top$ is the sum of three sample Gram matrices. If $Q,V,B,C$ collect the three matching columns, it equals
$$
 V^\top V/n+(B^\top B/n)\odot(Q^\top Q/n)+(C^\top C/n)\odot(X^\top X).
$$

Write $\|z\|_n=\|z\|_2/\sqrt n$ for the neuron RMS. There is a width-independent estimate for modulation by a derivative change $g$ with $\|g\|_\infty\le1$ and $\|g\|_n\le t$. For any nonnegative clipping level $a$, split $|z|$ at $a$ to give
$$
 \|z\odot g\|_n \le a t+\|(|z|-a)_+\|_n.
$$
Let $M_z(t)$ denote the minimum of these upper bounds over the eight levels $a=\|z\|_n\,\gamma$, $\gamma\in\{0,1/2,1,2,4,8,16,32\}$. The inequality holds for each level, including a zero-RMS column. Only finite empirical second-moment tails enter. For a fixed population law with finite second moment the infimum over all levels tends to zero as $t\downarrow0$ by first fixing a large level and then reducing $t$. The eight-level implementation always gives a valid upper bound, even when its smallest attainable value is positive.

Use any bound $M\ge\|W_*\|_{\rm op}$. On the ball, $\|q-q_*\|_n\le R$, $\|z-z_*\|_n\le H=(M+1)R$, and $\|v-v_*\|_n\le H$. Indeed
$z-z_*=W_*(q-q_*)+(W-W_*)q$ and $\|q\|_n\le1$. The derivative of tanh takes values in $[0,1]$ and has Lipschitz constant $L=4/(3\sqrt3)$ for its variation, by maximizing $2|\tanh t|(1-\tanh^2 t)$. For each input form the bounds
$$
\begin{aligned}
 B_R&=R+M_{w_*}(\min\{1,LH\}),\\
 U_R&=M B_R+R(\|b_*\|_n+B_R),\\
 C_R&=U_R+M_{u_*}(\min\{1,LR\}).
\end{aligned}
$$
The first and third estimates follow by adding and subtracting the old neuron column times the new activation derivative in the definitions of $b,c$. For the second, use $u-u_*=W_*^\top(b-b_*)+(W-W_*)^\top b$. The change in the middle derivative block has Frobenius norm at most $B_R+\|b_*\|_nR$, by expanding $bq^\top-b_*q_*^\top$ with the new $q$ in the first term. Bounding the operator norm by the Frobenius norm of the three derivative rows now gives the explicit admissible modulus
$$
 \delta(R)^2=\sum_{x}\big[H^2+(B_R+\|b_*\|_nR)^2+C_R^2\big].
$$

In the calculations $M=6+\|W_*-W_0\|_F$. The initial condition $\|W_0\|_{\rm op}\le6$ can be checked directly at finite width. Its probability tends to one under the specified Gaussian initialization. Indeed a maximal $1/4$-separated subset of the unit sphere is a $1/4$-net of size at most $9^n$ by the disjoint-ball volume bound. Approximating both factors of a maximizing unit-vector pair by net points loses at most half of $\|W_0\|_{\rm op}$. Each net pairing has law $N(0,1/n)$, giving failure probability at most $2\exp[(2\log9-9/2)n]$. The perturbation norm is exactly reconstructible from fixed-prefix correlations. Each previous increment is $d_j\sum_i e_{ji}b_{ji}q_{ji}^\top/n$, where $i$ denotes input and $j$ the training step. Its Frobenius pairing with the $l$th increment is the sum over $i,m$ of $d_j d_l e_{ji}e_{lm}(b_{ji}^\top b_{lm}/n)(q_{ji}^\top q_{lm}/n)$. Summing the pairings gives the squared perturbation norm.

## Width transfer

For a fixed effective step and entry index choose deterministic $R,\alpha_0,E_0>0$. If with probability tending to one the finite networks pass the center test with $\alpha\ge\alpha_0$ and center residual at most $E_0$, the same event gives the geometric upper bound simultaneously for every later finite-width step. In particular for each fixed $l$ the limiting population residual, whenever the fixed-step prediction limit exists in probability, is at most $(1-d\alpha_0)^l E_0$. This gives eventual fitting in the order width first and then steps. Deterministic strict limits of the stated fixed-prefix Gram entries and clipped moments giving a strict pass imply the required high-probability event by continuity. This uses no interchange of width and infinite time. When all fixed-step population predictions are deterministic, even a positive limsup of the pass-event probabilities suffices for these population inequalities. If the population residual exceeded a claimed bound at any particular later step, convergence in probability at that one step would force the pass probability along every subsequence to tend to zero. A single sampled width or an event whose probability vanishes gives no such implication. Uniform entry for whole runs with all sufficiently small steps needs a suitable entry bound for those prefixes. The finite trajectories below establish neither entry nor the required moment limits for the Gaussian population.

## Numerical outcomes at unit label scale

The test used $D=d$ and selected the largest sufficient residual capacity $R\alpha/(S+\delta)$ among 121 logarithmically spaced radii from $10^{-12}$ to 1. A negative capacity fails. Both width-512 training prefixes reproduced the saved predictions at all overlapping nodes exactly in float64. All computed tangent Grams passed the positivity test.

| Width | Effective step | First scheduled passing step | Actual residual norm | Allowed residual norm | Subsequent contraction factor |
|---:|---:|---:|---:|---:|---:|
| 512 | 0.15 | 96 | $4.00\times10^{-8}$ | $1.054\times10^{-5}$ | 0.9025 |
| 1,024 | 0.15 | 96 | $6.35\times10^{-8}$ | $1.030\times10^{-5}$ | 0.9064 |
| 512 | 0.075 | 192 | $7.54\times10^{-8}$ | $1.072\times10^{-5}$ | 0.9500 |
| 1,024 | 0.075 | 192 | $1.05\times10^{-7}$ | $1.051\times10^{-5}$ | 0.9516 |

The four first scheduled acceptances occur at effective time 14.4. Through steps 13, 24 and 48 the test fails on both meshes. For example at width 512 and step 0.15, the step-24 residual is 0.22465 and the full tangent eigenvalues are 1.376, 2.742 and 4.828. Yet the allowed residual is only $1.36\times10^{-5}$. At step 48 the ratio of observed to allowed residual is still 112. Both linearizations are stable under the chosen step. Thus verifying the linearized step or observing the one-third crossing falls well short of verifying a neighborhood large enough to contain the total remaining motion. These tests use float64 evaluations with large margins. They do not include interval validation of the seeded training prefixes.

The script and all diagnostics are in [capture.py](capture.py) and [capture.json](../../data/generated/coarse-euler-response-geometry/capture.json). From the repository root run the script with a fresh output filename.

```sh
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B studies/coarse-euler-response-geometry/capture.py /tmp/pde-capture.json
```

## Testing an earlier entry state through a three-dimensional comparison

The single-ball calculation at step 24 loses a factor exceeding 16,000. A different finite sufficient condition can start at a candidate earlier state by propagating a defect along a specified comparison curve. It requires quantities evaluated on that curve. No later state of the true trajectory is an input.

Let $\theta_c$ be the true state at the proposed entry step and $J_c$ its derivative. From $s_0=0\in\mathbb R^3$ define
$$
 z_i=\theta_c+J_c^\top s_i,\qquad r_i=y-F(z_i),\qquad
 s_{i+1}=s_i+d r_i .
$$
In the network's raw parameters this means
$$
 A(s)=A_c+\sum_a s_a c_a x_a^\top,\quad
 W(s)=W_c+\sum_a s_a b_a q_a^\top/n,\quad
 w(s)=w_c+\sum_a s_a v_a ,
$$
where all neuron columns on the right are from $\theta_c$ and $a$ indexes the three inputs. Evaluating $F(z_i)$ uses the full nonlinear network with these parameters. Only three scalar coefficients evolve. Each comparison point can be evaluated from the same center once its three coefficients are supplied.

Write $J_i=J(z_i)$, $S_i=\|J_i\|_{\rm op}$, and obtain the local derivative modulus $\delta_i(\rho)$ about $z_i$ from the clipped-moment bound above, with $\delta_i(0)=0$. The norm of the one-step defect divided by $d$ is
$$
 h_i=\|(J_i-J_c)^\top r_i\| .
$$
Its square is a quadratic form in the two self-Grams and their two cross-Grams. Starting from $\eta_0=0$, set
$$
 \eta_{i+1}=\max\{1,|1-d S_i^2|\}\eta_i
       +d\,\delta_i(\eta_i)\|r_i\|
       +d\,\delta_i(\eta_i)(2S_i+\delta_i(\eta_i))\eta_i
       +d h_i .
$$
Then the distance from $z_i$ to the true simultaneous-Euler state at that step is at most $\eta_i$. To prove it, take any displacement $v$ from $z_i$ of norm at most $\eta_i$ and let $\bar J$ average the derivative along this displacement. With $T(\theta)=\theta+dJ(\theta)^\top(y-F(\theta))$,
$$
 T(z_i+v)-T(z_i)=
 (I-d J_i^\top J_i)v
 +d(J(z_i+v)-J_i)^\top r_i
 -d(J(z_i+v)^\top\bar J-J_i^\top J_i)v .
$$
The three terms give the first three terms of the recursion by the spectral theorem and the product error estimate. The remaining term bounds $\|T(z_i)-z_{i+1}\|=d h_i$. The claim follows by induction.

At any comparison endpoint $m$, the true residual there has norm at most $E=\|r_m\|+(S_m+\delta_m(\eta_m))\eta_m$ by the mean-value integral. Apply the off-center attraction criterion at $z_m$ with this $E$ and $\eta=\eta_m$. This gives a finite implication to all subsequent steps from the earlier state. Near the observed step-24 state the linear test permits $dS_i^2<2$, so the leading state perturbation multiplier in this recursion would be one as long as this inequality continues on the comparison. The decisive open quantities are the accumulated defects $h_i$ and the resulting tube radii. The existing trajectories did not record these off-trajectory quantities. Neither a successful step-24 test nor a population entry follows from this construction.

### One common reference for finer meshes

A reference curve can also separate a finite-physical-time comparison from the all-future argument. Let $z(t)$, $0\le t\le T$, be a prescribed curve of scaled parameters starting from the same initialization, with speed bounded by $V_0$. Let $D_0\le T$ be the largest fine step under consideration. Suppose $\|J(z(t))\|_{\rm op}\le S$, $\|y-F(z(t))\|\le E$, and the derivative variation on a ball of radius $\rho\le\eta$ about each $z(t)$ is at most $a\rho+b_0$ throughout the interval. Such an affine upper bound can be obtained from the clipped-moment formulas by fixing clipping thresholds and using $\rho\le\eta$ in the quadratic terms. The additive $b_0$ accounts for the clipped tails. Assume the uniform reference defect satisfies
$$
 \sup_{\substack{0<h\le D_0\\0\le t\le T-h}}
 \left\|\frac{z(t+h)-z(t)}{h}-J(z(t))^\top(y-F(z(t)))\right\|\le b_1 .
$$
Here $h$ denotes an **effective** step in this formula. For a twice differentiable reference a bound on the acceleration gives $b_1\le\sup_t\|z'(t)-J(z(t))^\top(y-F(z(t)))\|+(D_0/2)\sup_t\|z''(t)\|$ by integrating its velocity. For a polygonal reference the secant condition includes steps crossing its vertices.

Assume $D_0S^2\le2$. Set $\Delta=a\eta+b_0$, $L_0=aE+\Delta(2S+\Delta)$, and $B_0=b_0E+b_1$. For every constant fine step $0<d\le D_0$, the comparison inequality above gives
$$
 \|\theta_{j+1}-z((j+1)d)\|
 \le (1+dL_0)\|\theta_j-z(jd)\|+dB_0
$$
as long as the previous distance is at most $\eta$ and $(j+1)d\le T$. Starting at distance zero gives the bound $B_0(\exp(L_0jd)-1)/L_0$, interpreted as $B_0 jd$ when $L_0=0$. If this bound at $T$ is below $\eta$, induction covers every step through $\lfloor T/d\rfloor$. The endpoint is within
$$
 \eta_{\rm end}= B_0(\exp(L_0 T)-1)/L_0+D_0V_0
$$
of the single fixed reference state $z(T)$. The second term covers the unmatched end of the time interval. If $z(T)$ satisfies the off-center attraction test with maximum step $D_0$, distance $\eta_{\rm end}$, and residual bound $\|y-F(z(T))\|+(S+\delta_T(\eta_{\rm end}))\eta_{\rm end}$, then every fine constant-step trajectory from initialization fits. The finite-width statement transfers to width-first fixed-step predictions under uniform, positive-margin population hypotheses on the reference bounds. A separate computation of an independent trajectory for every smaller step is therefore unnecessary if these common bounds can be established. Neither the coarse runs nor their saved Grams give the uniform reference-defect and tube bounds in this criterion.
