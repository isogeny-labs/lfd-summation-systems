# LFD-ECC2K130-JACOBIAN — terminal normalized e=7 qualification

2026-12-22 UTC (December 21 Pacific). **Executed, source-bound conditional finite-support enumeration; not a Jacobian obstruction.** Scope: original-E exact minimum (d,k)=(3,7), unsaturated E_B=7, normalization as in the frozen predecessor. E_B=9, integer real-coefficient completion and actual geometry remain open.

## Custody and routing

Research main b071f987cd338c90c9c701252dc6d975cdb9532a, root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, docs and session-logs scoped AGENTS both HTTP 404. #165/#168/#173 merged predecessors; live #700 open but non-draft, head 4ba4634c743e6ac58c045a732679829e62bcd0cc, explicit review hold and writer released. Leave it untouched. This receipt-only successor #709 starts at current main and references the frozen predecessor by immutable SHA rather than copying its unmerged diff. Tracking-first commit 6abfd98c30ef6e2f9deeee215f30bb3220ee5acf. Workspace #876 remains draft at preflight ac1573c013fd3201bfec95b9fadef337edb7e2ea; its prior official jobs are queued. Historical workspace recovery note blob 7a79fe33ca29674af5a3462223e3b2acd8cc269f read; connected code search returned historical lead records. Dedicated KB/atlas and delegation unavailable. Fresh public literature search yielded no new applicable obstruction. Local git ls-remote returned 128, Could not resolve host github.com; rustc absent. Connected isolated branch, no local checkout. No new dispatch.

[Qualification routing](https://github.com/isogeny-labs/lfd-summation-systems/blob/4ba4634c743e6ac58c045a732679829e62bcd0cc/docs/session-logs/2026-12-21-jacobian-normalized-e7-qualification-routing.md) sets the acceptance boundary. [Run 50729732749](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50729732749), job 156540614238 completed successfully, [artifact 17507314710](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50729732749/artifacts/17507314710), source head 299761a68b0ecba29e3c2a435952a449a7c23a6a. Workflow blob c2c109bc961e534f5d69f033e5b98e3a404e024e. Rust 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), x86_64-unknown-linux-gnu, LLVM 19.1.7, self-hosted wrx90-12. Exact pinned build: (ulimit -v 524288; timeout 90s rustc +1.85.1 --edition=2021 --test -O "$file" -o "$out/$arm"); run: (ulimit -v 524288; timeout 90s "$out/$arm" --test-threads=1 --nocapture), with JACOBIAN_E7_LOG pointing at frozen.run.log. Sequential arms, no RNG or timing comparison; no change to frozen ceilings.

## Verified custody and actual checks

Downloaded ZIP 8274 bytes, SHA256 8402d5425e464d48d3d2a1a4b91930131ae12145a2c8159a759e34ee268e0f06, matches upload and service. unzip -t all 16 members passed; four exit-status files exactly 0, both build logs empty, both SHA256 log manifests independently checked with basename normalization. head.txt matches run head; toolchain matches frozen 1.85.1. Binary digests recorded by runner (binaries not present, not independently hashed): frozen 166f782be8ace7f832a5e534ab8e97c8cfa171cb17e2dbaa4f0b0dbf06098ac3; readback 054f81039ffbf6cb88e5e019e01c662ea38d3b084574575bd33a284e7eba4e6d. Frozen run log SHA256 504af197d2a4e704af21e442eaad561aaf975f2d6b893e34f93d02683bf39e05; readback 92db96cc07f7448d8592f4133993817ef8bf563af331baaaf8f2c5cbabc77c57. Both build log digests empty-file e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.

All five fetched source blobs match the frozen pins both at execution head and #700 current head. SHA256 independently recomputed from retrieved UTF-8 text, all agree with the ZIP input manifest:

| file (docs/session-logs/) | Git blob | SHA256 |
|---|---|---|
| 2026-12-21-jacobian-normalized-e7.rs | bac6cc13a00a5cbe57ea6f817d88675cca1da6c5 | 747f9446c5cf60679519e5d3f3f66308d2f57dc2d0cca6eb7d5564755b80a59a |
| 2026-12-20-jacobian-normalized-support-recovery.md | 566b56530e08096b95e2db362ccb69eba73b5b0b | 6e28faada5f1af406c4ebdd62859428d0321c9a9c0e04e3adf8881f916f8d700 |
| 2026-12-20-jacobian-unsaturated-histogram-receipt.md | ef28dee21425b80abff434bd5a53b7f2fb5877d4 | 22fa5cfe62d5e3a91c15870f873acead35358ec33a4e29019ac94b6bb122011a |
| 2026-12-18-jacobian-discriminant-coverage.txt | 8cc993ce2c351463618fc3d8b29c4f59a0851bdd | 26873b198af406e0ec18d6b1e91a583ef08f2792f304e40875562b9879b8a927 |
| 2026-12-21-jacobian-normalized-e7-readback.rs | 7cd4d740ba777502273629530d71add5a90249c5 | 63c9a0c0e8ba76aeb6a0399cb580e3d0418b1db84523f1502d09e23667fbc237 |

Both Rust binaries report 2 passed, 0 failed, 0 ignored. Four expected caught panics in readback matched_controls (missing terminal, row count mismatch, nonzero censor, malformed support) are negative controls, not execution failures. The producer tests exact key-set equality of interpolation and coefficient-incidence arms, 35 preimages per passing cubic, direct signed roots and distinct squares, M1=M3=M5=0, M7=-7 mod 131, and monic H divisibility. The readback separately checks all received rows, direct roots/moments and pair incidence/remainders. No independent human/agent reviewer.

## Result

Terminal: complete,triples=349440,cubics=2248091,normalized=317,censors=0.

Exactly **317** normalized signed seven-supports in the frozen finite-field necessary-condition model, not 9,130 (which was a conditional upper bound). This is a complete result for the normalized odd-moment model, not the number of integer completions or geometric objects. The full 25-bin eligible signed-pair degree distribution is [3584,3176,1240,282,35,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]. It sums to 8320; weighted count = 6657 = 21*317. Maximum degree 5, no degree-24 pairs; maximal complement assertions therefore vacuous on actual survivors, not evidence of their nonvacuous qualification. Readback terminal: readback,normalized=317,maximal_pairs=0,complete.

The [exact support CSV](2026-12-22-jacobian-normalized-e7-supports.csv), blob 4ce349341310fc08bf00005c9bec0467d08f6307 at c3abcce7d79c96300f8bede0391cdbbb320d955d, preserves the 317 original support lines plus one terminal line. Derived by stripping the libtest prefix and retaining support/complete lines; SHA256 a08c2fda7bc9a41e770b9378c3848c17ab37daac16d592e1c810f3eb5d8be099 independently agrees between the downloaded archive and the connector job log, and remote file readback. 317 distinct support rows, 318 lines total. This preserves the candidate set beyond artifact expiry; the ZIP/log manifest is recorded rather than claiming binary custody. Source equality, output identity, archive CRC and log SHA checks were actual; no local Rust rerun.

94 relaxed histograms, 426/585 conditional branch exclusions, 159 unresolved, zero solver-certified unchanged. No full energy or branch cut; no e=9 result, no target vector or geometry, no change to ICU/exact-reader/root/VIPR gates, no aggregate CI or independent scientific review. General genus-130 realization open. Do not conflate computational agreement with independent peer review.

## Next bounded action

Use this pinned 317-row set and predecessor normalization/scale proof to qualify the coupled real coefficients: enumerate admissible lifts/scales with the existing 49 e=7 relaxed histograms, enforce exact integer row sum and real even moments with matched controls and explicit censors; validate coverage before any e=7 exclusion. Review normalization and scale lifting independently first; do not re-run odd support enumeration or change ceilings. E_B=9 remains separate.

## Run report

Model GPT-6.2; served build, actual thinking level, provider session ID and runtime concurrency cap unknown/not exposed. No effort override or delegation; peak one coordinator, zero newly dispatched jobs, one previously dispatched job retrieved. Run hash rh1-ff81d94ea8f923bf recomputed via sha256sum on frozen unknown-field convention. No merge requested; bounded writer released after receipt publication. Local checkout/Rust unavailable; workspace official regeneration and independent review pending.
