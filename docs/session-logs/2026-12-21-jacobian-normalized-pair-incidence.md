# LFD-ECC2K130-JACOBIAN — normalized e=7 pair-incidence certificate

2026-12-21 UTC. Conditional original-E exact minimum (d,k)=(3,7), unsaturated E_B=7 only. Written finite-field obstruction and static audit, not a Rust execution or general Jacobian verdict.

## Custody, ownership, and blocked execution

Live main 60fbe6a50e27a9b926e233ae11455a60ae3cf529, main canonical blob 2d227a130c9ef81da13cd161a0bcf926fd242adc, main ACTIVE e784ae17033a861284440fd4ee3554cc56c18ad6. #165/#168/#173 merged (administrative recovery), #523 merged (scientific continuation), exact-lead search identifies #700 open draft at f584ecb0e77cdc610141b06302c3fb8cd98bd745. No reviews or review threads; latest checkpoint and PR report agree. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 on main and branch; docs/AGENTS and docs/session-logs/AGENTS 404; tools/goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd read, not run (no checkout). Released exact-lead ACTIVE fe28c3250339ea4ed82211b73ea401f244b4bb32; tracking-only claim b3055c4d67d685f0bc717d053c7027a61cc02791. Workspace main 0a2ece58e0f152ea542a355cd1f482e16caccd82, #432 open draft at 668dc4c5aac3051b0a9b2b4318f45edbbcd81d4d, claim 716e8117e14a75238da46d20374923ed96f67dcb. Workspace AGENTS f424667ae419767404f759858daeb9c525eabc59, ROUTER 60de984b7fbd18fef83409ebda94f9564abc01e4, scoped results AGENTS 404; main index a85c307b3b5e4614f3f73c0d6779b901ef9e69f3, branch index da8ab9d1f124ac7197a9e95acf2ebab1d8b9535b. Dedicated KB/atlas services not exposed; exact-lead file searches in research-kb and crypto-autoresearcher empty (not absence proof); historical survey f333372088d5594863730105a074b84431d4ebb9 read. Public search surfaced related crypto research but no new same-lead source. No recovered unpublished result. Isolated connected branch, not a local worktree.

Local git ls-remote failed "Could not resolve host: github.com"; rustc/cargo/rustup/gh absent on PATH, no rustc found under /usr /opt /home/oai /root or cached compiler found. #704 merged; GitHub-hosted runner labels prohibited. No self-hosted execution or dispatch capability verified; no new workflow dispatched, no scientific program executed. Keep the frozen source and qualification contract; do not substitute JavaScript or Python computation for Rust.

## 1. Exact packing lemma: every signed pair occurs in at most 24 normalized supports

In F_131 let F be the family of seven-element signed nonzero supports S with no opposite pair, M_1=M_3=M_5=0 and M_7=-7. By the inherited Newton normalization, P_S(X)=X R_S(X^2)+1, R_S monic cubic. Three roots with distinct squares determine R_S uniquely (subtract the monic cubic and interpolate). Therefore distinct supports intersect in at most two signed residues. This assertion is about signed points, not just squares: two supports can have different signs on the same square.

Fix distinct r,s != 0 with r+s != 0. Each support containing both uses five further elements in U=F_131^* minus {r,-r,s,-s}. Distinct such supports have disjoint five-element remainders by the preceding interpolation uniqueness. |U|=126, so the number m of supports containing the pair is <=25. Suppose m=25. Exactly one residue x of U is left uncovered. For j=1,3,5, the sum of j-th powers on U is zero since U is stable under negation. Each remainder has j-th moment -(r^j+s^j). Consequently x^j=25(r^j+s^j) for all three j.

Put A=r+s, B=rs; both nonzero. The j=1 equality gives x=25A. Use r^3+s^3=A^3-3AB. Dividing the j=3 equality by 25A B gives

    (25^2-1) w + 3 = 0,   w=A^2/B.

Over F_131, 25^2-1=100 and 100*38=1, so w=17. The j=5 equality, using r^5+s^5=A^5-5A^3 B+5AB^2 and dividing by 25A B^2, requires

    (25^4-1) w^2 + 5w - 5 = 0.

But 25^4=114, w^2=27, and 113*27+85-5=3131=118 mod 131, not zero. Contradiction. Thus every eligible pair occurs at most 24 times. The use of both preceding odd moments is essential to this argument; do not apply it to a relaxed M1-only support generator.

There are exactly 130*128/2=8320 unordered eligible signed pairs. Each support contributes binom(7,2)=21 pairs. Double counting yields

    |F| <= floor(8320*24/21) = 9508.

This improves the former interpolation packing upper bound 9984 by 476 (4.77% rounded). It is an exact upper bound, not an actual count, no support enumeration, no exclusion of E_B=7. The seven-root normalization and distinct-sign hypotheses are indispensable; the same bound is not asserted for E_B=9, repeated roots, or unnormalized supports.

## 2. Exact consistency certificate if a pair reaches 24

This is a further necessary condition for the complete future enumerator, not an independent measurement. If m=24, the residual set L=U minus all five-element remainders has exactly six distinct nonzero elements. For p_j=sum_{x in L} x^j, exact complement counting forces

    p_j=24(r^j+s^j) for j=1,3,5,
    p_7=24(r^7+s^7+7).

The product of all nonzero residues is -1 by inverse pairing; the product over U is -1/(r^2 s^2). Every normalized seven-root support has product -1 (constant +1 and odd degree); each five-element remainder has product -1/(rs). Hence

    f=prod_{x in L} x=-(rs)^22.

Write G(T)=prod_{x in L}(1-xT)=E(T)-O(T), where E=1+bT^2+dT^4+fT^6 and O has only degrees 1,3,5. In F_131[[T]] modulo T^8 define

    S(T)=p_1 T+p_3 T^3/3+p_5 T^5/5+p_7 T^7/7,
    U(T)=tanh(S(T)) mod T^8 = u1*T+u3*T^3+u5*T^5+u7*T^7.

All denominators for these truncated series are invertible in F_131. The formal identity log(G(-T)/G(T))=2S(T) modulo T^8 gives O/E=U(T) modulo T^8. Since O has degree <=5,

    u7 + b*u5 + d*u3 + f*u1 = 0.

At least one of u3,u5 is nonzero. Indeed u3=(p3-p1^3)/3. If it vanishes, the same cubic reduction as above with 24 in place of 25 gives (24^2-1)w=-3, i.e. 51w=-3 and w=77 (51*18=1). Then u5=(p5-p1^5)/5 from tanh's coefficients. Its vanishing would give (24^4-1)w^2+5w-5=0; 24^4=84, w^2=34 and 83*34+385-5=3202=58 mod131, contradiction. Thus the displayed affine constraint on b,d is nontrivial and has exactly 131 field solutions. For each pair of coefficients, O is uniquely fixed by truncating E U to degrees 1,3,5. There are therefore at most 131 candidate reciprocal sextics G for the missing six residues of any saturated pair, before enforcing split squarefree roots, membership in U and agreement with the actual complement. This is a bounded independent checksum on high-incidence pairs; if an enumerator reports m=24, the six uncovered residues must give one of these sextics. It does not assert any pair attains 24.

## 3. Static qualification audit and matched hand controls

Re-fetched all four frozen blobs: dual Rust bac6cc13a00a5cbe57ea6f817d88675cca1da6c5, normalized recovery proof 566b56530e08096b95e2db362ccb69eba73b5b0b, unsaturated receipt ef28dee21425b80abff434bd5a53b7f2fb5877d4, coverage manifest 8cc993ce2c351463618fc3d8b29c4f59a0851bdd. The source uses exact field arithmetic in i32; the signed triple interpolation fixture gives R(1)=130, R(4)=65, R(9)=87. For each fixed (a,b), c=-z +/- 1/r differs by nonzero 2/r, so root counts equal signed incidence counts; the count cannot exceed seven by the degree bound. 131^3=2248091, 131^2*130=2230930, 8*C(65,3)=349440 and C(7,3)=35. The code checks identical entire sets and the 35 preimages; all survivor checks include M7=-7, not +7. No apparent static contradiction found; no compiler/runner qualification or independent worker review. The new pair-degree cap is a postcondition on complete outputs, not a change to frozen source or acceptance contract.

Hand controls: r=-s is excluded because A=0 and U would have 128 rather than 126 residues; nonzero distinct squares are required for the interpolation uniqueness. A single eligible pair r=1,s=2 has 126 possible additional signed residues before constraints, so the disjoint-remainder cap uses 126, not 63 or 128. For the m=25 obstruction, 100*38=3800=29*131+1; 3131=23*131+118. For m=24, 51*18=918=7*131+1; 3202=24*131+58. Direct product sign control: seven roots of monic P with constant +1 give product -1, 24 is even, hence the leftover product is negative. Formal identity check at degree three gives u3=p3/3-p1^3/3, at degree five with u3=0 gives u5=(p5-p1^5)/5, and E U coefficient at degree seven is the stated affine expression. Empty-family and singleton-family cases satisfy both incidence upper bounds; the six-residue checksum is only invoked for m=24. These are deductive same-coordinator controls; no RNG, timing, Rust compilation, solver, aggregate CI, independent scientific review or actual target geometry.

## 4. Disposition

Conditional normalized e=7 upper bound now 9508 (was 9984), all actual supports still unknown. 94 relaxed histograms, 426/585 conditional,159 unresolved,0 solver-certified unchanged; e=9 untouched. Next action remains execution of pinned two-arm Rust 1.85.1 checker under the unchanged 512 MiB/90s caps on permitted local/self-hosted infrastructure, preserve full output/censors and validate all pair incidences <=24, and for every pair reaching 24 verify the complementary six-residue certificate. No scientific computation or frozen source modification in this run. Independent review then bounded real-sign completion, or seek a stronger necessary support obstruction if execution remains blocked. ICU/exact-reader/root/VIPR gates unchanged. General genus-130 Jacobian realization open.

## Run report

Model GPT-6.2; exact served build, effort, provider session ID, and concurrency cap not exposed. No delegation or effort override tools; peak one coordinator, zero delegates, zero execution jobs. Run hash not recomputed. Written conditional proof, static source audit, and matched hand controls only. Both drafts remain open, no merge requested.
