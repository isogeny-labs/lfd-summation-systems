# LFD-ECC2K130-JACOBIAN — coupled energy weighted tangent certificate

2026-12-26 UTC. Written conditional obstruction in the existing (d,e)=(3,7) Gram model. Not a general Jacobian theorem, target execution or independent review.

## Custody and selection

Main 0002a4a47eae4558e3044dd03a4c3c40015ce661, canonical main blob b5955a0ad954aa779c1f8ed5f5e22b08d1887f40; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 on main and branch, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, docs and session-logs scoped AGENTS 404. #165/#168/#173 merged, same-lead open search identifies #722 as current draft; released prior head 3acacf07810953c37c03dd6a2fd8b1d6a6e6c189; ACTIVE-only claim 7f0064f1e64d81bfcd9a4a5cf5bbfd6c64a67908. Workspace #936 open draft 286f396696eac66dabcc06fa217bc1a528bd853a; authoritative record e8385abbd01569d668b85bfc11cc230a9febfa03. Research-kb README 26c5d3324bb74cab6fbbeededd67dc01d6363104 read, exact lead PR search empty; knowledge/crypto-autoresearcher exact file search empty; standalone lead-atlas repo 404, dedicated catalog interface unavailable. Public search found adjacent lab material and generic relative-entropy results, not an applicable new proof. Local git ls-remote DNS failed; rustc/gh not on PATH. Remote isolated branch used, no local worktree. Frozen panel run 51890774316 job 160431446906 queued, zero artifacts at both checks, no duplicate dispatch.

Inherit paired affinity hypotheses (2026-12-24-jacobian-paired-norm-affinity-gap.md blob 5a48e3e1f0817f719c2ee65a3e4a24e68f0dd157), entropy definitions blob 802525a2dc59423e0bd35dc63892c58d73946a74, scalar relaxation boundary blob 71ba70828a3fcca364f93db30afc61eac78fcb99. The previous scalar witness at M=1034 precludes improving the 1026 cutoff using universal KL inequalities alone. Test a different constraint: retain the coordinatewise pairing and exact energy, rather than only the marginal L1 triangle bound.

## Proof

Use m=65, T=393/2, c_i=|b_i|, 0<=c_i<=7 sqrt(7)<19, Q=sum c_i^2=6419/4, L=sum c_i, x_i=a_i+c_i>0, y_i=a_i-c_i>0, sum a_i=T. Thus x_i-y_i=2c_i, sum y_i=V=T-L, N=prod x_i y_i. Assume inherited necessary N>=ell*131^7, ell=146505763881528721. No integrality of individual a_i is needed.

Let w_i=c_i/19 in [0,1], W=sum w_i=L/19. The coordinatewise pairing now gives the two exact weighted differences

    sum w_i*(x_i-y_i)=2Q/19,
    sum (1-w_i)*(x_i-y_i)=2(L-Q/19).

Use log z <= log z0 + z/z0 - 1 (positive z,z0), independently for both x and y. Choose rational tangent references (X_H,Y_H)=(24,2/3), (X_L,Y_L)=(3,24/29). Their reciprocal sums coincide:

    1/X_H+1/Y_H=1/X_L+1/Y_L=lambda=37/24.

Weight the high reference inequality by w_i and the low reference by 1-w_i, sum over i. Rewriting x_i=(x_i-y_i)+y_i cancels the unknown weighted y split, leaving

    log N <= F(L)
    F(L)=(L/19)log 16+(65-L/19)log(72/29)
         + (37/24)(T-L) + (2Q/19)/24
         + 2(L-Q/19)/3 - 130.

All terms are exact. This argument is valid even when some w_i vanish or equal one; no division by group weights, no numerical minimizer, no assumption on correlation of the two marginal probability distributions. It retains Q through the paired weighted difference. The elementary tangent inequality is not a novelty claim.

F is strictly decreasing since F'=log(16*29/72)/19-37/24+2/3 < 2/19-37/24+2/3 <0. For the log comparison, 16*29/72<7<exp(2), the last strict inequality follows from the first five Taylor terms summing to 7.

At L=141, W=141/19 and 65-W=1094/19. The nonlogarithmic term is

    E = 4107/48 + 6419/912 + 4297/114 -130 = 268/912,

so 19E<6. Since exp(1)<3 (factorial series, 1/k!<=1/2^(k-1) for k>=2 and strict for k>=3),

    N^19 <= exp(19F(141)) < 16^141*(72/29)^1094*729
         < (621/200)^1235.

The final comparison is exactly
    16^141*72^1094*729*200^1235 < 621^1235*29^1094.
Also 621^65 < ell*131^7*200^65, so N<(621/200)^65<ell*131^7, contradiction. Therefore **every L>=141 is excluded under the inherited coupled Gram hypotheses**.

Inherited Holder L^2>=41203561/(2M) implies L>141 for M<=1034 because 41203561>2068*141^2. This advances the sufficient fourth-moment cutoff 1026 to 1034 (one admissible residue, occurrence unmeasured). M=1042 is not excluded by this Holder endpoint alone (41203561<2084*141^2). On M>1034 the inherited sixth-moment minorant yields the safe sufficient overlay predicate 1034*(7M^2+14S)^2>=64*M^5. No frozen classifier edited.

The previous scalar counterexample had L=3529/25>141 and N>(311/100)^65>(621/200)^65. Thus no alignment of those marginals can meet all the coupled premises (exact energy, coordinate pairing and cap) simultaneously. This does not retract its valid scalar-relaxation limitation, and does not prove that arbitrary other marginals at M=1042 survive.

## Validation and controls

Same-coordinator exact rational/integer cross-products: 10/10 assertions passed (cap, Holder endpoint, next-residue nonreach, slope, logarithm ratio, exact Taylor sum at 2, positive E, exponent bound, 19th-power comparison and norm comparison). Direct algebra checks reciprocal sums both 37/24 and weighted difference identity; weights 0 and 1 valid without division. Matched symbolic equality control for the general tangent inequality: x_i=y_i=z>0, c_i=0, choose X_L=Y_L=z and high references with equal reciprocal sum, so the formula gives exactly m log(z^2); no uniform entropy decrement is asserted absent the target Q. The prior scalar feasible point is a negative control for loss of pairing. No scientific Rust computation, RNG, independent reviewer, dispatch or frozen changes. Arithmetic checks only, no scientific measurements.

## Open threads / Run report

Standing unchanged: 28/317 written conditional supports,3640/41210 signed lifts,426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified full branches. Next verify terminal original panel and all 28 predictions, separately qualify a versioned coupled-energy overlay under the unchanged self-hosted Rust 1.85.1/512 MiB/90s caps, and independently review the Gram/Holder premises and tangent inequality. Consider a tighter cap or additional weighted moments only if the frozen data warrant it. General realization, aggregate CI and official workspace regeneration open. GPT-6.2, exact build/effort/session/cap unknown, one coordinator zero delegates, one queued external job; no exposed effort or concurrency override. Run hash not recomputed. Keep draft; release writer.
