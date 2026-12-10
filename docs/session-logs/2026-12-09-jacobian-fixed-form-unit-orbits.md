# LFD-ECC2K130-JACOBIAN — fixed-form unit orbit and polarization ambiguity audit

2026-12-09. Conditional on the archived explicit positive trace form, maximal order and split/inert local factor certificates. New exact arithmetic unpolarized count for this fixed-form family and a polarization ambiguity certificate, not a general Jacobian existence or nonexistence result.

## Run report and source custody

Default main 8ba95a697edbb2e0c1ebb62367c97bc800695a21 (PR base); root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief.py read, docs/AGENTS.md and docs/session-logs/AGENTS.md 404. #165/#168/#173 merged; open same-lead search returned #521 only, initial head a337b0dc3ab360e2512275a2d97c765006f1535c, canonical blob 5242da4e1c7997cd106fbbf798649661f8bc1a7d, previous cubic pairing report 00fde32eca3f5591c50197464ee4c6d31b9ba2a4. Older active records #474 and #436 checked merged. Tracking-only commit 72e054dafbda0bbe8b5c457276e5e0d12774a210 registers this bounded writer. Research-KB README 5fe9157330e77dd0cecf18aa7a2b2d8e761f and repository exact-lead and Hasse-unit search checked; dedicated KB/atlas unavailable, no exhaustive novelty claim. Workspace #432 initial head 92ce2cd655e65499aef1ae738877a65b2fdc21cd. Connected GitHub isolated branch, no local worktree or goal_brief execution. GPT-6.2, exact model build, effort, provider session ID and worker cap not exposed, one coordinator, zero delegates; run hash not recomputed. Written exact arithmetic and algebra only, no randomized trial, Rust computation, target dispatch, independent reviewer or aggregate CI. Decision: return to original principal-polarization certificates rather than repeat the abstract cubic support tests without a concrete H.

## 1. A unit with nonsquare conjugation ratio

Use K=Q(zeta_131,sqrt(-7)), O=O_K, K+ the real subfield, z=zeta_131, w=zeta_7. The full cyclotomic field L=Q(w,z) has degree 780 and K is its fixed field under the subgroup w->w^a (a=1,2,4), z fixed. Define

    u = product_{a=1,2,4} (1-w^a z).

Each w^a z is a primitive 917th root. Its 1-minus value is a unit: Phi_917(1)=1, by taking the limit at x=1 of (x^917-1)(x-1)/((x^7-1)(x^131-1)). Hence u is a unit in O, being the relative norm of 1-wz. Direct conjugation gives

    u/bar(u) = product_{a=1,2,4} (-w^a z) = -z^3.

For any c in O^*, c/bar(c) is an algebraic integer unit with absolute value one at every embedding, hence a root of unity by Kronecker. The archived roots-of-unity certificate gives mu(K)=mu_262 (also follows from the conductor and the absence of zeta_7 in K). Since -z^3 has order 262, the ratio map O^* -> mu_262 is surjective. Its kernel is O_{K+}^*. This is an explicit proof of Hasse unit index 2: ratios of roots of unity give only mu_131; the displayed u represents the other coset. In particular u bar(u) is a totally positive real unit that is not a square of a real unit. If u bar(u)=v^2 for v in O_{K+}^*, then u/v is a norm-one unit, hence a root of unity, whose ratio cannot be -z^3.

## 2. Exact unpolarized orbits of the fixed-form family

Use the December 3 codifferent and quadratic-saturation certificates, with p=263, ell=146505763881528721, D=O^#=(F-V)^(-1)O and (F-V)O=P Pbar L_ell. The fixed-form principal lattices O subset I subset D are all pairs of lines in the split plane F_p x F_p and inert plane F_(ell^2), with p+1 and ell+1 choices respectively. The three O-saturations D, P D, Pbar D have pairwise distinct ideal classes by the archived norm to Q(sqrt(-131)). Consequently even unpolarized F2 isomorphisms cannot cross saturation strata. Within a stratum any such isomorphism is multiplication by c in O^*, since Q(F)=K and c must stabilize the saturation. Conversely a unit sending the chosen local lines to the other chosen lines does send I to I'.

Real units act as scalars on both residue planes: conjugation swaps the split coordinates and is ell-Frobenius on the inert residue. On the split plane the projective action of c is the ratio of its two coordinates, the reduction of c/bar(c) in one coordinate. On the inert plane the projective multiplicative group F_(ell^2)^*/F_ell^* identifies with the norm-one group via x -> x/bar(x). Thus both actions factor through the same ratio in mu_262. At ell reduction on mu_262 is injective (ell is prime to 262; reduction of z has order 131 since Phi_131(1)=131 and ell !=131; -1 has order two). The projective action of mu_262 on the ell-lines is free. It fixes each split coordinate line and acts transitively on mixed split lines, since p-1=262 and reduction of -z^3 has order 262. The combined action therefore has exactly 262 points in each orbit in all three strata, not 131 as for polarized isomorphisms.

Counts (lattices, polarized F2 classes, unpolarized F2 classes):
- Mixed: 262(ell+1), 2(ell+1), ell+1 = 146505763881528722.
- Each coordinate: ell+1, (ell+1)/131, (ell+1)/262 = 559182304891331.
- Total unpolarized: 264(ell+1)/262 = 147624128491311384, exactly half the prior polarized count 295248256982622768.

Thus every unpolarized class represented in this family has precisely two distinct principal-polarized F2 classes represented in the family. This does NOT assert that these are all possible principal polarizations on that variety.

## 3. Exact residual polarization ambiguity

The unit group of End(I) equals O_{K+}^*: a unit preserving I must fix the inert line, so injectivity of the ratio reduction forces c/bar(c)=1; conversely real units fix both lines and preserve I. End(I) is contained in O by integral dependence, and its units stabilize OI. The Rosati involution on K is conjugation. Relative to the inherited principal polarization lambda, any other F2 principal polarization on this same variety is lambda composed with a totally positive symmetric unit (the standard Rosati positive-cone criterion); all real units of O preserve I, so its classes are parameterized by O_{K+}^{*,+}/(O_{K+}^*)^2. This conclusion is conditional on that criterion, not a computed full signature quotient. The explicit nonsquare u bar(u) realizes the nontrivial difference between the two fixed-form representatives: transporting lambda along multiplication by u gives the factor u bar(u), up to inverse if the transport direction is reversed. It cannot be removed by a unit stabilizing I. Consequently an unpolarized isomorphism class or Frobenius module alone cannot decide the polarization-specific Torelli gate.

## Controls and limitations

Hand checks: 1+2+4=7, gcd(3,131)=1, order(-z^3)=262, the cyclotomic limit is 917/(7*131)=1. Matched positive/negative controls: c=z has ratio z^2 and lies in the old 131-element action; c=u has ratio -z^3 and exchanges the two polarized orbits inside one unpolarized orbit; real c gives identity on both local lines. A putative polarized equivalence across these two orbits would have norm one, giving a square root-of-unity ratio, contradiction on the inert line. The split mixed-line count is 262, not 264 (two coordinates are distinct); ell+1=262*559182304891331. Cross-saturation exclusion is inherited, not independently re-executed. No new scientific software, Rust, or numeric sampling; these are written exact controls, not independent reviewer approval. Prior archived local arithmetic and CM orientation premises remain conditional here. No assertion about geometric isomorphism over Fbar2, principal polarizations outside this fixed-form family, an actual curve, or a Jacobian exclusion.

## Open threads

Independently certify the real-unit signature quotient or find a polarization-sensitive geometric invariant that distinguishes the explicit nonsquare pair; do not count unpolarized classes as polarized ones. For the separate conditional parity-pullback branch, actual H and cubic basis remain absent, cases I/III survive. General genus-130 realization, independent review, actual global cycle, and authorized containment/replay remain open. Keep draft; no merge requested.
