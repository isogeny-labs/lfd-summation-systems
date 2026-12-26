# LFD-ECC2K130-JACOBIAN — joint two-centre variance coupling

2026-12-25 UTC. Written conditional mathematical refinement, no new target exclusion.

## Custody and scope

Live main b071f987cd338c90c9c701252dc6d975cdb9532a, canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 on main and branch, docs and session-logs scoped AGENTS 404. Goal brief source 3a3e94b050f1960a7ea721aea729f582f8885dfd read, not locally run. #165/#168/#173 merged, #700 review-held, #709 open draft at 06f83a4e3f2ea2d242b3fd3aad3d43290a1ea537, ACTIVE-only writer claim f196de50971196756be658499e432f659d198b40. Latest two-centre proof blob 3c9879fa9713036e859b7811df9f330810957cd3. Workspace #876 draft at be2a29d7f58b4a21b2c8aa65960c7a06bad25d1f, 330 checkpoints; historical atlas f333372088d5594863730105a074b84431d4ebb9 and recovery 7a79fe33ca29674af5a3462223e3b2acd8cc269f read. Dedicated research-kb/atlas interfaces not exposed; connected file search and public search checked, no absence claim. No local checkout needed for written review. V3.1 run 51725617007 job 159902420515 queued twice, no artifacts, no duplicate dispatch.

## Lemma: shared lattice point forces a joint variance floor

Use the previous notation q=131, m=65, c_l=|b_l|, L=sum c_l, T=qd/2, u=a-c, v=a+c, S_±=T±L, N=prod u_l v_l. Assume positive factors and nonempty row-sum parity lattice Lambda. Let C^0=(−d/m,...,−d/m) be the inverse cosine centre for constant a=T/m. Indeed sum of cosines over j=1..m is −1/2 for each l, giving a=d+d/(2m)=qd/(2m). Let W_a=sum(a_l−T/m)^2 and W_c=sum(c_l−L/m)^2. Parseval gives W_a=q||C−C^0||^2/4. Set D_0=dist(C^0,Lambda). Expanding the two variances cancels their mixed term exactly:

    W_-+W_+ = 2W_a+2W_c >= J = q D_0^2/2 + 2 W_c.

In particular W_c=sum b_l^2−L^2/m, available from the inherited imaginary Parseval energy and L. This coupling cannot be discarded merely because the individual nearest points for C^- and C^+ differ. It is valid without any moment constraints beyond the fixed B and lattice; retaining further moment constraints can only strengthen it.

Let k=m(m−1), A=S_-^2/m^2, Bcap=S_+^2/m^2. For the actual completion let x=A−W_-/k and y=Bcap−W_+/k. They are the arithmetic means of the unordered pair products of u and v, respectively. Thus x,y>0 and the prior AM-GM proof gives N^2 <= (xy)^m. The prior individual caps x<=U_-, y<=U_+ still hold. In addition

    x+y <= H=A+Bcap−J/k.

If H<=0 or either individual cap is nonpositive reject strict positivity. Otherwise set h=min(H,U_-+U_+), l=max(0,h−U_+), r=min(U_-,h), z=min(r,max(l,h/2)). Then

    P=z(h−z),    N^2 <= P^m.

Proof: maximize xy on the compact nonnegative rectangle with x+y<=H. With positive caps and H, a positive feasible product exists; a maximizing point must have x+y=h, since otherwise a non-saturated coordinate can be increased. On that line the feasible interval for x is [l,r], and x(h−x) is concave with vertex h/2. This is the exact maximum of this relaxed two-variable domain, not necessarily of the original lattice problem. P<=U_-U_+, with strict improvement whenever H<U_-+U_+ and both caps are positive: equality with the rectangle maximum would require both caps simultaneously. Reject only strict N0^2>P^m for a certified applicable N>=N0; retain equality. The norm integrality, valuation and labeled-lift hypotheses are unchanged.

## Exact synthetic controls and checks

The following q=5,m=2,d=2 even-parity lattice control is synthetic: prescribe c=(2,0) in spectral coordinates independently of any actual imaginary coefficient vector B. It exercises the relaxation and must not be counted as a target support or claimed to satisfy the original B-dependent parity model.

T=5, L=2, S_-=3, S_+=7; C^0=(-1,-1), nearest even row-sum points (0,-2) and (-2,0), D_0^2=2. W_c=2, hence J=9. With k=2, A=9/4, Bcap=49/4, H=10. The uniform-factor centres have first coordinates −1±2/sqrt(5) (the second follows by sum −2), since cos(2pi/5)−cos(4pi/5)=sqrt(5)/2. Each squared distance is 2(1−2/sqrt(5))^2. Consequently the prior caps are U_-=sqrt(5), U_+=10+sqrt(5). Their product is 5+10sqrt(5). The coupled maximum instead uses z=sqrt(5), since 0<sqrt(5)<5 and h=10; P=10sqrt(5)−5. With m=2 the respective bounds on N are the products themselves. The hypothetical threshold N0=20 passes the prior bound (sqrt(5)>2 gives 5+10sqrt(5)>25) but fails the coupled bound (sqrt(5)<5/2 gives 10sqrt(5)−5<20). Both comparisons are exact by squaring positive rational endpoints. The explicit C=(0,−2) gives a=((5+sqrt(5))/2,(5−sqrt(5))/2); u and v positive, a1a2=5, and N=(a1^2−4)a2^2=10sqrt(5)−5, attaining P and verifying the equality boundary. With c=0 in the same lattice the old caps are both 5 and H=10, P=25, exactly the prior genuine B=0 positive control. If H>=U_-+U_+, z=U_-, h−z=U_+, recovering the prior bound. These are written algebraic checks, no numerical experiment.

## Implementation and disposition

For outward interval implementation use certified upper endpoints of A,Bcap,U_-,U_+,H (lower endpoint J via D_0^2 and W_c). The two-variable domain only enlarges under upper rounding, so maximize using rational clamping and compare powers exactly. Use lower bound max(0, sum b_l^2−L_upper^2/m) for W_c when its energy is exact. If any certified upper cap is nonpositive, positivity fails; do not multiply negative caps. Exact distance rounding and independently reviewed outward error handling from preceding work still required. No new Rust, RNG, target dispatch, solver, independent review or measured panel count. Frozen V3.1 and panel contracts unchanged. Counts remain 16/317 written conditional supports, 2080 signed lifts, 426/585 conditional branches, 159 unresolved, 94 relaxed histograms, 0 solver-certified.

## Open threads

Verify terminal V3.1 artifact, then original frozen 317-support panel/overlays. Independently review the coupled variance identity and exact clamping before adding a separately qualified outward-rounded filter on retained supports; no claim of increased target coverage yet. General realization, independent scientific review, official workspace regeneration and aggregate CI remain open; inherited labeled-lift/ICU/exact-reader/root/VIPR gates unchanged.

## Run report

GPT-6.2; exact served build, effort, provider session ID and concurrency cap not exposed; no delegation/effort override exposed, one coordinator, zero delegates and new jobs. Run hash not recomputed. Same-coordinator written algebra and exact radical comparisons only. No Rust or aggregate CI executed. Draft, no merge; release writer on publication.
