# Tail reliability continuation: preregistered bounded investigation

Date: 2026-10-18. This continues the same population-only quadratic Euler
implementation investigation. It does not authorize finite networks or
modify the Euler dynamics. Root owns this plan, integration tests and
synthesis. Three scoped workers own the tail-theory report, proposal-design
report, and frozen-coefficient replay implementation respectively.

## Scientific question and competing explanations

Can Gaussian response integrals be computed accurately without expanding
all moments, while retaining the fast exact Stein recurrence? Apparent
stability may instead reflect (i) missed Gaussian tail energy, (ii) ill
conditioned producer basis reconstruction, or (iii) genuine growth of the
raw Euler population responses. These explanations must be distinguished.
Numerical replication alone is not a tail certificate. Accuracy for a
frozen approximate response circuit is not automatically accuracy of the
recursively defined exact population trajectory.

## Outputs and allowed repairs

1. A frozen-coefficient replay evaluator on arbitrary new integration
   points, without recomputing the coefficient history.
2. A cheap polynomial tail diagnostic, preferably a proved lower bound on
   response energy that can contradict an underestimated quadrature norm.
3. A computable positive importance proposal with explicit coverage/error
   qualifications, not an oracle for unknown leverage scores.
4. Bounded discriminating checks against existing exact early-step oracles
   and against saved six/100-step numerical runs.

No clipping, ridge regularization, deletion of positive innovations,
history truncation, label alteration, finite network, or optimizer change
is allowed. Changing a quadrature rule requires replaying the affected
causal coefficient history before claiming a new trajectory approximation.
Failing a gate must return an explicit unresolved/rejected status.

## Experimental budget and gates, fixed before new tests

At most 40 new solver invocations or frozen-law integration evaluations,
30 aggregate CPU minutes, 8 GiB per process, and two concurrent numerical
processes. Exact algebra/unit tests are tracked separately. Reserve at
least one quarter of the effort for independent checks and interpretation.
No full angle grid is authorized by this plan.

Cases remain the previously selected mixed [0,2,4.2], labels [1,-1,1];
near [0,3.2,6.2], labels [1,-1,1]; and equal [0,2,4.2], labels [1,1,1].
Primary h=0.1, with h=0.01 only for the existing 100-step performance run.
First reuse saved runs. New trajectories, if required for exact tape
capture, use the same case/order/seed as their saved counterpart.

Frozen-law audits vary root integration orders 8,12,16,24,32 or use the
derived tail proposal. New Gaussian innovation coordinates use fixed
independent seeds. Any proposal derived from a pilot is frozen before
independent validation. Root and innovation errors are varied separately
where possible. Do not silently normalize importance weights.

Primary tolerances remain 1e-4 for predictions (absolute and relative) and
the complete normalized physical/source/cross geometry. Pointwise replay
must match its producer-node run to a documented roundoff tolerance.
Report both quadrature discrepancy and any basis cancellation amplification.
Stop refinement if a rigorous lower certificate contradicts the reported
norm, arithmetic overflows, basis verification fails, or budget is reached.

Acceptance levels: exact algebraic identity; certified integral of a fixed
circuit; numerically reproduced fixed-circuit integral; numerically
reproduced coupled trajectory; certified coupled trajectory. Never merge
these levels. A fast 100-step run is not a reliable 100-step result unless
its integration and coefficient-propagation errors are both controlled.

All generated files go in the existing generated namespace under fresh
tail_reliability_* names. No promotion, shared-document edit or Git commit
is requested. Record costs and unsuccessful checks as well as successes.

## Post-rejection practical repair, fixed before new importance samples

The point and highest-coefficient certificates rejected the old central rules.
A final bounded repair tests the exact-capture six-step near-case *frozen*
lower law, not a new training trajectory. A scoped worker may fit a two-root
tail Gaussian pair from the response circuit, with pilot points on radii
8,16,24,32,40,48 and 16 angles, and at most 300 local-optimization point
evaluations. The objective is log sum of squared final lower backward
responses minus half the root radius squared, with reverse coordinates zero.
Covariance is chosen from the local Hessian when usable; fallback choices
must be recorded before validation.

The frozen validation proposal contains central Gaussian mass 0.2, fitted
tail-pair mass 0.75, and defensive degree-envelope Gaussian mass 0.05.
Independent iid batches have sizes 4096,16384,65536 with two seeds per size.
Use full-mixture raw log weights and wider arithmetic, no self-normalization.
The target checks are final H1 and D1 squared norms. This subtask has a hard
60-CPU-second and 2-GiB budget. Count its six integrations against the original
40-invocation envelope. No horizon extension or causal rebuild is authorized
by this subtask. Replication and estimated sampling errors remain empirical;
the known global coverage budget must be reported if it is unaffordable.

### One additional mechanism-directed importance repair

The first root-tail proposal reproduced D1 norms empirically but failed H1
norms: different polynomial degrees place their mass at different radii.
Before additional samples, authorize one two-family mixture: preserve central
mass 0.2 and defensive mass 0.05; allocate 0.375 each to independently fitted
H1 and D1 symmetric root-mode pairs. Fit H1 with the same bounded grid and
at most 300 refinement point evaluations; reuse the existing D1 pilot.
Freeze this mixture, then use fresh seeds for the same three batch sizes,
two seeds each, and unchanged empirical criteria. Maximum 60 additional CPU
seconds and 2 GiB; six integrations count against the original cap. This
tests whether mode separation explains the failure, without a new trajectory
or a claim of certified full geometry. No third adaptive followup is authorized.
