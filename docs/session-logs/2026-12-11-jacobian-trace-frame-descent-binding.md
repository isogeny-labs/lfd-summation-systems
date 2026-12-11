# LFD-ECC2K130-JACOBIAN — division-free trace-frame descent and source binding

2026-12-11 UTC. Conditional written certificate; no target dispatch.

## Preflight

Default main c480975d7b83d30c0636dcdfb4b0f159aafed122; canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; main ACTIVE 1e2f616d4f6df346c1d81f85dfeeb5409dd9860b; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped docs and session-logs AGENTS returned 404. #165/#168/#173, #461/#474/#436 merged; #523 sole open Jacobian search match, prior head 3461678397569c73be244989b999438bee25af5d and canonical blob 461cbd12edfdba693eacde467e4c873295acdd02; previous writer released. Tracking claim 4785fad3d7deeb6422b69ed0e76feea5748dd4df. Prior interface blob 6d75fac42dfa546f038a752cd4bf1632ce6be3c2. Read actual odd-frame proof 7e3127d939f481f688cab42c81c596bedef26347, exact-H report 5481e8408ca31533d571a6b48cce151764331692, and actual construct_ppav.py blob fa31f60ac18861703c82733c260043c218a03c09 (explicit Frobenius shift block), plus live canonical receipt and containment entries. Workspace #432 draft prior head d76c564fa1137b1df5d1a56fa442586e1a149a44 and AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57 retrieved. Dedicated research-KB/atlas services not exposed; connected org search returned main ACTIVE and historical projector notes; no exhaustive novelty assertion. Work is confined to existing lead branch.

## 1. Remove division witnesses entirely for the fixed-form family

Use the trace-zero A of Res_(F_(2^131)/F2) E, and the fixed-form rational principal quotient phi:A->B in the existing certificate. Write q:E^130->A over F_(2^131) for the split consecutive-difference parametrization: its j-th axis is e_j-e_(j+1) in E^131, indices 0..130. It is an isomorphism onto the trace kernel: the first 130 coordinate equations invert by prefix sums, with the last forced by trace zero. This does not divide by 131. Choose the ordering of the Weil restriction factors to agree with the archived arithmetic Frobenius; check this orientation rather than silently reversing the factors.

Let C send e_j to e_(j+1) for j<129, and e_129 to -sum_(j=0)^129 e_j, now in the 130-dimensional difference basis. This is the cyclotomic shift matrix of order 131. The literal constructor builds the Frobenius matrix with blocks [[0,-2C],[C,-C]], which is multiplication by alpha*C in the (1,alpha) block basis with alpha the F2 Frobenius of E. Thus q^(sigma)=q C, either directly from the cyclic factor permutation or from pi_A q=q alpha C and q^(sigma) pi_X=pi_A q; cancel pi_X=[alpha] as a surjective isogeny. This identifies the sign of the exponent with the archived Frobenius convention. Since phi is rational, b=phi q satisfies b^(sigma^e)=b C^e. The matrix Z of any accepted odd orthogonal frame has entries in R=Z[alpha], all defined over F2. Hence for f=b Z one has

    sigma^e(f(u)) = b C^e Z sigma^e(u).

Put K0=ker b (the chosen odd cyclic principal-quotient kernel in split trace coordinates). The following exact equality is therefore available:

    sigma^e(f(u))=f(u) iff C^e Z sigma^e(u)-Zu belongs to K0.

This test requires neither n-division nor f^dagger nor N_e as a huge integral matrix. It uses the original kernel, whose order is the archived a, not the potentially much larger frame kernel. It applies to the fixed-form rational quotient with the specified coordinate identification; no claim for arbitrary presentations. K0 is C-stable by rational descent (it is also stable under coordinate coefficient Frobenius only if separately certified; do not assume that). Independence of the lift follows directly from the displayed equality with actual f. For exact period r, equality at r and inequality at r/p for every prime divisor p of r suffice. Exact K0 membership/nonmembership must be verified against the chosen cyclic subgroup, not merely its order or annihilator. The size of a splitting field is not an evaluation lower bound.

## 2. Normal transport only needs a binary change of basis

Reduce Z through the differential homomorphism R->F2, alpha->0, since alpha is the inseparable F2 Frobenius and d[1]=1. Denote its reduction U. Odd frame degree implies U invertible (both CRT components invertible). In the fixed invariant coframe, df=db U and df^(sigma)=db C_2 U, where C_2 is the binary C. The derivative of the previous N_1 is therefore

    A_1 = U^-1 C_2 U.

Indeed df A_1=df^(sigma), since n is odd. More directly, convert every nonzero pulled-back row a to the original split trace coframe b0=a U^-1. A projective normal is rational iff [sigma(b0)]=[b0 C_2], and equality of two normals is equivalent to equality of their converted projective rows. For e use C_2^e. No evaluation of an inseparable absolute Frobenius differential is involved. The shift matrix is explicit, sparse, and its action on a row t is (t_1,...,t_129,sum t_j) in characteristic two. In particular normal rationality can use just the binary frame change and shift; the full huge N_1 is unnecessary. A valid section first jet remains mandatory. This does not assert cheap point or section evaluation.

## 3. Matched written controls and remaining custody

Use the degree-three trace-zero analogue with difference basis e0-e1,e1-e2. C=[[0,-1],[1,-1]], C^3=I and C^-1=[[-1,1],[-1,0]], so C and inverse differ even modulo two. For a nonzero F2 elliptic point P and u=(P,0), C u=(0,P) whereas C^-1 u=(-P,-P), distinct; naive coordinate Frobenius fixes u but the descended trace point is not rational. For a point whose coordinates are a cyclic-compatible tuple, the displayed formula gives equality exactly when its rotated conjugate agrees. For normal transport take binary U=[[1,1],[0,1]], self inverse. C_2=[[0,1],[1,1]], U^-1 C_2 U=[[1,1],[1,0]], different from C_2. A row a=(1,0) maps to b0=(1,1); a A_1=(1,1), and (b0 C_2) U=(1,1), verifying the orientation in this example. It fails rationality over F2, as it should. These are algebraic controls, not assertions of theta jets. In the trivial kernel case K0=0, the point check is literal equality. For any nontrivial finite cyclic K0, an annihilator test can pass for a distinct subgroup of E^g[a]; exact membership remains needed. No new randomized or executable test.

Actual source binding status: Frobenius shift and basis order verified in construct_ppav.py; q^(sigma)=q C conditional on geometric trace-kernel identification used in the archived odd-frame proof. The actual H determinant receipt and H/B ordered input digest receipts exist, but they do not produce an accepted complete Z; canonical records retain the separate frozen paired target arms and containment/replay gates. The quotient generator bytes in the arithmetic lattice certificate are not yet a verified elliptic-coordinate K0 membership implementation. The section/linearization, nonzero projected seed, and invariant first jet on the target remain unbound. Do not substitute an arbitrary frame or a synthetic kernel for the actual selected quotient. No target dispatch, no scientific standing change, no Jacobian verdict.

Next: independently qualify the division-free formula on a small nonrational trace-zero frame with actual points and exact subgroup membership, then bind the actual K0 generator and accepted Z under existing reviewed containment/replay gates. The binary normal test does not require executing a full integer conjugate N_1. General realization, cases I/III, actual global cycle and independent scientific review remain open.

## Run report

GPT-6.2; exact build, thinking effort, provider session ID and concurrency cap unknown/not exposed, peak one coordinator and zero delegates; no override/delegation interface. Run hash not recomputed. Same-coordinator written algebra and matched hand controls; live GitHub source and branch provenance checked; no new Rust or other scientific execution, no target point or section evaluation, independent reviewer, aggregate CI or target dispatch. No frozen source, experiment or caps modified. Keep draft, no merge requested.
