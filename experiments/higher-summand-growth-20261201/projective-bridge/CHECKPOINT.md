# LFD-HIGHER-SUMMAND-GROWTH: projective resultant and elementary prime-family bridge

Date: 2026-12-01. Scope: this lead only. Disposition: active. Written proof candidate; no new Lean receipt, independent reviewer or admitted experiment. This iteration advances the geometry and target-counting gaps from the preceding source-normalization checkpoint, not the sharp-slope conjecture.

## Source and ownership

Live main latest commit from GitHub commit listing: `f1e92db5cac58765cf688dbe9ebbd38111a3e4a7`. The N8 proof file was also fetched at that exact commit and on predecessor `formal/higher-summand-growth-20261121`; both blob IDs match live default. PR #45 is closed/merged with source-side obligations open in its body; #49 and #50 are merged and provide the stronger zero-cost slice; #58 merged the owner-approved abstract clause. The unchecked higher-summand line remains in `docs/ACTIVE.md`. A search for growth PRs found no later matching proof completion. Prior checkpoint SHA256 11faefec206c571aee777aa604b6668424963f4d004318944f4ff81da8e6edc9 (recheck in run-log).

Read root AGENTS.md and CLAUDE.md, workspace AGENTS.md, live N8 proof, paper cor:growthm and its stated status, actual GrowthSlice, GrowthReduction and SummandGrowthTransfer, formal toolchain and Mathlib pin, and the fixed-formal-degree evaluator. Scoped docs/AGENTS.md, formal/AGENTS.md and formal/ICFallDegrees/AGENTS.md returned 404. Session logs 2026-11-21 and 2026-11-23 retrieved; 2026-11-30 path returned 404. Workspace docs/results/index.json retrieved, no matching higher-summand record in text scan; exact lead search across workspace and knowledge returned no hits. Direct knowledge leads/ecdlp/README.md returned 404; research-kb/lead-atlas/Conductor tools not exposed. This is not an exhaustive evidence sweep. Git remote access failed DNS; no local workspace checkout, Lean, Lake, Rust or Cargo available. Shared lease and tracking-first draft PR cannot be established here. No remote writes or changes to the authoritative workspace index; this directory is isolated read-only-source preparation, not a repository worktree. The prior published paper's evidence labels are unchanged.

## 1. Universal fixed-degree resultant: projective root criterion

Work over a field of characteristic not 2 or 3 with nonsingular short Weierstrass curve E: y²=f(x)=x³+ax+b. For the following algebraic argument pass to an algebraic closure L. Define S_2=x_1-x_2 and S_3 by the exact formula in the repository. For n>=4 define S_n(U,u,v) as the fixed-size resultant of P(z)=S_{n-1}(U,z) and Q(z)=S_3(u,v,z), where U has n-2 entries, the prescribed degrees are d=2^(n-3) and 2. This is precisely the recurrence and coefficient ordering in the live check_identities.py. Do not trim leading zeros after specialization.

Lemma R: for coefficient lists with prescribed positive degrees r,s, homogenize F and G to those degrees even if their ordinary degrees drop. The fixed Sylvester determinant vanishes iff F,G share a point of P¹(L). Proof: the determinant represents the linear map

    L[X,Y]_{s-1} ⊕ L[X,Y]_{r-1} -> L[X,Y]_{r+s-1}, (A,B) -> AF+BG.

If a common projective root exists, evaluation at that point annihilates the image but not the entire codomain (some coordinate monomial is nonzero there). If no common root exists, both forms are nonzero (a nonzero homogeneous form of positive degree has a root over L), and their gcd is 1 by factorization into linear factors. AF=-BG then implies G|A, and deg A<s forces A=0; B=0 follows. Equal finite dimensions imply nonsingularity. This also handles zero forms and both-leading-zero cases. In particular a common root at infinity [1:0] means exactly both prescribed leading coefficients vanish.

Lemma L: for n>=3 the coefficient of v^(2^(n-2)) in S_n(W,v) is S_{n-1}(W)^2. Base n=3 is the explicit coefficient (x_1-x_2)^2. For n>=4 the determinant uses d rows from Q, each of degree <=2 in v, and two rows from P independent of v. The top v-coefficient is Res_{d,2}(P,(z-u)^2)=P(u)^2. The latter identity holds for full-degree P by the monic-root product formula for the resultant; as a polynomial identity in universal coefficients it also holds when P loses degree. To avoid a density argument over finite fields, prove it over the rational-function field of independent coefficient indeterminates over Z (or use monic remainder and elementary column operations); then specialize the integral determinant identity. Similarly each free coordinate degree of S_n is <=2^(n-2): prefix variables occur only in the two P rows; last variables only in d Q rows. This is a uniform multidegree bound, not a total-degree or LFD bound.

## 2. Exact zero property by induction, including cancellation at infinity

Claim Z (written): for every n>=2 and every finite x-tuple in L^n, the fixed-degree recursively defined S_n vanishes iff there are affine points with those x-coordinates whose sum is O. This matches the published Semaev zero property as cited by the paper (https://eprint.iacr.org/2004/031); here is an internal proof candidate that binds the actual recurrence and covers degenerate leading coefficients. No permutation-symmetry premise is needed.

Base n=2: x_1=x_2 iff the points can be chosen as inverses, including order two. Base n=3: set x,y for the first two abscissae and choose ordinates Y_x,Y_y in L. If x!=y, put d=(x-y)^2 and M=(x+y)(xy+a)+2b. The two affine addition abscissae are (M±2Y_xY_y)/d. The exact identity

    M²-4 f(x)f(y)=d*((xy-a)²-4b(x+y))

shows that S_3(x,y,z)=d times the product of the two monic linear polynomials with those roots. These are exactly the possible x-coordinates of a finite sum of the two points, up to changing signs. A third affine point with that abscissa may be chosen as its negative. If x=y and f(x) !=0, the only possible finite sum is ±[2]P, and S_3(x,x,z)= -4 f(x) z + (x²-a)²-8bx. Its unique root equals x([2]P) by the tangent formula; opposite signs sum to O and cannot give a finite third point. If f(x)=0, the unique point is of order two, so no triple can sum to O with this repeated pair. The specialized polynomial is the nonzero constant (3x²+a)^2, because nonsingularity precludes a repeated cubic root. This proves the base in all cases.

Induction n>=4: split the inputs into a prefix U (n-2) and last pair u,v. Suppose a zero-sum witness exists. If the sum of the prefix is finite W, the pair sums to -W. Its abscissa w supplies a finite common root of S_{n-1}(U,z), S_3(u,v,z) by the inductive property. If the prefix sums to O, so does the pair, hence S_{n-2}(U)=0 and u=v. By Lemma L and the quadratic leading coefficient these imply a common projective root at infinity. Either branch gives zero determinant by Lemma R.

Conversely, if the determinant is zero, Lemma R yields a common root. At a finite root w, induction supplies prefix and pair witnesses with respective sums -W_1 and -W_2, where W_i have the same finite abscissa w. They differ at most by sign, so negate all points in the pair if needed to make the two sums cancel. At infinity Lemma L gives S_{n-2}(U)^2=0 and the last leading coefficient gives (u-v)^2=0. Thus the prefix admits a zero-sum witness and the pair can be chosen as inverses. Combining gives a full witness. This proves Claim Z without excluding intermediate infinity, silently lowering resultant degrees, requiring rational ordinates, or assuming symmetry.

## 3. Exact connection to the source-slice membership

For k>=m the universal multidegree bound of Lemma L makes each free exponent strictly less than N=2^k. Use the previous iteration's written normal-form identity (Claim A) and no-wrap expansion identity (Claim B). Let q_3,...,q_m in F_p be N-th roots and choose points Q_i above them. Let R'=R-sum Q_i be nonzero and have x(R')!=0. In the function field of E over the algebraic closure, the generic point P and R'-P are finite (translation is nonconstant) and

    P + (R'-P) + Q_3 + ... + Q_m - R = O.

Apply the forward direction of Claim Z over an algebraic closure of that function field; the resulting equality descends since the embedding of the function field is injective. Hence the ordinary raw slice s belongs to the kernel prime ideal of evaluation at x(P), x(R'-P). This establishes the mathematical geometry premise of `GrowthSlice.slice_not_one` and `slice_lfd_gt` when combined with the earlier source-normalization bridge, degree-nonincreasing substitution and the existing FEI hypothesis. It is not a Lean proof of the instantiated endpoint, and does not discharge FEI for all non-two-torsion targets.

## 4. Hasse-free, Dirichlet-free target existence for a selected curve

Choose E0:y²=x³-1 and p>3 with p≡2 mod3 and N|p-1. This is nonsingular and T=(1,0) is an F_p-rational point of order two with x(T) in H=mu_N. The cube map F_p->F_p is bijective (gcd(3,p-1)=1, plus zero). Each y in F_p therefore gives exactly one affine x with x³=y²+1. Exactly p affine points plus O: #E0(F_p)=p+1. This is a direct bijection, not an invocation of Hasse.

The full algebraic-closure factor base B consists of affine points with x in H. Since gcd(3,N)=1, only x=1 in H is a root of x³-1. All other x have exactly two ordinates over the algebraic closure (char !=2). Consequently |B|=2N-1, not merely <=2N. B is invariant under negation. By commutativity its m-fold sum set Sigma is the image of the size-m multisets on B. Thus

    |Sigma| <= binom(2N+m-2,m) =: M.

The weaker bound (2N-1)^m also works with the existing Lean finite-tuple counting theorem; no multiset-cardinality lemma is required for the first formalization. Let Z be the set of rational O or rational points of abscissa 0, together with its translate by T. |Z|<=6. For even m the fixed extra summands all T sum to O; for odd m they sum to T. For R outside Z, both R and R-T are finite with nonzero abscissa. R is therefore a valid source target and the appropriate R' is a valid slice target. In particular R!=T. If p+1>M+6, there exists a rational target R outside Sigma union Z. Claim Z implies S_{m+1}(h_1,...,h_m,x(R)) never vanishes on H^m: the last point in a zero witness is R or -R, and negation preserves Sigma. The earlier explicit Fermat/chain-normal-form certificate gives unit status of the actual normalized source system. This count uses all algebraic-closure points, not just F_p-points.

Unbounded primes with these congruences: given any integer bound L>=3 and k>=2, take A to be the product of primes <=L other than 3. It is even and not divisible by 3. Set B0=A^(2^(k-1))+1. B0 is odd and B0≡2 mod3, so some prime divisor p of B0 satisfies p≡2 mod3. No prime <=L other than 3 can divide B0, and 3 does not divide B0; hence p>L. Modulo p, A^(N/2)=-1 and A^N=1, so A has exact order N, implying N|p-1. This proves arbitrarily large suitable primes using only elementary modular arithmetic and factorization; it is existential, not an efficient prime sampler.

Thus for each m>=2 and k>=max(m,38) choose L large enough that p>2N and p+1>M+6. Under the same written FEI input of cor:growthm (and previous normalization/ideal bridge), the selected curve and targets give the written window floor((k-10)/14)+1 <= LFD <= mk+1. This narrows the prime-field existence formalization to elementary finite-field and elliptic-group facts for one curve, rather than claiming the general every-curve statement has been formalized. It leaves FEI, actual definitions and Lean proof checking open. The 1/4 slope is not implied. The bound is not an assertion of attack practicality or of a frozen computational instance's LFD.

## 5. Hand controls for the projective distinction

All calculations below use E0 over F17 and prescribed degrees. S3(1,1,z)=9 (a nonzero constant), S3(0,0,z)=4z, S3(0,1,z)=(z+2)^2. These follow directly from the explicit formula.

- Infinity positive: S4(0,0,1,1)=0. Both prescribed leading coefficients are zero, and S3(1,1,z)=9 has no finite zero. The witness is (0,4),(0,-4),T,T. A finite-common-root-only rule is false.
- Infinity negative: S4(0,2,1,1)=81*(0-2)^4=4 modulo 17. Only the pair's leading coefficient vanishes. A rule accepting any degree drop is false.
- Finite positive: S4(0,1,1,0)=0; the two quadratics both have root z=15 and nonzero leading coefficients. Witness P,T,T,-P.
- Repeated torsion base negative: S3(1,1,z)=9 !=0 for all finite z. Two copies of T sum to O; a third finite point cannot cancel O.
- Count control: p=17=2 mod3, N=4. H={1,4,13,16}. Exactly 7 geometric factor-base points (one above 1 and two above each remaining abscissa); m=5 has at most binom(11,5)=462 distinct sums by this bound. This is not an LFD-growth parameter and the bound need not be tight.
- Elementary prime-family control: k=3, L=5, A=10, B0=10001=73*137. 137=2 mod3, 137=1 mod8, 10^4≡-1 mod137. This confirms the prime selection rule on a small case, not a new large-depth measurement.

## 6. Next exact iteration and gates

The new claims are written derivations, self-reviewed against the live recurrence and theorem signatures. The six controls above are hand calculations; no numerical run or independent review took place. Prioritize formalizing Lemma R and Lemma L with homogeneous forms and the fixed padded Sylvester matrix, and Claim Z base/induction (explicit infinity case). Next prove the selected E0 point-count bijection and use the existing `exists_target_outside_sums` with its weaker ordered-tuple bound before attempting the optional multiset tightening. Connect to the actual source and `GrowthSlice.slice_lfd_gt`, with FEI visibly explicit until separately discharged. Build using Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`; require exact statements, only propext, Classical.choice, Quot.sound, and independent review before promotion. First acquire shared lease, route via workspace, and open/reuse a focused tracking draft PR. No paid compute, no new scientific computation, no publication changes. The source-normalization Lean candidate from the predecessor remains uncompiled. Do not count this written proof as a new kernel-certified result or as completion of the full theorem.
