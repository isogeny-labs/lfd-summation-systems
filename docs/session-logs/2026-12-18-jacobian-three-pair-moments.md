# LFD-ECC2K130-JACOBIAN — uniform ramified moment test and bounded three-pair closure

2026-12-17 local / 2026-12-18 UTC. Conditional on the inherited full original-E Hom lattice, trace form and local certificates. New exact local valuation test for every nonreal short Fourier tuple, and a completed exactly-three-pair stratum for d=3..5 only. No full minimum or Jacobian verdict.

## Sources and ownership

Research #165/#168/#173 merged; #523 sole matching open draft, head 507b8a39ae75343ed22a07f41d103e974254e941 at preflight, reviews empty, bounded claim 1f17986b259f5d199820b93c216109a8ee33b42b. Default main read (AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; ACTIVE 6a94f0053c58e8eff628fa31c28f3db9ca0da567; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd); scoped docs and session-logs AGENTS 404. Canonical branch prior blob b726da360f117eaaaba873fbe5264ff2e741b834, full Hom proof 5b8ad2ad254407ace737a6a734fc74794e21a9f5, two-pair filter 035d16d691baa7a48bfd17567bdb4bf48b52236b and closure b66ef6c9af230cef2394f3ab379e725137911b61 read. No duplicate/reopened stratum. Workspace #432 open draft c8dea2eaeabdcbf80ecb36522a54cfd8feb86f54, bounded claim 6442291df3abd9dffa3beefce2fbbd9c0fdfe770, root AGENTS f424667ae419767404f759858daeb9c525eabc59, scoped docs/results AGENTS 404; index read on live main and branch. Workspace search returned prior custody record docs/notes/scheduled-research-pr-delivery-20261201/jacobian-recovery.md and stale Dec-12 lead stack assessment; neither establishes a new realization. KB/knowledge READMEs read, lead-atlas README 404, no dedicated KB/atlas service exposed; public prior-art search on sparse cyclotomic forms and root multiplicity done, no new theorem imported. Local git ls-remote returned Could not resolve host: github.com, rustc/cargo/gh absent on PATH. Connected isolated branches used, no local worktree.

## Exact uniform valuation theorem

Use the inherited notation R=Z[alpha], alpha^2+alpha+2=0, z=zeta_131, t=z-1, unique P=P_131 in K=Q(alpha,z), v_P(t)=1 and v_P(131)=130, with R unramified at 131. The fixed-by-conjugation P and v_P(b)=1 are inherited; actual short vector requires v_P(xi)=1+2v_P(v), odd even for fractional T=P_split^(-1). Let
    F(X)=d+sum_{j=1}^{65}(g_j X^(-j)+bar(g_j) X^j), g_j=A_j+B_j alpha,
    xi=F(z), r_j=Tr(g_j)=2A_j-B_j, d+sum r_j=0.
All coefficients in R and |B_j|<=8 for d<=11. For k>=1 define scalar moments mod 131:
    M_k=sum j^k B_j       if k odd,
    M_k=sum j^k r_j       if k even.
Let m=count of B_j nonzero. For m>0, the first nonzero M_k in 1..2m-1 exists and its index equals the EXACT v_P(xi). Proof: the Euler derivative (X d/dX)^k F evaluated at X=1 is sum j^k(bar(g_j)+(-1)^k g_j). For odd k this equals -(1+2alpha) M_k, for even k equals M_k, in the residue field. The multiplier is a unit since (1+2alpha)^2=-7. The Euler derivatives are triangular in ordinary derivatives with unit diagonal at 1, and k! is a unit for k<=129; equivalently use the triangular truncated exp substitution. Thus the first nonzero moment is exactly the first nonzero Taylor coefficient of F(1+t) modulo 131. Every earlier coefficient is divisible by 131 in R and contributes order >=130; the first nonzero coefficient has valuation zero. Higher powers of t cannot cancel it. This proves the valuation provided k<130. To prove termination, if the first m odd moments vanished, the linear system with entries j*(j^2)^i, i=0..m-1, on the nonzero B_j would have zero right side and invertible matrix: j are nonzero and their squares distinct mod 131 for 1..65. This is a Vandermonde determinant times the product of j. Contradiction. Therefore k<=2m-1<=129, as required. This handles every nonreal short tuple, not just sparse support or integral columns. Entirely real tuples remain excluded by the prior even-valuation proof; m=0 is not a moment-order result.

For exactly three pairs the allowed odd values are 1,3,5. A derivative-zero case is not automatically rejected: compute the earlier even moments too. This removes the previous ambiguous derivative-zero follow-up at P_131. It does not settle the inert ell valuation, total positivity or the ideal allocation; no false positive is promoted to a witness.

## Frozen new bounded computation

Exactly three nonzero conjugate pairs with 1<=j<k<l<=65, d=3,4,5; same coefficient bounds, strict norm, row sum and inert ell=146505763881528721 collision as predecessor. No split-263 zero test; no normalization of shift by a Galois action. Index single rows by (trace,residue) in BTreeMap, stream ordered first two rows and look up the complementary key for the third. Each admissible triple appears exactly once: the first two in increasing shift order are uniquely determined, and the third has larger shift. Production rows sorted by shift from predecessor. Memory linear in rows plus capped hits, not a quadratic pair table. At d=5 at most binom(3770,2)<8 million pairs. Limit 8 million pair iterations and 100000 hits per degree; exceeding is censor/failure, not absence. New scope d=3..5 deliberately bounds cost; d=6..11 not tested here. For each necessary hit reject real or exact even moment order, then apply the unchanged rigorous integer interval trigonometric enclosure to all nontrivial roots, retaining uncertainty. All three checks are necessary for a genuine vector. No floating sign decisions, no RNG/seed stream, no target theta or paid-cluster dispatch. Matched controls: previous degree-five even valuation, order-one and order-three controls (j=1,2; B=2,-1, traces=-4,1; M1=M2=0, M3=-6), all-real sentinel, synthetic complementary-key join with wrong residue/trace and same shift, direct triple product on actual d=3 rows of first 3 shifts. Predecessor tests are compiled but filtered out in this new run.

Source 2354dfdf05943ce69a059440142332154f1c2530 blob 64acc96db59e94a7e31885e4575b453b72723e73; workflow c57d3c3dd6eb48ff507cf111593fbd9dfc6f189a blob e97f3fd41180a9d3695a1c21c21b8b5ccaea006e. Pins: full Hom 5b8ad2ad254407ace737a6a734fc74794e21a9f5, filter 3e66b47f72d8d2d480a822b5a49765dbfef76a27, spectrum ad1843286eab2f1a6c8e31e2218a94c4ccccacc3; Rust 1.85.1, checkout/artifact pinned; one five-minute job, 120s compile, 120s execute, 512 MiB execution address space.
    rustc +1.85.1 --edition=2021 -O --test docs/session-logs/2026-12-18-jacobian-three-pair-moments.rs -o /tmp/jacobian-three-pair-check
    (ulimit -v 524288; timeout 120s /tmp/jacobian-three-pair-check --test-threads=1 --nocapture three_pair_)

## Executed receipt

Hosted run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50203053089 job 154828802017 success. Source pins checked, Rust 1.85.1 (4eb161250), 3/3 new tests passed; five inherited tests filtered out. Test time 0.35s (not isolated benchmark). Counts:

|d|rows|streamed pairs|necessary triples|real|even|spectral negative|positive|uncertain|
|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|3|1430|1006720|1022|0|12|1010|0|0|
|4|2080|2129920|680|5|9|666|0|0|
|5|3770|6997120|4147|0|64|4083|0|0|
|total|7280|10133760|5849|5|85|5759|0|0|

All 5849 unique tuple log rows counted, status and matching spectral interval upper bounds checked (zero inconsistencies). Nonreal valuation orders 1:5752, 2:85, 3:7; 5 real. Thus conditional closure of exactly-three-pair support d=3..5, zero censors. This is NOT exclusion of every norm d=3..5; higher supports remain open and the d=6..11 three-pair stratum is untested. Artifact 17185605746, 196751 bytes, SHA256 a89cd229ea70bd728ae02034ad745c36262e2c0cf677ffdcdff4f7118e452c54 matches service metadata and upload log, ZIP not independently inspected. No actual target short vector, H computation, ppav rejection, independent scientific reviewer or aggregate CI.

## Next / run report

Extend the three-pair contract to d=6..11 only with explicitly larger bounded streaming caps or per-degree sharding, retain all timeouts and do not re-run completed d=3..5. New exact P_131 moment test should precede spectra at all supports. If sparse search becomes nondiscriminating, return to actual calibrated target geometry under unchanged gates; no claim of general absence. GPT-6.2, served build/effort/session/cap unknown, no exposed override/delegation; peak one coordinator and one hosted control job, zero delegates. Run hash not recomputed. General realization remains open; no standing change, keep draft and no merge requested.
