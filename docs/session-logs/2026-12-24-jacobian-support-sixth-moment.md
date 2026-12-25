# LFD-ECC2K130-JACOBIAN — support-only sixth-moment refinement

2026-12-24 UTC. Written exact conditional certificate. No full-panel execution, new support exclusion count, branch exclusion or general Jacobian verdict. This is a distinct overlay on the frozen fourth-moment panel, not a changed treatment.

## Custody and preflight

Live main b071f987cd338c90c9c701252dc6d975cdb9532a, canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped docs and session-logs AGENTS returned 404. #165/#168/#173 merged; #700 open review-held at 4ba4634c743e6ac58c045a732679829e62bcd0cc; #709 open draft at 67bc26ec7b8eb456a54f2fba08cd6ff67e8c9639, unique same-lead active draft and released writer marker. ACTIVE-only claim 38f5d2faf865149309fe3b0ecc1fac9f27325719. Workspace #876 open draft 1827adbdbd84bcaa41d2d1de1398e58c2437a68c, authoritative record e792dfe28e6c365afb95d4c58f7cac29e1472957. Dedicated KB/atlas tools absent; historical workspace atlas f333372088d5594863730105a074b84431d4ebb9 read and stale, exact-lead knowledge PR search empty, connected search in research-kb/crypto-autoresearcher returned adjacent material, not a current certificate. Public finite-field Jacobian and totally-positive trace literature search found no applicable general obstruction. Local git ls-remote failed DNS (128); rustc/cargo/gh absent on PATH. Connected isolated PR branch used.

V3 run 51576308242 job 159407061196 queued, zero artifacts at preflight; seven source pins in workflow 668fc3c3544e22a872fad0e9cf7d9d7daf14ea78 all match. Original 317-support CSV 4ce349341310fc08bf00005c9bec0467d08f6307 and full-panel Rust d3a96d9501a912e03956893d4886054c53c12729 unchanged. No overlapping dispatch. Previous fourth-moment proof 611e90cf838f697cf917d8360922ddce54adf450 and threshold refinement 6748c5e3aa9f011da703d4ee2a73584a9192cddf supply the inherited assumptions and existing cutoff M<=802.

## A sixth-moment minorant

For q=131, e=7, retain F=sum_{r in R}(X^r-X^(-r)) in Z[C_q]. Define M=[X^0]F^4 and S=-[X^0]F^6. F^3 is antisymmetric, so S=sum_j ([X^j]F^3)^2, nonnegative and even. Dilation permutes these coefficients and leaves M and S unchanged.

Write c_l=|b_l|, Q_j=sum_{l=1..65} c_l^j, L=sum c_l. Orthogonality, F(1)=0 and F(z^l)=2i sum sin give exactly
    Q2=q*7*e/4,
    Q4=q*49*M/32,
    Q6=q*343*S/128.
Set t=sqrt(Q4/Q2)>0 and x=c_l/t. Since c_l<=sqrt(7)*e by the triangle inequality,
    x^2 <= 8*e^3/M.
Thus 0<=x<=2 whenever M>=686 for e=7. No approximation is needed.

On [0,2] the following polynomial minorant is exact:
    x >= (3/2)x^2 - (1/2)x^4 + (1/9)x^2(x^2-1)^2.
Indeed the difference factors as
    x(x-1)^2(2-x)(2x^2+8x+9)/18,
which is nonnegative on that interval. Sum at x=c_l/t, multiply by t, and use t^2=Q4/Q2:
    L >= Q2/t * (1 + (Q6*Q2/Q4^2 - 1)/9).
The ratio Q6*Q2/Q4^2=2*e*S/M^2 is at least 1 by Cauchy-Schwarz on c_l and c_l^3. Hence the right side is positive and may be squared. This refines the preceding Holder bound to
    L^2 >= (q^2*7*e^3/(2*M)) * ((8*M^2+2*e*S)/(9*M^2))^2.
This holds for M>=686, independent of the unknown integral real completion. At smaller M retain the earlier fourth-moment test; do not extrapolate this minorant beyond x=2.

## Exact extension predicate and boundary control

For d=3, the inherited positive norm lower bound N>=ell*131^7>2^106 and paired AM-GM argument exclude when L^2>=41203561/(2*802), by the strict rational comparisons in the previous refinement. Consequently for M>802 the following sufficient rejection predicate is entirely integer-valued:
    802*(8*M^2+14*S)^2 >= 81*M^5.
If the bound forces L>=T, positivity fails directly. Otherwise use paired AM-GM. This is a one-sided sufficient obstruction, not a feasibility test. The earlier cutoff remains intact and the new predicate is evaluated only on previously retained rows.

A discriminating boundary control: for M=810 and S>=49208, the ratio 14*S/M^2>=21/20 (since S>=3*M^2/40=49207.5). The multiplier is at least 181/180; 802*181^2=26274322 > 810*180^2=26244000. Thus that combination would be rejected, whereas the previous fourth-moment sufficient test leaves M=810 undecided. This is a conditional boundary example, not a claim that any frozen support attains those values. For a hypothetical ratio=1, the new predicate reduces to the old cutoff; M>802 must not cut on that basis.

## Written verification and implementation boundary

Same-coordinator exact symbolic checks: expansion of the minorant, sign on its entire interval, orthogonality normalization including the sign of F^6, Cauchy-Schwarz ratio and positive squaring, threshold cross-multiplication and dilation invariance. Controls: x=0,1,2 give equality; at x=1/2 all factors are positive; a vector of equal nonzero c_l gives ratio=1 and equality; for c=(1,2), Q2=5,Q4=17,Q6=65 and ratio=325/289, so the lower bound squared is 125*293^2/(17*289^2)<9=L^2 (strict control). The boundary M=810,S=49208 and non-cut ratio=1 checks are deductive, not measured rows. For implementation, S may be computed by sparse cyclic convolution F^3 and sum of squares, with a separate direct F^6 coefficient check. Triangle bounds M<=(2e)^4 and S<=(2e)^6 ensure the displayed integer comparison fits i128 for e=7. No new scientific computation, RNG, Rust implementation or execution this run; the frozen original panel must remain unchanged.

## Open threads / Run report

One new exact written conditional sixth-moment predicate that can strengthen the previous support-only norm filter. No measured panel gain yet; 3/317 written support exclusions and 390/41210 signed lifts remain the same; 426/585 conditional branches, 159 unresolved, 94 relaxed histograms, zero solver-certified unchanged. No independent reviewer, geometry, aggregate CI or new job. GPT-6.2; served build, actual effort, provider session ID and runtime concurrency cap not exposed; peak one coordinator, zero delegated workers, zero new jobs. Prior run hash rh1-ff81d94ea8f923bf not recomputed. Next verify terminal V3 receipt, qualify unchanged original panel under Rust 1.85.1/512 MiB/90s/single test thread when admissible, then implement and independently verify separate integer-only sixth-moment overlay on retained rows, including the M=802 refinement, full per-row M,S and disposition/censor accounting. No general Jacobian inference, no change to frozen contracts or labeled-lift/ICU/exact-reader/root/VIPR gates. Official workspace index regeneration and main integration pending. Keep drafts, release bounded writer, no merge requested.
