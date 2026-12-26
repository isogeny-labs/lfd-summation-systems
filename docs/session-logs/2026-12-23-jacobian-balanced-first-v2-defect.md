# LFD-ECC2K130-JACOBIAN — balanced V1 coefficient-order defect and versioned V2 correction

2026-12-23 UTC. **Exact written counterexample to V1's input gate; corrected Rust instrument uncompiled/unexecuted.** Same pinned first normalized support and first lexicographic A, (d,k)=(3,7), E_B=7, v=8,p=2. No new mathematical exclusion or realization.

## Custody and retry decision

Research main b071f987cd338c90c9c701252dc6d975cdb9532a, main AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd read, not executed. Scoped docs/AGENTS.md, docs/session-logs/AGENTS.md and .github/AGENTS.md on draft returned 404. #165/#168/#173 merged; #700 review-held at 4ba4634c743e6ac58c045a732679829e62bcd0cc, untouched. Open PR search: #709 current draft, no newer same-lead successor. Previous head 81d28d66ff077e11531d5f762efc4310417f3268 with released writer; ACTIVE-only claim 94c62870f322ece21263954363db80cdf9bd70c9 before this iteration's instrument. Workspace #876 was draft at bfc6550023c69448e63bca69746acffd9bfc073d, main source records and historical recovery notes located; dedicated KB/atlas tools not exposed, connected search for exact lead in knowledge/research-kb/crypto-autoresearcher returned no hits, not evidence of absence. Fresh public literature search found no applicable new general obstruction; Borodin–May arXiv:2508.16886 remains scoped to hyperelliptic curves. Local git ls-remote could not resolve github.com; rustc/cargo/gh not on PATH. Connected isolated branch, no local checkout.

[Run 50991979690](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50991979690) at c6995cfbf5589021d6b1406d6e2194e6525e92ad still completed/cancelled, single job 157424454461 cancelled, null steps/log URL, zero artifacts, log request 404 BlobNotFound again at 08:28:01Z. Cancellation cause unknown. Main push run 50880275440 pending, runner-policy run 50880275472 cancelled; this is not proof of runner outage. Current runner policy .github/actionlint.yaml and .github/scripts/check_runner_labels.py enforce self-hosted fleet only, default wrx90 or RUNS_ON. No new job, no hosted fallback. V1 must not be retried as a valid scientific instrument even if the runner becomes available, for the independent deterministic input-gate defect below. This does not explain or reclassify the earlier cancellation.

## Exact source reconciliation

Frozen [producer](https://github.com/isogeny-labs/lfd-summation-systems/blob/4ba4634c743e6ac58c045a732679829e62bcd0cc/docs/session-logs/2026-12-21-jacobian-normalized-e7.rs) blob bac6cc13a00a5cbe57ea6f817d88675cca1da6c5, line 6 defines Cubic as constant, linear, quadratic; lines 17–19 evaluate the monic cubic using Horner, lines 148–149 print c[0], c[1], c[2]. Frozen [readback](https://github.com/isogeny-labs/lfd-summation-systems/blob/4ba4634c743e6ac58c045a732679829e62bcd0cc/docs/session-logs/2026-12-21-jacobian-normalized-e7-readback.rs) blob 7cd4d740ba777502273629530d71add5a90249c5 uses the same convention (lines 8–9). The exact CSV blob 4ce349341310fc08bf00005c9bec0467d08f6307 begins support,0,43,69,53:82:94:95:97:116:118. Thus R(Y)=Y^3+69Y^2+43Y+0 and P(X)=X^7+69X^5+43X^3+1. V1 blob df1d8bfcb43c522d6c268092d097142053604606 instead evaluates X^7+43X^3+69X+1 in its first_row_first_a test, interchanging the constant and quadratic coefficients of R. The earlier routing receipt's printed polynomial is incorrect for the same reason; preserve the receipt and supersede that sentence, not the 317-support enumeration.

At r=53, r^2=58, r^3=61, r^5=1, r^7=58 modulo 131. Correct P(53)=58+69+43*61+1=2751=21*131. Incorrect P_V1(53)=58+43*61+69*53+1=6339=48*131+51. Therefore V1 necessarily panics on the first root if its first test reaches that assertion, before building the quartic index. This is an exact source counterexample, not an observed compiled test failure or evidence that any runner command actually started.

## Direct hand controls for V2

All entries in this table are residues modulo 131; the last column is the sum of the three odd-power terms and 1 reduced mod 131.

| r | r^2 | r^3 | r^5 | r^7 | P(r) |
|---:|---:|---:|---:|---:|---:|
|53|58|61|1|58|0|
|82|43|120|51|97|0|
|94|59|44|107|25|0|
|95|117|111|18|10|0|
|97|108|127|92|111|0|
|116|94|31|32|126|0|
|118|38|30|92|90|0|

Column sums of r,r^3,r^5,r^7 are 655,524,393,517, so M1=M3=M5=0 and M7=124. Distinct square set S=[38,43,58,59,94,108,117], A=[38,43]. Direct square/cube residue table for S:

| y | y^2 | y^3 |
|---:|---:|---:|
|38|3|114|
|43|15|121|
|58|89|53|
|59|75|102|
|94|59|44|
|108|5|16|
|117|65|7|

Integer sums 517,311,457 yield K(S)=(124,49,64). K(A)=(81,18,104). Hence t=66K(S)-K(A)=(112,72,59). Independent algebraic consistency check within this coordinator: Newton for P gives M2=-2*69=-138, M4=-69*M2-4*43, M6=-69*M4-43*M2, giving the same residues 124,49,64. Direct target equation 2K(A)-K(S)+2t=(262,131,262) = 0 mod131. Negative control t+(1,0,0) changes the first component by 2 and fails. All hand arithmetic, not new scientific code execution; no actual off-support U,V witness or exhaustion.

## Versioned repair, unchanged treatment

[V2 Rust](2026-12-23-jacobian-balanced-first-v2.rs) commit 4d57db83c7111df6fd73845eaa60fd195a42a820, blob ec5fa218734a02a6fc7af8ae726b461092524a30; V1 and its workflow remain immutable. V2 parses the first literal row's three coefficients in producer order and uses monic cubic Horner evaluation; adds the explicit r=53 positive/reversed negative controls, pins sorted S,A, both moment keys and target, keeps the seven-root and odd-moment checks. All original matched controls, 424270 quartic enumeration, pairwise-disjoint bucket audit, <=5 probes per query, direct integer histogram and moment verification, terminal coverage remain in source. This is an instrument repair, not a new treatment. Source inspection and direct hand arithmetic only; no compilation, Rust tests or hosted run. Do not edit old workflow to retroactively change its pins or count its cancelled run as V2. Next: establish permitted self-hosted availability, create a separately versioned V2 workflow with new source pin and unchanged CSV/proof pins, exact Rust 1.85.1 and 512 MiB/90s per process, 10-minute job cap; verify source/commands and two tests, then accept a directly replayed witness or full exhaustion only for this first A. No RNG, timing claims, scope expansion or new execution.

## Standing and run report

94 relaxed histograms, 426/585 conditional exclusions, 159 unresolved, zero solver-certified unchanged. General genus-130 Jacobian realization, independent review, actual geometry, labeled-lift, ICU/exact-reader/root/VIPR and aggregate CI remain open. No merge requested. GPT-6.2; exact build, effort, provider session and concurrency cap unknown/not exposed, no delegate or override control; one coordinator, zero delegated workers and zero new jobs. Run hash prior unknown-field convention rh1-ff81d94ea8f923bf (not recomputed here). Checks actually performed: live source/PR/job/artifact/log lookups, producer/readback coefficient order, hand seven-root/moment/target/reversed and mutation controls, source-text versioning, no Rust tests. Release bounded writer after publication. Workspace results follow-up required.
