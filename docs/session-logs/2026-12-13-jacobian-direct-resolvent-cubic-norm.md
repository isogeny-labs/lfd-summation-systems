# Direct sign resolvent: bounded cubic norm certificate on the quadratic twist

Lead LFD-ECC2K130-JACOBIAN, 2026-12-13 UTC. Conditional structural construction criterion for the exceptional (1,131) quadratic branch profile, not a target realization or a class-wide obstruction.

## Custody and scope

Dedicated open draft #523, research/jacobian-signature-receipt-20261210. Predecessor 68fc4fd9af6300c6172fc490787b2dd1c355b1fb, ACTIVE-only claim 7163e0a84256adcc9ee209033cdb271057ca9140. Live base c480975d7b83d30c0636dcdfb4b0f159aafed122; main canonical and branch canonical read, branch blob c068a99131aba19c78338aa899853843c244d64b. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs and session-log AGENTS 404. Predecessors #165/#168/#173 closed/merged, exact open same-lead search finds #523 only; preceding bounded writer released. Workspace #432 predecessor b952fe6e5359646ecc5a17f626161d3ab0023a46, ACTIVE-only claim f60889ab4998248bf46ecef959df17036543c0d2, prior index 464bb210eb97243fcc9f4731ce7aec3401f49298; workspace AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, scoped docs/results AGENTS 404. Workspace fallback search found recovery and lead-history files; recovery blob 7a79fe33ca29674af5a3462223e3b2acd8cc269f and research-kb README 5fe9157330e77dd0cecf18aa7a2b2d8e761f read. Dedicated KB/atlas tools not exposed; no absence claim. Prior three-block proof blob 83bb0455a3129eb0a00377456ad850eec95c9578 and unique torsor proof 87d4b9059ca83d675a3d16308908b20c49d86fb7 read. Rather than extend the weak sign-only bound, bind the unique cubic character to an exact polynomial certificate. No frozen changes, target dispatch, randomization or benchmark.

## 1. Bounded norm equation

Let B/F2 be the marked ordinary quadratic resolvent y^2+y=t+b+r/p, p monic irreducible of degree 131, 0!=r of degree <131. Write B' for its constant quadratic twist (b replaced by b+1). The prior squarefree mod-3 polynomial forces both +1 and -1 eigenspaces of geometric 3-torsion to have dimension one; hence J(B')(F2)[3] has order three. The twist, rather than B itself, is required for a constant cyclic cubic cover of B: over F4 the Kummer character is multiplied by -1 under coefficient conjugation of cube roots of unity.

Write z'=p y' on B'. Its affine model is

z'^2+p z'=p^2(t+b+1)+p r = H.

The affine curve is smooth: away from p the z' derivative is nonzero; at p, z'=0 and the t derivative of H is p' r, a unit there. Infinity is the sole remaining point R, rational and ramified, with pole orders ord_R(t)=-2, ord_R(z')=-263. The smooth affine coordinate ring is therefore the full ring of functions regular off R, free on 1,z' over F2[t].

Take a nonzero rational 3-torsion class, and use Riemann-Roch to write it as D-dR with D effective rational and d<=131, minimizing d among such representatives. D contains neither R nor any geometric hyperelliptic pair (including a double ramified point): otherwise the whole Frobenius orbit of these pairs can be subtracted as a pullback divisor, with a compensating multiple of R, contradicting minimality. Equivalently, take the usual reduced divisor. In fact D cannot contain any point above p: it would contain all 131 conjugates, so D would be the entire ramified fiber divisor of degree 131, giving a class killed by 2, not a nonzero class killed by 3. Consequently its pushforward is the finite zero divisor of a monic U in F2[t], degree d, gcd(U,p)=1. The class order gives a rational function f with div(f)=3D-3dR; it may be chosen over F2 (the divisor is rational, and descent for a one-dimensional space of sections is elementary).

Write f=A+V z', with A,V in F2[t]. Distinct parities of the pole orders give

max(2 deg A, 263+2 deg V)=3d.

Here V!=0, since otherwise any nonconstant polynomial in t gives conjugate pairs in its finite divisor (or double ramified points). Thus 88<=d<=131, deg A<=floor(3d/2)<=196, deg V<=floor((3d-263)/2)<=65. For d odd the bound on deg V is attained; for d even the bound on deg A is attained. Norm and pushforward, with monic leading coefficient, give the exact identity

A^2+p A V+[p^2(t+b+1)+p r]V^2=U^3.               (1)

gcd(A,V)=1: a common irreducible factor would make f vanish at both points above that factor or with at least a double ramified contribution, forbidden for D (the only finite ramified place is p and deg V<deg p). By (1), gcd(U,V)=1. Hence gcd(U,pV)=1. In particular p divides A^2+U^3, a nonzero polynomial of degree <=393: if A^2=U^3 identically, then (1) implies A=(p(t+b+1)+r)V, and coprimality forces V=1. Substituting gives A divisible by U's square-root power, while A^2=U^3 means U=W^2,A=W^3. This possibility need NOT be excluded by that equation alone. Instead use the exact fiber restriction below: A^2+U^3 may vanish identically, in which case (1) forces V=1 and A=p(t+b+1)+r of degree 132, so d=88 and U=W^2 with W monic degree 44, A=W^3. This exceptional case must be retained. For nonzero A^2+U^3, at most three distinct degree-131 p can divide it. No universal three-p bound in the identically zero case.

Conversely, for a supplied qualifying marked B, a tuple (U,A,V) with these degree, gcd, exact pole and norm conditions defines a nonzero rational 3-torsion class on B'. At every zero of U the place is unramified and V is a unit, so A+Vz' can vanish on at most one of the two geometric points. Its norm valuation is three times the multiplicity in U, forcing div(f)=3D-3dR with D rational, reduced and nonempty. If D-dR were principal, a function of pole order d<=131<263 would be a polynomial in t, contradicting reducedness. This proves the equivalence with a nonzero twist rational 3-torsion point; it does not prove the required full mod-3 polynomial.

## 2. Actual cubic equation and arithmetic descent

Over F4 choose omega with omega^2+omega=1. On B over F4 put z=p y and z'=z+p omega. Let f=A+V(z+p omega), and let iota be the hyperelliptic involution; f*iota(f)=U^3. Since f is not a cube (otherwise D-dR principal), adjoining w^3=f gives a geometrically connected cyclic cubic cover of B over F4. All valuations of f are multiples of 3, hence the cover is etale. Geometric nontriviality follows also from the nonzero geometric divisor class; that class cannot become principal under constant extension.

The nontrivial constant conjugation sigma of F4/F2 fixes z and sends omega to omega+1, hence sigma(f)=iota(f). Extend sigma to w by w->U/w; this is an involution, and commutes with the deck automorphism w->omega*w because sigma(omega)=omega^-1. Thus the cubic cover descends as a constant Z/3 torsor. The lift of iota fixing F4 and sending w->U/w is a reflection and conjugates the deck generator to its inverse. At R the normalized f has leading coefficient 1 using t^131/z as a uniformizer: t and z have leading coefficient 1, and the leading term is unique by pole parity. The coefficient 1 local cube root gives a point of the torsor over R fixed by constant conjugation, so the torsor is normalized at R. Alternatively the reflection fixes R and reverses the constant deck group, forcing the local character at R to equal its negative, hence zero. Under the inherited mod-3 premise this is the unique normalized unmarked connected cubic cover.

The invariant x=w+U/w is fixed by sigma and by the reflection. In characteristic two,

x^3+U x=f+iota(f)=p V.

Consequently the direct trigonal curve is the normalization of the explicit depressed cubic

                   x^3+U(t)x+p(t)V(t)=0.          (2)

The three deck translates of x are distinct: equality under a nonidentity deck element would put w^2 in F4(B), and together with w^3=f would put w in F4(B), contradiction. Thus x generates the degree-three reflection quotient over F2(t). This recovers the actual cubic character from the twist norm certificate, rather than just its sign. No assumption that a finite-plane model (2) is smooth or maximal at all places is made.

## 3. Necessary low-place support restrictions

At any unramified base place q dividing V, gcd(U,V)=1 and (2) reduces to x(x^2+U). The root x=0 is simple, so Hensel gives a local degree-one factor. Therefore a 3-cycle fiber is impossible even when the plane equation is not normal at that place. At a place q dividing U, gcd(U,pV)=1 and the reduction is x^3+c with c!=0, separable. For odd deg q the cube map on its residue field is bijective, so exactly one root is rational and the other two are conjugate: a transposition fiber is forced. At even degree the possibilities are split completely or a 3-cycle, according as c is a cube or not. These are support restrictions coupling the cubic character to the polynomial certificate.

In particular the inherited two finite rational 3-cycle fibers force U(0)=U(1)=V(0)=V(1)=1: V cannot vanish there by Hensel, p is a unit with value 1, and the only irreducible depressed monic cubic over F2 is x^3+x+1. Thus U,V are both coprime to t(t+1). The degree-two 3-cycle also forces V coprime to t^2+t+1, but U may vanish there (a noncube constant is possible in F4). The two degree-three transposition fibers impose the appropriate factor type whenever V is a unit; no 3-cycle inference is made merely from a multiple root of a nonmaximal model.

This is a bounded polynomial *certificate*, not a small search space: it requires U degree at most 131, A at most 196, V at most 65, plus p and b,r. If A^2+U^3 is nonzero, the finite possible p are its degree-131 factors, and (1) then recovers r for a chosen b by exact polynomial division and degree check. The identically zero case has the separate form above; it is not silently discarded. All candidate C point counts and the mod-3 polynomial still need verification. No theorem of nonexistence follows from the parameter bounds.

## 4. Matched written controls

- Genus-two analogue: p=t^2+t+1, r=1, twist constant b+1=1, U=t^2, V=1, A=1+pt. Direct expansion gives A^2+U^3=p^2; substituting in (1) gives U^3 exactly, and the pole order is 6 with d=2, matching the generic lower bound ceil((2g+1)/3)=2. This yields the normalized cubic x^3+t^2 x+p. At t=0 it is x^3+1, a transposition, and at t=1 it is x^3+x+1, a 3-cycle. The original sign model b=0 is inert at t=0 and split at t=1, in agreement. This toy is not a target and intentionally fails the two-rational-3-cycle target profile.
- Changing the twist constant in this same norm identity adds p^2 V^2, so the fixed tuple fails. This checks the need to bind the correct twist.
- Local controls: x^3+x over F2 has a simple root 0 despite a repeated other root; it cannot certify a 3-cycle by inseparability of the plane equation. x^3+c with c!=0 over F2 is a transposition, whereas over F4 with c a noncube it is irreducible. Hence the odd-degree restriction cannot be applied at degree two.
- If A^2+U^3=0, the derived special W^3 form must be kept. A factor-incidence bound cannot be applied to the zero polynomial. The degree constraints alone do not exclude this case.

Validation: same-coordinator written pole, norm, divisor, Kummer descent, local Hensel and matched genus-two polynomial expansion checks. No new executable scientific computation, randomized trials, actual p/B, independent reviewer, aggregate CI or target dispatch. Local rustc/cargo/gh absent on PATH; connected branch writes used. GPT-6.2; exact build, effort, session and worker cap not exposed; one coordinator, no delegates or effort override available. Run hash not recomputed. General realization, coprime incidence <131, actual geometry/full local module and independent review remain open; no standing change.

## Open threads

Next analyze the special d=88,V=1,U=W^2,A=W^3 branch with the two rational 3-cycles and the exact target low-degree profiles; for the nonzero polynomial branch, use the coupled support and norm-divisibility conditions rather than more sign-only bounds. A specified valid tuple gives an explicit cubic to test, but the full target Weil polynomial and general Jacobian question remain open. No target dispatch or merge requested.
