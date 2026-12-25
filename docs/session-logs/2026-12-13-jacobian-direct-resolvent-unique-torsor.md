# Direct trigonal sign resolvent: unique cubic torsor and exact low-degree sieve

Lead LFD-ECC2K130-JACOBIAN, 2026-12-13 UTC. Conditional mathematical certificate for the exceptional ordinary quadratic resolvent, not a general Jacobian exclusion or an actual curve construction.

## Custody and scope

Dedicated open draft #523, branch research/jacobian-signature-receipt-20261210, predecessor 43a65d9adb64ed4ff10ce7ac595f6fbbb5995f1d, ACTIVE-only tracking commit 64918b092b65837b6d932b4b6deb1f57af2c1d93. Main base c480975d7b83d30c0636dcdfb4b0f159aafed122; canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, branch canonical blob 825ed304e029859824a0ee6ab973ae5f4e64b167. Inherited common-factor proof blob 4b84678f77bcb1d0479bc99f1cc3f36e062534d3, primitive-ratio blob df2219c0fd5f1ead15958c5d69993fcf52a93020, normalization-defect blob 4e45e6fbd0aef096e899a1760e9e012775f61151. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs and docs/session-logs scoped AGENTS requests returned 404. #165/#168/#173 are merged; live open lead search identifies #523, whose last bounded writer was released. Workspace #432 predecessor af5dfdc7d49d809b2dd213f11a67497de51776c4, tracking 8020886fa44a3ff27721f7d0524fa8650f341fd6; index db768e19c3a5f4304f2900afba3036013d9bfa84. Workspace root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57. Knowledge and research-kb READMEs fetched, dedicated KB/atlas tools not exposed, exact default-branch fallback search across knowledge, research-kb and crypto-autoresearcher returned no results (not an absence proof). No frozen change or target dispatch.

## 1. Unique normalized cyclic cubic cover of the direct sign resolvent

Inherit the previous direct cubic-resolvent obstruction: any hypothetical trigonal target C/F2 has a descended separable non-Galois cubic pencil, geometric monodromy S3, only wild (2,1) branches, quadratic sign resolvent B of genus 131, one rational branch value, and

L_B(T) = (1-T)(1-2T)L_C(T) mod 3.

If a noncoprime even-section orbit exists, the other branch values form a single degree-131 place, and all geometric local differents equal 2. Only this last exceptional branch profile is needed in sections 2–4. The following 3-rank result applies to the broader direct trigonal case, not the older twisted-Prym torsor with different hypotheses.

Over an algebraic closure of F3, the roots alpha,beta of X^2+X+2 have order 8: alpha^2=1-alpha, alpha^4=-1, beta=alpha^3. They are distinct, and alpha/beta has order 4. The pinned target P_A gives the 260 eigenvalues alpha*zeta^j,beta*zeta^j, j=1,...,130, where zeta has order 131. All are distinct (the two cosets cannot meet because their ratio would have order dividing both 4 and 131), all have order 1048, and neither equals +1 or -1. Hence the Frobenius polynomial on J(B)[3] is squarefree, with exactly one eigenvalue +1 and one -1 and the other 260 of exact order 1048. The same conclusion follows for reciprocal eigenvalues if the cohomological convention is inverted.

Thus the rational 3-torsion rank over F_(2^m) is exactly 1 for odd m, 2 for even m with 1048 not dividing m, and 262 for 1048 dividing m. In particular it is 1 over F2 and F_(2^131); J(B)(F2)'s 3-primary group is cyclic (order not determined by mod 3). The rank statements use squarefreeness, not a general assumption that mod-l Frobenius is semisimple.

Let R0 be the unique rational ramification point over the rational branch value. For constant Z/3 torsors, Hochschild-Serre over a finite field gives the exact sequence with arithmetic kernel H^1(F2,F3)=F3 and quotient H^1(B_bar,F3)^Frob of dimension one. Evaluation at R0 splits the arithmetic kernel. The two nonzero normalized classes (evaluation zero at R0) differ by inversion and define the same unmarked geometrically connected etale cubic cover N->B; no additional unramified cubic torsor choice remains. The hyperelliptic involution iota induces -1 on Pic^0(B), hence also on geometric H^1. Because it fixes R0, normalization implies iota*chi=-chi on the arithmetic class as well. It therefore lifts to an automorphism of N conjugating deck translations to their inverses. Its square is a deck translation invariant under inversion, hence identity. All three involution lifts are conjugate under the deck group, so their quotients give one unmarked cubic curve C over F2 above the fixed P1. Conversely, the direct trigonal S3 closure is unramified over B and its torsor has exactly this normalization (at R0 its character is killed by 2); it must be that cover. No extra constant-field cover qualifies, since its geometric class is zero.

For the exceptional branch profile, any B satisfying the mod-3 polynomial therefore has exactly one candidate cubic quotient. RH gives g(N)=3*(131-1)+1=391. Each of the 132 geometric branch values has one fixed point for a chosen reflection, with different 2 (inertia order 2, unramified cubic extension over B). The reflection quotient has 780=2*(2g(C)-2)+264, so genus 130. This is a construction of a conditional candidate for a specified B, not a construction of a B satisfying the target polynomial or a proof the candidate's exact Weil polynomial is P_A.

The unique normalized cubic character on J(B)(F2)/3 is nonzero, up to sign. For a split unramified base place v of degree d, its two B places have opposite values on [P-dR0]; if zero, the cubic fiber has type 111; if nonzero, type 3. An inert base place has one B place, fixed by iota, so its normalized character is zero and the cubic fiber has type 21. A ramified place also has character zero and gives type (2,1). These are exact local conditions, not an independence heuristic.

## 2. Exact low-degree point-profile constraints

For the exceptional branch profile, all finite places of degrees 1 through 6 are unramified after putting the rational branch at infinity. Write (x_d,y_d,z_d) for the numbers of split-completely, transposition and irreducible cubic fibers over degree-d unramified base places. For d=1 exclude infinity. Their sum is the number of such base places. Over F_(2^m), an unramified place of degree d|m contributes d*(number of fixed letters of the corresponding permutation raised to m/d). The rational branch contributes 2 to every N_C(m).

Using the pinned recurrence s_0=2,s_1=-1,s_m=-s_(m-1)-2s_(m-2) and N_C(m)=2^m+1+s_m for 131 not dividing m, the first six C point counts are 2,2,14,18,22,74. For d=1 the two finite rational fibers must both be irreducible (no new rational points). For d=2 the unique degree-two place is also irreducible. For d=3 subtract the rational contribution 8, leaving 6; both degree-three places must be transpositions, since 3x+y=2 with x+y+z=2. For d=4 subtract rational contribution 2 and degree-two contribution zero, leaving 16; 3x+y=4 among three places gives uniquely (1,1,1). For d=5 subtract rational contribution 2, leaving 20; 3x+y=4 among six places gives (0,4,2) or (1,1,4). For d=6 subtract rational contribution 8, degree-two contribution 6, degree-three contribution 18, leaving 42; 3x+y=7 among nine places gives (0,7,2),(1,4,4),(2,1,6).

| d | base unramified places | allowed (x,y,z) | B split base places x+z |
|---|---:|---|---|
| 1 | 2 | (0,0,2) | 2 |
| 2 | 1 | (0,0,1) | 1 |
| 3 | 2 | (0,2,0) | 0 |
| 4 | 3 | (1,1,1) | 2 |
| 5 | 6 | (0,4,2),(1,1,4) | 2,5 |
| 6 | 9 | (0,7,2),(1,4,4),(2,1,6) | 2,5,8 |

In particular N_B(1..6) must be 5,9,5,25, {25,55}, {45,81,117}, respectively. The sign-resolvent mod-3 polynomial alone would allow N_B(3)=11 or 17: both have the same residue as 5 and respect the degree-two point cap. These two profiles are rejected by the exact cubic point count. A B with both degree-three base places inert but incorrect higher counts is not automatically accepted.

## 3. Exact marked Artin–Schreier sieve cardinality

Put the rational branch at infinity by a base coordinate over F2. Fix a monic irreducible p(t) of degree 131, representing the other branch place. Every ordinary B with this profile has a reduced Artin-Schreier model

y^2+y=t+b+r(t)/p(t), b in F2, deg r<131, r nonzero.

Indeed local AS reduction removes even pole orders by adding h^2+h, leaving simple poles at the two required places (different 2); on P1 the rational partial fractions implement this over F2, and the leading polynomial coefficient is 1. Conversely every displayed nonzero r has a simple pole at p and infinity and gives the required geometrically connected genus-131 ordinary curve. For a fixed base coordinate and p the representation is unique: the difference of two displayed right sides has at most simple poles, whereas a nonconstant h^2+h has an even pole order at every pole; constant h in F2 gives zero. This counts marked quadratic covers over the fixed base, not unmarked curves modulo PGL2.

At a finite closed place q of degree d <=6 the split condition is

Tr_(F_(2^d)/F2)(t+b+r/p mod q)=0,

and inert is value 1. The 23 trace bits over all such places are independent affine conditions in the 132 binary coefficients of (b,r): the distinct q have total degree
2+2+6+12+30+54=106 <131. CRT makes the evaluation map r->(r mod q) surjective, multiplication by p^(-1) at each q is invertible, and finite-field trace at each q is surjective. This proof does not require independence of the cubic character. For each fixed sign vector precisely 2^(132-23)=2^109 coefficient pairs satisfy it. The required two finite rational splits already exclude r=0, since t+b would take opposite values at 0 and 1.

Degrees 1,2,3 each fix their entire sign vector. Degree 4 admits binom(3,2)=3 vectors. Degree 5 admits binom(6,2)+binom(6,5)=21. Degree 6 admits binom(9,2)+binom(9,5)+binom(9,8)=171. Therefore the number of marked AS equations passing these necessary sign tests for each fixed p is exactly

3*21*171*2^109 = 10773*2^109.

This is a deterministic count before the mod-3 polynomial, unique cubic character checks and all remaining exact trace checks. It is not a count of realizations and does not imply a class-wide obstruction. There is no claim that any of these equations has the required 3-rank or Weil polynomial. The sign sieve alone is still exponentially large. A specified B with correct branch profile and exact mod-3 polynomial determines at most one cubic candidate by section 1; the character tests at split places (e.g. exactly one of the two split degree-four base values must have zero character) then strengthen the sign-only sieve. Exact C point counts through degree 130 suffice to recover its degree-260 Weil polynomial by Newton identities and the functional equation.

## 4. Controls, standing and next step

Written controls: alpha^4=-1 and alpha/beta order 4 ensure no root collisions; m=131 retains rank one, m=2 gives rank two, m=1048 gives full rank, so a rank-one assertion over every extension would be false. An arithmetic twist nonzero at R0 is not the required normalized cover. A constant arithmetic torsor has no geometric cubic extension. The sign choices N_B(3)=11 or 17 obey the mod-3 test but fail the exact C trace; N_B(3)=5 passes this test only. The d=6 profile (2,1,6) gives 3x+y=7, whereas (2,2,5) has the same total places but fails. The trace-vector CRT count uses 106 distinct evaluation degrees, not 23 polynomial coefficients; for a larger degree cutoff where total degree exceeds 131 it cannot be extrapolated without a rank calculation. Same-degree marked covers with zero/nonzero normalized character on a split base place have different cubic fibers; sign alone does not distinguish them.

Validation: same-coordinator written finite-field root-order, Hochschild-Serre/normalization, RH, point count, CRT and matched arithmetic controls. No new executable scientific computation, randomized experiment, actual target geometry, independent reviewer, aggregate CI or target dispatch. GPT-6.2; exact version/build, reasoning effort, provider session ID and worker cap not exposed; no delegation or effort override interface, peak one coordinator. Run hash not recomputed. No change to frozen evidence/containment/replay or standing. Existing conditional trigonal h0<=32 and trace-free corank<=31 remain unchanged; no general realization exclusion.

Next: for the exceptional branch profile, bind the required mod-3 polynomial and the unique normalized cubic character to a specified B, or derive a uniform contradiction from the AS trace constraints beyond the CRT range. In parallel scope (not another writer), the coprime incidence bound below 131 remains unsolved. General Jacobian realization and independent review remain open; keep draft, no merge requested.
