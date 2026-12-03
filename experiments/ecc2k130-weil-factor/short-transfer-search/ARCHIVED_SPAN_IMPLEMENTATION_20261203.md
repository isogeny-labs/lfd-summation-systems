# Archived-span restricted implementation candidate

Lead LFD-ECC2K130-SHORT-TRANSFER only. PR #367. 2026-12-03 UTC.
Status: source candidate; uncompiled and unexecuted at publication. No numerical result.

## Change and exact scope

Append a fixed two-archive generated-span calculation to verifier-candidate/tests/model_input.rs. Exact BigInt shear/swap reduction carries both columns of the unimodular transform, with ties toward the smaller integer even for negative cross coefficients. Each exchange strictly decreases positive integral A, starting at 1163, so the explicit 1163-iteration cap includes the final shear. Zero discriminant uses the equal-degree rank-one branch; negative discriminant or inconsistent actions are errors. Check reduced form, unchanged discriminant, determinant +/-1, independent generator membership, independently ordered degree contractions, original and transformed target residues, and integral F-1 division. If the restricted nonzero-action minimum is <=58, require the existing complete bounded predicate and emit exact numerator. Otherwise report the restricted minimum, not a lower bound for H or for the saturation of the span.

Synthetic controls cover shear then exchange, negative half-integer tie, and all four zero/nonzero action patterns. The real archive calculation is explicitly ignored in normal CI to avoid launching a new scientific calculation without admission. Existing acceptance and frozen inputs are unchanged. Deterministic, no random choices or seed manifest needed; no new dependencies or timing comparisons. Both synthetic examples checked by hand against the lemma; not execution evidence.

## Planned execution (not performed)

After confirming applicable execution admission and resource limits, from verifier-candidate:
- bash qualify.sh (existing byte pins, pinned Rust 1.90.0, Cargo.lock and timeout guards; ordinary qualification only).
- RUSTUP_TOOLCHAIN=1.90.0 timeout 120s cargo test --locked --test model_input frozen_archived_span_minimum -- --ignored --exact --nocapture

Record stdout/stderr, exit status, source commit and input hashes, elapsed time, resource limits and timeout/censoring. Failure is not a lattice exclusion. Existing 120-second cap is an upper ceiling for the proposed restricted check, not new compute authorization. Do not run a larger search or modify frozen contracts.

## Custody and run report

GPT-6.2; effort and worker cap not exposed; peak one coordinator; no independent reviewer or worker controls. Run hash unavailable. Main observed dc4f2feaa050c0180cddd3b52269fb8466cf6ac8; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; experiments, parent, lead, verifier and tests AGENTS returned 404. PRs #133/#134/#136/#164/#170/#174/#358 confirmed merged; #367 open draft, previous writer released, tracking head 66e87cd7f5b3efc8ffd9d0a78d8fd0c23b321483. Isolated remote branch. Prior test blob 6fa2de454319d37b9d14c1772d06927f5e84c694; new test blob a3565080dcfd95d3110cd63ea8c806e17c9bd1ea; source commit 7729a605b38b25f4697441245e71e5253705bc44; preflight blob 26c266b1d2ede5a819ae266454e295c5b78a29b5; REPORT blob 8f00d42adeb394b0234e8682bfcae2bb9974dc7a; session 2026-11-28 blob be9ac2050694067e1efa57bf9b6704c9ca39bb8f; qualify.sh fbccc9d9c41c5a7ddbb4f8102f1a5c96b1dc876e. Frozen input blob pins unchanged in qualify.sh; earlier 17/17 receipt inherited not rerun. Local command -v rustc cargo gh git returned git only; git ls-remote failed DNS (Could not resolve host: github.com). First atomic commit approach could not obtain a tree SHA from normalized commit metadata; used contents API on the rechecked draft instead. No paid compute or scientific execution. Source-level reasoning only: compilation, synthetic control results and archived-span output pending. Workspace AGENTS and seed policy read; results index 0a957951a5bed1196592da53002472d6199f7d63 lacks exact lead and no landed scientific result eligible to index. KB README and knowledge ACTIVE read; live research-KB/atlas not exposed. No full prior-art clearance.

## Disposition

Open; degree-58 witness neither constructed nor disproved. Conditional genus-130 Jacobian, actual map evaluation and whole-method performance gates unchanged. Next: inspect hosted compilation/synthetic control logs bound to source; then obtain applicable execution admission for ignored test and preserve exact restricted result or censoring. Keep draft, release bounded writer; no merge requested.
