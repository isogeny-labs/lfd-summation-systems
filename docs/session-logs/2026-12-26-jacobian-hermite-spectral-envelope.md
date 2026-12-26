# LFD-ECC2K130-JACOBIAN — quadratic Hermite spectral envelope

2026-12-26 UTC. Written conditional obstruction for inherited (d,e)=(3,7) Gram model only.

## Custody

Default main canonical blob b5955a0ad954aa779c1f8ed5f5e22b08d1887f40, AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; docs/AGENTS and session-logs/AGENTS return 404. #165/#168/#173 merged; #722 open draft head 90f604cd72f32c7f935650fbd27366fdb0884ae9, previous proof blob 9e6ae69a255b8ba33ebfda72035abcad85d80071, ACTIVE ownership acquired a88ae1e3702324a7dad0aeaec096d53453408755. Previous reported but unverified 1098 proposal had no remote artifact; no promotion. Exact lead searches in research-kb, knowledge, crypto-autoresearcher, lead-atlas returned empty; dedicated KB/atlas tools unavailable. Public search unrelated. Git ls-remote DNS failure, rustc and gh absent; isolated remote branch used. Panel 51890774316 job 160431446906 queued, zero artifacts at startup. No duplicate dispatch.

## Proof

Use the prior premises m=65, T=393/2, Q=6419/4, 0<=c_i<=D=93/5, x_i=a_i+c_i>0, y_i=a_i-c_i>0, sum a_i=T, sum c_i=L, sum c_i^2=Q. N=prod x_i y_i >= N0=ell*131^7, ell=146505763881528721. Inherited Holder L^2>=41203561/(2M).

For lambda=7/5 define f(c)=max_{a>c}[log(a^2-c^2)-lambda*a]. Strict concavity in a and endpoint limits give unique maximizer a=(1+s)/lambda, s=sqrt(1+lambda^2*c^2). Thus f(c)=log(2(1+s)/lambda^2)-(1+s), f'=-lambda^2*c/(1+s), f''=-lambda^2/[s(1+s)], f'''=lambda^4*c*(1+2s)/[s^3*(1+s)^2]>=0.

Let r=20/21. Then s(r)=5/3, f(r)=log(400/147)-8/3 and f'(r)=-7/10. Hermite interpolation at r (double node) and D gives f(c)<=f(r)+f'(r)(c-r)+A_exact*(c-r)^2 on [0,D], where A_exact=(f(D)-f(r)-f'(r)*(D-r))/(D-r)^2. Indeed the interpolation remainder is f'''(xi)*(c-r)^2*(c-D)/6<=0 (nodes by equality). This uses exact energy, unlike a linear interpolation of log tangents.

For f(D), the supporting log tangents at x0=38, y0=190/261 have reciprocal sum lambda; consequently f(D)<=log(7220/261)+(1/38-261/190)*D-2. Exact rational bounds are -16657/10000<f(r)<-16656/10000 and f(D)<-237409/10000. Hence A_exact < -5359179/171680450 < -3121/100000=Abar. No bound on the sign of (c-r) is needed because f'(r) is exact and (c-r)^2>=0.

Sum to obtain log N <= J(L)=lambda*T-65*16656/10000-(7/10)*(L-65*r)+Abar*(Q-2*r*L+65*r^2). Slope -33629/52500<0. For L>=661/5, J(L)<=12976692373/176400000<368/5. But 6*N0>7*2^106 and log 2>693/1000, log(7/6)>2/13 imply log N0>106*693/1000+2/13>368/5. Contradiction. Exact Holder comparison 2*1178*(661/5)^2<41203561 forces L>661/5 for M<=1178. Next residue 1186 does not reach this endpoint, not a feasibility result. Conditional cutoff 1066->1178 (14 further admissible residue values, occurrence unmeasured). Inherited sixth sufficient predicate 1178*(7M^2+14S)^2>=64*M^5 for M>1178. No frozen classifier changed.

## Exact validation

For rational z>1 set t=(z-1)/(z+1), S=2 sum_{j=0}^{11} t^(2j+1)/(2j+1). S<log z<=S+2*t^25/[25*(1-t^2)]. Use z=400/147, 2, 7220/4176 (log(7220/261)=4 log 2+log(7220/4176)). Exact rational cross-products via coordinator BigInt: 12/12 passed: f(r) lower, upper; f(D) upper; Abar comparison; slope; endpoint; log2 lower; integer norm; logNorm; Holder endpoint and next-residue nonreach; reciprocal sum. Symbolic controls: Hermite equality at r,D before outward rounding; f'(0)=0 and f''(0)=-lambda^2/2; sign of remainder nonpositive for every c in domain, including c<r. Exploratory floating point selected rational parameters, not target computation. No Rust target execution, RNG, independent review, frozen change, or measured support/branch cut. This is a written proof, not an executable target classifier.

## Run report / next

28/317 written conditional supports,3640/41210 signed lifts,426/585 conditional branches,159 unresolved,94 histograms,0 solver-certified full branches unchanged. Next verify terminal original panel and all 28 predictions, then separately qualify a versioned 1178 overlay under unchanged Rust 1.85.1/512 MiB/90s limits and independently review inherited Gram/Holder premises and Hermite proof. General realization, aggregate CI, official workspace regeneration remain open. GPT-6.2; exact build/effort/session/cap unknown; one coordinator zero delegates, no exposed overrides; run hash not recomputed. Keep draft, release writer.
