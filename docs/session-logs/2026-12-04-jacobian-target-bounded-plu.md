# LFD-ECC2K130-JACOBIAN — bounded unimodular CRT lift via PLU

## What was done

2026-12-04 UTC. Successor to merged #399 (head 4fd0dad32d175066cd8ffa84c7fe74cf61b486ea, merge 21f123be25a40da049bb3d63e649afa4ce54f8df). Replaces the potentially large intermediate coefficients of the unrestricted elementary lift by a deterministic four-factor construction. This is a written exact algebraic bound, conditional only on the inherited identification of the target H and the certified binary inverse C; no target minor values, theta section, or Jacobian verdict.

Let R=Z[alpha], alpha^2+alpha+2=0, CRT evaluation alpha=0,1 mod 2. On R put w(a+b alpha)=|a|+2|b|. Triangle inequality and w(alpha^2)=4 imply submultiplicativity by expanding products. Use max row-sum w as a submultiplicative matrix norm. For n=130, let C be the archived invertible binary matrix.

**Lemma.** Every C in GL_n(F2) admits a lift U in SL_n(R) with CRT (I,C) and max entry weight at most 196n. In particular for the target this is at most 25480 (each integer coefficient fits signed 16 bits). This bound holds regardless of the density of C or the pivot pattern.

Proof. Binary Gaussian elimination with row pivoting gives Q C=L V, Q a permutation matrix, L unit lower triangular, V unit upper triangular. All entries of L,V are binary. Lift L and V as L'=I+alpha(L-I) and V'=I+alpha(V-I); their determinants are exactly one by triangularity. Their CRT reductions are (I,L) and (I,V). Every entry of L'V' is a sum of at most n products of weight at most four, hence has weight at most 4n.

Every permutation is a product of two involutions. On each cycle of Q^-1 with indices k mod m, use the reflections k -> -k and k -> 1-k, in the order giving the forward cycle; with row-map permutation matrices the second map acts on the image of the first. Fixed points lift to identity. Each involution consists of disjoint transpositions. Lift each transposition block by the product (I+alpha E12)(I+alpha E21)(I+alpha E12), whose block in the ordered pair is

    [-1-alpha, 2+alpha]
    [alpha,    -1-alpha].

Direct multiplication uses alpha^3=2-alpha. Each block has determinant one: (1+alpha)^2-alpha(2+alpha)=1. Its CRT is (I, swap). Its maximum weighted row sum is at most 7 (row sums 7 and 5); the same bound holds for its column sums. Disjoint blocks give two lifted involutions S',T', each with max row-sum weight <=7. Thus U=S'T'L'V' has CRT (I,Q^-1 L V)=(I,C), determinant one and max entry weight <=49*4n. This proves the claim. The construction uses only the two involutions and two triangular lifts, not a long product of lifted elimination factors. It proves a uniform coefficient bound on U, NOT a bound of this size on H or its principal minors.

For comparison the previous entrywise lift T0=beta I+alpha C has max entry weight <=3 (beta=-1-alpha) off the diagonal and at most 3 overall, but determinant need not be a unit. The bounded U may still have larger minors. With M=max_ij w(H_ij), w((U^* H U)_ij) <= 2 n^2 (196n)^2 M: conjugation sends (a,b) to (a-b,-b), with w(bar x)<= (3/2) w(x) <=2w(x). This is a crude deterministic bound, not a measurement or a practical degree estimate. Hadamard's inequality still applies. In particular there is no need to impose an arbitrary coefficient-overflow censor on the *construction of U itself* with exact signed 64-bit arithmetic, provided multiplication is implemented in the displayed factor order and checked; integer H and minors require separately capped multiprecision.

## Decisions and matched controls (written, not executed)

Identity: Q,L,V=I, lift I. A transposition: one reflection may be identity; lifted block determinant exactly 1, unlike direct CRT lift of a swap which can have nonunit determinant. A cycle of length three: the two reflections are distinct transpositions and their ordered product recovers the cycle; reversing their order produces the inverse, a nonvacuous orientation control. Singular C: no unitriangular PLU with invertible V exists; reject at a missing pivot. Wrong permutation order or mutation of a bit in L/V must fail the binary reconstruction check if the factorization no longer equals C. Ring identities checked by direct expansion; all bounds apply to actual R elements, not residue representatives. No randomness or timing experiment.

## Custody and errors

Live main AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief blob 3a3e94b050f1960a7ea721aea729f582f8885dfd; main ACTIVE c1518f786aa62112344adafd5db91ef2e3f8fa67 released writer. Scoped docs and docs/session-logs AGENTS both 404. PRs #165/#168/#173/#399 confirmed merged, no matching open PR before tracking. Tracking-first branch research/jacobian-target-lift-factors-20261204 at cc0d2713a76540484dd2c5eea524690fb781a42c; draft #401, linked tracking commit 985be0fb074111cc4a7a35e4b1cbe3477161f4fe. Prior exact CRT archive blob 5eb2fbcdaf21a30c020d266fce1f66ea2889de5d, SHA256 87eff42c9aa6bc29a4f36cc7a2286c96e1cdd805c7654eff33c4a874f2537d15 from prior execution receipt (not independently recomputed this run). Workspace #356 open draft at 34da51a2b1f0b89a270f77bb532d8041c5b9d786 checked; workspace instructions read. research-kb repo metadata accessible but exact lead search empty; crypto-autoresearcher exact lead search empty, live KB catalog not exposed. Local git ls-remote failed DNS; rustc/cargo not in PATH. No new scientific computation, CI, or independent review claimed.

## Open threads

Next use pinned Rust 1.85.1 (edition 2021, overflow checks and warnings denied, existing bounded 120s qualification) to extract the archived C, deterministic first available row pivot PLU, archive Q,L,V and the two reflection involutions, verify both CRT components of U and exact ring identities, report actual coefficient maxima for U and T0; retain all failures. Then compute capped fraction-free minors for the chosen representations, not just terminal determinant. Quotient linearization, target theta evaluation and independent geometric review remain open. No change to frozen previous replay or scientific standing. GPT-6.2, exact build/effort/session/worker cap unknown, peak one coordinator, zero delegates; no controls exposed. No merge requested.
