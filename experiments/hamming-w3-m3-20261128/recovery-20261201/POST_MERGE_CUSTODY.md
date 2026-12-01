# Hamming S4: post-merge archive custody and replay

Date: 2026-12-01. Lead: LFD-HAMMING-S4-SOLVER. This is a custody and metadata-replay receipt, not a scientific measurement, solver result, independent mathematical proof or authorization to merge.

## Source and scope

Read default branch main at 511004a4fcef974e33b5fc8a8b1aba3d5ee89493 using its complete nontruncated Git tree; AGENTS.md blob 16dce767a08cc83c1157f1f9f2465051ba118615, ACTIVE.md blob c5603ac26c4066a78383ee1f7106616bda092468, and CLAUDE.md blob 1f4bf62001e214f4724c2d87df2058e98f4c2685. Scoped docs/AGENTS.md, experiments/AGENTS.md and experiment AGENTS.md returned 404. No Hamming session entry was found in the 2026-11-28 session log; the current dated generic log returned 404, and the tree's 2026-12-01 log is for the separate nongalois lead. Reconcile #151, #153 and #155 (merged scientific preparation), #169 and #172 (merged recovery; #172 head 22440da879b7be8d2be0b95108352e887006b545, merge a3843c5f12a9c26c57ff6d9f63b508af56900a19). Hamming PR search before registration found no open successor. The task is registered on its dedicated branch, PR #180. Root instructions require ACTIVE and draft PR; no separate Conductor requirement is established for this metadata-only publication. Preserve actual admission and timing rules for experiments.

The frozen S4_SOLVER_PROTOCOL.md blob ed706ad5641aa637281e6765cc1dded64920b362 remains unchanged. Workspace atlas blob 2bfb41aec6eb5df12c18e99e5fe2a24afe34bb7e and results index blob 418a8fe17f13640d3d12c931894d37ce306b51b5 were consulted at workspace c75f89da07ca36ca2524ccbbf1a7300c7ee9a12f; no Hamming-specific index line found. Live research-KB and independent worker controls unavailable. No cross-repository write; this receipt is the handoff to the results index, not a promoted result.

## Post-merge exact byte custody

All 20 supplied recovery files (including manifests) have identical Git blob identities locally and in main. Comparison used `git hash-object` on the mounted files and the complete pinned remote tree. Paths below are relative to this recovery-20261201 directory.

| Path | Git blob SHA-1 |
|---|---|
| cold-adapter/CHECKPOINT.md | 0af8b09e7a67ffc33258cef799afef1845e680ac |
| cold-adapter/SHA256SUMS | e173a98c6c7ea43ffe2643d6eb79cf7037393ced |
| cold-adapter/cold_target.py | 2f976004cea7bb402a98ece44333a08bed20f296 |
| cold-adapter/rank_one.py | 0cd2b4dab2090ba26fcff808815b26d4a0e24307 |
| cold-adapter/run-log.txt | 96e0dc15b81ea44b15e4693fc45e05452d59f6b7 |
| cold-adapter/run_cold_direct.py | 808afc7ce3439c089c214b7ac819889c4cf21510 |
| cold-adapter/target-manifest.json | b25d51b111d847a0967d9c24a22ebbae2bfd67b1 |
| cold-adapter/workspace_index_handoff.json | 44b9315eaf22d062314de0207b825cdce96468c8 |
| lift-classification/CHECKPOINT.md | d7dcd3c8f3cdaaab5a09f06333f83133aaed0bc2 |
| lift-classification/SHA256SUMS | bacad3c4233b457f431668ac486c6ac98773bf61 |
| lift-classification/workspace_index_handoff.json | 1801c821ead06b83609824130a85cfed63a9eb1d |
| receipt-gate/CHECKPOINT.md | ff4f89a69f0c85d78e8fbddcfd4818e86fe1fae9 |
| receipt-gate/SHA256SUMS | 3590a15f2819fe18bbdbfb1a523f1d1128014451 |
| receipt-gate/receipt_gate.py | 16f808c7e968f1c3dfc68c613fa26778b81cd6cb |
| receipt-gate/run-log.txt | 755161a990c6c35dddbdc3001b244feb82602cd5 |
| receipt-gate/test_receipt_gate.py | 8203fc884eb5d20dfb9560df4d72edf96a4f6900 |
| receipt-gate/workspace_index_handoff.json | 817c74ea5405184ced9ed4c17448d35792eb75f5 |
| resultant-gap/CHECKPOINT.md | 1972184f8391e978994d85d4db6fe02e836198e5 |
| resultant-gap/SHA256SUMS | 5f067a6d0617b0d0ecfa6249203d90ba8e0967cf |
| resultant-gap/workspace_index_handoff.json | e9341ad7fb18641bfecfebd609355983ad9ad3e8 |

The missing native_input.txt was recovered from its canonical parent experiment path (not the recovery copy). Its Git blob e14aca439758fcdbb16447c75602b70bb4cba7f2 and SHA-256 d271876bb4019a9005de2d49f941dd9d25eb2ba1a1443539078afabd37858a64 exactly match the connector and frozen manifest. The receipt-gate copy dependencies cold_target.py and target-manifest.json are available in the adjacent cold-adapter directory and match their SHA-256 pins. Historical cold-adapter tests test_cold_target.py (bcb1a5b57e0b9b420c890c228e1e8a33da404b7d2df00fe3cda7b57180ddbddc) and test_run_cold_direct.py (fb57547020439c8131f5064f369d2caee048999405befcaf60cb31c2085bd58e) are missing from both mounted archive and live recovery path (404). Two Library/conversation searches did not recover them. Do not invent replacement historical source or claim the historical 10-test suite replayed. All present manifest entries passed SHA-256 check; the original manifests remain immutable.

## Actual metadata replay

Ran only the existing synthetic receipt test suite using the two archived source directories in PYTHONPATH, with PYTHONDONTWRITEBYTECODE=1, and `python3 -m unittest -v test_receipt_gate`. 17/17 passed, including 16 rejection controls (wrong rank/digest/target, missing/failed/censored stage, invalid cap or accounting, bad source pin, bad pair count, duplicate/nonfinite JSON, boolean exit, pooled native receipt). This replay checks synthetic receipt handling only, not numerical rank or solver correctness. No random inputs, scientific computation, timing comparison, or new seed manifest.

## Remaining blocked execution and exact resume

Local runtime Linux x86_64. git and c++ available; rustc, cargo, gh, conductor, Singular and sage were not found on PATH. `git ls-remote https://github.com/isogeny-labs/lfd-summation-systems.git HEAD` failed DNS (could not resolve github.com). Connected GitHub reads/writes are usable for archive tracking; no matched Mac or approved same-host rerun environment available. No new native collection, solver, or rank run; no CI or independent scientific review. Model configuration and effort not exposed by the task read; no delegated worker capability or concurrency cap exposed, one coordinator only. Do not infer science completion or acceleration.

Resume only after a suitable admitted runner is available: recover the two missing historical test files by their original SHA-256 (or separately qualify new controls without replacing the original manifest), build the unchanged native full-output collector at the pinned revision and run the single cold n=17 target index 4 integration control. Historical expected 400 signed rows, signed rank 115, folded rank 7 are acceptance oracles only, not new measurements. Verify actual exact witness parity and the rank receipt. Then execute frozen target-by-target input-construction stop rule and cap solver stages at 60 seconds with all failures and censoring retained. No experimental arm, frozen input, or cost boundary changed. Do not count this archive receipt as solver evidence.

Disposition: scientific gate remains open, blocked on matched execution/toolchain and independent review. Prior archive publication confirmed; no further substantive local scientific progress possible under the frozen protocol with current access.
