# Executed archive replay receipt — LFD-ECC2K130-SHORT-TRANSFER

2026-12-02. Evidence recovery only; no new computation.

## Custody

#249 merged tracking-only (head 2619da247946e9f9ba70673f5672d9f48cbf7b91). #259 also merged tracking-only (head 7b965d640b89b40ff4fe1019aa8f02a4fb4e64ee, merge 877178d78e0f18cf27fc80129d4689180eff6c5f) after an external ready transition. No writes to either frozen branch. #133, #134, #136, #164, #170, #174 and #244 checked live and merged. Initial main 5633012974b8127be0e4d3b1172f16e161a6df1a; recovery base 877178d78e0f18cf27fc80129d4689180eff6c5f. AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; scoped AGENTS in experiments, parent, lead and verifier-candidate returned 404. REPORT blob 8f00d42adeb394b0234e8682bfcae2bb9974dc7a; candidate checkpoint blob 7db7b05e75e597b844374ab86c89f74115530597. Workspace AGENTS read; results index at docs/results/index.json; exact-lead KB/workspace code search returned no matches; live KB/atlas services unavailable. No negative prior-art inference.

## Executed evidence

https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46833830606/job/143297316867 . Log checkout 2026-12-02T07:35:16.5494892Z says merge f0fb37eeb3d6b0a70d1f4bea167380400e20c4da into 45d296b6a7befe72e084b166dfc0e486567e6753 (b63a4b3). All three CI jobs succeeded (Python self-tests, Lean build and axiom audit, aggregate check). Actual step invoked bash experiments/ecc2k130-weil-factor/short-transfer-search/verifier-candidate/qualify.sh. rustc 1.90.0 (1159e78c4 2025-09-14), cargo 1.90.0 (840b83a10 2025-07-30). Historical locked qualification, not a fresh run. Log reports 8 unit tests and 5 integration tests passed; zero failed, ignored or filtered out. Doc tests zero. Warning: eval_target is never used. Named integration tests all report ok:

- archive_decimal_strings_and_scalar_negative_controls
- rejects_invalid_token_and_shape
- frozen_model_and_polynomial_transport
- rounded_input_and_row_swap_are_detected
- frozen_archived_degree_and_action_replay

model_input.rs blob e270a1a529a53f88086b4695915dca8d7f60bde7 matches immutable #244 head and current main; log SHA256 9a85c47c01b0955bab300aeeef7217ec69fb3d832872f9228ac5e313391bb7aa. Log at 07:36:48.2217309Z reports frozen_archived_degree_and_action_replay ... ok, then 5 passed. Source assertion inspection confirms the archived degree-1163, lattice membership, nonzero-action and negative controls were actually included. The two mode records are repeated observations, not independent new vectors. The tests do not prove primality, the global shortest-vector claim, the full determinant, or geometry.

## Standing

Archived model certificate arithmetic independently replayed by the Rust implementation; independent scientific reviewer still outstanding. Full-lattice degree-58 existence bound alone does not establish a target-preserving witness. No degree-58 witness constructed or verified. Genus-130 Jacobian realization, actual map realization/evaluation and whole-method cost remain open. No new scientific result promoted to the workspace index; this receipt preserves already executed arithmetic and does not land a new research result.

## Run report and checkpoint

GPT-6.2; reasoning effort and concurrency cap not exposed; peak one coordinator, no child-agent controls. Session 2026-12-02 receipt recovery. Executed live PR and repository reads, CI job and decoded log retrieval twice, immutable source/main blob comparison and assertion inspection. No new Rust execution, random seeds or paid computation; no new search. Prior censored observations unchanged. Next action: independent scientific review of receipt and qualification scope. Keep draft; no speedup claim.

Tracking PR #260, tracking commit 1b0543f24aaf2f18a0e4d8f3822d6cba4e8096ad.
