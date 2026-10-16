# Build-environment appendix: Chromium resolution

Date: 2026-10-16 (Europe/Zurich)

## Outcome

The Chromium dependency identified in `BUILD_ENVIRONMENT.md` can be satisfied
without an installation. A deeper permitted search found an existing Chromium
headless-shell distribution at:

```text
/tmp/radial-viewer-browser/browsers/chromium_headless_shell-1161/chrome-linux/headless_shell
```

Observed browser version:

```text
Chromium 134.0.6998.35
```

Executable SHA-256:

```text
c830eefd2dfdadf9904c772d71a472dac36290e5176cf631019b3b19de09bb62
```

The ELF executable is x86-64, dynamically linked, 292,742,776 bytes, and
`ldd` reported no missing shared libraries. Its adjacent distribution is about
310 MiB and contains the required headless resource packs, ICU data, EGL/GLES,
SwiftShader/Vulkan libraries, V8 snapshot, and locale directory. Preserve the
whole `chrome-linux/` directory; the executable is not a standalone file.

No package was installed, no book/candidate file was changed, and no book
render was run.

## Usability checks and sandbox distinction

With

```bash
export QUARTO_CHROMIUM=/tmp/radial-viewer-browser/browsers/chromium_headless_shell-1161/chrome-linux/headless_shell
```

Quarto 1.8.27's diagnostic reports:

```text
[✓] Checking Chrome Headless....................OK
    Using: Chrome found on system
    Path: /tmp/radial-viewer-browser/browsers/chromium_headless_shell-1161/chrome-linux/headless_shell
    Source: QUARTO_CHROMIUM
```

However, inspection of Quarto 1.8.27 shows that this particular check only
detects the configured file; it does not launch the browser. A direct launch
test was therefore performed with a trivial in-memory HTML page, not the book.

Inside the restricted command sandbox, Chromium terminated at
`sandbox_host_linux.cc` with `Operation not permitted`, including when passed
`--no-sandbox`, `--disable-setuid-sandbox`, `--disable-gpu`, and
`--disable-dev-shm-usage`. The same executable then launched successfully in a
narrowly approved unsandboxed execution and returned:

```html
<html><head></head><body>chromium-smoke-ok</body></html>
```

The successful command was mechanically equivalent to:

```bash
CHROMIUM=/tmp/radial-viewer-browser/browsers/chromium_headless_shell-1161/chrome-linux/headless_shell
PROFILE=/tmp/pde-chromium-smoke-profile-escalated
mkdir -p "$PROFILE"
timeout 20s "$CHROMIUM" \
  --no-sandbox --disable-setuid-sandbox --disable-gpu \
  --disable-dev-shm-usage --user-data-dir="$PROFILE" \
  --dump-dom 'data:text/html,<html><body>chromium-smoke-ok</body></html>'
```

This establishes that the browser distribution itself is usable. It also
establishes an execution constraint for the eventual validation: the complete
PDF and editable-LaTeX renders must run outside the restricted process sandbox
because their Mermaid conversion launches Chromium. HTML rendering may not
need Chromium, but using one consistent approved build context for all three
formats makes the environment record easier to audit.

Quarto's Mermaid screenshot path launches the configured executable with
`--headless`, `--no-sandbox`, `--disable-gpu`, a one-renderer limit, and a
remote-debugging port. Thus no extra browser flags need to be added to the
Quarto render command. Set `QUARTO_CHROMIUM` and retain the actual render log.

## Recommended environment for the frozen assembly

Extend the commands in `BUILD_ENVIRONMENT.md` with:

```bash
export QUARTO=/tmp/pde-compression-quarto.CoMrum/quarto-1.8.27/bin/quarto
export QUARTO_CHROMIUM=/tmp/radial-viewer-browser/browsers/chromium_headless_shell-1161/chrome-linux/headless_shell
export XDG_CACHE_HOME="$STANDALONE/.xdg/cache"
export XDG_DATA_HOME="$STANDALONE/.xdg/data"
mkdir -p "$XDG_CACHE_HOME" "$XDG_DATA_HOME"

"$QUARTO" check
"$QUARTO_CHROMIUM" --version
sha256sum "$QUARTO_CHROMIUM"
```

Then run the already proposed complete HTML, PDF, and LaTeX commands only after
the candidate is frozen and assembled. The PDF and LaTeX commands require the
narrowly escalated/unsandboxed command execution described above. No full
render was attempted during this diagnosis.

Both Quarto and Chromium currently reside below `/tmp`; they are therefore
session-local rather than durable system dependencies. Recheck both paths,
versions, and hashes immediately before rendering. If either disappears, use
the fallback below rather than silently changing tool versions.

## Study-local Quarto installer fallback

Quarto 1.8.27 exposes the exact noninteractive installer command:

```bash
quarto install chromium --no-prompt
```

The installed implementation uses `quartoDataDir("chromium")`. With a local
`XDG_DATA_HOME`, it therefore installs below
`$XDG_DATA_HOME/quarto/chromium`, not into `/usr`, the repository source tree,
or the user's default home. A scoped fallback command is:

```bash
GEN=/home/amir/Codes/PDE/data/generated/initialization_only_joint_promotion_20261016/chromium-env
QUARTO=/tmp/pde-compression-quarto.CoMrum/quarto-1.8.27/bin/quarto

mkdir -p "$GEN/xdg-cache" "$GEN/xdg-data" "$GEN/logs"

XDG_CACHE_HOME="$GEN/xdg-cache" \
XDG_DATA_HOME="$GEN/xdg-data" \
"$QUARTO" install chromium --no-prompt \
  --log "$GEN/logs/quarto-install-chromium.jsonl" \
  --log-format json-stream
```

For this Quarto build, the bundled Puppeteer 9.0.2 preferred Chromium revision
is `869685`. On Linux the expected executable after that scoped installation is:

```text
/home/amir/Codes/PDE/data/generated/initialization_only_joint_promotion_20261016/chromium-env/xdg-data/quarto/chromium/linux-869685/chrome-linux/chrome
```

The writable XDG override mechanism is viable: Quarto successfully created and
used alternate cache/data directories during diagnostics, and its installed
source resolves the Chromium download directory through `XDG_DATA_HOME` as
described above. An actual installer download was intentionally not run because
a working browser already exists. Therefore network reachability of the old
revision archive was not tested. If the fallback is needed and an in-sandbox
attempt fails due to network restriction, rerun only this scoped installer with
network escalation; do not install globally and do not use `--update-path`.

After a fallback install, set `QUARTO_CHROMIUM` to the exact generated path,
record its version and SHA-256, perform the same trivial unsandboxed browser
smoke test, and only then render the frozen assembly.

