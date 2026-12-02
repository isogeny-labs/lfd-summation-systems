# LFD-ECC2K130-SHORT-TRANSFER — reproducible verifier dependency gate

2026-12-01, PR #193. Source qualification preparation, not scientific execution. Main at start: 1a6eb5ec753c0b8447cde387881536daebe64832. #133/#134/#136/#164/#170/#174/#188/#189 verified merged; #189 is no longer open. No compatible open same-lead PR found; ACTIVE prior bounded writer released. Dedicated successor and tracking commit 11c02d7aab2eefc1bf9afd245c64075738a7a01d. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; CLAUDE 1f4bf62001e214f4724c2d87df2058e98f4c2685; scoped instructions in docs/experiments/lead/verifier/src and .github/workflows absent (404). Live REPORT and module/custody receipts read. Latest located session 2026-11-28 be9ac2050694067e1efa57bf9b6704c9ca39bb8f. Workspace results index 418a8fe17f13640d3d12c931894d37ce306b51b5: 119 entries, no short-transfer match. Live research-KB/lead-atlas tools not exposed; organization source search returned prior custody and module receipt, not novelty proof.

## Concrete blocker removed at source level

The crate manifest 486984e2a2cf9f9c73c916128c33427cace787a8 pins two direct dependencies, but Cargo.lock returned 404. Hence the prior requested cargo test --locked was not reproducibly specified. The lock candidate now fixes the entire four-package external closure without changing the original manifest, source modules, experimental contract or archive blobs. It is manually assembled, not cargo-generated or cargo-validated.

Registry records fetched directly from rust-lang/crates.io-index, using exact versions and non-yanked records (Git blob SHA):
- nu/m-/num-bigint, 0.4.6: 57d23fb3b11f99636c14cd76f56f63ca5fde5798
- nu/m-/num-traits, 0.2.19: 01a838df1c854d96e8913aa08bf178552006ba37
- nu/m-/num-integer, 0.1.46: 1fb64bb76094e59caf7311c95503bb92a3b33ea2
- au/to/autocfg, 1.4.0: 2be5299d602525d6cec450a19fb6cc3baad5ca44

The checksum for each package is copied from its exact registry record. Direct pins unchanged; num-bigint requires num-integer ^0.1.46 and num-traits ^0.2.18, num-integer requires num-traits ^0.2.11, num-traits requires autocfg ^1 as build dependency. Optional arbitrary, quickcheck, rand, serde and libm are not activated by default features. The selected versions satisfy these requirements. Pin autocfg 1.4.0 deliberately, not latest. Rust 1.90.0 matches the existing repository CI convention (.github/workflows/ci.yml blob 17e5d6d342a0d886290f8d740a84d8d298fa328e). No dependency upgrades.

## Exact checks and next gate

Executed: connected fetch of four registry records, parse version-specific JSON lines, inspect checksums, yanked flags and dependency/default-feature declarations; inspect existing manifest and missing lock; reconcile PR and ownership. Local command -v rustc cargo git gh yielded only git; git ls-remote failed DNS. Source pins from #189 retained; eight reachable test annotations, zero executed. No randomization, seed, timing, lattice reduction, paid compute or independent scientific verification. New validation script pins toolchain via RUSTUP_TOOLCHAIN, logs versions and source hashes, and bounds each cargo test command to 120 seconds. Script is unexecuted; requires approved runner with registry access/cache and toolchain. On timeout record censoring, on nonzero exit retain full failure log. Cargo lock acceptance and test list must be observed before claiming qualification. No global CI or runner configuration changed. No additional shared lease imposed for source-only operation.

Next: run bash verifier-candidate/qualify.sh on approved pinned runner, retain exact output and exit codes; compare discovered tests to the eight in #189. Then bind original polarization W and losslessly parsed archive inputs for independent exact certificate replay. Do not launch search until applicable gates met. Degree 1163 remains archived result; degree 58 remains unconstructed full-lattice existence bound, not target-preserving certificate. Genus-130 Jacobian, evaluatable map and end-to-end improvement are independent open obligations.

Workspace index: no new scientific result landed; preserve this source preparation checkpoint without upgrading standing. Runtime GPT-6.2, effort and agent-cap controls not exposed, peak one coordinator. No merge or readiness requested.
