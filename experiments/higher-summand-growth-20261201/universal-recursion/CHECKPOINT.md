# Canonical fixed-degree polynomial recursion and grouping bridge

Lead LFD-HIGHER-SUMMAND-GROWTH only, 2026-12-01 (Pacific). Bounded written proof and source-fidelity audit, successor to merged #195. No kernel or independent verification this iteration. Do not promote slope 1/14 beyond its written conditional standing, or slope 1/4 beyond conjecture.

## 1. Actual source mismatch to resolve

The prior right-pair recursion in experiments/higher-summand-identities/check_identities.py (blob 043b6680f63b8372b7dcc7121513845898bf7d6f) uses Res(S_(n-1)(prefix,Z),S3(u,v,Z)). The native generator experiments/msum-growth/rust/src/main.rs (34ae4a181e053da7acc5c3c39ead507ae4fa1eb1), functions s_val, resultant and interpolate, instead peels the FIRST pair: Res(S3(x1,x2,Z),S_(n-1)(x3,...,xn,Z)). A mere even-degree resultant swap does not establish that these different argument partitions agree. Both use fixed formal degrees; the native inverse DFT generator therefore needs equality of the two recursive polynomial families (or a proof directly for its grouping). Existing historical finite tests of symmetry are not a universal polynomial proof. This checkpoint reduces the new binding obligation to a single four-variable polynomial identity, without elliptic-curve geometry.

## 2. Universal definition without interpolation or specialize-first degrees

For a commutative ring R, a,b in R, define P_j(u_1,...,u_(j+2)) in R[T], representing S_(j+3) with T its last argument. P_0 is the explicit S3 quadratic, with coefficients in ascending order:

    C=(u*v-a)^2-4*b*(u+v)
    B=-2*((u+v)*(u*v+a)+2*b)
    A=(u-v)^2.

For the successor let d=2^(j+1) be the prescribed degree of P_j. Form a polynomial in Z over R[T] by mapping P_j(u_1,...,u_(j+2)) along the constant inclusion C:R→R[T]. Form S3(u_(j+3),T,Z) over R[T] with the same three coefficient expressions. Define P_(j+1) to be the determinant of the (d+2)-square matrix with two shifted rows of the descending padded coefficients of the first polynomial and d shifted rows of the descending three coefficients of the second. Rows and columns are numbered 0,...,d+1:

    M[r,c] = F[d-(c-r)] if r<2 and r≤c≤r+d;
    M[r,c] = G[2-(c-(r-2))] if r≥2 and r-2≤c≤r;
    M[r,c] = 0 otherwise.

Here F,G denote coefficient functions in Z and the bounds guard natural subtraction. This is literally the row order of both reference resultant evaluators, not a different sign convention. Define S_(j+3)(u_1,...,u_(j+3)) = eval at u_(j+3) of P_j. The raw fixed-target polynomial in MvPolynomial (Fin m) K is obtained by choosing R=MvPolynomial (Fin m) K, prefix X_1,...,X_m, a,b,t lifted as constants, and evaluating the resulting P_(m-2) at C(t). In particular the indexing j=m-2 is essential, not m-1.

For every ring hom f:R→S, mapping P_j's coefficients by f equals P_j over S on mapped coefficients and prefix. Proof by induction: base coefficients are ring expressions; in successor use Polynomial.coeff_map, naturality of constant inclusion, and RingHom.map_det on the prescribed matrix. The row/column conditions are purely natural-number conditions and independent of the ring. Polynomial.eval₂ then gives naturality of S_n, including partial specialization, pinning, base-field evaluation and changing characteristic. This is a polynomial identity, not equality inferred from evaluating on finitely many field points. No need for field division in this construction.

Degree: the two first rows are constant in the new T and each of the other d rows has entries of degree at most 2 in T, so each determinant term has degree ≤2d, even if it is zero. For a prefix variable among u_1,...,u_(j+2), each coefficient in the first two rows has degree ≤d by induction, and the other rows do not depend on it. For the new prefix coordinate u_(j+3) the first two rows are independent and the remaining d rows have coordinate degree ≤2. This proves the coordinate support bound 2^(n-2) for every coordinate (including the last) without symmetry or exact leading-degree assumptions. When expressing one coordinate as the univariate variable, use MvPolynomial.finSuccEquiv after moving that coordinate to index 0; its natDegree_finSuccEquiv and degreeOf_coeff_finSuccEquiv connect the support and coefficient bounds. Thus k≥m ensures 2^(m-1)<2^k for the raw S_(m+1) in each coordinate. No exponent wrap occurs on the surviving coordinates of the earlier normalized slice. This does not by itself prove the actual slice identity in Lean.

## 3. Elimination interchange, with padding retained

Write R_(d,e)(F,G) for the above descending-row determinant generalized to prescribed degrees d,e. Let P(z) have degree ≤d, L(w) degree ≤2, and Q(z,w) degree ≤2 in each variable. The following written polynomial identity holds with exactly the displayed prescribed degrees:

    R_(2d,2)^w( R_(d,2)^z(P,Q), L )
      = R_(d,4)^z( P, R_(2,2)^w(Q,L) ).

To prove it, first use independent universal coefficient indeterminates for P,L,Q over the integers. Over the fraction field and its algebraic closure, let A,B be the nonzero leading coefficients of P,L respectively, with roots alpha_i (i=1,...,d), beta_j (j=1,2), counted with multiplicity. Both sides are

    A^4 B^(2d) ∏_(i=1)^d ∏_(j=1)^2 Q(alpha_i,beta_j).

For the left, use the root formula with the second polynomial L of exact degree 2 and the padded degree 2d of the first polynomial; the sign is positive. Each inner resultant contributes A². For the right, first use the root formula with P of exact degree d and padded second degree 4, then the inner formula with exact degree 2 of L and padded first degree 2. This contributes B² per i. These formulas remain true if the other polynomial has lower actual degree: the padded resultant's root formula has the *prescribed* exponent of the full-degree polynomial's leading coefficient. One proof is the coefficient-basis quotient block factorization of the earlier quadratic-norm checkpoint, generalized to degree e, or the ordinary product formula over generic coefficients followed by coefficient specialization. Both determinants have integer-polynomial entries in the universal coefficients, so equality in the fraction field is equality of integer polynomials, then specializes under every ring hom. No generic nonzero hypotheses on the final specialized P,L,Q are required. The formal degree bounds for the intermediate resultants are 2d in w and 4 in z, respectively, by the determinant row argument in section 2.

This equality gives for the right-defined family, n≥5, U of length n-3 and last arguments a0,b0,c0,

    S_n(U,a0,b0,c0)
      = R_(d,4)^z(S_(n-2)(U,z), S4(z,a0,b0,c0)), d=2^(n-4).

Indeed expand the two nested right recursions; use Q(z,w)=S3(a0,w,z), L(w)=S3(b0,c0,w), and the elementary symmetry of S3. The identity proves that the final triple may be permuted if S4 is symmetric. The prefix of length n-2 is already symmetric by induction on n. Adjacent swaps inside that prefix and inside the last triple generate all permutations, so this gives symmetry of every right-defined S_n from the two base cases S3 and S4. In particular equality with the left-defined native family follows by induction: move the first two arguments to the end in the right-defined family, move the eliminated variable to the last slot of S_(n-1) by its established symmetry, then exchange the two resultant inputs. The resultant swap sign is (-1)^(2d)=+1. This is valid for the polynomial families, not only point evaluations.

Remaining local identity: S3 symmetry is direct ring algebra. S4 is a 4×4 padded determinant; for coefficients (A,B,C) and (D,E,F) in descending order its expression is

    (A*F-C*D)^2-(A*E-B*D)*(B*F-C*E).

This is symmetric within each argument pair; one middle adjacent transposition (x2↔x3) suffices to establish its full symmetry. Instantiate A,B,C from S3(x1,x2,Z) and D,E,F from S3(x3,x4,Z), and compare to the same explicit expression with x2,x3 exchanged. This is a concrete polynomial-ring equality candidate over a,b,x1,x2,x3,x4; it is not kernel-checked here. A Lean ring normalization of this single identity, then the generic interchange lemma, would remove the unformalized all-n symmetry dependency. The pinned polynomial root-product and generic-coefficient specialization proof still needs formal assembly. Do not use observed symmetry of the historical finite tests as the proof.

## 4. Source generator and target route

The native interpolation is justified only when its 0,...,d nodes are distinct in the field; the selected p>2*2^k and k≥m give d<p throughout recursion. Polynomial root uniqueness then shows the recovered coefficient vector is that of the correct polynomial family. This is conditional on the grouping bridge and on the actual interpolation routine's correctness; no arbitrary-small-field qualification is inferred. Inverse DFT over the primitive roots gives the unique reduced grid representative, as used by the earlier binaryLift and raw-grid checkpoints. The remaining formal DFT/normal-form equality and exact S4 ring identity are now named separately rather than silently identifying the left and right recursive functions. The target existence adapter from #195 uses nonzero specialization of the right family and its degree; the grouping bridge suffices to transfer it to the native family. The prior FEI/CurveModel analytic premise remains explicit, and neither full fixed-m theorem nor improved slope is certified.

## 5. Producer hand controls, no new execution

- Base j=0 gives S3, j=1 gives S4 with d=2, j=3 gives S6 with degree bound 16, corresponding to m=5. For k=5, the upper exponent 16 is strictly below 32. With k=4, equality 16=2^k means no-wrap cannot be deduced.
- Nonmonic interchange control over Q: P=2(z-1), L=3(w-2)(w-4), Q=z+w, d=1. The inner left padded resultant is 4(1+w); the outer degree-(2,2) resultant is 9·4·3·4·5=2160. The inner right is 9(z+2)(z+4), and outer degree-(1,4) resultant is 16·9·3·5=2160. Actual-degree stripping gives 180 instead, so the control distinguishes padding even when both grouping orientations agree.
- 4×4 determinant control: F=z²-1,G=z²-4 gives (−3)²=9; sign reversal of one even-degree resultant is not a valid counterexample. With F=1,G=1 and prescribed degrees (2,2), the determinant is zero whereas constant-constant actual-degree convention is 1. Thus coefficient specialization must occur at fixed matrix size.
- For interpolation, p=5,d=5 repeats the nodes 0 and 5. This violates the distinct-node premise; no extrapolation from finite scalar agreement to polynomial identity is allowed.

## 6. Inheritance, validation and next exact action

Structures: CommRing, Polynomial, MvPolynomial, Matrix, RingHom and Field. Reuse Matrix.det_apply', RingHom.map_det, Polynomial.coeff_map and Polynomial.eval₂_map, and MvPolynomial.natDegree_finSuccEquiv/degreeOf_coeff_finSuccEquiv (all read at pinned Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b). Inheritance: determinant row formulas are definitional; base change through map_det and coeff_map; degree via determinant permutation product and coefficient bound; generic specialization via polynomial ring injection into fraction field; exact S4 symmetry via one explicit ring identity; recursive symmetry and native grouping via interchange, not an assumed global symmetry axiom. Assembly probe and kernel checks still required; workspace lean-instance-gate requires type checking before treating an implementation as integrated. No production Lean module added on an unavailable toolchain. Next: check the explicit S4 ring identity and generic padded root-product formula in Lean 4.19.0, implement coefficient-ring recursion as above, prove base change and degree bounds via existing lemmas, and instantiate interchange; then bind source slice, nonvanishing and finite target existence. Do not duplicate already written prime progression or quotient determinant derivations.

Sources: main at initial read 605b14e96aa1a184cb04b5b504e1c306f31e6b1d, at tracking 598d06a273267c9ae87a0f6ae5c156392ca4ebc1. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, CLAUDE 1f4bf62001e214f4724c2d87df2058e98f4c2685, goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped AGENTS formal, formal/ICFallDegrees, experiments and lead experiment root returned HTTP 404; shared Dec1 session log returned 404, Nov23 log read at 7c1fae155f462176ede921e7277fa576b718e96c. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0, lean-instance-gate 7d3ffa79b65a92cdcbe1df02043a15e426f3b5c4 read. No research-KB or subagent tools exposed; exact lead search in workspace/knowledge and higher-summand search in crypto-autoresearcher returned empty, not evidence of absence. PRs #45,#163,#171,#195 checked merged, newer same-lead open search empty; #195 released bounded writer in ACTIVE. Tracking draft #201 owns this iteration, isolated branch. Governing ownership is open draft and ACTIVE, not foreign Conductor. Historical proof docs N8-higher-summand-growth.md 33ea515f7460a17b4f17e37df052736b7e7fb0b8; GrowthSlice f94bd14b09ed0ba46db331a836e36d279b28e452; UnitInstance root/grid proof inspected; prior prime-progression checkpoint a4f384684268833219b3736f6a193ea09a3bb1a5. Pinned Mathlib files: determinant Basic c09346a7bda5e066e0bfc29379af5f2f26316251; polynomial Eval/Defs 2ba050083966e8b1e4b0505114dc0014eb3e3d6d, Eval/Coeff 055e70bbf710fb70370ae65047cd176236df5528, MvPolynomial/Equiv 15f0ca458db55e1a1f24b965d347a1efaffd44c3. The attempted pinned Mathlib/RingTheory/Polynomial/Resultant.lean lookup returned HTTP 404, not proof that no resultant facility exists.

Commands actually tried: command -v lean lake elan rustc cargo git gh (only /usr/bin/git found); git ls-remote https://github.com/isogeny-labs/lfd-summation-systems.git HEAD (DNS failure: Could not resolve host: github.com). GitHub connector reads and tracking writes succeeded. No paid compute, Rust or Lean execution, independent review or randomized experiment. No toolchain installation or external workflow dispatch available. Model GPT-6.2; exact build/effort not exposed; worker cap not exposed, peak one coordinator, no child workers. No local worktree; authenticated GitHub isolated branch used.

Workspace results index handoff: LFD-HIGHER-SUMMAND-GROWTH, PR #201, this checkpoint; status written candidate, canonical right-vs-left grouping blocker identified, reduction to explicit S4 identity and padded interchange plus kernel checks. Shared index not changed; no ownership of shared index. Lead active, pending source binding, target existence, CurveModel/FEI and independent review. No scientific promotion. Publication receipt via remote commit and actual changed paths; bounded writer releases after publication.
