# Compression talk: content draft

User-requested presentation of the current compression paper, based on the
13-slide outline developed in this task. This is presentation maintenance,
not a new research result or a promotion candidate.

Scope: paper/main.tex and its included theory/experiment appendices, plus the
user's philosophical framing. Existing slides, other studies, and old_docs/
were not read. No new experiments or literature-priority verification were run.

The source is `slides.tex`: 13 slides with timing, literal visual placeholders,
and speaker notes in `\talknotes{...}` blocks. Plain Beamer styling is deliberate.
The root agent owns these files; the author-persona agent provided wording checks.

Build from the repository root:

```sh
python studies/compression_talk_content_20261012/build.py
```

Outputs are under `data/generated/compression_talk_content_20261012/draft_v1/`:

- `compression_talk.pdf`: 13-slide deck, 24 minutes plus 1 minute buffer.
- `speaker_notes.pdf`: separate notes, one slide per page.
- Build logs and generated notes LaTeX.

The deck distinguishes total theoretical state from learned experimental
coordinates, complete prediction fidelity from early-time activity certificates,
and autonomous evolution from source-construction cost. These are reported paper
claims, not independently re-proved results.

Status: both PDFs compile without layout/compiler warnings. Verified 13 deck
pages and 13 notes pages, contiguous timing totaling 24 minutes, and extracted
text on every slide. PDF text bounding boxes stay within every slide; the main
result, experimental table, and a notes page were visually inspected.
The prior unrelated working-tree modifications were preserved; no Git index or
commit operation was performed.

Next action: user's content and pacing review. Schematics and figure design are
intentionally deferred.
