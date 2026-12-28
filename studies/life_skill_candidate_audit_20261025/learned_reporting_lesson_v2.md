---
name: quantitative-theorem-alignment
description: "Use when a user requests a fully explicit statement of a quantitative research goal before authorizing work, especially when extending a theorem while preserving its sharp bounds."
---

## When to use

Apply when the user wants to confirm the precise theorem to pursue, including admissible labels, approximation error, and compression size. A request to preserve existing sharpness requires more than naming the model, assumptions, and headline convergence rate.

## What to do

- Present a compact proposed theorem statement, rather than a list of guarantees you intend to quantify later.
- Write the actual acceptance inequalities: the label-size threshold, total retained-state bound, and error bound for each requested comparison.
- Carry forward the relevant known coefficients, exponents, and parameter dependencies from the available context. Define the activation constants and other quantities that determine those bounds.
- State the norm, probability, time horizon, endpoint coverage, and width dependence attached to the inequalities.
- Distinguish established bounds from proposed extensions. If a constant or target inequality is unavailable, identify that specific unresolved item. Do not invent a value or describe an unspecified \(C\) as a fully explicit constant.
- When the user requests authorization after reviewing the goal, stop at this quantitative statement rather than beginning the proof program.

## How to check

Before delivering, ask:

- Can the reader locate an explicit label cap, storage inequality, and every requested error inequality?
- Are their controlling constants defined, or clearly marked unresolved?
- Do the formulas express the sharpness being preserved, rather than merely repeating the headline rate?
- Is it clear which conclusions are already proved and which require new work?

If any requested bound is missing, the alignment statement is incomplete; promising to supply it later does not satisfy this kind of request.
