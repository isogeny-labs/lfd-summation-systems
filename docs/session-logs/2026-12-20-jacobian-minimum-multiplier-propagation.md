# LFD-ECC2K130-JACOBIAN — ramified minimum-multiplier propagation

2026-12-20 UTC. Conditional written obstruction for the inherited original-E exact minimum root, focused on (d,k)=(3,7) and E_B=e=7,9. This is not a general Jacobian verdict.

## Source custody and ownership

Live main base 15c8046db6ab17b7394eea3f118962a1cc49ce8c, main canonical blob 2d227a130c9ef81da13cd161a0bcf926fd242adc. #165/#168/#173/#523 merged; exact-lead open PR search returned #700 alone, open draft at 7e49ba3b16a95dc4555f98d13082d789737f32a0, no reviews, released ACTIVE line. Tracking claim 76fc573749928de5eff3809a5881c65c06330a20; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 on main and branch, docs and session-logs scoped AGENTS 404, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read (not executed). Branch canonical 54e5b698c0be4ab46a69952a988ae3c5dbcec834 and full odd-shell receipt 9ba92d73e242e49d6aab5ff6229b514b28ee78ae read. Workspace #432 open draft ff35aff7235a9733f37774fcd28c0793de67b99d, claim 8f9bdf6d12dec625490e310e3a4ef4416b9b99ca; AGENTS f424667ae419767404f759858daeb9c525eabc59, ROUTER ff3aab30ed0f96c86dc4cb8281db9231eabcd638, scoped results AGENTS 404, branch index 871e624e4e6d9a7f66a5577a5eb4c56b5077fc11, main index bc0a15e2a12ce578c3a35cab7d457803b6be2cb0. Recovered theta custody note 7a79fe33ca29674af5a3462223e3b2acd8cc269f and historical lead assessment f333372088d5594863730105a074b84431d4ebb9 (historical, not current scientific authority). Exact lead search across KB/knowledge/workspace found historical workspace notes, not a current KB entry; dedicated KB/atlas tools unavailable. Public search found Prouhet-Tarry-Escott polynomial background (https://link.springer.com/article/10.1007/s11139-022-00555-7), no imported theorem or novelty claim. No unpublished artifact recovered; preceding shell complete, no repeat. Isolated connected branch; commit metadata lacked tree SHA, so live-head-checked contents API used. No local checkout or new scientific computation.

## 1. Shift the valuation while preserving the minimum

Inherit the full original-E O-stable T=P^(-1) and positive integral form h, the exact minimum polygon and local moment valuation from [Voronoi](2026-12-18-jacobian-minimal-orbit-voronoi.md), [global feasibility](2026-12-18-jacobian-minimum-global-feasibility.md), [moments](2026-12-18-jacobian-three-pair-moments.md) and [signed-multiset exclusion](2026-12-20-jacobian-signed-multiset-moments.md) (blob 560f38c476bcb8216f8686e81723a47bc3931acb). In particular the latter excludes ALL admissible (3,9) minima in this same exact root, not merely one energy case.

Write z=zeta_131 and g_j=h(v,z^j v), C_j=Tr(g_j), B_j its alpha coefficient; extend C evenly, B oddly on Z/131, C_0=2d, B_0=0. Assume v is a true degree-three minimum with k=v_P131(xi)=7. If C_j=+3 for a nonzero j, take w=(1-z^j)v. This multiplier is nonzero, belongs to O and h(w,w)=2d-C_j=3, so w is again a true minimum in the same T. Its spectral element is xi_w=xi(1-z^j)(1-z^(-j)). At the inherited ramified prime each factor has valuation one (the quotient by 1-z reduces to a nonzero j or -j modulo 131), hence k_w=9 exactly. The exact moment-valuation identity identifies this with the already excluded (3,9) branch. Contradiction.

Thus C_j=+3 is forbidden for all j!=0 in (3,7); more generally the implication C_j=d => existence of a same-minimum witness at k+2 holds where the same exact-root conditions apply. It would be unsound to use this to forbid C_j=d if the destination branch were still open, or for an arbitrary nonminimal v. The step uses actual O-stability and preservation of the same root, not mere feasibility of a relaxed vector.

## 2. Negative saturation forces paired support and exact sign

Suppose C_j=-3. The polygon implies B_j=+/-1 by parity and |B|<=1. Now w=(1+z^j)v has degree 2d+C_j=3. Its spectral multiplier is a unit at P131 (each factor reduces to 2), so k_w=7. Its coefficient is

    B'_l=2B_l+B_(l+j)+B_(l-j).

At l=j, |B'_j|<=1 forces B_(2j)=-B_j, since B_0=0 and B_(2j) is in {-1,0,1}. The three-term nonzero multiplier 1+z^j+z^(2j) has degree 3d+2C_j+C_(2j)=3+C_(2j), which must be >=3. Thus C_(2j)>=0. Since B_(2j) is odd, C_(2j) is either 1 or 3; section 1 excludes 3. We conclude

    C_j=-3 => C_(2j)=+1 and B_(2j)=-B_j.             (D)

All subscripts cyclic, including B_(131-j)=-B_j. Doubling induces a permutation on the 65 unordered nonzero pairs {j,-j}; (D) maps every |C|=3 pair injectively to a different supported pair with |C|=1. If u=# supported pairs with |C|=3, then u<=e-u, i.e. u<=floor(e/2). This does not assert u=0.

Let v_2=# off-support pairs with |C|=2 (distinct from the lattice vector v). The inherited E_A=e+8u+4v_2 now satisfies

    E_A <= e+8 floor(e/2)+4(65-e) = 256+e (e odd).

For e=7,9 the safe upper bounds are 263 and 265, down from 295 and 305 respectively. The prior exact integral trace floor E_A>=7e-10 gives 2u+v_2>=8 or >=11 respectively. Hence the entire projected histogram domain has at most:
- e=7: u=0,1,2,3; v_2 in [8-2u,58], counts 51,53,55,57, total 216.
- e=9: u=0,1,2,3,4; v_2 in [11-2u,56], counts 46,48,50,52,54, total 250.

These counts are hand-derived upper bounds on possible histograms, not the exact intersection with the previous determinant and sign tests. Previous receipt had 386+442=828 survivors, so at least 362 of these relaxed histograms cannot satisfy the new necessary condition plus inherited trace floor; at most 466 remain (>=43.71% reduction of prior relaxed survivors, conservatively rounded down). No entire energy or branch cut claimed. Exact signed row sum now has all u saturated coefficients negative, so e-4u+2v_2-2p-4r=-3 with 0<=p<=e-u, 0<=r<=v_2. Apply this as an additional exact occupancy condition in a future replay, not counted here.

## 3. Direct coupled split-polynomial factor condition

Use the joint signed measure w_0=3, w_j=(C_j+B_j)/2, w_-j=(C_j-B_j)/2 on F_131 from [focused cap](2026-12-20-jacobian-focused-moment-cap.md). The positive and negative multisets give coprime monic split P_+,P_- of equal degree h=(3+e+2u+2v_2)/2 with deg(P_+-P_-)=h-7 exactly by the first six vanishing moments and nonzero seventh (Newton identities through order seven).

No positive C=3 means that at every nonzero residue positive multiplicity is <=1, while negative multiplicity is <=2. There are exactly u negative double roots, one per saturated pair; at zero the positive multiplicity is exactly three. Thus

    P_+(X)=X^3 U(X),   P_-(X)=V(X)^2 W(X),

where U,V,W are squarefree monic, pairwise coprime, fully split with nonzero roots, and deg V=u. For each t a double root (negative weight -2), the opposite -t has negative weight -1 and (D) gives positive weight +1 at 2t. For example C_j=-3,B_j=1 gives t=-j; C_(2j)=1,B_(2j)=-1 gives +1 at -2j=2t. The sign-reversed case gives t=j and +1 at 2j. Consequently

    V^-(X)=(-1)^u V(-X) divides W(X),
    V^(2)(X)=2^u V(X/2) divides U(X).

In particular P_+=X^3 V^(2) U0 and P_-=V^2 V^- W0, with the specified coprimality/squarefree factors. The exact joint moment condition becomes

    deg(X^3 V^(2) U0 - V^2 V^- W0) = h-7.

This links negative multiplicity, positive simple roots and actual even/odd ramified moments through an algebraic divisibility constraint, unlike independent energy floors. It is necessary, not sufficient for a lattice vector, positivity, collision, principal polarization or geometry. u=0 is still allowed, V=1, and no split-polynomial feasibility verdict is claimed.

## 4. Matched deductive checks and next action

- Positive saturation control: degree 6-3=3 and two local factors of valuation one; using 1+z^j instead would give degree nine, not an excluded same-minimum branch. Negative saturation control: 6+(-3)=3, local factor valuation zero. Both binomial multipliers nonzero.
- At negative saturation B_j=1, possible B_(2j)=-1,0,1 give B'_j=1,2,3; only the first obeys polygon. For B_j=-1 the negatives give the symmetric result. Three-term degree test and exclusion of +3 then force +1 exactly, not zero.
- Doubling is injective modulo 131 even after identifying signs (2 invertible); if an index folds through 65, use odd B extension and even C extension. Double-root example t=-j maps to positive root -2j; mirrored signs yield t=j. This excludes the tempting wrong-sign claim that -2t is the required positive root.
- If u=0 no new factor imposed. If k+2 were not excluded, positive multiplicities could be two and this factorization would be invalid. The existing actual (3,9) proof is indispensable.
- Histogram arithmetic uses the exact earlier lower trace floor, not an assumed attainable upper bound; each listed interval count is inclusive. 828-466=362. 362/828=181/414>4371/10000 by integer cross multiplication (1810000>1809594). No scientific computation, RNG, solver, target dispatch, independent review or aggregate CI; hand algebra only, prior receipts read, not replayed.

Next bounded pinned Rust 1.85.1 overlay on the actual 828 relaxed histograms: intersect u<=floor(e/2), new exact signed row sum with all saturated signs negative, prior determinant tests and revised real-energy ceiling; verify both sign controls and preserve noncuts. If still surviving, enforce the linked V,V^-,V^(2) split-polynomial and degree constraint on exact support candidates, or independently review the inherited exact-root premises. No frozen input, resource limit (512 MiB/90s), ICU/exact-reader/root/VIPR or publication gate changed. 426/585 conditional /159 unresolved /0 solver-certified, general realization open. No new branch exclusion; no actual ppav verdict.

Run report: GPT-6.2; exact served build, reasoning effort, provider session ID and concurrency cap unknown/not exposed; no delegation or override, peak one coordinator, zero delegates or hosted jobs. Prior run hash not recomputed. Written proof with matched hand checks only. Both drafts remain open; no merge requested.
