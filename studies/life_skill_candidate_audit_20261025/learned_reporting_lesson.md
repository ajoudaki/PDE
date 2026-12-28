---
name: state-quantitative-research-targets
description: Use when a user asks to confirm the goal of a theorem-extension or bound-improvement project before authorizing research, especially when existing quantitative guarantees must be preserved.
---

# Make the proposed theorem reviewable

Treat “state what you understand the goal to be” as a request for a **quantitative specification**, not a list of topics to investigate. Promising “fully explicit constants” later does not establish agreement when those constants and inequalities determine the task.

Before responding, recover the strongest relevant bounds available in the supplied context. Present the current guarantee and the requested extension together, including:

- The actual sufficient label or perturbation threshold, with its coefficient defined.
- The complete storage or state-size inequality, including prefactors and exponents.
- Each requested comparison-error inequality, with its prefactor and parameter dependence.
- The assumptions, probability statement, comparison norm, time horizon, and endpoint coverage attached to those bounds.

Do not replace known expressions with unexplained symbols such as \(C\), “polylogarithmic size,” or “small enough labels.” Define activation-dependent quantities through explicit bounds, integrals, or recurrences. State which current inequalities the extension must preserve and which dependencies the user wants improved.

Separate **established bounds** from **proposed targets**. If the requested extension has no proved constant yet, give the available quantitative baseline and identify the unresolved coefficient or dependency. Do not invent an improved formula, or present a collection of separately proved improvements as an already compatible theorem.

Keep different conclusions distinct. Fitting, convergence to an endpoint, approximation by a compressed system, and variability between independently trained systems require different inequalities; an explicit bound for one does not supply the others.

When the user requests this specification before authorization, finish with a concrete statement they can approve. Do not begin the research itself. The response should let the user check exactly what would count as success without having to ask again for the label condition, size bound, or error constant.
