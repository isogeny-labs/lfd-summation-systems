# LFD-ECC2K130-JACOBIAN — pinned witness checker execution

2026-12-06 UTC. Executed small controls only; no standing promotion.

## What was done

Live default observed 913cf9dc543554540f1cd008dffe4a9b6eb2e34d. AGENTS.md 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs/session-logs, crate/tests and .github/workflows instructions returned 404. #165/#168/#173/#436 merged; #457 sole open same-lead draft in search, head f7b7a82fc7378b6a47ac791e0411b00420a69b63, released writer; reused draft after ownership-only commit e765386f46bacab69875e3d9c97fa025d1d7e9cf. Workspace/research-kb/knowledge search recovered only older custody note; dedicated KB/atlas interfaces unavailable. No prior unresolved unpublished checker source was found.

Question: do the four already frozen deterministic witness tests compile and distinguish the scalar false positives and nonrational/direct-lift controls? Acceptance: exact four tests pass; both statuses zero; source, lock and artifact bound to run. Failure/censor retained, no target inference. No random seeds applicable. Local rustc/cargo/gh unavailable; git ls-remote exit 128, DNS Could not resolve host: github.com. Used connected GitHub and a separate branch-specific push workflow, preserving the frozen producer and metered target workflow. New workflow source commit df24890560dc4d0e7abf052acc281973c9f37f61, blob 3e9f6c737c5d9585e090ba05b47687451de804e3.

## Executed evidence

Hosted run [47639118355](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47639118355), job 146049167778, all steps completed successfully, Rust 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), cargo 1.85.1, ubuntu-24.04. Commands:
```sh
cd docs/session-logs/2026-12-05-jacobian-frame-ring
cargo +1.85.1 test --release --locked --test frame_witness --no-run
(ulimit -v 524288; timeout 120s /usr/bin/time -v target/release/deps/frame_witness-57ee3cc28a0d75f3 --test-threads=1 --nocapture)
```
Job cap 600s (below 900s). Both exit statuses 0. Build finished in 3.38s with 10 unused-library warnings; test time below displayed 0.01s resolution, RSS 3216 kB (tiny controls, not target scaling). Exact stdout:
```
running 4 tests
test direct_nonunimodular_original_content ... ok
test malformed_degree_and_cap ... ok
test nonrational_and_wrong_conjugation ... ok
test scalar_false_positives ... ok

test result: ok. 4 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

Downloaded artifact 15983087249. Locally computed ZIP SHA256 matches GitHub digest 57edcac48c7afcdca7358bb10856939623aa9c6af500af0da532e0ddb8f12cf5; all eight CRCs passed; head.txt equals source head, statuses read as zero, full test output and toolchain inspected. Input digests from artifact (workflow checked before/after):
```
40931d3259fde94fd75d792a05770378c954dc14356a3305574fbaee445624ae  Cargo.toml
f7c60e339acbbb05bd9a345cd25443dead0e45b725f08b4adbfb8946f3a08b26  Cargo.lock
40a31daec990e98868da8384e90bea7581c8c62524fbecb76ec05be101330596  src/lib.rs
ff07b3aba8da23e926ea5f965ecf591923b98da03926a18b3d153fccd892b228  tests/frame_witness.rs
```
Binary digest fde910f6425bc061c4dbbec97a8cb5b59c7902b644500bb3c39662462e3ce386; controls.log SHA256 6ee15e245d7324ef9edaa0eb4c2a4080b12ff25a6b4bc2f1ee1a7efc4e573b09; build.log f7593a0c29b63e301758edf415276463b6b16c8fa1e456a763b2e91ee14e157a. Binary itself not downloaded, no independent local rerun. No aggregate CI or independent reviewer claimed.

## Open threads

Checker is qualified only on these four test functions. Next design bounded per-column serialization and generation, with strict prefix/status and input/determinant binding. In-memory cap is not a parser allocation bound; do not treat it as one. Independently review source-bound target harness before authorized paired target execution with unchanged limits. General Jacobian realization open. No target dispatch, target witness or geometry.

## Run report

GPT-6.2; version, thinking, session ID and concurrency cap unknown/not exposed. Run hash rh1-ff81d94ea8f923bf (same runtime fields as previous report); one coordinator, zero delegated agents. Source commit df24890560dc4d0e7abf052acc281973c9f37f61. Keep draft, no merge requested.
