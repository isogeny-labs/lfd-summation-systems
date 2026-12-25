# LFD-ECC2K130-JACOBIAN — exact primary kernel-coordinate certificate and calibration gap

2026-12-11 UTC. Written proof on the actual archived quotient parameters; no target execution, theta evaluation, or Jacobian verdict.

## Preflight and sources

Live default main c480975d7b83d30c0636dcdfb4b0f159aafed122, canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, main ACTIVE 1e2f616d4f6df346c1d81f85dfeeb5409dd9860b, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. #165/#168/#173 merged, #523 sole open Jacobian match in updated PR search; draft head 7f5fc566c6973edc780cd7a75db7ea6ec238b722, canonical blob 00091a40955cc4f7c7623d7ef2e555bdb8d0e97c, previous writer released. Tracking claim e11118e81b03d5c6331209325cbb3a13c8b9dc61. Workspace #432 draft head 56fa0c1b7c436256b2f7a5c3307047ca8dbac991, index f4ae1404e3c85cb81e2d27cffead984c934257ef, root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57; scoped instructions returned 404; tracking claim 8ea26f8ad2c3eb3dac3a96b3a9f067ae7fdf56a7. Live main index 49a4b045ca37ac5f9712557984a584f8c094992d. Knowledge exact-lead code search returned no results; workspace atlas search returned historical sealed-atlas scope notes, not live lead evidence. Dedicated KB/atlas queries not exposed; no exhaustive novelty claim.

Read actual producer experiments/ecc2k130-weil-factor/construct_ppav.py blob fa31f60ac18861703c82733c260043c218a03c09, explicit_ppav.json blob 8b81c7415eafe7dc98d05ba4b84bd616a13b5333, docs/ecc2k130-explicit-ppav.md blob 16616e3bf70a845d61181a3d767974508a556741, odd-frame proof 7e3127d939f481f688cab42c81c596bedef26347, trace-frame proof f8f50720a45ebd49626e09e400748234e97b3885, prior executed small trace replay receipt 5bd0e69b357a9b5cdc7c907c02b4136bc42864b3 and canonical containment/replay entries. The preceding Rust run qualifies toy membership and orientation only, not actual K0.

## 1. Bind the original kernel test to the two archived primary lines

Use the previous split trace parametrization q:E^130 -> A and b=phi q, with R=Z[alpha], alpha^2+alpha+2=0 and alpha the F2 Frobenius on the archived E/F2. Let C be the shift with last column all -1 and subdiagonal 1, so descended Frobenius in split coordinates is alpha C. The archived cyclic quotient K0 has squarefree order

    a = 38531015900842053623 = 263 * 146505763881528721.

Write p=263 or ell=146505763881528721. The producer checks F,V act on its p-primary line by s_p=110 or 14975904886999252, respectively; s_p^2=2 modulo p. At 263 the projector additionally checks alpha acts by 139, selecting one of the two split eigenlines. At ell the quadratic R/ell R is a field by the inherited inert-place certificate. Use the inherited primality, polarization and prime-to-2 Deligne comparison premises; they are not reproved here.

For any w in E^130(kbar) (in the point-period interface this is C^e Z sigma^e(u)-Zu), first require [a]w=0. Put w_p=[a/p]w. Multiplication by a/p kills the other primary component and is invertible on the p-primary one, so this does not change membership in a line. It suffices to test each w_p independently.

Define S_p=ker(alpha C-[s_p]) on E[p]^130. For x in S_p, set rho=alpha/[s_p] on E[p], an invertible endomorphism. The equation in coordinate zero is -alpha x_129=[s_p]x_0; for j>=1 it gives

    x_j = x_0 + rho x_(j-1)
        = (1+rho+...+rho^j)x_0.

Consequently projection to coordinate zero is injective on S_p, and its exact image is ker(1+rho+...+rho^130) on E[p]. Conversely this one equation gives the coordinate-zero relation and all others by the same recurrence. This is an identity on actual elliptic point tuples, not a claimed numerical reconstruction of the archived frame. It proves that on the primary spectral subspace, a line-membership test on a SINGLE elliptic coordinate is enough.

For p=263 let L_263=ker(alpha-[139]) in E[263]. The source checks the selected nonzero generator has that alpha eigenvalue, so the selected line maps into L_263. The projection is injective; both are one-dimensional over F_263 (distinct roots 123,139 of the quadratic). Hence its image is exactly L_263. No elliptic torsion basis or generator is needed for this part.

For p=ell let L_ell be the image of the selected line under first-coordinate projection. It is one-dimensional over F_ell. On E[ell], R/ell R is the quadratic field acting faithfully; any nonzero vector is a basis over this field. The archived nonzero kernel line is contained in S_ell; multiplying it by R/ell R commutes with alpha C, so its first-coordinate image spans E[ell]. In particular S_ell projects isomorphically onto E[ell]. This argument uses the actual archived nonzero line and does not require computing a root of unity or a field degree. If Q_ell is an actual nonzero point spanning the CALIBRATED L_ell, then w_(ell,0) belongs to L_ell iff the usual nondegenerate alternating Weil pairing e_ell(Q_ell,w_(ell,0))=1. This is exact also when the tested coordinate is zero.

Thus the exact conditional acceptance predicate is:
* [a]w=0;
* alpha C w_263=[110]w_263 and alpha(w_(263,0))=[139]w_(263,0);
* alpha C w_ell=[14975904886999252]w_ell and e_ell(Q_ell,w_(ell,0))=1 with Q_ell certified nonzero in E[ell] and calibrated to the chosen quotient.

All points and pairing outputs must be verified over consistent field embeddings. This does not enumerate either cyclic subgroup, use a discrete logarithm, or require construction of the full frame kernel. The pairing equation may also be replaced by exact supplied-line membership. No claim is made about the cost of constructing Q_ell, actual point coordinates, or evaluating the pairing.

## 2. Exact archived-v binding versus a new labeled representative

The JSON literally contains 260 decimal entries in basis order zeta^j, alpha*zeta^j; extracted as strings, not JS floating-point integers. Its first pair is c_0=1, d_0=3384608474162159834; its CRT scalar is 20232771320537962750. The producer uses the normalized vector v in O+Z*v/a; the primary lines are its reductions up to invertible primary scalars. In a comparison that identifies R/p R with E[p] via 1 -> T_p, the first coordinate line is

    L_p = F_p * (c_0 + d_0 alpha) T_p.

At the inert place, 1+d_0 alpha is invertible modulo ell: alpha is not an F_ell scalar, so it cannot vanish. However this DOES NOT calibrate T_ell. An arbitrary nonzero T_ell defines an R/ell R-linear comparison at that single prime, and changing it by a nonscalar R/ell R unit rotates the F_ell line. The finite module/Frobenius identities are unchanged. Merely reproducing v, the order, scalar Frobenius, and a compatible abstract local module comparison cannot authenticate the chosen archived quotient. One needs the actual calibrated comparison between the archived Deligne module and the split geometric E coordinates (or an independently carried, authenticated actual L_ell from the same construction).

This is a missing serialization/custody certificate, NOT a mathematical impossibility. For a different explicitly labeled member of the fixed-form family, one may instead choose an actual nonzero point Q in E[ell] and use the spectral recurrence to define the inert line: the inherited whole primary radical is the two-dimensional field factor, and any such line is rationally stable and isotropic. Together with the selected split line this defines a principal quotient under those premises. It must be recorded as that newly chosen geometric representative; it cannot silently be called the original archived v quotient. A subsequent test must bind its same line, polarization, frame, theta linearization and section. Neither this choice nor the finite comparison is an implemented geometric construction in this run.

## 3. Matched written checks

The previous actual F8 toy (trace +1, order-seven Q with alpha Q=4Q) gives a direct orientation control for this general recurrence when g=2. For K=<(Q,3Q)>, alpha C acts by s=2 modulo seven, rho=2, and x_1=(1+2)Q=3Q. For K'=<(Q,5Q)>, s=1, rho=4 and x_1=5Q. Both satisfy the order-seven annihilator but the first line fails the second scalar-eigenvalue test and vice versa. This is a new algebraic reading of the prior executed controls, not a rerun.

For the actual inert type the stronger matched wrong-line control is abstract: choose any nonzero Q in E[ell] and Q'=alpha Q. They span distinct F_ell lines, since alpha has irreducible quadratic minimal polynomial. Their graph tuples both satisfy the SAME s_ell spectral equation and annihilator. Perfect alternating pairing has e_ell(Q,Q)=1 but e_ell(Q,Q') != 1, so the proposed test rejects the wrong line even when the scalar and annihilation gates accept. This is a deductive control for the precise remaining custody gap, not an executed target pairing. The trivial zero tuple passes every exact condition; a nonzero off-primary torsion tuple fails [a]w=0. The split line's eigenvalue 139 cannot be swapped for 123 (their difference is nonzero modulo 263). No independent reviewer or new Rust execution.

## 4. Disposition and next gate

This supplies an exact source-bound, one-coordinate primary membership reduction, with the split primary test intrinsic and the inert primary requiring one calibrated point/line. It does not produce actual K0 coordinates, a complete accepted Z, or a theta first jet. The canonical source still describes separate qualified arithmetic input/stream controls and unfinished authorized paired target frame execution, descendant containment and immutable replay. Retain those gates; neither a written formula nor the previously executed toy substitutes for a full accepted frame. The actual N_H Pic bundle, chosen kernel linearization, nonzero section and evaluation remain separate evidence obligations.

Next: obtain the authenticated first-coordinate inert line for the archived quotient, or explicitly choose and record a different geometric member of the fixed-form family; qualify the single-coordinate pairing check with a matched small inert spectral-line control on Rust 1.85.1. Only after the existing frame containment and replay acceptance, bind actual Z, the same K0 and the projected section/first jet. No frozen inputs, benchmark caps or contracts changed. No target dispatch, no standing upgrade, no individual or class-wide Jacobian verdict. General realization remains open.

## Run report

GPT-6.2; exact build/version, effort, provider session ID and maximum concurrency unknown/not exposed, no effort override/delegation interface; peak one coordinator, zero delegates. Run hash rh1-ff81d94ea8f923bf (frozen text model=gpt-6.2, version=unknown, thinking=unknown, SHA-256 recomputed with sha256sum). Local rustc/cargo/gh not found. Written same-coordinator derivation and matched controls, actual archived source/decimal string extraction, no new scientific computation, no independent reviewer, aggregate CI or target dispatch. No random seeds or timing. Reuse existing draft, keep open and release writer after durable publication.
