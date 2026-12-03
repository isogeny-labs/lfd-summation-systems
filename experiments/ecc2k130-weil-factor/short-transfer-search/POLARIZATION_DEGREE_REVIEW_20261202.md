# Polarization and degree-form review

2026-12-02. LFD-ECC2K130-SHORT-TRANSFER only. Conditional source-level derivation checking the degree-form premise of #351 against the pinned ppav and trace-kernel identifications. No new numerical witness or independent external review.

## Exact identities

Write C for Cartan(A_130), A for multiplication by alpha in the ordered (1,alpha) power basis, M for multiplication by u*m, and O for the maximal order. Then

    A = [[0,-2I],[I,-I]],    barA = -I-A,
    Omega0 = [[0,C],[-C,0]], Omega = Omega0*M.

Direct block multiplication gives A^t*Omega0 = Omega0*barA. As M commutes with A and barA, A^t*Omega = Omega*barA. The archived constructor checks Omega alternating. Consequently the symmetric Gram in search.py is exactly

    G = Omega*A + (Omega*A)^t
      = Omega*(A-barA)
      = Omega*(2A+I).

This is an equality of rational matrices on the ambient module, not an assertion that alpha acts integrally on all of B. For c in H, alpha*c is in I by definition of H, so q(c)=Omega(c,alpha*c)=c^t*G*c/2 is an integer using integrality of the principal form on I. The same formula applies to a fraction n/263, with the degree scaling by 263^2, not 263.

Positivity of this particular quadratic form can be checked without a dense Cholesky computation. Put S0=Omega0*(2A+I). Its blocks are [[2C,-C],[-C,4C]]: C is positive definite and the two-by-two coefficient matrix has positive leading entry and determinant 7. As G=S0*M is symmetric, M is self-adjoint for S0. The eigenvalues of M in the real representation of the CM field are precisely the real embeddings of u*m, each repeated twice. Thus the pinned sign certificate for u*m implies G positive definite, and restriction to H preserves positivity. This is a source-level implication, not a fresh execution of the rational Taylor enclosure or cyclotomic unit expansion in ppav_unit.py.

There is a short determinant derivation independent of computing the full reduced Gram matrix: det(2A+I)=7^130, from the two-by-two matrix [[1,-4],[2,-1]]. The pinned norm/index identity gives det(Omega)=D^2 on O, where D=263*p2. Hence det(G|O)=D^2*7^130. Changing to any integral basis of H, whose index over O is 263, divides that determinant by 263^2:

    det(G|H) = 7^130*p2^2.

This agrees symbolically with full_lattice.py and the input to #136. It does not replay the generator gcd, archived matrix hash, unit norm or determinant receipt. The determinant formula itself needs the specified polarization and lattice index, not a genus-130 curve.

## Degree versus geometry

On the elliptic module with oriented basis (1,alpha), the canonical polarization pairing has value 1. For a nonzero homomorphism h:E_L->B_L, the pullback of the pinned polarization is q(c) times the elliptic principal polarization, by functoriality of the alternating form. In particular q(c)>0 is a well-defined polarization degree coefficient on the ppav even before Jacobian recognition; it is not the degree of h as a finite map to its image. Under the additional assumption that the polarized B is J(C) over F2, the polarized dual h^dagger followed after the Abel-Jacobi morphism C_L->J(C)_L is a nonconstant f:C_L->E_L. A rational base point exists by the Weil bound at L=F_(2^131). The universal property gives f_*=h^dagger and hence f^*=h with canonical polarizations. The identity f_* f^*=[deg(f)] (finite curve maps including inseparable degree) yields deg(f)=q(c). This confirms the degree normalization in #351 but does not show that f can be evaluated from the module representation or that B is a Jacobian.

The existing Rust pairing code takes the fixed multiplier numerator W=131*u*m and uses denominator 131*263^2 for the fractional numerator, consistent with this scaling. Its actual prior executed qualification is the separate #309 receipt, 16/16 tests. No test is reclassified as fresh execution here. The prior normalized action proof is unchanged: the actual scalar relative to psi differs from the normalized residue by zeta_r-1, a unit at r.

## Disposition

The source-level degree and determinant implications are now explicit. No degree <=58 target-preserving witness, Jacobian recognition, evaluatable map, or whole-method improvement is established. The degree-58 existence bound concerns H without an action restriction; degree-115 is only an upper bound in the zero-action sublattice. The historical degree-1163 vector remains the archived explicit witness. No mathematical inference about the minimum follows from the previously censored search.

Next iteration: independent mathematical review of the model/degree/action chain and a bounded-certificate receipt explicitly requiring q<=58 with exact pinned membership, degree and nonzero target action. Do not repeat verifier-only qualifications absent a material gap; no new search without the applicable execution and resource gates. Preserve the original exact inputs, historical timeouts and both geometry/cost gates.

## Run report

Model GPT-6.2; version, effort and concurrency cap not exposed; peak one coordinator, no delegation or runtime effort controls; run hash unavailable. Session 2026-12-02 polarization review. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; docs, experiments, parent, lead and verifier scoped AGENTS return 404. Startup main 8d62ba66b228c7549ab954e474e24ba4e42629f5. Live #133/#134/#136/#164/#170/#174/#342/#350/#351 merged; #351 report says writer released. #350's active line was stale; no same-lead open draft on search. Tracking-only commit 23599648b9ec7998b1142f3f0ac3ec1421022cdd and dedicated draft #358. Isolated remote branch, single integration writer. Local git ls-remote failed DNS (Could not resolve host: github.com); command -v rustc/cargo/gh returned no path. Connected GitHub reads/writes used. No new scientific computation, randomized experiment, timing run, paid compute or independent worker review.

Live inputs: explicit ppav note 16616e3bf70a845d61181a3d767974508a556741; constructor fa31f60ac18861703c82733c260043c218a03c09; unit source 9eecd45721f1e6acfeadff6c671c497d269700e3; two-conjugate note 02232cb563c674e271710d4134bfb47e3b84821e; search.py 7954fb5e83bbe3c6609616068b6cb4354133de2e; full_lattice.py 481aa4712e9df3398af4d4a6414be28e902bfa16; report 8f00d42adeb394b0234e8682bfcae2bb9974dc7a; target bound 24be90b3d05122e2608f507f61287aea2fd69bfc; #351 proof 161d7067a5b9d1bc567631d94a35fed9fb3351b3; Rust degree_pairing.rs 6e37bc3e4e26a9cbf7ace7635f3ba4c1be3be8fd; valuation.rs dfce95ed9d5ddbb59d33527c7fb981cd13cd6760; historical CI receipt bb299a24c4f560c10db691c553dd6c2140fe2ffb; relevant session 2026-11-28 be9ac2050694067e1efa57bf9b6704c9ca39bb8f (2026-12-02 session path 404). Checks executed: symbolic block identities and positivity/determinant reasoning, source comparison and live custody state; no Rust replay.

Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0 and results index 9c5f69cad8b4ed21163f274331603a728788260e read, no same-lead indexed result. No new landed numerical result to promote. Research-KB README b4b845e3151e764c7542c0b82c29b13f653b236c, knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b read; live KB/atlas query not available, repository search is not exhaustive. Release bounded writer upon publication; retain draft and open scientific gate.
