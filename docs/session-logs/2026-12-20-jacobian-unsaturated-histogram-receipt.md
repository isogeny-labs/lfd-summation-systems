# LFD-ECC2K130-JACOBIAN: exact unsaturated histogram intersection and cap-aware coupled determinant bound

2026-12-20 UTC. Conditional original exact minimum branch (d,k)=(3,7) only; no general Jacobian nonexistence claim.

## Custody and preflight

Live repository main base as reported by #700: 15c8046db6ab17b7394eea3f118962a1cc49ce8c; #165/#168/#173/#523 merged, #700 open draft at 8bc1d8ad3fa9f07f835cb159e28157487d75edb3 before claim c34994bc92826fd277c94b94637205affdbbb3fc. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, docs/AGENTS and docs/session-logs/AGENTS returned 404; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read (not executed); #700 reviews empty. Main ACTIVE 68f0fc551d7397d838ebc3428ad94e89270da189, branch ACTIVE 51d417714a60b260eb0826e5e7db79c8e438c51d before claim: exact active successor line released. Older main entry for multi-step witness qualification is not the current same iteration; no newer same-lead open PR in live search. Workspace #432 open draft at 49a63551d7d221d0483132dbca573401f81be7b1 before claim 4e905fab9c64a65b2102327bccad23da542746fe; workspace AGENTS and ROUTER read, theta custody recovery note read. Dedicated KB/atlas retrieval not exposed, GitHub search over research-kb, knowledge, workspace and crypto-autoresearcher recovered historical workspace pointers but no newer certificate. Public search recovered general finite-field polarization literature, not a new result for this class. Local git ls-remote failed "Could not resolve host: github.com"; rustc and gh absent. Connected branch-specific commits and hosted execution; no local worktree. No unpublished prior checkpoint identified.

## Exact intersection

Inherit the conditional saturation exclusion from [previous receipt](2026-12-20-jacobian-saturation-run-replay-receipt.md). In the unsaturated domain u=0, e=E_B in {7,9}, v counts unsupported indices with |C|=2, E_A=e+4v. The full signed row sum is e+2v-2p-4r=-3 for 0<=p<=e, 0<=r<=v. The inherited trace floor E_A>=7e-10 gives v>=8 or 11 respectively; v<=65-e gives 58 or 56. Thus there are 51+46=97 magnitude histograms before determinant comparisons. All pass exact signed row sum: equivalently p+2r=(e+2v+3)/2; choose p of the correct parity in [0,e] so r lies in [0,v]. For these ranges the right-hand side lies between 0 and e+2v, and every integer in that interval is attained because e>=1. This is not joint modular moment feasibility.

## Additional cap-aware coupled determinant inequality

For the inherited positive spectral pairs a_i>|b_i|, i=1..n=65, set Q_a=sum a_i^2, Q_b=sum b_i^2, U>=max b_i^2. Cauchy gives (sum |b_i|)^2 <= Q_a sum(b_i^2/a_i^2). Also Q_b <= sqrt(U) sum |b_i|. Combining,
sum(b_i^2/a_i^2) >= Q_b^2/(U Q_a).
The factors 1-b_i^2/a_i^2 are strictly positive, so their product is bounded by the nth power of their arithmetic mean. Consequently, if Q_b^2>=n U Q_a, positivity is impossible; otherwise
N = prod(a_i^2-b_i^2) <= prod(a_i)^2 * (1-Q_b^2/(n U Q_a))^n.
This uses the actual exact energy and the already qualified cap, rather than a single-factor bound 1-Q_b/Q_a. Use q4=4Q_b=917e, qa4=4Q_a=131(18+E_A), cap4=4U (1256 or 2122). The rational factor is ((n cap4 qa4-q4^2)/(n cap4 qa4))^n. Bound prod(a_i)^2 by the inherited variance comparator with the same downward-root enclosure and multiply the cleared integer sides by the respective nth powers. Reject only strict norm contradictions or impossible strict positivity, retain equality. No assumption that the variance and cap optima are attained together. The new cut is an intersection, not a replacement of the earlier cuts. For n=2, a=(2,2), b=(1,1), this bound is exactly N=9, so comparison to 9 retains equality and comparison to 10 excludes; doubling the cap retains equality. Infeasible ratio-sum >=n control also included.

Frozen deterministic treatment: reproduce old 386/442 histogram survivors from the existing full u-domain, then intersect u=0 with exact signed row sum (independent reachable-set DP vs direct p,q,r enumeration), scalar Newton floor, exact inherited variance and paired-ratio, and new cap-aware cut; preserve all survivors. Existing cap comparator must still return no full energy cut. No RNG/seed needed. No solver or geometry dispatch.

## Executed exact results

| e | old retained | u=0 after trace floor | exact sum | variance first cut | ratio first cut | new Cauchy first cut | retained |
|---|---:|---:|---:|---:|---:|---:|---:|
|7|386|51|51|0|1|1|49|
|9|442|46|46|0|0|1|45|
|total|828|97|97|0|1|2|94|

The 97 log rows cover each v exactly once from 8..58 or 11..56. The three rejected rows: e=7 v=57 EA=235 D=51 (new Cauchy); e=7 v=58 EA=239 D=52 (old ratio); e=9 v=56 EA=233 D=47 (new Cauchy). All other v values survive these tests, precisely e=7 v=8..56 and e=9 v=11..55. The exact reduction of the previous relaxed histogram set is 734/828 (88.6473%); the new inequality itself cuts two additional histograms beyond 96 survivors of the prior inequalities under u=0. No full energy or branch cut. Remaining real energy ceilings 231 and 229. Histograms are not actual coefficient vectors, lattice minima or ppav witnesses.

## Reproduction and evidence

- [Rust](2026-12-20-jacobian-unsaturated-histogram.rs) blob 54124b1e4b051831db33df743f543531a58a8860, commit 7ad464fc75b903a523a45270e4c6fb2850cb589f.
- Workflow .github/workflows/jacobian-unsaturated-histogram.yml blob 4455ffdbce3d4ce5a08656d87c7b9c3bbaf85d25, execution head e1c7e197e0c33610ef4eead389cba91795215630.
- [Run 50688890802](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50688890802), job 156411253605, terminal success. Rust 1.85.1 (4eb161250 2025-03-15), Ubuntu 24.04. Commands: rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-20-jacobian-unsaturated-histogram.rs -o "$RUNNER_TEMP/histogram-check"; binary --test-threads=1 --nocapture unsaturated_. Both separately ulimit -v 524288 and timeout 90s. 2/2 selected tests passed, six inherited filtered, no failure/censor, harness 0.12s (not a benchmark). Seven pinned blob and SHA256 checks reverified; all case rows and terminal summaries inspected.
- [Artifact 17391636669](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50688890802/artifacts/17391636669), 2601 bytes; service and upload digest agree SHA256 f1b19da21fde44d6e5942839cc3bf7c001f6f4e473d99d409c765d9386aff3c9. ZIP contents not independently inspected.

## Disposition and next obligation

426/585 conditional, 159 unresolved, zero solver-certified unchanged. No independent scientific review, aggregate CI, target geometry, external solver or actual ppav verdict. Next use the surviving unsaturated support domain (94 histograms) and actual even real moments together with odd imaginary moments, via a bounded split-polynomial feasibility certificate or a proof on the real support; do not rerun the finished scalar histogram sweep. Retain all untested exact roots and unchanged ICU/exact-reader/root/VIPR gates. General realization open. Both PRs remain drafts.

Run report: GPT-6.2; exact served build, thinking level, provider session ID and worker cap unknown; no delegation/effort override available, peak one coordinator and one hosted job. Run hash not recomputed. No merge requested.
