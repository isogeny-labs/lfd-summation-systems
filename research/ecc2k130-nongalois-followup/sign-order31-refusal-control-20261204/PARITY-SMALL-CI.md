# Source-pinned small parity qualification gate

Lead LFD-ECC2K130-NONGALOIS-COVER only. #452 merged bae1829c67d6dbf2c74b12f32ddb03a96d9571cb; #84/#159/#162/#176/#178 live merged. No newer same-lead PR found at start; predecessor writer released. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; latest session 0aa472925ed971b310360ba0d79589fb1abc3f61; sign checkpoint ae4ed7f45879d1a037311d56ddfb317db1185af2. Scoped research, docs and workflow AGENTS paths returned 404. Exact KB/knowledge/workspace GitHub searches returned no matches; live KB MCP/atlas inaccessible, no novelty claim. Isolated branch, tracking first ed5fe2143c0d3b468fa120f199abb71e44b5d6d4 and association 7e568e2c9edd87981b7bba4880a94393cdbfe627, draft #454.

## New executable gate, pending receipt

The prior PR's workflow 47613769452 completed with failure; it had no step executing parity_small_controls.rs. No test pass can be inferred from that workflow. Current workflow edit 5533a6d27fa424bd43516524210df7d641153d31, blob 32766dabd4c2c4e6901502a1bbbaec8a299fb87e, changes only one bounded step in existing CI, before existing replacement-fold step and publication guard. Existing Rust 1.90.0 installer reused. Exact unique insertion anchor and source blob checked, source unchanged (9aeb4518cf9f64d3d3f87b0fa4be9e858775c78c). Remote readback confirmed step. Command:

```sh
set -euo pipefail
src=research/ecc2k130-nongalois-followup/sign-order31-refusal-control-20261204/parity_small_controls.rs
test "$(git hash-object "$src")" = 9aeb4518cf9f64d3d3f87b0fa4be9e858775c78c
sha256sum "$src"
rustc +1.90.0 --version --verbose
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$src" -o "$RUNNER_TEMP/parity-small"
timeout 90s "$RUNNER_TEMP/parity-small" --nocapture --test-threads=1
```

Three-minute step cap. No new paid runner, frozen graph, target rows or production change. Seed manifest [] (deterministic). Three prepared tests; 18 carry rows, four extension count rows. First new workflow 47618923662 job 145985374057 step 46 pending at readback. Subsequent pushes may supersede it; use exact source/workflow hashes and actual job steps to recover any complete receipt. Do not call aggregate CI a pass on the basis of this test. Zero new tests verified in this checkpoint. The previous run had successful Lean and Jacobian jobs but failed Python and aggregate jobs. No modification of unrelated guards.

## Next exact action

Recover source-bound hosted step logs; verify rustc version, source SHA256, 18 rows, all four signed counts, exact assertions and actual exit/test totals. Preserve any failure or timeout; if the job is cancelled inspect a successor head or merged main run with the identical source and gate. No frozen admission until separate manifest/graph meter and independent review. Weighted cap 20M and seven negative regressions unchanged; no new mathematical standing, full nonabelian lifting, Weil match, target action, evaluatable map, yield or complete transfer cost result.

## Run report

GPT-6.2 family, exact model build/effort/run hash/session/cap unknown, no child-agent controls exposed, peak one. Local rustc and gh absent; git ls-remote failed DNS. Connected GitHub read/write used. Tests actually performed: live predecessor reconciliation; source blob equality, unique CI anchor and existing compiler installation check, remote gate readback and Actions step metadata inspection. No local compilation, independent review or timing. Official workspace validator not run. Proposed standing retained; release bounded writer after checkpoint.
