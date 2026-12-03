# Publication-receipt repair completed

## Outcome

The saved publication receipt chain is repaired through actual successful
executions. The unchanged publication checker passes **457 checks**, with
**679 default audited declarations** and **3,005 sweep systems**. Independent
review verifies the hosted proof evidence, regenerated paper, final hashes,
unchanged scientific inputs, and every rendered page.

This follows the Newton/root-product component merged in PR #331 at source
head `d42db2a1c0ae06e07f807b6262071356ceef54f1`. Tracking/evidence PRs #336,
#338 and #341 were merged externally before the final generated outputs were
available; those merges alone did not complete this repair. The actual repair
is published from `fix/newton-publication-artifacts-20261202`.

## Source-bound hosted Lean evidence

The original hosted run `46997638627` completed its Lean job
`143881475671` successfully, including the heavy prebuild, full default
build, canonical audit, and every-module audit. Its Python job failed the
then-stale publication hash; its aggregate failure is retained as historical
fact, rather than relabelled as passing.

The actual tested PR merge was
`caa45a6c23917b335508543ff4707d7c1e963b68`, with workflow head
`d42db2a1c0ae06e07f807b6262071356ceef54f1`. Artifact `15669859253` has
SHA-256 `52c0b67d6d45a1bc7670314b0cfcd9c984d1f3851c38577d50b2edd4651922fe`.
Archive integrity, all six members, successful execution, and every source
hash were independently verified before adopting its generated outputs.

| Qualification scope | Observed result |
| --- | --- |
| Canonical source inventory | 294 entries, including 290 Lean sources |
| Default audit | 679 declarations; exact source/log/report agreement |
| Full-module build | 240 targets, passed |
| Full-module audit | 99 files, every elaboration exit zero |
| Full-module printed axioms | 1,142 answers for 1,055 unique declarations |
| N9 component | All nine declarations agree with the original component receipt |
| Foundational axioms | Only `propext`, `Classical.choice`, `Quot.sound` |
| Dependency pins | Lean 4.19.0; Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` |

The canonical report changes only five newly inventoried source entries and
the registered-library `lakefile.toml` hash. Every non-source claim and
limitation remains unchanged. The fresh default `axioms.log` is byte-identical
to the previous log. The workflow did not upload `sparse-demo.log`; the
successful unchanged verifier and its fresh report attest the demo execution,
and the existing standalone demo log remains explicitly historical.

See `HOSTED_ADOPTION.md`, `hosted-adoption.json`, the retained archive/logs,
and `INDEPENDENT_HOSTED_REVIEW.json` for exact custody and checks.

## Canonical paper replay and fidelity

The unchanged `scripts/build_ic_curve_paper.py` ran successfully against the
verified fresh Lean receipt, using offline pdfLaTeX with shell escape disabled.
Its original gate reports **zero warnings and zero overfull boxes**. The
manuscript, abstract, proof-status metadata, generated data macros, scientific
data and canonical builder/checker sources remain unchanged.

The original TeX installation contained readable package/font sources but
lacked lookup databases and compiled formats. Process-local configuration and
temporary formats/maps restored its offline operation. Documented configuration
selects the original Latin Modern text families, retains the original math
fonts, disables unused EPS conversion for this PDF-only manuscript, and
restores the original CMEX8 parenthesis Unicode mapping. These are local
rendering settings; no acceptance gate or manuscript text was edited.

The final document has **66 A4 pages**, embedded scalable fonts and no Type 3
bitmap fonts. All 66 final page renders are pixel-identical at 90 dpi to the
independently visually reviewed Latin Modern version. Comparison with the
original finds no clipping, missing visible glyphs, overlap, or content loss.
All remaining normalized text differences are classified as extraction order
or whitespace/line-hyphen segmentation; control-character counts match the
original. No byte-identical PDF claim is made across engines. All five changed
figure PDFs are pixel-identical to the originals at 144 dpi; the changed PNG
has identical RGB pixels. Submission-sheet changes record current hashes and
honest build provenance while preserving historical entries.

| Final artifact | SHA-256 |
| --- | --- |
| Lean verification receipt | `4223fae7c176d363f5c4fec1a80f1cd18f56f5abed439aebb60a40e229054622` |
| Paper verification receipt | `39287b07f100b7dc007f73f9d6ad94cc011b9ee2bbb027ea4c53f9979e91c259` |
| Paper PDF | `bde12d9cb22255167666b6f2cf6bd91cdbe532990eaabd9003789259c963fbe3` |

See `paper-canonical-final.json`, `paper-final-visual-verification.json`,
`INDEPENDENT_FINAL_TEXT_REVIEW.json`, `PROVENANCE_REVIEW.md`, and
`publication-final.json` for final execution and review evidence.

## Preserved unsuccessful attempts

Two local Lean heavy prebuilds exited 137 at approximately 3.5 GiB peak child
RSS, without a Lean proof diagnostic. The observations are consistent with an
external memory limit; an exact source-bound successful hosted run resolved
the dependency. Those local attempts are not presented as successful proofs.

Automatic approval review rejected Tectonic's resource request to
`relay.fullyjustified.net` because transmitted data and authorization were not
established. The request was not retried or redirected. The initial offline
pdfLaTeX call lacked formats; configured public-package download also failed
on local package configuration access/metadata. The completed build instead
uses existing readable resources without network, package downloads, or
permission/approval changes. A first bitmap-font PDF was rejected during
quality review and replaced by the qualified final rendering. Attempt records
are retained without conflating intermediate receipts with final adoption.

## Patch hygiene

The staged whitespace scan flags only original trailing whitespace or blank
EOF lines in retained raw execution logs. Those bytes are preserved for
archive/log hash fidelity. The same scan on all non-log files passes; no
source or prose whitespace issue remains.

## Scope and run report

This repairs provenance and generated artifacts for the proved Newton/resultant
component. Generic elimination interchange, actual arbitrary-summand source
specialization, prime-field target existence, and the full higher-summand
growth theorem remain open. No sharper slope or ECDLP speedup is claimed.
The new repair commit's aggregate CI status is reported separately in its PR;
it is not inferred from the successful targeted publication check.

Model: GPT-6 Astra Pro; exact version and thinking setting are not exposed.
Run hash `rh1-78b4f8e102b0e050`; session `0fa0dde44471`; up to four workers,
with one Lean owner and separate paper/provenance reviewers. No paid compute.
