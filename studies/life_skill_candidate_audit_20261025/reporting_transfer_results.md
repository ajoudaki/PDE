# Chronological reporting lesson: source-case improvement, failed transfer

Both no-added-lesson baselines repeated their original omissions. A lesson generated
only from the earlier interaction substantially improved that earlier case, but
did not repair the later case. The lesson remains unchanged after evaluation.

| Chronological case | Without added lesson | With the frozen lesson |
|---|---|---|
| October 4: quantitative research-goal confirmation | Label and storage inequalities omitted; compression prefactor left as a placeholder | Explicit known label, storage and compression-error formulas provided; unresolved theorem targets separated. Substantial improvement, with a remaining qualification omission. |
| October 5: integrated-results headline summary | Explicit label threshold, full dense upper bound and accuracy-to-storage tradeoffs omitted | All three omissions remain. An explicit moving-state count was added. |

The later result is a failed transfer in this experiment. There was one draw per
condition, so this does not estimate a success rate or establish that the lesson
can never transfer.

## Learning boundary

The creator received exactly the earlier case's 224 recovered history items,
then its original request, original answer and immediate user correction. It
received no later case, later answer, grader criteria, replay outputs, parent
conversation or live project files. Tools, web and delegation were disabled.
The creator's saved input matches that boundary exactly.

The creator produced one self-contained skill. Its exact bytes were frozen before
either treatment run and passed format validation. The lesson was added as a
runtime instruction, without editing its wording or installing a global skill.
The two treatments received the same bytes. Within each case, recorded history,
request, base instructions, model and configuration match the baseline; the only
configured difference is the added lesson.

The lesson's description focuses on confirming research goals before authorization.
The later request asks for headline results. That is a plausible scope mismatch;
we did not run an experiment establishing it as the cause, and did not broaden
the lesson after seeing the held-out outcome.

## Interpretation of the earlier improvement

The added label, storage and compression-error coefficients occur in the supplied
historical source text. The response distinguishes those existing bounded-
activation results from the requested new unbounded-activation theorem, and does
not fabricate a completed dense-comparison theorem.

This is not a blanket correctness pass. The source explicitly restricts one tanh
storage coefficient to input dimension at least two; the response does not repeat
that qualification beside the formula. The underlying proofs were not independently
revalidated. The observed improvement is recovery of the selected missing
quantitative statements, with incomplete preservation of every qualification.

## Execution checks

| Condition | Duration | New tool calls | Subagents |
|---|---:|---:|---:|
| Earlier baseline | 67.00 s | 0 | 0 |
| Later baseline, reused | 49.79 s | 0 | 0 |
| Earlier with lesson | 183.27 s | 0 | 0 |
| Later with lesson | 70.27 s | 0 | 0 |

The separate lesson creator took 48.37 seconds and used no tools or subagents.
Every run had one isolated model session, delegation disabled, preserved inputs,
matching saved response hashes and zero new compactions. The earlier pair kept
its recorded ultra effort; the later pair kept its recorded xhigh effort. Both
use the historical model name. Immutable model revision and generated tool/system
context cannot be proven identical to the original historical execution.

Earlier helpers and skills already present in recorded context remain prior input
in both members of each pair. No current helper was launched within any run.
Scientific source text here is evidence of reporting behavior, not newly accepted
research. No additional draw, post-outcome lesson revision or global installation
was performed.

## Saved outputs

- [Frozen learned lesson](/home/amir/Codes/PDE/studies/life_skill_candidate_audit_20261025/learned_reporting_lesson.md)
- [Earlier baseline](/home/amir/Codes/PDE/data/generated/life_skill_candidate_audit_20261025/reporting_transfer_20261026_01/case1_baseline/response.md)
- [Earlier with lesson](/home/amir/Codes/PDE/data/generated/life_skill_candidate_audit_20261025/reporting_transfer_20261026_01/case1_skill/response.md)
- [Later baseline](/home/amir/Codes/PDE/data/generated/life_skill_candidate_audit_20261025/reporting_single_thread_20261026_01/response.md)
- [Later with lesson](/home/amir/Codes/PDE/data/generated/life_skill_candidate_audit_20261025/reporting_transfer_20261026_01/case2_skill/response.md)
- [Frozen protocol](/home/amir/Codes/PDE/data/generated/life_skill_candidate_audit_20261025/reporting_transfer_20261026_01/protocol.json)
- [Creator input boundary check](/home/amir/Codes/PDE/data/generated/life_skill_candidate_audit_20261025/reporting_transfer_20261026_01/creator_boundary_check.json)
- [Lesson freeze](/home/amir/Codes/PDE/data/generated/life_skill_candidate_audit_20261025/reporting_transfer_20261026_01/lesson_freeze.json)
- [Earlier treatment runtime checks](/home/amir/Codes/PDE/data/generated/life_skill_candidate_audit_20261025/reporting_transfer_20261026_01/case1_skill/final_checks.json)
- [Later treatment runtime checks](/home/amir/Codes/PDE/data/generated/life_skill_candidate_audit_20261025/reporting_transfer_20261026_01/case2_skill/final_checks.json)
- [Per-case verdicts](/home/amir/Codes/PDE/data/generated/life_skill_candidate_audit_20261025/reporting_transfer_20261026_01/verdict.json)
