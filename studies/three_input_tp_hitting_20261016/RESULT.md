# Finite-step hitting: outcome of the TP-based proof search

The requested general theorem remains **open in this investigation**. The
explicit response recurrence is exact, and every finite nonfitting state has
a strictly descending gradient direction. Neither statement yet proves that
one common Euler step reaches absolute loss at most 1/2 in finitely many
updates. No counterexample to that hitting statement was obtained either.

## Exact target and allowed dynamics

Let x_1,x_2,x_3 be unit vectors in R^3, with |x_a^T x_b|<1 for distinct
indices, and let y in R^3 be arbitrary and fixed. With phi(z)=z^2/sqrt(3),
use the canonical network

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=\phi(z_a^{(1)}),\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=\phi(z_a^{(2)}),\quad
f_a=w^Th_a^{(2)}/n.
\]

A has iid N(0,1) entries, W has iid N(0,1/n) entries independently,
and w_0=0. The loss is ||f-y||^2/3. All blocks use simultaneous raw
Euler with mobilities (n,1,n). Write tau=2h/3 for physical step h.
The exact updates and their finite-program population law are those of
the user-selected explicit-geometry source. Each finite (h,K) is fixed
before the width tends to infinity. The target is

\[
\forall (x_1,x_2,x_3,y)\quad
\exists h>0\quad\exists K<\infty:
\frac13\|f_K(h)-y\|^2\le\frac12.
\]

Both h and K may depend on the fixed data but not on width. One h is
used at every step. The threshold is absolute, not half the initial loss.
If ||y||^2/3<=1/2, K=0 suffices; otherwise this is a substantive fitting
question. Planar triples are included. No frozen features, adaptive final
step, activation change, small-label assumption, or population-flow
existence premise is introduced.

## What the exact recurrence does prove about descent

At a finite step t, write r_t=f_t-y and define the two feature Grams

\[
S_{ab,t}=\mathbb E_1[H_a^{(1),t}H_b^{(1),t}],\qquad
Q_{ab,t}=\mathbb E_2[H_a^{(2),t}H_b^{(2),t}].
\]

Both are strictly positive definite at every finite t, for every fixed
step and every fixed label vector. Here is the short proof. The exact
source polynomials for Z_a^(1),t have degree-one homogeneous part X_a,
with covariance C_ab=x_a^T x_b. All lower backward increments have
ordinary source degree at least two. Thus the degree-two part of each
H_a^(1),t is X_a^2/sqrt(3). The three matrices x_ax_a^T are linearly
independent: a dependence would equate a positive combination of two
nonparallel rank-one matrices, which has rank two, with a rank-one matrix.
The two-term case would identify two input lines. Consequently no nonzero
linear combination of the lower features vanishes as a polynomial, so
S_t is positive definite.

The exact upper preactivation is its current Gaussian source G_a,t plus
terms of degree at least three. Its feature has degree-two part
G_a,t^2/sqrt(3). The current source covariance is S_t, already positive
definite. Its Gaussian triple therefore has full support, and no nonzero
combination of its coordinate squares is zero. Hence Q_t is positive
definite too. Singular covariances of the complete history cause no gap:
the support is linear, and homogeneous components of a polynomial that
vanishes there vanish separately. Projection onto the current source
triple has full support at the upper layer.

The sample tangent matrix of the actual, fully trained model is

\[
\begin{aligned}
K_{ab,t}={}&Q_{ab,t}
+S_{ab,t}\mathbb E_2[\Delta_a^{(2),t}\Delta_b^{(2),t}]\\
&+C_{ab}\mathbb E_1[\Delta_a^{(1),t}\Delta_b^{(1),t}].
\end{aligned}
\]

The extra terms are Gram matrices of tensor-product vectors, so K_t is
at least Q_t. If s denotes a fresh trial step in tau units at this fixed
state, then

\[
\mathcal L_t(s)
=\mathcal L_t-\frac{2s}{3}r_t^TK_tr_t
+\sum_{j=2}^{14}c_{j,t}s^j.
\]

This is an exact polynomial, not an asymptotic expansion: the prediction
along an affine parameter update has degree at most seven. Its coefficients
are computable from the full source-polynomial state by finite Wick sums.
For r_t nonzero, the linear coefficient is strictly negative. Thus every
such finite state admits a sufficiently short descending trial step.
POTENTIAL_ROUTE.md supplies every coefficient and the exact sufficient
step bound, along with the actual homogeneous energy identities.

This excludes an exact nonfitting stationary state at a finite iterate.
It does not establish descent for the original already chosen step, nor
exclude asymptotic loss stalling or unstable Euler overshoot.

## Why the simple geometric induction does not close

The current feature Gram need not dominate its initialized value, even
for arbitrarily small positive steps. On the actual admissible data

\[
x_1=e_1,\quad x_2=e_2,\quad x_3=e_3,\qquad y=(1,-3,-3),
\]

the exact second-step expansion is

\[
Q_{11,2}=1-72\tau^2+O(\tau^3),\qquad Q_{11,0}=1.
\]

The first update nevertheless decreases loss for all sufficiently small
tau, because f_1=tau Q_0y with Q_0 positive definite. The complete Wick
calculation is in POTENTIAL_ROUTE.md. Root independently reconstructed
the coefficient from the lower-source variance and the upper learned
response, and checked its rational evaluation. This is a counterexample
to initial-Gram domination, **not** a counterexample to fitting or to
every possible residual-direction estimate.

SOURCE_ROUTE.md derives explicit, coefficient-independent positive lower
bounds on both current feature Grams using the preserved quadratic source
terms. Their guaranteed magnitude is summable in t. It also shows exactly
why neither new Gaussian innovations nor fixed degree in the input alone
improves that guarantee. The concentration polynomials used for the latter
point are not claimed to be reachable neural states.

ALGEBRA_ROUTE.md studies optimizing the common step separately at each K.
Each fixed-K loss is a coercive univariate polynomial, with a positive-step
minimum strictly below the initial loss for nonzero y. Those minima need
not decrease with K even in constant-kernel linear gradient descent. The
report supplies an exact two-dimensional linear example. Appending a new
smaller step would change the permitted optimizer; scalar output crossings
do not control the full three-component residual either.

## The missing implication

The target still requires a mechanism forcing enough accumulated decrease
on one actual constant-step trajectory. A sufficient route would jointly
control the useful residual-direction tangent energy and the higher-order
Euler coefficients until the loss reaches 1/2. The existing finite-step
bounds do not do that. They allow an individually positive descent scale
at every finite step with no positive lower bound over the steps needed.

Even abstract scalar sequences can strictly decrease forever while
remaining above the target: multiplying a sufficiently large initial value
at step t by 1-2^(-t-2) gives a product bounded below by half its initial
value. This is only a logical illustration, not a neural-network example.
Likewise finite Wick computability does not bound the growth of higher
moments as the number of steps increases.

Accordingly the central quantifier, existence of some common h and finite
K for every admissible data set, has neither been proved nor disproved.
The finite-step closure result is unchanged. No integrated compression
theorem or small-label qualification is altered by this investigation.

## Checks and source scope

The three scoped routes were independent until their reports were frozen.
Root read all three reports completely and checked their mathematical
claims against the complete selected source. In particular root checked
the source-degree induction and singular-support argument, the Hermite
coefficient bound and Schur products, the explicit concentration-polynomial
tail estimate, the degree-fourteen descent identity, homogeneous energy
normalizations, and the small-step Gram calculation.

Exact rational checks using Python's standard-library fractions returned
the linear-example minima 81/740 and 6561/27440, zero derivatives at their
stated minimizers, and the neural Gram coefficient -72. An initial attempt
to use SymPy failed because that optional package is not installed; it
was replaced by the exact standard-library calculation. No stochastic
experiment was performed. No external convergence theorem was imported;
a primary-source literature screening did not supply a theorem used here.

The selected explicit-geometry RESULT.md was read at SHA256
d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc.
Its maintained dependency docs/02-gaussian-reuse.qmd retains SHA256
a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708,
whose complete relevant source-response proof was inspected in the preceding
geometry investigation. These are internal checks, not independent
promotion reviews. Shared book, paper, compression notes and Git index
were not changed.
