# LFD-ECC2K130-JACOBIAN — real-unit signature decomposition

2026-12-10 UTC. Written proof and exact hand controls, not an independent review or an executed scientific experiment. Scope: fixed-form principal polarizations only; general Jacobian realization open.

## Preflight and custody

Live PR #521 open draft at 5c4d02f52e0c2f9c2421380ee86b7c67519f701f, main base 8ba95a697edbb2e0c1ebb62367c97bc800695a21; predecessors #165/#168/#173 and old active #474/#436 merged. Current AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read, docs and docs/session-logs scoped AGENTS 404. Main canonical blob 7f2f103c2b9de72c14d274e709a523760402e5f7 and branch blob 974f09594999ee66bedfe0d111f1fa009f3456cf reviewed. Previous proof 70397fba984cc84bc60ad5d842bd1fbe8410c448 and workspace recovery note blob 7a79fe33ca29674af5a3462223e3b2acd8cc269f checked. KB README 5fe9157330e77dd0cecf18aa7a2b8a2b2d8e761f and repository search used; dedicated KB/lead atlas unavailable, no novelty claim. Claimed released #521 writer in tracking commit d56be50079523594267522434429ecb52f107fe1; workspace #432 writer in 4a8842d4bff6ddff373ff0ddb3a3d605fce2b2d0. No local checkout, git ls-remote fails DNS; connected contents API used on dedicated branches. Rust absent. No target dispatch.

## 1. The quadratic constituent is exactly one-dimensional

Write L=K^+, M=Q(sqrt(917)), H=Gal(L/M)=C65. Indeed Gal(K/Q)=C130 x C2 and complex conjugation is (-1,-1), giving Gal(L/Q)=C130. The quadratic subfield is the composite of the two imaginary quadratic characters of conductors 131 and 7. For any totally real field T define E_T=O_T^*/(O_T^*)^2, D_T=ker(signature:E_T -> F2^[T:Q]), delta_T=dim D_T. By Dirichlet, dim E_T=[T:Q].

For an odd-degree Galois extension T/S with group G, inclusion E_S -> E_T is injective by norm. Every G-invariant square class x equals the included norm class because the product of its G-conjugates equals x^[T:S]=x modulo squares. Positivity is preserved by both inclusion and norm, so D_T^G = D_S exactly. This is a statement about full units, not just circular units, and needs no class-number assumption.

In M every unit has norm +1: norm -1 would give x^2-917y^2=-4 for integers x,y of the same parity, since 917 is squarefree and 1 mod 4; reduction modulo 7 gives x^2=3, impossible. Thus the two signs always agree. The signature of -1 is nonzero and a fundamental unit epsilon_M>1 has both signs positive. Consequently delta_M=1, and D_L^H is exactly the line spanned by the square class of epsilon_M.

The prior explicit u=product_{j=1,2,4}(1-w^j z) satisfies u/bar(u)=-z^3. For every automorphism sigma of K with sigma(z)=z^a, the quotient q=sigma(u)/u satisfies q/bar(q)=z^{3(a-1)}. Choose k modulo 131 with 2k=3(a-1). Then c=z^{-k}q is a real unit, so sigma(u bar(u))/(u bar(u))=c^2. Therefore the explicit totally positive nonsquare v=u bar(u) lies in D_L^H. It is nonsquare by the previous root-of-unity ratio proof. It follows that v and epsilon_M have precisely the same square class in L, and N_{L/M}(v) is an odd power of epsilon_M. This identifies the prior pair's ambiguity with the quadratic constituent, without computing a fundamental unit or a regulator.

## 2. Exact decomposition of the unresolved deficiency

Since 65 is odd, the F2[H]-module D_L is semisimple (Maschke), and the irreducible constituents of X^65-1 are indexed by divisors 1,5,13,65. Their degrees are 1,4,12,12 respectively: ord_5(2)=4, ord_13(2)=12 (2^6=-1 mod 13 and 2^4=3), ord_65(2)=lcm(4,12)=12. The trivial constituent has multiplicity one by section 1. All nontrivial constituents have degree divisible by four. Hence

    delta_L = 1 mod 4.
    #F2 principal polarization classes on each inherited fixed I = 2^delta_L.

In particular the count is either exactly two or at least 32; counts 4,8,16 cannot occur. This uses the previous Rosati positivity and End(I)^*=O_L^* certificates, not an exhaustive count of varieties in the isogeny class.

More precisely, let L10 and L26 denote the unique degree 10 and 26 subfields of L. Their fixing subgroups inside H have orders 13 and 5 respectively. Odd norm descent shows that the order-5 constituents of D_L have total dimension delta_L10-1, and the order-13 constituents have dimension delta_L26-1. The two subspaces intersect in the trivial line. Thus

    delta_L = delta_L10 + delta_L26 - 1 + 12 c,  0 <= c <= 8,
    delta_L10 in {1,5,9}, delta_L26 in {1,13,25}.

For the bound c<=8, apply the same invariants argument to E_L (without sign restriction). Its two invariant subspaces have dimensions 10 and 26 and intersect in E_M of dimension 2. Their sum has dimension 34, so the complementary exact-order-65 part of E_L has dimension 96 and that of its submodule D_L at most 96. This reduction gives a concrete smaller-field priority: if both lower deficiencies equal one, the next possible count after two is 8192, not 32. It does not prove the two smaller deficiencies equal one, or rule out the exact-order-65 part.

## 3. Deterministic next certificate

A sufficient finite check for the full quotient is a rank-129 signature minor from explicit real units. Let z=exp(2pi i/131), w=exp(2pi i/7), xi=wz and T=Q(xi)^+. The extension T/L is cyclic of degree three, from w -> w^2 with z fixed. For a coprime to 917 take U_a=(xi^a-xi^-a)/(xi-xi^-1), a real unit since the numerator and denominator differ by a cyclotomic unit ratio. The units N_{T/L} U_a and -1 give an integer-only binary signature matrix on the 130 embeddings of L represented by z -> z^b (1<=b<=130), w fixed before taking the norm. For each b define s(b,j) as the least positive residue of 7b+131j modulo 917. The negative bit of the norm is

    XOR_{j in {1,2,4}} ([2*(a*s(b,j) mod 917)>917] XOR [2*s(b,j)>917]).

No zero sine is possible for these residues. Include the all-one row for -1. A rank of 129 certifies delta_L=1 by section 1, without requiring the normed circular units to generate the full unit group. A lower rank is only a lower bound on signature rank, not proof of additional full-unit deficiency. Every row must have even total weight, since N_{L/M} of a unit has norm +1 in M. This gives a useful invariant check on any future implementation. The sign method is consistent with Dummit–Dummit–Kisilevsky, Signature ranks of units in cyclotomic extensions of abelian number fields, Pacific J. Math. 298 (2019), DOI 10.2140/pjm.2019.298.285; the formula here follows directly from the sine quotient, no external rank table used.

## Written controls and limitations

- Mod-7 squares are 0,1,2,4; negative control M'=Q(sqrt(5)) has the unit (1+sqrt(5))/2 of norm -1 and full signature rank two, so the quadratic deficiency argument cannot be imported to all real quadratic fields.
- Trivial line check: positive nonsquare v cannot vanish in D_L^H; odd norm recovers it; a real-square v would instead have trivial class.
- Modular checks: 2^2=-1 mod 5; 2^6=-1 mod 13, 2^4=3; the only proper divisors of 12 are 1,2,3,4,6. The 65th cyclotomic part has degree 48 and four degree-12 irreducibles, but each may occur in E_L twice in total dimension 96; no unsupported assumption about D_L multiplicities.
- Formula controls: a=1 gives all zeros; a=-1 gives all ones because there are three sign reversals. Both have even weight (0 or 130). These controls are written, not executed. No randomized experiment, no seed, timing, executable scientific computation, aggregate CI, independent reviewer or actual target geometry. No full signature rank measured.

## Open threads

Implement the deterministic signature matrix in pinned Rust 1.85.1, with the above controls and a retained exact rank minor; if rank is below 129, use the subfield constituents to localize the remaining gap and seek additional certified full units rather than assert a deficiency. The present proof is conditional on inherited fixed-form positivity and local saturation for its polarization application; the field-unit statements are independent of those premises. Cases I/III, general realization, independent review, global cycle and authorized containment/replay remain open. No scientific standing change. Keep draft, no merge requested.

Run report: GPT-6.2, exact served build, effort, session ID and worker cap unknown/not exposed; no effort override or delegated-worker controls, peak one coordinator, zero delegates. No claim of maximum utilization. Run hash not recomputed in this written report.
