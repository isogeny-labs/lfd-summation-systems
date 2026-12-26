# LFD-ECC2K130-JACOBIAN — complement evaluation and dilation obstruction

2026-12-21 UTC. Conditional original-E exact minimum (d,k)=(3,7), unsaturated E_B=7 only. Written proof, no scientific computation or general Jacobian verdict.

## Custody and scope

Live #700 open draft on research/jacobian-moment-offset-20261220, previous head 64d2f808e30e223f4d8d27d50fda81080d309751, tracking-only claim 6d49e894482bcb7814a4316c02389fea48ce2993. #165/#168/#173 merged recovery, #523 superseded, exact-lead search shows #700 open. Live main PR base 15c8046db6ab17b7394eea3f118962a1cc49ce8c, canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; branch AGENTS matches, docs and session-logs scoped AGENTS 404. goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd read, no checkout to execute. Prior pair proof 41793a7bcc719b419b1eecce67bf4c0d33bc54ef and all four frozen inputs re-fetched (Rust bac6cc13a00a5cbe57ea6f817d88675cca1da6c5, recovery 566b56530e08096b95e2db362ccb69eba73b5b0b, unsaturated receipt ef28dee21425b80abff434bd5a53b7f2fb5877d4, manifest 8cc993ce2c351463618fc3d8b29c4f59a0851bdd). Workspace #432 open draft prior head 4a39fee639916e8b63a67d7ab1f8a3531093dfbd, index de00a52962a181daa9c73c01cce68ec6f24ecae8, active claim 0ad8022bf5ebf37d116aa315648a175484f91bff. Workspace AGENTS c67ae22b2ae4561b1c0487bdc2900ad7bdfca688, ROUTER 60de984b7fbd18fef83409ebda94f9564abc01e4, historical survey f333372088d5594863730105a074b84431d4ebb9, KB README 0e3c69e46502fc8bca7f95a066d56d6ee0e7fad1 read. Dedicated KB/atlas services not exposed, exact-lead GitHub file search in research-kb and crypto-autoresearcher empty, workspace docs/lead-atlas.md 404; not absence proof. Public search found related lab sources, no new same-lead result. Local git ls-remote failed DNS, rustc/cargo/rustup/gh absent on PATH, no standard Rust installation directory found. #704 merged, hosted labels prohibited; no permitted execution or dispatch verified. Prior source remains unchanged, no unpublished result found. Connected isolated branch, not local worktree.

## 1. A simplification of the previous pair cap

Work in F_131. Let F consist of normalized seven-element signed supports without opposite pairs, M1=M3=M5=0, M7=-7. For an eligible pair r,s, write A=r+s, B=rs, w=A^2/B. All are nonzero. By the prior pair-incidence certificate, distinct supports share at most two signed points and at most 25 supports can contain r,s. If 25 do, the unique leftover residue has x=25A and x^3=25(A^3-3AB), so w=17.

But w=17 is impossible for a pair of field elements: ((r-s)/(r+s))^2=(w-4)/w=13/17=47 in F_131, a nonsquare. Repeated squares of 47 at exponents 2,4,8,16,32,64 are 113,62,45,60,63,39, hence 47^65=130. This simplifies the prior cap proof: M5 is not needed once the pair's realizability is used. The existing M5 contradiction remains valid, but the earlier statement that both M3 and M5 were essential to the argument is too strong.

## 2. At incidence 24, two additional evaluation identities

Fix an eligible pair with exactly 24 supports. Each normalized support polynomial is P_i(X)=X R_i(X^2)+1, hence P_i(-r)=P_i(-s)=2. Divide by (X-r)(X-s), obtaining monic quintics Q_i with mutually disjoint simple root sets in U=F_131^* minus {r,-r,s,-s}. Let L(X) be the monic polynomial of the six leftover residues. Exact factorization gives

    F_U(X)=(X^130-1)/((X^2-r^2)(X^2-s^2))=L(X) prod_i Q_i(X).

The Q_i values at 0,-r,-s are respectively 1/B, 1/(rA), 1/(sA), all nonzero. Evaluate the identity there, using the derivative ratio for F_U at the two canceled roots:

    L(0)=-B^22,
    L(-r)=-(rA)^24/(2 r^2 (r^2-s^2)),
    L(-s)=-(sA)^24/(2 s^2 (s^2-r^2)).

The signs follow from 130=-1 mod131 and (-r)^129=-1/r. These equalities use the fixed normalization P_i(0)=1; they are not asserted for unnormalized supports.

## 3. Unique complement polynomial from moments 1,3,5 and evaluations

Use the prior reciprocal notation G(T)=T^6 L(1/T)=E(T)-O(T), E=1+bT^2+dT^4+fT^6, f=L(0). For p_j=sum of j-th powers of leftover roots, p_j=24(r^j+s^j) for j=1,3,5. Let u1,u3,u5 denote the coefficients of tanh(p1 T+p3 T^3/3+p5 T^5/5) mod T^6. The formal log identity gives O=trunc_5(E U), so

    L(X)=X^6-u1 X^5+b X^4-(u3+b u1)X^3+d X^2-(u5+b u3+d u1)X+f.

In particular u1=24A, u3=(p3-p1^3)/3=-15 A^3-24AB in F_131. The two evaluations in section 2 are affine linear in b,d. They have invertible coefficient matrix for every eligible pair, not just for a generic pair:

If two solutions existed, their difference divided by X would be
    delta_b*(X^3-u1 X^2-u3)+delta_d*(X-u1),
vanishing at -r,-s. If delta_b=0 then delta_d=0 because the roots are distinct. Otherwise divide by delta_b, and write the resulting monic cubic as (X^2+A X+B)(X+v). Coefficient comparison gives v=-25A, delta_d/delta_b=B-25A^2 and u3=AB+600A^3. Comparison with u3=-15A^3-24AB gives 91 A^2+25B=0, hence w=-25/91=17 (91*36=1 mod131). Section 1 proves this impossible. Thus the matrix is invertible.

For every eligible pair there is exactly one formal monic sextic satisfying the moments through degree five, constant and both evaluations (whether or not it splits or satisfies degree seven). This replaces the previous at-most-131 candidate bound by at most one. It is a necessary condition for m=24, not a construction of a complement. Require actual squarefree splitting in U and equality to the observed complement before any positive certificate.

## 4. Degree-45 dilation obstruction for incidence 24

Fix an ordered ratio rho=r/s in F_131^* minus {1,-1}, and let s=t, r=rho*t. Write L_t^*(X)=t^-6 L(tX), monic, with roots scaled by t^-1. The first three odd power sums of the scaled complement, and therefore u1,u3,u5, depend only on rho, not t. In the section 2 formulas, each of L(0), L(-r), L(-s) scales as t^44 (the evaluation numerators have weight 48 and denominators weight 4). After monic rescaling all three required values scale as z=t^38. By section 3, the coefficients b,d of the scaled sextic are affine linear functions of z: the coefficient matrix is independent of t and invertible for the eligible fixed pair (rho,1). The constant f is linear in z.

The required seventh scaled moment is
    p7^*=24(rho^7+1+7 t^-7).
In tanh(S(T)) mod T^8 the coefficient u7 equals p7^*/7 plus a polynomial in p1,p3,p5 with denominators invertible in F_131. Thus u7=u7_base+24 t^-7. Since O has degree at most five, the degree-seven identity is
    u7+b*u5+d*u3+f*u1=0.
Substitute the affine-linear expressions for b,d,f. Since 24 is nonzero, there exist constants alpha,beta depending only on rho such that any incidence-24 pair must satisfy
    t^-7=alpha+beta t^38,
or
    beta t^45+alpha t^7-1=0.

The polynomial is nonzero even if both leading coefficients vanish, because its constant is -1. Its degree is at most 45. Therefore at most 45 scales t can give a pair of incidence 24 for each of the 128 allowed ordered ratios. There are at most 5760 ordered and 2880 unordered eligible pairs of incidence 24 (each unordered pair has exactly two orientations). Every other pair has incidence at most 23 by the previous cap, so double counting yields
    |F| <= floor((8320*23+2880)/21)=9249.
This improves the previous bound 9508 by 259; actual count remains unknown. No claim that all allowed scales or candidate sextics are realized. This is conditional on the frozen normalized support model only; no E_B=9 or general Jacobian exclusion.

## 5. Matched written controls and next step

Hand checks: 17*54=918=7*131+1, 13*54=702=5*131+47, 47^65=-1 as above. Pair r=1,s=2 gives A=3,B=2,w=9/2=70; its discriminant ratio (w-4)/w=1/9 is a square, not 47. Swapping r,s swaps the two evaluation identities and preserves the complement. r=s, r=-s, r=0 excluded (singular denominators or invalid pair). Product at zero agrees with prior f=-B^22. For the homogeneous difference, the x^2 coefficient v+A=-24A and constant Bv=-25AB reproduce the displayed equations; -25*36=-900=17 mod131. For t=1 all scaled values equal the original, while t=-1 has the same z but opposite t^-7, so the necessary condition cannot accept both for fixed ratio. If alpha=beta=0 the scale polynomial is the nonzero constant -1 (zero candidates). 128*45=5760, half=2880; 8320*23+2880=194240; 9249*21=194229 and 9250*21=194250. These are same-coordinator exact hand controls, not Rust or independent scientific review.

Next action: qualify the unchanged frozen dual-arm Rust 1.85.1 source on permitted isolated local/self-hosted infrastructure, 512 MiB/90s caps unchanged. Validate exact support set, pair degrees <=24, <=2880 unordered degree-24 pairs and <=9249 total supports, and each actual degree-24 complement against both evaluations and degree-seven moment. Alternatively prepare the small independent degree-45 ratio sieve as a separately recorded deterministic check once execution is authorized. No new Rust, RNG, solver, geometry, aggregate CI, or independent review this run. 94 relaxed histograms, 426/585 conditional /159 unresolved /0 solver-certified unchanged; e=9 untouched. ICU/exact-reader/root/VIPR gates unchanged. General realization open.

Run report: GPT-6.2; exact build, effort, provider session ID and concurrency cap unknown; no delegation or effort override exposed; one coordinator, zero delegates and execution jobs. No run hash recomputed. Written proof and hand controls only; publication draft, no merge requested.
