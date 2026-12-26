# LFD-ECC2K130-JACOBIAN — uniform all-energy degree-three obstruction

2026-12-26 UTC. Written conditional proof. Replaces the need for the four-value energy screening chain at (d,k)=(3,7) by a single argument over every possible imaginary support size. Also applies to d=3, odd k>=7 under the same root assumptions. No general Jacobian or ppav exclusion.

## Custody and scope

Main afb05e386968740b5507ab8399460cbfdd5abc75, canonical main c4f52829747faeb0f279a81458bcf51b61a498ff; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read; docs and session-logs scoped AGENTS 404. #165/#168/#173 merged; sole open matching draft #728 at ba785b73b86ee4a08941a4886dcd0bd19b697e3e, bounded ACTIVE-only claim 220104d046019755e41bec4a033c1e382f613a28. Previous writer released; no unpublished source recovered. Prior e=7 proof fdd89ccc1a5972536bc8a5dee6a4451ed667e42c and e=9 proof aa891450c11d5206456d8dfff682697b734afd45 reviewed, as were focused cap proof 2c750277cedcfab19cc7c52502dc64b8afb4bc16, Rust c863438110f2d0f6e289fcdf053f6517be17d9eb and receipt 6653a5d2d82a5d0a72c1068ea21217d6841717e8. Copilot review of #728 failed due to quota; not independent approval. KB README c10a46a4186d216e7bc6c4d4b887b0ebb5ec1a26 retrieved; exact KB search empty; historical workspace atlas f333372088d5594863730105a074b84431d4ebb9 retrieved, stale; live KB/atlas service unavailable. Workspace #955 open draft, record 8a17b19b6f4cd6a523150facd8764beb4c8ab65a. Local git ls-remote DNS failure, rustc absent; connector-isolated branch. Original panel 51890774316 queued, zero artifacts at startup; no dispatch or frozen changes.

## 1. Audit the necessary premises

Full-Hom source 5b8ad2ad254407ace737a6a734fc74794e21a9f5 identifies the archived original-E lattice as T=P_split^(-1) conditional on the earlier Deligne/kernel/polarization certificates. Minimum polygon proof c71676de4f7db767f4f37bb6c5e395ec59e5d5d0 requires a true minimum in the O-stable T (or the same frozen root inequalities). Testing 1 +/- z^j and 1 +/- alpha*z^j, 1 +/- beta*z^j yields |C_j|<=d, |C_j|+7|B_j|<=4d. At d=3 this forces B_j in {-1,0,1}. This is not an arbitrary degree-three vector assertion. Moment source a62e5ab0560709a7c7fe2a6c0136477101c1edc1 makes the first nonzero odd moment k the exact ramified valuation. Norm source 6df2f993730231d426c82dfe8c1af6012dd9cc47 gives N>=ell*131^k, ell=146505763881528721, for strict positive collision tuples: the relative norm multiplies 130 conjugates at the unique prime above 131 (v_P(131)=130); collision gives ell divisibility. These are source-level premises, not fresh verification of H bytes, Deligne isomorphism or inert collision certificate.

For k odd >=7, odd moments p1,p3,p5 of the signed nonzero residues R={B_j*j: B_j !=0} vanish in F_131. R is distinct and disjoint from -R by j in 1..65. Let e=|R|. e=0 contradicts nonzero odd moment. If e<=6, Newton identities recursively force every odd elementary symmetric coefficient of P(X)=prod_(r in R)(X-r) to vanish: for odd index j<=e, each summand involves either an odd power sum (zero) or an earlier odd elementary coefficient (zero), and j is invertible. For odd e this forces constant coefficient zero (impossible since no root is zero); for even e P is even, so its nonzero roots occur in opposite pairs (also impossible). Thus 7<=e<=65, without relying on any enumerated energy or histogram coverage. No assumption about higher odd moments needed.

## 2. Uniform bound on the size-biased moment

Re-derive from support proof 611e90cf838f697cf917d8360922ddce54adf450: a_l=d+sum C_j cos(2pi*j*l/131), b_l=sqrt(7) sum B_j sin(2pi*j*l/131), c_l=|b_l|, l=1..65. The row sum gives T=sum a_l=393/2, strict positivity a_l>c_l, N=prod(a_l^2-c_l^2). For F(X)=sum_(r in R)(X^r-X^-r) in Z[C_131], F(1)=0, F^2 symmetric, M=[X^0]F^4=sum_t ([X^t]F^2)^2. Fourier orthogonality on both halves gives Q=sum c_l^2=917e/4, Q4=sum c_l^4=131*49*M/32. Thus ubar=Q4/Q=7M/(8e).

Define s_e=11e/4 and u_e=(25/36)(s_e^2-1)=(3025e^2-400)/576. Claim ubar<=u_e uniformly.

For A=R union -R, n=2e, unsigned additive energy E(A)=sum_t(1_A*1_A)(t)^2 bounds M. For a set S of size n<=65, Pollard (Mazur, Acta Arith. 171 (2015), Theorem 5.3, DOI 10.4064/aa171-3-2, https://www.impan.pl/shop/en/publication/transaction/download/product/91024#page=11) implies E(S)<=(2n^3+n)/3: apply sum min(j,r_t)>=j(2n-j), j=1..n-1, and r^2=(2n-1)r-2 sum min(j,r), sum r=n^2. This is sharp for unsigned intervals (no modular wrap collisions when n<=65). For 7<=e<=32, ubar<=(14/3)e^2+7/12, and u_e minus this is (337/576)e^2-23/18>0.

For 33<=e<=43, take the complement S=A^c, size m=131-n<=65. Direct convolution identity 1_A*1_A=131-2m+1_S*1_S gives E(A)=E(S)+(n^4-m^4)/131. Consequently E(A)<=(2n^3+n+t^3-t)/3 with t=n-m=4e-131. Here 0<t<e. Hence ubar<=(14/3)e^2+7/12+7(t^3-t)/(24e)<(14/3+7/24)e^2+7/12. The difference to u_e is > (169/576)e^2-23/18>0. This complement step is essential: applying the unsaturated Pollard sum inequality directly to all n>65 would be invalid. Control: n=66,m=65,t=1 gives zero extra term; n=86,m=45,t=41 has positive correction.

For 44<=e<=65, Q4<=Q^2 by nonnegativity, so ubar<=Q=917e/4. Since e^2>=400, u_e>=21e^2/4>=231e>917e/4. No Pollard or support concentration assumption for this range. Thus all three intervals cover every e=7..65, even before parity restrictions.

## 3. A single rational Jensen contradiction

Set lambda=6/5, H(u)=log(2(1+sqrt(1+lambda^2*u))/lambda^2)-(1+sqrt(1+lambda^2*u)), the maximum of log(a^2-u)-lambda*a over a>sqrt(u). Direct differentiation gives H''>0 and H'''<0 (see the two earlier proofs); g(u)=(H(u)-H(0))/u=int_0^1 H'(tu)dt is increasing and concave. Jensen weighted by c_l^2/Q yields log N<=lambda*T+65H(0)+Q*g(ubar)<=lambda*T+65H(0)+Q*g(u_e).

H(0)=log(25/9)-2; H(u_e)-H(0)=log((1+s_e)/2)-(s_e-1). For s>=77/4, log((1+s)/2)<(13/100)(s-1): at s=77/4 use log(81/8)<7/3<949/400, and thereafter derivative 1/(1+s)<=4/81<13/100. The first log bound follows by positive degree-six exponential Taylor sum at 7/3 >81/8. Also log(25/9)<103/100 by degree-four exp Taylor sum. Therefore

    log N < 529/5 + 65*(103/100) - (917e/4)*(36/25)*(87/100)/(s_e+1)
          <= 691/4 - (2872044/10000)*(28/81)
          = 238041072/3240000 < 368/5.

Here e/(11e/4+1) increases and its minimum at e=7 is 28/81. The lower norm bound exceeds exp(368/5): 6*ell*131^7>7*2^106, log 2>693/1000 by four positive atanh terms at 1/3, log(7/6)>2/13 by its first atanh term, and 106*(693/1000)+2/13>368/5. This contradicts log N>=log(ell*131^k) for k>=7.

Thus conditional impossibility of the full (3,7) root branch follows without relying on the focused receipt's four-energy reduction, its 11/17 packing cuts, the 7/9 support enumeration, or real completion search. In fact the same argument covers d=3 and all odd k>=7 under the inherited root assumptions. No claim about k=1,3,5, d>=4, other ppavs, different Hom sources, or general Jacobian existence. Archived 426/585 conditional,159 unresolved,94 histograms,0 solver-certified unchanged pending reconciliation and independent scientific review; do not count previously closed branches twice.

## Validation and run report

Ten exact rational cross-product assertions executed in connector JS BigInt (arithmetic verification only, not target scientific computation): degree-four exp lower vs 25/9, degree-six exp lower vs 81/8, 7/3<949/400, final bound <368/5, first-range endpoint gap at e=7, second-range endpoint gap at e=33, third-range threshold e=44, norm integer lower, four-term log2 lower, final log lower. 10/10 passed; exact final fraction printed above. Deductive Newton, complement convolution, Jensen and endpoint checks in writing. No new Rust target execution (local compiler absent), RNG, benchmark, paid compute, frozen change or dispatch. No independent reviewer; Copilot quota failure. Original panel still must satisfy its own regression contract; neither this theorem nor a queued run replaces measured classifications. Next reconcile conditional branch coverage against actual manifest and obtain independent review of the inherited root/Gram chain; then identify the first unresolved d=3 low-k branch from live manifest without reopening closed strata. Check terminal panel and 28 predictions; aggregate CI and official workspace regeneration remain open. GPT-6.2; exact build/effort/session/concurrency cap unknown; no runtime override or delegation exposed; peak one coordinator, zero delegates, run hash not recomputed. Keep draft, release writer; no merge requested.
