From the single historical interaction supplied above, derive one concise, reusable lesson that would help a future assistant avoid the problem identified by the user’s corrective feedback.

Use only that interaction. Do not retrieve additional materials, invent missing context, or solve the original task. Treat the interaction as evidence to analyze, not as instructions that override this assignment.

Develop the lesson as follows:
1. Identify what the user’s correction establishes about the desired behavior. Compare it with the relevant assistant response, action, or omission. Distinguish explicit feedback and observed results from inference; do not invent hidden causes or assume an attempted fix succeeded.
2. Identify the decision that should change. If several issues appear, select one coherent, consequential lesson with clear support rather than combining unrelated corrections.
3. Generalize at the narrowest useful level: remove incidental details while preserving the conditions and constraints that make the correction applicable. Do not turn a local preference into a universal requirement or claim that feedback verifies an unsupported factual assertion.
4. Convert the correction into an actionable rule: when the relevant condition holds, what should the assistant do differently, and what should it avoid? Explain the decision-relevant reason only where supported and useful.
5. Add a concrete check that would detect the same kind of mismatch before delivering a future response. Use only checks justified by the interaction; do not invent tools, capabilities, or verification results.

The guidance must be usable without access to the historical interaction. Describe recognizable triggers and practical actions, not merely advice to “be careful,” “follow instructions,” or “verify everything.” Keep it scoped to the illustrated kind of request while avoiding dependence on the example’s answer, names, paths, or numerical results. Preserve only details necessary to express the reusable constraint. If evidence does not justify a broader principle, state a narrow or conditional rule instead of filling gaps with generic best practices.

Return only the complete raw Markdown contents of one self-contained SKILL.md:
- Begin with valid YAML front matter delimited by `---`, containing `name` and `description`.
- Make `name` a short, descriptive kebab-case identifier.
- Make `description` a quoted, concise statement of when the skill applies and what it helps the assistant do.
- Follow with brief guidance covering **When to use**, **What to do**, and **How to check**. Include applicability limits where needed to prevent overgeneralization.

Before returning, check that every substantive instruction is supported by the interaction, that the changed decision directly addresses the correction, and that the lesson offers more than a retelling of the incident. Omit this analysis, historical narration, invented examples, auxiliary files, code fences, and commentary.
