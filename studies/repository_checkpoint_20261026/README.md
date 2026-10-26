# Repository checkpoint — 26 October 2026

The user authorized committing all pending repository work, grouped into coherent
commits. This is repository maintenance, not a scientific review or promotion.
The scope is the existing paper changes and pending study sources. The lead is
the sole Git writer for this checkpoint and uses the shared `pde-writer.lock`
for each stage/verify/commit transaction.

Group each study separately, keeping the paper and its supporting
`initialization_only_joint_promotion_20261016` records together. Preserve existing
content. Include the five hand-maintained behavioral-audit TSVs using a narrow
study-local ignore exception. Keep generated data, caches, build intermediates,
and local credentials outside Git; the already-tracked manuscript PDF remains
versioned under the existing paper policy.

Checks cover file inventory and hashes, Python syntax, JSON parsing, conflict
markers, credential-shaped literals, and staged-path isolation. These operational
checks do not certify mathematical claims or rerun research experiments. A
read-only helper checked grouping and ignored-file metadata; it made no edits.
Generated manifests and commit receipts belong under
`data/generated/repository_checkpoint_20261026/`.

The lead owns only this maintenance record and the narrow ignore exception as
content edits. Other pending files are committed as supplied. Commit execution
must stop if the shared index or inventoried file bytes change unexpectedly.

Pre-commit validation passed for 90 Python files and 49 JSON files. No conflict
markers or credential-shaped literals were detected among the 509 selected
paths, and the tracked diff passed `git diff --check`. The index was initially
empty. The plan contains 25 commits; the generated commit receipts and final
status record the actual resulting hashes and worktree state. Research scripts
were parsed without executing their experiments.
