# LFD-ECC2K130-SHORT-TRANSFER — executed frozen-input qualification receipt

Date 2026-12-02 UTC. Scope: bounded qualification of existing archive transport controls, not arithmetic replay, new SVP search, benchmark, or map construction.

## Startup and ownership

Default main pinned at 2d46c8b6c56c6bb7b71448234e98998dc93b7ba4; root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615. Scoped instructions in docs, experiments, lead parent, short-transfer-search, verifier-candidate and tests returned 404; prior checkpoint also records src 404. Live short-transfer REPORT blob 8f00d42adeb394b0234e8682bfcae2bb9974dc7a, session 2026-11-28 blob be9ac2050694067e1efa57bf9b6704c9ca39bb8f, prior input qualification e45ae4956b3a98153e3318ff6e4f801b2e303b74. #133/#134/#136/#164/#170/#174/#210/#223/#231 verified merged. Exact short-transfer PR search returned no open successor; ACTIVE #231 explicitly released bounded writer. Dedicated remote branch research/ecc2k130-short-transfer-input-ci-receipt-20261202; tracking commit a0ac5247175f6f6170c3c00339774a572ecfa712; draft #237. Workspace instructions blob 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0, results index a8b9ddad2e5abc39e3c6ae04df3097d7540188ae had no matching lead line. Research-KB AGENTS c795e4248f7c4078c04dddcb9df0433ed4bd4b1c and ACTIVE e004f6d46b43b711876ab8225b0603cc4af0804f accessible; no matching short-transfer line in latter. lead-atlas root AGENTS returned 404; not an exhaustive atlas or novelty check. Connected GitHub publication uses isolated branch, no local worktree.

## Observed execution

PR #231 source head 3b12867f0aa393abf6ed7d6becdc1375ba3c4ba7. Workflow run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46818191381 completed **failure** overall. Job https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46818191381/job/143245142078 (Python self-tests) completed success; step 12 “ECC2K-130 short-transfer verifier qualification (not SVP replay)” completed success. Retrieved decoded job log and inspected actual commands, source hashes, test listing and executed results. Run 2026-12-02 05:37:29–05:37:31 UTC. Actual shell invocation:
```sh
bash experiments/ecc2k130-weil-factor/short-transfer-search/verifier-candidate/qualify.sh
# script selects RUSTUP_TOOLCHAIN=1.90.0, checks original Git blob identities,
# prints SHA-256, and runs:
timeout 120s cargo test --locked -- --list
timeout 120s cargo test --locked
```
rustc 1.90.0 (1159e78c4747b02ef996e55082b704c09b970588), LLVM 20.1.8, x86_64-unknown-linux-gnu; cargo 1.90.0 (840b83a10). Locked dependency versions compiled. Eight original unit tests passed, 0 failed/ignored; all three added integration tests individually returned ok:
- rejects_invalid_token_and_shape
- rounded_input_and_row_swap_are_detected
- frozen_model_and_polynomial_transport

Three passed, 0 failed/ignored, 0 measured, 0 filtered; doc tests 0. No benchmark inference from runner timing. Warning: eval_target unused (not evidence of target-action replay).

Aggregate failure is not suppressed: separate Lean job https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46818191381/job/143245142428 failed step 8, log at 06:18:47 UTC: formal/N8PaddedResultantProbe.lean does not elaborate (exit 1); see axioms.log. This is outside this lead's scope; aggregate check job failed. No claim of green CI, no request to rerun or bypass it.

## Custody

Compared nine fetched Git blob identities at #231 source head and pinned main; all nine match. The table pairs observed Git identities with SHA-256 printed by the actual CI command (not a new local hash recomputation). qualify.sh is Git-identity checked only.

| Path relative to verifier-candidate | Git blob | CI SHA-256 |
|---|---|---|
| ../../explicit_ppav.json | 8b81c7415eafe7dc98d05ba4b84bd616a13b5333 | 6b91b86d53c2d197027cbd35a88a2c9911b2d44917707680298e83dcbc47b483 |
| ../../P_A.json | afafdc4326ed342ccddb9c76442e4ea760ee83dc | 55b88e2aced066d69ba9408cb101051dbb903ed490a791449baa2fcff7a00fa2 |
| tests/model_input.rs | 89f96f0880de5f659717fbbf2cb302078bf009f9 | e899eb9b1c8c5ac519c5dcf839ed8f22e758bf676865fe48f13d1f031a8fa8f7 |
| Cargo.toml | 486984e2a2cf9f9c73c916128c33427cace787a8 | 93db7c488f085ae2f1737b8d415740756fe35ae759666d66aea591d6b1248652 |
| Cargo.lock | 9c3f3ae978c4609cf92573a4aa775a2d01ac9ec3 | fa8d943b5c8ed6c48400aff466c5390f6a94146f34f5dad8c06f86eeb68cb9ca |
| src/lib.rs | bc04074ccf27498211f49b4bd084559153e0cbde | 502d102ffb45e9004c762146dd82f2b5d4b8b45cd2d632b7272ff5c157a378a6 |
| src/degree_pairing.rs | 6e37bc3e4e26a9cbf7ace7635f3ba4c1be3be8fd | a2743091b31e2c518e7184eb9a6b6d2ebb7c4c685f0a80cdf12e64e282b17a77 |
| src/valuation.rs | dfce95ed9d5ddbb59d33527c7fb981cd13cd6760 | f10472c29af17d484f8b94e006a12a75ca765b25afeecd9eadb35788117fb2cb |
| qualify.sh | 1e5d8c8a93d08015eb0372cedb4c91899bc0d747 | not printed |

Positive frozen model control and malformed-token/shape and deliberate rounding/row-swap negative controls passed. Thus the 1,041 input tokens are covered by the frozen input qualification; no proof of arithmetic correctness follows from transport fingerprints. Preserve the distinction between exact raw pins and noncryptographic transport checks.

## Run report and disposition

GPT-6.2; effort and worker cap unknown/not exposed; peak one coordinator, no agent controls. Executed connector reads, exact string comparisons and log inspection only in this iteration; no local Rust execution, random seeds, paid compute, new lattice search, or independent reviewer. Existing runner qualification observed, not independently rerun. No changed frozen treatment or resource limits. This is a qualification receipt rather than a new landed scientific result; workspace result index not changed. Active, with archived arithmetic replay, explicit degree-58 witness, genus-130 Jacobian realization, evaluatable map and end-to-end cost open. Archived degree 1,163 remains a prior result, not independently replayed here. Full-lattice existence bound 58 is not a target-preserving witness. Next iteration: qualify the frozen archived certificate input handling and bind the independently specified arithmetic verification to pinned polarization; distinguish archived evidence from new measurements. Keep draft; review and aggregate CI gates not cleared. Bounded writer released on publication.
