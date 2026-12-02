# LFD-ECC2K130-JACOBIAN — exact origin-jet execution receipt
2026-12-02 UTC. Frozen dimension-two control, not a genus-130 Jacobian verdict.

## Executed result
Source PR #282, commit 4eb2a2a56d42936aad3bf973e923f27473cadfa5; CI [run 46893898943 job 143505246209](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46893898943/job/143505246209), Python self-tests step 17 success. Pinned rustc 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), x86_64-unknown-linux-gnu, LLVM 19.1.7. Command: `rustc +1.85.1 --edition=2021 -C opt-level=2 -C overflow-checks=yes -D warnings "$src" -o "$RUNNER_TEMP/jacobian-origin-jet"`; `timeout 120s "$RUNNER_TEMP/jacobian-origin-jet"`; exit 0, exact PASS line. All 62 degree-two jets compared against symbolic formulas (372 scalar coefficients), 16/12/3/0 multiplicities per orientation, tangent slopes [3,5,6] all rejected for M and [4,2,7] all accepted for inverse, 62/62 pole-dropping negative controls rejected. Formal series through degree eight reconstructed. No random seeds, no timing claim. The proof depends on the archived geometric identification; this is not an independent reviewer signoff. The Python job later cancelled at step 22, Lean job cancelled, aggregate check failed; do not mark CI passing. No new execution requested.

## Custody and receipt validation
Recomputed SHA-256 in receipt-validation script (abc known-vector self-check), exact runner matches on all three immutable files and complete stdout. Parsed 62 distinct printed jet rows, multiplicity counts matched. Source blobs and hashes:
- docs/session-logs/2026-12-02-jacobian-origin-jet-replay.rs: blob ac6a62e75dbbfc6c1124fcc563cb607f548d6b45, SHA256 01eb8a0733547c6e5ecef9793d9e2f37830dbb549929f1601cfe282fa13f0b20
- docs/session-logs/2026-12-02-jacobian-f8-execution-receipt.md: blob 9cced54a84e533205039e9e6152ec07978c7196d, SHA256 e04569a54dddd61bf18ea81f3d4365e27660319590d04a2ea84193e6b60052c6
- docs/session-logs/2026-12-02-jacobian-origin-jet-audit.md: blob b83693cd3b178942268569dcd63e7fa22af863c9, SHA256 7110359d615bf82f2a5957ae9898fa6a3626454837119182557f20c8ffecf9cd
Complete stdout SHA256 3ab3ae82805e76183e299fefa0554b3534c197b9184164baee14fbae5ce0cfcc. Extracted timestamp-stripped lines from A= through first PASS inclusive, trailing LF. Runner reports origin_jet_exit=0 and subsequent grep echoes PASS. Full exact output follows.

```text
A=101000011 A_inverse=110111111 axis_x=[4, 323, 498] axis_y=[0, 0, 0, 256, 64, 304, 340, 191, 0, 0, 384, 32, 408, 170, 0]
orientation=0 id=1 jet=[0, 0, 0, 5, 0, 6] order=2
orientation=0 id=1 slope=3 invariant=false
orientation=0 id=2 jet=[0, 0, 0, 6, 0, 3] order=2
orientation=0 id=2 slope=5 invariant=false
orientation=0 id=3 jet=[0, 0, 0, 3, 0, 5] order=2
orientation=0 id=3 slope=6 invariant=false
orientation=0 id=4 jet=[1, 4, 7, 4, 1, 6] order=0
orientation=0 id=5 jet=[1, 4, 7, 1, 1, 0] order=0
orientation=0 id=6 jet=[1, 4, 7, 2, 1, 5] order=0
orientation=0 id=7 jet=[1, 4, 7, 7, 1, 3] order=0
orientation=0 id=8 jet=[1, 1, 1, 4, 1, 6] order=0
orientation=0 id=9 jet=[1, 1, 1, 1, 1, 0] order=0
orientation=0 id=10 jet=[1, 1, 1, 2, 1, 5] order=0
orientation=0 id=11 jet=[1, 1, 1, 7, 1, 3] order=0
orientation=0 id=12 jet=[0, 5, 6, 0, 0, 0] order=1
orientation=0 id=13 jet=[0, 5, 6, 5, 0, 6] order=1
orientation=0 id=14 jet=[0, 5, 6, 6, 0, 3] order=1
orientation=0 id=15 jet=[0, 5, 6, 3, 0, 5] order=1
orientation=0 id=16 jet=[1, 7, 2, 4, 1, 6] order=0
orientation=0 id=17 jet=[1, 7, 2, 1, 1, 0] order=0
orientation=0 id=18 jet=[1, 7, 2, 2, 1, 5] order=0
orientation=0 id=19 jet=[1, 7, 2, 7, 1, 3] order=0
orientation=0 id=20 jet=[0, 3, 5, 0, 0, 0] order=1
orientation=0 id=21 jet=[0, 3, 5, 5, 0, 6] order=1
orientation=0 id=22 jet=[0, 3, 5, 6, 0, 3] order=1
orientation=0 id=23 jet=[0, 3, 5, 3, 0, 5] order=1
orientation=0 id=24 jet=[0, 6, 3, 0, 0, 0] order=1
orientation=0 id=25 jet=[0, 6, 3, 5, 0, 6] order=1
orientation=0 id=26 jet=[0, 6, 3, 6, 0, 3] order=1
orientation=0 id=27 jet=[0, 6, 3, 3, 0, 5] order=1
orientation=0 id=28 jet=[1, 2, 4, 4, 1, 6] order=0
orientation=0 id=29 jet=[1, 2, 4, 1, 1, 0] order=0
orientation=0 id=30 jet=[1, 2, 4, 2, 1, 5] order=0
orientation=0 id=31 jet=[1, 2, 4, 7, 1, 3] order=0
orientation=1 id=1 jet=[0, 0, 0, 6, 0, 5] order=2
orientation=1 id=1 slope=4 invariant=true
orientation=1 id=2 jet=[0, 0, 0, 5, 0, 3] order=2
orientation=1 id=2 slope=2 invariant=true
orientation=1 id=3 jet=[0, 0, 0, 3, 0, 6] order=2
orientation=1 id=3 slope=7 invariant=true
orientation=1 id=4 jet=[1, 7, 4, 7, 1, 5] order=0
orientation=1 id=5 jet=[1, 7, 4, 1, 1, 0] order=0
orientation=1 id=6 jet=[1, 7, 4, 2, 1, 6] order=0
orientation=1 id=7 jet=[1, 7, 4, 4, 1, 3] order=0
orientation=1 id=8 jet=[1, 1, 1, 7, 1, 5] order=0
orientation=1 id=9 jet=[1, 1, 1, 1, 1, 0] order=0
orientation=1 id=10 jet=[1, 1, 1, 2, 1, 6] order=0
orientation=1 id=11 jet=[1, 1, 1, 4, 1, 3] order=0
orientation=1 id=12 jet=[0, 6, 5, 0, 0, 0] order=1
orientation=1 id=13 jet=[0, 6, 5, 6, 0, 5] order=1
orientation=1 id=14 jet=[0, 6, 5, 5, 0, 3] order=1
orientation=1 id=15 jet=[0, 6, 5, 3, 0, 6] order=1
orientation=1 id=16 jet=[1, 4, 2, 7, 1, 5] order=0
orientation=1 id=17 jet=[1, 4, 2, 1, 1, 0] order=0
orientation=1 id=18 jet=[1, 4, 2, 2, 1, 6] order=0
orientation=1 id=19 jet=[1, 4, 2, 4, 1, 3] order=0
orientation=1 id=20 jet=[0, 3, 6, 0, 0, 0] order=1
orientation=1 id=21 jet=[0, 3, 6, 6, 0, 5] order=1
orientation=1 id=22 jet=[0, 3, 6, 5, 0, 3] order=1
orientation=1 id=23 jet=[0, 3, 6, 3, 0, 6] order=1
orientation=1 id=24 jet=[0, 5, 3, 0, 0, 0] order=1
orientation=1 id=25 jet=[0, 5, 3, 6, 0, 5] order=1
orientation=1 id=26 jet=[0, 5, 3, 5, 0, 3] order=1
orientation=1 id=27 jet=[0, 5, 3, 3, 0, 6] order=1
orientation=1 id=28 jet=[1, 2, 7, 7, 1, 5] order=0
orientation=1 id=29 jet=[1, 2, 7, 1, 1, 0] order=0
orientation=1 id=30 jet=[1, 2, 7, 2, 1, 6] order=0
orientation=1 id=31 jet=[1, 2, 7, 4, 1, 3] order=0
counts=[[16, 12, 3, 0], [16, 12, 3, 0]] slopes=[[3, 5, 6], [4, 2, 7]] tangent_pass=[0, 3] pole_drop_rejected=62
PASS: frozen origin-jet replay (not a genus-130 Jacobian verdict)
```

## Run report and ownership
Main preflight cb5db57c61e1249ee49dd42f33b6ba0802fba4b5; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs and session-logs scoped AGENTS returned 404. #165/#168/#173/#275/#280/#282 merged; #282 body explicitly releases writer. No open exact-lead PR at initial search. #287 tracking-only externally frozen; publication PR #289. Knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b; research-kb sources c35589d6b4295774af0b2ff3b7eae32c135da9c1; direct KB/atlas tools unavailable. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0, index #265 preflight 48ba4bfac82caacde4585b0631f6e8553d0c77a6, record RES-ecc2k130-jacobian-twist-frame-replay-20261202 retains measured-unverified classification. Model GPT-6.2; exact build/effort/cap unknown, peak one coordinator, zero delegates, no delegation controls; provider session ID unavailable; prior run hash rh1-ff81d94ea8f923bf (same unknown fields, not unique session identifier). Connected isolated branch, no foreign lease. No independent review, no local Rust run or paid compute. No merge requested.

## Open threads
Active; bounded writer released after publication. Next: independent geometric review of common-cover line-bundle identification and jet covariance; before any global singularity conclusion, certify higher-order jets at the three double tangent candidates and non-origin points with explicit local parameters and matched negative controls. General genus-130 question remains open. Workspace #265 pointer handoff pending remote update; no evidence standing upgrade.
