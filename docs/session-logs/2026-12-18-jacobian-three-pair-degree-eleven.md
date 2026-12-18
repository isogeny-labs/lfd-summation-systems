# LFD-ECC2K130-JACOBIAN — degree-eleven three-pair filter: two surviving necessary tuples

2026-12-18 UTC. Conditional on inherited full original-E geometric Hom lattice, polarization trace, inert residue and ramified moment certificates. This run does **not** close the three-pair stratum at d=11.

## Preflight and frozen contract

Main base c480975d7b83d30c0636dcdfb4b0f159aafed122; #165/#168/#173 merged, #523 sole matching open draft at bb5317c9323f86efc4b585081ef06aedbf87f311. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 on main; scoped docs/session-logs/.github/workflows AGENTS lookups 404. Read current canonical main and branch, ACTIVE, goal_brief, prior degree-ten receipt and source, workflow, full Hom proof and inherited filter. Research claim 3030e8dbc37e6c586fdfc3be0cea3eed016ead62; workspace #432 prior head e0ce2424b08fe1a02c0c74c3cab5febb64d9704a, claim f671aa3013104deb8b15a895ea7027e23271c5a7. Read workspace branch/main AGENTS and index; current main has research-campaign guidance, independent worker interfaces not exposed. KB README read; exact lead search in research-kb/knowledge returned no results; atlas search in crypto-autoresearcher returned adjacent records only; live MCP services unavailable, no novelty assertion. Public prior-art search returned Howe et al., https://ewhowe.com/papers/paper29.html (genus two, not target decision). Local Git ls-remote failed DNS, rustc/cargo/gh not on PATH. Connected isolated branches used.

No change to coefficients, exact row-sum, inert residue, moment, spectral or hit bounds. Completing the square gives B=0 count 20, B=1..8 counts 22,21,20,19,18,15,12,5; B>=9 impossible. Thus 284 rows per shift, 18460 total, 2080*284^2=167764480 pairs. Single-shift largest shard 64*284^2=5161984; two-shift shard 127*284^2=10243312 exceeds 8M. All shifts retained. 8M pairs/shard, 100000 hits/shard and degree, 512 MiB execution, 120s compile/execution, five-minute job unchanged. Deterministic, no RNG. Four-shift brute/unsharded/sharded matched control and exhaustive degree-eleven necessary filter. Source commit 64d0041cad144ede7919619ec5c9e04c5d48b055 blob de0892edb44ad7f2039acadba07bc15f54411645; workflow commit 7247086c4fca27cfcc6426d4462173ede8e2a62b blob 7c50762030a79ad6c56c7fefe2706b44c8c58cbc; inherited hashes checked by workflow.

    rustc +1.85.1 --edition=2021 -O --test docs/session-logs/2026-12-18-jacobian-three-pair-degree-eleven.rs -o /tmp/jacobian-three-pair-check
    (ulimit -v 524288; timeout 120s /tmp/jacobian-three-pair-check --test-threads=1 --nocapture eleven_pair_)

## Executed receipt

[Run 50248421851](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50248421851), job 154977620733 completed success. Rust 1.85.1 (4eb161250), 2 new tests passed, 8 inherited filtered, 13.60s test time (not isolated benchmark). All 65 shards present, 65254 unique necessary tuples, 710 even ramified valuation, 64542 certified negative, 2 positive, zero real/uncertain/censored. Read 22333150 log characters; 64544 spectral interval records include exactly two positive records, retained below. Least-shift hit histogram 1:2121, 2:28034, 3:650, 4:14187, 5:138, 6:7640, 7:64, 8:5792, 9:38, 10:6590, rest zero. Artifact 17204906356 (2267559 bytes), digest 7aaf07af199bd693cfc84c791b73128c687cb4abb7265c5502f9c863d48d953f matches service and log; ZIP bytes not independently inspected.

## Positive necessary tuples (retain, do not promote)

The tuples below use (j,A,B), g_j=A+B*alpha. Both pass exact trace, coefficient and inert residue tests, ramified moment order 1 and certified all-root positivity. Minimum lower-bound interval returned by checker (scaled integer units):

| tuple | valuation at 131 | root | interval lo | interval hi |
|---|---:|---:|---:|---:|
| (4,-2,0);(6,-3,-2);(10,-1,1) | 1 | 91 | 4405805942899 | 4405805947465 |
| (4,-2,1);(10,0,1);(16,-3,-1) | 1 | 25 | 72870343390571 | 72870343395484 |

Both have row sum zero: traces (-4,-4,-3) and (-5,-1,-5). Their first imaginary moments are -2 and -12 respectively, nonzero mod 131. Exact next discriminator is valuation at the authenticated inert prime above ell=146505763881528721 (odd positive required, not merely modular zero), followed by integral ideal M0, parity at all fixed primes and class allocation [M]=[P] from the full-Hom certificate, if retained. A lift of the residue zeta and alpha must use sufficient precision and verified polynomial/conjugation identities, with matched valuation controls; no result inferred from mod ell alone. Any surviving ideal witness still requires direct exact H and fractional membership. These two candidates are not actual homomorphisms or Jacobian obstructions. Conditional closure of exactly-three-pair d=3..10 remains; d=11 now has two explicitly identified necessary candidates, and higher supports remain open. No target H evaluation, ppav rejection, independent review or aggregate CI. No general realization verdict or standing change.

## Run report

Model GPT-6.2, exact build/thinking/provider session/cap unknown, run hash rh1-ff81d94ea8f923bf (unknown version/effort convention from previous run, not recomputed). No delegation/override exposed, peak one coordinator and one hosted qualification job. No other lead changed. Execution head 7247086c4fca27cfcc6426d4462173ede8e2a62b. No merge requested; keep draft.
