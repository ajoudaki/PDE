# Two-input quadratic population Euler fitting

## Research contract

New investigation opened 2026-10-15 for the user's population-Euler proposal.
Two hidden layers, common activation `phi(z)=z^2/sqrt(3)`, unit inputs
`x1=(1,0)` and `x2=(cos(theta),sin(theta))`, `0<theta<pi`, and labels
`(y,s*y)` with fixed `y>0` and `s` equal to `+1` or `-1`.
The case `y=0` is already fitted. This quadratic activation is user-authorized
but is outside the earlier bounded-strip-derivative / linear-growth compression
activation class.

The finite network is `f=w^T phi(W phi(Ax))/n`, with independent Gaussian
`A_ij~N(0,1)`, `W_ij~N(0,1/n)`, and exactly zero initial readout.
Loss is the mean of the two squared residuals. All blocks use simultaneous raw
Euler updates with mobilities `(n,1,n)` and a constant data-dependent step.
Width tends to infinity for each fixed finite step count. No infinite-time or
gradient-flow interchange is authorized by that identification alone.

Targets: unconditional reachability of loss at most `1/2`, then arbitrary
positive loss accuracy; ideally a causal structural invariant and geometrically
contracting potential. Do not substitute frozen features, altered optimization,
special initialization, or a conditional gap hypothesis for the target.
A first-step readout-only fit, if available, must be distinguished from genuine
hidden learning and from the requested global Lyapunov mechanism.

## Inputs and ownership

Research inputs: the user's model and task, maintained `docs/` and `code/`,
this study's own outputs, and verified external primary sources if needed.
No prior studies are research inputs. Required startup: current `AGENTS.md`,
Part 1 of `RESEARCH_WORKFLOW.md`, `docs/index.qmd`, `docs/notation.qmd`,
canonical-notation skill and neural-network reference, rigorous-proof skill,
conjecture-investigation skill and its research-contract, adversarial-audit,
and proof-search references.

Root owns README and main proof. Three fresh prompt-only scoped routes own
`ROUTE_SYMMETRY.md`, `ROUTE_STRUCTURE.md`, and `ROUTE_FINITE_STEP.md` respectively.
They do not read other routes before their first findings are frozen.
Fresh isolated reviewers own `AUDIT.md` and `ALGEBRA_CHECK.md`; the latter
also owns `check_wick.py`, a deterministic rational-arithmetic verification.
No training experiments or Git mutations are part of the current work.

## Current status

Both requested reachability milestones are resolved for this precise model:
one deterministic constant step, chosen from an initialization-moment
polynomial of degree at most twenty, yields exact population interpolation
after two updates. Both hidden layers have strictly positive limiting
mean-square activation movement. The same step meets every positive loss
tolerance, and finite-width two-step loss tends to zero in probability and
expectation. See [complete result and proof](RESULT.md).

The proof uses signed sample symmetry and a positive first-order hidden
correction near the readout-only fitting step. A polynomial intermediate-value
argument gives an interior fitting step with real feature learning. The full
forward/backward conditioning calculation retains the reused-matrix response.

Status: **internally checked, not promoted**. Fresh isolated audits of frozen
candidate SHA-256 `914ec90a95b8cd02fc16e4b9b5a96cce846d6d1cd20063e5d54ed452a1c99dc0`
both passed: [full audit](AUDIT.md), [algebra/conditioning audit](ALGEBRA_CHECK.md).
Their reports record source scope, checks, and limitations. Post-audit main
document changes are administrative/clarifying only. The second report also
records exact rational Wick checks at five correlations and both label signs;
reproduce with `python studies/two_input_quadratic_euler_20261015/check_wick.py`.

The population loss has a trajectory-specific geometric inequality, but no
global Lyapunov inequality on a region, all-small-step convergence theorem,
gradient-flow theorem, or all-time finite-width theorem is claimed. Quadratic
activation is outside the earlier compression activation class. No small-label
assumption has been removed from that earlier theorem by this study.

The requested milestone task is complete. Broader stability or activation-class
extensions are separate possible follow-ups, not claims proved here. No book
edits, Git staging, or commits were performed.
