# LFD-ECC2K130-JACOBIAN — exact real completion simplex and fifteenth support

2026-12-25 UTC. Written conditional proof; no independent review or Rust execution.

## Custody

Main b071f987cd338c90c9c701252dc6d975cdb9532a; main canonical blob 2d227a130c9ef81da13cd161a0bcf926fd242adc; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read, scoped docs/session-logs AGENTS 404. #165/#168/#173 merged, #700 review-held unchanged, #709 open draft at fb6fa658b6790327ad8700dd994ecb5ef0483e9e with released writer; ACTIVE-only claim 20f2fb6df9159678294420f2dc19cbf330e35304. Frozen support CSV 4ce349341310fc08bf00005c9bec0467d08f6307, prior fixed-support proof 611e90cf838f697cf917d8360922ddce54adf450, previous row 13/14 proof c56e7ff3836440653204dfc571cd535d84b40cbd read. V3.1 run 51725617007 job 159902420515 queued, zero artifacts at startup. Knowledge/research-kb exact lead PR searches empty (not absence proof); historical workspace atlas f333372088d5594863730105a074b84431d4ebb9 read, stale. Dedicated KB/atlas and worker interfaces not exposed. Local git ls-remote exit 128 DNS, rustc/gh absent on PATH; isolated connected branch used. Workspace #876 draft e8975f5548383b37eeebfa8a730d09f2b1cec869. No frozen modification or dispatch.

## Exact characterization, not only a sufficient rejection test

Let q=131, m=65, a_l=d+sum_j C_j cos(2*pi*j*l/q), b_l=sqrt(7)*sum_j B_j sin(2*pi*j*l/q), c_l=|b_l|, L=sum c_l, T=q*d/2. Indices j,l=1..m. Fix B, allow arbitrary real C with sum C_j=-d, and impose no other moment, parity, integrality or coefficient bounds for this relaxation.

The cosine map is a bijection from this affine hyperplane onto vectors a with sum a_l=T. Indeed extend a to q residues with a_0=0, a_{-l}=a_l. The inverse DFT gives constant coefficient 2*sum a_l/q=d and C_j=(4/q)*sum_l a_l*cos(2*pi*j*l/q). These are real and sum_j C_j=-(2/q)*sum_l a_l=-d by the nonzero-residue cosine sum -1/2. Fourier inversion recovers the original a. Thus no additional hidden real linear restriction survives in this relaxation.

Define S=T-L. The minimum of the 130 paired spectral values is min_l(a_l-c_l). Its mean across the m lower values is S/m, giving an upper bound on that minimum. Equality is attained by a_l=c_l+S/m, whose inverse Fourier coefficients obey the row sum. Therefore

    max_{C real, sum C=-d} min_{l,sign} (a_l +/- b_l) = (T-L)/m.

In particular a strictly positive real completion exists iff L<T, a nonnegative one iff L<=T. If S=0, the sole nonnegative completion is a=c; if S>0, every nonnegative completion is the inverse Fourier image of a=c+s, s_l>=0 and sum s_l=S (strict positivity iff each s_l>0). Negative S forbids even nonnegative completions. This upgrades the earlier trace necessary condition to an exact criterion in the explicitly relaxed domain. It does NOT construct integral Gram forms, satisfy further moment constraints, or answer the geometric question.

## Parity-grid screening consequence

For S>=0 define D_j=(4/q)*sum c_l*cos(2*pi*j*l/q). The simplex representation implies

    D_j+(4S/q)*min_l cos(2*pi*j*l/q) <= C_j
       <= D_j+(4S/q)*max_l cos(2*pi*j*l/q).

For nonzero j the cosine set is permuted, so min=-cos(pi/q), max=cos(2*pi/q). This is stronger than the crude interval D_j +/- 4S/q. The endpoints are individually attainable in the nonnegative relaxation (put all slack on an extremizer), not jointly in general. For positive completions with S>0 they are strict since every slack coordinate is positive and the cosine values are nonconstant. Intersect each interval with integers congruent to B_j modulo 2 and the inherited coefficient domain. Empty intersection for any j rejects; if nonempty, let lo_j,hi_j be extreme surviving integers. If sum lo_j > -d or sum hi_j < -d, reject. Otherwise no feasibility conclusion: the same slack vector must realize every coordinate, and other moment/valuation conditions remain. Certified interval arithmetic must enclose L,D_j and extrema outward and retain ambiguity; no rounded false rejection or change to V3.1. Proposed next separately reviewed screen only on supports not excluded by existing frozen panels. No measured coverage or new count from this lemma.

Matched written controls: if B=0 and d=2, c=0, S=T=131; a_l=2-2cos(2*pi*l/q)>0 realizes C_1=-2, C_{j>1}=0, parity and row sum, so valid interval screening cannot exclude it. Uniform slack yields a_l=131/65 for all l, inverse C_j=-2/65, a positive but nonintegral completion: positivity alone cannot establish a lattice witness. With any c and S=0 the simplex collapses to one point, with S<0 it is empty; for S>0 concentrating slack at a single extremizer yields a zero lower spectral value elsewhere, so distinguish nonnegative from strict. Dilation permutes the cosine/Fourier data and the spectral optimum, not automatically every inherited lattice predicate.

## Actual frozen row 15 (7,119,113)

R=(3,6,44,77,81,86,96), no opposite pair. Representatives min(t,131-t) after modular reduction.

|r|sums|differences|
|---|---|---|
|3|9,47,51,47,42,32|3,41,57,53,48,38|
|6|50,48,44,39,29|38,60,56,51,41|
|44|10,6,1,9|33,37,42,52|
|77|27,32,42|4,9,19|
|81|36,46|5,15|
|86|51|10|

Diagonals 6,12,43,23,31,41,61. Repeated sum representatives 9,47,51,42,32 give C_P=5; repeated differences 41,38 give C_D=2; mixed J=8 (9:2,51:2,42:2,48:1,10:1); E=-1 (6:+1,41:-2). Hence M=546+16(5+2-8)-8=522. Frequency regrouping h=4,3,2,1,0,-1,-2,-3,-4 counts 2,1,11,5,32,0,12,1,1; counts sum 65, weighted sum 7, squares sum 163. M=196+2*163=522. Under d=3,e=7, Holder gives L^2>=41203561/(2M). For delta=1/32, T+65*delta=6353/32 and

    1024*41203561-1044*6353^2
    =42192446464-42136475796=55970668>0.

Thus the exact relaxed optimum (T-L)/65 is strictly below -1/32. All row-sum-compatible real completions fail positivity, independently of integrality and norm premises. Original panel classification norm1 by M<=594; 130 signed lifts conditional on inherited normalization. Row 13 M=546 fails the earlier real-only Holder sufficient test at delta=0; the simplex equivalence does not declare it feasible without certified L.

## Open threads / Run report

15/317 written conditional normalized-support cuts (12 original norm1,3 inherited_norm), 1950/41210 signed lifts; 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified unchanged. No measured full-panel result, new branch closure or general geometric verdict. Same-coordinator written inverse DFT, affine optimum, endpoint and parity scope checks, 21 pair/7 diagonal table, frequency and scalar arithmetic. No Rust execution, RNG, new job, independent review or frozen change. Next verify terminal V3.1 receipt and original frozen panel/overlays under unchanged Rust 1.85.1/512 MiB/90s/one-thread caps; then independently review exact simplex criterion and separately pin an outward interval parity-grid screen only for retained supports. General realization, independent review, aggregate CI, official workspace regeneration and labeled-lift/ICU/exact-reader/root/VIPR gates open. GPT-6.2, exact served build/effort/session/cap unknown; peak one coordinator, zero delegates/new jobs; no controls exposed, run hash not recomputed. Keep draft, release writer, no merge.
