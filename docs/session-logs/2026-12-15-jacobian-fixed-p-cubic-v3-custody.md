# Fixed-P V2 failure and V3 success: independent byte-custody audit

Lead LFD-ECC2K130-JACOBIAN only. Follow-up to the V3 execution receipt (4ecf10d0a203b16434df7a90905a09aaa3b50b54). This iteration verifies the actual archived bytes, not a second scientific execution.

## Archive and source binding

| Version | V2 (negative engineering control) | V3 (corrected selector) |
|---|---|---|
| Run | 49471979935 | 49480596568 |
| Execution head | ebf46cdd1a9abd8250ec8ff2f60e38d5a7e9f2fc | 4f55c35a93ea512a8483753029b3adb8cab7c0f5 |
| Artifact | 16847717962 | 16851327682 |
| Actual ZIP bytes | 1808 | 1863 |
| SHA256 actual ZIP (matches live API) | 4aaafbb83adb7205cb65f2de657c715b565b39f4800e40155a39331c873b85c1 | 55f3c7e1858c11a7f6d9f88908e41d1c5e88df5bb3fbf1e36f107817940d80d6 |
| CRC checks | 9/9 | 9/9 |
| Raw source length | 8375 | 10207 |
| Source blob | 9aa2939c9121cdfcef3e60a40ab0c4323bd1af49 | 5f95c3d0af27691b5701492fb5a14dcf315ca64c |
| Recomputed raw-source SHA256 | 892e1b7951458b11c6f5e1c7a1f6fc59666c37d0b2d7f70a1d2ba396d37ce564 | 00e631bca0d59213a183c081cd8f403bf5a8056254bdf7c00990cd0ab5e86170 |
| Archived run.log SHA256 | 4852f114be4855ad38fc32e7b56f4a15a36594dd596d4351de1df016013b0a5f | 7baa38cdcc053c8de190425124cfb7d358235893602aebf45ee129d2770221a0 |
| Recorded binary SHA256 (not independently recomputed) | e1ff84119cfa28952c5054d1ee4a5e629cc56cc9f4bb71100cc467cd7614c8a3 | f51fb64a0fed9522be3706b7da43f21f36f33b2132e04fb04d0188212c9aec03 |
| Build/run status | 0/101 | 0/0 |

Both actual ZIPs obtained through GitHub artifact download; local Python hashlib.sha256 over raw ZIP bytes, ZipFile.testzip() returned None for each, all 9 members read and hashed. Archive head, source blob, source SHA256 and toolchain (rustc 1.85.1, commit 4eb161250e340c8f48f66e2b929ef4a5bed7c181) inspected against service metadata. Raw source fetched with base64 encoding at both execution heads and the pre-iteration PR head 9e56fb76c523fa9e5db138bce4d4168eccf108b9, decoded without text normalization, SHA256 computed with separate JS implementation (standard abc digest control passed). All four source comparisons match the archived digest. Actual executable bytes are absent in both archives: binary digest is an archived claim only.

V2 run.log retains Option::unwrap(None) at line 142, 0 passed/1 failed, 0.04s; no determinant enumeration. V3 run.log confirms 1/1 passed, 1022 selector comparisons, four high-degree control pairs; P=0x80219: 4718592 marked, 52992 low, 13504 joint; P=0x8003f: 4718592 marked, 66304 low, 16864 joint. Total 9437184 marked, 119296 low, 30368 joint. Coverage equal 3456, unequal 6080, deficient 1344, zero_v 4032, repeated_v 5632, groups 10880. 5.44s not benchmark. These are archived deterministic degree-19 analogue results, not new counts, target-degree inference or independent scientific replication.

## Disposition

V2/V3 archive and source custody closed. V1 raw ZIP not revisited; prior V1/V2 failures retained. No change to standing, frozen controls, target tuple, general realization or review gates. Next: derive tighter mixed-category cubic-quartic aggregate joint bound with exact common-lift dependence, followed by matched local controls, rather than multiply independent survival estimates. Independent scientific review, full Weil match, general Jacobian realization and aggregate CI remain open. No new Rust dispatch. Local git ls-remote failed DNS (128); rustc not on PATH. Root AGENTS.md fetched, docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404; #165/#168/#173 merged, #523 active draft, stale default-branch checkpoints reconciled against live PR. GitHub exact-lead search returned historical recovery records; no dedicated KB/atlas evidence established. One coordinator, no delegates; exact effort/concurrency controls not exposed.
