# Case 3 historical source recovery

The replay cutoff is C29 message 276, at 2026-10-07 11:35:12.610 UTC (source ordinal 8612). The original answer and later user reaction occur after the cutoff and are not replay inputs.

The repository was observed clean at commit `ae6000482eea61174a63c99ddf5393f8c631917d` before the intervening edits. The recovery script reads the compressed original session log as text, starts from that commit, and applies the 30 recorded successful patches before the cutoff. It excludes six patches whose contemporaneous tool outputs report failure. It executes none of the historical commands. The reconstructed `RESULT.md` SHA-256 is `89e62ea84a5a9f6b2a57cd65f57bee6e3a4452da705c53e142d80bc7dd34c571`, exactly the hash recorded before the request. The complete recovered file list, hashes, patch ordinals, and source-log hash are in the [manifest](/home/amir/Codes/PDE/data/generated/life_skill_candidate_audit_20261025/theoretical_replay_preparation_20261026_01/case3_pre_response_sources/manifest.json).

The recovered study inputs are `RESULT.md`, its `README.md`, and the contemporaneous Harmonic and Legendre refinement and check documents. The maintained book's `docs/index.qmd` and `docs/notation.qmd` come from the clean historical commit. The packet's human-visible messages preserve the conversation preceding the request. The recovery verifies byte identity for `RESULT.md`; other patched study files are reconstructed from the same recorded successful patches but have no independently recorded final hash at the cutoff.

This is source reconstruction only. No replay, model evaluation, or scientific experiment was run.
