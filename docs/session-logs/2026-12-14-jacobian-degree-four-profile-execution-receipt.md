# Degree-four profile: source-bound execution and ZIP custody

2026-12-14 UTC; LFD-ECC2K130-JACOBIAN only. Successor #523, predecessor head ddee6737741fd1038e73582eabde2e2de009847d, main c480975d7b83d30c0636dcdfb4b0f159aafed122. AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs and session-log AGENTS absent (404). #165/#168/#173 and stale active lines #474/#436/#461 verified merged. Current dedicated drafts #523 and workspace #432 claimed via ACTIVE at ce274e33529f01d709f4255a7396b5f046fc5f7a and 230caa9654574456939420c031e222bab8dfc29f. No other live same-iteration writer found. KB exact search returned workspace recovery/history records, not a new same-lead certificate; dedicated KB/atlas interface unavailable.

## Observed execution, not a new run

[Run 49410439907](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49410439907), job 152083917528, all steps success. Checked checkout head dd26044f81dce188feba04b3ade621aef0a70b03, [frozen checker](2026-12-14-jacobian-degree-four-profile-check.rs), blob 082ef038ba40f5e9f97f73bac64c63d1b402d1ab identical at execution and current claim heads, including returned UTF-8 content. Rust 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), x86_64-unknown-linux-gnu, LLVM 19.1.7. Logs show timeout 120s rustc +1.85.1 --edition=2021 --test on the frozen source, then 512 MiB virtual-memory limit, timeout 120s and --test-threads=1 --nocapture. Build and run statuses 0. One non_snake_case warning for function L retained. Source sha256sum -c passed in runner.

Both tests passed, no ignored/failed. Counters: root_checks=720, slice_checks=41850, column_checks=183600, crt_checks=1536, common_lift_comparisons=153600; sum 381306 counter events (not a count of individual assertions). 3886 accepted and 3794 rejected synthetic boxes (7680 total); not a sample of globally realizable fixed-determinant columns and not a probability estimate. Tests took 7.22s in hosted log, no benchmark claim. No randomized inputs, no frozen contract changes.

## Downloaded artifact verification

[Artifact 16817303066](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49410439907/artifacts/16817303066), actual 1944 bytes, SHA256 9728e2c3a64f4e9eb75b22643801e4ec6f7f3bfeac93b90102d082c7e33dd1e8 matches both upload log and API. Python stdlib pathlib.read_bytes/hashlib.sha256/zipfile.ZipFile.testzip (returned None), read each entry and recompute SHA256. Nine entries, all CRCs pass.

| Entry | SHA256 |
|---|---|
| binary.sha256 | bc2af74392be1f72c13ed94cf7e58a3b387e9b091395c50fb4da207500d00135 |
| build.log | 145008694e68277d55c9412a9c46ae6d8aa9cd037e198bb1d9c350e051a800b3 |
| build.status | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa |
| head.txt | c95f173cc396f187add31b4bc09239fdd924d409949b772dcfa475dc46235779 |
| run.log | 6ea80fc12545474231f5f7c6f285d0d77ffd864f1e212d118e41210e41244548 |
| run.status | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa |
| source-blob.txt | f3125f5ea55f7b86105590ed7dfcd4ce8e39c1da644ba341d2b2a64a0e5a338b |
| source.sha256 | 139f22699e50757ab5d989e0a75ed24f04dae4c3a33ffe73d1c4da3ddbe1b224 |
| toolchain.txt | e569d7e196207e57f20aae13320a6b747b909de88c603c401bdb14ee3eeb121c |

Archived statuses, head, blob, counters and toolchain match logs/source. Archived source SHA256 a83f3509e7cc6e2dac36f61fcc0fd0a9785e4eed4309bee71afc71bb2c6d3ce3, binary SHA256 61015f839c9b72da95bb85135beb45cabdf068120befe11b3456a9b7205f3ddd are runner claims; raw source/binary hashes not independently recomputed here. ZIP entry digests above are independently computed. No fresh scientific execution; local git ls-remote failed DNS exit 128, no rustc/gh on PATH; connected branch writes used.

## Disposition and next

Close quartic local replay and archive custody only. Local distributions, affine-slice identities and synthetic common-lift logic qualified by deterministic checks, not the global fixed-P distribution. No independent scientific reviewer, actual target tuple, aggregate CI or standing upgrade. Next derive aggregate fixed-determinant count with conditioned first-column distribution, avoiding independence assumptions; or full integer Weil-polynomial matching if an actual tuple is available. General genus-130 realization remains open.

Model GPT-6.2; exact served build, reasoning level, provider session ID and worker cap not exposed; no override/delegation interface. Peak one coordinator, zero delegated agents or new hosted jobs. Run hash not recomputed. Chose missing execution/custody verification over another experiment.
