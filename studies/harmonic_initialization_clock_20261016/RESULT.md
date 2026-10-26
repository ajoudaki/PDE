# Harmonic compression with a stable initialization-only compiler

Status: internally checked, including fresh complete-chain and scoped assembly
reviews, 2026-10-16; not promoted to the paper or book.
The paper and book are unchanged. This is a new setup algorithm for the
existing Harmonic selected dynamics, not a new approximation target.

## 1. Claim and qualifications

Use the dense model, Gaussian hidden initialization, zero readout, block
mobilities, squared loss, sphere inputs, analytic activation class, positive
population feature-Gram gap and small-label assumption of the current paper.
In particular, activations may have unbounded values. All problem parameters
are fixed separately as width grows; they are not identified with each other.
Here `n` is width, `m` the training count, `d` the input dimension, `L` the
hidden depth, `Y=||y||_2/sqrt(m)>0`, `gamma` the smallest eigenvalue of the
population initialized final-feature Gram, and `beta` the paper's activation
envelope. The stationary zero-label case needs no source compiler.

The proposed compiler reads the initialized dense weights, training inputs and
labels, and the activation/domain bounds. It takes **zero dense training
steps**. It constructs the original kind of autonomous Harmonic selected
predictor, with a genuine first-layer matrix and hence a decoder for every
new point on the input sphere. No test-point list or test labels are inputs.

At every fixed confidence, eventually at each individual width, the target is

\[
\sup_{t\in[0,\infty]}\sup_{\|x\|_2=\sqrt d}
 |f_{\mathrm{Harm}}(t,x)-f_n(t,x)|\le Y/n,
\tag{1}
\]

including the fitted endpoint, with total retained real-coordinate count

\[
C(m+d)^2+
 \left(\frac Cd\right)^{d+1}
 \left(\frac{Ym}{\gamma}\right)^4[\log(en)]^{3d+2}.
\tag{2}
\]

Here the storage coefficient `C` depends only on activations and depth,
exactly as in the paper. Its value may increase; none of the displayed
parameter powers changes. The original comparison with actual independent
dense-run discrepancy is inherited from (1), in the same whole-trajectory
norm. No new pointwise-in-time ratio or endpoint lower bound is asserted.

The setup bounds below use a different convention: their implicit constants
may depend on **all separately fixed problem parameters and confidence**.
They are not asserted to be polynomial in sample size or inverse gap. The
unsimplified construction and operation ledger expose those dependencies.

| Quantity | Sufficient asymptotic bound at fixed parameters |
| --- | --- |
| Actual dense training steps | zero |
| Setup bit work, excluding supplied-data and activation-evaluator work | `n^(2+o(1))` |
| Peak setup memory in bits, excluding evaluator scratch and supplied descriptions | `n^(2+o(1))` |
| Numerical precision for the formal initialized source calculation | `O(log(en)^3)` bits |
| Maximum intermediate integer/precision length for the complete compiler | `O(log(en)^3 + log(en)^(3d/2+2))` bits |
| Bits per fixed retained compiled coefficient | `O(log(en))` |

The dimension-dependent intermediate integer length comes from exact rational
linear algebra on the temporary Harmonic source space. It is not a demand for
that many accurate digits in each retained coefficient. Neither this bound nor
the subpolynomial temporary order is a claim of useful float64 performance.

Real input values and activations are supplied to requested absolute accuracy;
their actual evaluation work and peak scratch are separately charged. The
algorithm requests activation values, not an unpriced high-derivative oracle.
Analyticity alone does not imply a computational representation of an arbitrary
real function. These are the same computational qualifications as the approved
Taylor dependency. The autonomous runtime is the paper's exact-real ODE; no
finite-precision integration guarantee for infinitely many updates is claimed.
If each supplied-value and activation evaluation has cost polynomial in
the requested precision (with fixed evaluator constants), their total
charged work also fits `n^(2+o(1))`; without such a
representation assumption their actual costs must remain explicit.

The sufficient width can increase. In addition to the original whole-sphere
source event, the proof uses a quantitative source event for a deterministic
quadrature list whose size grows polylogarithmically with width. The finite
gate and its eventual satisfiability are checked below. This preserves
Harmonic's existing eventual qualification, not its identical numerical
threshold or identical underlying event.

## 2. Construction and proof architecture

The whole-sphere analytic theorem still determines the small Harmonic source
space. A separate finite-node analytic theorem is used only to **compute** its
coefficients. Confusing these two roles would either lose unseen-input coverage
or import an unjustified whole-sphere analytic clock.

### Original spatial approximation; finite computational access

Locally write `lambda=gamma/m` and `ell=log(en)`. Use the original
`T=32 ell/lambda`, transfer tolerance and source radii:

\[
r_t=\frac{\lambda}{\beta^{30L}Y^2\sqrt{(d+3)\ell}},\qquad
r_q=\frac1{\beta^{3L}\sqrt{(d+3)\ell}},\qquad
M_n=\beta^{6L}\sqrt n.
\tag{3}
\]

The mode set is the original anisotropic Chebyshev--harmonic set, with
certified rational inward approximations to its positive radii and upward
approximation to its cutoff. These avoid undecidable equality tests at a
real-valued cutoff. Radius contraction by at most two changes only numerical
factors in the count. Let `N` be the resulting coefficient count, `N_t` the
number of temporal quadrature points, and `N_x` the number of spatial points.
Their full formulas, numerical construction and error allocations are in
`SPATIAL_RECONSTRUCTION.md`.

For a single consistent tolerance, let `eta` be the canonical tolerance in
`cp:selected-tolerance` and use
`eta_0=eta/[10^8(1+beta^(3L)+beta^(4L))^3]` in both spatial reconstruction
and assembly. Every implementation uses conservative rational bounds on these
positive tolerances. Source coefficient error is chosen below both modules'
budgets; initialized-map rounding is chosen below both modules' budgets, and
the **same** rounded contracted map forms all corresponding image generators.
The reconstruction mass in numerical budgets is bounded by the computable
quantity `N max_j sqrt(h_j)`, where `h_j` is the dimension of degree-`j`
spherical harmonics. No exact supremum computation is required.

The modules share the actual quadrature grid: for `d>=2`, in the finite-node formulas
use the spatial module's inward radii, rational source envelope and harmonic
upper bound, with `eta=eta_0` and `eta_quad=eta_0/(128 sqrt(n))`.
This makes their scalar quadrature tolerance equal to the spatial module's
`epsilon_q`; the finite-node sample tolerance is stricter than the required
spatial sample tolerance. Its explicit source-width gate uses this actual
`N_x`, not an asymptotically substituted fixed panel. The corresponding
constant substitutions are given in `FINITE_NODE_CLOCK.md`, Section 1.
For `d=1`, use its explicit two-point specialization with the spatial
module's time rule and the smaller of the two sample tolerances.

Every spatial point is deterministic and chosen before the random
initialization. These are integration nodes, not additional training inputs:
their labels are never supplied and they never enter the loss or gradient.
Both forward and residual-free backward responses are evaluated at them.
At fixed parameters their orders are

\[
N=O(\ell^{3d/2+1}),\quad
N_t=O(\ell^{5/2}),\quad
N_x=O(\ell^{3(d-1)/2})\quad(d\ge2).
\tag{4}
\]

For `d=1`, use the two points of the sphere, so `N_x=2` and
`N=O(ell^(5/2))`. The mode-count proof, not just the simplified orders
in (4), retains the label factor `(Ym/gamma)^2` and the dimension factorial
before squaring the rank to obtain (2).

### Compute quadrature values from initialization, without a rollout

Apply the quantitative finite-panel source result to the training inputs
together with these `N_x` nodes. Its entire flaring complex-time domain,
not merely a collection of local Taylor disks, supports the explicit clock
from the approved Taylor initialization proof. Its coefficients are obtained
by differentiating the initialized training equation directly in the new
coordinate. No later trained parameter value is an input to this calculation.

`FINITE_NODE_CLOCK.md` verifies the growing-panel probability gate, the passive
backward bounds, and the hypotheses of the rounded-prefix theorem. The latter
identifies every rounded prefix with the exact prefix of a small polynomially
forced analytic equation. Stability is controlled by the physical length of
radial clock curves, rather than the maximum clock derivative or an inverse
tiny time step. The same sufficient orders are

\[
P=\exp\{O(\sqrt{\log(en)}\log(e+\log(en)))\}=n^{o(1)},
\qquad D=O(\log(en)^2),
\tag{5}
\]

where `P` is a **temporary** formal-series order and `D` the scalar activation
polynomial degree. The numerical recurrence needs `O(log(en)^3)` bits. Evaluate
the resulting source polynomials only at the deterministic quadrature times,
then accumulate their spatial/temporal coefficient sums. All high-order arrays
are disposable setup memory; they are not retained model coordinates.

### Stable whole-sphere assembly and all-time transfer

The spatial proof supplies uniformly accurate approximants for the four
original source families. Form initialized images using the same rounded,
contracted dense map as their base generators; exact rational pairing at this
intermediate stage leaves explicitly bounded defects from the original map.
Add initialized training generators, the constant, and the `d` columns of the
rounded first dense matrix. The rank allowance is

\[
R=2m+d+1+4N
\tag{6}
\]

with the corresponding two-point count for `d=1`.

`WHOLE_SPHERE_ASSEMBLY.md` extends the rational source selector and rounded
metric/mixer construction to a genuine first-layer matrix. Its operator error
is bounded uniformly on the unit sphere; no input whitening, panel table or
input singular-value assumption is used. The selected initial Gram retains a
strict fitting margin. Starting the comparison reference at the same rounded
initial matrices leaves the comparison error variables zero initially; the
fixed initial discrepancies instead enter the controlled source/action budget.
The readout--residual cancellation is unchanged. The original residual-weighted
comparison and endpoint tails therefore give (1).

There are at most `16R` selected neuron coordinates per layer, replacing the
paper's numerical support factor nine. The retained inventory remains
`O((L+1)R^2+m(d+1))`. Combining it with the original anisotropic mode count
proves (2), including its label and dimension dependence. All quadrature
nodes, dense weights, source vectors and formal-series coefficients are then
discarded. The resulting model restarts at physical time zero and evolves
autonomously under the existing Harmonic equations.

## 3. Exposed setup ledger

These symbols are local accounting quantities, not new model hyperparameters.
Use `P,D,N,N_t,N_x,R` from (4)--(6) and the exact formulas in the three proof
notes. A deliberately conservative implementation recomputes each truncated
prefix using schoolbook polynomial arithmetic, streams quadrature values, and
performs exact rational selection. Its primitive work is bounded by an
absolute multiple of

\[
\begin{split}
&L(n^2+nd)(m+N_x)(P+1)^3
 +Ln(m+N_x)D(P+1)^3+LD^2\\
&\quad+LnN_x(P+1)N_t+LnN_tN_xN
 +L(n^2R+nR^3+R^4)+d(m+N_x)
 +\text{scalar geometry work}.
\end{split}
\tag{7}
\]

The spatial proof specifies the scalar geometry work in the quadrature orders
and the harmonic degree. It is polylogarithmic in `n` for each fixed `d`.
The second line charges the projection arithmetic, not merely the source
evaluation. Dense initialized forward and reverse image products are included
in `Ln^2R`; both directions of each reused matrix are preserved.

With `N_theta=(L-1)n^2+n(d+1)`, a safe peak word bound is

\[
N_\theta(P+1)+Ln(m+N_x)D(P+1)
 +Ln(N+R)+LR^2+LD^2+d(m+N_x)
 +\text{scalar geometry storage}.
\tag{8}
\]

Small rational assembly entries need
`O(R[log(en)+log(e+R)])` bits; final compiled entries need only `O(log(en))`.
The spatial proof gives finite polylogarithmic arithmetic for the normalized
harmonics and positive quadrature weights, with no exact special-function
oracle. Multiplying (7) by a conservative cubic polynomial in the largest
working bit length, and (8) by that length, gives the stated bit-work and peak
bit-memory bounds. Indeed all factors besides the dense `n^2` input and
`P=n^(o(1))` are polylogarithmic for separately fixed parameters. Value-oracle
work, data access and evaluator scratch remain separately charged.

## 4. Verification record

The coordinator read the complete approved Taylor clock, rounded-prefix and
stable-assembly arguments and the current paper's relevant Harmonic source,
quadrature and all-time transfer statements/proofs. A fresh isolated review
of the complete combined extension passed: see `AUDIT_COMPLETE.md`. A
separate fresh isolated review of the downstream conditional assembly also
passed: see `AUDIT_ASSEMBLY.md`. Their frozen inputs and claim boundaries
are recorded in those reports. These are internal checks, not promotion.

The review reconciled the actual shared quadrature grid and source tolerances,
and separated the geometry precision from the smaller source-recursion
precision. The final bit bound includes both and the rational assembly.
Inherited fitting/source results remain explicitly identified mathematical
dependencies; this study does not purport to reprove every result in the
maintained paper. There is no remaining conditional *new* supplier premise
in the integrated construction: the three modules discharge one another's
specified interfaces.

The reproducible command
`python studies/harmonic_initialization_clock_20261016/check_angular_norms.py`
passed 294 exact rational checks of the angular normalization recurrences,
for dimensions three through eight and degrees zero through six. This is a
small algebraic check, not an empirical test of the compiler and not a
substitute for proof review. No neural training experiment was run.
