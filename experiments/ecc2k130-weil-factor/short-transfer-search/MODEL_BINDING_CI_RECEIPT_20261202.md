# Executed model-binding qualification receipt

2026-12-02; LFD-ECC2K130-SHORT-TRANSFER only. Successor to #285 (merged) and #286 (closed, not merged; candidate custody already present on main). This is an executed regression receipt, not an independent scientific review, new short vector, or SVP replay.

## Actual execution and evidence

GitHub Actions [run 46903228067](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46903228067), Python self-tests [job 143538457907](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46903228067/job/143538457907), step 13. Retrieved actual logs and job steps. Checkout log identifies synthetic merge 73581cc7df9e72f45799fcbb3d26e2d2aab6a644, merging #285 head 5313e72603922838f601aae46ee6f77756b00a5d into bc46267da13b34815650e8243e98d2ed63fabf47. Run lookup for that PR head returned completed/success. Earlier run 46903115612 for code commit 774780e11723777268249868d4a9365ec07fc17f was cancelled; not counted as a pass.

The executed command was bash experiments/ecc2k130-weil-factor/short-transfer-search/verifier-candidate/qualify.sh. Rust 1.90.0 (1159e78c4 2025-09-14), cargo 1.90.0 (840b83a10 2025-07-30), host x86_64-unknown-linux-gnu. Script uses set -euo pipefail, seven Git blob equality guards on frozen model, polynomial, archive and control inputs, and prints SHA256 identities; then timeout 120s cargo test --locked -- --list and timeout 120s cargo test --locked. No search or timing measurement. At 14:32:04.4442565Z the actual log reports test frozen_acceptance_rejects_model_substitution ... ok. 8 library and 7 integration tests passed, zero failed, ignored or filtered; zero doctests. Existing dead_code warning for eval_target retained. Both Python self-tests and Lean build/axiom audit succeeded; aggregate check job 143571554656 succeeded. No execution was launched by this coordinator.

Seven source/qualification blob IDs agree at code commit, tested PR head and startup main:
- tests/model_input.rs c5d3b197c562a6787d6b9df6ad91af744edfa7bb
- src/lib.rs bc04074ccf27498211f49b4bd084559153e0cbde
- src/degree_pairing.rs 6e37bc3e4e26a9cbf7ace7635f3ba4c1be3be8fd
- src/valuation.rs dfce95ed9d5ddbb59d33527c7fb981cd13cd6760
- qualify.sh fbccc9d9c41c5a7ddbb4f8102f1a5c96b1dc876e
- Cargo.toml 486984e2a2cf9f9c73c916128c33427cace787a8
- Cargo.lock 9c3f3ae978c4609cf92573a4aa775a2d01ac9ec3

SHA256 lines copied from executed job (not independently recomputed here):
```
25c3ea3eaf08666215b431beafa5132f08c5bd1cdee1455953784b865cc2783a  ../UNIT_RESULT.json
11c8507a137781beb8f683d1aea172f0c3ec6b1b0e964c12e42cf375bc5a4263  ../UNIT_RESULT_FLAG1.json
e16e3a8c3f1e61b080ff4f0ec81356531ae4e0d1da704416210154a14ba5f14e  ../FULL_RESULT.json
8c54653142e540dcc1c5d4fac7a1adb98c4403050562bad86beb510591501554  ../FULL_RESULT_FLAG1.json
6bb26dbd3b4ebda97ca70586e0c8cdf107153312e8620fecaa4f4583ed311780  ../CONTROLS.json
6b91b86d53c2d197027cbd35a88a2c9911b2d44917707680298e83dcbc47b483  ../../explicit_ppav.json
55b88e2aced066d69ba9408cb101051dbb903ed490a791449baa2fcff7a00fa2  ../../P_A.json
870d0d99e01540a71743ea71f504076a1a12997749e5510f8a23528659615ace  tests/model_input.rs
93db7c488f085ae2f1737b8d415740756fe35ae759666d66aea591d6b1248652  Cargo.toml
fa8d943b5c8ed6c48400aff466c5390f6a94146f34f5dad8c06f86eeb68cb9ca  Cargo.lock
502d102ffb45e9004c762146dd82f2b5d4b8b45cd2d632b7272ff5c157a378a6  src/lib.rs
a2743091b31e2c518e7184eb9a6b6d2ebb7c4c685f0a80cdf12e64e282b17a77  src/degree_pairing.rs
f10472c29af17d484f8b94e006a12a75ca765b25afeecd9eadb35788117fb2cb  src/valuation.rs
```

## Interpretation and next gate

The deterministic test accepts the original degree-1163 control under the frozen model, rejects a false degree-58 claim and an artificial polarization which the low-level primitive accepts, rejects altered model/control bytes, nonmember and zero-action controls. This qualifies the test harness only. It is not a standalone authenticated acceptance API; embedded bytes are trusted through the external blob checks and source custody. No claim of protection against arbitrary altered binaries or independent review. The historical full-lattice degree-58 bound does not certify nonzero target action at that degree. The explicit degree-58 witness, genus-130 Jacobian realization, evaluatable map and end-to-end cost remain open. Next bounded gate: obtain independent review of the model binding and fractional membership/degree/target-action contract; do not count this coordinator's review or a green aggregate CI as independent review. No new search, random seeds or paid computation.

## Run report and ownership

Startup main 434b16427b9fb8acff43ed6f70be10f8f8c9cc65; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs, experiments, parent, lead and verifier AGENTS returned 404. #133/#134/#136/#164/#170/#174/#285 merged; #286 closed unmerged; prior custody on main blob cbc077f9e43c54ae8f10e058792d5bafcc30c83f; contract review 445700d6fa69fac6a96b03cefbced287a3a45ab7. Same-lead open search returned empty before tracking; #285 reviews empty. Latest located relevant session 2026-11-28 be9ac2050694067e1efa57bf9b6704c9ca39bb8f. Tracking commit 6e5f0d1268edcded88192405136ee9210c25ee5a, dedicated draft #292, remote branch isolation, no local checkout. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0 and results index a8b9ddad2e5abc39e3c6ae04df3097d7540188ae read; no new landed scientific result to promote. Research-KB README b4b845e3151e764c7542c0b82c29b13f653b236c and knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b read; live KB and atlas not exposed, exact lead GitHub org search returned earlier checkpoints. Not exhaustive clearance.

GPT-6.2; thinking effort unknown/not exposed; worker concurrency cap not exposed, one coordinator, no delegation controls. Checks actually performed: GitHub source identity comparison, actual historical job logs/steps inspection, no new local Rust execution. Disposition active; independent review remains pending; bounded writer released after evidence publication. Keep draft.
