# Sign-lift Frobenius gate beyond the quadratic genus screen

Lead: LFD-ECC2K130-NONGALOIS-COVER. Standing: written proof, author-checked arithmetic and explicit geometric control; independent review and executable replay pending. This is a necessary condition, not a new genus-131 construction or a claim of a cryptanalytic advantage. Predecessors #84, #159, #176 remain unchanged. #178 reconciled the previous writer; #184 merged tracking-only; #186 is the recovery/results PR.

## 1. Hypotheses and normalized sign base change

Let E/F2 be y^2+xy=x^3+1. Suppose C/E is a separable degree-131 cover of smooth projective geometrically connected curves with J(C) isogenous over F2 to the frozen Weil restriction W=E x A, and natural geometric and arithmetic monodromy S_131. Let D be its quadratic sign quotient (of the Galois closure, not of C), and let Y be the normalization of C x_E D. Then Y/C is quadratic, Y/D has degree 131, and all four curves are geometrically connected. Write B for the reduced branch locus of D/E and B_C for that of Y/C. Use r=#B(kbar), r_C=#B_C(kbar). This also treats geometrically connected unramified sign quotients (empty branch sets), but not constant sign quotients with geometric A_131 or general A-as-factor curves.

At a geometric branch point of D/E, its inertia I acts on the 131 letters and sign:I -> C2 is onto. A point of C over this point corresponds to an I-orbit, with inertia for Y/C given by the restriction of sign to the stabilizer I_x. Thus an orbit contributes to B_C precisely if its stabilizer has odd permutations. An odd-size orbit always contributes: an even-sign stabilizer would have even index in I. Because 131 is odd, at least one orbit is odd. Consequently each closed P of B has at least one Q in B_C lying above it, and no Q in B_C lies over a point outside B. Frobenius permutes the eligible I-orbits; closed degrees above P have the form d*l, where d=deg P and l is an orbit length of this Frobenius permutation. I is nontrivial, so there are at most 130 I-orbits, hence l<=130. In fact the eligible count at any geometric branch is at most 129: if there are 130 inertia orbits then the unique nonsingleton is a pair, I is a single-transposition C2, and the pair does not contribute. Therefore r<=r_C<=129r. These are geometric counts, not counts of closed places.

The sign different is at most 260 by #176. Every ramified quadratic place contributes at least 2d, so d<=130. At the equality endpoint g(D)=131, #176 forces every inertia to be a single-transposition C2. Then the ramified pair does not contribute to B_C, the other 129 sheets do, r_C=129r, and Y/D is everywhere etale since the intersection of inertia with A_131 is trivial.

## 2. Mod-two zeta identity: a new filter on the relative factor

For a reduced finite closed-point set S define b_S(T)=prod_{P in S}(1+T^deg P) in F2[T] (empty product 1). Use L_X(T) for the reciprocal Weil polynomial (zeta numerator) and an overbar for coefficient reduction mod 2. For ANY geometrically connected separable quadratic cover X'/X of smooth proper curves over F2, local Euler factors give

    Z_X'(T) = Z_X(T)^2 b_S(T) (mod 2, as formal power series).

At an unramified split place the local factor is squared. At an inert place the factor (1-T^(2d))^(-1) is its square modulo 2. At a ramified place the single degree-d factor replaces two and the correction is 1+T^d. Since Z_X=L_X/((1-T)(1-2T)), the identity becomes

    (1+T) bar L_X' = bar L_X^2 b_S.

Apply it twice, to Y/C and D/E. Pullback and norm for Y/D show that J(D) is an isogeny factor of J(Y), so P= L_Y/L_D is an integer polynomial (monic characteristic polynomial of the complementary abelian variety, in reciprocal convention). Similarly L_C/L_E=L_A is integral. In F2(T), and in fact F2[T],

    bar P = (bar L_C / bar L_E)^2 * b_BC / b_B.

The branch quotient is polynomial: for each P in B at least one Q above P belongs to B_C, and 1+T^deg P divides 1+T^deg Q. Choose one such Q separately for each P; cancellation is legitimate even when different factors share roots.

In the frozen class L_C=1-s_131 T^131+2^131 T^262, with s_131 odd (also follows from s_0=2,s_1=-1,s_k=-s_(k-1)-2s_(k-2)). Hence bar L_C=1+T^131 and bar L_E=1+T. Their quotient is Phi_131=1+T+...+T^130, irreducible over F2: 2^10=107, 2^26=53, 2^65=130 modulo 131, so ord_131(2)=130. Neither b_BC nor b_B can contain Phi_131: the degree of each place involved is d or d*l, both factors at most 130, and 131 is prime. Therefore:

    bar P = Phi_131(T)^2 * (b_BC(T)/b_B(T)),
    multiplicity of Phi_131 in bar P = exactly 2.

This is a necessary arithmetic lifting test for every natural geometric S_131 cover satisfying these frozen hypotheses, including all ramified sign genera; in the unramified connected case the branch quotient is 1. It does not exclude all sign covers or prove any S_131 lift exists. It does not presume any of the unknown local Frobenius cycle types. A candidate auxiliary cover lacking the required irreducible degree-130 factor with multiplicity two is rejected. The condition is derived from the frozen Weil polynomial, so passing it cannot replace verification of that full polynomial.

## 3. Relative p-rank and sharp endpoint defect

The degree of a zeta numerator reduced mod p is the p-rank: the nonzero reduced roots of the characteristic polynomial are exactly its slope-zero roots. Equivalently, it is the degree of the unit-root part. The same quadratic zeta identity yields f(X')=2 f(X)-1+sum deg S. Thus f(D)=1+r, f(Y)=261+r_C, and the relative abelian factor has p-rank f(P)=260+r_C-r, where notation f(P) refers to the abelian factor with numerator P, not to a polynomial genus.

At g(D)=131 the etale map Y/D gives g(Y)=1+131*130=17031, relative abelian dimension 16900, and

    f(Y)=261+129r
    f(P)=260+128r
    dim(P)-f(P)=128(130-r).

This is stronger than sign-genus alone: it determines the exact relative p-rank deficit from the reduced branch count of any endpoint lift. The auxiliary Y is ordinary iff D is ordinary iff r=130 at this endpoint, conditional on C's frozen ordinarity. In particular the explicit one-branch endpoint D_131: z^2+z=x^128*y (jump 259 at O) would force f(D)=2, f(Y)=390, relative p-rank 388, relative defect 16512. An ordinary etale auxiliary over this D cannot be the required lift. This does NOT exclude the D_131 lift itself: an etale odd-degree cover of a nonordinary curve need not be ordinary. Do not infer ordinarity of D from C or transfer ordinarity through a nonexistent C->D map.

## 4. Exact positive lifting control (degree three, same base)

This is an actual geometric lift, not a toy attack or reopening of #84. Take the normalization C3 of u^3+u^2=y over E. Over kbar(E) a root would have its only pole at O, of order 1 because y has a unique pole of order 3; impossible by genus-one Riemann-Roch. A reducible cubic has a root, so the cubic is geometrically irreducible. Its derivative u^2 is nonzero at generic points. The three geometric zeros of y, namely (1,0),(a,0),(a^2,0) for a^2+a+1=0, are simple: x^3+1 has distinct roots and y is a local parameter there by the nonzero x partial derivative. Locally u^2(u+1)=y, giving one ramified pair of index 2 and a singleton. The different of the ramified branch is 2 (derivative u^2 in the local parameter u). At O use t=x/y and w=tu; w^3+t*w^2+t^3*y=0 reduces to w^3+1, separable. There is no ramification there or at other finite points. Geometric monodromy is S3 (transitive cubic with a transposition), hence arithmetic monodromy also S3. Riemann-Hurwitz gives genus C3=4.

To compute the sign field, shift u=v+1, obtaining v^3+v+y. For its roots r,s,t with r+s+t=0 set U=r^2*s+s^2*t+t^2*r and V=s^2*r+t^2*s+r^2*t. Direct expansion gives U+V=y, UV=1+y^2. Odd permutations interchange U and V. Thus U/y satisfies z^2+z=1+1/y^2; adding 1/y yields D3: z^2+z=1+1/y. Its ramification is exactly the three simple poles of 1/y and its genus is 4. It is ordinary by the quadratic p-rank identity (r=3).

Let Y3 be the Galois closure, equivalently normalized C3 x_E D3. It is etale of degree 3 over D3, so genus Y3=10. The three branch points give B_C3=B in closed degrees because only the single unramified sheet above each base branch contributes. For this control the general mod-two congruence predicts relative bar P3=(bar L_C3/bar L_E)^2.

Exact hand counts, independently checkable via the supplied Rust enumerator (not executed here):

| extension degree | E | C3 | D3 | Y3 |
|---:|---:|---:|---:|---:|
|1|4|3|5|3|
|2|8|11|9|15|
|3|4|9|5|15|
|4|16|31|21|51|

For the counts at affine points with y != 0, count roots of u^3+u^2=y, count roots of z^2+z=1+1/y, and assign 6 points of Y3 iff the cubic splits into three distinct roots. At y=0 the contributions (C3,D3,Y3) are (2,1,3) since N_S3(C2)=C2, and at O they are (1,0,0) in odd extension degree and (3,2,6) in even extension degree.

Details of the largest manual row: use a primitive alpha in F16, alpha^4=alpha+1, encoded as binary polynomial bits. The 15 affine E points have y=0 (3), y=1 (2), y=alpha^5,alpha^10 (3 each), and y in the Frobenius orbit of alpha^3 (1 each). This follows by cubic root inspection for x^3+yx+y^2+1=0; representatives alpha and alpha^7 give no roots, alpha^3 has x=alpha^12. The other two degree-four exponent orbits are {1,2,4,8} and {7,14,13,11}. Values of u^2(u+1) on representatives u=alpha,alpha^3,alpha^7 are alpha^6,alpha^5,alpha^8. Together with u=0,1 and the F4 elements this yields cubic root counts 2,0,3,3,1 on the respective E y classes. At the last class the absolute trace of 1/y is 1 (alpha^12+alpha^9+alpha^3+alpha^6=1), so D3 has no points there. This gives the row 16,31,21,51 including infinity.

Newton identities through degree 4 and the genus-four functional equation give

    L_C3 = 1+3T^2+8T^4+12T^6+16T^8
    L_D3 = 1+2T+4T^2+4T^3+5T^4+8T^5+16T^6+16T^7+16T^8.

As an independent representation-theoretic identity, the regular S3 representation is 1+sign+2*standard, the cubic permutation is 1+standard and the sign permutation is 1+sign. Artin factorization gives L_Y3*L_E^2=L_D3*L_C3^2, including local inertia invariants. The four point-count rows obey the resulting exact trace identity. Consequently bar L_C3=1+T^2, bar L_D3=1+T^4, bar L_Y3=1+T^6, and relative bar P3=1+T^2; the quadratic Euler-factor congruence agrees. The p-ranks are (E,C3,D3,Y3)=(1,2,4,6). This is also a negative control against replacing the frozen ordinarity requirement of C by ordinary sign data: D3 is ordinary, C3 is not. It is not a counterexample in the other direction.

## 5. Evidence, limitations, next action

Frozen input: base main d5808fc9ae271c0d70cdf31b20c5bb4d5458fb4f, docs/ecc2k130-weil-factor-A.md blob acaeb99e68f2c4e87ebbbd6eecaba857206a4a72, sign report blob d69aec842ab33b75c478ae9feec54b58cd3706c4, previous checkpoint blob ae4ed7f45879d1a037311d56ddfb317db1185af2. #176 and #178 verified merged; #176 head 1864c20475f0de1baed10d244f5df747bb9fb5a0 CI completed successfully (run 46751431523). #84 and #159 merged, their closures preserved. Root AGENTS.md blob 16dce767a08cc83c1157f1f9f2465051ba118615; current tree has no scoped AGENTS for this lane. Workspace AGENTS and results index inspected; no same-lead index match; KB and lead-atlas live services not exposed, snapshot tree/skill paths only. No claim of exhaustive prior-art clearance. The predecessor proof and session log were inspected from live main.

New numerical evidence: exact manual arithmetic in section 4 and explicit proof; no newly executed Rust tests. The local runtime has no rustc, no installed rustup toolchain, and curl -I --max-time 8 https://static.rust-lang.org/dist/channel-rust-1.90.0.toml failed with DNS resolution error. Do not silently use a different language or mark these controls executed. Pinned command: rustc +1.90.0 --edition=2021 -C overflow-checks=yes -D warnings --test controls.rs -o /tmp/sign-lift-tests && /tmp/sign-lift-tests --nocapture (or invoke an installed exact-version rustc directly without +1.90.0). Deterministic exhaustive degrees 1,2,3,4; moduli 0x3,0x7,0xb,0x13; no seeds, no timings, no paid resources. The proof is author-checked, not independently reviewed or kernel-certified. GPT-6.2 family; serving build and effort not exposed; no delegate interface or concurrency allowance exposed; peak one coordinator. No invented independent review.

Next exact iteration: replay controls with pinned Rust and independent review, then for the explicit single-rational-branch endpoint candidate D_131 test whether the etale A_131 torsor on D can yield the required relative p-rank spectrum (primitive-131 irreducible factor squared plus the 128-degree branch quotient). Charge all remaining conductor for smaller gD using #176's exact slack; do not repeat the sign-genus enumeration. The full nonabelian embedding, required Weil polynomial, target action, map evaluation, relation yield and cost remain open. No target map or benchmark has been produced.

Standard background: Booher–Pries, Realizing Artin–Schreier covers of curves with minimal Newton polygons in positive characteristic, https://doi.org/10.1016/j.jnt.2020.04.010 (p-rank/Deuring–Shafarevich); A note on some Picard curves over finite fields, https://doi.org/10.1016/j.ffa.2014.12.002 (slope-zero p-rank). The congruence proof here follows directly from Euler factors, without assuming an unverified general tensor or cover theorem.
