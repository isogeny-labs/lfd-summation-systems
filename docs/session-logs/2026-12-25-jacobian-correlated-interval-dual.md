# LFD-ECC2K130-JACOBIAN — row-sum correlated interval-distance certificate

2026-12-25 UTC. Conditional written mathematical refinement, not a target-panel execution or a Jacobian verdict.

## Custody and ownership

Main 2ff2ab3d73188d5360a27757c22cda430a906aa9, root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs/AGENTS and docs/session-logs/AGENTS return 404. #165/#168/#173 merged; #709 merged externally at ee9c30604c8de9fd1252e1003a05f775eb34fbdd (head 71e3e28aeeace1450a74d154e01bd5fe7c9c234a), canonical main blob eb9dc69373dc9c0d993269b2e540d38d338fe99a and prior rational box proof 92a388848325df11035a9cc74a6068743ef60c73 present. Its writer was released; #700 is review-held non-draft and untouched. Live lead PR search found no other open draft before claim. New isolated branch, tracking-only commit 682197a78422f7782a9cd322a554ac3a5d14cd2e, draft #717 and PR binding f4adc9dfe71d308b124925e1ea047128648e4296. Workspace #876 draft at 9b7bc536b528534589c96f1fbf6ff50bf858a452; 335 prior checkpoints. Recovery note blob 7a79fe33ca29674af5a3462223e3b2acd8cc269f and ROUTER 65aae7756bdbcfeed73266f8f968ab4ef481a3d0 checked. Research-kb README 26c5d3324bb74cab6fbbeededd67dc01d6363104 accessible; exact lead searches in research-kb and crypto-autoresearcher returned zero hits; dedicated KB/atlas and agent interfaces not exposed. No claim of novelty from this. Public search returned general lab papers; canonical source/PR corroborated using connected GitHub. V3.1 run 51725617007 first check queued, zero artifacts; second check [{"id":159902420515,"status":"queued","conclusion":null}]; artifacts 0. No duplicate dispatch. 

## Preserve the known affine constraint on the Fourier centre

By the inverse cosine transform in the earlier simplex proof, both C^- and C^+ have sum -d, so C_t=t C^-+(1-t) C^+ also has sum -d. For parity representative p and K=(-d-sum p)/2 integral, the true u=(C_t-p)/2 satisfies sum u=K. The previous box certificate discarded this known identity. Let rational intervals [l_j,r_j] enclose u_j. Define

    F_corr = min { sum_j (n_j-v_j)^2 :
        n in Z^m, sum n=K, l_j<=v_j<=r_j, sum v=K }.

If the box is consistent with sum v=K, this is attained (compact v, coercive n), and F_box<=F_corr<=dist(C_t,Lambda)^2/4. If sum l>K or sum r<K then the claimed enclosure and row-sum identity conflict: flag invalid evidence, do not label it a scientific exclusion. Nonintegral K is the separate empty parity-lattice case.

For rational multipliers lambda and mu, define

    h_j(n)=min_{v in [l_j,r_j]} [(n-v)^2+mu*v+lambda*n]
    G(lambda,mu)=sum_j min_{n in Z} h_j(n) - (lambda+mu)*K.

Weak duality is immediate: for any admissible (n,v), summing the individual lower bounds cancels both multipliers by the two row sums. Therefore dist(C_t,Lambda)^2 >= 4 max(0,G). No assumptions on the multiplier search are needed. With mu=0 this is precisely the prior rational interval-box dual, so retaining its witnesses and the new ones can only strengthen the certified bound. No assertion of strong duality for the mixed integer-continuous problem is made.

## Exact constant-size verification

For a fixed integer n, v*=clamp(n-mu/2,l_j,r_j), by the derivative in v. Breakpoints in n are a=l_j+mu/2 and b=r_j+mu/2. The three closed domains (overlap at integer endpoints is harmless) are

    n<=floor(a): h=(n-l_j)^2+mu*l_j+lambda*n
    ceil(a)<=n<=floor(b): h=(mu+lambda)*n-mu^2/4
    n>=ceil(b): h=(n-r_j)^2+mu*r_j+lambda*n.

In the first domain evaluate floor/ceil of l_j-lambda/2, each clamped above by floor(a); in the third evaluate floor/ceil of r_j-lambda/2, each clamped below by ceil(b). In a nonempty middle domain evaluate both integer endpoints. Convex quadratics and affine minimization prove that these at most six candidates per coordinate give the exact inner minimum. This counts evaluations (390 for m=65), not bit complexity. Rational arithmetic only, including negative floors/ceils, empty middle domains, ties and singleton intervals. No rounded ordering of algebraic coordinates needed.

An independent optional preprocessor may replace l_j by max(l_j,K-sum_{k!=j}r_k) and r_j by min(r_j,K-sum_{k!=j}l_k); these are exact coordinate projections of the constrained box. The correlated dual can strictly improve even after this tightening.

## Exact separating control, including positive and equality controls

m=3, K=1, all three intervals [0,1/2]. Tightening leaves all intervals unchanged (K-1=0, K-0=1). In the uncoupled box any integer vector of sum 1 has at least one positive coordinate n>=1, hence cost >=1/4; n=(1,0,0), v=(1/2,0,0) attains 1/4, but v has wrong row sum. In the correlated box n=(1,0,0), v=(1/2,1/4,1/4) attains 3/8.

Take mu=-1/2, lambda=-1/16. For each coordinate n<=-1, v*=0 and h=n^2-n/16>0; n=0 gives v*=1/4 and h=-1/16; n>=1, v*=1/2 and h=n(n-1)-n/16, equal to -1/16 at n=1 and positive for n>=2. Thus all three minima are -1/16 and G=-3/16+9/16=3/8. This proves exact F_corr=3/8 for the control, a 50% stronger squared-distance lower bound than the prior exact box optimum. It does not establish exactness for arbitrary boxes. At the same point box v=(1/2,1/4,1/4), the certificate remains valid and attains its true distance; on the original interval box, at lambda=mu=0 the inner minima vanish, a safe incomplete bound. For m=2,K=1 and singleton intervals [0,0],[1,1], both multipliers zero give G=0, exact for the integral centre; no false rejection from the distance step. Inconsistent box [0,0],[0,0],K=1 is an evidence-integrity failure. These are same-coordinator written controls, not target counts.

## Binding and scope

Use q=131,m=65,k=m(m-1) and the inherited scalar norm certificate. If Abar,Bbar are outward upper trace caps and Wlow is an outward lower variance bound, the new safe upper envelope is

    Hbar=t*Abar+(1-t)*Bbar
       -[q*max(0,G(lambda,mu))+4*t*(1-t)*max(0,Wlow)]/k.

For 0<t<1, Hbar<=0 excludes strict positivity, otherwise N^2<=[Hbar^2/(4*t*(1-t))]^m. Use strict comparison with an applicable independently certified norm lower bound; equality retained. Require certified outward intervals and norm/valuation gates exactly as before. No continuum optimization, stronger general nonexistence claim or target exclusion. If the new witness cannot improve a bound, retain the previous one. No frozen treatment changed.

## Disposition and run report

Same-coordinator written verification: affine row sum from inverse DFT, both multiplier signs, clamped quadratic minimizer and candidate coverage, exact separating/attaining control (1/4 versus 3/8), point/zero/inconsistent controls, monotonic bound direction and strict/equality handling. No Rust compilation, scientific computation, RNG, benchmark, independent scientific review, dispatch or frozen change. Counts remain 16/317 written conditional supports, 2080 labeled lifts, 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified. Model GPT-6.2; served build, effort, provider session ID and concurrency cap not exposed; one coordinator, zero delegated agents or new jobs; prior run hash rh1-ff81d94ea8f923bf not recomputed. Connected GitHub branch instead of local worktree; no local clone required for written analysis. Next: verify terminal V3.1 cross-certificate, qualify original frozen panel and overlays, independently review prior and correlated rational multiplier verifier, then implement separately pinned outward input and exact rational arithmetic under existing caps. General realization, aggregate CI, official workspace regeneration, and ICU/exact-reader/root/VIPR gates remain open. Keep draft, no merge.
