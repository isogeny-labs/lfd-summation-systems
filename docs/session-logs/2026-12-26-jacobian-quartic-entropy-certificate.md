# LFD-ECC2K130-JACOBIAN — quartic reverse-entropy refinement

2026-12-26 UTC. Written conditional proof, not an independently reviewed or measured Jacobian obstruction.

## Custody and scope

Main 0002a4a47eae4558e3044dd03a4c3c40015ce661; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd fetched; scoped docs and session-logs AGENTS 404 on main. Canonical and ACTIVE on main and branch inspected. #165/#168/#173/#719 merged, #722 open draft at 5c705fcef224de84d02ddc8a92280ba043622128 before ACTIVE-only claim 7a90a7cfbd979535b747f1517d12548aa2cfc29d; no other current same-lead writer identified. Workspace #936 open draft at 3b5cb9424b7713cf5b05a10ae5d1dcdb93033759. Exact lead search in research-kb and knowledge PRs returned empty; workspace historical atlas assessment found, not current scientific evidence; dedicated KB/atlas interfaces unavailable, standalone lead-atlas repository 404. Public search returned adjacent lab pages. Local git ls-remote failed DNS; rustc/gh unavailable. Isolated remote branch rather than local worktree. Original panel job 160431446906 of run 51890774316 queued, zero artifacts at preflight; no duplicate dispatch.

## Quartic refinement

Inherit paired norm proof (2026-12-24-jacobian-paired-norm-entropy-gap.md, blob 802525a2dc59423e0bd35dc63892c58d73946a74), monotonic proof (blob 6969160aeaeb56ccf79c9af634f2c9883348f9f7), and exact norm endpoint (blob a3723e460ca289e21cfc74c5ababc5905ef814b4). For positive probability vectors u,p, let d=||u-p||_1. Group the coordinates with u_i>=p_i and the remainder; by the log-sum inequality the reverse KL divergence is at least the binary divergence with first masses r+delta,r, delta=d/2. If delta=0 the assertion is trivial; otherwise 0<r<r+delta<1. As a function of the first mass z, the binary divergence has value and derivative zero at r and second derivative 1/[z(1-z)]>=4+16(z-1/2)^2 (geometric-series inequality).

Integrate twice: KL>=2 delta^2+16 integral_0^delta (delta-t)(r+t-1/2)^2 dt. The integral over any real offset r-1/2 is at least delta^4/36, by completing the square: weight mass delta^2/2, weighted mean t=delta/3, second moment integral delta^4/12. Therefore KL>=d^2/2+d^4/36. This is a general inequality, not a novelty claim about Pinsker refinements.

In inherited notation m=65,T=393/2,Q=6419/4,s=L^2, B=(T^2-s)/4225,G=(Q-s/65)^2/[343(T^2+s)]. For normalized paired eigenvalues p,q, inherited weighted triangle and Cauchy give d_p^2+d_q^2>=8G. Also d_p^4+d_q^4>=(d_p^2+d_q^2)^2/2>=32G^2. The log-product identity yields
N <= [B exp(-4G-(8/9)G^2)]^65 = J(s)^65.
This adds a nonnegative term to the old exponent; equality at constant vectors remains possible. No assumption on integral completion is added.

Monotonicity: on 20000<=s<T^2 the prior proof gives -G'<2/343000, and 0<G<1 because A=Q-s/65<1605, D=T^2+s>58000. Thus (log J)'=-1/(T^2-s)-(4+16G/9)G'<-1/20000+12/343000<0. Positivity excludes s>=T^2.

## Endpoint M=1018

Holder gives s>=s0=41203561/2036. Exactly 41202532<41203561<41204568, so 20237<s0<20238. Consequently B<73501/16900, A>1293 (cross-product margin 103), D<58851. Then G>828/10000 because 10000*1293^2-828*343*58851=4570596>0. Hence 4G+(8/9)G^2>3372/10000 (cross-product margin 84672 after denominator 9*10000^2). At t=3372/10000 the degree-five Taylor lower bound for exp(t) is 16812205142463513541632/12000000000000000000000>1401/1000 (cross-product margin 205142463513541632000). Thus
J(s0)<(73501/16900)*(1000/1401)<3105/1000=621/200
with last cross-product margin 15774500. Retain inherited N>=ell*131^7, ell=146505763881528721. Exact integer exponentiation gives
621^65 = 35559366187842493325678808631516068856151143103576751337347755141205129353209326341001658279952655482959635307858202736988242188030955167017293161126965544219407979490827427222632301
< ell*131^7*200^65 = 35785204132777315256700475033596101907779998890065920000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000.
Hence N<ell*131^7, contradiction. Conditional cutoff 1010 -> 1018; one extra admissible residue (M=2 mod 8), occurrence unmeasured. Inherited sixth-moment minorant gives sufficient predicate 1018*(7M^2+14S)^2>=64*M^5 for M>1018. No modification of frozen classifier or prior overlays.

## Controls and validation

Constant u=p gives d=0 and both entropy bounds exactly zero; for delta>0 the quartic term is strictly positive. The square-completion minimum is attained for the quadratic integrand at r=1/2-delta/3; not an equality claim for actual KL. At M=1026 monotonicity at the present endpoint alone cannot certify rejection, not evidence of survival. Algebraic proof and exact integer cross-products checked by same coordinator using BigInt arithmetic in connector runtime (including degree-five Taylor and exact 65th-power comparison); no scientific target computation, Rust execution, RNG, independent review, dispatch or frozen edits. No change to measured counts or general verdict.

## Open threads / Run report

28/317 written conditional supports, 3640 signed lifts, 426/585 conditional branches, 159 unresolved, 94 relaxed histograms, 0 solver-certified full branches unchanged. Next verify terminal original panel run and reconcile all 317 rows and 28 written certificates, then separately qualify versioned sixth-moment/entropy overlay including new 1018 cutoff under unchanged caps; report incremental counts, censors and independently review inherited Gram/norm and entropy premises. General realization, independent review, aggregate CI and official workspace regeneration remain open. GPT-6.2; exact build/effort/session/concurrency cap unknown; one coordinator, zero delegates, one queued external job; no exposed effort override/delegation interface; run hash not recomputed. Keep draft; release writer on publication.
