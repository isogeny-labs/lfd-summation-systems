# LFD-ECC2K130-JACOBIAN — dual exact normalized e=7 enumeration

2026-12-21 UTC. Conditional original-E exact minimum (d,k)=(3,7), unsaturated E_B=7 only. Implementation published, **uncompiled and unexecuted**. No count, exclusion, or solver verdict from this run.

## Custody and scope
Live default branch main commit 60fbe6a50e27a9b926e233ae11455a60ae3cf529, canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc. #165/#168/#173/#523 merged; exact-lead search identifies #700 open draft at 6e41753d90d3b286731af19406c1bf5cdd635070, successor branch research/jacobian-moment-offset-20261220. AGENTS.md 16dce767a08cc83c1157f1f9f2465051ba118615 on main and branch; scoped docs/AGENTS.md and docs/session-logs/AGENTS.md 404. Read goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd, not run (no checkout). Current #700 ACTIVE f78de8fe3bc5423f027b1ec130cff7c0f9624954 indicated bounded writer released; tracking-only claim 9d0f5e3fba5f9f2289cbafd5da41ac2e1a36ad7d. Workspace #432 open draft at 337c1808ec4342757f78ed36c008c1de46ba9da2; claim e6d9da5cbb1f8383cbf28517381d40154114a637. Historical older claims not taken over. Latest PR report and canonical checkpoint agree, no unpublished prior artifact identified. Dedicated research-KB/atlas tools not exposed; connected search in research-kb/crypto-autoresearcher returned no exact lead hits, historical workspace survey docs/notes/ic-lead-stack-rank-20261212/inputs/hist_ecc2k130.md.txt blob f333372088d5594863730105a074b84431d4ebb9 read. Public finite-field split-polynomial background https://fredrikj.net/fdoc/html/algorithms/polynomials/root-finding.html checked; no imported new target theorem. Local Git ls-remote failed "Could not resolve host: github.com"; rustc, cargo, gh absent on PATH. Connected branch is isolated, no local worktree. No shared Conductor lease invented.

## New independent enumeration identity
In F_131, every normalized signed support has P(X)=X R(X^2)+1, R(Y)=Y^3+bY^2+aY+c. The inherited criterion is H(Y)=Y R(Y)^2-1 divides Y^65-1. The previously proposed interpolation arm visits 8*C(65,3)=349440 signed triples. A passing cubic is visited exactly C(7,3)=35 times.

A second complete enumeration avoids interpolation and polynomial division. Fix (b,a). For each j=1..65, y=j^2, put z=y^3+b*y^2+a*y. Increment two distinct histogram entries indexed by c=-z-1/j and c=-z+1/j modulo 131. The signed-root equation (±j) R(y)+1=0 holds for exactly the corresponding entry. The two entries differ by 2/j != 0. Distinct j have distinct squares. Thus the count at c is exactly the number of distinct signed roots of P, and cannot exceed its degree seven. A count of seven is equivalent to a passing H, with no zero or opposite roots. This proves exhaustive coverage of all 131^3=2248091 normalized cubics without scanning all 65 squares for each cubic.

The coefficient arm has exactly 131^2*130=2230930 histogram increments and 131^3=2248091 counter inspections, before survivor controls. The triple arm has 349440*65=22713600 square evaluations plus interpolation, before controls. These are static operation counts, not measured performance, and do not compare identical primitive operations. Both methods enumerate the same mathematical set via different algorithms; shared finite-field arithmetic remains a common-mode risk. Require exact equality of the entire sets (not only counts); require 35 preimages per passing cubic and check each passing polynomial by direct evaluation at all 130 signed nonzero residues, distinct squares, M1=M3=M5=0 and M7=-7 mod131, and independent polynomial long division. There is no positivity, real-sign, norm, collision, minimum or Jacobian sufficiency claim.

## Frozen source and acceptance
Source docs/session-logs/2026-12-21-jacobian-normalized-e7.rs, commit 623e098674f7fbc29851abb59b0aa1a6ecae483f, Git blob bac6cc13a00a5cbe57ea6f817d88675cca1da6c5. Prior proof docs/session-logs/2026-12-20-jacobian-normalized-support-recovery.md blob 566b56530e08096b95e2db362ccb69eba73b5b0b; unsaturated receipt docs/session-logs/2026-12-20-jacobian-unsaturated-histogram-receipt.md blob ef28dee21425b80abff434bd5a53b7f2fb5877d4; frozen coverage manifest docs/session-logs/2026-12-18-jacobian-discriminant-coverage.txt blob 8cc993ce2c351463618fc3d8b29c4f59a0851bdd. All four retrieved at the source commit and identities checked. No frozen original contract changed. No seed manifest needed (deterministic, no RNG).

Execute only in an authorized, suitably isolated environment with Rust 1.85.1 and unchanged 524288 KiB virtual memory/90 s per build and run. Main #704 merged, runner guard blob 982b1aa699e31685012f93b7929b672820f9324e; GitHub-hosted runner labels forbidden, self-hosted fleet default wrx90 or configured RUNS_ON. No new workflow or dispatch created here; no verified local Rust or self-hosted execution access through available connector. Do not reuse prior hosted workflow. On allowed checkout pin the above blobs with git hash-object, record git rev-parse HEAD, rustc +1.85.1 --version --verbose and SHA256 input/binary/log digests. Commands (from repo root; use fresh private temp dir):

    src=docs/session-logs/2026-12-21-jacobian-normalized-e7.rs
    out=$(mktemp -d)
    status=0
    (ulimit -v 524288; timeout 90s rustc +1.85.1 --edition=2021 --test -O "$src" -o "$out/check") >"$out/build.log" 2>&1 || status=$?
    printf '%s\n' "$status" >"$out/build.status"
    test "$status" = 0 || exit "$status"
    sha256sum "$out/check" >"$out/binary.sha256"
    status=0
    (ulimit -v 524288; timeout 90s "$out/check" --test-threads=1 --nocapture) >"$out/run.log" 2>&1 || status=$?
    printf '%s\n' "$status" >"$out/run.status"
    sha256sum "$out/"*.log >"$out/logs.sha256"
    test "$status" = 0 || exit "$status"

Preserve all artifacts/statuses including nonzero status or timeout. Accept only after both tests pass, exact sets agree, all per-survivor assertions pass, and terminal complete row is present. Every output support row has ordered cubic coefficients and ordered signed residues; verify independently before feeding later real-completion work. If incomplete, no measured count or zero-censor claim; report censored/failed treatment, never infer exclusion. Controls in source: inverse table, inherited interpolation fixture [37,82,10], square-domain positive roots 1 and 4; repeated root, zero root and nonsquare 2 negatives; direct signed-root/square-count comparison on interpolation fixture. Hand reasoning: 2 is nonsquare as 131=3 mod8; distinct square indices and signed contributions as above, both arms exact mathematically. Source tests not run, no independent review, no aggregate CI, no timing. Static source review only.

## Disposition and open threads
Unchanged 94 relaxed histograms, 426/585 conditional,159 unresolved,0 solver-certified. E_B=9 untouched. The e=7 count remains unknown (prior upper bound 9984). Next: run pinned two-arm checker on permitted self-hosted/local Rust with frozen caps, verify complete output and exact set equality independently; if actual survivors exist, use exact real-sign completion on admissibly bounded off-support assignments or stronger necessary real-support conditions. ICU/exact-reader/root/VIPR gates unchanged. General genus-130 realization open.

## Run report
GPT-6.2; exact served build, effort, session identifier and runtime concurrency cap unknown; no delegate or effort override tool exposed, peak one coordinator, zero delegates and zero experiment jobs. Run hash not recomputed. Deterministic Rust source and combinatorial proof published for qualification, not executed. No target solve, RNG or geometry. Both drafts remain open, no merge requested.
