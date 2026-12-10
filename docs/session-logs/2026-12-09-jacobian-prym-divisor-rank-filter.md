# LFD-ECC2K130-JACOBIAN: degree-four/five torsor constraints and exact divisor-rank certificate

2026-12-09 UTC. Conditional written result on the rational parity-pullback branch; no general realization claim.

## Run report / custody

Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief.py read; scoped docs and session-logs AGENTS returned 404. Main base 8ba95a697edbb2e0c1ebb62367c97bc800695a21; #165/#168/#173 merged; same-lead PR search and live ACTIVE identify released draft #521 at a4306b339e1e5a7121bf917c4bf020713e08fe07. All main ACTIVE item lines present in branch before tracking. Canonical main/branch and last trace filter blob 03442800786a24f181990e395d5d502b7a8fd578, earlier fiber gate 9dc6fe52594dc6570a1826509e39d822c12184ce read. Tracking commit a0f6a06cfa7da903d713300af98b3312a5c5840f precedes new derivation. Workspace #432 draft head 54ff72739eb3b5982ee69adb3def025ead670004, root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57 read, tracking 39e0d42045b5b2e15a478934e3e6529a00351f57; existing workspace merge conflict not resolved here. Research-KB README 5fe9157330e77dd0cecf18aa7a2b2d8e761f read; dedicated retrieval/atlas service not exposed, no novelty assertion. Connector-only isolated branch, no local clone or goal_brief execution. GPT-6.2, exact served build, reasoning effort, session ID and concurrency cap unknown, no effort/delegate controls exposed; peak one coordinator, zero delegates, run hash not recomputed. No scientific computation (Rust not used), random seed inputs, target dispatch, actual H/B, independent reviewer or aggregate CI. Written derivation and same-coordinator hand checks only. No frozen contract changes.

## Proposition (conditional)

Keep the fixed-H,B and rational S3 cyclic-closure assumptions in the previous #521 trace report, with surviving cases I/III. At degree four there is one split B place and two inert B places. Write x,y,z for their cubic fiber counts over F16. Necessarily x-y-z=-1 in I and -2 in III. For any fixed discriminant H the table below exhausts the possible degree-four splitting constraints, including new rank-dependent exclusions even when the mod-3 trace test passes. At degree five there are three split and three inert B places; the difference of their cubic fiber counts is -2 in both cases. Exact rational divisor classes modulo 3 determine the full linear evaluation system, and inclusion-exclusion of ranks gives an exact count of unoriented normalized torsors satisfying these and all earlier trace equations for a specified H,B. This is a certificate format, not evidence that any actual H passes or fails.

## Proof

### 1. Exact extension counts

The target source gives delta_n=s_n^E for 131 not dividing n, with s_0=2,s_1=-1,s_n=-s_(n-1)-2s_(n-2). Therefore s_2=-3,s_3=5,s_4=1,s_5=-11. B is P1 with one rational branch t0, rational split t+ and inert t-. For degree four, B(F16)=17. The three rational base values contribute 5 lifts, the unique degree-two inert place contributes 4 lifts, leaving 8, precisely one degree-four split place. There are (16-4)/4=3 degree-four base places total. In case I the lower-degree contributions to delta_4 are 1 from R above t0 and 4 from the ramified degree-two cubic place u; t+,t- remain irreducible over F16. In III they are 1+2+6=9. Hence 1=5+4(x-y-z) in I, 1=9+4(x-y-z) in III.

For degree five, B(F32)=33, the rational base values contribute 3 lifts, leaving 30, precisely three split degree-five places of the six total. The rational contributions to delta_5 are -1 in both cases: I epsilon=-1 and irreducible cubic fibers contribute zero; III epsilon=1 and t- contributes -2. Thus -11=-1+5(sum x_i-sum y_i), or sum x_i-sum y_i=-2. For fixed H all such places have count 1 if H inert, 2 if ramified, and 3 times the zero indicator if H split, as k=1. No independent choices of indicators are assumed.

### 2. Complete degree-four table for a fixed H

Let S denote H split (variable q=3Z), I denote H inert (constant q=1), and R denote H ramified (constant q=2). The following table uses a,b,c for the fixed counts in non-S positions, and Z for the corresponding indicator e=0. The two negative positions may be exchanged.

| S positions | Case I allowed constants and indicators | Case III allowed constants and indicators |
|---|---|---|
| all three | impossible | impossible |
| both negative only | positive R; Z_y+Z_z=1 | positive I; Z_y+Z_z=1 |
| positive and one negative | other negative I; Z_x=Z_y | other negative R; Z_x=Z_y |
| positive only | both negative R; Z_x=1 | both negative I; Z_x=0 |
| one negative only | positive I, other negative R; Z_y=0 | positive R, other negative I; Z_y=1 |
| none | a-b-c=-1 | a-b-c=-2 |

Derivation: substitute q=3Z,1,2 directly in x-y-z. E.g. two negative S positions give a-3(Z_y+Z_z)=-1 or -2; the only possible a is respectively 2 or 1. Mixed signs give 3(Z_x-Z_y)-b=-1 or -2, forcing equality and b=1 or 2. With exactly one S, the other constants range over 1,2, giving the two singleton rows. With no S all counts are fixed. The all-S row has difference divisible by three and fails either case. In the both-negative row exactly one evaluation must vanish: if their two restrictions to the earlier required-zero subspace are nonzero and proportional, that H is excluded, although its constant part passes the mod-3 constraint. If both restrictions vanish it is also excluded. If one vanishes and one does not, the latter must be nonzero at c; if independent, the allowed unoriented classes on an s-dimensional subspace number 2*3^(s-2) before other constraints. Mixed-sign equality accepts both zero or both nonzero; proportional forms satisfy this automatically, not an independence certificate.

For degree five, put C=sum of signed non-S counts and let S+,S- be the split-H positions of the respective B signs. Then sum_{S+} Z_t - sum_{S-} Z_t=(-2-C)/3. A nonintegral right hand side or one outside [-|S-|,|S+|] rejects the fixed H immediately. A boundary equality forces every indicator on both signs. This records the precise constraint without enumerating fictitious curves.

### 3. Rational divisor-class certificate and rank-exact solution count

Let R0 be the rational branch above t0 and G=J(H)(F2)/3J(H)(F2), an F3 vector space of dimension r. The previous anti-invariant lift is normalized by splitting R0. Unramified class field theory with a rational splitting place identifies this space of normalized constant cubic characters with Hom(G,F3). The arithmetic Frobenius at P is evaluation on g_P=[P-deg(P)R0] mod 3 (the opposite reciprocity convention changes all signs but no zero tests). Reference: Niederreiter and Xing, Rational Points on Curves over Finite Fields (2001), chapter Function Fields with Many Rational Places, DOI 10.1017/CBO9781107325951.005, publisher abstract states the normalized degree-zero Artin-symbol identification. This also follows via the pullback of the Lang isogeny F-1 along the Abel map based at R0, with the Abel map inducing the geometric abelian etale quotient. Since P+i(P) is linearly equivalent to 2 deg(P) R0 for a split base place, g_i(P)=-g_P. At inert or ramified H points fixed by i, the same relation gives g_P=0 modulo 3 (for a ramified degree-d place use twice that divisor, equivalent to 2d R0). Thus this computes exactly the prior evaluation maps, not just a surrogate based on independent random variables.

Take a finite set T of split-H base places relevant to the equations and include t+, earlier forced constraints and all degrees <= chosen cutoff. For a proposed zero set Z subset T, define R_Z=rank(span of g_t:t in Z). The exact number of oriented characters with precisely those zeros on T is

    N(Z) = sum_{D subset T\Z} (-1)^|D| * 3^(r-R_(Z union D)).

Indeed requiring zero on Z gives its annihilator of size 3^(r-R_Z); inclusion-exclusion removes the unwanted zero hyperplanes indexed by T\Z. This uses actual rational divisor classes, including repeated/proportional/zero columns. Sum N(Z)/2 over all patterns passing the signed trace equations and e_+ !=0, since nonzero characters occur in free sign pairs and the zero character is already excluded. For all n=1..130 this is an exact spectral count of normalized torsors for fixed H,B with inherited genus/different profiles: the reciprocal degree-260 target polynomial is determined by its first 130 power sums and functional equation. This improves the earlier sufficient cutoff 260; it is not a new polarized graph membership test. The formula is exponential in |T| and is a mathematical counting certificate only, not a claimed efficient implementation or enumeration of all H.

A smaller rejection certificate needs only an explicit relation g_p in the span of forced-zero columns (then e_p cannot be nonzero) or g_y=+/-g_z modulo that span in a both-negative S row (then their zero statuses cannot differ). A rational divisor-class relation modulo 3 can be certified by exhibiting an F2-rational degree-zero divisor D and a function f with the signed divisor sum equal to 3D+div(f). Nonexistence of such a relation is not inferred from failure to find it. This makes the next proof obligation concrete without requiring a full class group enumeration.

## Written controls / limitations

- Check n=4 I (0,1,0) and III (0,2,0) give the target; (0,0,0) fails both. I with positive R and negative S,S needs precisely one zero; (Z_y,Z_z)=(1,0) passes, (0,0),(1,1) fail. III positive I has the same predicate. In the independent two-form control each pattern has 2*3^(s-2) oriented characters, two patterns together give 2*3^(s-2) unoriented. The proportional control has none; both-zero restrictions also none. No actual rank measured.
- n=5 (sum x,sum y)=(2,4) passes, (3,4) fails; these are formal counts only. When all six places H split, C=0 and -2/3 rejects. Both n=4 and n=5 lower-degree contributions checked using the recurrence and extension parity, not raw closed-place counts.
- Inclusion-exclusion control r=2, two independent nonzero columns: exactly 4 oriented characters nonzero on both, i.e. 9-3-3+1=4; two proportional columns give 9-3-3+3=6; a zero column forced nonzero gives 9-9=0 for the single-column test. For the pattern with one zero and one nonzero the independent case gives 3-1=2, proportional gives 3-3=0. Divisor class of R0 is zero by normalization. No independence assumption, no actual H or torsor constructed.
- All proofs conditional on inherited parity/cyclic closure and genus profiles, no independent scientific reviewer, no Rust, no measurements, no aggregate CI. This excludes certain fixed discriminant local types and rank configurations only, not either entire case or any particular global polarized graph. No frozen experiment or standing change.

## Open threads

Obtain a concrete discriminant H or a uniform rational divisor relation modulo 3 in the degree-four both-negative split row; verify against the forced n<=3 zero space. Alternatively seek higher-degree constraints whose rank obstruction is uniform across H. The exact count is a reference certificate, not an efficient experiment plan; independent review of inherited premises, cases I/III, general realization, actual global cycle and authorized containment/replay remain open. Keep draft; no merge requested.
