# Zero-cubic unit-B averaging: executed finite controls

2026-12-15 UTC, LFD-ECC2K130-JACOBIAN only. Conditional widest-scroll counting theorem qualification, not general realization or a target computation.

## Custody, frozen treatment and scope

Research draft #523 predecessor e66879e636d3bb96bae469ed10d0ca91e2e4a267, main c480975d7b83d30c0636dcdfb4b0f159aafed122, ACTIVE claim 920fdbd3a318f6a94d5bf8a42712aa08ac1eecaf. Workspace #432 predecessor a9fa3619885a3add6ce5d4f7e54c9f706fe9731f, main 1c1166fd3a1bad5e3e086aca791dfe57375112e3, claim 2b2b4d862a74dc7ac2ac7aa1c449a5c39a3d3a37. #165/#168/#173 merged. Both current draft heads and released writer markers checked before claims. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read; docs and session-logs scoped AGENTS 404. Workspace branch AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57 and main instructions read, results scoped AGENTS 404. Research-KB README 94edb76b4993a96d20c02509fd8db0a98644c832 and knowledge README 4940005baa03a770032dbb82d131a17548a83831 read; frozen lead registry c001cf0a8f2a60784837684940acaa82faab0bbe read; atlas path 404, dedicated KB/atlas not exposed. Local git ls-remote exit 128 DNS failure; rustc/cargo unavailable locally. Connected isolated branch and existing bounded hosted runner used.

Inputs: [Walsh proof](2026-12-15-jacobian-zero-cubic-walsh-refinement.md) blob cef3101121bff8908394683bc300f76aed780858; existing degree-45 replay and custody (no edits). New [Rust source](2026-12-15-jacobian-zero-cubic-unit-b-replay.rs) commit 865ff0374e74730e8be8fd852655e6f0f5b2e9ae, blob 50709d6347f1d8dfa71109ace380403f31601523. Frozen before execution: two previous degree-45 determinants 0x20000000001b, 0x200000000035, eight small unit rings q1,q2,q1q2,q1^2,q2^2,q1^2q2,q1q2^2,q1^2q2^2; four degree-16 V controls, no zero, repeated q1, repeated q2, both repeated. The two smallest irreducible quintics and first irreducible degree-16 polynomial are deterministic selectors; first unit representative in every zero-residue box. Seed manifest empty (no RNG). Matched controls include unit/nonunit, matching and nonmatching slopes, no-zero and one-/two-zero cases, repeated vs squarefree local rings, direct root-count Walsh and affine exact row sets, independent quartic classifier and capacity check. No changed frozen prior contracts. This is a stratified deterministic test, not a global random sample. Degree-19 inherited controls are not rerun in this selected test.

Workflow [pin](../../.github/workflows/jacobian-zero-cubic-unit-b-replay-receipt.yml) commit 33a5b5528f15fef03ab912d479f55234bcd20066 blob 0468297aedea24d2aef2252b3e2dc97dcf5055bd. It checks the five source blobs (new source above; fixed-p v3 5f95c3d0af27691b5701492fb5a14dcf315ca64c; mixed v2 3eb3fe56ea7b2e1322607c89840b0674d36a0a17; projective 28d60450cf8edaeb42a3c0accfc30ff2ee38e347; CRT 1aeee385e8887977e3d2b3685ad72247109f51ae). Pinned ubuntu-24.04, checkout 3d3c42e5aac5ba805825da76410c181273ba90b1, Rust 1.85.1, upload cf430e030ddbb5b0abf93d22962f4752f3646cd9. Exact command: timeout 120s rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-15-jacobian-zero-cubic-unit-b-replay.rs -o "$RUNNER_TEMP/jacobian-zero-cubic-unit-b-replay-check"; (ulimit -v 524288; timeout 120s "$RUNNER_TEMP/jacobian-zero-cubic-unit-b-replay-check" --exact frozen_zero_cubic_unit_b_replay --test-threads=1 --nocapture). Workflow timeout 5 minutes; archive on failure. No timing claim.

## Executed receipt and results

Run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49652684146 job 152929490286 completed success at execution head 33a5b5528f15fef03ab912d479f55234bcd20066. rustc 1.85.1 (4eb161250 2025-03-15). 1 passed, 0 failed, 0 ignored, 5 inherited tests filtered. All five source gates and SHA256 postchecks passed. Actual stdout gives old=17825179104/50543214624 revised=17610430944/50543214624 decrement=6710880/1579475457. These are the exact main-law envelopes before the inherited 2^-28 error allowance, not measured splitting probabilities. The independent integer summation over 27 ordered quartic categories verifies every decrement coefficient in the written D_B formula.

For both determinant panels the same unit-residue match-count distribution (zero, one, two matching slopes) was observed:

| V mask | Units | Match counts |
|---|---:|---|
| 0xb | 7 | 6,1,0 |
| 0xd | 7 | 6,1,0 |
| 0x7f | 49 | 36,12,1 |
| 0x45 | 56 | 48,8,0 |
| 0x51 | 56 | 48,8,0 |
| 0x379 | 392 | 288,96,8 |
| 0x27b | 392 | 288,96,8 |
| 0x1555 | 3136 | 2304,768,64 |
| 0x1002b | 65535 | 65535,0,0 |
| 0x17859 | 53816 | 46128,7688,0 |
| 0x1343d | 53816 | 46128,7688,0 |
| 0x16aaf | 47040 | 34560,11520,960 |

24 panels; 448604 unit visits by sum of printed counts. All expected equal-fiber unit histograms passed. The no-zero case is a matched control rather than a slope match. For the actual degree-45 deficient box, 128 selected first columns, 242 common-lift groups (7744 low rows, derived as 32 per group), zero censors. Every group passed direct-vs-affine row equality, exact direct-root Walsh magnitude/sign formula and mixed quartic capacity check. The printed count is not a full joint survival histogram; do not extrapolate. In particular, the doubly repeated small ring has 64/3136=1/49 both-match units, and the degree-16 doubly repeated ring has 960/47040=1/49, as predicted. No compiler or execution failure in this hosted run.

Artifact https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49652684146/artifacts/16932209038 (2221 bytes), upload and API SHA256 0f0eda05722e5e07d9123a2f1b1f894b06ea87dce3105cb5077a028e76f19720 agree; raw ZIP/CRC/source SHA256 custody and binary bytes not independently retrieved in this iteration. Exact numerator provides executable qualification of the prior roughly 34.85% ceiling, not a further decrease.

## Open threads

Next verify actual archive and raw-source custody, then derive a pointwise quartic correlation beyond marginal capacities on the same five-dimensional lift space; no independence assumption or target dispatch. Degree-131 full Weil match, independent scientific review, aggregate CI and general Jacobian realization remain open; standing unchanged. Model GPT-6.2, exact served build, reasoning level, session ID and agent cap not exposed; no effort override/delegation, peak one coordinator and one hosted job. Run hash rh1-ff81d94ea8f923bf recomputed using workspace run-hash/v1 for gpt-6.2/unknown/unknown. Keep draft.
