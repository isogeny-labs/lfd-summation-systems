# Fixed determinant: exact degree-three pair filter and widest-scroll correction

LFD-ECC2K130-JACOBIAN, 2026-12-14 UTC. Conditional written theorem about marked polynomial tables; no target construction or Jacobian nonexistence result.

## Custody and scope
Research PR #523 open draft, branch research/jacobian-signature-receipt-20261210, predecessor 2bee10a490b21764457ba6873251ad16b3956b39, ACTIVE claim ca0bf8939fe4101c78db4d533724c0e486717132. Live main c480975d7b83d30c0636dcdfb4b0f159aafed122; main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; branch canonical 8df5e569b362fffa1798ba9a99001d913c6dc422. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs and session-log AGENTS returned 404. PRs #165/#168/#173/#474/#436/#463 confirmed merged, exact-lead open PR search returned only #523. Prior #523 claim released. Workspace #432 open draft predecessor e3ecf64c561fc5219b9cf96509f5fe662f2859c8, ACTIVE claim 9c328c2caa4402ffbadff4dcb9211db4ad02c816; workspace root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, scoped docs/results AGENTS 404. Live research-kb and knowledge READMEs (5fe9157330e77dd0cecf18aa7a2b2d8e761f and 4940005baa03a770032dbb82d131a17548a83831) and workspace ROUTER ff3aab30ed0f96c86dc4cb8281db9231eabcd638 consulted; no dedicated KB/atlas or delegation interface. This is not a comprehensive novelty search. Local git ls-remote failed DNS (exit 128), rustc/cargo/gh absent on PATH; connected isolated branch publication.

Inputs: local geometry bb881b4438cc6f79ef80df4b28b7f64ecaa13133, fixed determinant fiber 10bb37e3f667f273ae33fa09912f1fd0e52f00d5, joint infinity proof d2b8e973cc6a0f286392547a43c748609022ef4b, finite branch proof b3b3543026f7ddbc6a5df69443814b02690c7301. No frozen instrument change.

## 1. Check previous geometry and derive the next necessary profile
The normalization defect argument is valid: integrality from the inert fiber plus finite flatness; the rational regular point over infinity forces full constants F2; the normalization quotient supported over P has dimension at least deg P if nonzero, contradicting arithmetic genus deg P-1. For the tame alternative, the sign cover is geometrically integral (a ramified rational point forces constants), is wild only at infinity with different 2, and would have five rational points at genus zero. Thus the previous redundancy theorem survives this same-coordinator audit, conditional on its local geometry proof; not independent scientific review.

For the target, the rational and quadratic finite places are inert and infinity is wild (2,1). The exact degree-three closed-point count of the target is (14-2)/3=4. Both rational inert finite fibers contribute one degree-three point each. The unique quadratic place contributes none at degree three; infinity contributes only degree one. At the two unramified degree-three base primes q1=t^3+t+1 and q2=t^3+t^2+1, split/transposition/inert contribute 3/1/0 degree-three points respectively. To contribute exactly two, both must be transpositions. This is the previously necessary degree-three profile, now counted within the fixed full determinant fiber, not the unrestricted local-CRT population.

## 2. Sign as a quadratic function of the second-column lift
Fix a coprime first column (B,V), a bounded particular solution (D0,E0), and second-column lift D=D0+B h, E=E0+V h. At either cubic prime let K=F8, with residue alpha of t. Since P has degree 131, it is nonzero there.

If V != 0, the monogenic normalized cubic is w^3+a w+c with a=(B^2+V E0)/V^2+h and c=P/V^2 !=0. Let r,s,u be its three roots, r+s+u=0. The two cyclic expressions A=r^2 s+s^2 u+u^2 r and A'=r s^2+s u^2+u r^2 are swapped by a transposition, fixed by an even permutation, and satisfy A+A'=c and AA'=a^3+c^2 (expand with u=r+s). Therefore A/c and A'/c are the two roots of y^2+y=1+a^3/c^2. The sign bit is
    f_i(h)=Tr_K/F2(1+a^3/c^2).
It is one exactly for a transposition. This is balanced because cubing permutes F8 and trace is a nonzero linear form. As a Boolean quadratic on the three-dimensional binary space, its polar form is
    b(x,y)=Tr((x^2 y+x y^2)/c^2).
It has rank two: the radical satisfies x^2/c^2+(x/c^2)^4=0, so its unique nonzero vector is c^3 (equivalently x^2=c^6). Translation in a does not change the polar form. In particular the normalized Walsh coefficients W_i(lambda)=2^-3 sum_h (-1)^(f_i(h)+Tr(lambda h)) belong to {0,+1/2,-1/2}; W_i(0)=0. Proof: square the sum by the change y=x+z; the inner character sum is zero except on the radical of the polar form. The surviving two terms have sum zero or two after normalization, giving squared modulus 0 or 1/4.

If V=0, B E=P !=0. The element x/B is a nontrivial idempotent of trace zero, hence selects the rank-two summand. On that summand z satisfies z^2+E z+DB=0; the other summand is rational. The sign bit is f_i(h)=Tr(DB/E^2), affine with nonzero slope B^2/E^2 since D=D0+B h. It is balanced and its normalized Walsh coefficients are zero except for one nonzero frequency, where the magnitude is one. This covers the important vanishing-V case without dividing by V.

## 3. Exact widest-scroll conditional count
Take (n,m)=(64,68). The degree bound on h is H=8+delta, delta=0 or 1. Fix ANY low-place passing residue r0 modulo L=t^4+t and ANY passing infinity jet, meaning the top two coefficients of h for delta=0 and just the top coefficient for delta=1. The previously proved infinity criterion ensures all lower coefficients are free. Choose a lift h0 with those data. Then every remaining lift is uniquely h=h0+L k, with deg k<=2 if delta=0 and deg k<=4 if delta=1. In particular each projection to either cubic residue field is surjective with equal fibers, as L is a unit and polynomials of degree <=2 represent the entire field. EACH degree-three transposition gate therefore passes exactly half the low-place/infinity conditioned lifts for every first column, including V vanishing at that place. The joint gate need not be independent.

delta=0: eight k values. Pull both Boolean functions back by the two affine bijections k -> h0_i+L_i k(alpha_i), and call them g1,g2. Let C=2^-3 sum_k (-1)^(g1+g2). Balanced marginals give exact joint count
    J0 = 2(1+C).
If their polar forms differ, the sum quadratic has nonzero polar form of rank two (alternating forms in dimension three have rank zero or two), so C in {0,+1/2,-1/2} and J0 in {1,2,3}. If their polar forms coincide, the sum is affine and J0 in {0,2,4}; distinguish identical/opposite signs from a nonconstant affine difference. This needs only eight sign evaluations, or a polar-form comparison and a Walsh sum. Do not assert any of these abstract alternatives occurs for every P.

delta=1: 32 k values. Their residues in K1 x K2 form a codimension-one affine slice in the six-dimensional binary space. Let F=q1 q2. For any polynomial k of degree <=5, Lagrange interpolation at the six simple roots gives its top coefficient [t^5]k=sum_i Tr(k(alpha_i)/F'(alpha_i)). Here F=(t^8+t)/(t^2+t); at either root F'=1/(alpha_i^2+alpha_i). Since L=(t^2+t)(t^2+t+1), the slice on the actual h residues is exactly
    Tr(lambda1 h1)+Tr(lambda2 h2)=tau,
    lambda_i=1/(alpha_i^2+alpha_i+1), tau=sum_i Tr(lambda_i h0_i).
Both lambdas are nonzero. For independent uniform residues, use the indicator of this hyperplane (1+(-1)^tau chi1 chi2)/2, then divide by its probability 1/2. With each sign balanced, the exact joint count is
    J1 = 8(1+(-1)^tau W_1(lambda1) W_2(lambda2)).
The resulting possible counts among the 32 lifts are:
- both V residues nonzero: 6, 8 or 10 (fraction 3/16, 1/4 or 5/16);
- exactly one V residue nonzero: 4, 8 or 12;
- both zero: 0, 8 or 16.
This gives a positive lower bound in the deficient first-column stratum whenever at least one V residue is nonzero, and an exact expression for the correction on every fixed column/residue/jet. It does not multiply independent probabilities, claim a full first-column aggregate, or imply ordinarity/Weil matching. For (65,67) and (66,66) use actual remaining lifts; the surjectivity premise is absent.

## 4. Matched written Boolean controls
On F2^3 with coordinates x,y,z, use f=xy+z (balanced rank two), g=f, g=f+1, g=f+x, and g=xz+y. They give J0=4,0,2,3 respectively: the last difference is (x+1)(y+z), with six zeros and two ones. The identical/opposite and distinct-polar cases distinguish the rank-zero and rank-two corrections. These are Boolean controls, not asserted realizable polynomial tables.
For the codimension-one model take both f=xy+z and chi=(-1)^z. W=1/2 since only x=y=1 has xy=1. Tau=0,1 yield J1=10,6. Replacing either chi by (-1)^x gives W=0 by summation over z and J1=8. Replacing one f by z with chi=(-1)^z gives W=1, hence 12 or 4; both f=z give 16 or 0. The parity slice, not independent sampling, is responsible for the correction.

## Open threads
Same-coordinator written proof, hand trace/CRT/Walsh controls and prior geometry audit only; no new Rust execution, independent reviewer, target tuple, aggregate CI, target dispatch or standing promotion. Exact model build, thinking effort, provider session ID and concurrency cap not exposed; no delegated workers, peak one coordinator; run hash not recomputed. Next qualify the degree-three sign and CRT formulas with deterministic pinned Rust 1.85.1 controls (all eight residues, both cubic primes, V=0 and nonzero, every affine lift in small widest-scroll analogues), then derive degree-four joint constraints or an aggregate fixed-P bound. Independently review prior normalization and sign-resolvent proof as a separate obligation. General Jacobian realization remains open.
