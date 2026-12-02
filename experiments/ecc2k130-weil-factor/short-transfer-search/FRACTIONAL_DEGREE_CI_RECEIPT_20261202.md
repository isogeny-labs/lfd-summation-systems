# Executed fractional degree qualification receipt

2026-12-02. LFD-ECC2K130-SHORT-TRANSFER only. Successor to closed #268. Actual archived CI execution verified in this session, not a fresh local run.

## Evidence

- PR #268 head and CI run head both 884690aba84d9cd3b113a2475057d510542e2316.
- [Run 46871442986](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46871442986), attempt 1, completed success. All three jobs successful: Lean build and axiom audit, Python self-tests, check.
- [Python self-tests job 143426475800](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46871442986/job/143426475800): retrieved actual raw logs twice. Relevant step started 2026-12-02T11:29:41.8377618Z, command bash experiments/ecc2k130-weil-factor/short-transfer-search/verifier-candidate/qualify.sh. Rust 1.90.0 (1159e78c4), cargo 1.90.0 (840b83a10), x86_64-unknown-linux-gnu. Both timeout 120s cargo test --locked -- --list and timeout 120s cargo test --locked completed. Seven script Git input pins passed (set -e). No new timing claims.
- 11:29:43.8498760Z discovery: frozen_fractional_positive_degree_and_scaling: test
- 11:29:43.9375625Z test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out
- 11:29:44.4038737Z test frozen_fractional_positive_degree_and_scaling ... ok
- 11:29:44.4039413Z test result: ok. 6 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out
- 11:29:44.4205779Z doc-tests: 0 tests. Nonfatal warning: unused eval_target function in src/lib.rs; not a failure.
- CI SHA256: tests/model_input.rs 82a0a7713bdc92be128c74481c1ef0524110ef5f505052d0a875a3d3dca76a35; explicit_ppav.json 6b91b86d53c2d197027cbd35a88a2c9911b2d44917707680298e83dcbc47b483; P_A.json 55b88e2aced066d69ba9408cb101051dbb903ed490a791449baa2fcff7a00fa2; Cargo.lock fa8d943b5c8ed6c48400aff466c5390f6a94146f34f5dad8c06f86eeb68cb9ca.
- Compared five Git blobs directly at #268 head and #272 tracking branch, all equal: tests/model_input.rs 428ac6c1484ae3e49f24d3d3596d9d354e02fd47; src/lib.rs bc04074ccf27498211f49b4bd084559153e0cbde; src/degree_pairing.rs 6e37bc3e4e26a9cbf7ace7635f3ba4c1be3be8fd; qualify.sh fbccc9d9c41c5a7ddbb4f8102f1a5c96b1dc876e; Cargo.lock 9c3f3ae978c4609cf92573a4aa775a2d01ac9ec3.

## Disposition and limits

Executed differential regression now qualifies positive integral degree, fractional membership, quadratic scaling and malformed-coordinate rejection on all three existing deterministic fractional fixtures. It shares parser, W construction, product and quadratic arithmetic, so is not independent scientific review. Test asserts agreement rather than emitting numeric fixture degrees; no new degree value can be inferred from logs. Target action is covered in prior separate tests, not newly established by this test. No new vector search or end-to-end result. Degree 1163 archived witness previously replayed. Degree 58 is a full-lattice existence bound only; not necessarily nonzero action. The degree-115 upper bound on the zero-action lattice minimum does not imply its minimum exceeds 58. Genus-130 Jacobian realization, evaluatable map and total-method cost remain open.

## Run report

Main at startup 5121b2966ccedee50beed574cda4b9edeb6c9cc3; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615. Scoped docs/experiments/parent/lead/verifier AGENTS all 404. #133/#134/#136/#164/#170/#174/#268 closed; open PR listing no matching lead. Prior qualification blob 81f30b6de4cb50d1d55a7047b07567647a030548, report 8f00d42adeb394b0234e8682bfcae2bb9974dc7a, latest relevant historical session 2026-11-28 be9ac2050694067e1efa57bf9b6704c9ca39bb8f. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0; results index a8b9ddad2e5abc39e3c6ae04df3097d7540188ae no matching lead; no new scientific result to promote. Knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b; research-kb exact code search returned zero; lead-atlas AGENTS 404; no live research-kb or atlas MCP exposed. Tracking commit 7ad6fefbe68ab404a3a291514caffc009b287ad1, draft #272. Model GPT-6.2, reasoning effort and concurrency allowance not exposed, one coordinator, no worker delegation controls. No fresh execution, random seeds, paid computation or benchmark.

Next: independent review of full-lattice verifier scope and exact evidence coverage, retaining conditional assumptions and distinguishing control qualification from a new short witness. Lead remains active; do not mark ready or merge before review.
