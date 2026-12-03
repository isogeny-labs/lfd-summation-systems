# Canonical paper publication after N49 hosted adoption

**Scope:** read-only procedure review, prepared from the unchanged builder and artifact checker. This file does not authorize or record a build, hosted adoption, publication, or submission. The six reviewed manuscript/status files remain frozen until root opens the next publication edit window. No Lean process is needed for these paper steps.

## Preconditions and ordering

1. Root finishes custody verification and adoption of the successful N49 hosted artifact. The adopted `experiments/ic-lean/verification.json` and `axioms.log` must be the exact verified artifact bytes, agree with the current formal source/manifest, and contain the exact **689 default names**, including the three N48 endpoints and seven N49 declarations. Obtain run/job/artifact identifiers, source commit/tree, source-file count, and separate all-module counts from that artifact. Do not infer them from earlier N11/N40 receipts.
2. Preserve the previous canonical paper PDF/report, generated TeX and six regenerated figure files, plus their hashes. Record hashes of the unchanged build/check scripts, the adopted Lean report/log, all six reviewed source/status files, the offline runtime receipt, and the saved figure/data inputs. Open a successor status-only edit window; preserve the completed textual review against its existing six hashes.
3. Update the **current** hosted-status paragraph in the TeX after adoption and before building. It can then state the actual hosted qualification and source binding. Keep historical paragraphs and all mathematical scope unchanged. Update status fields in two phases: hosted adoption first; final PDF/visual/guard completion only after those events succeed.
4. Run the unmodified canonical builder using the process-local offline environment below. The builder obtains `\LEANDECLS` from the adopted report; do not hand-edit generated macros or insert 689 by an independent mechanism.
5. Inspect the actual canonical output, update the EPRINT page/digest fields, complete the full-PDF visual review, and update the remaining current status fields. Run the read-only artifact checker on that final state. If the TeX changes after the build, rebuild and repeat the PDF/guard checks; EPRINT/README/proof-status updates alone do not change the PDF.
6. Freeze a new source-bound build/visual/guard receipt and a final successor textual-status review, preserving the earlier reviews and preview attempts. Root handles git/CI/publication. No external ePrint submission is part of this procedure.

## Exact builder write set and failure behavior

`build_ic_curve_paper.py` overwrites these **nine distinct repository files**:

| File(s) | Effect |
|---|---|
| `paper/curve-sweep-data.tex` | Regenerates sweep macros/tables, including `\LEANDECLS = len(adopted audited_declarations)` |
| `paper/figures/curve-sweep.pdf`, `curve-sweep.png` | Initially draws the provisional figure, then the imported figure module overwrites both with its final version |
| `paper/figures/lfd-depth.pdf`, `closure-dims.pdf`, `msummands.pdf`, `binary-deep.pdf` | Regenerates four more vector figures from existing saved records |
| `paper/curve-lfd-bounds.pdf` | Replaces the canonical PDF only after the final TeX warning/reference/overflow gate passes |
| `experiments/ic-curve-paper/verification.json` | Replaces the paper report after the successful PDF copy, binding six named sources and seven unique output paths |

The builder does **not** edit the manuscript TeX, proof-status, README, EPRINT, abstract, N8 document, adopted Lean report/log, `paper/solving-degree-data.tex`, or `paper/figures/lfd-variables.pdf`. The latter two remain manuscript inputs and need supplementary custody hashes. No experiments or closure computations are rerun.

Generated data and figures are written **before** TeX compilation. A failed build can therefore leave those files changed while retaining the old canonical PDF/report. Preserve the initial output snapshot and any failed build log before a repair; do not describe that mixed state as qualified. The builder uses `TemporaryDirectory`, so its internal TeX logs are deleted on normal scope exit. Capture the actual builder stdout/stderr and exit code; do not claim to have retained its internal logs unless they were separately captured without changing the builder. Existing preview logs remain independently archived.

The builder's report is deliberately narrower than a complete dependency manifest. Supplement it with the direct TeX inputs and figure inputs: sweep `summary.json`, `cases.jsonl`, `results.jsonl`; chain depth-8/depth-9 summaries; depth-step `growth.json`; the named D5 and k14 run records used by `make_paper_figures.py`; k14 `RESULTS.md`; all files matching its two higher-summand record globs; binary `outcomes-2026-11-12.json`; solving-degree summary/data; and the static `lfd-variables.pdf`. Preserve the resolved glob lists as well as file hashes. The canonical builder/checker need no edits to add this supplementary evidence.

## Runtime and exact command

Reuse `publication-refresh/offline-runtime.json`, SHA256 `315d78a1d5fd1e97da907626de6a4f5c3c19c33244191883b822a35eb4bdda2b`. Verify its configuration/map hashes and the existing format/font-map hashes recorded by the successful preview. No global TeX configuration changes or network package fetches are needed.

| Setting | Required value |
|---|---|
| Python executable | `/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python3` |
| Python / plotting versions observed | Python 3.12.16; Matplotlib 3.10.8; NumPy 2.3.5 |
| Compiler | `pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian)` |
| `PATH` | `/usr/bin:/bin` |
| `TEXMFCNF` | `/usr/share/texlive/texmf-dist/web2c` |
| `TEXMF` | `{/tmp/lfd-offline-texfmt,/usr/share/texlive/texmf-dist,/usr/share/texmf}` |
| `TEXMFDBS` | empty string |
| `TEXMFVAR`, `TEXMFCONFIG` | `/tmp/lfd-offline-texfmt` |
| `TEXFORMATS`, `MFBASES` | `/tmp/lfd-offline-texfmt//` |
| `VARTEXFONTS` | `/tmp/lfd-offline-texfmt/fonts` |
| `TEXFONTMAPS` | `/tmp/lfd-offline-texfmt/maps//:` |
| Reproducibility variables | `SOURCE_DATE_EPOCH=1793318400`, `FORCE_SOURCE_DATE=1`, `TZ=UTC` |

Use the explicit Python executable: with the required PATH, bare `python3` resolves to the system interpreter rather than the qualified plotting runtime. From the repository root, a wrapper may load the JSON overrides into a child-process environment and run:

```text
/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python3 scripts/build_ic_curve_paper.py
```

The builder itself forces the three reproducibility variables. With this PATH it selects `pdflatex`, then runs exactly three sequential commands of this form from `paper/`:

```text
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory <fresh temporary directory> curve-lfd-bounds.tex
```

It rejects undefined references/citations, rerun/multiply-defined diagnostics, any LaTeX/package warning, and any overfull hbox/vbox. Underfull-box notices are outside that gate; retain/report them honestly. The accepted preview had 107 pre-existing underfull notices and no new ones. Its historical declaration count was 679, so its PDF hash is **not** the expected canonical hash after adoption.

## Current status fields to replace

All JSON paths below are under `curve_bounds_manuscript`. Preserve the unrelated top-level binary result, its obligations, theorem scopes, N48/N49 source hashes, and all historical entries.

| Location | Update after the relevant event |
|---|---|
| `kernel_components_note` | Replace the claim that the canonical report is still the earlier N11 snapshot with verified N49 hosted run/artifact/source facts and 689 default names. Keep local audit counts 14/7 and the distinction from separate all-module counts. |
| `abstract_claims[-1].label` (the exact E0 family) | Replace `hosted replay pending` after adoption; retain the exact kernel-checked claim/source scope. |
| `abstract_claims_checked` | Record actual final source/status review and eventual PDF/hosted completion, with evidence locators; do not backdate the review. |
| `higher_summand_qualification.status` | Move from local/pending to the actual completed stages; do not claim PDF/visual success at the hosted-only stage. |
| `higher_summand_qualification.hosted_adoption` | Record the verified run/job/artifact, source snapshot, adoption receipt locator/hash, and 689 default audit scope. |
| `higher_summand_qualification.paper_rebuild` | After build, visual review and guard pass, record their exact evidence locators and PDF/report hashes. |
| `independent_review` | May name the completed source/status AI review and successor review receipts. Keep the explicit absence of an outside human review. |

Current prose requiring the same status transition:

- TeX appendix paragraph beginning “The current N48/N49 modules…”: replace only the hosted-pending sentences before building. The `\LEANDECLS` macro must describe the newly adopted source snapshot. Historical Linux/N11 receipts remain historical.
- README opening **Publication status** and the current-registration clause under **Before submission**: use actual hosted/build/visual status; replace the current “existing 66-page PDF” claim only after the new canonical PDF exists.
- N8 document's current qualification paragraph: replace hosted/PDF pending statements. Do not edit the preserved **Historical PR #45 development record**.
- EPRINT opening **Pending publication steps**, current Content row, current working-digest introduction, and the current-facing sentences saying the new N49 theorem awaits adoption: update to the actual successor receipt. Preserve old dated page counts, hashes, audit counts and claims as historical records; append a new current receipt instead of rewriting old events.

No abstract change is needed for these status transitions. Its normalized text remains 2101 characters excluding the trailing newline, SHA256 `ea051cdd2141c242c17c4761b69071f63c0e465aaf749e8b390f4ecb58e6f124`.

## EPRINT and checker details that must be exact

After the build, use `pdfinfo` to obtain the **actual** page count (preview: 70; final count must be measured). Set the first current Content entry to a literal form such as `(70 pages)`, with any commentary outside those parentheses. The unchanged checker searches the first exact regex `\((\d+) pages\)`; the frozen pending wording currently has **no match**, so running that checker now would raise before giving a completed report.

Update the existing digest table's **three rows only**: canonical PDF, final TeX, and abstract. The checker requires that exact set of paths; adding unrelated exact-format hash rows would fail the set check. Put additional source/report/visual hashes in the new evidence receipt. Keep the first `(2101 chars; ...)` abstract-length field synchronized with the actual normalized abstract.

Then run, capturing its JSON stdout, stderr, exit code and script hash:

```text
/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python3 scripts/check_publication_artifacts.py
```

This performs **artifact consistency checks**, not a Lean replay: all canonical report source/output hashes; exact Audit/log/report name and axiom equality; permitted axiom set; the old clean snapshot against its own archived hashes; paper warning gate; sweep identities/counts/histogram; solving-degree macro; abstract; exactly three EPRINT hashes and abstract length; citations; PDF title/page size/count; and first-page author/contact. Require exit 0, `status=passed`, 689 audited declarations, 3005 sweep systems, and no failures. Record the actual check count; do not reuse historical 452/459 totals. Do not alter either script or the adopted report to make a mismatch pass.

## Final PDF inspection and evidence

The canonical PDF will differ from the historical 66-page PDF and from the 679-count preview. Under the PDF skill, render and inspect **all actual pages**, retaining a raster-hash manifest and visual notes. Inspect the full-resolution proposition/proof, current-status paragraph, declaration/evidence tables, first page and mathematical displays; check `pdffonts` for embedded fonts and absence of Type 3 fonts and retain `pdfinfo`/text-extraction evidence. Measure page positions again after status prose changes. The earlier nine-page preview is useful comparison evidence, not a substitute for this final review.

Record: actual command/environment/versions and exit; builder/figure/checker hashes; adopted Lean report and audit-log hashes before/after (must be unchanged); final TeX/abstract/status hashes; generated macro with 689; all generated output hashes; canonical paper-report hash; actual page count; final warning/overflow results; all-page visual receipt; final artifact-guard JSON/exit; and the exact current EPRINT digests. Compare regenerated figure bytes with the saved prior figures and investigate any unexpected change before claiming reproduction. Final source edits after a receipt require a separately bound successor receipt.

## Source bindings for this plan

| Read-only source | SHA256 |
|---|---|
| `scripts/build_ic_curve_paper.py` | `787834c6878558c565224e766b066469ff6090adf4698785252ed0b51399c5a0` |
| `scripts/make_paper_figures.py` | `06c2c487ebc061994960372e612820924d4cae3d19c4cd27302c23fd7cef6cf5` |
| `scripts/check_publication_artifacts.py` | `55b9491602e25fcb3f3c600db0f0ed7fabf70a2a41ab5971667d1fcdbdb8dc3d` |
| Frozen TeX before hosted-status update | `7d7ae4632a4ca575289391d8963db7caabc9caa529fc8f952351ef40d0f58f3e` |
| Frozen EPRINT before hosted-status update | `2aad2e651fba0290a77b70ad5e577de2065545122bba743ec672a75b69bd0340` |

The completed source-only review is in `successor-publication-review/` (review SHA256 `efa1117fdeb2b846786ddb80d85f46d895eb70578cc975424ae5de915df7ca2b`; receipt `c0cd05eb36ed758911a16ac4be2bf173fde68e9e39604f2dd14656190d3e055e`). Preview source/log/PDF custody is frozen in `successor-paper-preview/preview-archive-custody.json`, SHA256 `aa20435e8e3554e4aa022b3535d5e5b8f18681ecb761f2587eefa7815686e1df`.
