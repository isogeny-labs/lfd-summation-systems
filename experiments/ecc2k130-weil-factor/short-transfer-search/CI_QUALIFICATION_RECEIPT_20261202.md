# LFD-ECC2K130-SHORT-TRANSFER — pinned CI execution receipt

Date 2026-12-01 local / 2026-12-02 UTC. PR #210; branch research/ecc2k130-short-transfer-ci-receipt-recovery-20261202. Standing: eight verifier control tests compiled and passed, no archived scientific replay.

Startup main 909407e499994e5bcec8fb308c8104678ab2a2c6; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, ACTIVE 8685785529e84a55bdd355c844fa23068c5ed79c, REPORT 8f00d42adeb394b0234e8682bfcae2bb9974dc7a, session log 2026-11-28 be9ac2050694067e1efa57bf9b6704c9ca39bb8f read. Scoped AGENTS in docs, experiments, lead, verifier and src returned 404. #133/#134/#136/#164/#170/#174/#188/#189/#193/#200 merged; no open same-lead successor found at startup. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0 reviewed; live research-KB/lead-atlas not exposed, fallback organization search found existing custody/module/dependency receipts. No novelty claim.

Recovery: #208 tracking commit 8482fd4663122f15f54fbf398740898e1c21a226 opened draft but before evidence write was externally marked ready and head changed to bddff56699b7d17d15584912b0b94299daf8e580. Changed files only docs/ACTIVE.md. Stopped writes there. This focused successor from 461807a0fe3a2add7ab93f41afa7a94ba7abbf58 follows tracking-first commit da73f604c52ee3a95ce1595084ce1516235b1f84. No additional lease for evidence-only operation; dedicated branch, no merge requested.

## Execution

Run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46787697033 returned by commit-run query for #200 head cbc06521254d297b1f3e2e6078ec5da1e33e57e1. Three jobs successful. Python self-tests job 143142014725 step 11 "ECC2K-130 short-transfer verifier qualification (not SVP replay)" succeeded. Read decoded job logs and isolated this step from earlier unrelated 11 tests. Script set -euo pipefail, Rust 1.90.0, Cargo 1.90.0, timeout 120s cargo test --locked -- --list followed by timeout 120s cargo test --locked. Both succeeded, lock accepted, four pinned dependencies downloaded and compiled. Eight expected names listed and eight passed; no failed, ignored, filtered or measured tests; zero doc tests. Retain dead_code warning for eval_target. No timeout.

Six files at #200 head and startup main fetched and byte-compared, 6/6 identical. Git blob pins: Cargo.toml 486984e2a2cf9f9c73c916128c33427cace787a8; Cargo.lock 9c3f3ae978c4609cf92573a4aa775a2d01ac9ec3; src/lib.rs bc04074ccf27498211f49b4bd084559153e0cbde; src/degree_pairing.rs 6e37bc3e4e26a9cbf7ace7635f3ba4c1be3be8fd; src/valuation.rs dfce95ed9d5ddbb59d33527c7fb981cd13cd6760; qualify.sh f3c8442617a3579eb7ade8fea7d5e4419c9d8507.

## Run report

Observed historical CI, not new scientific computation. No random seed, new lattice search, benchmark, paid compute, independent review or archive replay. Existing censored reductions retained. Degree 1163 remains archived best, degree 58 existence bound only, not a constructed target-preserving witness. Genus-130 Jacobian realization, evaluatable map and complete cost remain separate open gates. Next: independent archived certificate replay with original polarization and exact input custody, subject to applicable review/admission. Workspace handoff: control-suite qualification only, no new settled scientific result to promote. Runtime GPT-6.2; effort and concurrency caps not exposed; peak one coordinator. Keep task unchecked.

## Filtered CI log evidence

Retrieved directly from job logs; ANSI removed, selected relevant lines only. SHA-256 values below are runner output, not independently recomputed. CI durations not benchmarks.

```text
2026-12-02T01:32:46.2224177Z rustc 1.90.0 (1159e78c4 2025-09-14)
2026-12-02T01:32:46.2225461Z commit-hash: 1159e78c4747b02ef996e55082b704c09b970588
2026-12-02T01:32:46.2226242Z host: x86_64-unknown-linux-gnu
2026-12-02T01:32:46.2226529Z release: 1.90.0
2026-12-02T01:32:46.2226768Z LLVM version: 20.1.8
2026-12-02T01:32:46.2320564Z cargo 1.90.0 (840b83a10 2025-07-30)
2026-12-02T01:32:46.2346024Z 93db7c488f085ae2f1737b8d415740756fe35ae759666d66aea591d6b1248652  Cargo.toml
2026-12-02T01:32:46.2346857Z fa8d943b5c8ed6c48400aff466c5390f6a94146f34f5dad8c06f86eeb68cb9ca  Cargo.lock
2026-12-02T01:32:46.2348390Z 502d102ffb45e9004c762146dd82f2b5d4b8b45cd2d632b7272ff5c157a378a6  src/lib.rs
2026-12-02T01:32:46.2349485Z a2743091b31e2c518e7184eb9a6b6d2ebb7c4c685f0a80cdf12e64e282b17a77  src/degree_pairing.rs
2026-12-02T01:32:46.2350629Z f10472c29af17d484f8b94e006a12a75ca765b25afeecd9eadb35788117fb2cb  src/valuation.rs
2026-12-02T01:32:46.3378005Z   Downloaded num-integer v0.1.46
2026-12-02T01:32:46.3397506Z   Downloaded autocfg v1.4.0
2026-12-02T01:32:46.3417422Z   Downloaded num-traits v0.2.19
2026-12-02T01:32:46.3443995Z   Downloaded num-bigint v0.4.6
2026-12-02T01:32:46.3599264Z    Compiling autocfg v1.4.0
2026-12-02T01:32:46.5238150Z    Compiling num-traits v0.2.19
2026-12-02T01:32:47.0552611Z    Compiling num-integer v0.1.46
2026-12-02T01:32:47.1964565Z    Compiling num-bigint v0.4.6
2026-12-02T01:32:47.9456633Z    Compiling short-transfer-quadratic-kernel-controls v0.1.0 (/home/runner/work/lfd-summation-systems/lfd-summation-systems/experiments/ecc2k130-weil-factor/short-transfer-search/verifier-candidate)
2026-12-02T01:32:48.0335300Z warning: function `eval_target` is never used
2026-12-02T01:32:48.0364818Z   --> src/lib.rs:78:4
2026-12-02T01:32:48.1701587Z warning: `short-transfer-quadratic-kernel-controls` (lib) generated 1 warning
2026-12-02T01:32:48.4403949Z     Finished `test` profile [unoptimized + debuginfo] target(s) in 2.19s
2026-12-02T01:32:48.4433898Z      Running unittests src/lib.rs (target/debug/deps/short_transfer_quadratic_kernel_controls-74ab7eb68d527d8f)
2026-12-02T01:32:48.4445860Z degree_pairing::tests::toy_cross_term_and_scaling: test
2026-12-02T01:32:48.4446581Z degree_pairing::tests::toy_nonconstant_w_and_cyclic_last_slot: test
2026-12-02T01:32:48.4447068Z degree_pairing::tests::toy_rotation_and_alpha_scaling: test
2026-12-02T01:32:48.4447498Z tests::genuine_fractional_positive_and_negative: test
2026-12-02T01:32:48.4448093Z tests::norm_only_is_unsound: test
2026-12-02T01:32:48.4448762Z tests::toy_nontrivial_and_wrap: test
2026-12-02T01:32:48.4449357Z valuation::tests::integral_and_fractional_valuation_families: test
2026-12-02T01:32:48.4450295Z valuation::tests::zero_and_corrupted_input: test
2026-12-02T01:32:48.4450647Z 8 tests, 0 benchmarks
2026-12-02T01:32:48.4630273Z 0 tests, 0 benchmarks
2026-12-02T01:32:48.4868521Z warning: function `eval_target` is never used
2026-12-02T01:32:48.4869146Z   --> src/lib.rs:78:4
2026-12-02T01:32:48.4871748Z warning: `short-transfer-quadratic-kernel-controls` (lib) generated 1 warning
2026-12-02T01:32:48.4872629Z     Finished `test` profile [unoptimized + debuginfo] target(s) in 0.01s
2026-12-02T01:32:48.4873716Z      Running unittests src/lib.rs (target/debug/deps/short_transfer_quadratic_kernel_controls-74ab7eb68d527d8f)
2026-12-02T01:32:48.4883919Z running 8 tests
2026-12-02T01:32:48.4895624Z test degree_pairing::tests::toy_cross_term_and_scaling ... ok
2026-12-02T01:32:48.4896454Z test degree_pairing::tests::toy_rotation_and_alpha_scaling ... ok
2026-12-02T01:32:48.4897555Z test degree_pairing::tests::toy_nonconstant_w_and_cyclic_last_slot ... ok
2026-12-02T01:32:48.4898305Z test tests::toy_nontrivial_and_wrap ... ok
2026-12-02T01:32:48.4918908Z test valuation::tests::zero_and_corrupted_input ... ok
2026-12-02T01:32:48.4919358Z test tests::norm_only_is_unsound ... ok
2026-12-02T01:32:48.4979506Z test tests::genuine_fractional_positive_and_negative ... ok
2026-12-02T01:32:48.5570199Z test valuation::tests::integral_and_fractional_valuation_families ... ok
2026-12-02T01:32:48.5570917Z test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.07s
2026-12-02T01:32:48.5759631Z running 0 tests
2026-12-02T01:32:48.5760419Z test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```
