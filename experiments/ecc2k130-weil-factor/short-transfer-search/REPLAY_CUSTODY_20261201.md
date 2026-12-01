# LFD-ECC2K130-SHORT-TRANSFER: independent replay custody

Date: 2026-12-01. Standing: transport diagnostic reproduced; scientific replay not executed. Dedicated draft #164, owner ChatGPT replay iteration, branch research/ecc2k130-short-transfer-replay-20261201. Predecessors #133, #134, #136 merged; no compatible open successor located before tracking. Base f1e92db5cac58765cf688dbe9ebbd38111a3e4a7. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; CLAUDE.md delegates to it. Scoped AGENTS in docs, experiments, experiments/ecc2k130-weil-factor and short-transfer-search returned 404. Current ACTIVE, REPORT (8f00d42adeb394b0234e8682bfcae2bb9974dc7a), latest retrieved session log 2026-11-28 (be9ac2050694067e1efa57bf9b6704c9ca39bb8f), workspace instructions and index (418a8fe17f13640d3d12c931894d37ce306b51b5) read. Exact lead search returned no index match. Research-kb README confirms live catalog not in git; live KB and lead-atlas service unavailable, fallback repository search not an exhaustive novelty review.

## Evidence and bounded check

Reconcile the previously unpublished custody audit before further scientific work. Fetch the following original UTF-8 Git blobs at the base commit (paths relative to this directory):

| file | Git blob SHA | coordinate count | large integer fields changed after binary64 |
| --- | --- | ---: | ---: |
| FULL_RESULT.json | 1e7b72156a9ca303241f769dbec7db439073da56 | 260 | 2/2 |
| FULL_RESULT_FLAG1.json | 3c507fecb13b2c107be308208a76ce2749dd5366 | 260 | 2/2 |
| UNIT_RESULT.json | f4aad02cd218fd8eeef3df907d2446cc1f084162 | 260 | 5/5 |
| UNIT_RESULT_FLAG1.json | 37d26e9eef61192fc6ce497bc8efd436d1e625e3 | 260 | 5/5 |

All 1040 coordinate entries were decimal strings. Within each flag pair the arrays were exactly equal (no numerical conversion). Both pairs report degree 1163; this is archive metadata, not independent verification of degree. The 14/14 lossy integer-field observations reproduce the earlier custody finding. The original blobs are unchanged.

Reproduction of the **transport diagnostic only**: read each raw blob as text; for each selected field, capture its original decimal token with regex `"FIELD"\\s*:\\s*(-?\\d+)`, then compare against `BigInt(JSON.parse(raw)[FIELD]).toString()`. Compare the coordinate string arrays with JSON.stringify equality and validate each element is a string matching /^-?\\d+$/. Full fields: minimal_stabilizing_multiplier_for_v_over_D, best_good_target_residue. Unit fields: target_order, alpha_mod_target, zeta_mod_target, unit_target_residue, best_good_target_residue. The coordinate arrays are best_good_numerator_over_263_1_alpha_over_zeta (full) and best_good_coefficients_1_alpha_over_zeta (unit). This is metadata transport inspection, not a Rust scientific replay or a benchmark. No randomized trials or new seed.

Example original full field minimal_stabilizing_multiplier_for_v_over_D = 146505763881528721, binary64 roundtrip = 146505763881528736. Exact integers must remain decimal strings or raw integer lexemes; never route evidence through floating-point JSON. Keep frozen original files unchanged and separately hash any derived transport format. No new claims about mathematical validity.

## Local custody and execution

Executed `sha256sum -c SHA256SUMS` in each of the four mounted prior lead checkpoint directories. Degree-pairing: 4/4 matched. Quadratic-kernel: 4/4 present matched; run-log.txt absent (expected 2a23059f5806bd9ce46632388d63815f1b9364fa71be23b74adf77e5779370d4). Valuation: 4/4 matched. Replay-custody: 3/3 present matched; workspace_index_handoff.json absent (expected af5cbd2958115cc3d591f8254295257e678bb524ad69651b75166590e95e412a). Total 15 present matched, 2 missing from these four manifests; no mismatches. Earlier ideal checkpoint is not mounted at all, so its original manifest is not rechecked. This is local custody only, not evidence of upstream loss.

Prior unpublished checkpoint identities (SHA-256):
- quadratic-kernel: 1dd4e246dd01c206bba9f4416d98337f57924e4e941176de332d6f0b6556be80
- valuation: 152ec2533887c06c49018e868b3a205b25a03af3a880cf8a26d685db5d6e1a24
- degree-pairing: 4fb42d11380c1770dbdaabb90f39a1803a05344d5c22651c8fca2bb118093522
- replay-custody: 446c2f72c76e6fc096f97a2261057ef6227ff4359ee05f668e003da1898d679b
- prior diagnostic JSON: 65098f8393ca0e00ab88e6fdfc02062c51a275290ff8939bd73cc3d3d4c71e61

These local implementation candidates are uncompiled and not independent receipts; the hashes are custody references, not claims that their source is published here. No promotion of prior handwritten arguments. Pinned archived producer coordinate ordering and denominators remain unchanged.

`command -v rustc` and `command -v cargo` returned no path; `git ls-remote https://github.com/isogeny-labs/lfd-summation-systems.git HEAD` failed with "Could not resolve host: github.com". Connected GitHub API succeeded for branch/commit/PR operations, so local checkout failure is not a publication blocker. No experiment admission, compute, scientific test, independent review, or benchmark executed. No additional shared lease imposed for this documentation operation; dedicated branch isolates writes. No paid compute.

## Disposition and exact next iteration

Active, draft, no merge. The archived explicit degree-1163 result remains unchanged, the degree-58 full-lattice existence bound is not a constructed target-preserving witness, and the genus-130 Jacobian/map and complete cost obligations remain open. Original censored reductions remain censored. Do not repeat the metadata check as new science. Next: recover the two missing mounted artifacts or explicitly mark replacements, obtain pinned Rust toolchain and applicable admission, run the existing verifier unit tests and independent replay against raw pinned archives before any further scientific search. Record exact commands, exit codes and independent review. No benchmark gate has been passed.

Workspace index handoff: source lfd-summation-systems#164, this file; standing transport diagnostic only, no scientific result landed and no change to existing indexed scientific standing. Index reviewed; dedicated source PR is the durable checkpoint. Do not infer a new lead-atlas or knowledge contract ID.
