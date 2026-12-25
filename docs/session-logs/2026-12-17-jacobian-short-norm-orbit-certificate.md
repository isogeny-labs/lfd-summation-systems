# LFD-ECC2K130-JACOBIAN — bounded short-norm orbit and ideal certificate

2026-12-17 UTC. Written target-specific certificate, conditional on the authenticated fixed-form lattice and previous unit-signature results. No new norm-3..11 witness or full exclusion; no target dispatch. This advances the exact short-column question from the preceding elliptic compositum proof, not the closed norm-two or automorphism routes.

## Source custody and scope

Live main 848a4f55784e2dbe9d17d2a204ad74d25f170535, root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, main canonical 969c27251551f75bcf1c494cf0d72c4b5fc42a01 and branch canonical f6fefff783d5b89f425113d8e8c1e6c681a6ec60 read. Scoped docs and session-logs AGENTS 404. #165/#168/#173 merged; exact lead search returned the open draft #523, head 9753f433e7b7bf0c2805b1d8578467b72fb78df0 before ACTIVE-only writer claim 9a1d9613ebdaeaa368e4bdecedfe222bc4ef2302. No duplicate live matching draft; review list empty. Predecessor elliptic compositum proof blob b2e6f892028cc90f9b9f2e51aab4bdd5813421bf and archived norm-two summary read. Actual fixed-form source docs/ecc2k130-explicit-ppav.md blob 16616e3bf70a845d61181a3d767974508a556741; exact H v2 source blob e7333c0a18fe38f1cd424ba74988ba7bf5dd6e3b, its receipt, codifferent proof, and unit binding receipt blob 650ab9e7c5e0163ee06c925d6b3fabde7ff69442 reread. The prior receipt binds the exact H digest e01ecb571710b79dff8ee11033ad5c3218b5aaebe0b24c3131ed4b3655f6a452 and original principal digest 4ab7dd31504657e5ad4f180a96dbd9e5838d4cfaeb9c7fe7fccde26b988b94a4 to the same explicit_ppav archive blob 8b81c7415eafe7dc98d05ba4b84bd616a13b5333. Those hosted checks are inherited, not newly executed. No earlier unpublished proof recovered.

Workspace main 354a056b4c5221a75ef4ebe56b7838d23e2f80c3, AGENTS f424667ae419767404f759858daeb9c525eabc59 and ROUTER read. Workspace #432 open draft 983ef42f321114135c25ced933464e51b0d691cf before claim e811878eda6e31d6214c0bf4449783e517acb8f6, index blob 8ce32024feb06288a50367941993401fa6c291aa. Dedicated research-KB/atlas tools not exposed. Exact lead search found live workspace recovery blob 7a79fe33ca29674af5a3462223e3b2acd8cc269f and historical survey f333372088d5594863730105a074b84431d4ebb9, both fetched; atlas README path in crypto-autoresearcher returned 404. Public prior-art search for Hermitian lattice polarizations and elliptic-map genus bounds performed; relevant Hermitian lattice equivalence reference https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/articles/algebraic_obstruction.pdf (search excerpt only, not a new theorem dependence). No exhaustive novelty claim.

## 1. Exact Fourier coordinates on the actual H, not a surrogate

Write R=Z[alpha], alpha^2+alpha+2=0, beta=bar(alpha), F0=Q(alpha), z=zeta_131, K=F0(z), O=R[z], L=K^+. Use F=alpha*z, V=beta/z and t=2-z-z^-1. Let u be the archived real sign-correcting unit, m=(F-V)/(z-z^-1), and b=t*u*m. In the archived basis z^0,...,z^129 the Hermitian form is exactly

    h(v,w)=Tr_(K/F0)(b*bar(v)*w)/131.

Indeed Tr(t*z^(j-k))/131 gives the archived A_130 Cartan matrix, and multiplication by the real element u*m yields the exact H reconstruction. Its positivity and integrality are inherited from the source-bound fixed-form certificates. In particular b is totally positive and integral; algebraically

    b= -u*(z-1)*(F-V)/(z+1).

For any nonzero v in O (the integral columns of the original product/trace-zero model), define d=h(v,v) and g_j=h(v,z^j*v), j mod 131. The 131 conjugate columns have one relation, their sum zero, and every two distinct columns are F0-independent. Consequently

    g_0=d, g_(131-j)=bar(g_j), sum_j g_j=0,
    g_j in R, |g_j|^2<d^2 for j!=0.

Here strict Cauchy-Schwarz follows from z^j not belonging to F0. The Fourier element

    xi=sum_(j=0)^130 g_j*z^(-j)

is exactly b*v*bar(v): expand g_j as the relative trace over the 130 nontrivial roots and use finite Fourier orthogonality (sum over all 131 powers). Conversely for ANY tuple satisfying the conjugate symmetry and zero sum, evaluating this element at the nontrivial roots and taking inverse trace recovers the tuple, because the missing trivial-root eigenvalue is zero. Strict positivity of the 130 nontrivial eigenvalues is equivalent to total positivity of xi in L. No spectral rounding is authorized.

This replaces the dense 130 by 130, 119-decimal-digit H in a short-vector certificate by 65 pairs of small coefficients and a single algebraic element. Write g_j=A_j+B_j*alpha for j=1..65. Then

    d+sum_(j=1)^65 (2*A_j-B_j)=0,
    A_j^2-A_j*B_j+2*B_j^2 < d^2.

For d<=11 the latter implies |B_j|<=8, since 4*Norm(g_j)=(2*A_j-B_j)^2+7*B_j^2. These are finite exact bounds, not an efficient enumeration or an assertion any tuple survives.

## 2. Local and global tests; exact equivalence conditional on unit signatures

For a candidate tuple above with totally positive xi, put q=xi/b. A vector v in O with this Gram tuple exists if and only if q=v*bar(v) for some v in O.

The following ideal test is exact under the inherited full positive-unit quotient certificate (dimension one and the nonsquare positive unit which is the norm of a CM unit, #523):

1. Require q integral. Factor its nonzero ideal (q) in the maximal order O. At every conjugation-fixed prime P the valuation must be even. At each exchanged pair (P,bar(P)) the common valuation e permits exactly e+1 allocations of valuations in an integral ideal J; at fixed primes J has valuation e/2. Enumerate just these finite allocations, with no implication of practical speed.
2. Require at least one such J principal. If J=(w), then r=q/(w*bar(w)) is a totally positive unit of L.
3. Every totally positive unit is a norm of a CM unit under the inherited signature certificate: real squares are norms of real units, and the quotient by squares has order two with the nontrivial class already a CM-unit norm. Thus take an actual unit epsilon with epsilon*bar(epsilon)=r and v=w*epsilon. Conversely any actual v yields precisely one such principal allocation. To produce a witness, still require an explicit v and a direct exact norm check; a local test alone is not enough. Without the inherited unit certificate the residual unit-norm test must be retained explicitly.

For the actual b, z+1 and u are units and (F-V) has the squarefree ideal factorization from the earlier codifferent proof. Let a=263*146505763881528721. The principal ideal (b) has exponent one at the unique prime P_131 over 131, at both exchanged primes above the 263 collision, and at the conjugation-fixed inert collision prime P_ell over ell=146505763881528721, and zero elsewhere. At 131, F-V reduces to alpha-beta, a unit, and z-1 is a uniformizer. In particular necessary conditions on xi are:

    v_(P_131)(xi) odd and >=1,
    v_(P_ell)(xi) odd and >=1,
    v_(P_263)(xi), v_(bar(P_263))(xi) >=1.

For the latter collision evaluations, reduce the Laurent polynomial defining xi at alpha and z=(beta/alpha)^66 in the corresponding residue fields, with the two split embeddings at 263 and the inert quadratic embedding at ell. These are exact necessary zero tests; a zero modulo a prime does NOT establish the required odd valuation, integrality everywhere, positivity or principal allocation. At 131 the derivative at 1 is proportional to (alpha-beta)*sum_(j=1)^65 j*B_j (sign depends on exponent orientation). If this is nonzero modulo 131 then v_(P_131)(xi)=1; if zero, require the full odd-valuation test, not rejection solely from the derivative.

The algebraic norm is bounded independently of the entries of H:

    Norm_(L/Q)(b)=131*a,
    Norm_(K/Q)(v)=Norm_(L/Q)(q)
       <= (131*d/130)^130/(131*a).

The first equality follows from Norm_L(t)=131^2 and Norm_L(u*m)=a/131; the second inequality is AM-GM on the 130 positive nontrivial eigenvalues whose sum is 131*d. It is a finite bound on admissible ideal norms, not a useful full search resource guarantee.

## 3. Rigorous negative subfamilies for d=3..11

All-real Gram tuples are impossible for ANY nonzero integral v in this particular H. Indeed if all g_j are rational integers, xi is in Q(z+z^-1), because the conjugate-paired coefficients are equal. Its valuation at P_131 must be even: the cyclotomic extension Q(z)/Q(z+z^-1) is totally ramified quadratic at 131, and adjoining the quadratic F0 inert at 131 is unramified there. This contradicts the required odd valuation of xi=b*v*bar(v). The argument is about this actual trace coefficient; it is not a proof that real Gram matrices never occur in arbitrary elliptic-product lattices.

Also, no Gram tuple for d<=11 can have just one nonzero offdiagonal conjugate pair. The row sum forces 2*Re(g_j)=-d. If B_j!=0, then |g_j|^2 >= (d^2+7)/4. The 131 roots sample all directions at angular spacing 2*pi/131 since j!=0. One eigenvalue d+2*Re(g_j*z^(-j*k)) is at most d-2*|g_j|*cos(pi/131)<0: cos(pi/131)>99/100 by pi<4 and cos(x)>=1-x^2/2, and (99/100)^2*(121+7)>121. That eigenvalue cannot be the trivial-root zero. This contradicts positivity. Thus a positive tuple with only one offdiagonal pair in this range would have to be entirely real, already impossible by the valuation test. A tuple with no offdiagonal pair cannot satisfy the row sum. This retires the single-shift/real-Gram subsearch, not all tuples or the degree range.

## 4. Matched deductive controls and scope

Use a separate degree-three cyclotomic toy with the same quadratic R, z=zeta_3, t=3, b=t, v=1, and relative trace divided by 3. Then g=(2,-1,-1), xi=t, q=1, all local and principal-allocation tests pass. At 3 the valuation of this toy b is two, so the target odd-valuation restriction is not universal. A same-dimension positive tuple g=(10,-5,-5) gives xi=5t and q=5. The prime 5 is unramified and both quadratic characters (-7/5),(-3/5) are negative (3 and 2 are nonsquares mod 5). Thus its Frobenius is simultaneous conjugation in the biquadratic K and every prime above 5 is fixed by bar; q=5 has odd valuation at each, so no v exists. Positivity and coefficient bounds alone would incorrectly pass that tuple. These checks are algebraic by hand, not new scientific execution. For a real sparse target control g_0=4,g_1=g_130=-2 and other g_j=0, xi=2t is strictly positive, but v_(P_131)=2, so rejected. The same shape with a nonreal single pair is excluded in the range by the discrete spectral bound. Zero candidate excluded by d>0. Norm and local tests alone do not authenticate a principal generator.

The theorem covers original integral columns v of the archived H, i.e. maps factoring through the original polarized quotient b_map:E^130->B. It does NOT exhaust Hom(E,B), elliptic sources of other conductors, or every polarized member; rational lifts through the quotient may introduce denominators. A short integral vector would reject that specific ppav by the predecessor geometric degree obstruction, if all its premises hold. Absence of such columns is not a Jacobian construction. No actual full-range search, short vector, target theta section, or global Jacobian verdict. Do not infer the computational cost of ideal factorization/principal testing from the coefficient bound.

Next exact bounded iteration: recover the hash-bound H archive or regenerate the pinned H under existing limits, and use an exact reduced-basis short-vector witness/absence search or a bounded Fourier tuple filter (freeze cap, enumerate only a specified stratum, preserve censors). If a tuple passes necessary tests, obtain a certified principal allocation and explicit generator, then verify v^*Hv directly. A full absence certificate must cover all tuples or the entire original lattice, not just real/single-pair patterns. If this route is nondiscriminating, return to the calibrated inert line and actual theta section, without reopening the closed classes. General realization open, existing gates and standings unchanged.

## Run report

Model GPT-6.2; exact build, effort, session ID and concurrency cap unknown/not exposed. No effort override or delegation interface, peak one coordinator, zero delegates/hosted jobs. Run hash not recomputed (no provider session identity). Local git ls-remote failed DNS (Could not resolve host: github.com), Rust/Cargo/gh not on PATH. Connected isolated lead branches used instead of a local checkout. No random computation, seeds, benchmark, new Rust execution, independent review, aggregate CI or target dispatch. Actual validation: source inspection, Fourier orthogonality proof, exact local valuation, norm bound and matched written controls; repository publication checks separately reported. Keep draft, no merge requested.
