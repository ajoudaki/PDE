# Build-environment diagnosis for promotion preparation

Date: 2026-10-16 (Europe/Zurich)

## Scope and outcome

This is a mechanical environment diagnosis only. No candidate, established
book/code file, or scientific content was edited or assessed, no package was
installed, and no full project render was run.

The local environment is ready for a complete HTML render and has a working
XeLaTeX installation with the packages explicitly required by the project.
PDF and editable-LaTeX rendering have one unresolved environment dependency:
the book contains one Mermaid block (`docs/outlook.qmd`), Quarto's non-HTML
Mermaid path requires Chromium to produce the diagram image, and no usable
Chromium executable is installed. Resolve that dependency before claiming the
required complete HTML/PDF/LaTeX validation.

## Exact tool locations and versions

| Tool | Exact executable | Observed version/status |
|---|---|---|
| Quarto | `/tmp/pde-compression-quarto.CoMrum/quarto-1.8.27/bin/quarto` | `1.8.27`; usable now but located in transient `/tmp`, and not on `PATH` |
| Bundled Pandoc | `/tmp/pde-compression-quarto.CoMrum/quarto-1.8.27/bin/tools/x86_64/pandoc` | `3.6.3`, Lua 5.4, `+server +lua` |
| XeLaTeX launcher | `/usr/bin/xelatex` -> `/usr/bin/xetex` | XeTeX `3.141592653-2.6-0.999993`; distribution reports TeX Live 2021 (binary banner says `2022/dev/Debian`) |
| Python command used by post-render hook | `/usr/bin/python` -> `/usr/bin/python3.10` | Python `3.10.12` |
| Python 3 | `/usr/bin/python3` -> `/usr/bin/python3.10` | Python `3.10.12` |
| TeX path lookup | `/usr/bin/kpsewhich` | kpathsea `6.3.4/dev`; `TEXMFROOT=/usr/share/texlive` |

Installed Debian TeX packages checked: `texlive-base`,
`texlive-fonts-recommended`, `texlive-latex-extra`,
`texlive-latex-recommended`, and `texlive-xetex`, all version
`2021.20220204-1`.

Quarto's own diagnostic succeeded for its installation and bundled components:
Pandoc 3.6.3, Dart Sass 1.87.0, Deno 2.3.1, and Typst 0.13.0. It also reported
the system LaTeX installation as OK. The diagnostic completed successfully only
after directing both XDG cache and data locations to writable `/tmp` paths;
without those overrides it tried to create files below read-only
`/home/codex-b/.cache` and `/home/codex-b/.local/share`.

## Required project inputs

The standalone workspace must preserve the sibling layout

```text
<standalone>/
  docs/
  code/
```

and must include the complete tracked `docs/` and `code/` trees, not only the
chapter files. In particular:

- `docs/_quarto.yml` defines the full book, the three formats, and the
  post-render command.
- All chapter `.qmd` files named in `docs/_quarto.yml`, plus
  `docs/references.bib`, are required.
- `docs/html_katex_compat.lua` is required for HTML.
- `docs/pdf_breakable_tables.lua` and `docs/print_code_links.lua` are required
  for PDF and editable LaTeX.
- `docs/package_code_links.py` runs after every render. It requires
  `QUARTO_PROJECT_DIR` and `QUARTO_PROJECT_OUTPUT_DIR` (supplied by Quarto),
  requires the output directory to differ from the project directory, and
  resolves the code tree as the project's sibling `code/` directory.
- The packager deliberately copies the complete source `docs/` and `code/`
  trees beside generated artifacts. Therefore a partial `code/` copy is not a
  faithful standalone build even though the directly referenced maintained
  paths are only:
  `code/GENERAL_P1.md`, `code/MFP_CALCULUS.md`, `code/README.md`,
  `code/tools/two_layer_risk/README.md`,
  `code/tools/two_layer_risk/angle_error_bound.py`,
  `code/tools/two_layer_risk/certificate.py`, and
  `code/tools/two_layer_risk/certificate_kernel.cpp`.

The seven directly linked code resources all exist. The tracked `code/` tree
contains 119 files (about 2.0 MiB at diagnosis time).

No Python/R/Julia/Bash executable-cell fence was found in the book's `.qmd`
files. Consequently Quarto's reported absence of Jupyter and R is not a build
blocker for this book, and the repository-root `requirements.txt` suggestion
from `quarto check` is not a docs-render dependency. `--no-execute` is proposed
below to make that invariant explicit during promotion validation.

Do not carry ignored/generated `docs/.quarto/` state or the ignored
`docs/DTDL.tex` into the standalone source packet. Constructing the packet from
the tracked current-worktree paths avoids those stale artifacts while retaining
any current modifications to tracked candidate inputs.

## TeX readiness

`kpsewhich` resolved every explicitly required package and the principal
Pandoc/Quarto defaults checked:

- explicit: `mathtools.sty`, `fvextra.sty`;
- classes: `book.cls`, `scrreprt.cls`;
- common generated-document dependencies: `amsmath.sty`, `amssymb.sty`,
  `fontspec.sty`, `unicode-math.sty`, `xcolor.sty`, `longtable.sty`,
  `bookmark.sty`, `hyperref.sty`, `upquote.sty`, `microtype.sty`,
  `parskip.sty`, and `fancyvrb.sty`.

Fontconfig resolves Latin Modern Roman and Latin Modern Math. The project sets
`pdf-engine: xelatex`, `latex-auto-install: false`, and
`latex-tinytex: false`, so the system `/usr/bin/xelatex` is the intended engine
and missing packages would fail rather than being installed automatically.

## Chromium blocker

Quarto's installed-source detector treats a Mermaid block as a Chromium tool
requirement. There is one Mermaid-containing chapter: `docs/outlook.qmd`.
HTML uses Mermaid's JavaScript path, but non-JavaScript formats use a generated
PNG and invoke Quarto's Chromium-backed HTML extraction.

`quarto check` reported `Chromium: (not installed)` and Chrome not detected.
No `chromium`, `chromium-browser`, `google-chrome`, `google-chrome-stable`, or
`chrome` executable was found in the inspected standard locations. A Firefox
snap exists, but it is not Quarto's Chromium backend and the snap launcher also
cannot run in the present restricted environment. Thus Firefox is not a
substitute.

No installation was attempted. Before PDF/LaTeX rendering, provide a usable
existing Chromium/Chrome executable and, if it is not discoverable on `PATH`,
set:

```bash
export QUARTO_CHROMIUM=/absolute/path/to/chromium-or-chrome
```

Then rerun the Quarto diagnostic with the same writable XDG overrides. A clean
tool check and an actual complete PDF/LaTeX render are still required evidence;
this diagnosis alone is not validation.

## Proposed standalone assembly and render commands

These commands are proposals for the Astra coordinator to review and run after
assembling the frozen candidate. They were not executed here. They avoid stale
ignored build state, isolate each format so Quarto's output cleaning cannot
delete another format, retain logs, and allow the post-render packager to see
the required sibling `code/` tree.

From `/home/amir/Codes/PDE`:

```bash
STANDALONE=$(mktemp -d /tmp/pde-promotion-build.XXXXXX)
export STANDALONE

git ls-files -z -- docs code \
  | tar --null -T - -cf - \
  | tar -xf - -C "$STANDALONE"

# Apply/copy the exact frozen candidate into "$STANDALONE/docs" and/or
# "$STANDALONE/code" here, without changing the live established files.

export QUARTO=/tmp/pde-compression-quarto.CoMrum/quarto-1.8.27/bin/quarto
export XDG_CACHE_HOME="$STANDALONE/.xdg/cache"
export XDG_DATA_HOME="$STANDALONE/.xdg/data"
mkdir -p "$XDG_CACHE_HOME" "$XDG_DATA_HOME" "$STANDALONE/logs"

# Required for PDF and LaTeX because the book contains Mermaid:
export QUARTO_CHROMIUM=/absolute/path/to/verified/chromium-or-chrome

"$QUARTO" --version
"$QUARTO" check

cd "$STANDALONE/docs"

"$QUARTO" render . --to html --no-execute \
  --output-dir ../artifacts/html \
  --log "$STANDALONE/logs/html.jsonl" --log-format json-stream

"$QUARTO" render . --to pdf --no-execute \
  --output-dir ../artifacts/pdf \
  --log "$STANDALONE/logs/pdf.jsonl" --log-format json-stream

"$QUARTO" render . --to latex --no-execute \
  --output-dir ../artifacts/latex \
  --log "$STANDALONE/logs/latex.jsonl" --log-format json-stream
```

Why distinct output directories are necessary: the project-level configured
output is `../data/generated/DTDL`, and Quarto normally cleans the project
output directory before a render. A shared directory across three sequential
renders could therefore erase earlier products. `--output-dir` is supported by
this Quarto executable and overrides that location per format. Each selected
directory remains separate from `docs/`, satisfying the post-render guard.

Expected principal artifacts are `DTDL.html`/the HTML book tree under
`artifacts/html`, `DTDL.pdf` (and retained intermediate TeX because
`keep-tex: true`) under `artifacts/pdf`, and editable `DTDL.tex` under
`artifacts/latex`. Each post-render output should also contain packaged
`docs/` and `code/` source bundles.

## Checks the coordinator should retain with the actual render

1. Record `git rev-parse HEAD`, hashes of every dirty/frozen candidate input,
   the Quarto/Pandoc/XeLaTeX/Chromium versions and exact paths, and the three
   exact commands above.
2. Require zero render-command failures and inspect all three logs for broken
   cross-references/citations, duplicate identifiers, malformed formal
   environments, Lua-filter warnings, Mermaid/browser failures, and TeX
   overfull or fatal diagnostics.
3. Verify HTML navigation and local links, especially that every original
   `../code/...` HTML link was rewritten to a packaged file that exists.
4. Verify that each output contains its complete packaged `docs/` and `code/`
   bundle and that PDF/LaTeX local code URLs resolve under that packaged layout.
5. Verify the PDF visually, including the Mermaid diagram, wide displays,
   two-column tables, page breaks, and code wrapping; build success alone does
   not establish layout correctness.
6. Confirm the dedicated LaTeX output is editable and recompiles with
   `/usr/bin/xelatex` in its packaged location.
7. Preserve the three logs and artifact hashes as promotion evidence. Do not
   treat the successful lightweight `quarto check` run in this diagnosis as a
   substitute for the required complete project renders.

