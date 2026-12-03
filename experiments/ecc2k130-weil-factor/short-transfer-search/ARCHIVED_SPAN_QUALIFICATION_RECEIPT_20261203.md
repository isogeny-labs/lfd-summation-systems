# Archived-span source-bound qualification receipt

Lead LFD-ECC2K130-SHORT-TRANSFER only. 2026-12-03 UTC. PR #367. Supersedes the cancelled-at-step-5 status in ARCHIVED_SPAN_CI_CUSTODY_20261203.md, preserving that earlier censoring.

## Executed evidence (hosted retry inspected, not newly launched in this iteration)

GitHub Actions run [47067320972](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47067320972), replacement [job 144185498108](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47067320972/job/144185498108), Python self-tests: completed success; step 13 short-transfer verifier qualification completed success. The overall workflow is NOT green: Jacobian orbit/jet and Lean jobs cancelled, aggregate check failed. This receipt asserts the narrow verifier qualification only.

Raw log checkout at 10:32:00.9452051Z: HEAD is now at c2a7f5f Merge 7729a605b38b25f4697441245e71e5253705bc44 into dc4f2feaa050c0180cddd3b52269fb8466cf6ac8. Source tests/model_input.rs blob a3565080dcfd95d3110cd63ea8c806e17c9bd1ea at both the source commit and the pre-receipt draft head c307cb4bf4aaae016d401c940e38eb2ecc3c433b. qualify.sh blob fbccc9d9c41c5a7ddbb4f8102f1a5c96b1dc876e. Existing commands: bash qualify.sh, which sets RUSTUP_TOOLCHAIN=1.90.0, checks seven frozen Git blob pins, prints SHA256, runs timeout 120s cargo test --locked -- --list and timeout 120s cargo test --locked. The successful step and subsequent step at 10:33:48.7752797Z establish successful completion of the set -euo pipefail script; no numeric exit code separately printed. No ignored scientific test executed.

At 10:33:44.8755220Z: rustc 1.90.0 (1159e78c4 2025-09-14), x86_64-unknown-linux-gnu, LLVM 20.1.8; cargo 1.90.0 (840b83a10 2025-07-30). Compiled the source; one dead_code warning for eval_target in lib.rs, no compile error. At 10:33:47.6470623Z: 8 passed, 0 failed, 0 ignored. At 10:33:48.7491629Z: 10 passed, 0 failed, 1 ignored. At 10:33:48.2034118Z: restricted_span_synthetic_controls ... ok. At 10:33:48.1084954Z: frozen_archived_span_minimum ... ignored, explicit scientific execution admission and pinned qualification required. Existing archived degree/action replay and bounded rejection tests passed. Doc tests: 0. Thus 18 executed tests passed, 1 ignored by design, not 19 passed. No timing benchmark; displayed test durations are CI outputs only.

SHA256 from raw qualification logs (10:33:44.9004939Z through 10:33:44.9041044Z):

```
25c3ea3eaf08666215b431beafa5132f08c5bd1cdee1455953784b865cc2783a  ../UNIT_RESULT.json
11c8507a137781beb8f683d1aea172f0c3ec6b1b0e964c12e42cf375bc5a4263  ../UNIT_RESULT_FLAG1.json
e16e3a8c3f1e61b080ff4f0ec81356531ae4e0d1da704416210154a14ba5f14e  ../FULL_RESULT.json
8c54653142e540dcc1c5d4fac7a1adb98c4403050562bad86beb510591501554  ../FULL_RESULT_FLAG1.json
6bb26dbd3b4ebda97ca70586e0c8cdf107153312e8620fecaa4f4583ed311780  ../CONTROLS.json
6b91b86d53c2d197027cbd35a88a2c9911b2d44917707680298e83dcbc47b483  ../../explicit_ppav.json
55b88e2aced066d69ba9408cb101051dbb903ed490a791449baa2fcff7a00fa2  ../../P_A.json
cbd3833cf138db2575074ae132f1fa0289021a0ac12a9cb739f1c2a809246e23  tests/model_input.rs
93db7c488f085ae2f1737b8d415740756fe35ae759666d66aea591d6b1248652  Cargo.toml
fa8d943b5c8ed6c48400aff466c5390f6a94146f34f5dad8c06f86eeb68cb9ca  Cargo.lock
502d102ffb45e9004c762146dd82f2b5d4b8b45cd2d632b7272ff5c157a378a6  src/lib.rs
a2743091b31e2c518e7184eb9a6b6d2ebb7c4c685f0a80cdf12e64e282b17a77  src/degree_pairing.rs
f10472c29af17d484f8b94e006a12a75ca765b25afeecd9eadb35788117fb2cb  src/valuation.rs
```

## Disposition and next action

The restricted code compiles and synthetic controls pass. This neither gives a numerical minimum for the archived span nor resolves the full-lattice degree-58 gate. No new witness, exclusion, genus-130 Jacobian realization, evaluatable map or whole-method improvement. Next obtain applicable execution admission and pinned Rust environment for the already documented ignored deterministic test, retaining output/exit status/limits or censoring. No seed needed for deterministic treatment; no change to frozen inputs, code, or resource caps. Do not run repeated unchanged qualification as a substitute for science.

## Run report

GPT-6.2; exact reasoning effort and concurrency cap not exposed; peak one coordinator; no independent reviewer or delegation; run hash unavailable. Main lookup dc4f2feaa050c0180cddd3b52269fb8466cf6ac8; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, scoped docs/experiments/parent/lead/verifier/tests AGENTS 404. Main ACTIVE 8971a039ed318919e0cd40e9ac4d23196c967664, prior branch ACTIVE bd983bd0a39fc5e0e80b66b8ffea3afb91f9074b writer released; receipt tracking commit dae30f1f54f86c0c7b03e867b0a3223503101429. PRs #133/#134/#136/#164/#170/#174/#358 merged; #367 only matching open draft. Report blob 8f00d42adeb394b0234e8682bfcae2bb9974dc7a; session 2026-11-28 be9ac2050694067e1efa57bf9b6704c9ca39bb8f; prior cancellation record b35365a322ab4c65da4e2ce5107cfdb58e558955; implementation d34b28a351743e4132fb03132d776dd7fd9c95e1. Workspace AGENTS 46e1c6820c4d135bf115bc33e9d61790fd86fe14 and results index 0a957951a5bed1196592da53002472d6199f7d63 inspected; no exact lead entry, no new landed scientific result to promote. KB README d49407ff63d4738f83831757ce5f9ffc255be1a6 and knowledge ACTIVE 598bac7f7ee43f7a4ea88d7ad7ff8a97d03cd017 inspected; live KB/atlas retrieval unavailable, standalone atlas repository lookup 404. Local command -v rustc cargo gh git found git only; git ls-remote returned Could not resolve host: github.com. Connected GitHub isolated branch used. No new scientific execution or paid resource allocation in this iteration; historical retry logs independently inspected by coordinator, not independent scientific review. Keep draft and release writer.
