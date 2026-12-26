# Fixed determinant fibers of normalized trigonal tables: exact marked count and conditional local counts

LFD-ECC2K130-JACOBIAN, 2026-12-13. Written mathematical certificate; no target tuple, experiment, algorithmic speed claim or general Jacobian verdict.

## Custody and scope
Live #523 open draft at 212ffea791156116acaab586b3543bf2fa5e8dd8 before this claim; branch research/jacobian-signature-receipt-20261210, claim 404ca8fdb85601eb02cec1fd63f82b949671bcfa. #165/#168/#173 merged, search found #523 as the only exact-lead open PR. Prior same-branch writer released. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 on main and draft; docs/AGENTS and docs/session-logs/AGENTS returned 404; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read. Main ACTIVE blob 1e2f616d4f6df346c1d81f85dfeeb5409dd9860b; branch canonical blob 4b3e6e128863cfdc9609be768a3d096cd47ccc95. Workspace #432 draft predecessor 1d573418ddbabd1a8f9ee18233ad0d5b5e1b230c, claim 268b3c624ff4a47c986d8cb6f7c93bbc5987adf2; root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, docs and results scoped AGENTS 404. Previous fiber proof db49dee2ced530abb50fac69488d5d68daddcbc1, blob 420c85064f37fd4f9d87f8dc5e8c1c7ad984edea. Live research-kb and knowledge READMEs (5fe9157330e77dd0cecf18aa7a2b2d8e761f and 4940005baa03a770032dbb82d131a17548a83831) and exact-lead default-branch code searches in those repositories and crypto-autoresearcher read (no hits, not a complete prior-art search). Dedicated KB and atlas tools not exposed. Connected isolated branch operations, no clone. Old ACTIVE claims tied to merged predecessors are historical; no duplicate live exact-lead PR found. Frozen checkers unchanged.

## 1. Exact count inside a fixed full determinant fiber
Work over R=F2[t]. Let n+m=132, n<=m, r=2n-m, s=2m-n, k=2(m-n), and take one of the three archived scroll splittings. The marked matrix
    M=[[B,D],[V,E]]
has degree bounds n,s,r,m respectively, and BE+VD=P for a fixed monic irreducible polynomial P of degree 131. In particular r+k=m, n+k=s, and n+r+k=132. This is a count of polynomial tables, before any smoothness, branch, mod-2 cohomology, or isomorphism quotient constraint.

Neither B nor V can be zero: the remaining product would have to be P, whose degree exceeds either individual factor bound. Every common divisor of B,V divides P, hence gcd(B,V)=1. Put beta=deg B, nu=deg V, delta=min(n-beta,r-nu). Since beta+m and nu+s are at most 132-delta, delta must be 0 or 1.

Conversely every coprime nonzero first column in the bounds with delta=0 or 1 has a solution. If nu+s>=131, take E0 of degree <nu with B E0=P mod V (use E0=0 for V=1), and D0=(P+B E0)/V. Then deg D0<=max(131-nu,beta-1)<=s and deg E0<=m. If beta+m>=131 instead, take D0 of degree <beta solving V D0=P mod B (D0=0 for B=1) and E0=(P+V D0)/B; deg E0<=max(131-beta,nu-1)<=m and deg D0<=s. At least one case holds. All solutions are uniquely E=E0+V h, D=D0+B h with h in R, by coprimality. With a bounded particular solution fixed, the bounds are equivalent to
    deg h <= min(m-nu,s-beta) = k+delta = H.
There can be no cancellation of an out-of-bound term against the bounded particular solution. Thus each column has exactly 2^(H+1) second columns.

For a>=b>=1 the number C(a,b) of coprime pairs of nonzero binary polynomials in degree bounds a,b is 2^(a+b+1)-1. Indeed the monic polynomial Mobius function satisfies sum_{d monic} mu(d) z^deg d=1-2z (inverse of the monic counting series 1/(1-2z), by unique factorization). Inclusion-exclusion over the gcd gives
    C(a,b)=(2^(a+1)-1)(2^(b+1)-1)-2(2^a-1)(2^b-1)
          =2^(a+b+1)-1.
All bounds used here are >=1. Therefore delta=0 has C(n,r)-C(n-1,r-1)=3*2^(n+r-1) first columns and delta=1 has C(n-1,r-1)-C(n-2,r-2)=3*2^(n+r-3). Summing their respective exact second-column counts gives
    # {M in box : det M=P} = 3*2^(n+r-1)*2^(k+1)
                           +3*2^(n+r-3)*2^(k+2)
                           = 9*2^131.
This is independent of the fixed irreducible P and of the three stated splittings. The two delta strata contribute 2/3 and 1/3, respectively. No assertion about the distribution of smooth curves or distinct Jacobians follows.

## 2. Local fiber counts conditional on the first column
At any unramified finite place with residue field K=F_(2^e), write c=P/V^2 when V!=0. The normalized identity x^3+(B^2+VE)x+VP=0 follows from the multiplication table. Since V is invertible, z=(x^2+Bx)/V, so x generates the cubic algebra. With w=x/V, its cubic is w^3+a w+c, where a=(B^2+VE0)/V^2+h. Thus varying the residue of h traverses all a in K once. c!=0 and the cubic is separable: a repeated root would satisfy w^2=a, forcing c=0.

If V=0, B!=0 and x/B is a nontrivial idempotent (its trace is zero, unlike 1); no irreducible cubic fiber can occur. For V!=0, let N_i(c) count a with exactly i roots in K, i=0,1,3. Every nonzero w gives one a=w^2+c/w, hence N1+3N3=Q-1 for Q=2^e and N0+N1+N3=Q. Ordered distinct roots w,z have w z(w+z)=c, and conversely each such pair gives a split cubic with third root w+z. Substituting z=lambda w gives w^3=c/[lambda(lambda+1)], lambda!=0,1. For odd e the cube map is bijective, so 6 N3=Q-2 and
    (N3,N1,N0)=((Q-2)/6,Q/2,(Q+1)/3).
In degree two, Q=4 and each nonzero w has w^3=1. If c=1, all three roots map to a=0; otherwise w->a=(1+c)w^2 is a bijection onto K*. Thus (N3,N1,N0)=(1,0,3) for c=1, and (0,3,1) for c!=1. In particular the 1/3 inert fraction from the earlier all-first-columns local count cannot be applied after the first column is fixed.

## 3. Joint degree-one/two constraints in the fixed-P fiber
The necessary archived target profiles require inert cubic fibers at both rational finite places and the unique degree-two finite place. V must be a unit modulo L=t(t+1)(t^2+t+1). At each rational place P=V=1, so exactly one h residue gives irreducibility (a=1 in w^3+a w+1). At the quadratic place the allowable h residue set has size 3 if P/V^2=1, otherwise 1. For H>=3 the reduction of h of degree <=H modulo L is onto with each residue lifted exactly 2^(H-3) times. Consequently the number of second columns meeting these three local requirements is exactly
    0, if gcd(V,L)!=1;
    (3 or 1)*2^(H-3), otherwise, according as P/V^2=1 or !=1 mod t^2+t+1.
Relative to 2^(H+1), the nonzero fractions are 3/16 or 1/16. This is a conditional count for a fixed full P AND first column, not the previous full-table local CRT fraction. In the balanced splitting H=0 or 1; two rational constraints alone give at most one h, and the degree-two condition is then correlated. No multiplication of degree-two or higher-degree probabilities is justified in that case.

The maximum h-degree H in the three splittings is respectively 8 or 9, 4 or 5, 0 or 1. In particular the CRT independence cutoff for h is much lower than that for unrestricted entries: finite evaluation degree <=H+1 suffices, not the old 52. Infinity first jets and finite branch geometry have not been included in this count. The joint degree-five and infinity fraction within the full determinant fiber is still unresolved.

## 4. Matched hand controls
For a smaller box n=m=2 and P=t^3+t+1 (irreducible, since no binary root), the identical proof with degree P=n+m-1 predicts 24 delta-zero columns times 2 lifts and 6 delta-one columns times 4 lifts =72 marked tables. This is an analytical control, not an exhaustive executed enumeration. The same P and V=1 give two matched delta-zero first columns:
- B=t^2: take D0=t+1,E0=t, verifying BE0+VD0=P. With h constant, a=h at both rational places, so h=1 is the unique simultaneous inert lift.
- B=t^2+t+1: take D0=t,E0=t+1, again verifying BE0+VD0=P. Then a(0)=h, a(1)=1+h (equivalently the two values are opposite; direct substitution B^2+E0 gives h at 0 and 1+h at 1). Hence no simultaneous inert lift exists.
These controls differ only in B and the necessary matching particular solution, and disprove conditional independence across rational places when H=0. For the degree-two formula, w^3+a w+1 over F4 splits for a=0, is inert otherwise; replacing constant 1 by a primitive element gives one inert and three one-root cubics, confirming the count analytically.

## Validation and next obligation
Same-coordinator written proof and direct matched hand controls, not independent review or scientific execution. No randomized treatment, new Rust, target tuple, target dispatch, standing promotion, aggregate CI pass, or general nonexistence claim. No frozen changes. GPT-6.2; exact build, thinking effort, session and worker cap not exposed; no delegation/effort override interface; peak one coordinator. Next independently review the fixed determinant counting argument, then establish the joint infinity/finite profile count with the degree-limited h space or qualify matched small-box controls in pinned Rust. Preserve the distinction between marked coefficient tables and geometric isomorphism classes. General realization remains open.
