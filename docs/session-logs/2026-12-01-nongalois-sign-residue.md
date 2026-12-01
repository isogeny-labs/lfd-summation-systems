# ECC2K non-Galois cover continuation: exact sign-ramification classification

Date: 2026-12-01. Lead: `LFD-ECC2K130-NONGALOIS-COVER`. Results PR: [#176](https://github.com/isogeny-labs/lfd-summation-systems/pull/176), after tracking PR #162 merged before evidence. Source main: `f1e92db5cac58765cf688dbe9ebbd38111a3e4a7`.

## Completed bounded iteration

- Independently reconstructed and reviewed the earlier traced Artin-Schreier residue obstruction on `E/F2: y^2+xy=x^3+1`.
- Proved the residue condition sufficient for prescribed reduced principal parts by genus-one Riemann-Roch.
- Counted admissible coefficient tuples and classified the sole profile obstruction: an odd number of rational jump-one branches, with no other branches. Distinct closed-point availability remains a separate gate.
- Constructed `z^2+z=x^(g-3)y` for every genus `g>=3`; all 129 cases with `g<=131` have different at most 260. This exhausts stronger exclusions using only sign genus/different.
- Proved conductor slack `2(131-gD)`. At `gD=131`, all nontrivial inertia in any proposed natural symmetric-monodromy lift must be a single transposition subgroup.
- Installed an official checksum-verified task-local Rust 1.90.0 toolchain and executed 11 deterministic exact tests. Reproduced 40 point-count rows with constant twists, and compiled/executed PR159's unchanged arithmetic replay.
- Two independent assistant mathematical reviews passed with qualifications. This is not proof-assistant certification and not a claim of new general Artin-Schreier theory.

## Evidence

[Report](../../research/ecc2k130-nongalois-followup/sign-ramification-20261201/REPORT.md), [checkpoint](../../research/ecc2k130-nongalois-followup/sign-ramification-20261201/CHECKPOINT.json), [review record](../../research/ecc2k130-nongalois-followup/sign-ramification-20261201/REVIEW.md), [exact controls](../../research/ecc2k130-nongalois-followup/sign-ramification-20261201/as_sign_controls.rs), [validation output](../../research/ecc2k130-nongalois-followup/sign-ramification-20261201/validation/test-output.txt), [point counts](../../research/ecc2k130-nongalois-followup/sign-ramification-20261201/point-counts.csv), and [hash manifest](../../research/ecc2k130-nongalois-followup/sign-ramification-20261201/SHA256SUMS).

The previous sandbox files were unavailable; their original hashes were not reverified. The current package is an independently reconstructed, compiled and reviewed successor. The root repository's tracking-first ACTIVE entry and PR are the ownership mechanism found in current instructions. No repository-local Conductor gate was found. No paid compute was used.

## Open thread and exact next action

The full non-Galois-cover lead remains open. Continue with a precise natural `S_n` lifting problem over an explicit sign cover, incorporating frozen Frobenius/Weil constraints and local conductor slack. The maximal-genus case has transposition-only inertia. Seek a new valid lifting obstruction or the smallest exact control for the proposed conditions.

Keep the merged affine and alternative-complement closures fixed. A quadratic sign cover alone does not establish the required genus-131 curve. Target action, a constructible/evaluatable transfer, relation yield and total method cost remain unmeasured obligations. The broader Jacobian-realization task stays independent.
