# LFD-ECC2K130-JACOBIAN — elliptic compositum degree obstruction

2026-12-17 UTC. Written proof, conditional on the inherited target Frobenius/isogeny-class identification and geometric-to-rational Torelli descent (#499). No actual small-norm target map, no target dispatch, no general realization verdict.

## Source custody and scope

Live research main 848a4f55784e2dbe9d17d2a204ad74d25f170535, AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, main canonical 969c27251551f75bcf1c494cf0d72c4b5fc42a01, branch canonical 55f4af9be2114186856b3460d53167f971b4b175. Scoped docs and session-logs AGENTS returned 404 on main. #165/#168/#173 merged; exact lead search returned #523, open draft head 7f480bbc44da5d84320ac42a9dce511402f6bc91 before ACTIVE-only bounded writer claim 049fa29010eacd79354f223e1c7ac1455d47c722. Latest actual orbit-reference receipt blob 09ebbdcc335b226f57602ddf3d4d2ada3afc1c97 read; its next actual calibrated line/section remains unfulfilled. No earlier unpublished proof recovered. #523 review list empty. Prior exact orbit representation proof blob dcce5543c12a08d08f6b3cf986d3ee3ae6801155 and geometric descent blob 8cecf326a2a32a01268000725ffd028179b3a942, #499 rational descent blob 6d1ab48010a48719816fe0ef8a089f8d8118f854 read. Earlier norm-two/automorphism routes are not reopened.

Workspace main 354a056b4c5221a75ef4ebe56b7838d23e2f80c3; AGENTS f424667ae419767404f759858daeb9c525eabc59 and ROUTER 60de984b7fbd18fef83409ebda94f9564abc01e4 read. Workspace #432 draft b0f96b1cf39b9dfc404d0565036f39b52db82e95 before claim d2ce1640575837184e5b2465c8936426ea0cecc2. Scoped docs/results AGENTS 404. Index blob 6cd59cd8dde444620197218131814926dc772012 read. Dedicated research-kb/atlas services not exposed; KB and knowledge READMEs read; exact GitHub search found workspace recovery blob 7a79fe33ca29674af5a3462223e3b2acd8cc269f and historical survey f333372088d5594863730105a074b84431d4ebb9, both retrieved, atlas README at crypto-autoresearcher:knowledge/leads/README.md returned 404. No exhaustive novelty assertion. Public source for standard Castelnuovo-Severi inequality: https://taucetiproject.org/docs/TauCeti/FieldTheory/FunctionField/Consequences/Castelnuovo.html (text checked); a characteristic-independent direct proof is given below. Selected a distinct necessary polarized condition rather than another generic arithmetic control or speculative kernel evaluation. No actual calibrated point recovered.

## 1. Compositum bound for a collection of elliptic maps

Let X be smooth projective geometrically integral over an algebraically closed field. Suppose finitely many separable maps f_j:X->D_j to elliptic curves all have degree d, and their embedded function fields jointly generate k(X). Then

    g(X) <= 1+d^2.

Proof. Start with K_1=k(D_1) inside L=k(X), and successively adjoin an embedded field not already contained in the current compositum until K_t=L. Write r_i=[L:K_i], a_i=r_(i-1)/r_i for i>=2. Then r_1=d, r_t=1, a_i>=2 and product a_i=d. Let Y_i be the smooth projective curve of K_i and g_i its genus. At each strict enlargement the two fields K_(i-1) and the new elliptic field generate K_i. The two degrees from Y_i are a_i and b_i=d/r_i. Castelnuovo-Severi gives

    g_i <= a_i*g_(i-1)+b_i+(a_i-1)*(b_i-1)
        = 1+a_i*(g_(i-1)-1)+a_i*b_i.

This inequality applies in characteristic two: the map to the product of the two smooth curves is birational onto its integral image Z, whose fiber intersections are a_i,b_i. For the ample numerical combination of fibers having the same two intersections, Hodge index gives Z^2<=2*a_i*b_i. Adjunction and geometric genus <= arithmetic genus yield the displayed inequality, without assuming that Z is smooth or the maps are tame. Multiplying by r_i and telescoping, g_1=1 yields

    g(X)-1 <= d*sum_(i>=2) a_i <= d^2.

The last inequality follows by induction from a+b<=ab for integers a,b>=2. If d=1 then X is already elliptic; the empty chain is harmless.

A stronger proper-pair bound: if two distinct embedded fields have proper compositum, start with those two. The chain then has at least two strict factors; group all but the first into their product b>=2. The sum of the factors is at most a+b, with a*b=d, a,b>=2. For 2<=a<=d/2, a+d/a<=2+d/2 (convexity or (a-2)(a-d/2)<=0). Thus

    g(X) <= 1+d*(d/2+2).

## 2. The target orbit generates the curve function field

Assume a target ppav (B,lambda) is geometrically a Jacobian. By inherited #499 the actual polarization descends as J(C) for a smooth genus-130 curve C/F2 (the sign twist has impossible N1=4,N2=2). Let f:C_bar->D be any nonconstant separable elliptic map of degree d. All D are geometrically isogenous to the ordinary E/F2 of trace -1, since J(C)_bar is isogenous to E^130 and f^* is nonzero. Choose any nonzero isogeny u:E_bar->D. Let sigma act by field conjugation. The R0=Q(sqrt(-7))-vector space V=Hom^0(E,B) has dimension 130; sigma^131=1, V^sigma=0 by F2-simplicity, and Phi_131 is irreducible over R0 (disjoint cyclotomic/quadratic fields). Hence the 131 conjugates of f^*u span V; in fact every 130 are independent. This uses the rational-source argument in the archived norm-two proof but no norm-two premise. The homomorphism f^*u need not itself be an embedding.

Let K be the compositum in k(C_bar) of the fields of the 131 conjugates f_j=sigma^j(f). Each has the same degree d, regardless of possible translations or differing elliptic models. With Y the smooth projective curve of K, the finite map h:C_bar->Y is separable because k(C_bar) is separable over even the first field. All f_j factor through h. Thus all conjugates of f^*u factor through h^*:J(Y)->J(C_bar). The abelian image contains the images of a spanning set in V, so it equals B: equivalently evaluate Hom^0(E,-) in the E-isotypic category, where dimension is the multiplicity of E. Therefore g(Y)>=130. Riemann-Hurwitz gives 258 >= deg(h)*(2*g(Y)-2); consequently deg(h)=1. The whole orbit generates k(C_bar).

Applying section 1,

    130 <= 1+d^2, hence d>=12.

For an inseparable elliptic map, factor out the relative Frobenius of C to its inseparable degree, over the perfect algebraic closure. C is defined over F2, so its Frobenius twists again give the same genus and target isogeny class. The separable residual map has degree at least 12 as well. In particular total degree cannot be <=11.

Moreover for d=12 or 14 the proper-pair bound is respectively 97 or 127, both below 130. For d=13, primality gives the same pairwise generation conclusion directly. For d=15 the only possible proper chain has factors 3,5 (in either order), giving g<=121. Any two distinct fields in the orbit must therefore generate k(C_bar) when 12<=d<=15. Distinct conjugates among the 131 have distinct fields: equality of two subfields gives an isomorphism of the elliptic targets intertwining the two maps, and then their pullbacks composed with u_j lie on the same R0-line, contradicting independence. This extra assertion about d=12,13,14 concerns actual maps from a hypothetical curve, not an enumeration of ppav maps.

## 3. Polarization-sensitive rejection interface

For an authenticated geometric homomorphism i:D->B and adjoint i^dagger, suppose i^dagger i=[d] with 1<=d<=11. If B=J(C) as a ppav, compose i^dagger with an Abel map C_bar->J(C_bar) based at any geometric point. This gives a nonconstant elliptic map f; by the universal property and principal polarizations its induced f_* is i^dagger, f^*=i, so [deg f]=f_*f^*=i^dagger i. The result above is a contradiction. Thus such a map rejects the particular actual polarized candidate, even if i has a kernel, without a theta section, an orthogonal frame, or a calibrated inert point. A correctly bound Hermitian norm v^*Hv in the actual fixed-form quotient supplies d for the map b v with v a nonzero integral elliptic column, since b^*lambda=H. This is a sufficient witness only; the absence of a short column does not imply Jacobian realization, and the theorem does not show a column of degree 3..11 exists. Earlier all-class norm-one/two obstructions remain in force; no claim of a new norm-two witness. Do not confuse the degree of an elliptic map with the size of an isogeny kernel, or apply the test to an unauthenticated surrogate matrix.

## 4. Deterministic written checks and limits

- Prime d=11: one strict factor 11, genus ceiling 122; d=12: one factor gives ceiling 145, hence not excluded. A proper chain 2*6 or 3*4 or 2*2*3 gives ceilings 97,85,85. Composite d=10 and 9 have ceilings at most 101 and 82 even if no pair alone generates; the telescope handles shared intermediate covers.
- d=14 proper chain 2*7 gives 127; d=15 proper chain 3*5 gives 121 (the coarser real bound 143.5 does not by itself exclude this, so actual divisor factorization matters). This verifies the additional d=15 pair-generation case, but no general extension to all larger d is inferred.
- Genus-one identity map passes genus bound but violates target irreducible 130-dimensional span. A genus-two smooth double cover of an elliptic curve, when present, also satisfies the bound and does not meet target orbit assumptions. Repeating the same degree-d map does not generate k(X) for d>1 and is not a valid substitute for the spanning orbit. An inseparable multiplication/Frobenius factor cannot lower separable degree. These are written scope/inequality checks, not executed curve experiments or independent review.
- No target matrix short-vector enumeration, actual i, calibrated K0, theta section, new Rust execution, independent reviewer, aggregate CI or target dispatch. Existing containment/replay, ownership and evidence gates unchanged. The criterion may be vacuous on the target class if all ppavs already have elliptic norm >=12; this needs independent investigation. The next discriminating obligation is to verify whether the authenticated fixed-form Hermitian lattice admits any nonzero integral column of norm 3..11 (or rule that range out as automatic using rigorous lattice geometry), with a source-bound exact witness before any rejection. If no such column exists, investigate other elliptic sources or return to the calibrated target line/actual section; do not repeat small controls. General realization remains open and standing unchanged.

## Run report

GPT-6.2; exact build, reasoning effort, provider session ID and concurrency cap unknown/not exposed; no effort override or delegation interface, peak one coordinator, zero delegates or hosted jobs. Run hash not recomputed. Connected isolated lead branches used for written proof instead of a local worktree; no numerical computation, random seeds or benchmarks. Same-coordinator deductive checks only. Keep draft, no merge requested.
