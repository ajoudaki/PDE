# Build validation r1

Date: 2026-10-16 (Europe/Zurich)  
Scope: mechanical build attempt of the frozen standalone edition only. No
scientific review was performed.

## Tool record

* Quarto: `/tmp/pde-compression-quarto.CoMrum/quarto-1.8.27/bin/quarto`,
  version `1.8.27`.
* Chromium: `/tmp/radial-viewer-browser/browsers/chromium_headless_shell-1161/chrome-linux/headless_shell`,
  version `Chromium 134.0.6998.35`, SHA-256
  `c830eefd2dfdadf9904c772d71a472dac36290e5176cf631019b3b19de09bb62`.
* XDG cache and data locations: respectively
  `data/generated/initialization_only_joint_promotion_20261016/r1/.xdg/cache`
  and `data/generated/initialization_only_joint_promotion_20261016/r1/.xdg/data`.

The prescribed `quarto check` was run with these writable XDG locations and
`QUARTO_CHROMIUM` set; its console record is `r1/logs/quarto-check.console.log`.

## Source fingerprint and source-packet status

Before rendering, this command recorded 144 files from `edition/docs` and
`edition/code`:

```bash
find "$EDITION/docs" "$EDITION/code" -type f -print0 | sort -z \
  | xargs -0 sha256sum > "$ROOT/source-hashes-before.sha256"
```

The attempted Quarto renders wrote generated cache/intermediate files under
`edition/docs` even though `--output-dir` targeted the r1 artifact directory.
The after-render full-tree manifest is consequently not identical to the
before manifest: it adds generated `docs/.quarto/` state, generated chapter
HTML/site assets, and `index.{aux,log,pdf,tex,toc}`. The pre-existing 144
source-file hashes were not reported as changed; the mismatch is additions
only. `source-hashes-before.sha256` and `source-hashes-after.sha256` retain
the exact evidence. Restoration of those generated additions was not attempted
because the coordinator instructed this validator to stop commands and report.

## Render commands and outcomes

All render commands used `--no-execute`, distinct output directories, JSON
stream logs, and the paths stated above.

### HTML

Initial foreground command (console in `r1/logs/html.console.log`):

```bash
"$QUARTO" render . --to html --no-execute \
  --output-dir "$ROOT/artifacts/html" \
  --log "$ROOT/logs/html.jsonl" --log-format json-stream
```

The console log records all 18 input files and completed post-render/output
creation. The HTML artifact directory contains the rendered chapter files plus
packaged `docs/` and complete `code/` bundle. No unresolved-reference,
citation, duplicate-ID, malformed-environment, Lua-filter, or code-link error
was emitted in the retained HTML console/JSON logs. This does not substitute
for an independent navigation or visual inspection.

The terminal session used to retain the longer foreground invocation was
session/cell `6`; the runner reported completion. The tool wrapper did not
provide a conventional numeric exit-code field for this streamed session.

### PDF

The Chromium-capable foreground command was run in the narrowly escalated
context required by the environment appendix (terminal session/cell `7`):

```bash
"$QUARTO" render . --to pdf --no-execute \
  --output-dir "$ROOT/artifacts/pdf" \
  --log "$ROOT/logs/pdf.jsonl" --log-format json-stream
```

Its console shows all 18 input files and Pandoc's LaTeX metadata stage. The
JSON record shows XeLaTeX launches 1, 2, and 3. The coordinator subsequently
observed the render's post-render/output-created record and
`r1/artifacts/pdf/DTDL.pdf` (6,918,194 bytes). Thus the PDF render did
complete. The streamed terminal wrapper did not expose a conventional numeric
exit code. The retained primary records are `r1/logs/pdf.console.log` and
`r1/logs/pdf.jsonl`.

One detached continuation was tried solely to accommodate the terminal's
short foreground limit; it exited with no console output. Its retained files
are `pdf-rerun.*` and `pdf-detached.*` in `r1/logs`; no further retry was
performed.

### Editable LaTeX

No dedicated `--to latex` render was started. Per coordinator direction,
further commands stopped after the interrupted PDF execution so that the
failure can be diagnosed rather than worked around. Therefore no editable
LaTeX output exists and no XeLaTeX recompilation check was possible.

## Required checks: status

| Check | Status |
|---|---|
| HTML complete render and packaged source bundle | completed; logs/artifacts retained |
| PDF complete render | completed; `artifacts/pdf/DTDL.pdf` observed at 6,918,194 bytes |
| Dedicated editable-LaTeX render | not run after stop instruction |
| Editable-LaTeX recompilation | not possible |
| PDF visual check including Mermaid/layout | not possible |
| HTML navigation/local-link inspection | not performed |
| Full log scan for non-HTML formats | incomplete because PDF did not finish |
| Source unchanged | original files hash-stable; generated additions in `edition/docs` require cleanup |

## Remaining limitation

The required dedicated editable-LaTeX render and recompilation were not run,
and the completed PDF was not visually inspected. No source or candidate repair
was attempted here.
