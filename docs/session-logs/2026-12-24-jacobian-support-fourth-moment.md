# LFD-ECC2K130-JACOBIAN — exact fixed-support fourth-moment obstruction

2026-12-24 UTC. **Written exact certificate; independent reviewer and Rust replay pending.** Reject the entire first normalized signed support for d=3, not just its first A, and its simultaneous dilation orbit, subject to the inherited Gram formulation. No branch, histogram, general ppav or Jacobian nonexistence claim.

## Custody

Main b071f987cd338c90c9c701252dc6d975cdb9532a, main canonical blob 2d227a130c9ef81da13cd161a0bcf926fd242adc. #165/#168/#173 merged; #700 review-held, unchanged; matching draft #709 preflight 686e801d042ef153f6f34f2d80134462f000d4bf, ACTIVE-only claim eaee2ba823c55f2c622131d3d5b303cb90000e4a. Root AGENTS and goal_brief read (goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd); scoped docs and session-logs AGENTS 404. Workspace #876 draft d9eff0529c4dd2d88ad52b903d6515716e75966c; record 8f18cd71deba2648f00a668f59ec99d0ffbff4f0, 310 prior checkpoints. Dedicated KB/atlas interfaces not exposed; exact lead searches in knowledge/research-kb empty; historic workspace atlas docs/notes/ic-lead-stack-rank-20261212/inputs/hist_ecc2k130.md.txt blob f333372088d5594863730105a074b84431d4ebb9 read, stale relative to live checkpoints. Public Jacobian isogeny-class literature search found no new applicable general obstruction. Local git ls-remote exit 128 DNS; rustc/cargo absent on PATH and no rustc found in usual system locations. Connected isolated branch used. V3 run 51576308242/job 159407061196 still queued, zero artifacts; all seven frozen source blobs match the routing receipt. No duplicate dispatch, cancellation, workflow or frozen source modification.

Inputs: normalized CSV 4ce349341310fc08bf00005c9bec0467d08f6307 (first row 0,43,69,53:82:94:95:97:116:118); V2 ec5fa218734a02a6fc7af8ae726b461092524a30; V3 5f8bdf304d18bb74c3e6209eb0359bac419b33da; prior joint trace proof a3bd266190dafc9f11816d177dac91d885c9579c. Same first support and d=3, no RNG. V3 continues as a useful independent-method regression; its pending execution is not evidence.

## Trace and determinant bound independent of the real completion

Write m=65, q=131, z=exp(2*pi*i/q); a_l=d+sum C_j cos(2*pi*j*l/q), b_l=sqrt(7) sum B_j sin(2*pi*j*l/q), l=1..m. The inherited conditions are integral C_j,B_j with matching parity, sum C_j=-d, and positive conjugate pairs a_l +/- b_l. Set c_l=|b_l|, L=sum c_l, T=sum a_l=q*d/2 (since sum over l=1..65 of cos(2*pi*j*l/q)=-1/2 for j!=0). Positivity implies a_l>c_l, hence L<T. Apply AM-GM separately to a_l-c_l and a_l+c_l:

    N=prod_l(a_l-c_l)(a_l+c_l) <= ((T^2-L^2)/m^2)^m.

This is an upper bound on the same positive integer norm N, not a floating estimate. Indeed xi=d+sum_j[(C_j+B_j*sqrt(-7))/2*z^j+(C_j-B_j*sqrt(-7))/2*z^(-j)] is a real algebraic integer in Q(sqrt(-7),z)^+, degree 130; matching parity makes each half-integral coefficient an algebraic integer. Its 130 conjugates are exactly the stated pairs (the sign convention merely exchanges them), so positive N>=1 even without collision or moment-divisibility hypotheses. For a genuine inherited (3,7) branch the stronger prior N>=ell*131^7, ell=146505763881528721, also applies. The AM-GM equality requires all a_l-c_l constant and all a_l+c_l constant. If L>=T positivity already fails; do not apply a negative product upper bound to nonpositive spectra.

For fixed signed support R with e distinct nonzero entries and no opposite pair, B_j=+/-1 there. Let F(X)=sum_{r in R}(X^r-X^(-r)) in Z[X]/(X^131-1). Let H=F^2=sum h_t X^t. Then h_0=-2e, h_t=h_(-t) (since F is antisymmetric). The constant coefficient of F^4 is M=sum_t h_t^2. Orthogonality (F(1)=0, opposite Fourier values differ in sign) gives

    Q2=sum_{l=1..65} b_l^2=131*7*e/4;
    Q4=sum_{l=1..65} b_l^4=131*49*M/32.

Use Holder with exponents 3/2 and 3 on |b|^(2/3) and |b|^(4/3): Q2^3<=L^2 Q4. Consequently L^2>=131^2*7*e^3/(2*M). No trigonometric interval or real-sign enumeration is needed. For e=7 this numerator is 41203561. At d=3, T^2=154449/4. If M<=598 (M even), then 41203561>137549*299=41127151, so L^2>T^2-65^2 and the norm upper bound is <1, contradicting integrality. At M=600 this particular inequality fails; no conclusion. With the inherited collision/valuation lower bound, M<=794 also suffices: 41203561>103749*397=41188353, so (T^2-L^2)/65^2<3. But 3^65<2^104 (3^5<2^8, 3^10<2^16), whereas ell*131^7>2^106. At M=796 the sufficient comparison fails; not a positive witness. These are one-sided necessary filters.

## First support: complete hand convolution certificate

R=(53,82,94,95,97,116,118). For each nonzero residue use representative min(t,131-t). Each diagonal 2r contributes +1 to h at its representative and its negative. Each unordered pair r<s contributes +2 at representatives of sum and -2 at representatives of difference, with both negatives. None of these representatives is zero; h_0=-14. List in lexicographic order of root pairs:

| first root | sum representatives | difference representatives |
|---|---|---|
| 53 | 4,16,17,19,38,40 | 29,41,42,44,63,65 |
| 82 | 45,46,48,64,62 | 12,13,15,34,36 |
| 94 | 58,60,52,50 | 1,3,22,24 |
| 95 | 61,51,49 | 2,21,23 |
| 97 | 49,47 | 19,21 |
| 116 | 28 | 2 |

Diagonal representatives in root order: 25,33,57,59,63,30,26. Base sum of squares over 65 representatives is 7+42*4=175. Exactly these collisions change it: sum 49 twice (+8); differences 21 and 2 twice each (+16 total); sum/difference 19 cancel (-8); diagonal/difference 63 combine to -1 (-4). No other overlaps in the displayed lists. Thus sum_{t=1..65} h_t^2=187 and M=196+374=570.

Independent of all real coefficients, L^2>=41203561/1140 > 137549/4 since 137549*285=39201465<41203561. Therefore N<1 if positive, impossible. This rejects every integral parity-matched row-sum completion of this signed support, regardless of v,p,A or even moments, not only the pinned balanced assignment. Dilation r->u*r for u nonzero permutes convolution coefficients and leaves M invariant; global sign does too. This covers one of the 317 normalized supports and its 130 signed lifts; does not by itself close any full energy, histogram, (d,k) branch, or any ppav. Because this proof uses algebraic integrality, V3's purely spectral test should not report a strictly positive integer row-sum/parity completion for this support; any such output is a discrepancy requiring investigation, not a reason to override the current evidence contract. Undecided intervals remain undecided as V3 observations.

## Controls and reproducibility

Same-coordinator written arithmetic: rechecked all 21 sum/difference entries, seven diagonals, collision square corrections, Holder exponents, norm integrality, strict threshold cross-products. Matched one-root control F=X-X^-1 has h0=-2, h(+/-2)=1, M=6. For arithmetic progression (1..7), h1=-12,h2=-9,h3=-6,h7=6,h8=7, hence M>=196+2*(144+81+36+36+49)=888>794; the filter correctly does not claim rejection for that synthetic control (not a moment-compatible target). b=0 recovers usual trace AM-GM, constant c permits equality with constant a; nonconstant c cannot attain equality. Boundary M=598/600 and 794/796 checked by exact inequalities, no claim of attainability. A nonintegral real completion cannot use the N>=1 argument.

[Separate deterministic Rust reproducer](2026-12-24-jacobian-support-fourth-moment.rs), std only, **uncompiled/unexecuted**. It replays the frozen first-row roots via both full cyclic convolution and paired list construction, checks M=570, moment/parity scope, 130 dilation controls, one-root and non-cut controls, strict threshold boundaries. No change to V3, source pins or job. Proposed command, only after applying existing self-hosted policy and 512 MiB/90s per-process guard: rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-24-jacobian-support-fourth-moment.rs -o /tmp/jacobian-support-fourth-moment; timeout 90s /tmp/jacobian-support-fourth-moment --nocapture --test-threads=1. No execution or randomized seeds this run; no compiler or independent agent available. Next: verify terminal V3 when available, independently reproduce this exact certificate, then separately qualify the integer-only filter across all 317 frozen rows with unique normalized support coverage, both thresholds, retained rows and explicit censors. Preserve source/treatment, labeled-lift and ICU/exact-reader/root/VIPR gates; do not infer a full branch exclusion absent complete coverage. Do not expand or rerun V3 while pending.

## Open threads / Run report

One conditional normalized e=7 support and scale orbit rejected by exact written proof; independent scientific verification still required. 426/585 conditional branch exclusions, 159 unresolved, 94 relaxed histograms, zero solver-certified unchanged. No actual minimum or general Jacobian verdict, no new Rust execution, no aggregate CI or duplicate dispatch. Model GPT-6.2, exact served build/effort/session/cap unexposed; peak one coordinator, zero delegates/new jobs, no effort override. Previous run hash rh1-ff81d94ea8f923bf not recomputed. Research and workspace drafts remain open, no merge requested; generated workspace index regeneration and integration pending, no manual edit. Release bounded writer at checkpoint.
