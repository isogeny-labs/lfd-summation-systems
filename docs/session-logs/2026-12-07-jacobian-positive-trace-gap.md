# LFD-ECC2K130-JACOBIAN — target-specific rational cycle trace-degree gap

2026-12-07 UTC. Written mathematical certificate using a published finite-exception theorem; no target computation, class-wide nonexistence verdict, or independent review.

## Preflight and scope

Default main b5d8daf73a131ce13b3d11a1e9e02b6bc56bf38b; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief read; docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. Canonical source blob bd7eaefe286618aeee230ad618f4450984394517; prior component and cycle proofs blobs de53023dbb63d081478d85d580127f54b8c4e113 and ec29866f49661e05d63f219d079a6b4741454f54. #165/#168/#173/#481 merged; current same-lead open PR search empty before tracking-first commit f58536b3a1a6a5217cb49494cefb1f6abb5f7448 and draft #483. Prior #481 receipt is on main; latest writer released. Earlier stale ACTIVE records are superseded by their merged successors, not reopened. Workspace #432 open draft at c4545d4b89ce238d6b9a97bd1a7a09efbd75b17d; live workspace AGENTS read. Exact research-kb lead search returned zero, workspace docs/lead-atlas.md 404, dedicated live catalog and atlas runtime not exposed. No exhaustive prior-art claim.

Local findmnt showed cgroup2 ro,nosuid,nodev,noexec,relatime,nsdelegate; memory.max=4294967296; rustc/cargo absent from PATH; git ls-remote failed exit 128, Could not resolve host: github.com. No authorized writable delegated runner identified. Choose a proof obligation rather than another synthetic custody layer. No dispatch or change to admission/caps.

## Theorem

For an F2-defined nonzero effective 1-cycle Z on any F2-ppav (A,Theta) in the target isogeny class, let D=Theta.Z, including all geometric multiplicities. Under the established F2-simplicity, CM algebra and geometric polarized indecomposability used by #442, either D=130 and Z certifies polarized Jacobian realization by the earlier equality proof, or D>=233. This strengthens the prior 170 cutoff by 63, excluding D=131..232. It is a necessary cycle criterion, not an exclusion of all ppavs or an existence proof.

## Proof

Use the #442 construction: normalize each geometric component C_i, take its induced map phi_i:Jac(C_i)->A, and sum T=sum m_i phi_i phi_i^dagger. Basepoint independence and Frobenius invariance make T an integral F2-endomorphism. Positivity, nonzero cycle and F2-simplicity make it invertible and totally positive in the real CM subfield F=K^+, with K=Q(zeta_131,sqrt(-7)), [K:Q]=260. The trace identity from #438/#442 is Tr_Tate(T)=2D. The equality T=1 and geometric indecomposability give D=130 and the polarized realization by the existing argument, not by the trace estimate below.

The F2 rational endomorphism algebra is K (ordinary simple with irreducible degree-260 Frobenius). The characteristic polynomial of Frobenius is separable, so its action on the rational Tate module at an odd prime has each embedding of K once after scalar extension. Equivalently the module has rank one over K tensor Q_l, by the degree-260 irreducible rational Frobenius polynomial and the full characteristic polynomial, not by assuming irreducibility over Q_l. Thus Tr_Tate(T)=Tr_K/Q(T)=2 Tr_F/Q(T). If L=Q(T), m=[L:Q] divides 130, and D=(130/m) Tr_L/Q(T).

If m=1 and T!=1, T is a positive rational algebraic integer >=2, so D>=260. For m>=2 apply Liang and Wu, The trace problem for totally positive algebraic integers, J. Aust. Math. Soc. 90 (2011), 341–354, Theorem 1.1, p.342, https://doi.org/10.1017/S1446788711001030 . Exact theorem statement checked against the publisher's PDF page 342 (text and image). It gives Tr_L/Q(T)/m > 1.79193 except for minimal polynomials
- x^2-3x+1,
- x^3-5x^2+6x-1,
- x^4-7x^3+13x^2-7x+1,
- x^4-7x^3+14x^2-8x+1.

These are the complete exceptions to this particular finite bound, not an asymptotic statement. Degrees 3 and 4 do not divide 130. The quadratic exception generates Q(sqrt(5)), ramified at 5, while K is contained in Q(zeta_917) and is unramified at 5, as is every subfield. Hence no exception lies in F. The strict bound yields D > 130*179193/100000 = 232.9509, and integrality yields D>=233. No trace conjecture is invoked. The older Smyth 1984 bound 1.7719 with its five exceptions gives the weaker check D>=231 (https://doi.org/10.5802/aif.975, p.2). A newer abstract reporting 1.793145 was located, but its full finite-exception theorem was not retrieved; do not use that number.

## Subfield-sensitive checks

For m=2, sharpen further: Gal(K/Q)=C_130 x C_2. Complex conjugation is odd on both quadratic characters (131 and 7 are 3 mod 4). The unique real quadratic subfield is Q(sqrt(917)), the product of Q(sqrt(-131)) and Q(sqrt(-7)); equivalently F/Q is cyclic of degree 130 because the diagonal complex-conjugation quotient identifies the C_2 factor with the involution of C_130. Since 917=7*131 is squarefree and 1 mod 4, an integral nonrational T=(a+b sqrt(917))/2 has nonzero integral b, a and b of the same parity. Total positivity forces a>|b|sqrt(917)>30, so Tr_L/Q(T)=a>=31 and D>=2015. No assumption on the particular endomorphism order beyond integrality is needed.

For all other m, the least integer trace compatible with the published strict inequality gives the following necessary lower bounds, not existence assertions:

| m | repetition 130/m | lower D (T!=1) |
|---|---:|---:|
| 1 | 130 | 260 |
| 2 | 65 | 2015 |
| 5 | 26 | 234 |
| 10 | 13 | 234 |
| 13 | 10 | 240 |
| 26 | 5 | 235 |
| 65 | 2 | 234 |
| 130 | 1 | 233 |

In particular a certified rational cycle with D=233 would require T to generate F: 233 is prime, not divisible by any nontrivial repetition factor. More generally (130/m) must divide D. This can test consistency of a separate exact endomorphism-degree certificate, not by itself decide which degrees are attained.

## Matched hand controls and limits

- T=1: D=130; separate equality branch. T=2: D=260; rational scalar branch. A doubled Abel cycle has the latter operator; multiplication by 2 on a map is different.
- Quadratic exceptional root (3+sqrt(5))/2: trace 3, absolute trace 1.5; outside target by ramification, so a dimension-only theorem would be invalid at D=195 if the exception were not removed.
- Quadratic target-field control T=(31+sqrt(917))/2: integral, totally positive since 31^2=961>917, trace 31, norm (961-917)/4=11. D=2015 as an abstract operator trace, not claimed realized by a cycle.
- m=5: trace >8.95965, so integer trace >=9 and D>=234. m=130: trace >232.9509, so D>=233; using the full Tate trace instead of half would give a spurious factor two.
- A geometric component not defined over F2 cannot alone be inserted into K. The Frobenius-invariant effective cycle sum is essential; no extension-field or signed-cycle claim. A cycle of degree >=233 may include an Abel subcycle; higher degree alone excludes only the tested cycle's Abel role, and a gap violation is a certificate/premise inconsistency.

## Run report and next action

Model GPT-6.2; exact served version, thinking level, session ID and concurrency cap unavailable; peak one coordinator, zero delegated agents (no agent/runtime controls exposed). Run hash rh1-ff81d94ea8f923bf independently computed with printf of frozen run-hash/v1 text and sha256sum. Checks actually performed: live source/PR/ownership reads; PDF theorem and complete exception list verified visually; hand derivation of CM trace repetition, ramification, quadratic ring and integer table; local read-only runner capability probe. No Rust tests, randomized experiment, target arithmetic, independent scientific review or aggregate CI/official workspace validator. No resource/admission or frozen contract changes. General realization open and standing unchanged. Next independently review the rational-cycle trace and equality premises and apply the sharpened test only to a complete certified rational cycle; obtain authorized delegated containment and actual sticky capture-to-replay integration before any paired dimension-130 dispatch. Do not repeat already qualified synthetic layers.
