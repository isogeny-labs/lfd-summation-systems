# LFD-ECC2K130-JACOBIAN — rational interval lattice-distance dual certificate

2026-12-25 UTC. Written conditional certificate for the next outward-rounded filter; not a target computation or a new support exclusion.

## Preflight and custody

Main b071f987cd338c90c9c701252dc6d975cdb9532a (PR base), canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc; root AGENTS on both refs 16dce767a08cc83c1157f1f9f2465051ba118615, docs/AGENTS and docs/session-logs/AGENTS returned 404; goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd inspected. #165/#168/#173 merged, #700 open non-draft held unchanged. #709 open draft at 188a764569e1b034183b9fce752fb9047aa90777, released line claimed at 1d8a561871421eac39d814b0b95f1c435c7ccef2. Older active-looking entries #474/#436/#461 verified merged. Prior scalar dual blob 79528caca165199b5e807b10d1861595981a19d8 and canonical checkpoint read. Workspace #876 draft 67cfb351625ee9460bc10efd9032c6e51188df09, source record blob 50d627bc4fe9cb3cd49c45ecffb328c76d4e547f with 334 entries. Research-kb README 26c5d3324bb74cab6fbbeededd67dc01d6363104 accessible; exact lead searches in research-kb and crypto-autoresearcher returned no matches, workspace ROUTER identifies lead atlas, dedicated query interface not exposed; no absence or novelty claim. Public search returned general lab pages, not this checkpoint. Connected GitHub used as isolated lead-specific branch; local git ls-remote failed DNS (exit 128); rustc/cargo absent. V3.1 job 159902420515 preflight queued, no artifacts; second read: [{"id":159902420515,"status":"queued","conclusion":null}], artifacts 0. No duplicate dispatch.

## Theorem: exact interval-box distance by a one-dimensional rational witness

Retain the inherited affine parity lattice Lambda = {p+2z : z integer, sum z=K}, K=(-d-sum p)/2 an integer, and centre C_t. If K is nonintegral Lambda is empty. For a fixed rational weight t, suppose independently certified rational intervals I_j=[l_j,r_j] enclose u_j=(C_t,j-p_j)/2. Define f_j(n)=dist(n,I_j)^2 for integer n, and

    F = min_{z integer, sum z=K} sum_j f_j(z_j).

Every true centre in the box satisfies dist(C_t,Lambda)^2 >= 4F. The box relaxes correlations and the true centre's row sum, so F need not equal the true distance squared divided by four.

For every rational multiplier lambda, define

    G(lambda)=sum_j min_{n integer}(f_j(n)+lambda*n)-lambda*K.

Then G(lambda)<=F, directly by summing the individual inequalities at any admissible vector. No correctness assumption about how lambda was selected is required.

Moreover F=max_lambda G(lambda) with an attaining rational lambda. Proof: f_j is convex, so its integer increments Delta_j(n)=f_j(n+1)-f_j(n) are nondecreasing. Finite intervals make the objective coercive, so an optimum z exists. Moving one unit from i to j cannot improve it, which gives Delta_i(z_i-1)<=Delta_j(z_j) for i!=j, and convexity gives it also for i=j. Hence max_i Delta_i(z_i-1)<=min_j Delta_j(z_j). Any rational lambda in [ -min_j Delta_j(z_j), -max_i Delta_i(z_i-1)] satisfies Delta_j(z_j-1)+lambda<=0<=Delta_j(z_j)+lambda for every j. Monotonicity proves z_j globally minimizes the individual term, and equality follows after summing. Conversely any claimed vector with sum K and these inequalities certifies the exact box optimum. Ties are valid, not a rounding failure.

Each inner minimum has a constant-size exact rational check. In n<=floor(l_j), the objective is (n-l_j)^2+lambda*n; check floor and ceil of l_j-lambda/2, each clamped above by floor(l_j). In n>=ceil(r_j), use (n-r_j)^2+lambda*n and clamp floor/ceil of r_j-lambda/2 below by ceil(r_j). In ceil(l_j)<=n<=floor(r_j), if nonempty, the objective is lambda*n; check both integer endpoints. These three sets cover Z, even with integer boundaries or an interval containing no integer. All arithmetic is rational. At most six candidates per coordinate; this counts evaluations, not a bit-complexity or measured performance claim. The verifier needs neither exact Fourier-centre ordering nor a globally optimal primal vector. A nonoptimal G is still safe; max(0,G) improves a negative certificate.

## Binding to the previous scalar norm certificate

For q=131, m=65, k=m(m-1), the weighted variance lower bound J(t)>=q*dist(C_t,Lambda)^2/4+4t(1-t)W_c implies J(t)>=q*max(0,G)+4t(1-t)W_c. If Abar,Bbar are certified upper bounds on the two trace caps and Wlow<=W_c is a certified lower bound (also use zero if larger), an outward upper bound is

    Hbar=t*Abar+(1-t)*Bbar-[q*max(0,G)+4t(1-t)*max(0,Wlow)]/k.

Hbar<=0 excludes strict positivity, without squaring. Otherwise for 0<t<1, N^2 <= [Hbar^2/(4t(1-t))]^m. Compare strictly against the applicable inherited norm lower bound by exact rational cross multiplication. Equality is not rejection. The interval box may be loose; failure to reject says nothing about realization. No exact continuum claim, no unverified floating floor or sort, no changes to frozen panel or acceptance rules. Enclosures of Fourier inputs and all trace/variance quantities must themselves be independently justified; this theorem does not supply those enclosures.

## Written controls

Take m=3, K=1, intervals [1/6,1/2], [1/3,1/3], [1/3,1/3]. They contain the row-sum-compatible midpoint u=(1/3,1/3,1/3). Independent minima sum to 1/4 (all n=0, wrong sum). At lambda=-1/4, the first term is minimized by n=1 with value 0; its n=0 value is 1/36 and its neighboring increments after adding lambda straddle zero (2/9-1/4<0, 2-1/4>0). For the two singleton intervals n=0 minimizes with value 1/9; neighboring increments after adding lambda are -5/3-1/4<0 and 1/3-1/4>0. Thus G=2/9+1/4=17/36, attained at z=(1,0,0), establishing exactness for the box. The midpoint squared distance is 2/3 (same nearest vectors); Euclidean Lipschitz lower bound with radius 1/6 is (sqrt(2/3)-1/6)^2=25/36-sqrt(2/3)/3<17/36 since sqrt(2/3)>2/3. This strictly strengthens that earlier interval certificate for the synthetic box; not a claim of universal strict improvement or target applicability. At singleton intervals with u=(1/3,1/3,1/3), lambda=-1/3 yields G=2/3, verifying point-box equality and ties. At lambda=0 the first control returns 1/4, a safe weaker bound; illustrates incomplete certificate selection. For interval [0,1], lambda=0, all n=0,1 minimize, checking integral boundary overlap. These are hand-checked rational controls only.

## Disposition and run report

Same-coordinator written checks: exchange signs and multiplier endpoints, all three integer domains including empty middle and ties, exact rational arithmetic of controls, bound direction, zero/strict/equality branches. No independent scientific review, Rust, target computation, RNG, solver, benchmark or frozen change. Counts unchanged: 16/317 written conditional supports,2080 signed lifts,426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified. GPT-6.2; exact served build, effort, provider session ID and concurrency cap unavailable; one coordinator, zero delegates/new jobs, no exposed effort override. Run hash rh1-ff81d94ea8f923bf computed from SHA-256 of frozen run-hash/v1 text with model=gpt-6.2, version=unknown, thinking=unknown (unknowns explicit). Next terminal V3.1 cross-certificate, frozen panel/overlays, then independent review and separately pinned rational interval multiplier verifier with matched controls and outward input arithmetic. General realization, aggregate CI, official workspace regeneration and ICU/exact-reader/root/VIPR gates remain open. Keep draft; no merge.
