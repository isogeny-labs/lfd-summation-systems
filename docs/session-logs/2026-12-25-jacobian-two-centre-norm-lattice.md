# LFD-ECC2K130-JACOBIAN — two-centre norm-aware parity-lattice obstruction

2026-12-25 UTC. Written conditional proof, same-coordinator verification only. No new panel exclusions or geometry verdict.

## Custody

Main b071f987cd338c90c9c701252dc6d975cdb9532a, main canonical 2d227a130c9ef81da13cd161a0bcf926fd242adc; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 on main and branch, docs and session-logs scoped AGENTS 404; prior #165/#168/#173 merged, #700 review-held, compatible #709 draft 304c42740e94e8109e91758c351e87dc3d7cee62; ACTIVE-only writer claim 2211522dd6f553c63cf6dd735a702a8d8d4d96cf. Prior simplex 5a6a4d685087bce346aba083a37c906f2a03a711, parity-distance 2b15b6b607d1544202211bed01b28d8dec915094 and norm proof 611e90cf838f697cf917d8360922ddce54adf450 read. Workspace #876 draft 2b42254ceb6634b961ae5550d67ccf097ff7807f, 329 checkpoints. Historical atlas f333372088d5594863730105a074b84431d4ebb9 and theta custody 7a79fe33ca29674af5a3462223e3b2acd8cc269f read; dedicated KB/atlas unavailable, exact knowledge PR search empty, not absence proof. Connected isolated branch; no checkout needed for written proof. V3.1 run 51725617007 job 159902420515 queued at two live checks, zero artifacts; no duplicate dispatch or change to frozen sources, seeds, limits or acceptance.

## A norm upper bound that uses the parity lattice twice

Retain the previous conditional Gram model. Write q=131, m=65, a_l=d+sum_j C_j cos(2*pi*j*l/q), c_l=|b_l|, L=sum c_l, T=qd/2. Fix B and let Lambda be the integer C lattice with parity C_j=B_j mod 2 and sum C_j=-d. If parity makes Lambda empty or S_-=T-L<=0, strict positivity is impossible. Otherwise let S_+=T+L and u_l=a_l-c_l, v_l=a_l+c_l. For any positive completion u,v>0, sum u=S_-, sum v=S_+, and the same norm as in the inherited certificates is N=prod_l u_l v_l.

Define the two real centres C^- and C^+ by inverse cosine transform of respectively a^-_l=c_l+S_-/m and a^+_l=-c_l+S_+/m. Both have sum -d by the existing inverse DFT theorem; C^- is precisely the earlier uniform-slack centre, while C^+ need not itself be feasible. Define D_-^2=dist(C^-,Lambda)^2 and D_+^2=dist(C^+,Lambda)^2 via the existing exact largest-remainder rounding. The same lattice is used twice; this does not assert the two nearest lattice points coincide. Set V_-=sum_l (u_l-S_-/m)^2, V_+=sum_l (v_l-S_+/m)^2. By Parseval on the zero-sum differences from the corresponding centres,

    V_- = (q/4)||C-C^-||^2 >= (q/4)D_-^2,
    V_+ = (q/4)||C-C^+||^2 >= (q/4)D_+^2.

For any positive vector x of length m>=2, total H and variance sum W=sum_i(x_i-H/m)^2, apply AM-GM to its m(m-1)/2 unordered pair products x_i*x_j. Each x_i occurs m-1 times. Their arithmetic mean is (H^2-sum x_i^2)/(m(m-1)), so

    (prod x_i)^(2/m) <= H^2/m^2 - W/[m(m-1)].

No real logarithm or root approximation is necessary for the eventual squared norm test. Put

    U_- = S_-^2/m^2 - q D_-^2/[4m(m-1)],
    U_+ = S_+^2/m^2 - q D_+^2/[4m(m-1)].

Strict positivity requires both U values strictly positive (each dominates a strictly positive mean of pair products). Multiplying the two AM-GM inequalities yields the exact necessary bound

    N^2 <= (U_- U_+)^m.

Thus reject if either U is nonpositive, or if a certified lower norm bound N>=N0>0 has N0^2>(U_- U_+)^m. Equality is not a norm rejection. Use N0=1 only with proven algebraic integrality, and the larger inherited branch-specific bound only under its actual hypotheses; no valuation premise is assumed for the nonpositive U cuts. Setting distances to zero recovers the earlier trace-AM-GM bound exactly after squaring. The U_- positivity test recovers the strict previous joint distance radius; U_+ adds a second necessary constraint. Positive U values do not prove feasibility. Independent lower distance bounds are safe even though the same C must realize both vectors; using unrelated minimizing points can only weaken rejection.

## Exact matched written controls (not target measurements)

Use q=5, m=2, d=2, B=0, parity even. Both centres are (-1,-1), S_-=S_+=5. Every parity-matched integer vector of row sum -2 has form (2z,-2-2z), z integral; nearest points (-2,0),(0,-2) give both D^2=2. Previous radius squared 4/5*25*(1/2)=10, so the distance-only screen passes. Trace norm upper bound is (25/4)^2=625/16, but U_-=U_+=25/4-5*2/8=5, hence N<=25. The actual positive C=(-2,0) has a_l=2-2cos(2*pi*l/5)>0 and N=25: product a_l=5 from the fifth cyclotomic polynomial at 1, pairing opposite factors. This verifies tightness and the non-rejection equality case N0=25. A hypothetical inherited threshold N0=36 passes the old trace bound (36*16=576<625) and the distance screen, but violates the new bound (36^2=1296>625). This is a strict synthetic separation, not an assertion that this threshold applies to the toy control or any target. With both distances zero the bounds agree; the earlier B=0 q=131,d=2 positive control cannot be rejected at N0=1.

## Certified implementation contract and disposition

Use the prior outward interval procedure for both centres: project rational approximate centres onto the exact affine sum, use exact floor/largest-remainder rounding, subtract a certified Euclidean error radius from the exact lattice distance, and clamp at zero. For S_± use certified nonnegative upper endpoints, and use squared-distance lower endpoints in U_±; only certified nonpositive U or a strict rational cross-product norm comparison rejects. Do not treat interval ambiguity as rejection, and do not multiply a negative bound by another negative bound. No new scientific computation performed; derivation and exact toy scalar arithmetic checked in writing. No Rust implementation/execution, randomized seeds, independent review, or solver certificate. Next: verify V3.1 terminal receipt then original frozen 317-support panel/overlays; independently review this lemma and separately qualify an outward-rounded two-centre filter on retained supports, preserving matched controls, original limits and labeled-lift/ICU/exact-reader/root/VIPR gates. No new full support, branch or histogram cut claimed: 16/317 written conditional supports, 2080 signed lifts, 426/585 conditional branches, 159 unresolved, 94 relaxed histograms, 0 solver-certified.

## Run report

GPT-6.2; exact served build/effort/provider session ID and concurrency cap not exposed; no override or delegation tool, one coordinator, zero delegates/new jobs. Run hash not recomputed. Same-coordinator Fourier/Parseval normalization and pair-product AM-GM proof checked, exact q=5 positive/equality and synthetic threshold controls; no Rust, aggregate CI or independent scientific review. V3.1 queued twice, zero artifacts. General realization and official workspace index regeneration remain open. Draft, no merge; release writer after publication.
