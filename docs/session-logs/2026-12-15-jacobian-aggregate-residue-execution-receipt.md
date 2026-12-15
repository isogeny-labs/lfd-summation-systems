# Weighted-residue execution archive custody and source binding

Lead LFD-ECC2K130-JACOBIAN, 2026-12-15 UTC. Existing draft #523, workspace #432. Prior research head bc0761e21c63018ab6187899d1bdc2ae8e28d484, base c480975d7b83d30c0636dcdfb4b0f159aafed122; research claim 6ba26d2f8b2a67c0551167ff88aca712157d76be. Workspace prior 2595dc8b2fd434ac5ec6ec2653da4e1be864059c, base 1c1166fd3a1bad5e3e086aca791dfe57375112e3, claim 681a641f03b05d8f70a84cf9cad3edf71958f658. #165/#168/#173 merged; exact open PR search returns #523 only; stale main writer entries #474/#436 checked merged. Existing released task lines marked active on isolated remote branches. Root AGENTS on research main and branch 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs/session logs 404. Workspace main AGENTS f424667ae419767404f759858daeb9c525eabc59, branch a5f308e46747341cedbd1ce42659dd0d22075e57; docs and results scopes 404. Router ff3aab30ed0f96c86dc4cb8281db9231eabcd638 and December 1 recovery note 7a79fe33ca29674af5a3462223e3b2acd8cc269f read. Dedicated KB/atlas interfaces not exposed; exact connected search across knowledge/research-kb/workspace returned recovery and historical workspace records only, not comprehensive novelty evidence.

## Actual archive verification

Run 49455527796, job 152239454432; [artifact 16840157095](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49455527796/artifacts/16840157095). API metadata ties artifact to execution head 0bb79efeafd80b09b39559faf153f45f0ba3c7ea. Downloaded actual ZIP via connected API; local bytes 1725. Python standard-library hashlib.sha256 and zipfile.ZipFile.testzip verified actual digest and all nine entry CRCs (testzip returned None).

Archive SHA256: 3c7f6585a96965c23a933d7bf88fc6101c166ec3a5b0a88b23293b017eeb56e3 (matches service and previous recorded upload digest).

| Entry | Bytes | SHA256 |
|---|---:|---|
| binary.sha256 | 123 | 15dfc0a7285edda20900e77973f3092f56502df1818386ff17b3634ae7bacc10 |
| build.log | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| build.status | 2 | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa |
| head.txt | 41 | ea55fc79b660b3411088250ac124801e456d6fd8322c2ba73b7506634ea62c9c |
| run.log | 377 | 0fdd8d1afa90bdd93d4cd25aebf98b2b5a2b8a9edc705bfa708ca7b99298dc53 |
| source-blob.txt | 41 | ce42e2521ba390aa051c9cbd82e9c2c9a6f775d8859718e849c63862ed4a1a6d |
| run.status | 2 | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa |
| source.sha256 | 131 | d32529a22921a3682646c0b2109a2de09edc73ac1ea9b5b9038e5c775d1c52c0 |
| toolchain.txt | 196 | e569d7e196207e57f20aae13320a6b747b909de88c603c401bdb14ee3eeb121c |

Both status files contain 0. Archive stdout confirms 3 passed, 0 failed; 149296 weighted residue comparisons, 65534 repeated inputs, 84 complete selected degree-22+ cosets, local masses and matched controls. Rust 1.85.1 (4eb161250 2025-03-15), LLVM 19.1.7. No fresh execution: these are archived outputs, not a new measurement. The recorded 0.21s is not a benchmark.

## Raw source binding (new verification)

GitHub execution and current claimed head both return source blob cd80a9064a797cb5f700bf3d3043e3e656c46f34 for docs/session-logs/2026-12-15-jacobian-aggregate-residue-check.rs, and UTF-8 content matches. Separately fetched base64 bytes at execution head and current claimed head, decoded 5935 bytes each and recomputed SHA256 using a JS SHA-256 implementation (matched standard abc test vector). Both digests e49e1488138508a1a48593466d9516c3001322609a23883403ef6d66d1e55824 match archive source.sha256. The archive's reported binary SHA256 is b0ea3315505d9c222ad63b8aee586fb28570d3a7dac1857991d2bda935d4a1dd; raw binary was not archived and cannot be independently rehashed. Source/receipt custody is verified; not independent scientific replication or executable reproducible-build certification.

## Reproduction and limits

Fetch the artifact through GitHub Actions artifact API; use python3 with hashlib.sha256 on ZIP bytes, zipfile.ZipFile.testzip and hashlib.sha256 on each z.read(name). Obtain source bytes with GitHub contents API at execution SHA and current head, base64 decode, and compare sha256 against source.sha256. Previous frozen Rust 1.85.1 protocol and populations unchanged. No seeds changed; no randomized treatment, no target dispatch. Local git ls-remote failed DNS (exit 128); rustc absent on PATH. Connected isolated branches used. The weighted-residue arithmetic controls are bounded, not actual fixed-P global table enumeration or a proof of the aggregate theorem. No target tuple, independent reviewer, aggregate CI, standing change or Jacobian verdict. Next: actual small fixed-P table enumeration and equal/unequal polar controls, then mixed-category envelopes. General realization remains open.

Model GPT-6.2, exact build, effort, session ID and worker cap not exposed; no delegation or effort override interface, peak one coordinator, zero delegates. Run hash rh1-ff81d94ea8f923bf recomputed from frozen unknown fields; abc SHA256 control passed. Keep draft; no merge requested.
