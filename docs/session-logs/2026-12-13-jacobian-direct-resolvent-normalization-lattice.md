# Direct sign resolvent: exact finite normalization and infinity lattice

Lead LFD-ECC2K130-JACOBIAN, 2026-12-13 UTC. Conditional theorem for the explicit direct trigonal (1,131) branch profile. Not general genus-130 Jacobian nonexistence.

## Custody and scope

Live research draft #523, research/jacobian-signature-receipt-20261210, predecessor 09ac9694c836b2008311020ec56902848e7e62cd; ACTIVE-only ownership claim 8f1991ae55d24e5c73e09e510a31d5ff4a5bb612. Main base c480975d7b83d30c0636dcdfb4b0f159aafed122, main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, draft canonical 458c58bca78a42141ba53ec565828398ecc83edb. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, docs and session-logs scoped AGENTS 404. Earlier #165/#168/#173 merged; live search finds #523 as the open same-lead continuation; preceding bounded writer released. Workspace #432 predecessor 7c953d2d97c48a02580e41ecac685421a9fe91a0, tracking claim 2c61c84a3c7b598ad9871f7c720ce6d9aa38d096; root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, docs and docs/results scoped AGENTS 404, prior index 7fb067b0925c545cd6fdb29481246ee474edabc7, live main index fa2a34d1028ef6608106ef21ca95d51b7a59b95d. Workspace search returned Jacobian recovery and ECC2K history/transfer survey paths, research-kb README 5fe9157330e77dd0cecf18aa7a2b2d8e761f fetched. Dedicated KB/atlas retrieval interface not exposed, so no completeness claim. Inherited norm certificate blob 975ead09b3ea77dfad80bec985a6fd36c016e321 and Cartier-scroll blob 5f1860c027c37313b326c709398a781335fa324c read. No target dispatch.

## 1. Exact finite normalization, not merely an index bound

Assume the inherited cubic function field K/F2(t), x^3+Ux+pV=0, geometrically connected, with one finite branch polynomial p irreducible of degree 131 and infinity, local degrees (2,1) and different exponent two at the ramified points. Inherit the bounded twist norm identity

    A^2+pAV+HV^2=U^3, H=p^2(t+b+1)+pr,

where U monic of degree d in [88,131], V nonzero, v=deg V <=floor((3d-263)/2), gcd(U,pV)=1. At odd d equality holds in the bound on v (unique pole parity). Let a be the unique polynomial representative of A/U mod V of degree <v (a=0 if V=1). Define

    k=(U+a^2)/V,     l=(p+ak)/V,     y=(x^2+ax)/V.

Both k and l are polynomials. Indeed in the localization at primes dividing V, A/U-a is divisible by V; its square is divisible by V^2. Dividing the norm identity by U^2 therefore gives

    U+a^2 = p V A/U^2   (mod V^2).

Hence V divides U+a^2, and k = p A/U^2 mod V. Multiplying by a gives ak = p A^2/U^3 = p mod V, using the norm identity again. For V=1 all divisibility statements are vacuous.

Direct reduction in the cubic field yields the multiplication table

    x^2 = ax+Vy,
    xy  = p+kx+ay,
    y^2 = lx+ky.

Thus R=F2[t]{1,x,y} is an order: the three generators are independent over F2(t) by the degree-three minimal polynomial and the nonzero triangular change of basis. Every element is integral by its multiplication matrix. The traces of x and y vanish (trace x=0 and trace x^2=(trace x)^2=0); trace 1=1 and trace xy=p. The trace Gram matrix is

    [1 0 0; 0 0 p; 0 p 0].

Its discriminant is p^2. The discriminant of the integral closure on the finite chart is also p^2, by the assumed different and residue degree one relative to the finite p place. At every finite DVR the square of the order index is the ratio of these discriminants, so every local index is a unit. Consequently R is the full finite normalization, including all zeros of V and the wild p place. This is an explicit maximal basis, not an assertion that the plane model is smooth. The finite trace-zero module is exactly F2[t]x + F2[t]y.

## 2. Exact infinity lattice and scroll, including even degrees

Let s=1/t, n=ceil(d/2), m=132-n, D=d-v. Because 131+v <= floor((3d-1)/2) <3d/2, the infinity Newton polygon for the depressed cubic gives two roots of valuation -d/2 and one of larger valuation. Equivalently all roots have pole order <=d/2 by the monic polynomial valuation inequality, and at least one has pole order >=d/2 because the pairwise products sum to U. This latter argument suffices without specifying splitting. Hence z=s^n x is integral at infinity and primitive in the local trace-zero lattice: if z were divisible by s there, all conjugates of x would have pole order <=n-1, contradicting deg U=d>2(n-1). At finite places x is primitive by the explicit normalized basis.

Let E be the rank-two trace-zero vector bundle of f_*O_C (trace splits the base summand because 3=1 in characteristic two). Its determinant has degree -132 by Euler characteristic, since genus is 130. The section x realizes a saturated inclusion O(-n) into E at every place, with quotient O(-m). Since n<=66 and m>=n, Ext^1(O(-m),O(-n))=H^1(P1,O(m-n))=0, so this sequence splits. Therefore the exact splitting is

    f_*O_C = O + O(-ceil(d/2)) + O(-(132-ceil(d/2))).

This argument uses neither the theta equality hypothesis nor ordinarity; both are separate inherited filters. It applies over F2, not merely geometrically.

For a constructive lattice certificate, deg a<v<=n implies y has pole order <=D (each x^2 and ax has pole order <=d, and division by V subtracts v). Let u=s^D y. The local trace-zero pairing on the integral closure has discriminant of valuation two at infinity and is alternating (trace of a square is the square of trace). Extend primitive z to a local basis z,w; trace zw has valuation one. Write u=h(s)z+j(s)w with h,j in F2[[s]]. Since trace zu=s^(n+D)p, its valuation is n+D-131, giving ord_s j=n+D-132=:e>=0. For odd d the exact pole parity gives v=(3d-263)/2, so e=0. For even d, v<=3d/2-132 gives e>=0.

Subtract the truncation of h through degree e-1 using the polynomial

    H0(t)=sum_(i=0)^(e-1) h_i t^(D-n-i).

All exponents are nonnegative (the smallest is D-n-e+1=m-n+1>=1 when e>0); for e=0 take H0=0. Then s^m(y+H0 x)=s^(-e)(u+sum h_i s^i z) is integral, and the pairing with z has valuation one. These two elements give an infinity basis of the local trace-zero lattice, by the discriminant-index identity again. Combined with the finite unimodular change y->y+H0x, this is an explicit two-chart normalization and splitting certificate. h mod s^e may be obtained from the unique relation u=h z in the local module modulo s^e; no need to assume a particular field splitting at infinity or to treat the ramified point as a smooth point of the original plane model. No numerical value of H0 is asserted absent a tuple.

## 3. Consequence at the theta equality boundary

The preceding checkpoint only gave b<=ceil(d/2). Now b=ceil(d/2), c=132-b. At h0(L)=32, the inherited b>=64 still forces d in 127..131. The exact remaining degree/splitting pairs are

    d=127,128 -> (64,68)
    d=129,130 -> (65,67)
    d=131     -> (66,66).

Of the nine formerly admitted degree/splitting pairs, four are eliminated: d=129,130 with (64,68), and d=131 with (64,68) or (65,67). Five pairs survive, not a bound on the fraction of curves or tuples. The prior square-U exclusion is unaffected. No entire surviving d or trigonal stratum is excluded.

## 4. Matched algebra controls and boundary checks

Written positive nonconstant-V control for the multiplication table (not a target or a verified twist norm tuple): p=t^5+t^2+1, V=t^2+t+1, a=1, k=1+tV, U=1+Vk=t^5+t^3+t^2. Then p+k=t^5+t^3+t=V(t^3+t^2+t), so l=t^3+t^2+t. Both exact divisibilities hold, whereas with U replaced by U+V, the first still holds but k changes by 1 and p+ak becomes nondivisible by V. Thus only checking U+a^2 mod V does not certify closure. This is a matched polynomial-identity control, not a positive genus or ordinarity test. The previous V=1 genus-four examples have finite basis 1,x,x^2 and n=2, m=4 (replace 132 by g+2=6), in agreement with their two-chart calculation. Odd-degree boundary d=127,v=59 gives n=64,D=68,e=0; d=131,v=65 gives n=66,D=66,e=0. Even d=130,v=63 gives e=0; decreasing v to 62 gives e=1, H0 term degree 3, and m=67. Even d=128,v=0 gives e=60, truncation exponents 64 down to 5, all allowed. This checks the indexing including large defect and no defect. No random seeds or timing are applicable.

## Validation and open threads

Same-coordinator written norm congruence, multiplication, discriminant-index, local primitivity, bundle splitting and matched arithmetic controls. Local command -v rustc/cargo/gh returned no paths; git ls-remote ... HEAD failed "Could not resolve host: github.com"; connected GitHub reads/writes used instead, no clone. No scientific computation, concrete p/B/tuple, Rust run, independent reviewer, aggregate CI, frozen-contract change or target dispatch. Model GPT-6.2, exact build/effort/provider session ID and concurrency cap unknown, no delegate or effort override exposed, peak one coordinator. Run hash rh1-ff81d94ea8f923bf recomputed via printf/sha256sum. Independent review of the inherited geometry and norm premises remains mandatory. Next exploit the full trace-zero normalized basis for explicit Cartier/Hasse-Witt matrix conditions or exact local fiber profiles at primes dividing V, where plane reduction alone is insufficient. General realization, coprime incidence <131 and actual geometry/full local module remain open, standing unchanged. Keep draft.
