# LFD-ECC2K130-JACOBIAN — matched external termination controls
2026-12-05. Instrument qualification only; no target frame computation or new Jacobian verdict. Reused released draft #438, sole eligible open same-lead PR found; tracking commit 50cd91b1dca0b91dc5b1fabd8add85660e08543c before source work. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, main ACTIVE 48e8806ef5ffe67663c639472d6608f2cb6a7531, default main PR base 170ffadac37c4aa2e85b8030ddc46937e8601491. Scoped docs/session-logs AGENTS 404. #165/#168/#173 recovery records read; prior #438 receipt present on branch, not main; no duplicate writer found. Exact-lead KB/atlas repo code search empty, live service not accessed. No novelty inference.

## Frozen control and execution
Source commit 23104fcbebaa7e6fb7e1e7f3f5cb9d4cbb792847, blob cd76627b958902712a3a7b87fc6c599651e8876b; SHA256 e2e52849bc12a0aa0e3dd5d18847c58da3ee440994c14d801fb5ae114fd75790. Existing producer and consumer byte-for-byte unchanged, append-only test module. Locked Cargo.lock blob 89e181e5d6589a3a95dbb77cd5baec8c8967b148. Workflow commit 55f190a81bdc0042110edd113bbb77775af2af2f. Rust 1.85.1, cargo test --release --locked --lib --no-run; execute test binary with --test-threads=1 --nocapture, then --ignored --exact termination_controls::parent --test-threads=1 --nocapture. Each invocation under timeout 120s and ulimit -v 524288. Four sequential child controls inside parent, 10s handshake watchdog, no random seeds or paid compute. No actual target test enabled. Matched fixture H=[[2,1],[1,2]], B from #415, det H=3 and norm det B=7. Acceptance: baseline degrees 525/525/75; actual SIGKILL after first synced column, after injected eight-byte torn phase line, and after synced terminal; each must preserve exact baseline prefix and be nonqualified. Separate monotonic phase boundary log. No performance comparison intended.

Hosted [run 47530959170/job 145707800752](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47530959170/job/145707800752) success, all job steps success. 12 regression tests passed, 5 ignored; parent 1/1 passed, 16 filtered; four actual child cases, three signal 9. Build, regression, termination status all zero.

| Case | Process status | Certified scalar columns | Torn bytes | Terminal | Outcome |
|---|---:|---:|---:|---|---|
| complete | 0 | 2 | 0 | Complete | Qualified |
| first | 137 (SIGKILL) | 1 | 0 | None | CensoredOrInterrupted |
| torn | 137 (SIGKILL) | 1 | 8 | None | CensoredOrInterrupted |
| terminal | 137 (SIGKILL) | 2 | 0 | Complete | Unqualified |

Artifact 15937650086, 7759 bytes, SHA256 d8222b8a8a1cf62c8b06bc7fae7b7756ef2c90449db2b85d21695896f42fdb24 (matched GitHub digest), expires 2027-03-05T14:30:57Z. Independent local Python zipfile/hashlib audit: 33 ZIP entries, testzip None, original baseline byte prefix matches first, torn equals first plus exactly ASCII 'PHASE co', terminal receipt exactly equals baseline. Head matches workflow pin. Source SHA and status files read. No scientific arithmetic performed in Python. Preserve raw receipts below; phase times include file sync, observer overhead and scheduler noise, not isolated performance measurements.

```
BEGIN n=2 core=131072 accumulator=8388608
PHASE gram
PHASE bareiss
PHASE column j=1
COLUMN j=1 prev=1 delta=5 g_a=1 g_b=0 ng=1 h_a=1 h_b=0 nh=1 raw=5 coordinate=5 original=5
PHASE column j=2
COLUMN j=2 prev=5 delta=21 g_a=-1 g_b=0 ng=1 h_a=1 h_b=2 nh=7 raw=105 coordinate=105 original=15
COMPLETE n=2 raw=525 coordinate=525 original=75 norm_det_z=25
```
First ends after first COLUMN newline. Torn adds eight bytes PHASE co with no newline. Terminal has all baseline bytes but fails process status gate. Complete phase ns: 884854 BEGIN, 1561198 GRAM, 2011048 BAREISS, 2549134 COLUMN_1_START, 3073253 COLUMN, 3558190 COLUMN_2_START, 4120661 COLUMN, 4648617 COMPLETE. Other phase logs in artifact; no time extrapolation.

## Limitations and next obligation
Actual signal termination, not simulated process exit; torn suffix is deliberately injected before signal, not evidence of spontaneous disk tearing. Status 137 here is independently confirmed signal 9; it does not identify OOM in general. File sync plus process kill is not power-loss/directory durability. Coarse meter tested on matched fixture only, not integrated into actual target producer. No target minors or degree products, no independent vector/Bezout review, no aggregate CI or realization verdict. Next pin outer target harness to source/input hashes, add separate coarse phase meter to actual target writer without changing receipt schema, preserve process status independently and run sequential direct then PLU under unchanged 120s/512 MiB caps; archive even censored prefix and independent consumer status. No scientific standing promotion, prior scoped obstructions, heuristic caveat and kernel-field retraction unchanged.

Run report: GPT-6.2, exact build, thinking effort, provider session and worker cap not exposed; peak one coordinator, zero delegates. Run hash not recomputed. Local command -v rustc cargo gh git returned git only; git ls-remote failed DNS (128); authenticated connector recovered publication and pinned hosted checks. Initial workflow authoring JS template syntax failed before mutation; corrected interpolation placeholders before publication. No local compilation, no independent reviewer. Keep draft and release bounded writer at checkpoint.
