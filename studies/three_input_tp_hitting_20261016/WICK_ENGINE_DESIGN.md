# Exact Gaussian contraction beyond the third Euler step

This is a scoped computational-method derivation for the unchanged quadratic
population Euler recursion. The allowed scientific inputs were the supplied
construction, the selected `three_input_explicit_tp_geometry_20261016/RESULT.md`,
and this study's `CIRCLE_GRID_EXACT.py`, `CIRCLE_THREE_STEP.py`, and, subsequently,
`CIRCLE_WICK_SPARSE.py`. No trajectory experiment was performed for this note.
The small native-arithmetic checks described below are implementation checks.

The useful exact improvement is to keep the response arithmetic graph, retain
its formal source derivatives, and eliminate the newest Gaussian source block
before expanding old variables. This avoids covariance inversion and explicit
pairing enumeration. It does not establish inexpensive exact evaluation at
step 5: the lower-layer degree growth is a substantial obstruction. A proposed
tensor-train implementation has a precise error certificate below, but neither
its required ranks nor a practical final error budget have been demonstrated.

## 1. Object and degree bounds

There are three unit inputs with Gram matrix (C_{ab}=x_a^\top x_b), labels
(y_a), activation (\phi(z)=z^2/\sqrt3), residual (r_{a,t}=f_{a,t}-y_a),
and physical Euler step (h), with (\tau=2h/3). The network and parameter
mobilities remain those of the supplied construction. In particular,

\[
f_{a,t}=\operatorname{Wick}_2[w_tH_a^{(2),t}],\qquad
H_a^{(\ell),t}=(Z_a^{(\ell),t})^2/\sqrt3,
\]

\[
\Delta_a^{(2),t}=2w_t Z_a^{(2),t}/\sqrt3,\qquad
\Delta_a^{(1),t}=2 Z_a^{(1),t}B_{a,t}/\sqrt3.
\]

Backward responses exclude the residual factor. Scalar coefficients already
computed from Wick contractions are held fixed in every source derivative.
Degrees in this note concern Gaussian source variables, not polynomial degrees
of the scalar coefficients in (C,y,\tau).

The supplied recursion writes

\[
B_{a,t}=T_{a,t}+\sum_{s=0}^t\sum_b K_{ab}^{t,s}H_b^{(1),s},
\]

where, using the original distinct forward-call names,

\[
K_{ab}^{t,s}
=\operatorname{Wick}_2[\partial_{G_{b,s}}\Delta_a^{(2),t}]
-\mathbf1_{1\le s<t}\tau r_{b,s}
  \operatorname{Wick}_2[\Delta_b^{(2),s}\Delta_a^{(2),t}].
\]

The step-zero and step-one identical forward calls can be cached as in the
source. If they are identified, their response coefficients must be summed.
The lower update is

\[
Z_a^{(1),t+1}=Z_a^{(1),t}
-\frac{2\tau}{\sqrt3}\sum_b C_{ab}r_{b,t}Z_b^{(1),t}
 \left(T_{b,t}+\sum_{s=0}^t\sum_c K_{bc}^{t,s}H_c^{(1),s}\right).
\]

Starting with (Z_a^{(1),1}=X_a), induction gives the bounds

\[
\deg Z^{(1),t}\le3^{t-1},\qquad
\deg H^{(1),t},\deg B_t\le2\,3^{t-1},\qquad
\deg\Delta^{(1),t}\le3^t.
\]

Indeed, the largest history feature degree is twice the current preactivation
degree, and the next update multiplies it by one current preactivation. These
are upper bounds; cancellations or zero coefficients can reduce them.

For the upper fields, put

\[
d_t=\frac{2^{t+1}+(-1)^t}{3},\quad t\ge0.
\]

Then (d_0=d_1=1) and (d_{t+1}=d_t+2d_{t-1}). The readout update and the
upper response history imply, for (t\ge1),

\[
\deg Z^{(2),t}\le d_t,\qquad
\deg w_t\le2d_{t-1},\qquad
\deg\Delta^{(2),t}\le d_{t+1}.
\]

Consequently the output integrand has degree at most

\[
\deg(w_tH_a^{(2),t})\le2d_{t-1}+2d_t=2^{t+1}.
\]

| Step (t) | Lower (Z) degree | Lower new feature Gram degree | Upper (Z) degree | Upper (w) degree | Output integrand degree |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 4 | 1 | 2 | 4 |
| 2 | 3 | 12 | 3 | 2 | 8 |
| 3 | 9 | 36 | 5 | 6 | 16 |
| 4 | 27 | 108 | 11 | 10 | 32 |
| 5 | 81 | 324 | 21 | 22 | 64 |

Computing every lower historical pairing, including the current
\(\Delta^{(1),t}\)-\(\Delta^{(1),t}\) block, can require degree
(2\,3^t): 162 at step 4 and 486 at step 5. Computing the prediction at a final
step does not require its subsequent backward pass or every historical Gram.
Retaining the response graph still specifies those pairings exactly.

On the circle, (X_a=x_{a,1}\xi_1+x_{a,2}\xi_2), with independent standard
Gaussians (\xi_1,\xi_2). This uses the prescribed rank-two geometry exactly.
In the lower feature Gram at step (t\), the block degrees obey

\[
\deg_{\xi} (H_a^{(1),t}H_b^{(1),t})\le4\,3^{t-1},\qquad
\deg_{T_s}(H_a^{(1),t}H_b^{(1),t})\le4\,3^{t-s-1}
\quad(1\le s<t).
\]

To verify the second bound, (T_s) first enters (Z^{(1),s+1}) linearly;
each later lower update can at most triple its block degree. A triangular
Gaussian innovation representation of (T_1,T_2,\ldots) preserves these bounds:
an earlier innovation enters later sources linearly, and the same induction
applies. All lower preactivations remain odd under simultaneous sign reversal
of the two root coordinates. Odd root-degree terms therefore vanish in the
feature Grams, but this symmetry does not remove the degree growth.

## 2. An inverse-free exact source-elimination identity

Partition a centered Gaussian vector into old coordinates (u\in\mathbb R^p)
and a new block (v\in\mathbb R^q). Set

\[
A=\operatorname{Cov}(u,u),\quad
K=\operatorname{Cov}(u,v),\quad V=\operatorname{Cov}(v,v).
\]

For a polynomial (P) and a formal vector (z\in\mathbb R^q), the generating
identity is

\[
\mathbb E[e^{z^\top v}P(u)]
=e^{z^\top Vz/2}\mathbb E[P(u+Kz)].                         \tag{1}
\]

This follows by first replacing (P(u)) with (e^{s^\top u}): both sides
are (\exp(s^\top As/2+s^\top Kz+z^\top Vz/2)). Taking coefficients in
the formal vector (s) proves (1) for every polynomial. No covariance inverse
or nonsingularity hypothesis is needed.

Write (F(u,v)=\sum_\beta P_\beta(u)v^\beta), where
(\beta!=\prod_j\beta_j!). Define the finite polynomial operation

\[
\mathcal E_v F(u)
=\sum_\beta\beta![z^\beta]
 e^{z^\top Vz/2}P_\beta(u+Kz).                              \tag{2}
\]

The exponential is truncated at degree (\max|\beta|), so (2) consists only
of additions, multiplications, and coefficient extraction. Equation (1) gives

\[
\operatorname{Wick}_{\left(\begin{smallmatrix}A&K\\K^\top&V\end{smallmatrix}\right)}F
=\operatorname{Wick}_A[\mathcal E_v F].                     \tag{3}
\]

The two lowest examples expose the cross-source terms:

\[
\mathcal E_v[P(u)v_i]=\sum_kK_{ki}\partial_{u_k}P,
\]

\[
\mathcal E_v[P(u)v_iv_j]
=V_{ij}P+\sum_{k,l}K_{ki}K_{lj}\partial_{u_k}\partial_{u_l}P.
\]

Applying only the first term of the second formula would lose the old-source
correlations. The lower root coordinates have zero (K) against every reverse
source block, so the translation leaves them untouched.

An exact implementation can therefore:

1. Retain every field as a shared arithmetic graph of scalar, source, sum,
   and product nodes. Form every required formal source derivative on this
   graph before any Gaussian-coordinate substitution.
2. For a scalar query, choose the newest source block and interpret its graph
   in the ring of polynomials in that block, with old-coordinate graphs as
   coefficients. Record exact degrees and omit structurally zero coefficients.
3. Propagate the translation (u\mapsto u+Kz) through those coefficient graphs
   as truncated Taylor jets. Apply (2), memoizing identical graph/jet queries.
4. Repeat in reverse chronological order. Finish the independent circle roots
   with their even moments, (\mathbb E[\xi^{2j}]=(2j-1)!!), or use the
   memoized Gaussian recurrence below for the remaining small block.

The graph of the uncontracted recursion has (O(t^2)) nodes for fixed sample
count, since each step adds (O(t)) history terms. Forward differentiation
against all named sources gives an (O(t^3)) storage bound before contraction.
Neither statement bounds the size of the contracted Taylor-jet graphs.

For a three-source block of total degree (D), the coefficient or Taylor-jet
table has at most (N_D=\binom{D+3}{3}) entries. Multiplication of two such
tables costs at most (N_D^2) coefficient-ring operations. A conservative
two-stage implementation of (2), extracting the (v) coefficients and then
propagating the (z) jets separately, costs (O(LN_D^4)) coefficient-ring
operations for an input graph with (L) nodes. Shared derivatives and the
actual support can reduce this substantially; the bound does not assert that
they do so for the present trajectory.

At step 5 the successive lower blocks can have degrees

\[
4,\ 12,\ 36,\ 108,
\]

with respectively (35,455,9139,221815) coefficient slots. The first
elimination is small. The last one is a serious cost, even without expanding
the two remaining root variables. This identifies the bottleneck more
precisely than referring to the number of Gaussian pairings.

For comparison, integrating the newest block analytically and then using the
per-coordinate degree-exact tensor Gauss rule leaves the sufficient node counts

\[
55^2 19^3 7^3=7\,116\,726\,925\quad(t=4),
\]

\[
163^2 55^3 19^3 7^3=10\,399\,637\,471\,867\,875\quad(t=5).
\]

These are sufficient tensor-product designs, not lower bounds on all exact
methods. They do rule out treating the existing step-three tensor grid as an
inexpensive direct extension to the next two steps.

## 3. Sparse Wick arithmetic and the native implementation

For a multi-index (\alpha), select any (i) with (\alpha_i>0). Gaussian
integration by parts gives the memoized recurrence

\[
M(0)=1,\qquad
M(\alpha)=\sum_j(\alpha_j-\mathbf1_{i=j})\Sigma_{ij}
 M(\alpha-e_i-e_j),                                       \tag{4}
\]

with odd total degree zero. Terms with zero multiplicity are omitted.
Equation (4) groups repeated pairings, so its cost is (O(dM)) for (M)
distinct cached exponent keys in (d) coordinates, excluding hash-table
overheads. It is not factorial in the number of individual pairings.
Independent unit-variance roots can first be removed with their double
factorials, avoiding recursion in those coordinates.

Sparse polynomial multiplication with support sizes (a,b) costs (ab)
coefficient products and at most (\min(ab,S)) output entries, where (S)
is the number of distinct exponent sums. Expanding a product solely to take
its mean can be avoided by streaming pairs into the moment cache, but doing
so still costs (ab) pair visits and can repeat large numbers of identical
moment lookups. A later improvement should aggregate exponent sums in blocks
or use (2), rather than assume that streaming alone removes the bottleneck.

`CIRCLE_WICK_NATIVE.cpp` implements the requested bounded C ABI for the
literal sparse method. It uses eight little-endian `uint64_t` limbs, with
16 bits per exponent, for 32 Gaussian coordinates; coefficient arithmetic is
`long double`. The permitted horizons through 8 fit this packing. It performs
the same coefficient convolutions and (4) as the Python implementation.
Covariance extension preserves the cache exactly when the old covariance
block is unchanged. A changed old block clears it. Independent-root handling
requires an identity root covariance block and zero root/source cross blocks.

The implementation guards elapsed time, polynomial support, cached moment
calls, exponent overflow, recursion depth, nonfinite arithmetic, and allocation
failure. A guard terminates evaluation; it does not delete terms. The time
guard is checked in bounded operation batches, so it has the usual small
polling overshoot. C functions return negative codes with `wick_error()` on
failure; `wick_eval` returns zero on success and `poly_mul` returns the support
size. Source differentiation remains in the parent Python program.

The compiler check used `g++ -std=c++11 -O3 -Wall -Wextra -pedantic -fPIC
-shared`. Tiny deterministic checks passed for polynomial multiplication,
cancellation, coordinate 31 packing, exponent and support guards, independent
root factoring, singular Gaussian covariance, preservation of old cached
moments after extension, and the strict moment-call limit. No network,
population trajectory, or grid configuration was run for those checks.
Hash-table output order is unspecified, so later floating sums can differ from
Python's insertion order. The mathematical polynomial is unchanged; bitwise
identity of an entire floating trajectory is not asserted.

## 4. A compressed contraction with an explicit accuracy criterion

This is an implementation design, not an evaluated solver. It uses the same
finite polynomial recursion and retains the original derivative graphs.
Compression is an additional numerical approximation and must be reported.

For independent standard Gaussian coordinates (\xi_1,\ldots,\xi_d), define
the normalized Hermite polynomials by

\[
e^{sx-s^2/2}=\sum_{n\ge0}\operatorname{He}_n(x)s^n/n!,
\qquad h_n=\operatorname{He}_n/\sqrt{n!}.
\]

Taking the expectation of two generating functions gives (e^{st}), hence
(\mathbb E[h_m(\xi)h_n(\xi)]=\mathbf1_{m=n}). Thus a coefficient tensor

\[
P(\xi)=\sum_\alpha p_\alpha\prod_j h_{\alpha_j}(\xi_j)
\]

satisfies (\mathbb E[P]=p_0) and
(\mathbb E[PQ]=\sum_\alpha p_\alpha q_\alpha).

A tensor train stores

\[
p_\alpha=A_1[\alpha_1]A_2[\alpha_2]\cdots A_d[\alpha_d],
\]

where the intermediate matrix dimensions are the train ranks. If every rank
is at most (r), storage is at most
(r^2\sum_j(D_j+1)) entries for coordinate degree bounds (D_j).

The product coefficients are explicit. Multiplying the two generating
functions and extracting coefficients gives

\[
h_m h_n
=\sum_{k=0}^{\min(m,n)}
 k!\binom mk\binom nk
 \sqrt{\frac{(m+n-2k)!}{m!n!}}\ h_{m+n-2k}.                \tag{5}
\]

Apply (5) locally to pairs of cores; the exact product ranks are at most the
products of the input ranks. A sum uses block-diagonal cores and adds ranks.
Thus a zero-truncation tensor train is an exact finite representation.
Its ranks can grow until it is as expensive as a full tensor.

Orthogonal QR/SVD rounding supplies an explicit local (L^2) certificate.
At each cut, discard singular values whose squared sum is (\delta_j^2).
Because the retained surrounding cores are isometries, the local matrix
Frobenius error is exactly (\delta_j) in the full coefficient tensor.
The triangle inequality alone gives the sufficient bound

\[
\|P-\widetilde P\|_{L^2}\le\sum_j\delta_j.                \tag{6}
\]

This deliberately uses a bound that does not require invoking a sharper
tensor-train error theorem. Floating QR/SVD errors must be included separately
if a certified numerical enclosure is claimed.

For an inner product, if the errors are (\epsilon_P,\epsilon_Q), then

\[
|\langle P,Q\rangle-\langle\widetilde P,\widetilde Q\rangle|
\le\epsilon_P\|\widetilde Q\|_2
 +\epsilon_Q\|\widetilde P\|_2+\epsilon_P\epsilon_Q.       \tag{7}
\]

There is also an explicit multiplication bound. For coordinate degree vectors
\(D,E\), let (L_{mnk}) be the coefficient in (5), and define

\[
K(D,E)^2=\prod_j\sum_{m=0}^{D_j}\sum_{n=0}^{E_j}
                   \sum_{k=0}^{\min(m,n)}L_{mnk}^2.
\]

This is the squared Frobenius norm of the finite bilinear multiplication
tensor. Cauchy--Schwarz therefore gives

\[
\|PQ\|_2\le K(D,E)\|P\|_2\|Q\|_2,
\]

and consequently

\[
\|PQ-\widetilde P\widetilde Q\|_2
\le K(D,E)
 (\epsilon_P\|\widetilde Q\|_2
 +\epsilon_Q\|\widetilde P\|_2+\epsilon_P\epsilon_Q).       \tag{8}
\]

Equations (6)--(8), applied at every arithmetic-graph node, bound the fixed-
coefficient contraction error. They can be conservative at high degree; a
failed error budget is an inconclusive computation, not a fitting result.

Degree-exact quadrature values give an alternative tensor basis. Pointwise
core multiplication then avoids the local Hermite linearization sum in (5).
Choose enough nodes to integrate the square of every represented field
exactly, absorb square roots of the quadrature weights when rounding, and
use (6)--(7) for the resulting weighted Euclidean norm. Source derivatives are
still evaluated from their original graphs. This is deterministic integration,
but requires accurate quadrature nodes and a separate floating-error budget.

For orientation, every lower field needed to form the step-5 forward source
Gram fits per-coordinate degrees

\[
(162,162;\underbrace{54,54,54}_{T_1};
\underbrace{18,18,18}_{T_2};
\underbrace{6,6,6}_{T_3};\underbrace{2,2,2}_{T_4}).
\]

The sum of physical mode sizes is (578). A single train of rank (r)
therefore needs at most (578r^2) coefficients. Including the complete lower
backward step 5 raises this sum to (866). Complete upper fields through
step 5 fit the sufficient mode-size sum

\[
3(44+12+6+4+2)=204,
\]

for the independent innovation blocks of (G_0,G_2,G_3,G_4,G_5).
These storage counts are useful, but they are not rank bounds. Even pointwise
multiplication of two rank-(r) trains creates rank (r^2); a naive dense
QR/SVD sweep can cost (O((\sum_j(D_j+1))r^6)). A modest stored tensor can
therefore still be expensive to multiply. No practical rank bound is proved
here for either step 4 or step 5.

## 5. Preserving source derivatives and propagating scalar errors

Primal (L^2) accuracy alone cannot justify the source-response coefficients.
For example, if (G_1=G_0) on a singular support, (P=G_1-G_0) has zero
(L^2) norm but (\partial_{G_1}P=1). Removing (P) before differentiating
would change the response. Keep the original formal-source graph, derive
each required partial there, and certify that derivative's contraction
separately. Never infer an off-support derivative from a whitened primal
representation.

Likewise, local tensor-rounding errors do not automatically bound the final
prediction: they perturb the scalar response coefficients and future source
covariances. A rigorous implementation can retain the exact arithmetic graph
with interval scalar coefficients, using a compressed tensor only as a local
moment-evaluation device. The following elementary, possibly conservative,
majorants make this an explicit end-to-end design.

For (P(g)=\sum p_\alpha g^\alpha), set
(\|P\|_{\mathrm{coef},1}=\sum|p_\alpha|). This norm is submultiplicative.
An upper bound is propagated through the unexpanded graph using sums for
addition and products for multiplication. If
(\max_{ij}|\Sigma_{ij}|\le\sigma), each Wick monomial of degree (2j) has
absolute value at most ((2j-1)!!\sigma^j). Define

\[
M_D(\sigma)=\max_{0\le j\le\lfloor D/2\rfloor}
 (2j-1)!!\sigma^j,
\]

with the (j=0) term equal to one. Then

\[
|\operatorname{Wick}_{\Sigma}P|
\le\|P\|_{\mathrm{coef},1}M_D(\sigma)
\quad(\deg P\le D).                                    \tag{9}
\]

If two PSD covariances differ by (E), differentiating their Gaussian
generating polynomials gives

\[
\frac{d}{ds}\operatorname{Wick}_{\Sigma+sE}P
=\frac12\sum_{i,j}E_{ij}
 \operatorname{Wick}_{\Sigma+sE}[\partial_i\partial_jP].
\]

The formula is a polynomial identity and remains valid on singular supports.
Integrating along the covariance segment and using
(\sum_{i,j}\|\partial_i\partial_jP\|_{\mathrm{coef},1}
\le D(D-1)\|P\|_{\mathrm{coef},1}) yields

\[
|\operatorname{Wick}_{\Sigma+E}P-\operatorname{Wick}_{\Sigma}P|
\le\tfrac12\|E\|_{\max}D(D-1)
 \|P\|_{\mathrm{coef},1}M_{D-2}(\sigma).                  \tag{10}
\]

For (D<2) this contribution is zero. The bound on (sigma) must cover
both endpoint covariances; it then covers their segment.

For uncertain scalar graph coefficients (c_k\) with radius (\rho_k),
differentiate the graph with respect to (c_k), bound its coefficient norm
throughout the coefficient box, and apply (9). The sum of those bounds times
(\rho_k), the covariance contribution (10), and the local tensor error is a
valid enclosure radius for the scalar query. Propagate these intervals through
the supplied recursion in causal order. This procedure bounds errors in future
coefficients and source Grams rather than silently freezing them at approximate
values. Its degree and coefficient majorants may be too pessimistic to finish;
that is a declared limitation, not permission to omit them.

A local tensor evaluator may choose any explicitly factored PSD reference
covariance and include its discrepancy in (10). In particular, numerical
factorization need not silently decide the true rank. The reference covariance
is an evaluation device, while the interval covariance still encloses the
unmodified recursion. If the resulting error interval is too wide, higher
precision, smaller tensor truncation, or exact Wick evaluation is required.

The minimal implementation uses one contraction context per unchanged layer
covariance. Its persistent scientific state is the named-source arithmetic
graph and interval scalar coefficients. A context consists of a reference
factor \(\overline\Sigma=LL^\top\), a common independent Gaussian basis,
and a cache of tensor trains for requested graph nodes and derivative nodes.
Each source leaf \(g_i\) becomes \(\sum_jL_{ij}\xi_j\), which has an exact
rank-at-most-two tensor representation before arithmetic is applied. Compute
all source Gram, response derivative, and prediction queries sharing that
covariance together. A covariance extension invalidates this numerical tensor
cache, but leaves the original response and derivative graphs intact.

This design permits a global PSD factor in each context; it does not need
conditional covariance inversion or identification of the true source rank.
The factorization residual is included in (10). Prefer a PSD reference formed
as the Gram of the actual approximate feature tensors, and account for their
contraction errors, rather than silently replacing entries of the true Gram.
If factorization or its error bound fails, the context returns an unresolved
numerical gate.

Global rotation of the reverse sources loses the useful chronological block
degree bounds, but a less expensive bound than the full Gaussian total degree
still holds. All reverse-source variables together have degree at most
\(3^{t-2}\) in \(Z^{(1),t}\), for \(t\ge2\): the first such degree is one,
and each later update at most triples it. The lower step-5 feature tensors
therefore have root degree at most 162 and total reverse-source degree at most
54. With all 12 old reverse-source coordinates rotated, a sufficient sum of
mode sizes is \(2\cdot163+12\cdot55=986\), compared with 578 in chronological
innovation coordinates. This is a storage bound conditional on train ranks,
not a rank guarantee.

A fixed maximum rank, local rounding tolerance, and coefficient-interval width
are separate controls. Raise the rank or precision when the final error budget
fails. A resource stop must preserve the last completely certified prediction;
it must not continue with an uncertified scalar value. This is the concrete
all-step extension proposed here, with a declared possibility of rank or error
budget failure.

If final prediction bounds are (|f_a-\widehat f_a|\le\epsilon_a), a direct
loss enclosure is

\[
\frac13\sum_a\max(|\widehat f_a-y_a|-\epsilon_a,0)^2
\le\mathcal L\le
\frac13\sum_a(|\widehat f_a-y_a|+\epsilon_a)^2.
\]

A hitting claim requires the upper bound to meet the specified target. Merely
observing stabilization under rank refinement is a diagnostic, not this
certificate.

## 6. Current conclusion and implementation order

The native sparse engine is the concrete completed accelerator. Its algebra
is unchanged, and its bounded unit checks passed. Its trajectory performance
belongs to the supervisor's separate run, not to this note.

The next exact structural improvement is (2), first for the newest block with
degree at most four, while keeping all derivative graphs. This can reduce the
support burden without changing the model. A complete implementation must
measure its intermediate graph and jet sizes before claiming that it handles
step 4 or step 5 economically.

If exact ranks or supports exceed the resource budget, a deterministic tensor
train with (6)--(10) provides a specified numerical-accuracy route. It does not
establish a finite-degree closure, remove history, or justify discarding source
derivatives. Practical success for the requested full grid remains unproved by
this static analysis.

## 7. Exact anisotropic cubature after later-source elimination

Suppose the later reverse-source blocks have been eliminated exactly at step 4,
leaving the two independent root coordinates \(\xi\) and three whitened
coordinates \(u\) of \(T_1\). Every remaining monomial satisfies

\[
\deg_\xi+2\deg_u\le108,\qquad\deg_u\le36.                 \tag{11}
\]

One way to verify the first inequality before elimination is to give the roots
weight one and each source block \(T_s\) weight \(2\,3^{s-1}\). The lower
preactivation at step \(t\) then has weighted degree at most \(3^{t-1}\).
Conditional means of later sources are linear in earlier ones and conditional
covariances are constants; exact elimination therefore cannot increase this
weighted degree. The separate \(T_1\)-degree bound was proved above.

Write \(Q_n\) for the normalized \(n\)-point Gaussian rule, exact through
degree \(2n-1\). Let the five base rules be

\[
B=(Q_{35},Q_{35},Q_{10},Q_{10},Q_{10}),
\]

and their upgraded versions be

\[
H=(Q_{55},Q_{55},Q_{19},Q_{19},Q_{19}).
\]

The following six-grid formula is exact on (11):

\[
\sum_{i=1}^5 H_i\mathop{\otimes}_{j\ne i}B_j
-4\mathop{\otimes}_{j=1}^5B_j.                            \tag{12}
\]

For proof, expand the full high rule as the product of \(B_i+(H_i-B_i)\).
Formula (12) retains terms with at most one difference. A root difference
annihilates degree below 70; a source difference annihilates degree below 20.
Two root differences require root degree at least 140, a root and source
difference require weighted degree at least \(70+2\cdot20=110\), and two
source differences require source degree at least 40. Each contradicts (11).
Thus all omitted terms vanish on the desired polynomial space.

The six product grids require 12,057,500 evaluations if common nodes are not
merged. All required lower forward-source Gram and derivative integrands are
even under \(\xi\mapsto-\xi\), so evaluating one representative of each
root sign pair reduces this to 6,033,100. These particular integrands also
vanish at \(\xi=0\), reducing the count further to 6,024,400 if those points
are skipped. The absolute sum of the six combination coefficients is nine,
so cancellation is present and should be checked in the selected precision.

A slightly smaller exact design uses one-dimensional order lists

\[
(1,7,28,55)\quad\text{on each root axis},\qquad
(1,3,10,19)\quad\text{on each source axis}.
\]

Here is a complete rule-generation recipe, requiring no nestedness. If
\(n_{j,l}\) is the order at level \(l\), define \(a_{j,0}=0\) and
\(a_{j,l}=n_{j,l-1}\) for \(l>0\), and form the downward-closed index set

\[
\Lambda=\{l:a_{1,l_1}+a_{2,l_2}
 +2\sum_{j=3}^5a_{j,l_j}\le54,\quad
 \sum_{j=3}^5a_{j,l_j}\le18\}.
\]

With the predecessor of the first rule taken to be zero, sum the tensor
products of successive rule differences over \(l\in\Lambda\). On an even
monomial with exponents \(2k_j\), a level difference can contribute only
when \(a_{j,l_j}\le k_j\). Inequality (11) then includes every possibly
nonzero tensor difference. All odd monomials vanish because every
one-dimensional rule is symmetric. This proves exactness.

For implementation, combine repeated full tensor grids first. The coefficient
of level \(l\) is

\[
c_l=\sum_{e\in\{0,1\}^5:\ l+e\in\Lambda}(-1)^{|e|},
\]

where indices beyond an order list are excluded. The explicit integer counts
for these lists are 114 nonzero grids, 9,568,338 unmerged evaluations, or
4,786,914 after root sign pairing. Omitting the zero-root evaluations gives
4,781,424. The coefficient absolute sum is 129 and the largest absolute
coefficient is four. This greater cancellation is a disadvantage relative to
the simpler six-grid rule. These counts came from finite index enumeration,
not a population trajectory or a test of numerical stability.

At step 5, even if every later source is first eliminated exactly, the analogous
bounds are \(\deg_\xi+2\deg_u\le324\) and \(\deg_u\le108\). The full
\(163^2 55^3\) tensor has 4,420,417,375 nodes. A six-grid formula with base
orders \((107,107,28,28,28)\) and upgraded orders \((163,163,55,55,55)\)
is exact by the same difference argument. It still requires 2,498,100,752
unmerged evaluations, or 1,249,147,984 after root sign pairing. Exact sparse
cubature is a useful step-4 improvement, but these designs do not make a full
step-5 grid campaign inexpensive.

## 8. Fixed-root polynomial cost and the implemented tensor prototype

At a fixed root value, the degree bound improves because root powers are
numeric coefficients. In chronological innovation blocks \((U,V,W)\), the
step-4 lower preactivation has weighted degree at most nine with weights
\((1,2,6)\) and block degrees at most \((9,3,1)\). The corresponding
feature has weighted degree at most 18 and block degrees at most \((18,6,2)\).
This follows by starting the step-2 preactivation at degree one in \(U\),
and assigning each subsequent new block twice the preceding weighted degree.

For block degrees \(k_j\), three coordinates contribute
\(\binom{k_j+2}{2}\) monomials. Summing the products of these counts over
the stated weighted budgets gives 1,212 preactivation slots and 36,246 feature
slots at step 4. A direct sparse square therefore has at most 1,468,944
coefficient-pair visits per root value, before structural sparsity is used.
Hermite feature coefficients would then yield the source Gram by a dot product.

Keeping only the \(U\) coefficients would give 220 preactivation and 1,330
feature slots, but it omits the coefficient polynomials of the \(V,W\)
Hermite modes. Those modes also contribute to the Gram. Their omission is
not an exact integration strategy.

At step 5 the weights are \((1,2,6,18)\), the preactivation weighted degree
is 27 with block bounds \((27,9,3,1)\), and the feature weighted degree is
54 with block bounds \((54,18,6,2)\). The respective counts are 402,556 and
52,681,218. Exact fixed-root expansion therefore also has a large step-5
growth. These are combinatorial upper bounds, not observed support sizes.

`CIRCLE_WICK_TT.py` now provides a bounded Gaussian-collocation tensor-train
prototype. It has exact weighted-core arithmetic for constants, coordinates,
linear Gaussian forms, addition, scaling, Hadamard products, expectations,
inner products, and appending inactive independent axes. Per-axis degree
metadata rejects underresolved Gaussian integrals. Weighted QR/SVD rounding
returns measured discarded tails and fails if its rank cap cannot meet the
requested local tolerance. Raw core and total allocation guards precede dense
product construction. All operations return new trains.

The propagated `error_bound` concerns tensor compression in the fixed weighted
grid norm in exact arithmetic. It explicitly excludes float64 quadrature and
factorization errors and external scalar/covariance feedback. The simple
pointwise product bound can be very pessimistic or infinite; this is exposed
instead of reported as a certified small error. Time guards are cooperative
around LAPACK calls, so a single call can overshoot its time budget.

Tiny deterministic tests passed for Gaussian moments, weighted products,
linear forms, measured SVD tail bounds, rank and degree gates, inactive axes,
and allocation gates. No trajectory was run for this prototype by this scoped
agent. The base engine's Hadamard multiplication still materializes a
rank-product core. Two optional helpers address distinct limitations below.

### Polynomial-space preservation

Let axis \(j\) have Gaussian nodes \(x_{j,i}\), positive weights \(w_{j,i}\),
and order \(n_j\). If the intended field has degree at most \(D_j<n_j\)
on that axis, form the matrix

\[
(V_j)_{i,k}=\sqrt{w_{j,i}}\,
  \frac{\operatorname{He}_k(x_{j,i})}{\sqrt{k!}},
\qquad 0\le k\le D_j.
\]

Here \(\operatorname{He}_k\) is the probabilists' Hermite polynomial. Its
orthogonality, together with Gaussian polynomial exactness through degree
\(2n_j-1\), gives \(V_j^\top V_j=I\) in exact arithmetic. Therefore
\(P_j=V_jV_j^\top\) is an orthogonal projection. Apply \(P_j\) to the
physical axis of the \(j\)-th core. Applying this operation to every core
realizes the tensor-product projection \(P=\bigotimes_jP_j\), without
changing tensor ranks. If \(F\) is the intended weighted nodal tensor and
\(\widehat F\) its numerical approximation, then \(PF=F\), so

\[
\|F-P\widehat F\|_2
=\|P(F-\widehat F)\|_2
\le\|F-\widehat F\|_2.
\]

`CIRCLE_WICK_TT_POLYNOMIAL.py` implements this projection using analytic
Hermite recurrence columns, not a QR-produced replacement basis. It checks
the computed column Gram defect, retains the intended per-axis degrees,
and records per-core removed norms. These norms are gauge-dependent
diagnostics, not a global tensor-error estimate. Finite-precision projection
errors are not certified by the exact-arithmetic inequality above.

Projecting before a Hadamard product removes off-polynomial weighted-node
components before division by tiny square-root weights. Projecting after a
round removes such components introduced by QR/SVD. This is a stabilization
of the intended polynomial representation, not truncation of intended
polynomial degrees. A tiny deterministic test at Gaussian order 55 restored
the eighth moment of a standard Gaussian to within \(6\cdot10^{-13}\) after
an artificial weighted-tail perturbation; the unprojected repeated product
was severely corrupted. This is an algebra check, not trajectory evidence.

### Bounded zip-up multiplication

For weighted cores \(A_j[a,i,c]\) and \(B_j[b,i,d]\), the exact product core
is

\[
C_j[(a,b),i,(c,d)]
=\frac{A_j[a,i,c]B_j[b,i,d]}{\sqrt{w_{j,i}}}.
\]

`CIRCLE_WICK_TT_ZIP.py` does not materialize \(C_j\). Instead, given the
compressed-prefix carry \(L_j[s,a,b]\), it forms

\[
M_j[(s,i),(c,d)]
=\sum_{a,b}L_j[s,a,b]\,
  \frac{A_j[a,i,c]B_j[b,i,d]}{\sqrt{w_{j,i}}}.
\]

The retained left singular vectors become the next left-orthonormal core;
the retained singular values times right singular vectors become the new
carry. With comparable operand and retained ranks \(r\), the matrix and
contraction intermediates require \(O(nr^3)\) entries, rather than the
\(O(nr^4)\) entries in a raw product core. This is a memory improvement,
not a general low-cost theorem: contracting the matrix can require
\(O(nr^4)\) arithmetic and its dense SVD can still dominate.

The local discarded singular-value tail \(\delta_j\) is not by itself a
global tensor-error bound because the untouched right cores need not be
orthonormal. The helper uses the explicit bound

\[
B_j=\prod_{k>j}\|C_k\|_F,\qquad
\|C_k\|_F^2
=\sum_i\frac{\|A_k[:,i,:]\|_F^2\|B_k[:,i,:]\|_F^2}{w_{k,i}}.
\]

Indeed, the right-interface contraction has operator norm at most \(B_j\),
while the already retained left cores are isometric. The error introduced
at cut \(j\) is consequently at most \(\delta_jB_j\). Telescoping the
successive truncations gives total compression error at most
\(\sum_j\delta_jB_j\). Assigning every cut at most \(\varepsilon/(d-1)\)
therefore yields an absolute error budget \(\varepsilon\), where \(d\)
is the number of Gaussian axes. The implemented budget is

\[
\varepsilon=\texttt{atol}
 +\texttt{rtol}\,\|\widehat F\|_2\|\widehat G\|_2.
\]

The product of operand norms is an explicitly chosen reference scale;
it is not the norm of their pointwise product, so this formula is not a
relative-product-error guarantee. Existing operand compression errors are
propagated by the base engine's product bound. Degree, allocation, rank,
and cooperative time guards remain active. The right-environment bounds
can be conservative, particularly in redundant gauges. A rank cap that
cannot satisfy them raises an error instead of forcing truncation.

Tiny deterministic tests passed for dense product agreement, a genuinely
nonzero discarded tail bounded by the reported sum, class/degree preservation,
rank rejection, zero products, and a product that stays below a 300-entry
core limit while raw product construction exceeds it. This helper still
uses float64 and needs the polynomial projection described above for
high-order weighted nodal arithmetic; no floating-error or global-feedback
certificate follows from these local checks.

## 9. A bounded rule extension is not a conditioning remedy

The optional `CIRCLE_WICK_TT_EXTENDED.py` keeps the baseline engine unchanged.
It provides a compatible grid factory, square-root-weight polynomial projection,
and balanced weighted multiplication, with an explicit maximum axis order 487.
For a Gaussian node \(x_i\) of order \(n\), normalized weights can be recovered
from the normalized Hermite polynomial \(h_{n-1}=\operatorname{He}_{n-1}/\sqrt{(n-1)!}\):

\[
\log w_i=-\log n-2\log|h_{n-1}(x_i)|.
\]

The helper evaluates this recurrence in long double, stores logarithmic and
long-double weights, and stores their square roots in float64. The common
weight-normalization correction is reported. At order 487, a tiny rule check
gave minimum log-weight \(-939.7123691887\), minimum square-root weight
\(8.7912725126\cdot10^{-205}\), and 26 weights that the ordinary float64
rule had underflowed to zero. The recovered full weighted Hermite basis had
maximum column-Gram defect \(1.23\cdot10^{-13}\).

The product uses

\[
\frac{A_iB_i}{\sqrt{w_i}}
=\left(\frac{A_i}{w_i^{1/4}}\right)
 \left(\frac{B_i}{w_i^{1/4}}\right),
\]

so it does not first form a weight-sized intermediate that underflows before
division. A non-shortcut constant-product test retained every tail entry with
maximum relative discrepancy \(4.45\cdot10^{-16}\). Low-degree Gaussian
moments, the degree-486 Hermite norm and mean, and small multiaxis products
also passed bounded algebra tests. The original zip-up helper is not directly
compatible with the extended rule: its weight logarithms and multiplication
ordering would also need adaptation.

This only removes one representation limit. It neither makes large-degree
moments well-conditioned nor establishes a stable step-6 trajectory. The
formal lower-feature mode counts are already

\[
\sum_j n_j=7\cdot3^{K-1}+3K-4,
\]

namely 1,715 at horizon \(K=6\) and 137,807 at \(K=10\). Thus even a pure
coefficient tensor train with fixed bond rank has exponential-in-horizon
physical storage unless additional, explicitly controlled approximation is
introduced. The helper deliberately makes no step-10 claim.

## 10. Why ordinary L2 rounding can fail before later products

Polynomial-space projection removes forbidden per-axis modes. It does not
remove numerical errors in allowed high-degree modes. Those errors can be
small in Gaussian \(L^2\) and large after multiplication. For normalized
Hermite polynomials and \(n\) divisible by three, the coefficient of
\(h_{4n/3}\) in \(h_n^2\) is

\[
g_n=\frac{\sqrt{(n!)^2(4n/3)!}}
{(n/3)!((2n/3)!)^2}.
\]

Consequently, the perturbation \(e=\varepsilon h_n\) satisfies
\(\|e\|_2=|\varepsilon|\), but
\(\|e^2\|_2\ge\varepsilon^2g_n\). At \(n=81\),
\(\log_{10}g_n=37.060643138\): an allowed coefficient error of
\(10^{-17}\) can therefore have a squared-error norm exceeding 1,149.
This is an exact-algebra lower bound evaluated from factorials, not a diagnosis
of any specific trajectory. Merely changing ordinary SVD from nodal to
orthonormal Hermite coordinates cannot remove this problem: the two SVD
norms are isometric in exact arithmetic.

A coherent stronger-norm prototype would instead store Hermite coefficient
cores from the start. For positive per-axis scales \(\rho_j\), define

\[
\|F\|_{\rho}^2
=\sum_{\alpha}|F_{\alpha}|^2
  \prod_j\rho_j^{2\alpha_j},\qquad
F=\sum_{\alpha}F_{\alpha}\prod_jh_{\alpha_j}(\xi_j).
\]

Scaling each core's physical row \(k\) by \(\rho_j^k\) permits weighted
QR/SVD rounding. A local error measured in this norm suppresses high-mode
coefficient errors by the inverse scale. Starting from nodal cores and
transforming them anew after every operation is insufficient: the conversion
can already insert small high-mode errors before the weights are applied.

No unchecked hypercontractive theorem is needed to give a finite-degree
product-error bound. If \(g_{p,q,k}\) is the exact Hermite product coefficient,
form for each axis the finite matrix

\[
M_j[k,(p,q)]
=g_{p,q,k}\,
\frac{\rho_{\mathrm{out},j}^{k}}
{\rho_{F,j}^{p}\rho_{G,j}^{q}},
\]

over the retained operand degrees, with all output degrees through their sum.
The scaled product coefficient tensor is obtained by applying
\(\bigotimes_jM_j\) to the paired operand coefficient tensor. Hence

\[
\|FG\|_{\rho_{\mathrm{out}}}
\le C\|F\|_{\rho_F}\|G\|_{\rho_G},\qquad
C=\prod_j\|M_j\|_{2\to2}
\le\prod_j\|M_j\|_F.
\]

Every constant here is explicitly computable from finite factorial expressions.
The usual three-term product-error bound then holds with this \(C\), replacing
the enormous minimum-node-weight factor. Log-factorial construction of the
scaled coefficients avoids first materializing an overflowing unscaled Gaunt
coefficient. A reverse pass through the exact arithmetic DAG can assign stronger
operand norms before products and permit only contractive scale reductions
toward the final moment norms. This remains a proposed prototype, not a proved
inexpensive or stable full-history solver.

Exact chronological weighted-degree support gives a second possible safeguard.
In Hermite coordinates, the monomial-to-Hermite transformation only lowers each
coordinate's degree, so the previously derived support budgets remain valid.
However, preserving them through TT rounding is not a small projection patch.
A mask for \(\sum_j a_j\alpha_j\le D\) can be represented by a cumulative-
degree automaton with bonds up to \(D+1\); multiplying this mask into a train
can increase its bonds by that factor. Truly degree-preserving QR/SVD instead
requires sparse degree-labeled bond blocks, with a slack-degree coordinate
when the support is an inequality rather than a single homogeneous degree.
That is a separate implementation effort. Strong weighted norms can suppress
unphysical high combined grades but do not enforce their coefficients to be
exactly zero.

### Implemented fixed-scale coefficient prototype

`CIRCLE_WICK_TT_HERMITE.py` now implements a bounded version of the coefficient
route, using a fixed \(\rho\ge1\), default \(\rho=2\), rather than a
reverse-DAG norm schedule. Its factory wraps the baseline engine without
editing it. Each physical row stores \(\rho^k\) times its normalized Hermite
coefficient. Constants and linear Gaussian forms are created directly in these
coordinates; there are no nodal-to-coefficient transforms.

Finite Hermite multiplication uses

\[
h_p h_q
=\sum_{r=0}^{\min(p,q)}
\frac{\sqrt{p!q!(p+q-2r)!}}{r!(p-r)!(q-r)!}\,h_{p+q-2r},
\]

with the scaled-core coefficient multiplied by \(\rho^{-2r}\).
Gaussian expectations select physical mode zero, while Gaussian inner products
remove the scale in each operand before pairing. The ordinary `norm()` is
therefore the natural Gaussian norm required by source-function Gram–Schmidt;
`strong_norm()` exposes the scaled coefficient norm. Both use QR sweeps to
avoid cancellation in an unrounded block-diagonal sum representation.

QR/SVD rounding acts on the scaled cores. Its absolute strong-norm budget is

\[
\texttt{atol}+\texttt{rtol}\,\|\widehat F\|_{L^2(\gamma)},
\]

not a relative tolerance against a possibly huge strong norm. This distinction
prevents an enormous strong norm from automatically authorizing a large natural
error. The requested and measured norms are both identified in metadata. After
rounding, physical modes beyond the already known per-axis degree are set to
zero; this is a contractive projection in the strong norm. Constructors reject
nonzero coefficients outside their declared per-axis degree so that subsequent
products cannot silently omit them.

The product-error constant is the explicit product of finite scaled-Gaunt
Frobenius bounds described above. Existing strong-norm errors are propagated
through that constant; because \(\rho\ge1\), a strong-norm error also bounds
the natural Gaussian error. Finite Gaunt tensors, their cache, raw product cores,
working memory, ranks, and cooperative operation time all have explicit guards.
The implementation still materializes rank-product cores. It does not claim
uniform product stability for the fixed choice \(\rho=2\).

Tiny deterministic tests passed for natural versus strong norms, Gaussian
moments, finite Gaunt products, positive discarded strong-norm tails, rank
rejection, per-axis degree masks, and subclass preservation. The explicit
\(10^{-17}h_{81}\) test has natural norm \(10^{-17}\), strong norm about
\(2.41785\cdot10^7\), and squared coefficient 1,149.855 in mode 108.
Thus the stronger norm detects this perturbation as large; the implementation
does not artificially suppress its mathematically large square. These tests
exclude trajectory claims, floating-error certification, and all feedback
through externally supplied scalar coefficients or source covariances.

### Streamed coefficient multiplication

`CIRCLE_WICK_TT_HERMITE_ZIP.py` is a separate bounded product helper for the
coefficient backend. At a physical mode \(p\), it contracts the current
carry \(L[s,a,b]\) with the first core and applies the scaled Gaunt matrix
to the second core:

\[
J_p[s,b,c]=\sum_aL[s,a,b]A[a,p,c],\qquad
B_p[b,k,d]=\sum_q g^{(\rho)}_{p,q,k}B[b,q,d].
\]

It accumulates \(M[s,k,c,d]=\sum_{p,b}J_p[s,b,c]B_p[b,k,d]\), then
factorizes the matrix with row index \((s,k)\) and column index \((c,d)\).
If the retained prefix rank is \(r_*\) and the operand right ranks are
\(r_A,r_B\), the main matrix has \(n r_*r_Ar_B\) entries. The comparison
with \(nr^4\) raw cores becomes an \(nr^3\) bound only when operand and
retained ranks are comparable; the implementation guards the actual dimensions.

For a less conservative right-environment bound, the helper computes each
uncompressed product core's Frobenius norm without forming that core. Flatten
the first operand core into \(A_{\mathrm{flat}}[(a,c),p]\) and the second
into \(B_{\mathrm{flat}}[(b,d),q]\). Thin QR gives
\(A_{\mathrm{flat}}=Q_A R_A\) and \(B_{\mathrm{flat}}=Q_B R_B\), with
isometric \(Q_A,Q_B\). Consequently,

\[
\|C\|_F^2
=\sum_{u,v,k}\left|
  \sum_{p,q}R_A[u,p]R_B[v,q]g^{(\rho)}_{p,q,k}
\right|^2.
\]

The reduced tensor has at most
\((d_A+1)(d_B+1)(d_A+d_B+1)\) entries, independent of the fourth power
of the virtual ranks. This is an exact-arithmetic equality, not the much
looser generic Gaunt operator bound. Products of these local norms bound the
remaining right interface. Each discarded SVD tail is multiplied by its
corresponding interface bound, and the sum must meet the requested absolute
strong-norm budget. The budget's reference scale is the product of the two
natural operand norms, explicitly not the unknown product norm.

The helper preserves per-axis degree metadata and pads forbidden physical modes
with exact zeros. It retains the backend's inherited-error accounting, strict
rank and workspace gates, and cooperative time checks. It can still reject a
feasible low-rank approximation when the right-interface bound is conservative.
Tiny tests passed for dense coefficient agreement, physical-QR norm equality,
a positive discarded-tail bound, rank rejection, and a product whose raw core
exceeds a 300-entry limit while the streamed product fits. No trajectory or
global error certificate is implied. Nonfinite contractions are rejected before
zero-product classification. Because two nonzero scalar polynomial slices have
a nonzero product, a vanished local product core with two nonzero operand cores
is also rejected. A vanished accumulated prefix is conservatively rejected when
underflow cannot be distinguished from exact cancellation. Adversarial finite-
gauge overflow, local underflow, and accumulated-prefix underflow tests exercise
these failure paths; the helper does not silently replace them by a zero field.
