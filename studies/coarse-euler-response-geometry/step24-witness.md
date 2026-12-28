# Conditional Gaussian error at the one-percent entry test

The population prediction at step 24 still lacks a certified radius of 0.478.
The entire last hidden update can be evaluated without normalizing a new
Gaussian direction. Both three-component innovations at this update reduce
to scalar Gaussian convolutions. For the last forward convolution alone,
a 130-cell rule has Euclidean error below 0.0281 uniformly in the prefix.
Earlier adaptive omissions present a different problem. On the prescribed
quadrature design one rule with small local errors missed the terminal
prediction by 1.716. On both archived designs a readout-energy comparison retained enough
of this cancellation to bound the six-query discrepancy below 0.434.
The signed comparison admits a three-component tolerance of 0.119 at
each node. For the direct endpoint criterion the first four nodes are
now certified, with third-node defect below 0.098194.

## Design fixed before evaluation

Use the original initial Gaussian weights, zero readout, unit labels
$y=(3,4,-5)^\top$, effective step $d=3/20$, and 24 simultaneous updates.
The target is a Euclidean enclosure of radius 0.478 about the archived
65,536-point prediction. In a second calculation use the archived
32,768-point scramble (seeds 18017/18018) and its same Gaussian coordinate
order. Compare six designs on those points. Reproduce the full program,
keep only the three initial forward queries, keep those three plus the first
three backward queries, use that same six-query conditioning and multiply
the remaining random matrix by one half, and run two adaptive
conditional-mean designs. The latter admit a whole three-column block
if any column's projection residual exceeds 0.1 or 0.3 respectively
times the larger of one and the column RMS. Always admit the initial
forward block. On omission retain every term fixed by the two query
histories. All models retain the full trained middle-matrix increments.

Measure the distance of each endpoint from the full-design prediction,
both retained ranks, and the signed local change produced by restoring
one omitted block's Gaussian variation before a tanh. At the top record
all three output components. At the bottom record the cross moment of
the current activation with the next first-layer activation. Use
one-dimensional Gaussian quadrature of orders 16 and 32 for these local
marginals. Require full-design agreement with the archived output to
$10^{-8}$, orthogonality and adjoint defects below $10^{-8}$, and
order agreement to $10^{-5}$ for the signed corrections. A failure of
the last check flags only the affected signed correction. An endpoint
distance exceeding 0.478 disfavors that truncation as a center at this
precision. A smaller distance makes it a candidate only. Repeat the
software calculation without changing inputs. Stop after these six designs
and their repeat. A proof requires a deterministic integration and
truncation error enclosure, including the feedback after each omission.

## The conditioned matrix and its signed response

Write $X=[e_1,e_2,(3/5,4/5)^\top]$, $f=\tanh$ and use row vectors for
hidden activations. At width $n$, let $q_k=f(A_kX)$, $h_k=W_kq_k$,
$v_k=f(h_k)$ and $F_k=v_k^\top w_k/n$. Initially $A_0$ has independent
standard normal entries, $W_0$ has independent $N(0,1/n)$ entries independent
of $A_0$, and $w_0=0$. In the population formulas below, the same letters
$q_k,h_k,v_k$ denote one row. Products of components inside a row are
entrywise, and an expectation replaces an average over rows. Set
$r_k=y-F_k$ and $b_k=w_k r_k^\top\odot f'(h_k)$. Thus $F_k=\mathbb E[w_kv_k^\top]$
in the population. The rank increments in the trained matrix are kept
exactly by adding $d\sum_{i<k}b_i\mathbb E[q_i^\top q_k]$ to the forward
$W_0$ query and $d\sum_{i<k}q_i\mathbb E[b_i^\top b_k]$ to the transpose
$W_0^\top$ query.

Use the normalized Euclidean inner products at finite width and the
$L^2$ inner product of rows at infinite width. Let $P,Q$ project onto the
spans of the already revealed forward inputs and transpose inputs,
respectively. The finite conditional mean of $W_0$, given the vectors
and their revealed images, is
\[
 \overline W=W_0P+QW_0(I-P).
\]
Indeed both terms are known, the first from the forward images and the
second by adjointness, and the remaining block has conditional law
$(I-Q)G(I-P)$ for an independent matrix $G$ with independent $N(0,1/n)$
entries. Sequential adaptive queries preserve this identity by splitting
a conditionally independent Gaussian block along a known direction at
each revelation. Replacing a query by this conditional mean discloses
nothing. This explains why a dropped query should still use its
projection onto the opposite space. At fixed history length the fresh
Gaussian row variance for a scalar input $x$ is $\|(I-P)x\|_2^2$ in the
population, by the conditioning argument in [the history derivation](tp_history.md).

There is an alternative exact expression which eliminates normalization of
new directions at *every* population step. Generate source and target rows
on separate probability spaces. Let $a\sim N(0,I_2)$ on the source space.
Use centered, jointly Gaussian rows $\xi_k$ on the source space,
independent of $a$, and $\eta_k$ on the target space. Within each history
their covariances are specified recursively by
\[
 \mathbb E[\xi_i^\top\xi_k]=\mathbb E[b_i^\top b_k],\qquad
 \mathbb E[\eta_i^\top\eta_k]=\mathbb E[q_i^\top q_k].
\]
A Gaussian block may be singular. Set $p_0=aX$, $w_0=0$, and for
$q_k=f(p_k)$ evaluate
\[
\begin{aligned}
 h_k &= \eta_k+\sum_{i<k} b_i
       \{\mathbb E[D_{\xi_i}q_k]+d\,\mathbb E[q_i^\top q_k]\},\\
 v_k&=f(h_k),\qquad F_k=\mathbb E[w_kv_k^\top],\\
 u_k &= \xi_k+\sum_{i\le k}q_i\mathbb E[D_{\eta_i}b_k]
             +d\sum_{i<k}q_i\mathbb E[b_i^\top b_k],\\
 p_{k+1}&=p_k+d\{f'(p_k)\odot u_k\}X^\top X,\qquad
 w_{k+1}=w_k+d v_k r_k .
\end{aligned}
\]
Here $D_z x$ is the three-by-three matrix with entries $\partial x_j/\partial z_m$
in row $m$, column $j$. Differentiate the row recursion with respect to
that Gaussian input at fixed deterministic moment coefficients. In particular
the derivative in $u_k$ includes the dependence of $b_k$ on the current
$\eta_k$. Construction in chronological order first determines $q_k$,
then the extended $\eta$ law and $b_k$, then the extended $\xi$ law.
Changing a square root used to represent a Gaussian covariance leaves
the integrals unchanged.

To verify the formulas, consider one scalar forward query $x$. From the
orthogonal-direction construction, the fresh normals on the target space
define a Gaussian linear map on the span of revealed forward queries.
It sends an orthonormal system to independent standard normals. For
a forward column $q_{i,j}$ its Gaussian image is $\eta_{i,j}$. Likewise
the source Gaussian linear map on transpose queries sends $b_{i,j}$ to
$\xi_{i,j}$. Let $e$ be a new normalized forward direction orthogonal
to all earlier forward columns. Let $g$ be an old normalized transpose
direction with Gaussian image $Z_g$. By induction its stored full image
is $Z_g$ plus a linear combination of earlier forward columns, so its
inner product with $e$ is $\mathbb E[Z_g e]$. Gaussian integration by
parts gives
\[
 \mathbb E[Z_g e]
   =\sum_{i,j}\langle g,b_{i,j}\rangle
                       \mathbb E[\partial e/\partial \xi_{i,j}] .
\]
Only preceding transpose columns occur. Multiplying by the old
orthonormal $g$'s and summing reconstructs the combination of those
$b_{i,j}$, by orthogonal projection onto their span. The fresh
independent Gaussian contributes the Gaussian image of $e$. Linearity
and the old query identities then give the stated response for $x$.
The transpose argument interchanges the two spaces and includes the
already observed forward columns at the current step. If an input
residual vanishes almost surely its Gaussian image is zero and its
derivative contribution contracted with the old columns is zero by the
same integration-by-parts identity. Thus even an off-support extension
of a derivative cannot affect that contracted term. All the integrations
by parts can be performed on finitely many independent normals after
factoring their joint covariance. At fixed step the row functions
and each required derivative have polynomial growth, inductively by
bounded derivatives of $\tanh$ and the finite updates. These facts
justify integration and apply also to singular Gaussian laws.

This representation gives the signed drift due to reusing the same
matrix across the two directions. A covariance approximation also
affects these derivative expectations. Its accuracy at the output
cannot be deduced from a bound on the next scalar Gaussian smoothing
error.

## Scalar formulas for the entire last update

There is a simpler calculation when the prefix has been evaluated
in the original orthogonal history. Stop just after the forward call
at step $k=K-1$, with $K=24$. Let $a_\ell,s_\ell$ be the old orthonormal
source queries and their target images, and $g_m,t_m$ the old
orthonormal target queries and their source images. The forward
projection is $P$ onto the $a_\ell$ and the transpose projection is
$Q$ onto the $g_m$. Thus columns of $q_i$ for $i\le k$ are in the
range of $P$, while $b_k$ has yet to be queried. Set $B=(I-Q)b_k$
and $D=\mathbb E[B^\top B]$.

Let $\bar u_k$ be the transpose conditional-mean response on $b_k$
plus the exact trained-matrix increments. By the block conditioning formula
$u_k=\bar u_k+\zeta$ where $\zeta\sim N(0,D)$ is independent of the
earlier source variables. For each output $j$ set
\[
  (\ell_j)_i=f'(p_{k,i})(X^\top X)_{ij},\qquad
  m_j=p_{k,j}+d\bar u_k\ell_j,\qquad
  \sigma_j^2=d^2\ell_j^\top D\ell_j .
\]
The next activation is $q_{K,j}=f(m_j+d\zeta\ell_j)$. With $Z$ a
scalar standard normal define, conditional on the old source variables,
\[
   M_j=\mathbb E_Z f(m_j+\sigma_j Z),\qquad
   H_j=\mathbb E_Z f'(m_j+\sigma_j Z).
\]
Set $c_{\ell j}=\mathbb E[a_\ell M_j]$ and
$M_j^\perp=M_j-\sum_\ell a_\ell c_{\ell j}$. The fresh forward
variance and trained conditional mean for the last preactivation are
\[
\begin{aligned}
 \rho_j^2 &= 1-\mathbb E[H_j]-\sum_\ell c_{\ell j}^2,\\
 \mu_j &=
 \sum_\ell s_\ell c_{\ell j}
 +\sum_m g_m\,\mathbb E[t_m M_j^\perp]
 + dB\,\mathbb E[\ell_jH_j]
 + d\sum_{i<K} b_i\,\mathbb E[q_i^\top M_j] .
\end{aligned}
\]
Indeed $f^2=1-f'$ gives the first line as the squared forward
projection residual. On revealing $B$ the newly determined term in
the conditional mean is $B D^\dagger\mathbb E[\zeta^\top q_{K,j}]$.
Here $D^\dagger$ denotes the Moore–Penrose inverse. The earlier
forward-span terms in the transpose image are orthogonal to the
forward residual. The source Gaussian is centered and independent of
all earlier source variables. Gaussian integration by parts gives
$\mathbb E[\zeta^\top q_{K,j}]=dD\,\mathbb E[\ell_jH_j]$.
Since $\ker D$ consists exactly of linear combinations annihilated by
$B$, one has $BD^\dagger D=B$ even for singular $D$. This removes
the inverse in the formula used for evaluation. The last readout
$w_K=w_k+dv_k r_k$ is already known on the target space. Therefore
\[
 F_{K,j}=\mathbb E\big[w_K\,\mathbb E_Z f(\mu_j+\rho_j Z)\big].
\]
Correlations between the three final scalar normals need never be
integrated jointly. The formula still requires the full distribution
and moments of the prefix.

For a uniform numerical bound on the **outermost scalar convolution**,
partition $[-8,8]$ into 128 bins of width $1/8$ and use the two
tails as additional bins. Replace $Z$ in each bin by its conditional
mean, using the exact Gaussian mass as weight. Taylor's theorem and
$\|f''\|_\infty/2=2/(3\sqrt3)$ bound the error by
$2\rho_j^2\,\mathbb E[(Z-\mathbb E[Z\mid{\rm bin}])^2]/(3\sqrt3)$.
In the interior the conditional variance is at most $1/256$ by the
squared half-width bound about the midpoint. Outside, the sum of
mass-weighted variances is at most $\mathbb E[Z^2\mathbf1_{|Z|>8}]$,
which by integration by parts is bounded by
$2(8+1/8)e^{-32}/\sqrt{2\pi}$. Also $\rho_j^2\le1$ because $|q_{K,j}|\le1$.
Writing $V_k r=v_k r$ for the map from a three-component column to
the target $L^2$ space, its operator norm is at most $\sqrt3$.
Expansion of the squared readout norm gives
\[
 \|w_{k+1}\|_2^2-\|w_k\|_2^2
 \le d\{2y^\top r_k-(2-3d)\|r_k\|^2\}
 \le d\|y\|^2/(2-3d).
\]
Thus $\mathbb E|w_{24}|\le\sqrt{24d\,50/(2-3d)}<10.777$.
The absolute Euclidean error from this 130-cell replacement, with all
prefix quantities and bin parameters exact, is below **0.0281**.
This is a deterministic bound on one explicitly eliminated integration.
No prefix cubature or rounding error is included in this amount.

## What a six-query certificate would need

There is an exact way to measure the remaining discrepancy without
charging the norm of every discarded innovation. At finite width reveal
$W_0q_0$ and $W_0^\top b_1$, three columns apiece. The initial forward
block is reused at step 1 and $b_0=0$, so the six observations are
unaffected by replacing $W_0$ by
\[
 W(t)=\overline W+\sqrt t\,(I-Q)G(I-P),\qquad 0\le t\le1 .
\]
In this formula $P,Q$ and $\overline W$ are frozen after the six
observations. At $t=1$ the conditional law is the original one.
At $t=0$ one trains with the exact conditional-mean initial matrix,
still applying every subsequent middle-layer gradient increment.
The row recursion at $t=0$ uses only five independent Gaussian source
coordinates (two initial and three backward) and three Gaussian target
coordinates throughout.

For fixed $A_0$ write $\mathcal F_n(W)$ for the three-component terminal
prediction after training from initial middle matrix $W$. Let $e_i$ be
the $i$th coordinate column of $\mathbb R^n$, and put
$U_{ij}=(I-Q)e_i e_j^\top(I-P)$. Differentiating the conditional Gaussian
expectation and integrating by parts on each entry of $G$ gives
\[
 \mathbb E[\mathcal F_n(W(1))-\mathcal F_n(W(0))]
 =
 \int_0^1 \frac{1}{2n}\sum_{i,j=1}^n
    \mathbb E\!\left[D^2\mathcal F_n(W(t))[U_{ij},U_{ij}]\right]\,dt .
\]
The expectation includes the transcript. For $t>0$ the derivative of a
conditional expectation has factor $1/(2\sqrt t)$ times one centered
Gaussian entry. Integration by parts contributes $\sqrt t/n$, producing
the displayed coefficient. Bounded derivatives of $f$ and finitely
many updates imply polynomial growth of the required derivatives at fixed
$n$, justifying differentiation and the limit at $t=0$. Equivalently the
conditional expected prediction is even in the amplitude $\sqrt t$ of the
unrevealed block. The signed sum contains the full effect of future training.
The fixed finite-horizon convergence in the history argument applies to
both endpoints; predictions are bounded uniformly in width at fixed horizon
by the readout norm estimate. Their expectations therefore converge.
No exchange of a Hessian with the width limit is required in using a
limsup bound on the displayed integral.

For example, let $c=(2.96390843,3.93915613,-4.77073162)^\top$ be the
rounded numerical six-query prediction. Its distance to the archived
65,536-point center is below 0.01175. It suffices to enclose the
five-/three-dimensional conditional-mean prediction within 0.016 of
$c$ and to bound the limsup of the norm of the displayed signed integral
by 0.450. The allowances sum to less than 0.478. These are concrete
sufficient tolerances. Neither has been certified in this calculation.

## Results of restoring and omitting variations

| Design | Forward/transpose queries retained | $L_{24}/L_0$ | Euclidean difference to full calculation | Largest difference over steps 0–24 |
|---|---:|---:|---:|---:|
| Full | 72/69 | 0.001026 | $<2\times10^{-15}$ | $<3\times10^{-15}$ |
| Initial forward only | 3/0 | 0.001934 | 0.08739 | 0.81843 |
| Six-query conditional mean | 3/3 | 0.001151 | 0.01357 | 0.13903 |
| Six-query prefix, half remaining amplitude | 72/69 | 0.001121 | 0.01037 | 0.11909 |
| Adaptive threshold 0.1 | 48/57 | 0.070865 | 1.71576 | 5.97182 |
| Adaptive threshold 0.3 | 6/12 | 0.001127 | 0.01098 | 0.19799 |

All rows use the same 32,768 points in each neuron space.
The half-amplitude row uses $t=1/4$ in the interpolation. Its output
minus the six-query value is $(-0.000084,-0.000940,-0.003599)$.
The full-minus-six difference is $(0.002573,0.002064,-0.013160)$.
One intermediate amplitude supplies no bound on the signed integral.
All orthogonality and adjoint defects were below $10^{-15}$.
The full endpoint agrees with the archived same-design endpoint to
$2\times10^{-15}$. Both fresh executions produced byte-identical JSON.

For a dropped forward block at node $k$ the local restoration statistic is
\[
 \mathbb E[w_k\{\mathbb E_Z f(h_{k,j}+\rho_j Z)-f(h_{k,j})\}],
\]
where all state variables are held at the auxiliary values and the
variance is computed from the unqueried projection residual. For a
dropped backward block the corresponding cross moment is
$\mathbb E[q_k^\top(M-f(m))]$, with the three columns formed using
the scalar conditional backward means and variances above. These
give signed one-call corrections to particular moments of an auxiliary
state. Quadrature orders 16 and 32 differed by at most
$2.6\times10^{-11}$ in any component.

At threshold 0.1 the sum of the Euclidean norms of the eight local
forward corrections was only 0.01532. The sum of the Frobenius norms
of the four local backward cross-moment corrections was 0.000220.
Yet the endpoint difference was 1.716, with a peak of 5.972 at step
16. Recomputing each prefix's changing spans makes the two threshold
rules different trajectories, so there is no monotonicity claim.
On the six-query trajectory the last local forward correction was
$(-0.1892,-0.1686,0.1237)$, of norm 0.282, while the full endpoint
was only 0.01357 away. The two comparisons exhibit both substantial
feedback and cancellation in these sampled calculations. A bound
obtained by adding only the measured local means fails even as a
numerical estimate for the threshold-0.1 trajectory. The auxiliary
designs have one scramble each. These discrepancies and their signs
have no deterministic integration error bars.

The missing bound is the effect of the omitted matrix on subsequent
queries, including their transpose responses and trained rank increments.
The exact integrated Hessian expression gives one way to enclose that
effect for the smallest accurate center. The scalar endpoint integration
and the full response recursion above reduce algebraic and conditioning
obstacles. The one-percent population entry claim remains open.

The [program](step24_witness.py) records signed components, covariances
and node predictions in the [first run](../../data/generated/coarse-euler-response-geometry/step24-witness-a)
and [repeat](../../data/generated/coarse-euler-response-geometry/step24-witness-b).
From the checkout root use a fresh directory each time.

~~~sh
study=studies/coarse-euler-response-geometry
out=data/generated/coarse-euler-response-geometry
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/step24_witness.py" "$out/step24-witness-a"
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/step24_witness.py" "$out/step24-witness-b"
diff -qr "$out/step24-witness-a" "$out/step24-witness-b"
~~~

## A posteriori readout comparison fixed before its evaluation

Compare the full and six-query trajectories at fixed $K=24,d=0.15$,
using the two archived 32,768- and 65,536-point Gaussian designs. Use
their shared prefix and coordinate stream separately within each design.
The two endpoints, an intermediate amplitude, and the poor performance
of a local-only error bound motivated this follow-up. Compute three
mathematical upper bounds on the full-minus-six output discrepancy:
an unsigned direct endpoint average, the readout-energy bound driven
by the signed cross-time Gram differences, and the sum of norms of
those signed differences after applying the exact readout propagators.
Compute also the sum obtained by taking absolute values inside the Gram
row averages prior to propagation. A bound below 0.450 on both designs
qualifies it for a deterministic enclosure. A bound above 0.450 on
both designs rejects that expression on the design measures. Mixed
results are inconclusive. Require agreement with the corresponding
archived full predictions to $10^{-8}$, identical anchor rows to
$10^{-10}$, and reconstruction of the exact signed endpoint difference
from the propagators to $10^{-9}$. Repeat the two paired evaluations
once and stop.

### A comparison inequality for the entire propagated error

Use superscripts $1,0$ for the original and six-query models. In either
model let $V_i$ map a column $x\in\mathbb R^3$ to the target scalar row
$v_i x\in L^2$. Its adjoint acts by $V_i^*w=\mathbb E[v_i^\top w]$.
Write $G_{ki}=V_k^*V_i$, $r_i=y-F_i$, and restore the model superscript
when needed. Unrolling the exact readout in each model gives
$F_k=d\sum_{i<k}G_{ki} r_i$. Hence the exact signed prediction difference
$e_k=F^1_k-F^0_k$ obeys
\[
 \Delta_k=d\sum_{i<k}(G^1_{ki}-G^0_{ki})r_i^0,\qquad
 e_k=\Delta_k-d\sum_{i<k}G^1_{ki}e_i .
\]
Thus $\Delta_k$ is the **difference in outputs produced by running the two
readouts with the same six-query residuals**. The two models can have different
probability spaces. Only their deterministic three-by-three Grams are
compared.

For the next estimates write $V_i=V_i^1$ and
$\beta=\max_{i<K}\|V_i\|_{\rm op}^2$, $\beta_K=\|V_K\|_{\rm op}^2$.
Set $z_k=-d\sum_{i<k}V_i e_i$, so $e_k=\Delta_k+V_k^*z_k$.
Squaring $z_{k+1}=z_k-dV_k e_k$ gives
\[
 \|z_{k+1}\|^2-\|z_k\|^2
 \le d\{2\Delta_k^\top e_k-(2-d\beta)\|e_k\|^2\}
 \le d\,\|\Delta_k\|^2/(2-d\beta).
\]
For $d=0.15$ both $\beta,\beta_K\le3$ because the three feature
columns each have norm at most one. Two valid population upper bounds
on the full six-query discrepancy are therefore
\[
 \|e_K\|\le \|\Delta_K\|
       +\sqrt{\frac{\beta_K}{2-d\beta}}
                        \left(d\sum_{i<K}\|\Delta_i\|^2\right)^{1/2}
\]
and
\[
 \|e_K\|\le \|\Delta_K\|+d\sum_{i<K}\|H_i \Delta_i\|,\quad
 H_i=V_K^*(I-dV_{K-1}V_{K-1}^*)\cdots
                   (I-dV_{i+1}V_{i+1}^*)V_i .
\]
Indeed $z_{i+1}=(I-dV_iV_i^*)z_i-dV_i \Delta_i$, whence the exact signed
formula is $e_K=\Delta_K-d\sum H_i \Delta_i$. The proof compares full training in
both models and bypasses derivatives of their trained features. The
remaining inputs are signed cross-time feature integrals on those two
training paths.

For the 32,768- and 65,536-point designs, respectively, the bounds were
as follows.

| Quantity | 32,768 | 65,536 |
|---|---:|---:|
| Measured $\|e_{24}\|$ | 0.01357 | 0.01144 |
| Norm of the componentwise mean absolute endpoint row difference | 2.45274 | 2.45022 |
| $\|\Delta_{24}\|$ | 0.20056 | 0.18983 |
| $(d\sum_{i<24}\|\Delta_i\|^2)^{1/2}$ | 0.27264 | 0.26354 |
| $\max(\beta,\beta_K)$ | 1.32040 | 1.31687 |
| Energy bound with universal $\beta=\beta_K=3$ | 0.57986 | 0.55646 |
| Energy bound with measured Gram norms | 0.43391 | 0.41505 |
| Sum of propagated signed defect norms | 0.39009 | 0.37072 |
| Same propagation with absolute values inside each Gram row average | 4.85389 | 4.84190 |

In the final row, take the componentwise absolute value of each
row contribution to $(G_{ki}^1-G_{ki}^0)r_i^0$ before averaging and
summing over $i$. If the resulting upper vector is $a_k$, use
$\|a_K\|+d\sum_{i<K}\||H_i|a_i\|$, with entrywise absolute values on
$H_i$. This valid majorant exceeds the allowable discrepancy by a factor
above ten in both design measures. The two signed bounds passed the
predeclared cutoff. Reconstructing the signed endpoint gave errors below
$2.8\times10^{-14}$, the shared anchors agreed exactly, and the full
predictions matched their archived counterparts within $1.5\times10^{-14}$
throughout. Fresh repeats were byte-identical. These checks pertain to
the design measures. Their numerical upper bounds have no certified
extension to the Gaussian laws.

In particular the three **sufficient population inequalities**
$\|\Delta_{24}\|\le0.205$, $(d\sum_{i<24}\|\Delta_i\|^2)^{1/2}\le0.280$, and
$\max(\beta,\beta_K)\le1.34$ would imply $\|e_{24}\|<0.447$ directly.
The smaller margins on these targets motivated a second formulation with
explicitly rounded reference data.

### A single signed three-vector per step with a 0.119 allowance

Fix a rational reference sequence $\bar e_k$ by dividing the following
integer triples, in step order 0 through 24, by $10^4$. They are the
32,768-point full-minus-six output differences rounded componentwise.
Their mathematical use requires no statistical accuracy assumption.
\[
\begin{gathered}
 (0,0,0),(0,0,0),(0,0,0),(0,0,0),(2,3,-6),\\
 (12,16,-24),(41,52,-69),(104,122,-156),(218,244,-300),\\
 (380,422,-505),(576,631,-724),(745,753,-898),(794,713,-769),\\
 (539,140,-465),(320,251,-259),(371,572,-1036),(590,817,-957),\\
 (455,555,-808),(319,386,-624),(209,256,-482),(135,164,-371),\\
 (87,102,-285),(57,61,-220),(38,36,-170),(26,21,-132).
\end{gathered}
\]
Define the population defect
\[
 c_k=d\sum_{i<k}\{G^1_{ki}(r_i^0-\bar e_i)-G^0_{ki}r_i^0\}
                                     -\bar e_k .
\]
Then $e-\bar e$ satisfies the same Volterra equation as $e$, with
forcing $c$ in place of $\Delta$. Thus
\[
 \|e_{24}\|\le\|\bar e_{24}\|+
 \left(1+\sqrt{3Kd/(2-3d)}\right)\max_{k\le K}\|c_k\|
 < 0.0137+3.640\max_{k\le K}\|c_k\| .
\]
Consequently **$\max_k\|c_k\|\le0.119$ suffices** for the actual
discrepancy to be strictly below 0.447. This allowance uses only the
universal bound on the feature columns. It does not rely on accuracy of
a sampled Gram eigenvalue or an interpolation derivative.

To illustrate the absolute precision involved, let $\widehat G_{ki}$
be any fixed finite-precision reference Grams for the full model, and
define $\widehat\Delta_k=\bar e_k+d\sum_{i<k}\widehat G_{ki}\bar e_i$
using these as exact constants. If
$\|\Delta_k-\widehat\Delta_k\|\le0.070$ and
$\|G^1_{ki}-\widehat G_{ki}\|_{\rm op}\le0.25$ for all the indicated
indices, then
\[
 \|c_k\|\le 0.070+0.25\,d\sum_{i<K}\|\bar e_i\|<0.119 .
\]
For the last strict inequality, rounding *up* the integer-triple norms
before summing gives $d\sum_{i<K}\|\bar e_i\|\le0.19278$.
The simple terminal bound $\|\bar e_{24}\|\le0.0137$ follows by
squaring. Taking the sampled Grams as reference makes these tolerances
a possible enclosure design. The two sampled forcing sequences $\Delta_k$
differed by at most 0.03421 in Euclidean norm at any step. The maximum
true population defect $\|c_k\|$ has not yet been enclosed.

### Conditioning audit for the alternative Hessian argument

With $A_0$ fixed, $q_0$ is fixed. Once $W_0q_0$ is revealed, $v_0$,
$w_1=dv_0y$, and $r_1$ are fixed. Since $q_1=q_0$ and $W_1=W_0$,
$b_1=w_1r_1^\top\odot f'(h_0)$ is fixed before its transpose query.
In the remaining Gaussian matrix the latter query leaves just the
two-sided projected block. For every $t$ in the interpolation,
$(W(t)-W_0)q_0=0$ and $(W(t)-W_0)^\top b_1=0$ under the conditional
coupling with $W_0=W(1)$. Thus the same six vectors, their images,
and their spans are revealed if the initialization is replayed at any
$t$. The integration by parts differentiates the remaining independent
Gaussian block conditional on these observations and $A_0$. It
requires no differentiation of a changing basis. This proof applies
to this fixed anchor and supplies no derivative identity along a path
that reselects its adaptive queries as $t$ varies.

The two deterministic comparison inequalities and the rational-tolerance
criterion are exact. An unconditional population bound would additionally
require certifying their feature integrals and, for the original terminal
center, the low-dimensional six-query prediction. The unsigned
comparisons failed by large margins on both design measures.

The [follow-up program](step24_readout.py) saves both the signed and
absolute quantities and all terminal response matrices in its
[first run](../../data/generated/coarse-euler-response-geometry/step24-readout-a)
and [fresh repeat](../../data/generated/coarse-euler-response-geometry/step24-readout-b).

~~~sh
study=studies/coarse-euler-response-geometry
out=data/generated/coarse-euler-response-geometry
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/step24_readout.py" "$out/step24-readout-a"
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B "$study/step24_readout.py" "$out/step24-readout-b"
diff -qr "$out/step24-readout-a" "$out/step24-readout-b"
~~~

### Direct endpoint criterion and the certified initial part

The same energy inequality gives a shorter route to the original output
radius if the six-query center is dispensed with. Fix $f_0,\ldots,f_{24}$
by rounding each archived 65,536-point full prediction to four decimals,
so $f_{24}=(2.9665,3.9399,-4.7822)^\top$. These finite numbers
specify a trial once and for all. On the actual full features define
\[
 D_k=d\sum_{i<k}G^1_{ki}(y-f_i)-f_k .
\]
Then $F^1_k-f_k=D_k-d\sum_{i<k}G^1_{ki}(F_i^1-f_i)$. Applying the
previous energy argument gives
\[
 \|F^1_{24}-f_{24}\|<3.640\,\max_{k\le24}\|D_k\|
\]
whenever the maximum is positive, with zero discrepancy if it is zero.
The rounding distance from $f_{24}$ to the original archived center
is less than 0.000035. A deterministic bound
**$\max_k\|D_k\|\le0.131$ would certify the requested radius of 0.478**
using only the full model.

This particular trial has certified initial defects. $D_0=0$ and the
[initial Gram intervals](population.md) give
$\|F^1_1-f_1\|<0.000038$ for $f_1=(0.0071,0.0057,-0.0088)^\top$.
At step two $f_2=(0.0153,0.0128,-0.0197)^\top$. The
[trained enclosure](trained-proof.md) bounds its three absolute
prediction errors by $0.00012946,0.00013414,0.00011063$. Since
$\|G^1_{21}\|_{\rm op}\le3$, the Volterra identity yields
\[
 \|D_1\|<0.000038,\qquad
 \|D_2\|\le\sqrt{0.00012946^2+0.00013414^2+0.00011063^2}
                    +3d(0.000038)<0.000235 .
\]
It also gives a rigorous full-minus-six comparison at the first node
where the two outputs can differ. At step two the six-query model
computes precisely the conditional-mean last preactivation of the
trained certificate. The proof there encloses its three averaged outputs
and expands the intervals symmetrically to cover the error from the last
Gaussian convolution. Both the six-query and original predictions
therefore lie in the reported final coordinate intervals. The Euclidean
norm of their three widths is below **0.000320**. The two models agree
at nodes zero and one. This reasoning uses the shared first Gaussian
prefix and the particular construction of the published study intervals.

As a separate held-out diagnostic, write $s_i$ for the 32,768-point
full predictions and compute $a_i=\|s_i-f_i\|$. On that design the
same Volterra identity and $\|G_{ki}\|_{\rm op}\le3$ give
$\|D_k\|\le a_k+3d\sum_{i<k}a_i$ up to numerical arithmetic error.
The largest right-hand side from the archived arrays is 0.07134,
against the sufficient 0.131. The subsequent node-three certificate below closes the next defect. The source arrays for the
frozen profile and held-out comparison are the
[65,536-point design](../../data/generated/coarse-euler-response-geometry/one-percent-a/points65536.json)
and [32,768-point design](../../data/generated/coarse-euler-response-geometry/one-percent-a/points32768.json).

## Deterministic enclosure at the third node

The third defect for the rational full-model trial above satisfies
**$\|D_3\|<0.098194$**. This extends its certified prefix from step two
to step three. The normalized empirical norms below tend to their
population counterparts at fixed step, starting at the stated Gaussian
initialization. No measured feature moment enters the bound.

Write $Q_i=f(p_i)$, $H_i=W_iQ_i$, $V_i=f(H_i)$ and
$B_i=w_i r_i^\top\odot f'(H_i)$ at finite width, with $p_i=A_iX$ and
$r_i=y-F_i$. In this section $\|S\|_F$ for an $n$-by-three row array
means $(\operatorname{tr}S^\top S/n)^{1/2}$, and $\|S\|_{\rm op}$ for
such an array is $\|S/\sqrt n\|_{\rm op}$ in ordinary Euclidean spaces.
Middle matrices act between normalized neuron spaces with their ordinary
operator norm. Superscript $*$ on a feature block denotes its adjoint, so
$Q_0^*Q_0=Q_0^\top Q_0/n$. Scalar-row norms are normalized RMS.
Quantities in bounds below refer to population limits or upper limits
in probability. Set $K_X=X^\top X$, which has operator norm 2, and
$L=0.77>\|f''\|_\infty$. Symbols $D_j$ with a numerical time index
continue to denote trial prediction defects.

The second hidden update moved both layers from the same features at
nodes zero and one. Define their observed increments
\[
 s=p_2-p_0,\quad \delta q=Q_2-Q_0,\quad z=H_2-H_0.
\]
For any scalar $x,t$,
\[
 |f(x+3t)-3f(x+t)+2f(x)|\le 3L t^2 .
\]
Subtract the increment on $[x,x+t]$ from each of the next two increments
of equal length and use the Lipschitz bound on $f'$. The argument
applies for either sign of $t$. This inequality lets us preserve the
signed first change instead of charging its norm three times.

### Error in the two hidden layers

Use $B=B_1$, $C=\mathbb E[B^\top B]$ in the population row convention,
$U=W_0^\top B_1$ at finite width, and $E=B_2-2B_1$.
At $i=2$ the exact matrix is $W_2=W_0+dB_1Q_0^*$.
The $j$th column of $E$ has RMS at most
\[
 |r_{2,j}|\|w_2-2w_1\|_2
 +2|r_{2,j}-r_{1,j}|\|w_1\|_2
 +2L|r_{1,j}|\,(\mathbb E[w_1^2 z_j^2])^{1/2}.
\]
This follows by inserting $B_2=w_2r_2^\top\odot f'(H_2)$, adding and
subtracting $2w_1r_1^\top\odot f'(H_2)$, and using $|f'|\le1$.
The two readout norms are initial Gram quadratic forms since
$w_1=dV_0y$ and $w_2-2w_1=-dV_0F_1$. The certified $F_2$ intervals
give the required $r_2$.

For a vector of scalar-row moments below its norm is Euclidean. Define
\[
\begin{aligned}
 P &=L\left(\sum_j\mathbb E[s_j^2 U_j^2]\right)^{1/2},\\
 J &= \left\|\{f'(p_0)\odot(Q_0 C)\}K_X\right\|_F
       +2L\left(\sum_j \mathbb E[s_j^2]
                        \left(\sum_i |C_{ij}|\right)^2\right)^{1/2}.
\end{aligned}
\]
Thus $P$ bounds $\|(f'(p_2)-f'(p_0))\odot U\|_F$.
Similarly $J$ bounds $\|\{f'(p_2)\odot(Q_0C)\}K_X\|_F$, because
$|Q_{0,i}|\le1$. These terms retain the cancellation from multiplication
by $K_X$ in the trained matrix contribution.

Let $P_{\rm err},Q_{\rm err},H_{\rm err}$ be the following explicit
upper bounds for the three state second differences
$p_3-p_0-3s$, $Q_3-Q_0-3\delta q$ and $H_3-H_0-3z$, respectively,
in normalized Frobenius norm:
\[
\begin{aligned}
 P_{\rm err}
 &=2d(2P+2\|E\|_F)+2d^2J
               +2d^2\|Q_0\|_{\rm op}\|B\|_F\|E\|_F,\\
 Q_{\rm err}
 &=P_{\rm err}+3L\left(\sum_j\mathbb E[s_j^4]\right)^{1/2},\\
 H_{\rm err}
 &=2Q_{\rm err}
   +3d\|B\|_F\|Q_0\|_{\rm op}(Q_{\rm err}+2\|\delta q\|_F)\\
 &\quad+
 d\{\|E\|_F(\|Q_0\|_{\rm op}+\|\delta q\|_F)
                    +2\|B\|_F\|\delta q\|_F\}
           (\|Q_0\|_{\rm op}+3\|\delta q\|_F+Q_{\rm err}).
\end{aligned}
\]
For the first line expand
$W_2^\top B_2=2U+W_0^\top E+d Q_0(2B^*B+B^*E)$
in the update of $p_3$. Bound $\|W_0\|_{\rm op}$ in the width limit
by 2 as proved below. For the second line use the scalar second
difference inequality and the Lipschitz continuity of $f$. For the last
two lines, the exact difference of preactivations is
\[
 W_0(Q_3-Q_0-3\delta q)
 +3d BQ_0^*(Q_3-Q_2)
 +d(EQ_2^*+2B\,\delta q^*)Q_3 .
\]
This follows from the two trained matrix increments in $W_3$. Apply the
triangle inequality and $\|Q_3-Q_2\|_F\le Q_{\rm err}+2\|\delta q\|_F$.

For completeness, the Gaussian operator bound follows directly by
comparison. Let $Z=\sqrt nW_0$ and let $g_0,g,h$ be independent
standard Gaussian variables of dimensions $1,n,n$, independent of $Z$.
On finite nets of unit-vector pairs $(u,v)$ compare the scalar Gaussian
processes $u^\top Zv+g_0$ and $g^\top u+h^\top v$. Their variances
are both 2 and each covariance of the first minus the corresponding
one of the second equals
$(1-u^\top u')(1-v^\top v')\ge0$. Interpolate their covariances and
apply Gaussian integration by parts to the expectation of a product of
smooth decreasing approximations to the indicators of $(-\infty,t]$.
Every mixed derivative has nonnegative sign, and all diagonal covariance
differences vanish. Thus the maximum of the first process is stochastically
bounded above by the maximum of the second. Increasing the finite nets
to dense sets gives $\|Z\|_{\rm op}+g_0$ dominated in law by
$\|g\|+\|h\|$. Divide by $\sqrt n$ and apply the law of large numbers.
If a covariance is singular, independent Gaussian regularization followed
by a limit gives the same comparison.

The first two nodes of the history proof provide convergence in
normalized $L^2$ of the rows used here. Matrix inner products converge
by Cauchy–Schwarz. In applying the scalar second difference inequality,
its left side is a bounded Lipschitz row functional, so one may first
pass its empirical RMS to the limit and then use the fourth moment on
the right. For the product with $U$ one first truncates $U$ and then
uses the square tail of the coupled population row as in the history
proof. This avoids an extra finite-width fourth-moment convergence
assumption.

### Signed comparison with the already enclosed prediction

The node-three trial readout is
$a_3=d[V_0(2y-f_1)+V_2(y-f_2)]$. Its deviation from $3w_2/2$ obeys
\[
 W_{\rm err}=d\{\|z\|_F\|y-f_2\|
                  +\|V_0\|_{\rm op}\|3F_1/2-f_1-f_2\|\}
             \ \ge\ \|a_3-3w_2/2\|_2 .
\]
To see this, insert $w_2=dV_0(2y-F_1)$ and use
$\|V_2-V_0\|_F\le\|z\|_F$. The same second difference inequality at
the top gives
\[
 \|V_3-3V_2+2V_0\|_F
 \le H_{\rm err}+3L\left(\sum_j\mathbb E[z_j^4]\right)^{1/2}.
\]
Let $F^{\rm fr}_2=dG(2y-F_1)=V_0^*w_2$, where $G$ is the initial
top Gram. Pairing $3V_2-2V_0$ with $w_2$ gives $3F_2-2F^{\rm fr}_2$
with its sign. Since $D_3=V_3^*a_3-f_3$, the implemented bound is
\[
\begin{aligned}
 \|D_3\|\le{}&
 \|\tfrac32(3F_2-2F_2^{\rm fr})-f_3\|\\
 &+\tfrac32\|w_2\|_2
        \left\{H_{\rm err}+3L(\textstyle\sum_j\mathbb E[z_j^4])^{1/2}\right\}\\
 &+(\|V_0\|_{\rm op}+3\|z\|_F+H_{\rm err})W_{\rm err}.
\end{aligned}
\]
The three state second differences cost at most 0.048072, 0.055407
and 0.152403 in order. The signed center has norm below 0.002740 and
the readout error is below 0.043675.

### Deterministic moment integration and the fourth node

The [enclosing program](node3_certificate.cpp) uses the ball arithmetic
and coefficient enclosures of the [two-step certificate](trained-proof.md).
There are no new independent Gaussian dimensions. In the source row
notation of that proof, $U=qM+\xi$ with
$\xi\sim N(0,C)$ independent of $q=f(aX)$. For
$(\ell_j)_i=f'(p_{0,i})(K_X)_{ij}$ the pair $(s_j,U_j)$ is Gaussian
conditional on $a$, with means
$\mu=d qM\ell_j$, $m=(qM)_j$, variances
$\sigma^2=d^2\ell_j^\top C\ell_j$, $C_{jj}$, and covariance
$\gamma=d(C\ell_j)_j$. The extra source integrands are the signed
rank term in $J$ and the conditional moments
\[
 \mu^2+\sigma^2,\qquad
 \mu^4+6\mu^2\sigma^2+3\sigma^4,\qquad
 (\mu^2+\sigma^2)(m^2+C_{jj})+4\mu m\gamma+2\gamma^2 .
\]
They give the second and fourth moments of $s_j$ and
$\mathbb E[s_j^2 U_j^2\mid a]$. The original computation gives
$\mathbb E[(Q_{2,j}-Q_{0,j})^2]$ directly.

On the target space the trained formula gives $z_j$ conditional on
$H_0$ as Gaussian with mean $m=H_0t_j+B k_j$ and variance $\nu_j$
(the $v_j^*$ of the two-step proof). Thus the three additional target
integrands are $m^2+\nu_j$, $m^4+6m^2\nu_j+3\nu_j^2$ and
$w_1^2(m^2+\nu_j)$. They provide every target moment used above.

Here are explicit quadrature allowances for these new integrands.
The original rule truncates each standard normal coordinate at absolute
value eight and integrates against the Gaussian density by an
eight-point Gauss–Legendre rule on each panel. For a one-coordinate
complex radius $R$, panel length $l$, and integrand bound $B_{\rm int}$,
the derivation in the two-step proof bounds the discretization error by
\[
 m_0(1.001)^{m_0-1}
 \frac{16(0.4)e^{R^2/2}B_{\rm int}}{17\binom{16}{8}^2}(l/R)^{16}
\]
in $m_0$ dimensions. For the new source integrands use $m_0=2$,
$R=1/4$, $l=1/16$ and $B_{\rm int}=500$. Indeed $|q_i|\le1$,
$|f'(p_{0,i})|\le\sec^2(1/4)<1.066$, $\sum_i|M_{ij}|<6$ and
$|C_{ij}|\le0.22$. Thus $|\mu|<2.31$, $|m|\le6$, $|\sigma^2|<0.033$,
$|\gamma|<0.085$. The integrand of the squared norm in $J$ is
bounded by $3(2.4\cdot1.066\cdot0.66)^2<9$.
All real integrands are bounded by 500 even in the discarded tails.
The total source allowance, including the tail, is $10^{-9}$.

For the target integrands use $m_0=3$, $R=1$, $l=1/2$ and
$B_{\rm int}=3000$. Every coefficient of a Gaussian factor of $H_0$
has absolute value below 0.63, and its row norm is below 0.63.
On the integration cube with one complex coordinate displaced by at
most one, each $|H_{0,i}|<9.4$, $|f(H_{0,i})|\le1$ and
$|f'(H_{0,i})|\le2$. The previously enclosed sums
$\sum_i|(t_j)_i|<0.1$ and $\sum_i|r_{1,i}(k_j)_i|<1.4$ imply
$|m|<0.94+2(1.8)(1.4)<6$, with $0\le\nu_j\le1$ on these integrals.
On a real tail let $A$ be the largest absolute standard Gaussian
coordinate. For $A>8$, $|m|\le0.063\sqrt3\, A+2.52<0.51 A$.
Each absolute integrand is then at most $A^4$. Its tail integral is
bounded by $6 e^{-32}(8^3+3\cdot8+3/8)/\sqrt{2\pi}$ using integration
by parts. The combined target allowance is $10^{-8}$. All the integrands
used with the half-domain implementation are even under simultaneous
reflection. The rounding assumptions and bounds for elementary
operations are the same as in the two-step certificate.

The resulting $\|D_3\|$ upper bound is 0.098193540 rounded upward.
Since $\|G^1_{ki}\|_{\rm op}\le3$, the already enclosed errors at
the first two nodes also yield $\|F_3-f_3\|<0.09831$.

At node four the same readout comparison would use $2w_2$ in place of
$3w_2/2$. With the available Frobenius bounds it charges
\[
 d\{\|z\|_F\|y-f_2\|+
 (3\|z\|_F+H_{\rm err})\|y-f_3\|+
 \|V_0\|_{\rm op}\|2F_1-f_1-f_2-f_3\|\}
\]
for $\|a_4-2w_2\|_2$. This expression evaluates to 0.33272.
Even granting the initial feature operator norm as an optimistic
multiplier at node four, that single charge is already 0.22595.
The full budget is 0.131. The loss of sign in
$(V_3-V_0)(y-f_3)$ at the preceding node is enough to defeat this
continuation. No claim about the true size of $D_4$ follows.
The direct population certificate now covers nodes **0 through 3**;
nodes **4 through 24** remain open.

Compile with the same IEEE binary64 assumptions as for the two-step
certificate. The [run output](../../data/generated/coarse-euler-response-geometry/node3-witness/first.log)
and [repeat](../../data/generated/coarse-euler-response-geometry/node3-witness/repeat.log)
record the upper estimates. The printed intervals enclose the evaluated
majorants; their lower endpoints need not bound the actual errors below.

~~~sh
study=studies/coarse-euler-response-geometry
g++ -std=c++17 -O3 -ffp-contract=off "$study/node3_certificate.cpp" -o /tmp/pde-node3-certificate
/tmp/pde-node3-certificate
~~~
