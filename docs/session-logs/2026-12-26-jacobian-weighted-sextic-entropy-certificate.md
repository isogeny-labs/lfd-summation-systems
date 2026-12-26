# LFD-ECC2K130-JACOBIAN — weighted sextic entropy certificate

2026-12-26 UTC. Written conditional proof, not independent review, not a target execution or general Jacobian obstruction.

## Custody

Main 0002a4a47eae4558e3044dd03a4c3c40015ce661, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; main canonical blob b5955a0ad954aa779c1f8ed5f5e22b08d1887f40; docs and session-logs scoped AGENTS 404; branch root same. #165/#168/#173 merged, #722 open draft at 84cf16fc99bb124d6a58cb1c46de9c6e2e4dd907; ACTIVE-only writer claim dd7b8e77f225d0000e06d5bc619797bee7b67cf3; same-lead search identifies #722 as latest, old branch entries not treated as new writers. Workspace #936 open draft at d19c585feaaae674230145ee07d8f107e081ce25. Research-kb README 26c5d3324bb74cab6fbbeededd67dc01d6363104 accessible, exact lead PR search empty; standalone lead-atlas repository 404, historical workspace atlas PR evidence only, dedicated live catalog unavailable. Public search found adjacent lab pages and known Pinsker refinements (Fedotov–Harremoes–Topsoe, 2003, DOI 10.1109/TIT.2003.811927); no novelty asserted for generic entropy bounds. Local git ls-remote failed DNS; rustc and gh absent. Remote isolated branch. Frozen panel run 51890774316 job 160431446906 queued at both checks, zero artifacts; no duplicate dispatch.

## Proof

Inherit paired norm definitions and hypotheses from 2026-12-24-jacobian-paired-norm-entropy-gap.md (blob 802525a2dc59423e0bd35dc63892c58d73946a74) and quartic refinement (blob ac3545854ea478d744dd1351e7bcbfc897cea551). In particular m=65, T=393/2, Q=6419/4, C=sqrt(343), s=L^2, B=(T^2-s)/4225, U=T+L,V=T-L, x,y>0. For d_p,d_q in [0,2] the inherited weighted triangle plus bounded-deviation bound gives U*d_p+V*d_q >= 4(Q-s/65)/C. Also log N/65=log B-KL(u||p)-KL(u||q), N>=ell*131^7, ell=146505763881528721.

First prove the weaker-than-known but self-contained sextic Pinsker bound F(d)=d^2/2+d^4/36+d^6/648. Group by sign as in the quartic proof, delta=d/2. Binary divergence curvature at z satisfies 1/[z(1-z)] >= 4+16(z-1/2)^2+64(z-1/2)^4 by geometric series. In the twice-integrated expression, weight (delta-t) on [0,delta] has total delta^2/2, mean delta/3 and variance delta^2/18 after normalization. For any offset h, its weighted expectation of (h+t)^2 is >=delta^2/18; Jensen gives expectation of (h+t)^4 >=delta^4/324. Hence the integrated quartic contribution is >=64*delta^6/648=d^6/648; the earlier quadratic contribution is d^4/36. Thus KL>=F(d); d=0 equality. This is not the optimal sextic coefficient.

Retain the unequal weights rather than applying symmetric Cauchy to the fourth and sixth powers. Put s*=20079, L*=sqrt(s*), D*=27987/100, u*=338201/1000, v*=548/10. Exact square comparisons give 141700/1000<L*<141701/1000 and 4(Q-s*/65)/C>D*. For s>=s*, let h=s-s*. Since L-L*=h/(L+L*)<=h/282 and d_p-d_q<=2, we have
u* d_p+v* d_q >= U d_p+V d_q-2(L-L*) >= D*-(2/585+1/141)h.
Here C>18 bounds the decrease of 4(Q-s/65)/C by 2h/585. All relevant quantities are real; no parity or coefficient integrality is used beyond inherited norm.

F''>=1 on the real line. For any a,k and d, Taylor strong convexity and completing the square give F(d)>= k*d+F(a)-k*a-(F'(a)-k)^2/2. Choose lambda=256/100000, a=805/1000, b=14/100, k_p=lambda*u*, k_q=lambda*v*. Therefore
KL(u||p)+KL(u||q)>=K0-r*h
where r=lambda*(2/585+1/141)=2312/85921875<1/20000 and
K0=lambda*D*+F(a)-k_p*a-(F'(a)-k_p)^2/2+F(b)-k_q*b-(F'(b)-k_q)^2/2
=33038861900229925594143127/95551488000000000000000000 >3457/10000.
This is a rational dual certificate, no numerical minimizer assumption. Since positivity entails s<T^2, and T^2-s*<20000, the derivative of log B(s)+r*h is -1/(T^2-s)+r<0. Thus throughout s>=s*, log N/65<=log B(s*)-K0.

For M<=1026 inherited Holder implies s>=41203561/(2M)>20079 (41203561>2052*20079). Let k=3457/10000 and E4=1+k+k^2/2+k^3/6+k^4/24. Exact rational comparison (621/200)*E4-B(s*)=1609399819071841383/2704000000000000000000>0. Consequently N < (621/200)^65 < ell*131^7, last exact power inequality as in quartic proof. Contradiction. The conditional cutoff advances 1018 to 1026; one further admissible M residue, occurrence unknown. The inherited sixth-moment sufficient predicate is 1026*(7*M^2+14*S)^2>=64*M^5 for M>1026. No changes to frozen classifier or overlays.

## Checks, limits, next

Same-coordinator exact BigInt rational cross-products (connector arithmetic, no new scientific target computation): nine assertions passed: Holder endpoint, both square-root bounds, D* square bound (margin 1827203977/1690000), K0>k (margin 6712498629925594143127/95551488000000000000000000), slope, span, Taylor comparison, norm power. Zero-distance entropy control equality; strong-convexity support bound valid even if right side negative; M=1034 Holder alone does not reach s*, so no assertion of exclusion or survival by this certificate. No Rust execution, RNG, new experiment dispatch, independent review, frozen change or measured cut. Written conditional 28/317 normalized supports, 3640/41210 lifts; 426/585 conditional branches, 159 unresolved, 94 relaxed histograms, 0 solver-certified full branches unchanged. Next verify frozen-panel terminal receipt and reconcile 317 rows/28 written predictions, then separately version and qualify sixth/entropy overlay including 1026 with exact counters, censors and independently reviewed Gram premises. General realization, aggregate CI and official workspace regeneration open.

Run report: GPT-6.2; build/effort/session/cap unknown; one coordinator, zero delegates, one queued external job; no exposed effort or delegation override. run-hash/v1 SHA256 of model=gpt-6.2, version=unknown, thinking=unknown: rh1-ff81d94ea8f923bf (computed via sha256sum). Keep draft; release writer after publication.
