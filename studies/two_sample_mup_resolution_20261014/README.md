# Two-input canonical Gaussian μP training

New study for the user's two-input version of the conjecture, initiated 2026-10-14. This is a materially different question from the earlier three-input investigation. No other study is a research input. The similarly named pre-existing two-input study belongs to other work and is not read or reused.

The target retains two nonlinear activations real on the real axis, holomorphic on a common strip with bounded first derivatives, two fixed unit inputs in R³ distinct up to sign, nonzero fixed labels, realizability at all sufficiently large widths, and positive definite recursive initial Gaussian feature Gram. The network is h1=phi1(Ax), h2=phi2(Wh1), f=wᵀh2/n. All A entries are independent N(0,1), all W entries independent N(0,1/n), and w=0 exactly. The loss is one half the sum of the two squared residuals, and mobilities are n,1,n for A,W,w. Retaining one third instead would only rescale physical time and would not change the requested event.

The question is whether some fixed admissible setup has probability bounded below by p>0, for every sufficiently large width, of strictly positive infinite-time loss, strict initial descent, and nonconstant trajectories of both hidden feature matrices. Infinite time is taken separately at each finite width before the width limit. A full resolution must prove this existential statement or exclude every admissible setup. Conditional convergence, fixed-width positive-probability traps, and approximate fitting do not resolve it.

Status: unresolved after the initial proof-search program and targeted follow-ups. No true/false conclusion has been established. The user requests a full unconditional answer; the results below do not satisfy that target. No numerical research experiments or Git operations were performed.

Inputs: the user's two-input problem, shared instructions and required research/proof/canonical-notation skills, maintained docs/index.qmd and docs/notation.qmd, and primary external sources if checked. The exact user's initialization and mobilities govern over any different book conventions.

Root owns this README and any eventual synthesis. Three fresh prompt-only independent routes own global_route.md, construction_route.md, and geometry_route.md, respectively. They do not read other routes until frozen results are supplied within this study. Generated products, if any, belong under data/generated/two_sample_mup_resolution_20261014/. The checkout starts at HEAD 99f81da53ffd64ad8d27ce89a45e3232b4eceb90 with unrelated concurrent modifications preserved. No index changes are planned.

## Approach registry

| Route | Mechanism | Required deliverable | Status |
|---|---|---|---|
| Global convergence | Exploit two-sample structure to control exact finite-width long-time dynamics | Universal exclusion of width-uniform failure, with no added hypotheses | No universal exclusion; fixed-width traps and a quantitative local fitting certificate derived |
| Construction | Collective attraction or escape with a Gaussian-typical basin | One fully admissible fixed witness and uniform probability bound | Explicit traps and a hierarchy of vanishing positive loss values; uniform capture unproved |
| Geometry | Residual angle, first-layer rank, invariants and topology | A two-input identity or obstruction that closes the global probability step | Exact identities and limited collapse obstructions; no global probability conclusion |

## Results and limitations

The root checked the exact flow, weighted energy identity, initial full-rank argument, and the fixed-width cosine construction in [global_route.md](global_route.md). The construction proves positive-probability failure with both hidden layers moving at each separately fixed width n >= 2. Its known Gaussian basin estimate is not uniform in width. This is an internally checked partial result, not an independent review or promotion.

[construction_route.md](construction_route.md) gives another explicit construction and a single analytic activation with infinitely many bad local minima whose positive losses approach zero. Conditioning every row into a common well still loses probability exponentially; taking the union of such boxes does not fix this. Shrinking the residual alone slows both readout reversal and feature motion, so it supplies no relative capture advantage.

[geometry_route.md](geometry_route.md) derives the full tangent kernel, initial hidden acceleration, and exact nonlinear column balances for orthogonal inputs. It distinguishes exact identities from local reduced models. First-layer motion moves top-layer preactivations even when an individual top gate vanishes, which prevents importing the elementary fixed-feature sentinel argument.

Further global-route follow-ups prove exponential fitting and finite parameter length on trajectories with exact scalar output alignment. For bounded activations they also prove surjectivity of the hidden-parameter map at a fixed finite intrinsic time, hence almost-sure rank at each separately fixed width. The root checked the scalar-mode inequality. These statements provide neither uniform transverse conditioning nor uniform stability for the actual finite-width residual, so they are not a resolution for equal labels, opposite labels, or general labels.

A fourth fresh prompt-only check was requested to look for an overlooked complete route. It produced no additional quantifier-closing argument and did not write a separate artifact.

The unresolved obligation is either a Gaussian capture event whose probability has a positive lower bound for every sufficiently large n, or a theorem ruling out all such fixed admissible setups. Convergence of terminal losses to zero in probability is insufficient: the event in the question is strict positivity, with no uniform loss gap.

Primary literature was searched for a theorem covering this obligation. The checked statement of Chen, Yang, Zhao and Gu, [Global Convergence and Rich Feature Learning in L-Layer Infinite-Width Neural Networks under muP Parametrization](https://arxiv.org/html/2503.09565v1), Theorem 4.5 and Corollary 4.6, concerns an infinite-width discrete training process, additional activation assumptions, and cessation of updates at a finite iteration. It is not used as a theorem dependency here and does not establish the finite-width, infinite-time probability assertion.

No result has been promoted to the maintained book. All artifacts remain study-owned research notes.
