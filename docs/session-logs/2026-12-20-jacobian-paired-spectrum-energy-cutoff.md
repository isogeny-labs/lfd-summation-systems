# LFD-ECC2K130-JACOBIAN — paired spectral energy obstruction at (3,15)

2026-12-20 UTC. Conditional written proof for the original-E exact minimum root, not the rounded LP, actual ppav exclusion, or general Jacobian nonexistence. New support-independent norm bound uses the row sum and the imaginary Fourier energy with the conjugate-index pair structure, rather than repeating the completed scalar variance sweep.

## Custody and scope

Live #165/#168/#173 merged; sole matching open Jacobian draft #523, branch research/jacobian-signature-receipt-20261210, preflight head 75e1de4b7c971624cf4ce48fb84906600d78a5d7, base c480975d7b83d30c0636dcdfb4b0f159aafed122. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read; docs and session-logs scoped AGENTS return 404. Main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; draft canonical dc39e6c686fa0fe4fffc28ce84853d6d4cf3ca10. Released ownership marker claimed at a040068d3be3d07db3868fefb96ce446d42a3451. Workspace #432 draft preflight b5145d11067fa47015803c2f6993596696ae3038, claim 644fbc4499323eadd692ca2061b83d5c13b29a73; AGENTS f424667ae419767404f759858daeb9c525eabc59, ROUTER 60de984b7fbd18fef83409ebda94f9564abc01e4, theta custody note 7a79fe33ca29674af5a3462223e3b2acd8cc269f, index 91c271e88e641852bcd62337d8fe20ed09646eaf read, scoped results AGENTS 404. Exact-lead search in research-kb, knowledge, crypto-autoresearcher returned empty; workspace atlas path 404, dedicated KB/atlas service not exposed. Public search for circulant determinant/variance bounds done, no imported new theorem or novelty claim. Local git ls-remote failed DNS; rustc/cargo/gh absent. Isolated connected branches used, no local worktree.

Frozen inputs: [exact root](2026-12-18-jacobian-exact-feasibility-kernel.rs) blob 0a747e96888806b81562fbba94c8f6538e7f8750; [moment theorem](2026-12-18-jacobian-three-pair-moments.md) a62e5ab0560709a7c7fe2a6c0136477101c1edc1; [positivity](2026-12-18-jacobian-minimum-global-feasibility.md) 7ac388de19f79ef7e3d73c36350c29b43c52b2e2; [norm cutoff](2026-12-18-jacobian-moment-norm-cutoff.md) 6df2f993730231d426c82dfe8c1af6012dd9cc47; [coverage manifest](2026-12-18-jacobian-discriminant-coverage.txt) 8cc993ce2c351463618fc3d8b29c4f59a0851bdd, literal retained row "3 15 1 1,5 1"; [previous variance replay](2026-12-20-jacobian-variance-coverage-receipt.md) f3551ce660fda6998eeea45cd15bc413335797e4. That replay excludes only (3,17), not (3,15). No frozen inputs or budgets changed.

## 1. A row-sum parity constraint and paired Parseval

Use alpha=(-1+i sqrt(7))/2, z=zeta_131, g_j=A_j+B_j alpha, x_j=2A_j-B_j, j=1..65, and d+sum x_j=0. The first nonzero odd ramified moment k implies m=count(B_j != 0)>=(k+1)/2 by the inherited Vandermonde argument (all B_j bounded by 6, so nonzero over Z iff nonzero modulo 131). Define E=sum B_j^2. Since x_j=-B_j mod 2 and B_j^2=B_j mod 2, E=d mod 2. In particular for d=3,k=15, m>=8 and E odd, hence E>=9. If E=9, all nonzero B_j have absolute value 1: one with magnitude >=2 contributes at least m+3>=11. Thus exactly nine nonzero B_j in that case.

Pair the exact positive eigenvalues lambda_l,lambda_(131-l) for l=1..65. Write a_l=(lambda_l+lambda_(131-l))/2 and b_l=(lambda_l-lambda_(131-l))/2. Then a_l>|b_l| and
    a_l=d+sum x_j cos(2*pi*j*l/131),
    b_l=sqrt(7) sum B_j sin(2*pi*j*l/131)
(up to common sign convention, immaterial).
Because lambda_0=0, sum a_l=131*d/2=:A. Exact sine orthogonality on the full 131-cycle gives sum_(l=1)^65 sin(j*l*2*pi/131) sin(h*l*2*pi/131)=131/4 if j=h, zero otherwise (j,h in 1..65; the omitted zero term vanishes and each nonzero index pairs with its negative). Hence
    sum b_l^2=(917/4)*E,
    b_l^2 <= 7*(sum |B_j|)^2,
    N=prod_(l=1)^65 (a_l^2-b_l^2).
The inherited exact norm divisibility still requires N>=ell*131^k, ell=146505763881528721. No approximation to sine is used.

## 2. Paired product packing lemma

For n positive pairs with a_i>sqrt(u_i), u_i>=0, sum a_i=A, let V(u) be the maximum log product sum log(a_i^2-u_i), when A>sum sqrt(u_i). Fix energy Q=sum u_i and cap U>0 (U=Q if no other cap). Define packed u* with floor(Q/U) entries U, one remainder if nonzero, and zeros, assuming nU>=Q. If Q=0 the ordinary AM-GM case applies. If A<=sum sqrt(u*) then no original positive feasible vector exists: concavity of sqrt and pairwise packing give sum sqrt(u)>=sum sqrt(u*). Otherwise the claim is V(u)<=V(u*).

Proof: For any fixed feasible u, the log objective is strictly concave in the a_i (sum of log(a_i-sqrt(u_i)) and log(a_i+sqrt(u_i))); maximum attained in the interior because the product vanishes at the boundary, and a_i bounded by A. At the maximizer for u* a common positive Lagrange multiplier is mu=2/c, c>0, satisfying
    a_i^2-u_i=c*a_i, a_i=(c+sqrt(c^2+4u_i))/2.
Zero u_i gives a_i=c. For arbitrary u>=0, define f(u)=max_(a>sqrt(u))[log(a^2-u)-mu*a], with this fixed mu. Unique unconstrained maximizer is the same formula for a(u). The envelope derivative is f'(u)=-1/(c*a(u)), increasing with u, hence f convex (continuous at zero). Packing increases sum f: for two values 0<s<=t<U, transfer min(s,U-t) from s to t; convexity gives f(s)+f(t)<=f(s-delta)+f(t+delta). Repeating terminates with at most one interior value, preserving sum and cap. For every original a,u,
    sum log(a_i^2-u_i) <= mu*A+sum f(u_i)
                         <= mu*A+sum f(u*_i) = V(u*).
The last equality uses the maximizer for the packed vector with sum a_i=A. This proves the lemma, including the case U=Q (one active pair). For a lower bound on energy without a cap, scale all b_i down to the specified energy Q, retaining the same a_i; product can only increase. Then apply U=Q. No claim that the artificial packed Fourier data arise from integer coefficients.

## 3. Exact (3,15) contradiction

A=393/2, n=65. Split exhaustively by E=9 or E>=11 (odd parity).

Case E=9. Q=8253/4=2063.25, U=7*9^2=567. Pack three entries 567, one 1449/4=362.25, and 61 zeros. Positive feasibility of the artificial packed vector follows from sum sqrt(u*)<3*24+20=92<A. At its optimum each active a_i>sqrt(u_i) and a_i<sqrt(u_i)+c (strict when u_i>0); the latter follows from sqrt(c^2+4u_i)<c+2sqrt(u_i). Since sqrt(567)>23 and sqrt(1449/4)>19, sum active a_i>88. Thus
    c < (393/2-88)/61 = 217/122 < 2.
All four active a_i<26<32. At optimum each pair product equals c*a_i, so N<=V_product(u*)=c^(122+4)*product active a_i < 2^126*32^4=2^146.

Case E>=11. Scale to Q=10087/4=2521.75, then pack into one active pair. Here 50<sqrt(Q)<51<A, so the optimum has 64 zero pairs with a=c and one active a. As a>50,
    c<(393/2-50)/64=293/128<229/100,
    a<51+229/100<64.
Then N<=c^129*a< (229/100)^129*64 < 2^161. Exact checks: 293*100=29300<29312=229*128; 229^2=52441<52500, 229^5<52500^2*230=633937500000<64*100^5, 229^4<52500^2=2756250000<32*100^4. Write 129=25*5+4 to obtain the stated bound.

Both cases contradict N>=ell*131^15>2^57*2^105=2^162. The argument is independent of the surviving trace label, solver installation, rounded spectral inequalities, and extra nonzero real coefficients. It applies to every exact root obeying the inherited premises. This is a new conditional exclusion of the retained (3,15) branch. Combined with the earlier (3,17) overlay: at least 417 of 585 conditionally excluded, at most 168 unresolved, zero solver-certified. No claim that the relaxed external LP is infeasible.

## 4. Matched controls and limits

Written same-coordinator checks, not executed code or independent review:
* Pair energy control: n=2, A=7, packed u=(6,0) gives c=2, active a= (2+sqrt(28))/2 not equal to 5; instead use u=(15,0), c=2, active a=5, A=7. Optimum product (25-15)*4=40. Spread u=(7.5,7.5) at equal a=3.5 (strict concavity) gives (12.25-7.5)^2=361/16<40. This checks packing direction, nonzero energy and cap sensitivity. For cap 7.5 the spread is mandatory and the one-pair pack is inadmissible.
* Row-sum parity: B_j all unit at eight positions yields even E, impossible for d=3 even if signs are altered; nine unit positions allow odd E; one doubled coefficient among eight contributes >=11, not nine. These controls concern parity/energy only, not full root feasibility.
* Positive spectrum and inherited ell collision essential: without collision the 2^162 lower bound is unavailable; if a_i<=|b_i| logarithms and the product bound cannot be used. No inference about indefinite or rounded-only roots.
* Q=0 reduces to AM-GM; Q=nU exact fills all entries without a remainder. Packed feasibility comparison uses strict A>sum sqrt(u*) and does not assume that decreasing energy also preserves the original moment constraints (only increases the product in a continuous relaxation).

## 5. Next iteration / Run report

Implement a pinned Rust 1.85.1 checker for the packed-pair bound and exact E parity/caps on the frozen retained manifest, starting with (3,15) as a positive exclusion control, retaining unresolved cases and not silently imposing the cap from E=9 on E>=11. For general E use sum |B_j|<=E (integer coefficients), U<=7E^2; optionally strengthen with exact support bounds or the inherited minimum polygon. Use rigorous rational square-root bounds on c and active a_i, no approximate log rejection, and preserve equality, impossible-positive and cap-boundary controls. Sweep only under unchanged 512 MiB/90s limits; deterministic, no RNG. Independent review of packing lemma, inherited original-E lattice and local arithmetic remains mandatory. ICU/exact-reader/root/VIPR gates unchanged for solver work. General realization remains open.

GPT-6.2, exact served build, reasoning level, session ID and concurrency allowance not exposed; no model override or delegate interface; peak one coordinator, zero hosted jobs. No compiler available; no Rust execution, solver, target dispatch, independent scientific review or aggregate CI. This iteration is written mathematics and hand verification, not a benchmark; run hash not recomputed. Both drafts stay open, no merge requested.
