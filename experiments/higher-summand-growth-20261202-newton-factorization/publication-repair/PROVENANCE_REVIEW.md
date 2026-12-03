# Independent publication-receipt review

Date: 2026-12-02 (America/Los_Angeles). Parent repair: PR #336, continued in
tracking PR #341.
Reviewer: `/root/research_state`, separate from the receipt/runtime and paper
build workers. No Lean execution or receipt/source mutation by this reviewer.

## Initial diagnosis

Read-only source and digest comparison at repair tracking commit
`f81da38fbb2f04edbcb437146f458a6ed3249bba` agrees with the unchanged publication
guard: among the entries already recorded in
`experiments/ic-lean/verification.json`, exactly one digest is stale:

| File | Recorded SHA256 | Current SHA256 |
| --- | --- | --- |
| `formal/lakefile.toml` | `fb31f690e72083a4c426f1074e733a57bbba3cba77e57c3d3b26769fe0b8703a` | `6be5476955ad7be494a606f93b9f52a1ab5c2640e0c5937d3939f3ae2ced727a` |

The existing paper receipt is internally consistent before refresh; it hashes
the previous Lean receipt. Updating the latter therefore requires refreshing
the dependent paper receipt through its canonical builder.

The canonical source inventory also includes five files absent from the old
receipt: `GrowthSlice.lean`, `SummandGrowthTransfer.lean`,
`N8PaddedResultantProbe.lean`, `N8S4SymmetryProbe.lean`, and
`N9PaddedRootProduct.lean` (the first two under `formal/ICFallDegrees/`).
Canonical regeneration should expand the recorded source inventory from 289
to 294 entries: 290 Lean sources plus the toolchain, Lake configuration,
manifest, and verifier script. This inventory count is not a count of
kernel-audited declarations or independently built modules.

At this checkpoint all formal sources, Lake configuration, and the canonical
verification, paper-build, and publication-check scripts match the published
proof head `d42db2a1c0ae06e07f807b6262071356ceef54f1`. The refresh should not
change those sources or acceptance criteria.

## Canonical dependency chain

1. `scripts/verify_lean_fall_degrees.py` scans the complete specified source
   inventory; builds the default `ICFallDegrees` target; runs `Audit.lean` and
   `SparseDemo.lean`; checks the expected audit declaration set, allowed
   axioms, executable-demo output, Lean 4.19.0 and the actual pinned Mathlib
   revision; then writes the four canonical verification/build/audit/demo
   outputs. A changed digest alone does not justify marking this run passed.
2. `scripts/build_ic_curve_paper.py` reads the regenerated Lean receipt,
   regenerates the data macro and figures, builds the PDF using its existing
   warning/reference/overflow gates, and writes
   `experiments/ic-curve-paper/verification.json` with the new dependency and
   output hashes. Its deterministic source date and explicitly selected
   TeX engine are preserved and recorded.
3. `paper/eprint-curve-lfd-bounds/EPRINT.md` is refreshed only for generated
   artifact digests, observed page count if needed, and a truthful dated
   provenance note. Manuscript and abstract text, mathematical claims,
   author/license decisions, historical archived receipts, and proof-status
   classifications are not changed by this repair.
4. The unchanged `scripts/check_publication_artifacts.py` must pass after
   refresh. It checks saved-file consistency, not a fresh theorem proof.
   Passing it does not replace the preceding canonical execution evidence.

The default `Audit.lean` declaration set remains 679. The N9 nine-declaration
receipt is separate. Full-module CI is also separate, so neither source
inventory coverage nor the default audit should be described as proving every
new standalone module.

## Local attempts and hosted fallback

The retained `heavy-build.log` and `heavy-serial.log` both report that
`ICFallDegrees.GeneratedPrimeLower` exited with code 137; they contain no Lean
proof diagnostic for that failure. The recorded interpretation is consistent
with an external memory limit, with no exposed cgroup limit and no trigger of
the available-memory safeguard. These are failed local preparation attempts,
not completed canonical verification or mathematical refutations.

The `local-attempts.json` record accurately says the canonical verifier did
not run and its saved verification JSON was not changed. A hosted result from
run 46997638627 is an acceptable alternative when it is source-bound:

- Verify the exact run/head/job and successful canonical verification step.
  The audit artifact is uploaded with `if: always()`, so artifact existence
  alone is insufficient.
- Verify the archive digest and identify the fresh canonical receipt and
  logs, avoiding unrelated archived copies inside the same artifact.
- Require `build: passed`, the expected 679 declaration names and permitted
  axiom sets, no placeholders or project axioms, the demo success record,
  Lean 4.19.0, and the pinned Mathlib revision.
- Compare every regenerated source digest with the repair checkout and
  independently verify the expected inventory has no missing or extra entry.
- Keep hosted execution distinct from local replay, and report the all-module
  job and aggregate CI conclusion separately.

## Final-review acceptance criteria

The final review will check the actual refreshed files and execution logs,
including these invariants:

- Every new saved digest matches its file, and the generated Lean receipt's
  audited declaration map agrees with its fresh `axioms.log` and `Audit.lean`.
- Canonical output provenance is tied to a successful local run or the exact
  validated hosted artifact; failed local attempts remain recorded.
- All original declaration sets, substantive theorem/source files, manuscript
  text, abstract, source data and limitations remain unchanged. The five newly
  inventoried files are recorded without converting inventory into an audit
  claim.
- Generated paper outputs come from a successful canonical build with zero
  warnings and overfull boxes. If the PDF or figures change, compare their
  content and presentation with the saved original artifacts before adoption;
  no byte-reproducibility claim is inferred from a different build environment.
- The submission sheet matches the actual output digests and page count and
  describes the current replay without rewriting historical provenance.
- The unchanged publication guard passes; source-repository CI and workspace
  index status remain explicit and are not inferred from this check.

## Observed hosted adoption

Independently inspected the downloaded archive, retained job metadata and log,
adoption record, original canonical copies, and actual adopted files. The
checks summarized in `INDEPENDENT_HOSTED_REVIEW.json` passed. This reviewer
did not execute Lean locally.

The successful Lean job is **143881475671** in run **46997638627**. The workflow
head is `d42db2a1c0ae06e07f807b6262071356ceef54f1`; the job log records the
actual PR merge checkout as
`caa45a6c23917b335508543ff4707d7c1e963b68`. Artifact **15669859253** has
93,802 bytes and SHA256
`52c0b67d6d45a1bc7670314b0cfcd9c984d1f3851c38577d50b2edd4651922fe`, matching
the retained GitHub metadata. Archive CRC checks passed. Every one of its six
member byte counts and hashes matches the custody record. The three adopted
canonical outputs and three separately retained all-module outputs are
byte-for-byte copies of their respective archive members.

The adopted canonical receipt SHA256 is
`4223fae7c176d363f5c4fec1a80f1cd18f56f5abed439aebb60a40e229054622`.
Rehashing the complete expected inventory confirms exactly **294 entries**:
**290 Lean sources** and four configuration/verifier files. All match the
current checkout. Every non-source field of the canonical JSON, including
the declaration map and limitations, is identical to the previous receipt.
The source-map delta is exactly the five previously identified additions
and the corrected `formal/lakefile.toml` digest. All formal sources and the
canonical verifier, all-module checker, paper builder, and publication guard
match the actual tested merge checkout. An unrelated Jacobian replay script
and workflow job added on the newer base are outside this source-equivalence
claim.

The default audit has **679 declarations**. Its source command set, fresh
audit replies, and JSON dependency map agree exactly. The separate all-module
receipt reports **240 requested build targets**, **99 files containing axiom
commands**, **1,142 printed answers**, and **1,055 unique declarations**.
Independent parsing checked every file's ordered command/reply count,
qualified names (including namespace-local short names), zero exit code, and
consistent dependency lists on repeated declarations. All dependencies lie
in `{propext, Classical.choice, Quot.sound}`; source scans contain none of the
prohibited proof escapes. The N9 source remains at SHA256
`ee9dfd2a7457ed74ee90702c8fe8cf45e8c2cdd33c804757f458795bd89b5e4d` and its
nine declarations are included in this hosted audit. Lean 4.19.0 and Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b` match the project pins.

The workflow did not upload `sparse-demo.log`. The existing file is preserved
byte-for-byte as **historical evidence**, not relabeled as a fresh download.
Fresh demo execution is attested by the successful unchanged canonical
verifier, its enforced output assertion, and its generated passed field.
This distinction is explicit in the custody record. The successful Lean job
does not turn the original aggregate CI result into success: that aggregate
failed because the Python job encountered the stale publication receipt.

## Observed offline paper configuration

The earlier network resource request was rejected by automatic approval
review. No retry of that host or mirror, permission change, or approval
configuration change forms part of the accepted route. Installed readable
TeX package data supplied the temporary formats and font maps. Process-local
kpathsea settings select those readable trees and temporary generated caches.

The first completed offline compile correctly failed the unchanged canonical
gate on one warning: the graphics driver had automatically loaded EPS
conversion while shell escape was disabled. The manuscript's six image
includes are explicitly PDF files. The final temporary `graphics.cfg` uses
the installed `pdftex.def` driver's documented `\DoNotLoadEpstopdf` switch,
then inputs the unchanged installed `graphics.cfg`. This selects the
documented PDF-source behavior; it does not filter diagnostics. The canonical
`-no-shell-escape` flag and zero-warning/zero-overflow gates remain in force.

The exact configuration and installed-file hashes are recorded in
`paper-offline-graphics-config.json`; the temporary configuration SHA256 is
`dc2341295370aa9189e0954e6e7b1f83b20eb7df8e1ac7e927877ffb857af378`.
Independent inspection of that file and the installed driver's implementation
agrees with this account. The first zero-warning canonical run is recorded in
`paper-offline-final.json`: exit 0 in 13.1 seconds, with the adopted Lean
receipt unchanged throughout. This run passed the build gates but is retained
as a font-quality diagnostic pending the content review described below.

## Paper quality review and resolution

Independent comparison confirms that the five changed figure PDFs render
pixel-identically to their saved originals at 144 dpi with Poppler; the
changed `curve-sweep.png` also has identical RGB pixels. This is a comparison
at the stated raster resolution, not a claim of binary PDF equality. The
observations are retained in `INDEPENDENT_FIGURE_REVIEW.json`.

The first zero-warning PDF keeps 66 pages and all manuscript, data-macro,
and abstract source hashes. The A4 MediaBox width differs by approximately
0.004 points, with unchanged height. Inspection of its first six rendered
pages found no missing visible glyphs, clipping, or overflow. However, its
Type 3 EC text fonts lack Unicode maps: text extraction drops ligatures and
returns control characters for some punctuation. The original PDF embeds
Latin Modern body fonts. This is a concrete search/copy quality regression,
so source identity and the successful compiler gate are not sufficient to
accept this particular PDF. The paper worker resolved the font setup using
installed resources as described below, without changing the manuscript or
acceptance gates.

The final local `fonttext.cfg` first inputs the unchanged installed
`fonttext.ltx`, then selects `lmr`, `lmss`, and `lmtt` text families. These
are the Latin Modern defaults selected by the installed stock file for
Unicode TeX engines, and they match the original published PDF's actual
embedded text families. Computer Modern math is retained. The configuration
SHA256 is
`069961285e23a8983863568dbf4ee6eb3cbb7742eade58da1c867f31eb8b225c`.
The resulting PDF contains no Type 3 fonts and restores the body-text
ligatures and punctuation. This is recorded in `paper-lm-format.json` and
`paper-lm-build.json`; the bitmap-font output remains diagnostic evidence.

This reviewer personally inspected **all 66 pages** of the Latin Modern
build in eleven six-page contact sheets rendered by Poppler at 90 dpi.
The inspection covered the figures, tables, displayed equations, proof
appendix, page numbering, section transitions, and references. No visible
clipping, overlap, missing glyph, black box, or other layout defect was found.
This is a visual artifact review at the stated resolution, not a new
mathematical review of every theorem in the manuscript.

One remaining text-extraction difference was the Unicode label of a pair of
CMEX8 large parentheses in Figure 1. The final temporary `pdftexconfig.tex`
inputs the installed configuration and adds only the font-specific mappings
`tfm:cmex8/parenleftbig` to U+0028 and `tfm:cmex8/parenrightbig` to U+0029.
The meanings agree with the installed LaTeX CMEX glyph-mapping data and the
original PDF. The temporary INITEX brace catcodes are confined to a local
group. The exact configuration is preserved in `paper-cmap-format-2.json`,
SHA256 `d0937f196d70b3b350af6b32a3b8502ac9b60d0675b489c86ba650d94065df91`.
The first unsuccessful format-generation syntax attempt remains recorded;
it is not counted as a successful build.

The final build in `paper-canonical-final.json` exits 0 in 13.659 seconds.
The canonical receipt reports **zero LaTeX warnings, zero overfull boxes,
and no unresolved references or citations**. This reviewer independently
rehashed the six source and seven output/data entries in that receipt and
verified the stable adopted Lean input. The builder's unchanged SHA256 is
`787834c6878558c565224e766b066469ff6090adf4698785252ed0b51399c5a0`.

Independent hashing of all 66 final PNG files confirms that every file is
exactly equal to its corresponding personally inspected Latin Modern render
and to its recorded render digest. Thus the final Unicode-label correction
changes no rendered pixel in that comparison. Final text extraction has the
same control-character counts as the original PDF: U+0000 and U+0001 each
46 times, U+000C four times, and U+0012 and U+0013 each twice. The repair does
not claim to make the pre-existing mathematical extraction fully Unicode
clean.

The independently recomputed normalized text comparison has **49 of 66
pages equal** and token sequence similarity **0.9968606562**. Normalization
uses Unicode NFKC, joins words split at a line-end hyphen, and collapses
whitespace; it does not discard alphabetic content. Every one of the 31
remaining difference groups was classified:

- **21 move groups** contain the same inserted/deleted token multisets,
  arising from extracted float/section paragraphs or page numbers changing
  position in the extraction order.
- **10 replacement groups** differ only in whitespace or line-hyphen
  segmentation, such as `offthe` versus `off the`, or a space after `cutoff`.
  Letters, numbers, and mathematical symbols are preserved.

There is no unclassified content difference in this comparison. Exact PDF
byte equality, identical line/page breaks across engines, and exact raw
extracted-text equality are not claimed. The final artifact remains 66 A4
pages; the approximately 0.004-point width rounding is the previously
identified engine difference. `INDEPENDENT_FINAL_TEXT_REVIEW.json` retains
the exact groups, independent classification checks, and final render binding.

## Final receipt and metadata verdict

**Passed for this publication-receipt repair.** The frozen artifact hashes
reviewed are:

| Artifact | SHA256 |
| --- | --- |
| Lean receipt | `4223fae7c176d363f5c4fec1a80f1cd18f56f5abed439aebb60a40e229054622` |
| Paper receipt | `39287b07f100b7dc007f73f9d6ad94cc011b9ee2bbb027ea4c53f9979e91c259` |
| Final paper PDF | `bde12d9cb22255167666b6f2cf6bd91cdbe532990eaabd9003789259c963fbe3` |
| Updated submission sheet | `26c1e7a0395b9b3f315c1ad6958f020edcb18c6237898e246c74cea2605bf786` |

The submission-sheet diff updates the current PDF digest, retains the
manuscript/abstract digests and historical provenance, labels the older Lean
receipt historical, and adds dated, accurate descriptions of the fresh
hosted receipt and offline paper build. It separates the 679 default-audit
declarations from the 1,055 unique all-module declarations and explicitly
states that the repair does not complete the higher-summand growth theorem.
Its engine, font, configuration, rendering, and limitations descriptions
agree with the observed files. No external submission was performed.

The final unchanged publication guard was executed by the paper worker and
then independently rerun by this reviewer on the frozen files. Both runs
exit **0** with **457 checks**, **679 default-audit declarations**,
**3,005 sweep systems**, and **zero failures**. The checker SHA256 is
`55b9491602e25fcb3f3c600db0f0ed7fabf70a2a41ab5971667d1fcdbdb8dc3d`; it
matches the tested source. The retained final log SHA256 is
`2e300474ca40a43d15cc9cb45f0ab8ffa58ffe3444dfc1a35fa14a3334b377cd`.
`INDEPENDENT_PUBLICATION_REVIEW.json` binds this verdict to the actual files.

Formal sources, validation scripts/gates, manuscript, abstract, generated
TeX data macros, numerical source data, and `proof-status.json` remain
unchanged. This repair refreshes their provenance and generated publication
artifacts; it makes no additional theorem, broad higher-summand growth,
sharpness, novelty, or cryptanalytic-performance claim. The source-repository
repair PR's CI and workspace index check/status remain separate tasks owned
by the parent and are not inferred from the local publication guard.
