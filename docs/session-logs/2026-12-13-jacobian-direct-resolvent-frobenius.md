# Direct sign resolvent: normalized Frobenius and single-vector cyclotomic certificate

Lead LFD-ECC2K130-JACOBIAN, 2026-12-13 UTC. Conditional necessary test on the explicit direct trigonal family, not general Jacobian nonexistence.

## Custody and ownership

Live #523 is open draft, branch research/jacobian-signature-receipt-20261210, predecessor 034f83c2b14806ea3726f8bd62669c8f8fb80ceb, main c480975d7b83d30c0636dcdfb4b0f159aafed122. #165/#168/#173 merged, #522 closed, live search finds #523 as sole open exact-lead continuation. Prior writer released; stale Dec 6 historical line not treated as a competing live PR. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs and session-logs AGENTS returned 404. ACTIVE-only claim cd5a469f7219360f8d1eeb3c7a44ec4ce92cc3e4. Main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, draft da0359c747538779c868a3ef16de624ccc3dbeed. Read preceding normalization proof blob 31c2f5a73773cfead664a1401531df2492ff5b49 and Cartier and cubic norm controls 5f1860c027c37313b326c709398a781335fa324c and 975ead09b3ea77dfad80bec985a6fd36c016e321. Workspace #432 open draft predecessor 1aa4a6790510606cb0a5dc89a10283bf4b739d7e, ACTIVE claim 96ffc0d7f52db1e50920bbfeb279bfe45d15394c, prior index 825d68c7235072fd93fbc51bd7182b90cbf72c87, main index fa2a34d1028ef6608106ef21ca95d51b7a59b95d; workspace AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, scoped docs/results AGENTS 404. Live KB README 5fe9157330e77dd0cecf18aa7a2b2d8e761f and workspace recovery/history search retrieved; dedicated KB/atlas and worker delegation interfaces not exposed. No target dispatch.

## 1. Explicit normalized Hasse-Witt matrix

Inherit the preceding finite maximal order basis (1,x,y), cubic x^3+Ux+pV=0, y=(x^2+ax)/V, k=(U+a^2)/V, l=(p+ak)/V, and infinity correction H=H0 such that z=y+Hx and (1,t^-n x,t^-m z) is the infinity basis, n=ceil(d/2), m=132-n. Here H denotes the correction polynomial, not the norm coefficient from earlier notes. In this section n+m=132 and C has genus 130; the same formulas work with n+m=g+2 for controls.

Direct squaring gives
    x^2 = B x + V z,
    z^2 = D x + E z,
    B=a+VH, E=k+VH^2, D=l+aH^2+HE.
All coefficients are polynomials. The determinant B E + V D = ak+Vl = p. This follows by direct cancellation in characteristic two, or by the unimodular triangular basis change and its Frobenius twist. Infinity integrality of squares in the chosen basis implies
    deg B <= n, deg V <= 2n-m,
    deg D <= 2m-n, deg E <= m
(with zero polynomial allowed). These degree inequalities follow by expanding (t^-n x)^2 and (t^-m z)^2 in the actual infinity basis; coefficient regularity is exact. For odd d the previous proof gives H=0. Do not set H=0 indiscriminately for even d.

Compute H^1(C,O_C) by the two affine charts over P1 (finite map), using the trace splitting. Its F2 basis consists of the classes
    X_i=t^-i x (1<=i<=n-1), Z_j=t^-j z (1<=j<=m-1).
Indeed in each summand the quotient of F2[t,t^-1] by F2[t]+t^-n F2[t^-1] (or m) has precisely those Laurent monomials. Squaring preserves the chart coboundaries, so absolute 2-Frobenius F on H^1(O) is the following explicit 130 by 130 binary matrix, with rows indexing outputs and columns inputs. For a polynomial P, P_e denotes its t^e coefficient and is zero outside its range:
    F[X_j,X_i]=B_(2i-j), F[Z_j,X_i]=V_(2i-j),
    F[X_j,Z_i]=D_(2i-j), F[Z_j,Z_i]=E_(2i-j).
This formula does not use plane smoothness at V or a differential basis on the singular plane model. It requires the certified normalization and infinity correction. The constant trace summand has H^1=0. Under Serre duality the Cartier matrix on H^0(Omega) in the dual basis is the transpose over F2. Rank 130 is exactly ordinarity. The square-U obstruction remains valid but is strictly weaker than the full matrix condition.

## 2. Target modulo-two certificate with one vector

The canonical target has P_W(T)=T^262-s131 T^131+2^131 with s131 odd; P_E(T)=T^2+T+2. Hence reducing the exact quotient P_A=P_W/P_E gives
    P_A mod 2 = T^130 Phi_131(T),  Phi_131(T)=1+T+...+T^130.
For any smooth proper candidate C/F2 with J(C) in the target class, reduction of crystalline Frobenius on H^1 gives its de Rham action; the Hodge subspace H^0(Omega) is killed by absolute Frobenius and the quotient H^1(O) carries F. Thus det(TI-F)=Phi_131(T). This argument uses the characteristic polynomial convention for Frobenius, not a reciprocal zeta numerator; the target reduction happens to be reciprocal after removing T^130.

Phi_131 is irreducible over F2: 131 is prime, 2^65=-1 mod 131 by the supplementary quadratic reciprocity law (131=3 mod 8), 2^10=107 mod 131, 2^13=70 and 2^26=53 mod 131. None of the maximal proper-divisor powers 65,26,10 of 130 equals 1. Therefore ord_131(2)=130.

Let v=X_1 (nonzero because n>=44). Define S=sum_(i=0)^130 F^i v. Then the following are equivalent on the normalized 130-dimensional cohomology:
    (i) det(TI-F)=Phi_131(T);
    (ii) S=0 for this single fixed v;
    (iii) F^131 v=v and Fv != v.
Proof: (i) implies (ii) by Cayley-Hamilton and implies (iii) by irreducibility. If (ii), the annihilator polynomial of nonzero v divides irreducible Phi_131, so is exactly Phi_131; its degree 130 equals the entire dimension, proving (i). If (iii), the annihilator divides squarefree T^131+1=(T+1)Phi_131, is not T+1, and has degree <=130. It must therefore be Phi_131. In particular checking merely F^131 v=v is not sufficient (identity matrix control); checking merely rank 130 is not sufficient either. Every nonzero vector in a passing matrix has exact period 131, and its orbit has exactly one binary linear dependence, the sum of all 131 orbit vectors. A deterministic test uses 130 matrix-vector applications plus XOR accumulation, with one 130-bit state and one accumulator in addition to the matrix. This is an operation-count upper bound for the algebraic check, not a benchmark or a full Weil-polynomial certificate.

## 3. Exact matched hand controls (existing genus-four pair)

Use the previously certified smooth normalized genus-four controls p=t^5+t^2+1, V=1, U=t^4 versus U=t^4+t. Here a=H=0, k=U, l=p, y=z=x^2, (n,m)=(2,4). Both have the same branch degrees (1,5) and splitting. In basis (X1,Z1,Z2,Z3) the coefficient formula gives:
    square:    X1 -> Z2, Z1 -> 0,  Z2 -> 0,  Z3 -> X1+Z2;
    nonsquare: X1 -> Z2, Z1 -> Z1, Z2 -> Z3, Z3 -> X1+Z2.
For the first, rank=2, F^3=0 and characteristic polynomial T^4; for the second, rank=4, Z1 is fixed and X1 generates the invariant three-dimensional block with relation F^3 X1=X1+F X1. Characteristic polynomial (T+1)(T^3+T+1). Thus the prior nonsquare control really is ordinary (not previously established merely by nonexactness of eta). It also demonstrates that ordinarity alone does not force irreducibility. These are hand-derived matrices, not a run. For a dimension-four purely linear positive cyclotomic analogue, multiplication by T on F2[T]/(Phi_5) has sum of five iterates of 1 zero and period five; identity on the same dimension has period one and sum 1. This tests the distinction between the period-only and exact criterion. No random inputs or timing.

## 4. Additional normalized local fiber criterion at V primes

For any irreducible q|V, p and a are units in the residue field k_q (a^2=U there). The normalized multiplication table, not plane reduction, splits the finite etale fiber into x=0 and x=a factors. In the first, xy=p+kx+ay yields y=p/a, giving a rational component. In the second, y^2+k y=l a, with k=p/a nonzero by p+ak=Vl. Thus the other two geometric points are both rational over k_q iff Tr_{k_q/F2}(la/k^2)=0, and otherwise form a quadratic pair. This supplies an exact split/transposition distinction at every V prime, without taking roots of repeated plane factors. For a hand local control over F2 with a=p=k=1, V=0 in the residue field and l=0 or 1, the two quadratics are y^2+y=0 or 1 respectively; the first has two distinct roots and the second is irreducible. Both multiplication tables satisfy the reduced determinant condition p=ak+Vl=1. These are local algebra controls, not global candidate curves.

## Validation, limits and open threads

Same-coordinator written Cech, crystalline reduction, cyclotomic irreducibility, matched genus-four and local algebra controls. No executed scientific computation, no Rust replay, actual target tuple, independent scientific review, aggregate CI or target dispatch. Model GPT-6.2; exact build/effort/provider session ID and concurrency cap unknown; no effort/delegation control exposed, peak one coordinator. Run hash not recomputed in this iteration. The conditional matrix criterion is exact for the mod-2 Weil factor, not sufficient for the integer Weil polynomial or the Jacobian realization question. No surviving degree/splitting stratum is eliminated by the formulas alone. Next implement a pinned Rust coefficient extraction and single-vector replay on the two frozen hand controls and a certified normalized tuple; seek a structural contradiction with the required cyclotomic orbit or obtain an actual tuple. General realization, coprime incidence <131, actual geometry/full local module and independent review remain open; standing unchanged. No merge requested.
