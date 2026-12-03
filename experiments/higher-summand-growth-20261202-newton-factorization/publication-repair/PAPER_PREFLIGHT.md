# Publication rebuild preflight, 2026-12-02

This records the initial unsuccessful environment preflight against the **old** Lean receipt
`27769a3c50b4b6210608805884751ffee18ae9c2874ceda8912d6dbff8cc170d`.
It is not a repaired publication receipt or a fresh proof binding.
The later successful offline replay is recorded in `PAPER_FINAL_REPLAY.md`;
the attempts and restoration state below are retained as historical evidence.

## Actual attempts

1. The unchanged canonical builder was invoked with an explicit PATH selecting
   the original Tectonic 0.17 engine. Automatic approval review rejected its
   request to `relay.fullyjustified.net`: the review could not establish what
   data the build sends or authorization for potential manuscript/repository
   disclosure. The request was not retried or routed through another host.
   The local Tectonic cache was empty; no local bundle archive was found.
2. A materially safer offline invocation of the unchanged builder selected
   installed pdfLaTeX, preserving its canonical `-no-shell-escape` option.
   It exited 1 in 4.37 seconds because `pdflatex.fmt` is unavailable; mktexfmt
   reported no matching format entry and zero configured formats.

3. The coordinator authorized a distinct package-based alternative: acquire
   public Debian TeX archives through the configured apt wrapper, then compile
   offline. `apt-get download texlive-latex-base texlive-latex-recommended
   texlive-pictures texlive-latex-extra` exited 100 immediately: the process
   could not read `/etc/apt/apt.conf.d/80-applied-apt-retries` (permission
   denied), and package metadata could not locate any of the four names.
   UID was 1000 and sudo was unavailable. No package was downloaded. This
   route was stopped without changing package-source, permission, or approval
   configuration. Exact evidence is in `paper-package-download.json` and log.

## State immediately after the initial failures

All partially regenerated figures were restored byte-for-byte from the frozen
original snapshot. Every original-manifest entry matches, including the
66-page PDF, generated TeX, paper receipt, submission sheet, manuscript and
abstract. No mathematical manuscript text or publication guard was changed.
No new PDF exists, so no rebuilt-page visual approval is claimed. Original
page renderings and text/dimension hashes remain ready for later comparison.

## Resume condition recorded after the initial failures

Obtain a verified fresh canonical Lean receipt and an approved local TeX
resource set (a complete Tectonic cache/bundle or complete pdfLaTeX package
installation). Run the unchanged canonical builder, compare all 66 pages and
text, update only resulting artifact digests/provenance, and require the
unchanged publication validator to pass. The rejected external request must
not be bypassed.

## Subsequent resolution

The source-bound hosted Lean receipt was subsequently validated and adopted.
Read-only inspection also established that the required TeX resources were
already installed: missing generated format/maps and database-only default
lookups had made them undiscoverable. A process-local resource search path,
format and font-map generation enabled a fully offline canonical rebuild.
The initial successful compile still had bitmap text fonts, so it remained
a diagnostic attempt. Matching the published Latin Modern text defaults and
two CMEX8 Unicode labels resolved that concrete quality regression. The
final 66-page build, page inspection, exact source invariants and passing
unchanged publication guard are recorded separately in `PAPER_FINAL_REPLAY.md`.
Neither the rejected Tectonic host nor an alternative mirror was contacted.
