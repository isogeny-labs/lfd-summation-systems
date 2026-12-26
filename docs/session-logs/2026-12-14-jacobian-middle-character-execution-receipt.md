# Middle-scroll character controls: independent archive custody

Lead LFD-ECC2K130-JACOBIAN. 2026-12-14 UTC. Evidence verification only; no target Jacobian verdict or independent scientific reviewer.

## Frozen custody

Research #523 was verified open draft at 3e5807607f33a8476c8a995c9e098e0f9b7f26a9, main c480975d7b83d30c0636dcdfb4b0f159aafed122; #165/#168/#173 merged. Exact-lead open PR search returned only #523. ACTIVE stale same-lead writers #474/#436/#461 are merged; current writer was released. Research claim d15d40faf3f3ad4c3f39aba46a8f53df11875892 and workspace #432 claim 025dd1a9f9d5bd466e6d48a9a4a2881847d93366. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read; scoped docs and session-logs AGENTS 404. Main canonical 969c27251551f75bcf1c494cf0d72c4b5fc42a01, branch canonical 6ee6b0addd9fb5e086243fb0274c02c50e617ba4. KB/knowledge live READMEs and scoped search read; dedicated KB and lead-atlas tool unavailable; atlas path 404. No novelty claim. No clone; isolated existing branches via authenticated GitHub.

## Executed independent ZIP custody

Downloaded artifact [16708069907](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49192364633/artifacts/16708069907) using GitHub artifact API, then read actual ZIP bytes locally using Python pathlib, hashlib.sha256 and zipfile.ZipFile.testzip/read. Size 1670, SHA256 e8b1795600cae52b843a517ee53371c9c71f1610eeb74c0668113c2e5f0e2483 matches job upload and current API. testzip returned None, nine entries readable and CRC-valid. Existing run 49192364633, job 151330305532. Archived head bc16ead2a078fb2b6bb207262b1a9dedccd1b0f7 and source blob 92f69d006af25fc5f0de5a5ec0ba75ffa0e69a13 agree with job log and two independent GitHub file reads at execution commit and current branch. Archived source SHA256 5b7cced88c0ffcacbdae31bb45bd0c8db752fed753535aa66f3461c7935611a6 (recorded, not separately recomputed from source bytes). Binary hash recorded 4c72c0997fafe5101f010053f060a3a76967d57ba7b5eb2474df3beff56fd637; binary not archived, not independently checked.

| Entry | Bytes | SHA256 |
|---|---:|---|
| binary.sha256 | 122 | 6cc343baada49f1246eec5ce0eb13cacd74ee1cd67a462678bfdface4abc8e94 |
| build.log | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| build.status | 2 | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa |
| head.txt | 41 | 3aaa6387dd153844ff342ace506c1981c9c9654f07e93318914d20ba9c14ea41 |
| run.log | 270 | e2e788378bcff2cd116b567332eb1dea32cefa9f8e25d3924140568ae3495b21 |
| run.status | 2 | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa |
| source-blob.txt | 41 | df73dd190a1e1869bc6f80b542085d33e7eb51d767a94c7a4462c3a2d9f29df0 |
| source.sha256 | 130 | 98450b98e164820e9e6873529933288fb920c04f0b9546fc2cd5eaab9c351801 |
| toolchain.txt | 196 | e569d7e196207e57f20aae13320a6b747b909de88c603c401bdb14ee3eeb121c |

Both status files contain 0. Rust 1.85.1 (4eb161250 2025-03-15), x86_64-unknown-linux-gnu, LLVM 19.1.7. Exact run.log:

```
running 3 tests
test full_degree_middle_direct_vs_character ... ok
test prime_power_cancellation_and_crt ... ok
test primitive_character_and_matched_residue_controls ... ok

test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.10s
```

## Scope check

Read frozen checker: full-degree V=8..15, three degree-11 irreducible determinant residue classes, B=0..63, E=0..255, D from exact division and degree <=9. It compares the conditional character formula and counts, with direct root-free cubic test and matrix infinity jet criterion, not an independent derivation of that earlier geometry criterion. For each nonunit V at a low place it expects zero passing. Prime-power cancellation is tested only at p=t^3+t+1, a=4, P=t; CRT only at p^2 q and P=1,2,3. Successful test stdout captured: exact counts are passed assertions, not separately archived observations. No extrapolation of a finite test to all degrees, no claim of independent scientific review. 0.10s not a benchmark. No new Rust run, no randomization, no target tuple, no aggregate CI acceptance, no frozen edits. Compiler/cargo absent on local PATH.

## Open threads

Close ZIP custody only. Next derive the middle (65,67) delta=0,v=0 conditional count; retain the full degree V character correction, do not multiply correlated gates. Then balanced (66,66), independent review and actual target geometry. General genus-130 Jacobian realization open; standing unchanged. GPT-6.2; exact build, effort, provider session ID and concurrency cap not exposed; no delegation or override interface, peak one coordinator, no new hosted job. Keep draft; no merge requested.
