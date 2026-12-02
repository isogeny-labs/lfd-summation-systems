# Executed composed fractional acceptance qualification

2026-12-02; LFD-ECC2K130-SHORT-TRANSFER only. Successor to merged #301. Bounded qualification receipt, not a new short vector or independent scientific review.

## Execution and custody

The original #301 head fb675da91feeae5fee130bb32ff38ec90376f576 returned no pull_request or push runs; merge 22707ef515799926e6da06cb10621199b6ea2d42 returned push run 46925558538, cancelled with no jobs returned. Do not count it as a pass.

Later repository-wide [run 46926779189](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46926779189), [job 143623961949](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46926779189/job/143623961949), step 13 actually executed the same qualification. Although the run lookup was for #302 head 05393ed15fa52c39f40f7dafab131a4f5e84b6b0, the actual checkout log explicitly identifies main at 5f7caa2d26ba07a0751d192379412beaa8abd7fe (16:35:23.3431677Z). Attribute the result to this checkout, not to the unrelated PR's head.

Executed command: bash experiments/ecc2k130-weil-factor/short-transfer-search/verifier-candidate/qualify.sh. Pinned rustc 1.90.0 (1159e78c4 2025-09-14), cargo 1.90.0 (840b83a10 2025-07-30), x86_64-unknown-linux-gnu. Script has set -euo pipefail, seven frozen blob guards, then timeout 120s cargo test --locked -- --list and timeout 120s cargo test --locked. At 16:37:31.3318113Z: test frozen_acceptance_composes_fractional_controls ... ok. Eight library and eight integration tests passed, zero failed/ignored/filtered; zero doctests. Prior eval_target dead-code warning retained. Python self-tests, Lean audit and aggregate check (143646990962) succeeded. No new experiment execution launched by this coordinator.

Seven source blobs match at the actual checkout and startup main 1efb80dfa185e7f463df4da83406d6a8a37c9fcb. The test blob also matches the previously published #301 source identity:
- tests/model_input.rs a4918a940c913e81589db13b5514bf3bd33b8341
- src/lib.rs bc04074ccf27498211f49b4bd084559153e0cbde
- src/degree_pairing.rs 6e37bc3e4e26a9cbf7ace7635f3ba4c1be3be8fd
- src/valuation.rs dfce95ed9d5ddbb59d33527c7fb981cd13cd6760
- qualify.sh fbccc9d9c41c5a7ddbb4f8102f1a5c96b1dc876e
- Cargo.toml 486984e2a2cf9f9c73c916128c33427cace787a8
- Cargo.lock 9c3f3ae978c4609cf92573a4aa775a2d01ac9ec3

SHA256 values copied from actual logs (not independently recomputed):
```
25c3ea3eaf08666215b431beafa5132f08c5bd1cdee1455953784b865cc2783a  ../UNIT_RESULT.json
11c8507a137781beb8f683d1aea172f0c3ec6b1b0e964c12e42cf375bc5a4263  ../UNIT_RESULT_FLAG1.json
e16e3a8c3f1e61b080ff4f0ec81356531ae4e0d1da704416210154a14ba5f14e  ../FULL_RESULT.json
8c54653142e540dcc1c5d4fac7a1adb98c4403050562bad86beb510591501554  ../FULL_RESULT_FLAG1.json
6bb26dbd3b4ebda97ca70586e0c8cdf107153312e8620fecaa4f4583ed311780  ../CONTROLS.json
6b91b86d53c2d197027cbd35a88a2c9911b2d44917707680298e83dcbc47b483  ../../explicit_ppav.json
55b88e2aced066d69ba9408cb101051dbb903ed490a791449baa2fcff7a00fa2  ../../P_A.json
05e85315aa32a681ab27aa41330e9b1f98bf344cd4eb17978bcdffa9294802ce  tests/model_input.rs
93db7c488f085ae2f1737b8d415740756fe35ae759666d66aea591d6b1248652  Cargo.toml
fa8d943b5c8ed6c48400aff466c5390f6a94146f34f5dad8c06f86eeb68cb9ca  Cargo.lock
502d102ffb45e9004c762146dd82f2b5d4b8b45cd2d632b7272ff5c157a378a6  src/lib.rs
a2743091b31e2c518e7184eb9a6b6d2ebb7c4c685f0a80cdf12e64e282b17a77  src/degree_pairing.rs
f10472c29af17d484f8b94e006a12a75ca765b25afeecd9eadb35788117fb2cb  src/valuation.rs
```

## Interpretation and next gate

The composed boundary passed deterministic existing fractional controls, direct frozen-generator membership comparison, correct-degree acceptance, zero-action rejection, wrong-degree rejection and corrupted-coordinate rejection. This closes the specific integration coverage gap, not an independent scientific review or standalone authenticated verifier. Prior degree-1163 archive replay remains unchanged; the degree-58 full-lattice existence bound does not establish nonzero target action at that degree. The conditional genus-130 Jacobian, evaluatable map and end-to-end cost remain open. Next: obtain independent review of the composed acceptance boundary, including frozen model custody and the algebraic proof assumptions; no further repetitive regression-only qualification without a material gap. No search launch, benchmark or randomized treatment.

## Run report

Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs, experiments, parent, lead and verifier AGENTS returned 404. #133/#134/#136/#164/#170/#174/#292/#301 merged; #301 run report says writer released; no same-lead open PR before tracking. #301 review list empty. Prior report 8f00d42adeb394b0234e8682bfcae2bb9974dc7a; target-action proof 24be90b3d05122e2608f507f61287aea2fd69bfc; session 2026-11-28 be9ac2050694067e1efa57bf9b6704c9ca39bb8f; prior binding receipt 97b6a45005bf47b7d72291a8039d14e5106bda85. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0 and results index a8b9ddad2e5abc39e3c6ae04df3097d7540188ae read; no new landed mathematical result to promote. Research-KB README b4b845e3151e764c7542c0b82c29b13f653b236c and knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b read; live KB and atlas not exposed, org search returned prior lead receipts, not exhaustive clearance.

Tracking commit b9a180cd4dc221a04d8c84d1006b4da792d147d7; dedicated draft #309 and isolated remote branch. Local Git DNS failure, cargo/rustc/gh absent; connected GitHub reads and writes used instead. Checks actually executed by coordinator: historical job logs and steps inspection, source identity comparison, live state and ownership reconciliation. GPT-6.2, effort unknown/not exposed, worker cap not exposed, peak one coordinator; no delegation controls. No paid computation. Disposition active; release bounded writer after receipt publication, keep draft pending independent review.
