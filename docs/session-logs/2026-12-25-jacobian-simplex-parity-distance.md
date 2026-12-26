# LFD-ECC2K130-JACOBIAN — joint parity-lattice distance and support 16

2026-12-25 UTC. Written conditional certificate, not independent review or executed Rust.

## Custody and scope

Default main b071f987cd338c90c9c701252dc6d975cdb9532a, canonical blob 2d227a130c9ef81da13cd161a0bcf926fd242adc. Main and #709 AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read; scoped docs and session-logs AGENTS return 404. #165/#168/#173 merged; #700 held for review, unchanged; live compatible #709 draft a38b851184f06d4f5e549dbf66c72dcf2b0bf960; prior writer released, ACTIVE-only claim 187f9f42515657fc2db23004780c4dfdccd9b9d2. Frozen CSV 4ce349341310fc08bf00005c9bec0467d08f6307, previous simplex proof 5a6a4d685087bce346aba083a37c906f2a03a711, fixed-support norm proof 611e90cf838f697cf917d8360922ddce54adf450. Workspace #876 draft 6da468b68c2a11a958c1a3b7dc416ae274d30e72, 328 prior checkpoints; historical atlas f333372088d5594863730105a074b84431d4ebb9 stale and theta recovery note 7a79fe33ca29674af5a3462223e3b2acd8cc269f read. Exact lead PR searches in knowledge/research-kb empty; code search returned historic workspace records; dedicated KB/atlas and delegation interfaces unavailable. Local git ls-remote failed DNS, rustc and gh not on PATH. Connected isolated branch used instead. V3.1 run 51725617007 job 159902420515 queued at both live checks, zero artifacts. No duplicate dispatch or frozen changes.

## Joint parity-distance obstruction

Use the exact previous real-completion simplex in the conditional Gram model: q=131, m=(q-1)/2, c_l=|b_l|, L=sum c_l, T=qd/2, S=T-L. For S<=0 strict positivity is already impossible. For S>0 all nonnegative completions have a_l=c_l+s_l with s_l>=0 and sum s_l=S. Strict positivity requires every s_l>0. Define the uniform-slack centre C* by inverse cosine transformation of a*_l=c_l+S/m. It obeys sum C*_j=-d.

For any candidate, x_l=s_l-S/m, sum x_l=0. Extend x symmetrically to the q Fourier residues with x_0=0. The constant inverse coefficient vanishes, and C_j-C*_j=(4/q) sum_l x_l cos(2*pi*j*l/q). Exact Parseval in this normalization gives

    sum_j (C_j-C*_j)^2 = (4/q) sum_l (s_l-S/m)^2
                         = (4/q) (sum_l s_l^2-S^2/m)
                         <= (4/q) S^2 (1-1/m) = R^2.

The inequality is strict for strictly positive completions when m>1, since S^2-sum s_l^2 = 2 sum_{i<j} s_i s_j >0. Equality in the nonnegative relaxation occurs at simplex vertices. This is a joint Euclidean outer bound, not a claim that the ball is the simplex.

Take p_j in {0,1} equal to B_j mod 2. If -d-sum p_j is odd, reject by parity of the row sum. Otherwise put K=(-d-sum p_j)/2 and y_j=(C*_j-p_j)/2, so sum y_j=K exactly. Every allowed integer completion has C=p+2z, z integral, sum z_j=K. Discard other bounds/moments for a safe relaxation. Its exact squared distance to the centre is

    D_min^2=4 min_{z integral, sum z=K} sum_j(z_j-y_j)^2.

To compute this minimum, write f_j=floor(y_j), r_j=y_j-f_j, H=K-sum f_j=sum r_j (an integer, 0<=H<m). Choose z_j=f_j+1 at H largest remainders, f_j otherwise. Proof: an optimum exists by coercivity on the nonempty affine integer lattice. If some z_i<f_i, there is a donor z_j>f_j; transferring one unit from j to i strictly decreases the squared cost because e_i=z_i-y_i<=-1 and e_j>0, and the cost change is 2(e_i-e_j)+2<0. After no entries are below f, if some z_j>=f_j+2, at least one z_i=f_i because H<m. Transfer one to i; e_j>1, e_i<=0, so again strictly decreases cost. Thus an optimum is floor/ceil allocation with H increments (even if r_j=0, the optimum will not increment such entries unless H=0, since sum r_j=H and every positive r_j<1). Changing a floor to its successor changes cost by 1-2r_j; the H largest remainders minimize it. Ties are harmless. This proves the rounding formula including negative coordinates.

Necessary condition for a strictly positive integral parity-matched completion:

    D_min^2 < (4/q) S^2 (1-1/m).

Equality also rejects strict positivity. Failure to reject says nothing about integral feasibility or geometry. This supplements the independent coordinate/row-sum screen from the previous proof; it relaxes all coefficient caps and moment/valuation restrictions. For eventual certified interval implementation, an approximate centre must not be treated as exact: if ||C*-C_tilde||<=epsilon, the distance to the same fixed affine lattice is 1-Lipschitz, so dist(C*,Lambda)>=max(0,dist(C_tilde,Lambda)-epsilon). For an approximate centre not on the affine row-sum hyperplane, first orthogonally project it onto that hyperplane, using certified arithmetic (projection cannot increase its distance to the true centre). Use exact rational projected centre and floor/remainder sorting; compare outward lower distance and outward upper radius. Reject only on a certified separation; unresolved interval comparisons remain undecided. No numerical implementation or panel counts are asserted here.

## Matched written controls

The earlier genuine B=0,d=2 control C=(-2,0,...,0) has positive pairs 2-2cos(2*pi*l/q) and correct row sum/parity, so it must pass the strict distance inequality. Its C* is constant -2/m, and this candidate has squared distance 4(1-1/m), below the radius squared 4q(1-1/m) since S=q.

A synthetic spectral-slack control (not a signed sine support, not a Gram or Jacobian witness) shows joint distance can reject when every coordinate interval and its row-sum test pass. Use q=11,m=5,d=10,S=7/2, C*=(0,0,0,0,-10), p=(1,1,1,1,0). Define a*_l=10-10cos(2*pi*5*l/11), c_l=a*_l-7/10. All c_l are positive: cos(2*pi/11)<93/100 by the alternating Taylor upper bound 1-u^2/2+u^4/24 at u>=6/11 (decreasing for 0<u<1, using 3<pi<22/7). Thus sum c_l=55-7/2, exactly the stated slack. Relative coordinate bounds around C* are (4S/q)(-cos(pi/q)+1/(2m)) and (4S/q)(cos(2*pi/q)+1/(2m)). The lower Taylor bound 1-u^2/2 gives cos(pi/11)>9/10 and cos(2*pi/11)>4/5, hence both offsets have magnitude >1. The first four coordinates allow -1 and +1; the fifth allows -10, so choosing two -1 and two +1 passes even the joint row-sum test on those intervals. But each of the first four parity distances is at least 1, attained jointly by this choice: D_min^2=4. Radius squared = (4/11)*(49/4)*(4/5)=196/55<4. Joint distance rejects this synthetic relaxation. This is a strict separation of the screening rules, not measured coverage on the frozen q=131 panel. For all actual inputs D_min and R need rigorous enclosures and the inherited gates remain in force.

## Actual frozen normalized support 16 (8,74,99)

R=(65,85,90,93,103,106,113). No opposite pair. Nonzero residues represented by min(t,131-t) after reduction.

| first root | sum representatives | difference representatives |
|---|---|---|
|65|19,24,27,37,40,47|20,25,28,38,41,48|
|85|44,47,57,60,64|5,8,18,21,28|
|90|52,62,65,59|3,13,16,23|
|93|65,63,56|10,13,20|
|103|53,46|3,10|
|106|43|7|

Diagonals 1,39,49,55,56,50,36. Repeated sums 47,65 twice each, repeated differences 20,28,3,13,10 twice each, no mixed sum/difference collisions; diagonal 56 shares a single positive pair contribution. Thus C_P=2,C_D=5,J=0,E=1 and M=546+16*7+8=666. Coefficient frequencies for h=4,3,2,1,0,-1,-2,-3,-4 are respectively 2,1,16,6,24,0,11,0,5. Their count is 65, weighted sum is 8+3+32+6-22-20=7, squared sum 32+9+64+6+44+80=235, hence M=196+2*235=666. Under inherited (d,k,e)=(3,7,7), L^2>=41203561/(2M). Exact comparison 120649*333=40176117<41203561 gives L^2>T^2-2*65^2, so if the pairs are strictly positive N<2^65. Inherited N>2^106 contradicts this; original frozen panel prediction inherited_norm, not norm1. The fourth-moment lower bound alone does not establish strict real negativity or norm<1 for this support. All 130 signed lifts are conditionally covered by the previous dilation argument. No full branch or histogram cut.

## Open threads / Run report

16/317 written conditional support exclusions (12 original norm1, 4 inherited_norm), 2080/41210 signed lifts; 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified unchanged. Same-coordinator written Parseval and rounding proof, exact synthetic positive and separating controls, 21 pair/seven diagonal entries, frequency checks and exact scalar comparison. No Rust execution, RNG, new job, independent review or frozen change. Next verify terminal V3.1 against the strict spectral certificate, then original frozen panel and overlays, and review both simplex screens before separately pinning an outward interval implementation on retained supports. General realization, independent review, official workspace regeneration, aggregate CI and labeled-lift/ICU/exact-reader/root/VIPR gates open. Model GPT-6.2, exact served build/effort/session/cap unknown, one coordinator zero delegates/new jobs, no runtime overrides; run hash not recomputed. Keep draft, release bounded writer, no merge.
