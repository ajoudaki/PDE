# Direct quadratic/Wick continuation

The user explicitly renews the circle-grid experiment and requires using
the supplied exact polynomial induction, not a general Gaussian sampler.
This is a continuation of the same implementation and fitting investigation.
The attached derivation and selected explicit-geometry RESULT are the
scientific recurrence; no other-study findings are imported.

## Target and forbidden substitutions

Use the existing 1860 symmetry representatives of the 7440 ordered signed
configurations: angles (0,0.2i,0.2j), 1<=i<j<=31, labels (1,+/-1,+/-1).
Both activations are z²/sqrt(3), canonical Gaussian initialization and zero
readout, simultaneous raw Euler with mobilities (n,1,n), unhalved MSE.
Seek a common physical h and finite K such that every representative first
hits loss <=1/2 by K. Start at h=.1; smaller common steps may be tested by
halving. Neither a computational failure nor failure at one h proves that
no witness exists. Do not assume that sufficiently many steps must fit.

Retain response polynomials, named Gaussian source covariance, formal-source
derivatives and every historical rank-one correction. No finite-network
simulation, frozen features, clipping, ridge, adaptive training step,
uncontrolled moment truncation, or sampled Gaussian expectation may replace
the intended calculation. Polynomial coefficients may use floating or
arbitrary precision, explicitly distinguished from symbolic exactness.

## Algorithm routes and ownership

Root implements a literal sparse-polynomial Wick backend with reusable
Gaussian moment recursion and explicit compute guards. Fresh scoped agent
wick_engine_design derives factorized contraction strategies and degree/cost
bounds; it owns WICK_ENGINE_DESIGN.md. Fresh scoped agent
wick_step4_compiler derives a degree-exact specialized fourth update and
complete backward-third interface; it owns WICK_STEP4_DESIGN.md and
WICK_STEP4_SPECIALIZED.py. These attempts share only the supplied recurrence
and selected exact early-step code, not each other's findings initially.
Root owns this plan, README, validation and synthesis. Reserve a separate
non-author check for the selected implementation.

## Acceptance and branch rules

First verify every backend through update three against the independent
degree-exact engine on angles (0,2,4.2), labels (1,-1,1) and (1,1,1), and
angles (0,3.2,6.2), labels (1,-1,1). Verify polynomial products, Wick moments,
formal derivatives and singular source covariances by small exact identities.
No forced agreement of overwritten outputs counts as validation.

For accepted new trajectories require independent precision/refinement or
a distinct exact contraction arrangement, absolute and relative prediction
agreement <=1e-4, valid covariance structure, and a loss distance >=1e-4
from the 1/2 boundary. A polynomial-degree-exact quadrature is acceptable
only with proved sufficient orders; ordinary sampling is excluded. A
compressed tensor implementation must expose and check its approximation
error and must not be reported as exact Wick arithmetic.

Select the fastest valid backend; extend the three controls until hit or
the executed/resource bound. Then a grid sweep may proceed only at horizons
whose backend passed its numerical checks. Every unhit case must receive
the same common step; earlier hits may stop with their prefix preserved.
A smaller h requires sufficient updates rather than reusing a shorter
physical horizon as evidence against fitting. Keep failed/partial runs.

## Resources and stopping

### Additional bounded representation route

After the direct sparse implementation exceeded its term cap and the exact
Hermite-elimination implementation completed step four, a tensor-train
contraction prototype is permitted as a numerical implementation of the same
quadratic response-polynomial DAG. The canonical DAG, all historical terms,
and its named-source derivatives remain untruncated. Degree-exact Gaussian
rules are used; their tensors may be compressed numerically with recorded
weighted-norm truncation errors, an explicit rank cap, and a failed-tolerance
stop. This changes the numerical evaluation strategy, not the Euler method.
It is **not** another exact-contraction result: local tensor error estimates
do not by themselves enclose nonlinear scalar-feedback errors. Require
agreement with the independent exact computations through step four and
tolerance/rank refinement before using a later value even as empirical
evidence. An unvalidated TT trajectory contributes no accepted grid hit.
The aggregate budgets below are unchanged; this is not an extension of them.

After polynomial-space restoration and direct function-space source
orthogonalization reproduce the exact fourth update, fifth-update nodal
tensor outputs fail tolerance refinement. One final bounded representation
test is therefore selected: normalized-Hermite coefficient cores with an
explicitly recorded stronger degree-weighted rounding norm. Multiplication
must use the finite Hermite linearization coefficients, not a sampling rule.
The response DAG and all named-source derivatives remain unchanged. An
underflow-safe order-487 Gaussian adapter is an algebra-tested fallback only;
it does not repair the fifth-step conditioning failure and is not grounds
to run or accept an unchecked sixth-step trajectory. The stronger-norm
prototype is limited to fifteen minutes of implementation before reassessing
feasibility, and all numerical work remains under the aggregate limits below.
An independent highest-root-degree Wick sector may be computed as a cheap
source-Gram diagnostic, but is not a complete prediction or fitting result.

Within that same coefficient prototype, a bounded streamed Gaunt product may
replace allocation of a full rank-product core. It must retain every finite
Hermite multiplication coefficient and expose its additional SVD-tail error;
it may not force a rank or delete a covariance direction to finish a run.
Implementation is limited to ten minutes before a feasibility reassessment,
with independent small-product checks before any trajectory. This is not an
extension of the aggregate compute budget or of the acceptance criterion.

This renewed campaign permits at most 60 minutes of cumulative executed
scientific compute, 80 numerical invocations, 20 GiB RSS per process and
three concurrent numerical processes. No single unchecked combinatorial
expansion may exceed ten minutes or its explicit term/moment budget.
Check feasibility before allocating large products. Read-only hardware
inspection reports no usable NVIDIA driver, so do not presume GPU access.
Stop on complete reproduced grid success, exhaustion of those bounds, or
an identified unresolved correctness/feasibility obstruction after the
distinct implementation routes have been tested. Do not convert such a
stop into a mathematical impossibility or fitting claim.

Save sources flat in this study and outputs in its generated namespace,
with fresh directories, command/environment/source hashes and actual costs.
Preserve all existing work. No maintained document, index or commit change
is requested.
