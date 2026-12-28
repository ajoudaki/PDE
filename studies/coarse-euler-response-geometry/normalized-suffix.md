# A relative-error Gaussian recursion for the remaining loss

## Test fixed before evaluation

On the two direct step-96 Gaussian design seeds and the same unit-scale mesh, ask whether every suffix step from 24 through 95 reduces residual norm by a common factor at most 0.835. That factor and a proved one-percent entry would imply an endpoint norm below 1.9e-6. Also record the product and the largest uniform allowance on the individual normalized prediction responses consistent with that endpoint norm. Implement the full history with queries on the *normalized change* in the first-layer responses, evolve the residual by multiplication by its measured contraction, and check the predictions against direct readout and the existing independent full-history implementation. Fail the computation if the former error exceeds 1e-8 at any node; require agreement with the two ordinary step-24 residual norms within 0.015 and step-96 residual norms within a factor of two. The new choice of basis and signs may change finite Gaussian quadrature. Both results have the same fixed-step population limit when expectations are exact.

Rather than take the measured loss ratios as premises, test a sufficient bound on the hidden-layer Taylor remainders over these same two sampled paths. Evaluate it on every suffix node. It passes if its spectrum-and-remainder upper bound on the residual factor is at most sqrt(0.7) on every node, or, less restrictively, its product from 24 to 95 times 1/sqrt(2) is below 1.9e-6. Report any earlier failing indices without adjusting the bound and record the product. This post hoc test uses the same seeds and the same updates. The bound uses absolute third moments and RMS norms, with no differences of nearly fitted predictions.

## A finite list of sufficient estimates for all later steps

For the original triplet, at unit scale and effective step $d=0.15$, the following finite certificate would imply vanishing population loss on this mesh. Each item concerns the actual initialized trajectory. Only the implications have been proved.

1. Enclose step 24 strictly below one percent of the starting loss, equivalently $\|y-F_{24}\|<1/\sqrt2$.
2. At steps 24 through 95 enclose the tangent Gram spectrum in $[1.15,6]$ and the directional curvature quantity defined below by 4.
3. At step 96 enclose the tangent Gram spectrum in $[1,6]$, the middle operator bound by 12, the readout absolute bound by 30, and each of three clipped backward RMS tails by 0.02 at cutoff 100.

Under these conditions, if $r_k=y-F_k$, then
\[
 \|r_{96}\|<1.532\cdot 10^{-6},
 \qquad \|r_{96+j}\|\le(1-0.15\cdot0.50)^j\,1.532\cdot 10^{-6}
 \quad\text{for every finite }j\ge0.
\]
The proof does not require absolute cubature accuracy of $10^{-6}$ on the predictions at step 96. The constants in items 2–3 were chosen after the diagnostic, with slack; they are a target for rigorous verification.

### Secants on the scale of the remaining residual

Use $X=[e_1,e_2,(3/5,4/5)^\top]$, $y=(3,4,-5)^\top$. Use lower and upper response matrices $Q=\tanh(p)$, $V=\tanh(h)$ with $p=AX$, $h=WQ$, and $F=V^\top w/n$. Let $a=\|r\|$, $\nu=r/a$ when $a>0$, and $z=da$. A zero residual is already a fixed solution. Use $\|\cdot\|_n$ for a column RMS and $\mathbb E_n$ for its row average. All the following calculations hold at finite width. The superscript $+$ denotes the next value. Define velocities per unit of $z$ by
\[
 B=w\odot(1-V^2),\quad U=W^\top B,\quad C=(1-Q^2)\odot U,\qquad
 \dot w=V\nu,\quad \dot W=B\operatorname{diag}(\nu)Q^\top/n,\quad
 \dot p=C\operatorname{diag}(\nu)X^\top X .
\]
A row multiplier $w$ multiplies each column. For $f=\tanh$ use the divided difference $f[t,t+x]=(f(t+x)-f(t))/x$ with diagonal value $f'(t)$. Compute the response changes without subtracting predictions:
\[
 \dot Q=f[p,p+z\dot p]\odot\dot p,\qquad
 Q^+=\tanh(p+z\dot p),\qquad
 \dot h=W\dot Q+\dot W Q^+,\qquad
 \dot V=f[h,h+z\dot h]\odot\dot h .
\]
These quantities satisfy $h^+=h+z\dot h$ exactly. The three-vector
\[
 \gamma=(V^\top\dot w+\dot V^\top w^+)/n
\]
gives the exact update $r^+=a(\nu-d\gamma)$. In a finite Gaussian program one can query the normalized response $\dot Q$ against the initial matrix, add its known trained increments, and update $h$ by the displayed identity. At late times this evaluates an order-one response in place of subtracting nearly equal fitted predictions. The first zero-readout step needs no lower response increment.

### Bounding the nonlinear part from moments

Let $J$ be the output derivative in coordinates $(A/\sqrt n,W,w/\sqrt n)$, $G=JJ^\top$. For each sample $i$ define
\[
 M_i= \|\dot w\|_n\|\dot h_i\|_n
 +\frac{2}{3\sqrt3}\left(\mathbb E_n |w|\dot h_i^2+
                    \mathbb E_n |U_i|\dot p_i^2\right)
 +\|B_i\|_n\|\dot W\|_F\|\dot Q_i\|_n .
\]
Subscripts on response matrices refer to sample columns. The directional curvature quantity in item 2 is $\|M\|_2$, with the three $M_i$ as components. It uses the Gaussian row laws for the actual step and the finite Gram expression for $\|\dot W\|_F$. The bound is
\[
 \|\gamma-G\nu\|\le z\|M\|_2 .
\]
Indeed the linearized hidden velocities are $Q'=f'(p)\odot\dot p$ and $h'=WQ'+\dot W Q$. Componentwise Taylor's theorem gives
$|\dot Q-Q'|\le 2z\dot p^2/(3\sqrt3)$ and
$|\dot V-f'(h)\odot\dot h|\le 2z\dot h^2/(3\sqrt3)$.
Pairing the first inequality with $W^\top B_i=U_i$ gives the lower Taylor term. The remaining change in hidden preactivation from the trained matrix is $\dot W(Q^+-Q)=z\dot W\dot Q$, which gives the last term by Cauchy–Schwarz. Pairing the second Taylor inequality with $w$ gives the upper Taylor term. Finally, $w^+-w=z\dot w$ and $|\dot V_i|\le|\dot h_i|$, giving the first term. The linear parts are exactly $G\nu$ by differentiation of the original simultaneous step. These estimates are one-sided upper bounds even when the hidden responses rotate.

Under item 2 the residual norm thus obeys
\[
 a^+\le q a+b a^2,\qquad q=1-0.15(1.15)=0.8275,\quad b=0.15^2(4)=0.09.
\]
For positive residuals $1/a^+\ge 1/(qa)-b/q^2$, by $1/(1+x)\ge 1-x$. Summing the resulting geometric recurrence for 72 steps gives
\[
 a_{96}\le\frac{a_{24}q^{72}}{1-b a_{24}(1-q^{72})/[q(1-q)]}<1.532\cdot10^{-6}.
\]
The denominator is positive already at the upper bound $a_{24}=1/\sqrt2$.

At step 96 use the [local attraction estimate](capture.md) with radius $10^{-5}$. For completeness the local derivative variation bound from item 3 is obtained as follows. The preactivation changes in RMS by at most $H=13\cdot10^{-5}$ at the top. The change in $B_i$ is at most $D=10^{-5}+30(0.77)H$. The change in $C_i$ is at most $12D+10^{-5}(30+D)+100(0.77)10^{-5}+0.02$, splitting the adjoint $U_i$ at 100 to bound the product with the change in the lower gate. The middle Jacobian row changes by at most $D+30\cdot10^{-5}$; its readout block changes by at most $H$. Summing squared bounds over the three inputs shows $\delta=\|J-J_{96}\|_{\rm op}<0.09929$ throughout the ball. Therefore $\alpha=1-\delta(2\sqrt6+\delta)>0.5036$ and the permitted starting residual is at least $10^{-5}\alpha/(\sqrt6+\delta)>1.97\cdot10^{-6}$. This exceeds the preceding estimate. On every contained Euler segment the residual norm contracts by at least the factor $1-d\alpha$ in the sense $\|r^+\|\le(1-d\alpha)\|r\|$. Summing the update lengths keeps every later segment inside the ball, as proved in the linked attraction estimate. All transfers to width-first population loss are at fixed finite step counts, using strict bounds on the finitely many moments needed for the prefix (or inequalities holding with probability tending to one). No assertion here lets the step count depend on width.

## Which estimates the experiments support

On two full Gaussian quadrature recursions, the maximum measured one-step residual factor from 24 through 95 was respectively 0.80942 and 0.81042 rounded up. Even the absolute Taylor estimate gave a maximum factor below 0.811 on both paths. Across these paths and nodes the minimum tangent eigenvalue exceeded 1.263, the maximum was below 5.116, and the directional curvature quantity never exceeded 1.375. The largest discrepancy between directly computing the readout residual and evolving it multiplicatively was below $1.8\cdot10^{-14}$. The smallest product-of-factors allowance on a *normalized response error*, when centered at the observed factors across the 72 nodes, was 0.183. The proof above uses broader geometric conditions instead of the observed product. None of the quadrature measures gives a deterministic integration error bound for those conditions. The normalized implementation omitted numerical projection residuals below its relative 1e-12 threshold; omitted queries retained the known opposite projection.

The independently parametrized [ordinary Gaussian replay](observable-transfer.md) gave step-96 operator bounds below 10.14 and readout bounds below 25.14 by finite history summation, and measured zero mass beyond the tail cutoff on these designs. A Gaussian tail estimate is still required in the actual population. Reproduction from the checkout root uses the same output directory as the ordinary replay (the driver reads its JSON for comparison), with fresh output filenames:
~~~sh
study=studies/coarse-euler-response-geometry
out=data/generated/coarse-euler-response-geometry
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/normalized_suffix.py" "$out/normalized-curvature-8192.json" 13
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/normalized_suffix.py" "$out/normalized-curvature-16384.json" 14
~~~
[Source](normalized_suffix.py) and [larger quadrature design](../../data/generated/coarse-euler-response-geometry/normalized-curvature-16384.json).
