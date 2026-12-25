# Balanced scroll: exact orbit reduction and uniform correlated count bound

LFD-ECC2K130-JACOBIAN, 2026-12-14 UTC. Written conditional counting theorem, not an existence or nonexistence result for the target Jacobian.

## Custody

Live #523 open draft, prior head 727c6e57dd4bacd83aaa1f1ff6068b2485fdfc41, main base c480975d7b83d30c0636dcdfb4b0f159aafed122, isolated branch research/jacobian-signature-receipt-20261210; ACTIVE-only claim 546cd9d0365d5043efdb5cf7d4be56df55bf44e4. #165/#168/#173 merged, #523 sole exact-lead open PR in current search. Main and branch root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs and session-log scoped instructions 404. Main canonical 969c27251551f75bcf1c494cf0d72c4b5fc42a01, branch canonical fc94d0aea243b9459a0ee3cd0fc94da2fc92b371. Workspace #432 prior b06fa5d77ce074e11fb9167bffc465c7c44abfe8, claim d8f425bfe8243cfe13ba1861ffb96d80133f6a7b, root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57; docs/results scoped instructions 404. Inherited fixed-P proof c09f8724cbfe184786fac21ca7ef3411dce2bb7f, infinity proof 8926467562cf4d9e5d1554536f59cbdc18dbb1cc, middle character bound fa72c38fdc3b553f0e751d3380a921e6baa36ed9 with archived controls. Live knowledge and research-kb READMEs read; exact-lead code searches empty in those repositories, workspace search found recovery and history survey; dedicated KB/atlas interface unavailable and atlas README 404, not a comprehensive prior-art check. Local git ls-remote failed DNS, rustc/cargo/gh absent on PATH; connected isolated branch publication. No frozen edit.

## 1. Constant conjugation removes the H=1 and deficient-V difficulty exactly

Set n=66. In the balanced box all four polynomial entries of M=[[B,D],[V,E]] have degree <=n, det M=P monic irreducible of degree 2n-1=131. Let z=1/t and M0,M1 be the constant and linear coefficients of z^n M(1/z). For the required wild infinity gate, M0 is a rank-one idempotent with trace one, and M0 M1(I+M0) !=0 (inherited exact local criterion).

For S in GL2(F2), the map M -> S^(-1) M S is a bijection of the balanced fixed-P box. It preserves the infinity criterion by conjugation. It also preserves every finite splitting gate: M is the squaring matrix on the trace-zero basis (x,z); at a place of degree d the linear Frobenius matrix M M^(2)...M^(2^(d-1)) is conjugated by the same S, because S has binary entries. Its fixed-space rank gives the splitting type. This argument only needs the inherited normalized local criterion and is not an isomorphism classification.

There are six rank-one idempotents in Mat2(F2), specified by distinct image and kernel lines among the three lines. They are a single conjugacy orbit. Exactly two have lower-left entry one (image e2, kernel (1,1), or image (1,1), kernel e2, equivalently matrices [[0,0],[1,1]] and [[1,0],[1,0]]). Hence exactly one third of the passing tables have deg V=n. More precisely the passing strata (delta,v)=(0,1),(0,0),(1,1) each comprise two leading idempotents and have identical cardinality, whereas (1,0) has none. For (1,1), the first leading column vanishes and the simple determinant and wild condition force the primitive lower coordinate one, by the inherited delta=1 criterion. This proves the exact aggregate H=1 count from the H=0 full-V count, not independence of individual first columns.

## 2. Exact five-bit Fourier reduction in the full-V stratum

Fix monic V of degree n coprime to L=t^4+t (otherwise finite inert impossible). Write B=b+Vg, E=e+Vh with deg b,e<n, b a unit mod V, e=P/b mod V, g,h in F2. D=(P+BE)/V automatically has degree <=n. Set j=g+h and f=(b/V)^2+e/V. The finite cubic is w^3+(f+j)w+P/V^2. At infinity, c=P/V^2=z+O(z^2), f=e_(n-1) z+O(z^2). The monogenic gate is therefore j=1 and e_(n-1)=0: j=0 is totally ramified, and at repeated root one the base derivative is e_(n-1)+1. For every admissible b there are precisely two choices (g,h) with j=1.

Let q=t^2+t+1 and alpha its root. Let G=F2 x F2 x F4 x F2 as an additive group of order 32, and F=(f(0),f(1),f(alpha),e_(n-1)). Define c=P(alpha)/V(alpha)^2. Finite rational inertia forces f(0)=f(1)=0. The quadratic inert set for f(alpha) is I_c=F4 minus {1} if c=1, and {1} otherwise, by the inherited cubic root count with j=1. Thus S_c={0}x{0}x I_c x{0}, cardinality N(V)=3 or 1. No residue independence.

For any binary linear functional lambda on G_fin=F2 x F2 x F4, and nu in F2, put
  K_V(lambda,nu)=sum_{b unit mod V} (-1)^[lambda((b/V)^2 at finite places)+lambda(e/V at finite places)+nu e_(n-1)],
  C_c(lambda)=sum_{u in I_c} (-1)^lambda(0,0,u).
By additive Fourier orthogonality the exact entire balanced count is
  T_bal(P) = (6/32) sum_{monic deg V=n, gcd(V,L)=1} sum_{lambda,nu} C_c(lambda) K_V(lambda,nu).
Factor 6 is the orbit factor 3 times the two g,h choices. The zero frequency contributes M_bal=(3/16)*sum_V N(V)phi(V)=(3/16)*2^66 W_66 with W_j from the inherited rational generating functions. The exact correction is retained. This completes an aggregate reduction across both H values; no enumeration of target V.

## 3. Uniform bound including repeated factors and nonprimitive frequencies

Write psi_V(x)=(-1)^[t^(n-1)](x mod V), primitive by the top-coefficient pairing. Any lambda on G_fin is represented uniquely by A of degree <4 via the top coefficient of A times the finite residue polynomial mod L, because this pairing on R/L is nondegenerate. For lambda composed with coordinatewise square write A' of degree <4. Weighted CRT reciprocity gives the top coefficient of A*(x/V mod L) mod L equal to [t^(n-1)](A L^(-1) x mod V): expand Ax=V F0+L G0 with deg F0<4, deg G0<n; compare the coefficient of t^(n+3), absent from Ax since deg Ax<=n+2. This proves the identity without assuming V squarefree. Hence
  K_V(lambda,nu)=sum_{b unit} psi_V( (A'/L)b + ((A+nu L)/L)P/b ).

For lambda=0,nu=1, the sum is the primitive additive unit sum mu(V), as e runs over units; indeed for p^a subtract the sum over the nonunits from the sum over the entire ring, giving -1 for a=1 and 0 for a>=2. Its absolute value <=1. This frequency must not be bounded by a nonzero-two-parameter Kloosterman theorem.

For lambda !=0, both A' and A+nu L are nonzero; their product has degree <=7. For any prime p not dividing that product (and not dividing L), both multipliers are units. Rescale b to obtain the same unit-parameter primitive local Kloosterman sum as the previous middle-bound proof, including each prime power. Its bounds 2 sqrt(Q) for exponent one and Q^(4a/5) for a>=2 apply to every such local parameter. They need no condition on its derivative. At bad primes p dividing A'(A+nu L), use the trivial bound 2^(a deg p). Since V coprime to L all relevant bad primes have degree >=3, and there are at most two distinct ones. Split V=S U into its bad-prime-supported and remaining parts, respectively. CRT and the prior squareful/divisor majorant for U of degree m (uniform in unit parameters and primitive local characters, including arbitrary CRT weights) give a sum <32(m+1)2^(3m/2). Therefore
  sum_{deg V=n, (V,L)=1} |K_V(lambda,nu)|
  <32(n+1)2^(3n/2) prod_{bad p not dividing L} (1-2^(-deg p/2))^(-1)
  <96(n+1)2^(3n/2),
using 2^(-3/2)<3/8 and (8/5)^2<3. This argument allows arbitrarily high bad-prime exponents, not just squarefree V. No cancellation between moduli assumed.

For the nonzero finite lambda, the total uniform Fourier-coefficient weight over the 30 pairs (lambda,nu) is <=42: six have zero quadratic component and weight <=3; twenty-four have nonzero quadratic component and weight <=1 (sum over all F4 is zero, or the inert set is singleton). The infinity-only frequency has weight <=3. Consequently
  |T_bal-M_bal| <= (3/16)(42*96*67*2^99 + 3*2^66)
with strict inequality in the first term. Normalize by the inherited 9*2^131:
  |T_bal-M_bal|/(9*2^131) < 5628*2^(-32) + 2^(-69) < 2^(-19).
For the final inequality, 5628+1<8192. Uniform in irreducible P; no approximation of the exact signed term. The earlier leading pole W_j~(8/27)2^j yields main leading fraction 1/81, not an exact fraction or a bound on number of distinct curves. This is a marked-table error bound, not an exclusion.

## 4. Matched written controls

An actual small balanced determinant control n=5: V=t^5+t^2+1, P=VL+1=t^9+t^4+t^3+t+1. Both monic, P irreducible: no linear or quadratic divisors (P mod q=1), remainders at the two monic irreducible cubics t^3+t+1,t^3+t^2+1 are t,t^2+1, and at the three monic irreducible quartics t^4+t+1,t^4+t^3+1,t^4+t^3+t^2+t+1 are t,t^2+t+1,t^3+t+1 respectively. All nonzero; any reducible degree-nine polynomial has a factor of degree <=4. V is also a unit mod L, with V mod q=1. Take b=e=1: f at all finite places is zero, e4=0, c at q=1, so the j=1 choices (g,h)=(0,1),(1,0) both pass. Direct positive table B=1,E=1+V,D=L+1 has determinant P, M0=[[0,0],[1,1]], M1=[[0,1],[0,0]], and the projected derivative on kernel (1,1) is (0,1). Same b,e,P with g=h=0 has M0=[[0,0],[1,0]], trace zero and rational fibers not inert. Same P,V with b=t and e=t^4+t (since t(t^4+t)=1 mod V) has f(0)=0,f(1)=1 and e4=1: both j choices fail, distinguishing first columns. Swapping basis e1,e2 conjugates the positive table to a leading projector with lower-left entry zero, preserving all gates and confirming the missing-stratum orbit mechanism. These are hand arithmetic controls, not executable counts or a genus-130 sample.

Fourier controls: the sum of all coefficients of the indicator of I_c equals 4 if 0 in I_c, else 0; for c=1 this is 4 (coefficients 3 and three nontrivial signs summing to 1), for c!=1 zero (singleton at 1). The infinity-only squarefree versus repeated-prime controls follow from the exact local additive unit sum -1 versus zero. The bounds use 42=6*3+24 and 5628<8192. All checks written by the same coordinator.

## Open threads

Next independently qualify the six-idempotent orbit, weighted Fourier identity, zero-frequency and bad-prime treatment with a pinned deterministic Rust small-box direct table enumeration (including the explicit degree-nine control and repeated-prime moduli). Then higher-degree profiles/finite branch and actual tuple or independent inherited geometric review. No new scientific computation, independent reviewer, full integer Weil match, target dispatch, aggregate CI acceptance, random treatment or standing change. No geometry stratum excluded. GPT-6.2, exact build/effort/session and worker cap unknown; no delegation or effort override exposed; peak one coordinator. Run hash not recomputed. General Jacobian realization remains open; keep drafts.
