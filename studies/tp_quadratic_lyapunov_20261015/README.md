# Tensor-program population Euler fitting: quadratic two-hidden-layer networks

## Research contract

This study addresses the user's 2026-10-15 proposal: canonical Gaussian, zero-readout, fully trained two-hidden-layer muP networks, first with two nonparallel/nonantiparallel unit inputs and labels `(y,y)` or `(y,-y)`, then with a fixed finite separated dataset. The proposed activation is the square (possibly fixed normalized); this is a deliberately different activation scope from the linearly growing strip-analytic compression theorem.

At finite width, use `f(x)=w^T phi_2(W phi_1(Ax))/n`, independent `A_ij~N(0,1)`, `W_ij~N(0,1/n)`, and `w(0)=0`. Loss is the mean squared residual; raw simultaneous Euler updates have block mobilities `(n,1,n)`. Width tends to infinity at each fixed step size and fixed number of steps. No matrix is replaced by independently resampled noise during training.

Milestone 1: for every admissible pair and fixed equal-magnitude labels, find width-independent positive `h_*`, finite `T_*` so sufficiently small steps reach loss at most `1/2` by physical time `T_*` (the stronger requested every-`N h>T_*` statement must be distinguished from first hitting). Milestone 2 asks this for general fixed finite pairwise-separated inputs. Milestone 3 asks arbitrary positive loss targets. A geometric Lyapunov inequality is a desired stronger mechanism, not an assumed input.

All-time Euler stability, representability for polynomial activations, and fixed-program versus growing-horizon tensor-program validity are explicit audit obligations. No empirical training is authorized by this record; theory and deterministic algebra checks are in scope.

## Sources and ownership

Primary agent owns this README and synthesis/proof notes. Permitted research inputs are this study, the maintained `docs/` and `code/`, the user's supplied setup, and verified external primary sources. Other studies are not inputs. Concurrent existing changes are preserved; no commit is requested.

## Current status

[TWO_STEP_GRAMS.md](TWO_STEP_GRAMS.md) answers the subsequent explicit
two-step request: initialization-plus-history weights, both population
eight-by-eight forward/backward Grams after updates one and two, and all
Gaussian-conditioning returns. Every entry is an explicit finite polynomial
pairing sum in input correlation, label sign, step size, and label magnitude.
The accompanying `two_step_grams_exact.py` uses exact rational arithmetic,
not a finite-width simulation. Independent scoped derivations and exact
algebra checks agree; no all-time convergence conclusion is inferred.

[RESULT.md](RESULT.md) is the current synthesis. No requested all-small-step milestone is claimed proved, and no nontrivial negative example for compatible data is claimed.

The substantive new mechanism is the scalar-mode normalized readout energy: conditional on a regular symmetric population flow, `E[w^2]/f^2` is nonincreasing and gives an initial-geometry exponential loss rate without a small-label restriction. A raw-Euler version uses `E[w^2]/f^(2/c)` and proves all-small-step geometric fitting **under explicitly stated uniform directional-curvature and gradient bounds**. Establishing those bounds for the actual quadratic population program remains open.

Exact checks also establish the initialized kernel, one-step fitting at a specially chosen step (not the requested small-step interval), the square network's quartic compatibility condition, and loss of every sub-Gaussian first-layer bound after two actual Euler updates. None of the latter facts establishes a nontrivial optimization counterexample.

## Proofs, checks, and contributors

- `quadratic_pair_proof`: [PAIR_ROUTE.md](PAIR_ROUTE.md), independent prompt-only scalar-pair route. Its continuous invariant is conditional, not a global existence result.
- `quadratic_euler_tails`: [EULER_TAIL_ROUTE.md](EULER_TAIL_ROUTE.md), independent prompt-only Euler-tail route, followed by a disclosed cross-check of the pair proof. The check verified gradient factors, positive-time division domains, the initial ratio, the exponential rate, and the metric-length bound; it identified the higher-moment continuation gap.
- `quadratic_general_data`: [GENERAL_DATA_ROUTE.md](GENERAL_DATA_ROUTE.md), independent prompt-only expressivity route, then [RAW_EULER_POTENTIAL.md](RAW_EULER_POTENTIAL.md), a supplied-lemma follow-up. The latter is not independent of the pair-route insight.
- Primary agent: read all four complete route notes, reconstructed the kernel and two-step Wick constants, checked the discrete potential inequalities and quantifiers, and wrote [RESULT.md](RESULT.md). No experiments or training runs were performed.

The conditional continuous invariant and the exact elementary algebra are internally checked for their stated scopes. The discrete theorem has a complete author derivation and primary-agent reconstruction; the network-specific hypotheses are unresolved. Nothing in this study is promoted to the maintained theory book.

Checked route versions (SHA-256, 2026-10-15):

```text
PAIR_ROUTE.md              f81e24bf647ab3a349eee5336a3092ff01e5951d76e517f3fbc9dcb9c0edfabe
RAW_EULER_POTENTIAL.md     57b1a1c7f5be56691eb81abf1cadb1db67329ca8a350e524a10fb8be56a42dd2
EULER_TAIL_ROUTE.md        a0766b4ee9517eab6ce9c51327207753bbb1e3c8e70661ea727eaaf354158969
GENERAL_DATA_ROUTE.md     a0bcc43edc13e174f5ad63a57d0a6991f2b03e76d5f49bf5e81e855c4dfe991f
```

Next authorized theoretical task: establish a uniform directional-curvature estimate along underfitting canonical population Euler prefixes, or produce an actual-dynamics counterexample. A toy scalar Euler instability, unbounded Gaussian support, and moment growth at a fixed step are not substitutes for either result. General-sample work must retain actual quartic realizability, rather than treating pairwise separation as sufficient compatibility.
