# First-layer cancellation required for a positive-loss plateau

## Experiment fixed before evaluation

Use the exact three-block dense update, with labels s(3,4,-5), s=1,4, effective steps 0.15/s² and 0.075/s², widths 256 and 512, and initialization seed 83 in the study's width-specific seed scheme. Stop each path at time 30 or relative residual norm 1e-7. Beginning at the first entrance below 1% loss, measure the least distance of the convex hull of the three residual-signed lower features from zero, the smallest full lower feature singular value, the worst change in signed hull distance between consecutive states with identical signs, and the extrema of the prediction–residual alignment and sufficient-decrease ratio. Check the hull distance by its projection inequalities, and check the gradient energy identity against the parameter increments on the first update. Positive lower distances on the recorded prefixes motivate proofs of persistence. A substantial decline or loss of the conjectured monotonicity is reported. Run all eight trajectories once, with a separate small deterministic verification of the hull geometry.

## A quantitative obstruction to a stall

Use the original input columns of $X$ and target $y=s(3,4,-5)^\top$.
At width $n$ write $Q=\tanh(AX)$, $V=\tanh(WQ)$, $F=V^\top w/n$,
$r=y-F$. A subscript $n$ on a vector norm means RMS and $\mathbb E_n$ means a row average. All three blocks are trained. Use the Euclidean parameter
$\theta=(A/\sqrt n,W,w/\sqrt n)$ (Frobenius norm on matrices).
Then $J=\partial F/\partial\theta$ and the update is $\theta^+=\theta+dJ^\top r$, where $d=2h/3$. For a unit output direction $u$ let
\[
 \kappa(u)=\min_{p_a\ge0,\,\sum p_a=1}
     \left\|\sum_{a:u_a\ne0}p_a\operatorname{sign}(u_a)Q_{:a}\right\|_n ,
 \qquad p_a=0 \text{ if } u_a=0.
\]
This is an ordinary distance in the three-by-three lower feature Gram metric. Define
$m(F)=\min(\min_a |F_a|,\min_{a<b}||F_a|-|F_b||)$ and $g=\|J^\top u\|$.
For **every** network state, without bounds on any weights, setting $\tau=1/8$ gives
\[
 \tau m(F)\,\kappa(u)\ \le\
       (2\|w\|_n\kappa(u)+3)g.                                      \tag{1}
\]
All its terms can be evaluated at any fixed finite population program: the full squared gradient is a sum of products of forward/backward moments. Thus (1) also holds after the fixed-step width limit. For sign changes exactly at zero, derive the inequality directly in the limiting row spaces (or test fixed $u$ before taking the limit). No uniform approximation in the number of steps is required.

**Proof.** On every upper row replace $v\in[-1,1]^3$ by its corner $t$, choosing either sign at a zero. Put $a=\sum_i|u_i|\mathbb E_n[|w|(1-v_i^2)]$. Then
\[
 \mathbb E_n[|w||t\cdot u|]\le\|w\|_n\|Vu\|_n+a
\]
because $|t_i-v_i|\le 1-v_i^2$. Call a corner good if $|t\cdot u|<\tau$. When there are good corners at least two coordinates of $u$ have magnitude at least $\tau$: otherwise the largest has magnitude at least $\sqrt{1-2\tau^2}>3\tau$. Fix any two such coordinates $i,j$. Every good corner has the same relative sign $t_it_j$. Indeed, two cube corners in dimension three can, after reversing one of them if necessary, be made to differ in at most one coordinate. If both are good that coordinate has $|u_l|<\tau$, by subtraction. Choose $b\in\{-1,1\}$ to be the common relative sign. On good rows $t_i-bt_j=0$, and bad rows have total absolute readout mass at most $(\|w\|_n\|Vu\|_n+a)/\tau$. Replacing $v_i,v_j$ by $t_i,t_j$ costs at most $a/\tau$ in the output difference. Consequently
\[
 \tau m(F)\le \tau |F_i-bF_j|
          \le 2\|w\|_n\|Vu\|_n+3a.
\]
With no good corners the same bound follows from $|F_i|\le\mathbb E_n|w|$. The readout gradient has norm $\|Vu\|_n\le g$. For each upper row the middle-layer gradient uses the lower-space vector $\sum_i u_i(1-v_i^2)Q_{:i}$. Its RMS norm is at least $\kappa(u)\sum_i |u_i|(1-v_i^2)$ by convexity and normalization. Squaring, weighting by $w^2$ and averaging gives the squared middle gradient norm (or a lower bound on it), hence $\kappa(u)a\le g$. Multiplying the corner bound by $\kappa(u)$ proves (1).

## Finite blocks of an actual Euler trajectory

Here is the obstruction in the same order of limits as the conjecture. It uses one additional condition on the actual loss change. Take any finite block of $N$ steps of constant effective size $d$. Suppose throughout it the loss obeys
\[
 \|r_j\|^2-\|r_{j+1}\|^2\ge c d\|J_j^\top r_j\|^2
\]
for one $c>0$. Suppose its initial loss fraction is $\rho<0.01$ and $\|r_j\|\ge e>0$ before every update. Number the block from zero. On the whole block $m(F_j)\ge m_*=s(1-10\sqrt\rho)>0$. Indeed the initial target magnitude gaps are at least $s$, and a pair gap changes by at most $\sqrt2\|r_j\|$. Individual magnitudes start at or above $3s$. Set $E=\|r_0\|^2/c$, $H=1+\|w_0\|_n$. The loss inequality gives $\sum_j d\|J_j^\top r_j\|^2\le E$. By Cauchy–Schwarz on the actual readout updates,
$1+\|w_j\|_n\le H+\sqrt{jd E}$. Put
\[
 S_N=\sum_{j=0}^{N-1}\frac{d}{(H+\sqrt{jd E})^2},
 \qquad q=\frac{\sqrt E}{e\sqrt{S_N}} .
\]
Write $H_j=H+\sqrt{jdE}$. At some index $j<N$ the norm $g_j=\|J_j^\top (r_j/\|r_j\|)\|$ satisfies $H_j g_j\le q$. Otherwise the weighted sum contradicts the energy bound. Whenever $2q<\tau m_*$, (1) gives at that same index
\[
 H_j\kappa(r_j/\|r_j\|)\le \frac{3q}{\tau m_*-2q}.    \tag{2}
\]
At the same index $|F_j\cdot r_j|/\|r_j\|\le q$ by the readout gradient. In fact $S_N\ge (2E)^{-1}\log(1+Nd E/H^2)$ since $(H+\sqrt{tE})^2\le2(H^2+tE)$ and the sum dominates its integral. This supplies an explicit constraint on every sufficiently long **finite** positive-loss block, uniform in the mesh when the stated bounds are uniform. A plateau with sufficient decrease therefore forces the signed distance to become small even after multiplication by one plus the readout RMS. Pointwise strict positivity of the lower Gram at every finite step cannot by itself defeat (2).


There is a stronger frequency conclusion. For any $b>0$, let $I_b$ consist of the indices with $H_j\kappa(r_j/\|r_j\|)\ge b$. At every such index (1) gives $g_j\ge \tau m_* b/[(2b+3)H_j]$. Summing the energy yields the finite-program inequality
\[
 \sum_{j\in I_b}\frac d{H_j^2}
 \le \frac{E}{e^2}
       \left(\frac{2b+3}{\tau m_* b}\right)^2 .                         \tag{3}
\]
The analogous sum over indices with $|F_j\cdot r_j|/\|r_j\|\ge a$ is at most $E/(e^2a^2)$, directly from the readout gradient. Both bounds are independent of the duration of the block. On a hypothetical plateau, $H_j$ grows on the order of the square root of elapsed time. Thus times with signed lower distance above even $b/H_j$ have a bounded sum of $d/H_j^2$, whereas the sum over **all** times diverges logarithmically. In particular infinitely many isolated degeneracies cannot sustain a plateau if feature separation recovers for a fixed fraction of each of infinitely many disjoint doubled-time intervals. The same argument works if the two conditions (radial alignment or signed separation) alternate across those intervals. The proof only uses the energy budget, the positive residual floor and the output margin; a direct bound on cumulative gradient energy with oscillating predictions in that chamber suffices as well.

For these data there is one further restriction on the relevant sign orthants. If the residual signs coincide on their support with the target signs or their reversal, $|F_j\cdot r_j|/\|r_j\|\ge \min_i|F_{j,i}|$. When $q$ is smaller, the signs at the index in (2) must instead be realizable (on active inputs) by a single homogeneous linear separator in input space. The three lines perpendicular to the inputs have exactly six sectors; $x_3=(3x_1+4x_2)/5$ excludes just $(+,+,-)$ and its opposite from the eight strict sign patterns. The Gaussian survival problem at a stall thus concerns only sign patterns realizable by a homogeneous linear separator on the original inputs, regardless of residual sign changes elsewhere.

The loss inequality and uniform exclusion of (2) on the initialized population trajectory have not been proved for every later step. As a purely static test, distinct output magnitudes alone cannot enforce a lower hull distance. For example repeat the same lower row $(1,2)$ in every neuron. Its three features are positive with distinct magnitudes. Any residual with both signs has hull distance zero. A fully connected middle matrix can realize upper rows $\tanh(tq)$ for any $t$, where $q$ is that common lower profile. These rows span three dimensions: otherwise a nonzero linear relation in $t$ would annihilate its first, third and fifth Taylor coefficients, contradicting the Vandermonde determinant in the three distinct $q_i^2$. Three such rows and learned readout coefficients therefore realize any prescribed nearby prediction. The lower-hull estimate describes a necessary cancellation at a stall. A cancellation alone does not diagnose one.

## Measured trajectories

All eight paths reached the stopping accuracy before time 30. Over the recorded part of both unit-scale meshes and widths the signed distance was at least 0.2504, and over both scale-four meshes and widths it was at least 0.4996. The smallest measured sufficient-decrease ratio was 1.7572 and the smallest signed alignment $F\cdot r/(\|y\|\|r\|)$ was 0.4647. At unit scale every recorded residual had signs $(+,+,-)$. At scale four they had signs $(-,+,-)$ or $(-,-,-)$. The signed distance sometimes **decreased even with fixed signs** at scale four (largest one-step decline about $2.56\cdot10^{-5}$). A monotone signed distance would be an incorrect induction target for these finite-width trajectories.

Source [signed_hull.py](signed_hull.py) and [all trajectories](../../data/generated/coarse-euler-response-geometry/signed-hull.json). From the checkout root run the script with two BLAS threads, Python option -B and a fresh output filename. The stored values are float64 measurements. A finite set of widths or finite blocks cannot verify a population lower bound on every later block.
