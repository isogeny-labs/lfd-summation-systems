# Degree-45 CRT replay: independent byte-custody certificate

2026-12-15 UTC; LFD-ECC2K130-JACOBIAN; draft #523. No new scientific execution or standing upgrade.

## Evidence and checks

Downloaded the actual [artifact 16911430887](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49603745659/artifacts/16911430887) via the connected artifact API. Independently read the 2001 bytes with Python pathlib/hashlib/zipfile. SHA256 = `910667a26e2c6a562f4a052504eb5242ed41b19b156b680711a3176ab4bf3688`, equal to current API digest and prior receipt. `ZipFile.testzip()` returned None; all nine entries read successfully.

| Entry | Bytes | CRC32 |
|---|---:|---|
| binary.sha256 | 124 | 2c8dcd42 |
| build.log | 0 | 00000000 |
| build.status | 2 | 7e4acd12 |
| head.txt | 41 | b33d58d8 |
| run.log | 1002 | f83e896a |
| run.status | 2 | 7e4acd12 |
| source-blob.txt | 41 | 9e443d |
| source.sha256 | 532 | 4853a9b6 |
| toolchain.txt | 196 | df2d6c7d |

Archived build and run status both 0; head 039af950d68755abda864a0ca19406ef83ad2170; rustc 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), x86_64-unknown-linux-gnu. Archived selected test 1 passed, 4 filtered, 0.41 s (not a benchmark). Both selectors succeed, 108 panels, 82944 marked, 4320 low, 216 groups, 1078 cubic, 178 joint, 110 zero-joint groups, 0 censors; matches [execution receipt](2026-12-15-jacobian-quartic-crt-execution-receipt.md). Raw binary absent; its recorded digest aa456b671b82e6c11829f38f880c77b78ca703186ddd7e1490900908ba6e12ea cannot be independently verified from this ZIP.

Fetched raw base64 file contents independently at execution head and pre-iteration head 73d30e1d1c31e3d6e6ff6df1f6347242369ffa8b. Decoded base64 to bytes, computed SHA256 in connector-side JS with standard SHA256 compression, verified known abc digest ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad. All eight comparisons match archived source.sha256:

| Source suffix (2026-12-15-jacobian-) | Bytes at each ref | SHA256 |
|---|---:|---|
| quartic-crt-replay.rs | 7118 | 2fbc3d5bb9524d1e30f69091a0e39e72dbc09b8b211b170b624473f3a4b90ef2 |
| fixed-p-cubic-check-v3.rs | 10207 | 00e631bca0d59213a183c081cd8f403bf5a8056254bdf7c00990cd0ab5e86170 |
| mixed-quartic-capacity-check-v2.rs | 8814 | 84e6d685f67a1199328c0abeb56a8252b1001beb28eb7de4737e85f78cf23207 |
| quartic-projective-classifier.rs | 3072 | 5b5df9e759c1ed23589615744157a83294dddc7fd56822dce5ea67a51133159b |

Commands actually executed for ZIP: Python pathlib.Path.read_bytes(), hashlib.sha256(b).hexdigest(), zipfile.ZipFile(p).testzip(), infolist(), read(i). Source checks: GitHub fetch_file encoding=base64 at the two immutable refs, byte decode and SHA256, exact equality against archive. No Rust dispatch, random seeds, benchmark or new model test.

## Disposition and next step

Archive/source custody closed for the degree-45 CRT replay; binary custody remains absent and independent scientific review remains open. Stratified 178/4320 observation is not a global survival rate. Conditional 35.27% ceiling unchanged. Next derive a correlated common-lift counting bound or freeze a separate per-category joint-distribution control with explicit scope, leaving inherited sources and frozen contracts unchanged. No actual target tuple, full Weil match, aggregate CI, or genus-130 Jacobian verdict.

Read-only archive inspection preceded bounded writer claims on #523 and workspace #432; claims made before substantive publication. Current root instructions, default checkpoint, predecessor PRs #165/#168/#173, successor and workspace ownership checked; scoped instructions and atlas path returned 404. KB README retrieved, dedicated KB/atlas and delegation/effort interfaces not exposed. Model GPT-6.2, exact build/effort/session/concurrency cap unknown, peak one coordinator, zero delegates/new hosted jobs. Both PRs remain drafts; no merge requested.
