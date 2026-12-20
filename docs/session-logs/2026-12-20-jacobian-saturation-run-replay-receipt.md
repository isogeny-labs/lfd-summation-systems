# LFD-ECC2K130-JACOBIAN: executed negative-saturation grammar obstruction

2026-12-20 UTC. Conditional exclusion of the u>=1 subcase of the original exact minimum branch (d,k)=(3,7), not a full branch, rounded solver or actual ppav verdict.

## Custody and scope

Live main base 15c8046db6ab17b7394eea3f118962a1cc49ce8c, canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc. #165/#168/#173/#523 merged, #700 open draft head 98cebc88b02197935d77324cf7a3e40b0523939d before claim e313d37bc432b6766ed1fbc781291dcb5ecb9aad. Main/branch AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, docs/AGENTS and docs/session-logs/AGENTS 404, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read, not executed; #700 review list empty. Previous grammar proof 63807cea78d655222972f6db32a7b3ce7e46f1b3 and branch canonical 3004e6d61f556da06b1a37ceac7f54c23e1a1d73 read. Workspace #432 open draft prior head 1d56da067f51f7f09792b1d709ccd0b7315bc0d9, claim a4b5d8afbf04f40d1f81738366d0d934f0935e6f; AGENTS f424667ae419767404f759858daeb9c525eabc59, ROUTER 60de984b7fbd18fef83409ebda94f9564abc01e4, theta custody recovery 7a79fe33ca29674af5a3462223e3b2acd8cc269f and historical assessment f333372088d5594863730105a074b84431d4ebb9 read. Dedicated research-kb/atlas tools not exposed; live GitHub searches across research-kb, knowledge, workspace and crypto-autoresearcher recovered historical workspace pointers but no newer lead certificate. Public search returned related finite-field Jacobian classification literature, not a new result for this class. No unpublished artifact identified. Local Git ls-remote DNS failed; rustc and gh absent. Connected isolated branch publication; no local worktree.

## Exact coverage

Inherit the conditional premises from [grammar proof](2026-12-20-jacobian-saturation-run-grammar.md), including same-lattice minimum propagation and the energy cuts e,e' in {7,9}. A negative saturation can be normalized to index 1, since scaling indices by a nonzero residue preserves vanishing and nonvanishing of power sums. Every such imaginary half string is in the stated grammar. The Rust generator enumerates run lengths, singleton-gap masks, remaining gap lengths and run-start signs. It checks uniqueness and direct full cyclic convolution of every generated string. The reduced-length matched control independently enumerates all ternary half strings for lengths 2..6, requiring b_1 !=0, and compares the exact sets passing the direct convolution with generated sets, all energies and transformed energies included. This is a different enumeration algorithm, not independent personnel review.

Frozen deterministic prediction: reproduce the four hand-count strata; then apply M1=0,M3=0,M5=0,M7!=0 in sequence. Reject the saturated subcase only if all strata are exhaustive with no survivors, no censors and control passes. Retain all survivors otherwise. No RNG, seeds not applicable.

| e | e' | grammar | M1=0 | also M3=0 | also M5=0 | also M7!=0 |
|---|---|---:|---:|---:|---:|---:|
|7|7|950|114|0|0|0|
|7|9|3972|220|0|0|0|
|9|7|1436|2|0|0|0|
|9|9|10728|2|0|0|0|
|total||17086|338|0|0|0|

The live job log reports 2/2 tests passed, zero filtered/ignored, 0.03 s test harness duration (not a benchmark), all four input hashes rechecked. No censored arm. All 17086 grammar rows are exhausted; 338 pass M1, none also pass M3. M5/M7 tests consequently have no candidates. This certifies the conditional u>=1 exclusion in (3,7). Positive saturation was already conditionally excluded by minimum propagation. Thus in this branch all supported C_j=+/-1 and unsupported C_j in {-2,0,2}; u=0. In particular E_A=e+4v <=260-3e, hence at most 239 for e=7 and 233 for e=9. These are simple energy ceilings, not measured surviving histograms. No entire energy or branch cut because unsaturated vectors remain untested. The joint polynomial has no repeated nonzero roots; the positive zero root still has multiplicity three.

## Source-bound execution receipt

- Source [Rust](2026-12-20-jacobian-saturation-run-replay.rs) blob 86280f76a770f1f963f190d0774225865fdac451, commit 51c149cb1d11852c28a7b1c236fa2cb85c6312d6.
- Workflow .github/workflows/jacobian-saturation-run-replay.yml blob 62d8c3c5d47451e8953bc3cd780c4ece778e307b, execution head 19f661b9a069a70828200880c50580460c5bc0b0.
- [Run 50683068881](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50683068881), job 156392826093, terminal success. Rust 1.85.1, Ubuntu 24.04. Commands: rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-20-jacobian-saturation-run-replay.rs -o "$RUNNER_TEMP/grammar-check"; "$RUNNER_TEMP/grammar-check" --test-threads=1 --nocapture. Both under ulimit -v 524288 and timeout 90s, unchanged. No solver or target dispatch.
- [Artifact 17388841901](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50683068881/artifacts/17388841901), 1696 bytes, SHA256 40cb1a2318bdacaea59d3307fb44fe6c37a0eb933e82cd2ee2caf009e38ce520 matches live artifact service and upload log; ZIP contents not independently inspected. Four pinned Git blob checks and SHA256 rechecks, binary digest and toolchain receipt archived.

## Disposition and next obligation

426/585 conditionally excluded, 159 unresolved, zero solver-certified unchanged. No actual Jacobian, ppav rejection, independent scientific review or aggregate CI. Next exact histogram intersection restricted to u=0 and the new real-energy ceilings, with exact row sum and prior determinant/variance controls; then enforce the remaining signed split-polynomial moment constraints on unsaturated supports. Do not rerun the completed grammar sweep without a new verification objective. Preserve independent review of original exact-root premises and the existing ICU/exact-reader/root/VIPR gates. General realization open.

Run report: GPT-6.2; exact served build, thinking level, provider session ID and concurrency cap not exposed; no effort override or delegate tools, peak one coordinator and one hosted job, no parallel timing. Run hash not recomputed. No merge requested.
