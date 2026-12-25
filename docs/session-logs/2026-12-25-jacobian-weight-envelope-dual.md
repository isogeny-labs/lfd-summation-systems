# LFD-ECC2K130-JACOBIAN — exact scalar dual of the weighted norm relaxation

2026-12-25 UTC. Written conditional result; no actual target-support exclusion.

## Preflight and custody

Default main b071f987cd338c90c9c701252dc6d975cdb9532a; main canonical blob 2d227a130c9ef81da13cd161a0bcf926fd242adc. Root AGENTS on main and branch 16dce767a08cc83c1157f1f9f2465051ba118615; docs/AGENTS and docs/session-logs/AGENTS returned 404 at prior head. Goal brief source 3a3e94b050f1960a7ea721aea729f582f8885dfd inspected, not executed. #165/#168/#173 merged; #700 open non-draft held unchanged; #709 open draft at 0a42ae46848a25468b0a62b043d737610a1d2787, released ACTIVE line claimed in dcec9a95c696d3bb6446d8e1bca82541bf975ae9. Prior finite envelope 2fd129caaf0364da9cf9e69c792e9787b97e7920, weighted proof 9525ca70609c496e17628c0ac1db4530f40d7d21, and norm proof 3c9879fa9713036e859b7811df9f330810957cd3 read. Workspace #876 draft ab0c13055d2e01383ddcbe5fa5eabf6602750f75, 333 preceding checkpoints; historical atlas blob 56e22c541b49013eb03a2c37a69ea3046834140b and custody 7a79fe33ca29674af5a3462223e3b2acd8cc269f read. Research-kb repository access succeeded (README 26c5d3324bb74cab6fbbeededd67dc01d6363104), exact lead file search returned no hits; dedicated query interface not exposed, not an absence proof. Public web lookup did not retrieve this exact PR; connected GitHub did. Dedicated remote branch used, no local checkout or new toolchain run. V3.1 run 51725617007 job 159902420515 queued, zero artifacts at both checks. No duplicate dispatch.

## Proposition: one optimal weight suffices for the exact continuum bound

Retain the previous affine parity lattice and notation, m>=2, k=m(m-1). Define z(C)=(A-W_-(C)/k,Bcap-W_+(C)/k) and H(t)=t A+(1-t)Bcap-J(t)/k=max_C [t z_1(C)+(1-t)z_2(C)]. The prior finite-envelope result proves the maximum is attained and H is continuous convex piecewise affine. This proposition only concerns the relaxation
    K={(x,y)>=0: t x+(1-t)y<=H(t) for every t in [0,1]}.
It does not assert that every point of K is realized by a lattice completion.

If min H<=0 there is no strictly positive point in K: any t in [0,1] has a strictly positive weighted sum at a positive point. If H>0 everywhere, compactness gives a positive minimum, so a sufficiently small positive pair is feasible. The endpoint constraints bound K, and it is closed and convex. Let P=max_K xy>0. Then
    P = min_{0<t<1} H(t)^2/[4t(1-t)].
Proof: AM-GM gives the upper bound for each t. Choose a maximizer (x*,y*) with both positive. The gradient (y*,x*) supports K there: for any point w of K, the directional derivative of xy along the segment from the maximizer to w is nonpositive. Set t*=y*/(x*+y*), hence t*x*=(1-t*)y*. We claim H(t*)=t*x*+(1-t*)y*. Otherwise pick a lattice C attaining H(t*); z(C) obeys every weighted halfplane by definition, even if one coordinate is negative. A sufficiently small convex mixture of z(C) and (x*,y*) remains positive and obeys every halfplane. Its directional derivative at the maximizer is strictly positive, contradiction. Thus the AM-GM upper bound at t* equals x*y*, giving the exact identity. No assumption that the two spectral centres share a nearest point is used.

Together with the prior unordered-pair AM-GM, N^2<=P^m is necessary for a positive integral completion. Equality is not a norm rejection. If the lower bound N0 is justified, strict comparison N0^2>P^m rejects. This is exact for the weighted relaxation, not necessarily for the true norm maximum.

## Finite scalar optimizer and certification boundary

For a closed affine piece of H, write H(t)=h0(1-t)+h1 t (h0,h1 are extrapolated intercepts, not necessarily positive). On its interior,
    derivative [H(t)^2/(4t(1-t))]
      = H(t)*[(h0+h1)t-h0]/[4t^2(1-t)^2].
When H>0 everywhere, evaluate at all interior breakpoints and the candidate t=h0/(h0+h1) in each affine piece if the denominator is nonzero and the candidate lies in its interior. A zero denominator gives no isolated stationary point, since H is not identically zero. Limits at 0 and 1 are +infinity when H is strictly positive on [0,1]. The minimum is therefore in this finite set, no polygon construction or two-dimensional optimization required. To reject positivity itself, check min H on the full endpoint/breakpoint set. This is an exact symbolic reduction; exact or outward-certified event coverage is still needed to claim an exact optimum.

For a practical *upper* norm certificate, any rational t strictly between 0 and 1 with an outward upper endpoint Hbar>=H(t)>0 suffices: compare N0^2 with [Hbar^2/(4t(1-t))]^m by rational cross multiplication. A negative or zero certified Hbar rejects positivity instead. Uncertain breakpoint coverage cannot invalidate such a single-weight upper bound, but must not be represented as an exact continuum optimum. A lower bound on H would be unsafe for this rejection. Choose candidate weights by any heuristic, certify the selected rational weight separately, and retain undecided cases. This avoids dependence on an exact event-ordering implementation for individual sound rejection certificates.

## Written controls

1. Single affine H(t)=4t+9(1-t) gives t*=9/13, H=72/13, bound 36; the feasible rectangle maximum (4,9) attains 36. This checks the interior stationary formula.
2. Synthetic kink H=max(4t+1(1-t),1t+4(1-t)) has breakpoint t=1/2; the stationary candidates from both active pieces lie outside their respective intervals (1/5 on the right, 4/5 on the left). At t=1/2, H=5/2 and P=25/4; (5/2,5/2) is the convex mixture of the two defining cap vectors and attains the bound. This checks breakpoint necessity. Neither control is asserted to arise from a target spectrum.
3. H identically zero admits no positive point; do not square a negative upper bound into a positive norm cap.
4. Prior written q=5 control at t=4/5 has 4x+y<=80, H=16, scalar bound 16^2/(4*(4/5)*(1/5))=400, attained by x=10,y=40. Genuine B=0 control remains unchanged.

## Disposition and run report

Same-coordinator deductive review: checked supporting-gradient sign, strict positivity, possible negative z coordinates, derivative and exact scalar controls; no independent scientific review, Rust, target computation, RNG, benchmark, new jobs, solver or aggregate CI. No change to frozen sources, inputs, caps or hypotheses. Counts remain 16/317 written conditional supports, 2080 signed lifts, 426/585 conditional branches, 159 unresolved, 94 relaxed histograms, 0 solver-certified. Model GPT-6.2; served build, effort, provider session ID and worker cap not exposed, no delegation or effort override available, one coordinator zero delegates/new jobs; run hash not recomputed. Next terminal V3.1 receipt and cross-certificate, original frozen panel/overlays, independent inherited-premise and dual review; separately pin rational single-weight outward filter, reserve exact continuum claim for certified event coverage. General realization, official workspace regeneration, aggregate CI and ICU/exact-reader/root/VIPR gates remain open. Draft, no merge; release writer after publication.
