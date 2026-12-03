# N49 preliminary manuscript layout preview

**Result:** the corrected source passes the requested targeted layout preview. This is not the canonical PDF build, a full-document publication review, hosted Lean success or adoption of a hosted artifact. Root retains those steps.

## Exact changes

The appendix evidence-directory token now allows line breaks at its existing hyphens. Table 13 alone uses a 4 pt gap above its caption instead of the default 10 pt. Its type size and row spacing are unchanged. EPRINT changes only the current TeX digest. Reversing these layout edits reconstructs the exact initial semantic-review TeX bytes.

## Preserved attempts

| Attempt | Three-pass result | Final diagnostics | PDF SHA256 |
|---|---|---|---|
| 1 | Three exit-zero passes, 70 pages | 50.9696 pt overfull path; declaration float 5.77953 pt too tall | `14f13791d62167e2387429045fa2c6840d2cfef436cfe3c716370d6f8f809a6b` |
| 2 | Three exit-zero passes, 70 pages | Table repaired; 39.52419 pt path overflow remains | `1013b3df451182bf22cbeb47370b9eaddffb06aa6aa7bf5d012fc7de5096e0c8` |
| 3 | Three exit-zero passes, 70 pages | Zero LaTeX/package warnings, overfull boxes or reference diagnostics | `6720f21b4fd739dda904457d8bc7aebf843f46ae48d04e5ceca99f58cfddc3ad` |

All three source snapshots, PDFs, command logs and rendered pages remain under `/tmp/lfd-n49-paper-preview/attempt-N/`; the source-bound command/input and visual receipts are preserved in this evidence directory. The initial semantic source is also reconstructible from the final source and the preserved exact patch.

The final log retains the same 107 pre-existing underfull-box diagnostics as attempt 1, in the same order with the same messages after ignoring shifted source line numbers. No new underfull diagnostic remains; none were hidden.

## Visual inspection

The abstract (page 1), actual prime-field spread and preserved broader corollary/proof (43–44), Proposition 28 and its proof (45–46), formal-status opening (56), current-status paragraph (57), declaration table (68), and source/evidence table (69) were visually checked. The final renders of pages 1, 43–46, 56 and 69 are byte-identical to their inspected first-attempt renders. Page 57 was directly re-inspected after the final repair. Page 68 is byte-identical to its directly inspected, repaired second-attempt render. No clipping, overlap or new readability defect was found in those pages.

## Build custody

The preview used the pinned offline pdflatex runtime and exact current generated inputs, with three `-no-shell-escape` passes, `SOURCE_DATE_EPOCH=1793318400`, `FORCE_SOURCE_DATE=1`, and `TZ=UTC`. The added `-recorder` option captured every actual file input and its hash. The saved declaration macro remains the historical value 679. The script verifies the compiler/configuration/map hashes and protected canonical files before and after each preview. Canonical PDF, generated figures/data and verification reports are unchanged.

## Final source handoff

| File | SHA256 |
|---|---|
| `paper/curve-lfd-bounds.tex` | `7d7ae4632a4ca575289391d8963db7caabc9caa529fc8f952351ef40d0f58f3e` |
| `paper/proof-status.json` | `6e79c6b55dc66db3abb4641438e3394c6749917615d28e9f20b2903b3e22a214` |
| `paper/README.md` | `d734f0cf90657516aa8b13c630558fecddd43f2ac638405c32d37271e14fef86` |
| `paper/eprint-curve-lfd-bounds/EPRINT.md` | `2aad2e651fba0290a77b70ad5e577de2065545122bba743ec672a75b69bd0340` |
| `paper/eprint-curve-lfd-bounds/eprint-abstract.txt` | `ea051cdd2141c242c17c4761b69071f63c0e465aaf749e8b390f4ecb58e6f124` |
| `docs/proofs/N8-higher-summand-growth.md` | `ec5096997f1c13e128136cf9c06d6f6af9bdc8a1ba9da45a61f492e7f5872908` |

Final preview PDF SHA256: `6720f21b4fd739dda904457d8bc7aebf843f46ae48d04e5ceca99f58cfddc3ad`.
Final targeted visual receipt SHA256: `721ae29cd07be4cdd32670f7a20e4f04256bb7fa0e2973790fbffd1431453e0b`.

The independent text reviewer is responsible for binding the corrected six-file snapshot. No claim here replaces that review or the subsequent canonical PDF/hosted adoption work.
