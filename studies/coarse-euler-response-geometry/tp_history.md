# Gaussian-conditioned history at thirteen updates

## Numerical design fixed before implementation

Use the simultaneous-update two-tanh network, the three unit inputs and the labels
from this study. Compute every Gaussian query from initialization, the current
state and preceding queries. The primary observable is the loss fraction at
effective step 0.15 after thirteen updates. Also evaluate the existing trial
residual for the fixed function $g(t)=1-t^3/18$.
The alternative is that the dense-width crossing disappears upon evaluating the
Gaussian expectations independently of the measured hidden features.

Use independent scrambled Sobol designs in the input and output neuron spaces,
with 8,192, 32,768 and 131,072 points at independent scrambles, one run at
each size. Stop after these three runs or a numerical validity failure.
Use one separate 32,768-point calculation at two steps and effective step 1.2
to compare with the previously derived second-step formula. Require absolute
agreement within 0.005 in that loss fraction, orthogonality errors below
$10^{-10}$, and agreement within 0.015 in the two larger thirteen-step loss
fractions. If all thirteen-step estimates are below one third and satisfy
these gates, count this as numerical support. If all are above and pass the
gates, count this as numerical evidence against crossing. Other outcomes
are inconclusive. Record all endpoints, smallest query pivots, trial
residuals and the first crossing indices. The point estimates have no
rigorous quadrature error guarantee.

## Computing the population features from initialization

Let \(X\) have columns \(e_1,e_2,(3/5,4/5)^\top\) and let
\(y=(3,4,-5)^\top\). At width \(n\), the first preactivation is \(A_kX\),
the first activation is \(Q_k=\tanh(A_kX)\), the second preactivation is
\(H_k=W_kQ_k\), and \(V_k=\tanh H_k\). The prediction is
\(F_k=V_k^\top w_k/n\). Initialization uses independent \(N(0,1)\)
entries of \(A_0\), independent \(N(0,1/n)\) entries of \(W_0\), and
\(w_0=0\). Write \(r_k=y-F_k\) and
\(B_k=(w_k r_k^\top)\odot(1-V_k^2)\), where products and squares inside
the derivative act entrywise. For the simultaneous Euler updates, unrolling
the middle matrix gives
\[
 W_k=W_0+(d/n)\sum_{i<k}B_iQ_i^\top .
\]
Thus all new products with a random matrix have the form \(W_0 Q_k\) or
\(W_0^\top B_k\).

Use one probability space for a row of the first layer and another for a
row of the second. On either space write \(\langle u,v\rangle=\mathbb E[uv]\)
for scalar random variables. For rows \(s,t\) in the same layer,
\(\mathbb E[s^\top t]\) denotes the matrix of pairwise inner products.
The two maps \(\mathcal W,\mathcal W^\top\) below generate the population
responses to successive **revealed** queries. They carry a joint history
and are applied one scalar column at a time.

Initially draw \(a\sim N(0,I_2)\) on the first space, set the row
\(p_0=a X\), and set the scalar \(w_0=0\) on the second space.
For \(k=0,\ldots,K\), compute the three-component rows and the column
prediction by
\[
\begin{aligned}
 q_k&=\tanh p_k,\\
 h_k&=\mathcal W q_k+d\sum_{i<k} b_i\,\mathbb E[q_i^\top q_k],
 & v_k&=\tanh h_k,\\
 F_k&=\mathbb E[w_k v_k^\top],
 & r_k&=y-F_k.
\end{aligned}
\]
For \(k<K\), use the current state throughout the following step,
\[
\begin{aligned}
 b_k&=(w_k r_k^\top)\odot(1-v_k^2),\\
 u_k&=\mathcal W^\top b_k+d\sum_{i<k} q_i\,\mathbb E[b_i^\top b_k],\\
 p_{k+1}&=p_k+d[(1-q_k^2)\odot u_k]X^\top X,
 & w_{k+1}&=w_k+d v_k r_k .
\end{aligned}
\]
Here \(F_k\) denotes the limiting prediction when these formulas are used.
At \(k=0\), \(b_0=0\) and \(p_1=p_0\), so the first forward block
is reused at \(k=1\).

### The two query rules

Store orthonormal scalar forward directions \(a_\ell\) on the first space,
and their images \(s_\ell\) on the second. Store orthonormal transpose
directions \(b_m'\) on the second space, and their images \(t_m\) on the
first. All four lists start empty. For a new scalar forward input \(x\),
form
\[
 c_\ell=\langle a_\ell,x\rangle,\qquad
 x_\perp=x-\sum_\ell c_\ell a_\ell,\qquad
 \rho=\sqrt{\langle x_\perp,x_\perp\rangle}.
\]
When \(\rho=0\), return \(\sum_\ell c_\ell s_\ell\). Otherwise add the
new pair
\[
 a_{\rm new}=x_\perp/\rho,\qquad
 s_{\rm new}=\sum_m b_m'\langle t_m,a_{\rm new}\rangle+Z,
\]
and return \(\sum_\ell c_\ell s_\ell+\rho s_{\rm new}\), where the sum
is over the old forward directions. Here \(Z\) is a fresh standard normal
on the second space. For a transpose input, interchange the two lists
and draw \(Z\) on the first space. This prescription determines both
the features and their joint laws across time from the model inputs.
It uses at most \(2+3(K-1)\) independent Gaussian coordinates on the
first space and \(3K\) on the second for \(K\ge 2\). Its memory grows
with the number of steps.

### Identification at fixed horizon, including vanishing pivots

Use the normalized Euclidean inner product \(x^\top y/n\) and its norm
\(\|\cdot\|_n\) at width \(n\). Conditional on the finite query transcript,
the restriction of \(W_0\) between the complements of the previous forward
and transpose spans is an independent projected Gaussian matrix. To see
this, begin with \(W_0\) and split the remaining Gaussian block along each
new unit query, which is fixed given the preceding transcript. Its image
and its perpendicular block use disjoint orthogonal Gaussian coordinates.
The image projected onto previous opposite directions is already fixed by
adjointness. Induction gives the stated conditional distribution for adaptive
queries. For one new residual direction of normalized norm one, the fresh
noise is \((I-P)z\), with \(P\) the projection onto the old opposite span
and \(z\) a fresh vector of independent standard normals. In particular
\(\mathbb E[\|Pz\|_n^2\mid P]=\operatorname{rank}(P)/n\), which tends to
zero at fixed \(K\).

For the proof, fix in advance the pattern of positive and zero pivots of
the displayed population prescription. Run a finite-width auxiliary
trajectory with the same \(W_0,A_0\). At positions marked zero, return
only the old-span response of the auxiliary query. At positions marked
positive, reveal the entire query. This is an adaptive observation protocol
for \(W_0\), since a dropped direction discloses no information about the
unrevealed Gaussian block. At a marked-positive query whose finite pivot
vanishes, one may also return the projection. This exceptional branch has
probability tending to zero by the induction below.

Couple the auxiliary state with independent rows realizing each layer's
population program, using the same initial rows and the fresh Gaussians
in the preceding conditioning formula. Inductively each finite array is
within \(o_{\mathbb P}(1)\) of its rowwise counterpart in normalized
Euclidean norm, column by column. Inner products converge by Cauchy–Schwarz
and the law of large numbers. At an admitted query this also gives
convergence of the positive pivot and of the normalized new direction.
The finite-rank projection of the fresh Gaussian vanishes in the stated norm.
At a dropped query only old inner products are used. The pointwise updates
preserve convergence. In particular \(q,v\) are bounded and \(w,b\) are
bounded by deterministic constants at every fixed step, by the readout
update and \(|\tanh|\le1\). For the product of a bounded derivative with an
unbounded backpropagated variable \(u\), replace the latter by its coupled
population rows and truncate them at \(R\). On the truncated part the
product estimate follows from boundedness and Lipschitz continuity. Its
remaining squared error is bounded by a constant times the empirical
square tail, which tends to zero as \(R\to\infty\). All limiting variables
have finite moments, since the admitted coefficients are finite constants
and every field grows at most polynomially in finitely many Gaussians.
This proves the induction for the auxiliary trajectory.

Finally, \(\|W_0\|_{\rm op}\le10\) with probability tending to one.
Indeed, take a \(1/4\)-net of each Euclidean unit sphere of size at most
\(9^n\) by packing disjoint balls of radius \(1/8\). Each fixed bilinear
form on the nets has law \(N(0,1/n)\), so their absolute maximum is at
most 5 except on a set of probability at most \(2\cdot9^{2n}e^{-25n/2}\).
Approximation on both sides costs at most half the operator norm.
At every dropped query the auxiliary residual norm tends to the true
zero pivot. Applying \(W_0\) or \(W_0^\top\) to that discarded vector
therefore costs \(o_{\mathbb P}(1)\) in normalized norm. Ordinary
products of these matrices send errors tending to zero to errors tending
to zero. Induction on the update formulas, with the same product truncation
as above, shows that the actual finite-width trajectory tracks the auxiliary
one in normalized norm. In particular all its predictions and bounded
cross-time feature products converge in probability to the displayed
population values. This argument requires no lower bound on a history
Gram eigenvalue.

## What a deterministic computation can establish

For rational \(X,y,d\) and fixed \(K\), the preceding construction gives an
algorithm for finding a certified box of any prescribed positive diameter
for \(F_K\), even when equality to zero cannot be decided at a pivot.
The argument gives no practical complexity bound.

Consider a candidate set of queries to admit, dropping the remaining
residuals by returning the old-span response. Treat the symbolic identities
\(b_0=0\) and \(q_1=q_0\) directly. For this candidate compute its own
population trajectory by the same recursion. Continue only once a strict
lower bound is available for each admitted pivot when its turn comes.
The conditioning and coupling proof above then applies to this auxiliary
trajectory, regardless of the sizes of the dropped pivots. All its moments
are computable to arbitrary precision. Indeed, after certification of an
admitted pivot, its reciprocal is bounded. Each new coordinate of the
state has a computable polynomial bound in the absolute values of the
independent standard normals by the finite operations above, using
\(|\tanh|\le1\). For any required integral, this bounds its tail outside
a coordinate box by Gaussian polynomial tails. On the box, evaluate the
recursive expressions with outward intervals and subdivide, integrating
upper and lower bounds on each cell against Gaussian measure. Continuous
operations on the compact box imply the difference tends to zero as
the mesh shrinks and input coefficient precisions increase. Earlier
expectations are refined recursively as needed. Roots of nonnegative
Gram quantities can be taken after intersecting their enclosures with
\([0,\infty)\).

For the actual network and any such auxiliary trajectory, propagate an upper
bound \(e_x\) on their columnwise normalized root-mean-square discrepancy
for each state variable \(x\), in the following asymptotic sense. For every
\(\delta>0\) the probability that the discrepancy exceeds \(e_x+\delta\)
tends to zero. Denote the auxiliary limiting variable by \(x'\).
At a matrix query on \(x\), the bound for the return is \(10e_x\) for
an admitted query and \(10(e_x+\rho)\) for a dropped query with auxiliary
residual norm \(\rho\). Both statements use the operator-norm bound and
the exact finite auxiliary construction. For a scalar inner product of \(x,y\),
bound its error by
\[
 e_x\|y'\|_2 + e_y\|x'\|_2 + e_x e_y .
\]
Linear combinations, scalar multiplication and the 1-Lipschitz activation
then use the triangle inequality and the same product expansion.
For pointwise multiplication by a bounded variable, let
\(|x|\le B\), \(|x'|\le B'\) with known constants in both trajectories.
For any \(R>0\) one can take
\[
 e_{xy}\ \le\ B e_y + R e_x
           + (B+B')\,\|y'\|_4^2/R .
\]
Here the notation means the right-hand side is an admissible propagated
bound. Subtract \(xy- x'y'=x(y-y')+(x-x')y'\), and split the last
term at \(|y'|=R\). Its large-value part is controlled by the fourth
moment. This reasoning can use coupled independent rows of \(y'\) since
the finite auxiliary field is close to these rows in normalized norm.
The derivative \(1-\tanh^2\) is bounded by one and is 2-Lipschitz.
Deterministic bounds for the readout and its residual follow recursively
from \(|q_j|,|v_j|\le1\), \(|F_{k,j}|\le\|w_k\|_\infty\) and the readout
update. Thus these rules cover every operation in the three-column network.

To obtain arbitrarily small error, interleave the finite family of
admit/drop patterns and increasing quadrature precisions. A pattern
stalled on a true zero admitted pivot cannot prevent another from running.
At least the true pattern has positive admitted pivots and identically
zero dropped residuals. For that pattern outward upper bounds on all
dropped residuals tend to zero. For the displayed truncation inequality,
the infimum of the last two terms is
\(2\sqrt{(B+B')\|y'\|_4^2e_x}\), including its continuous value at zero.
Consequently all propagated upper bounds for the true pattern tend to
zero at fixed \(K\). Stop at the first candidate whose auxiliary prediction
box plus its certified discrepancy has the requested diameter. Since
the true finite-width prediction converges in probability to a deterministic
vector, the asymptotic discrepancy bound encloses that vector. This
proves termination for accuracy in the prediction, without assuming either
side of the proposed crossing.

## Calculated endpoints

The implementation uses two passes of orthogonal projection on each new
column. It also projects each fresh opposite-space Gaussian off the old
opposite basis using the current quadrature inner product. This enforces
adjoint consistency on the finite design and differs from the population
operation by a term with zero population coefficient. The numerical rule
stops on an unexpectedly small pivot. The only structurally repeated or
zero blocks it bypasses are \(q_1=q_0\) and \(b_0=0\).
At \(d=1.2,K=2\) the estimated fraction was 0.943129, against 0.943348
from the separate two-step integration in [the population note](population.md).
The three-component predictions were within 0.0012 in every coordinate.

For \(d=0.15\), let \(p=y/\sqrt{50}\).
For the fixed curve \(g_k=1-(kd)^3/18\), the trial readout is
\(a_0^g=0,\ a_{k+1}^g=a_k^g+d g_k v_kp\). Define
\(r_k^g=p-\mathbb E[v_k^\top a_k^g]\) and \(b_k^g=r_k^g-g_kp\).
The last column substitutes the two preceding columns into the study's
deterministic loss bound
\((\|r_K^g\|+\sqrt{3/(2-3d)}\sqrt{d\sum_{k<K}\|b_k^g\|^2})^2\).

| Points per layer | \(L_{12}/L_0\) | \(L_{13}/L_0\) | \(\|r_{13}^g\|\) | \(\sqrt{d\sum_{k<13}\|b_k^g\|^2}\) | Substituted bound |
|---:|---:|---:|---:|---:|---:|
| 8,192 | 0.364223 | 0.259565 | 0.494092 | 0.040146 | 0.302438 |
| 32,768 | 0.365854 | 0.260812 | 0.495751 | 0.039419 | 0.303151 |
| 131,072 | 0.365264 | 0.260356 | 0.495111 | 0.039779 | 0.302997 |

Every design first crossed one third at step thirteen. Both orthogonality
and adjoint errors were below \(2.5\cdot10^{-15}\). The smallest forward
pivot exceeded 0.00184 and the smallest transpose pivot exceeded 0.00897
across these three designs. These numbers concern arithmetic consistency
and the sampled integrals.

The largest-design endpoint was
\(\widehat F_{13}=(1.504534,2.008096,-2.389690)^\top\), to the displayed
precision. The distance from its estimated normalized residual norm to
\(1/\sqrt 3\) was 0.067099. In particular a certified Euclidean upper
bound of 0.474 on \(\|F_{13}-\widehat F_{13}\|\) would already prove the
endpoint crossing by the triangle inequality. Proving *first* crossing
also requires certified lower bounds on all earlier losses. The step-12
normalized residual norm was only 0.027020 above the threshold.
The trial argument, evaluated numerically, gives 0.026899 of slack in
normalized residual norm at the endpoint. Computing the prediction
directly leaves the larger endpoint tolerance.

No deterministic error bound for these 38- and 39-dimensional integrations
was evaluated. Near-orthogonality, positive empirical pivots and agreement
of scrambles do not bound the accumulated integration error. The existence
of an algorithm for prescribed accuracy establishes well-defined, computable
population observables. The claimed inequality at the target step size
remains open.

From the checkout root run

~~~sh
for run in check2 fine13 fine15 fine17; do
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B \
        studies/coarse-euler-response-geometry/tp_history.py "$run"
done
~~~

The [four outputs](../../data/generated/coarse-euler-response-geometry/tp-history)
record each prediction, trial defect, seed pair, pivot, numerical check,
software version and implementation hash.
