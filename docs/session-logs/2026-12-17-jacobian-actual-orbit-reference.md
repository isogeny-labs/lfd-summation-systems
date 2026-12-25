# Actual degree-three elliptic orbit reference and paired numerator

Lead LFD-ECC2K130-JACOBIAN only; 2026-12-17 UTC. Written exact control conditional on the inherited graph/Pic and symmetric-linearization certificates. No target dispatch or change in standing.

## Custody and bounded question

Current main 6adf75f7ee7d162e501e4f140aab39844caa2dcc, AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, main canonical 969c27251551f75bcf1c494cf0d72c4b5fc42a01, main ACTIVE c9544f1fa13b3016585108696c47d14326fdc8fa read. Scoped docs and session-log AGENTS returned 404. #165/#168/#173 merged; same-lead open search found #523 at 881a524018d5ec6f32296ad18617a0aa110df2fd before claim 6298fdb7f094c712bca9818144c8dca0d89607e2. Stale active markers #474/#436/#461 refer to merged PRs; the current writer was released. Workspace #432 draft edf8c002bfc6f230ff1785bb756b2f6109d3e20e before claim fbe449d58686b2456812d9695a33e0e298eaa1a4; root AGENTS f424667ae419767404f759858daeb9c525eabc59 and index eca135db0b7ac3ca28d49bb4f7d8108714f3045a read; scoped results AGENTS 404. Exact lead search over research-kb/knowledge/crypto-autoresearcher returned no hits; research-kb README and workspace routing and recovery-note search read (no target artifact recovered). Dedicated KB/atlas services not exposed. Fresh public prior-art search: https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/hom_velusqrt.html ; the implementation is restricted to curves admitting short Weierstrass models, and no characteristic-two target performance is inferred.

Read previous quotient-pole certificate 7a03fd8c7ef51bf63a496126ea812c9232f86425, orbit-restriction proof 5788c758b348e8f3f6538bd175f4b96e47565dfc, degree-three graph proof 2ad8835a2523c8a24d0b653bc725ff378d7fd29d, symmetric proof dba5b9529933dc4b1db89292246ce72674dbdefd and branch canonical 1ea5d8d08da7cfa7b291791be847561153dd503b. Question: construct an actual concentrated quotient reference, paired rational coefficient and C residue, not synthetic rational fixtures. Acceptance: actual canonical lift fixed, explicit reference divisor and regularity on the kernel, nonzero wrong-character pair matches the direct character orbit, invariant seed survives, no boundary point treated as zero. Failure of these identities rejects the control, not a target ppav.

## 1. Actual orbit and reference

Keep E:y^2+xy=x^3+1, H=[[2,1],[1,2]], T,S independent 3-torsion as previously frozen, alpha=x(T), s=x(S)=alpha^2. Over F256 use the archived field polynomial z^8+z^4+z^3+z+1; alpha=0x0d, s=0x51. The coset sections of O(3O) are f0=X+alpha Z, f1=Y+aX+bZ, f2=Y+(a+1)X+bZ. They have zero divisors G, S+G, -S+G for G=<T>. In the f0-invariant lift their characters are 1,lambda,lambda^2, with lambda primitive cubic. The section s_ij=(f_i external f_j+f_j external f_i)/d, d the diagonal section, is as frozen. The canonical symmetric lift on N makes s12 invariant, s01 and s02 nontrivial characters.

Use orbit i(P)=(P+S,P-S), base x=i(O). The diagonal never meets this orbit (2S!=O). Thus r0=i^*(f0 external f0/d) is a genuine nonzero section of i^*N with divisor (S+G)+(-S+G); it is invariant under G. It is a trivializing section along G, not a global graph numerator on E^2. Let pi:E->E'=E/G be normalized, S'=pi(S) of order 3. The ACTUAL equivariant descended orbit bundle is O([S']+[-S']), because its invariant section r0 descends with precisely that divisor. Its degree is 2 and Pic sum is zero. Let W' be the unique nonzero geometric 2-torsion of the ordinary E', x'(W')=0; normalized coordinates a1'=1,a3'=0. Write h=x'∘pi=U/f^2, f=X+alpha, U=X^3+(alpha^2+alpha)X and b0=h(s) nonzero. These are the same normalized Velu data as the previous proof. Then
    q=h/(h-b0), div(q)=pi^*(2[W']-[S']-[-S']).
The new reference r=r0*q has divisor pi^*(2[W']), is invariant, and agrees with r0 at every point of G because q=1 there (h has poles at G). Both references are nonzero at all kernel points. Thus g_ij(P)=i^*s_ij(P)/r(P) is an actual coefficient in the chosen normalized fiber frame, regular on G, with poles bounded by 2*pi^*[W']. Its values on G are exactly the canonical lifted section coefficients at x, not values of an arbitrary descent. At any apparent affine 0/0 outside G use the rational continuation, not a point-membership conclusion.

## 2. Exact paired rational function and cancellation

Write x_+=x(P+S), x_-=x(P-S), rho_j=f_j/f0. Inversion exchanges rho1 and rho2 and fixes rho0=1. For s01, g01(P)=(rho1(P+S)+rho1(P-S))/q. Since rho1+rho2=x/(x+alpha), the sign pair is
    R01(X) = (h-b0)/h * (x_+/(x_++alpha)+x_-/(x_-+alpha)).
The same holds for R02. For s12, inversion of P exchanges the two coordinates and negates both, preserving the numerator and the reference ratio; hence R12 is identically zero as a rational function, not merely zero at G.

For the binary curve, generic chord formulas give
    x_++x_- = s X/(X+s)^2,
    x_+ x_- = (1+X^2 s^2)/(X+s)^2.
For direct derivation put d0=X+s, t=y(S), z=sY+Xt+Xs*d0; then x_+=z/d0^2 and x_-= (z+sX)/d0^2. Using Y^2+XY=X^3+1 and t^2+st=s^3+1 gives z^2+sX*z=d0^2*(1+X^2 s^2). Thus the uncompressed pair is alpha*s*X/D2(X), with
    D2=1+X^2 s^2+alpha*s*X+alpha^2*(X+s)^2,
    k=s^2+alpha^2 != 0.
The two roots of D2 are the two x-coordinates of the other sign-pairs in (S+G) union (-S+G), besides x(S)=s: they are exactly the points where one x_± is alpha. They are distinct, nonzero, and neither is s, since these six points are distinct non-2-torsion and x is unramified there. The quotient fiber over x'=b0 has these three distinct x-coordinates (pi etale and S' not 2-torsion). Both monic cubics therefore agree:
    U-b0*f^2 = (X+s)*D2/k.
Substitution gives the actual concentrated pair and its C in the previous n=2 convention:
    R01=R02=(alpha*s/k)*X*(X+s)/U,
    C01=C02=(alpha*s/k)*X*(X+s)*U,
    C12=0.
In fact U=X*(X^2+s+alpha), so the reduced pair is (alpha*s/k)*(X+s)/(X^2+s+alpha), of denominator degree 2 rather than the prior upper bound 6. No cancellation of X+s remains: s^2+s+alpha is nonzero by the frozen quartic alpha^4+alpha^3+1=0 (equivalently by the frozen bytes 0xb1 != 0x5c). This is actual cancellation on this orbit/control only; its kernel rank is 1, so even here degree 2 is not below the dense kernel rank.

## 3. Direct character and residue controls

Let z0=s/(s+alpha). At x=(S,-S), rho1(S)=rho2(-S)=0 and rho2(S)=rho1(-S)=z0!=0. Thus g01(O)=g02(O)=z0 and g12(O)=z0^2. The order-three character orbit gives g01(T)+g01(-T)=(lambda+lambda^2)z0=z0, likewise g02; g12(T)+g12(-T)=0. It is independent of which primitive root is named lambda. Consequently the full canonical projector kills s01 and s02 but gives the nonzero s12 coefficient z0^2. The symmetric wrong-character sum s01+s02 gives zero pair and zero origin value on this particular orbit, so it is NOT a discriminating character test at this base point; the individual wrong-character controls are necessary. A zero paired trace is not evidence of a zero section.

Independently using U(alpha)=alpha^2, f'=1 and k=(s+alpha)^2, the actual polynomial formula gives
    R01(alpha)=(alpha*s/k)*alpha*(alpha+s)/alpha^2=z0,
    C01(alpha)=alpha^4*z0.
The top coefficient formula for m=1,n=2,c=1 gives C01(alpha)/alpha^4=z0, and gives zero for C12. This matches the direct orbit character calculation. These are exact identities; z0=alpha/(alpha+1)=alpha^4 by the quartic, which is 0xb1 in the frozen byte representation. No separate isogeny numerator input is needed for the final residue check once actual C mod f is supplied. Note that q is invariant and normalized at G; replacing it with a character-twisted reference would no longer certify this canonical projector.

## 4. Disposition and replay

This supplies a symbolic actual geometric reference, concentrated divisor and polynomial numerator for the previously missing small-control obligation, including nonzero paired trace for wrong-character sections and exact cancellation. It does not supply the calibrated target kernel, target C, target section/chart or a general rank reduction. Target inert p=146505763881528721, m=73252881940764360; no target extrapolation. Next pinned Rust 1.85.1 replay on the unchanged F256 curve and T,S: compare direct chord x sums/products (censor P=±S and O for affine formulas), normalized reference values at G, actual C and reduced R on all regular charts, direct character projection and wrong-character controls; compare actual local regularized kernel values separately. Preserve censored and pole counts, do not identify a pole or chart failure with zero. Then recover calibrated target line and actual coefficient under unchanged gates. General Jacobian realization and independent scientific review remain open.

## Run report

GPT-6.2; exact build, reasoning effort, provider session and worker cap not exposed; no override/delegation interface found, peak one coordinator and zero hosted jobs. Local git ls-remote failed DNS (Could not resolve host: github.com); rustc/cargo/gh absent on PATH. Connected isolated branches used in lieu of local worktree. Written exact identities and same-coordinator matched controls only; no fresh Rust execution, RNG/seed manifest, benchmark, independent reviewer, aggregate CI or target dispatch. No merge requested, gates unchanged.
