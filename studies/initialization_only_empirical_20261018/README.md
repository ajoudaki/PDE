# Initialization-only compression: bounded empirical test

## Question and scope

Can an origin-only coefficient calculation initialize a useful autonomous
Taylor/Harmonic compression without consuming any positive-time dense state?
The user authorized implementation and a targeted practical experiment on
2026-10-18. This is a new empirical investigation, not a change to the paper or
the established theorem. Entry HEAD: `108d315b740d8ac2d5d25947cadc4af7b42ed57f`.
Existing worktree changes belong to their owners and are preserved.

Permitted scientific inputs are the established Chapter 9 and notation, the
active paper's initialization-only construction, and maintained `code/` APIs
and their designated reproduction inputs. The user also placed the active
paper experiment implementation in scope through this implementation request.
No other study, historical run, or archived paper is an input.

## Information boundary

Setup may see initialized Gaussian weights, training inputs/labels, declared
Taylor query inputs, fixed Harmonic geometry, and predeclared numerical orders.
It must not call a dense time-step integrator, consume future dense responses,
or choose parameters using dense-reference errors. Dense trajectories are
generated only after source construction, for scoring and numerical validation.
The compressed learner must evolve autonomously; source-polynomial playback
is not the tested compressed model. Positive-time polynomial evaluations from
the origin coefficients are allowed and must be distinguished from rollouts.

Practical truncations and floating-point selection are not the theorem's
conservative certified choices. Every such implementation choice will be
identified explicitly; finite tests cannot establish logarithmic asymptotics
or all-time uniform guarantees.

## Bounded workflow

First inspect the maintained runtime and derive/test the origin coefficient
recurrence. Freeze the detailed experimental protocol below before numerical
experiments. Start with a two-hidden-layer nonlinear network and correlated
sphere inputs, then use the same source compiler for both adapters if the
source-accuracy gate succeeds. Dense-pair, same-storage small-dense, and frozen
feature controls will distinguish mere small motion from useful compression.

Hard budget: no broad benchmark campaign; at most two main widths and two
independent reference seeds, with bounded resolution pilots and one prescribed
refinement per accepted case. Target at most 120 seconds per case and stop a
case at 180 seconds. Total numerical budget at most 30 minutes. A failed
validity gate is reported as inconclusive, not silently repaired by rollout.
GPU discovery currently reports no working NVIDIA driver; verify Torch CUDA
availability before deciding the execution backend.

Coordinator owns this README and one experimental Python driver. Delegated
read-only tasks may inspect the runtime interface or recurrence requirements;
they do not edit maintained files. Generated runs belong under
`data/generated/initialization_only_empirical_20261018/`.

## Frozen protocol (before numerical runs)

Use float64 CPU, two hidden tanh layers, zero readout, full mean squared loss,
canonical mobilities. Training directions are angles 0 and 1.2, labels +1,-1.
This small correlated two-sample problem deliberately exposes compression at
moderate widths; it is not evidence for a broad dataset/activation class.
Taylor sees 16 equally spaced, offset circle queries without labels. Harmonic
sees 32 independent equispaced geometry nodes, retaining spatial degree five;
its scoring queries are not supplied during setup. Both use the maintained
Selected optimizer, including its real first-layer matrix (not the paper's
Taylor first-preactivation table).

First check the coefficient recurrence on width eight against the independent
maintained finite-flow jets through order three. For source-only resolution
pilots, width 32, seed 7, horizon 16: try exactly clocks (a,alpha)=(0.5,0.5),
(2,0.5),(2,1), with endpoint-normalized coordinate, degree 48. Pick using only
the maximum normalized source difference of degrees 24 and 48 at 33 prescribed
time nodes. One degree-96 refinement of the best clock is allowed. A resolved
source has difference <=1e-3 and Horner roundoff diagnostic <=1e-8. Failure is
recorded as unresolved, not repaired with reference trajectories. Runtime
compression may still be measured separately as an explicitly uncertified
finite-jet heuristic, but must not be called a validated continuation compiler.

Main widths 512 and 1024, seeds 11 and 29, with independent reference seeds
1011 and 1029; no additional seeds/widths. Use the selected clock and at most
degree 96, base source rank eight, retained neuron count 48 in each layer.
If the assembled rank/conditioning fails, report failure (no rank search).
Use source polynomial snapshots at 17 Chebyshev nodes on [0,16], then base
SVD truncation and paired initialized images. Harmonic additionally projects
onto fixed circle harmonics. Source convergence is checked per main seed.

Scoring uses fixed-step Euler h=0.01 to physical time 16, 65 recorded times;
repeat h=0.005 for the first seed of each width. Numerical refinement must
change predictions by <=10% of the dense-pair maximum recorded RMS; otherwise
the case is inconclusive. Record endpoint and maximum recorded test RMS,
training MSE, dense-pair RMS, same-total-storage small dense, and frozen-feature
controls. A useful compression should beat the dense-pair discrepancy; report
all controls regardless of outcome. Total retained storage includes fixed
metrics/inverses and moving arrays; discard redundant initial-state copies
conceptually and report their actual extra allocation separately. Time and
process peak RSS are measured, not inferred from a theorem.

The compiler uses only formal coefficient operations and initialization
activation evaluations. A guard rejects all dense RHS calls and all dense
field/backward calls on noninitial states during compilation/selection.
Reference prediction arrays do not exist until setup has completed.
One fresh scoped implementation/dataflow check follows the bounded run.

## Execution notes

The independent order-three jet check agrees to 3.4e-16. The first source pilot
exposed a selection-logic error: comparing relative differences alone preferred
a catastrophically ill-conditioned series (difference near one) over a better
conditioned but still unresolved series. Before any dense evaluation, corrected
the selector to enforce the already declared 1e-8 roundoff gate first. Repeating
the same three-clock pilot and its single admissible refinement is an explicit
implementation correction, not additional clocks or outcome-based tuning.

CPU PyTorch was installed only in `/tmp/pde_origin_empirical_torch`; the repository
environment was not changed. CUDA is unavailable. Source-based numerical
specializations are not the conservative theorem's certified clock parameters.

The first width-512 global attempt failed its fixed selector gate (condition
2.4e6 versus allowed 16); no dense rollout was generated. Stop expanding this
global branch after one corrected rerun at that same width/seed. The source
pilot itself is unresolved, so this is already insufficient for a positive
continuation result. A fresh review found that the pilot clock selection
indirectly saw scoring queries; corrected it to training+fixed geometry only,
and separated the two adapter panels. Also refine the independent dense seed,
not just the primary dense reference. These are validity corrections.

Before any dense-reference outcomes, add one sharply delimited diagnostic:
the maintained order-two local-jet source idea, fed to the same Taylor/Harmonic
adapters, with unchanged rank eight and width 48, on the already declared main
widths/seeds. This distinguishes an impractical global continuation from failure
of initialization-only compression itself. It is NOT a validation of the new
global compiler or its logarithmic theorem. No selector/rank/order search or
rollout-based repair is permitted. The total 30-minute budget is unchanged.

An exact algebraic factorization replaces dense weight-jet arrays with cached
small source-pair Grams. It agrees with the explicit compiler through degree
12 to 7e-17. This changes computation, not the recurrence or clock. Leading
dense work becomes O(L n² M P), plus O(L n m M P² + L m M P³), where M is the
propagated panel size and P the coefficient degree; no positive-time evaluation
is introduced. A constant number of arrays of size n M P and m M P² replace
the n² P weight-jet workspace. The explicit version remains as a test oracle.

Neither fixed-width uniform selector passed, even for the order-two control.
Before generating any dense-reference trajectory, use the actual maintained
BSS selector as one prescribed-algorithm check, without changing rank, relaxing
conditioning, or searching budgets. Its support size is an output and all
resulting storage must be counted. This is more faithful to the paper than the
uniform coordinate shortcut. Start with the same width-512/seed-11 global and
local sources; only the local control may extend to the already declared
remaining width/seed cases. Each gets its own total-storage-matched small dense
control. The failed fixed-width results remain in the record; neither their
gate nor the unresolved-source finding is erased. This final selector check
does not establish that the continuation approximation has converged.

The BSS global width-512 run completed and passed all Euler refinements. Its
compressed prediction errors were below the dense-pair errors despite failed
source convergence. Add exactly the originally planned second global width,
1024, seed 11, with every source/selector/integration parameter unchanged, as
a limited scaling confirmation. This extension is chosen after seeing the
first outcome and is recorded as such. No other global seed, rank, clock, or
degree search follows. The local control keeps its original two-width/two-seed
scope. A positive result is empirical evidence for the finite approximation,
not certification of the analytic source compiler or logarithmic asymptotics.

## Final bounded results

**Mixed conclusion.** Zero-training-step initialization produced accurate
autonomous compressed dynamics on the completed toy runs. The practical
high-order source expansion did not pass its convergence check, so this is
not numerical validation of the full analytic initializer. Total compression
at width 512 is modest, not a demonstration of polylogarithmic scaling.

All completed comparisons use two hidden tanh layers, width 512, two correlated
unit-direction training inputs, labels +1/-1, and 16 circle queries. Euler
step 0.01 runs to physical time 16, with 65 recorded times. RMS always means
prediction discrepancy against the primary dense reference on those queries,
not ground-truth test error. Taylor sees query inputs (not labels) during setup;
Harmonic sees independent fixed circle geometry and not scoring inputs.

### Degree-96 origin compiler with BSS (seed 11)

| Model | Moving scalars | Fixed scalars | Total scalars | Max recorded query RMS | Final query RMS |
|---|---:|---:|---:|---:|---:|
| Dense reference | 263680 | 0 | 263680 | — | — |
| Independent dense | 263680 | 0 | 263680 | 0.0131255 | 0.0131255 |
| Taylor-source Selected | 32636 | 91947 | 124583 | 0.0058700 | 0.0029436 |
| Its matched dense, width 351 | 124254 | 0 | 124254 | 0.0493576 | 0.0164536 |
| Harmonic-source Selected | 33150 | 94371 | 127521 | 0.0035314 | 0.0035314 |
| Its matched dense, width 355 | 127090 | 0 | 127090 | 0.0380101 | 0.0214663 |
| Frozen-feature dense | 263680 | 0 | 263680 | 0.3913961 | 0.2372435 |

Dense and compressed final training MSE are at most 1.1e-9. The frozen control
ends at training MSE 0.00433. Step-halving changes every model's predictions
by less than 9.21% of dense-pair maximum RMS. This is a numerical diagnostic,
not a certified continuous-time error enclosure or input supremum.

The two adapters' joint setup takes 11.17 seconds on CPU, with zero dense RHS
calls and no positive-time dense field calls. The complete case, including
all controls/refinements, takes 84.23 seconds. Process peak RSS is 483 MiB,
including Torch, setup scratch, retained benchmark references, and solvers;
it is not compressed-model-only RAM. Taylor/Harmonic evolution at the coarse
step takes 1.85/1.95 seconds respectively. Their deployed total-state reductions
are 2.12x/2.07x. Actual benchmark objects additionally retain an initial-state
copy of their moving arrays; it is reported separately in JSON and can be
discarded for deployment. Data and integration-stage workspace are separate.

The degree-48 versus degree-96 source differences remain approximately one,
against the predeclared 1e-3 target. The empirical prediction success therefore
does not establish that the reconstructed source trajectory is accurate.
BSS selected layer widths (163,197) and (169,193), not 48. Base-family rank
truncation remains eight; coefficients and all dense setup arrays are discarded
by the autonomous runtime. This uses the maintained real-input first layer,
not the paper's Taylor panel-table storage implementation.

### Order-two local-source control

This is explicitly a simpler heuristic, not the newly proved global compiler.
Joint initialization takes 0.47 seconds in each completed seed.

| Seed | Method | Total scalars | Max RMS | Final RMS | Matched-small max / final RMS |
|---|---|---:|---:|---:|---:|
| 11 | Taylor | 90662 | 0.0111588 | 0.0034827 | 0.0369339 / 0.0274126 |
| 11 | Harmonic | 146022 | 0.0089573 | 0.0035956 | 0.0408886 / 0.0231428 |
| 29 | Taylor | 99521 | 0.0131904 | 0.0055829 | 0.0307467 / 0.0027945 |
| 29 | Harmonic | 158268 | 0.0090809 | 0.0042938 | 0.0209299 / 0.0025831 |

Dense-pair max/final RMS is 0.0131255/0.0131255 for seed 11 and
0.0293741/0.0120321 for seed 29. Both compressed methods beat the recorded
trajectory benchmark in both seeds. The small dense models have **better final
RMS in seed 29**, so no universal endpoint superiority is claimed. Seed-11
refinement passes; seed 29 is a replication without an additional refinement,
as planned. These cases take 68.70 and 32.34 seconds including controls.

### Failures and limits retained in the record

- All three original practical clocks failed source convergence; two also
  failed the floating-point evaluation diagnostic. The selection-logic and
  query-boundary corrections are recorded above, not hidden.
- Fixed-width uniform restrictions failed their conditioning gate for both
  global and local sources. No threshold was loosened. BSS was a distinct,
  explicitly recorded prescribed-selector check.
- All three width-1024 jobs (global seed 11, local seeds 11 and 29) reached
  the 180-second CPU case cap while running comparison controls, before the
  complete score/refinement package was saved. They are **inconclusive**.
  No width-scaling table or partial numerical results are inferred from them.
- No GPU was available. There is no test here of other depths, activations,
  datasets, larger sample counts, asymptotic logarithmic storage, the full
  circle supremum, or the entire infinite training horizon.
- This does not refute the exact theorem. It shows that the tested practical
  clock/order choices do not yet resolve its source-construction requirement.

### Checks and reproducibility

The independent maintained finite-flow oracle agrees with the compiler through
degree three within 3.4e-16. Explicit and factored compilers agree through degree
12 within 7e-17. A fresh scoped reviewer checked coefficient factors, transposes,
clock recurrence, factored contractions, input isolation and storage arithmetic.
It found two dataflow/refinement omissions, both corrected before the completed
BSS runs. The reviewer independently recomputed all stored RMS figures for the
three completed cases (agreement within 2.8e-17), verified finite arrays of
shape 65x16, matched-storage widths and zero setup dense-RHS counts. Fine-step
arrays are not retained, so their recorded refinement differences were checked
against the implementation but not independently recomputed from saved arrays.

Completed producer hash:
`3cdd5cfa5080c8cb6d20a82c13851db2e1a3f646ee4489b20afb9c3277b27838`.
The retained JSON and NPZ files live in
`data/generated/initialization_only_empirical_20261018/`. Run `experiment.py
--help` for the single-driver interface. The `check`, `pilot`, and `case` modes
require fresh output directories; `--bss` uses the prescribed selector and
`--local-jets` labels the order-two control. No paper, book, maintained API or
existing experiment output was modified. No commit was requested or made.

Status: bounded study complete; practical global-source convergence remains
unresolved. No further search or campaign is running.
