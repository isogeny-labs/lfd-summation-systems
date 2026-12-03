# Independent review: universal padded elimination interchange

Lead: LFD-HIGHER-SUMMAND-GROWTH. Parent tracking PR: #365.
Reviewer: `/root/interchange_review`, separate from the Lean proof author.
Baseline main: `9b313d677011c002027ab7dc9acff8a330581976`.
This review separates the mathematical argument, kernel execution, finite
controls, and the still-open recursion/source obligations.

## Exact statement and convention

For every commutative ring R, natural d, functions F,L : Nat -> R and
Q : Nat -> Nat -> R, let Qw_i(w) be the degree-two padded polynomial with
coefficients Q(i,j), and Qz_j(z) the degree-two padded polynomial with
coefficients Q(i,j) as i varies. The desired identity is

    Res_(2d,2)^w( coeff Res_(d,2)^z(F,Qw), L )
      = Res_(d,4)^z( F, coeff Res_(2,2)^w(Qz,L) ).

Every resultant here is the existing descending-row determinant with the
displayed prescribed degrees. Coefficient tails outside those bounds are
ignored. Q is truncated at bidegree (2,2); there is no assertion about an
unbounded-degree bivariate polynomial. No degree stripping is permitted after
specialization. The inner RHS is Q first and L second, exactly as in
`interchange_canonical_split` and the written recursion checkpoint.

The scalar identity is meaningful over the zero ring, rings with zero
divisors or nilpotents, characteristic two, and coefficient specializations
whose actual degrees drop. A proof over domains alone would not satisfy the
requested statement.

## Existing split theorem: independent semantic check

Current main already contains the 17-declaration N10 development, including
the canonical split theorem. Its source blob is
`133bb0e6b159faa7aa7704d0543b3cc9910d924d`; it must not be treated as new work
in this continuation. The earlier source-only comments do not override the
later recorded qualification checkpoint.

Assume P=a times the product of d linear factors with roots alpha_i and
L=b times two linear factors with roots beta_j, both counted with
multiplicity. Applying the already-qualified padded root-product theorem
to the exact-degree bounds gives the common value

    a^4 * b^(2d) * product_(i<d,j<2) Q(alpha_i,beta_j).

The left inner polynomial has degree at most 2d in w, and the canonical
right inner has degree at most 4 in z. These are upper bounds, which are
sufficient to reconstruct the padded intermediate polynomials; exact
intermediate degrees are not assumed. The two canonical-orientation changes
swap row blocks whose prescribed products are even. An unrestricted swap
would be false for odd block sizes; the existing -2 versus +2 regression
properly retains that boundary.

When d=0 the common value is F(0)^4, independently of L and Q, including
L=0. Thus zero leading coefficients do not justify a blanket zero-resultant
shortcut across all degree blocks. When d>0, a zero input or repeated common
root is included without any division or distinct-root argument.

## Universal descent: independent written proof

The new source has the correct two-stage route.

1. Prove naturality of the exact existing padded polynomials and both nested
   canonical determinant expressions under arbitrary ring homomorphisms.
   This uses determinant base change, polynomial coefficient mapping and
   finite sums. It does not use preservation of actual degree under a map.
2. For an integral domain and nonzero prescribed top coefficients F(d),L(2),
   inject into its fraction field and then an algebraic closure. The two
   injective maps preserve those nonzero coefficients. Together with the
   existing upper bounds, they give exact degrees d and 2 in that field.
3. Use Mathlib's root-multiset factorization, retaining multiplicities.
   Enumerating `roots.toEnumFinset` uses root/occurrence pairs rather than
   a set of distinct roots. Reindex its product by Fin d, then use the
   existing Newton-prefix definition. Extend the finite root function by
   zero outside its used range. The empty d=0 product is included.
4. Apply the split interchange theorem there. Naturality identifies the
   equality with the image of the domain's expression; injectivity reflects
   it back to that domain. The domain/nonzero hypotheses belong only to this
   intermediate theorem.
5. Instantiate that theorem in
   `U = MvPolynomial (Nat ⊕ (Nat ⊕ (Nat × Nat))) Int` with three disjoint
   tagged variable families. U is a domain, and every specified variable is
   nonzero, including F(0) when d=0. Every expression has finite support;
   countably many available variables introduce no infinite algebraic sum.
6. Map U to arbitrary R through the integer coefficient homomorphism and
   `MvPolynomial.eval₂Hom`, assigning every tagged variable its requested
   coefficient. Naturality gives the exact target statement. No generic
   nonzero assumption survives specialization.

This order is essential. An arbitrary ring cannot be injected into a field:
for example, the nonzero element 2 in Z/4Z has square zero. The proposed
proof injects only U or an explicitly quantified integral domain and then
specializes to the arbitrary target. It also does not infer polynomial
identity from pointwise agreement over a finite field.

## Final source and local qualification review

The complete N11 draft was read before its first successful compilation,
and the final compiled source was independently read again.
Its final theorem, `interchange_canonical`, has only `[CommRing R]` and the
coefficient/degree parameters. It uses the actual canonical Qz-first RHS.
The intermediate `interchange_canonical_of_top_ne_zero` exposes its domain
and top-coefficient premises explicitly; the final proof discharges them
on U's variables before specialization. There is no assumed target equality,
no extra source symmetry axiom, and no target-ring injectivity premise.

The multiplicity indexing and d=0 treatment are mathematically sound.
The reviewed and compiled N11 source has SHA256
`a93f3f07d87a6846550b7b48387466e485b9513fa705ec5dd09c70ecd44308da`
and Git blob `b48a5cf9f60fdb837d7d29294538fb89ac8e6ef4`.
The reviewer independently matched every one of the 13 source `#print axioms`
declarations to the compile log. All 13 use only `propext`,
`Classical.choice`, and `Quot.sound`; there is no placeholder, target-equality
axiom, or extra hypothesis in the final theorem.

The proof worker's exact-source command
`lake env lean -o .lake/build/lib/lean/N11PaddedInterchangeDescent.olean N11PaddedInterchangeDescent.lean`
exited zero in 6.027 seconds with Lean 4.19.0 and Mathlib revision
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. The registered
`lake build PaddedResultantProof` build also exited zero in 11.959 seconds.
The reviewer checked the current source, N8/N9/N10 dependency sources,
lake manifest, lakefile, and both logs against the recorded hashes in
[summary.json](summary.json). The standalone compile log has SHA256
`d1830b014ebd88461455bdd19f639b5bce120bb4243c34abe62eca4e6cb3e08b`;
the integration log has SHA256
`0162b3a9c52e649a2dc260e53bf7279b7a9c2d7cf77f0cad5f39809d106d299d`.

**Verdict: semantic review and exact-source local qualification pass.**
This record reviews the proof worker's kernel execution and separately
checks the statement, argument, dependencies, and logs. Hosted CI and
merge status are the parent task's publication checks.

## Independent finite controls

`experiment.yaml` was written before execution and specifies the deterministic
coefficient sequence, all rings and degrees, mutations, resource bounds and
acceptance rule. The positive checker in `controls.rs` constructs shifted
descending coefficient rows directly, independently of Lean's guarded
natural-subtraction indexing. It evaluates determinants by division-free
subset dynamic programming over explicit coefficient-vector polynomial
rings. Integer operations use checked i128 arithmetic; modular operations
reduce after every ring operation. No field inversion, root extraction,
interpolation or actual-degree stripping enters the positive checker.

The frozen plan has 4,300 canonical identity cases over Z and nine residue
rings (including Z/1Z), d=0 through 4, 2,700 independently evaluated
repeated-root product cases, 100 coefficient-tail invariance checks and
108 comparisons against a separate signed-permutation scalar determinant.
Degenerations include zero inputs and leading coefficients, constant Q,
repeated roots and common-root vanishing. Arbitrary coefficient cases are
not restricted to polynomials split over the coefficient ring.

Five exact mutation controls distinguish preserved padding and orientation:
2160 versus 180 after stripping actual degrees; 2160 versus 720 after changing
the outer-left prescribed degree; 8640 versus 5040 after transposing Q only
on the right; -2 versus +2 for an invalid odd-block swap; and 0 versus 1 for
padded versus stripped constant-constant resultants. Two assumption controls
record the Z/4Z nilpotent and the nonzero polynomial X^5-X that vanishes at
every element of F5. Their purpose is to guard the proof route's hypotheses,
not to turn finite checks into a universal proof.

The plan and source were frozen before compilation and execution, and their
hashes were checked against [controls-frozen-inputs.json](controls-frozen-inputs.json)
before invoking the compiler. Their SHA256 values are:

- `experiment.yaml`: `5fcab82fa44e2f4c922dd7955fc5da595de2d7e415d1183aadfb63a7c269b7b3`.
- `controls.rs`: `5aaeb79c268ba9d3505b0f6bd415a0cb4e031a5e2c3885b56289ab09384c6af5`.

Rust 1.90.0, commit `1159e78c4747b02ef996e55082b704c09b970588`,
compiled the frozen checker with optimization, checked overflow, and
warnings denied. Compilation exited zero in 0.850 seconds. The checker ran
under a 60-second timeout and a 256 MiB address-space limit and exited zero
in 0.137 seconds. All planned cases and auxiliary checks passed, with all
five negative controls detected. No source or plan adjustment was needed.

The actual outputs are [controls.csv](controls.csv) and
[controls-summary.json](controls-summary.json). The source-bound
[controls-receipt.json](controls-receipt.json) records the exact commands,
compiler identity, binary hash, resource limits, exit codes and output
hashes. Its SHA256 is
`d103c2ad54d30d08813b056f9d1110381e0c2cb9dfc6151d1951181f414208f6`.
The CSV has 4,300 successful equality rows and SHA256
`04c9baf3ce196727ac9340c4cdb552ba5f105b39868bb07c802698133e89a3f0`.
These finite controls provide regression and convention evidence; the
universal mathematical claim is justified by the qualified Lean theorem.

## Remaining source/grouping obligations

Universal interchange is a required algebraic component; it does not by
itself establish the native polynomial source or the growth theorem.

The current Rust `s_val` peels the first argument pair, whereas the earlier
right-recursive `poly_last` peels the last pair. Even-degree resultant swap
alone does not move those argument partitions. The written all-n route
requires a canonical polynomial recursion, S3/S4 base symmetry, the
interchange identity, adjacent-transposition induction and then a binding to
the native first-pair recursion. For n≥5, the inductively symmetric prefix
of length n-2 and the symmetric last triple cover all adjacent swaps, so the
written combinatorial grouping argument is sound once the recursive
identities themselves are formalized.

The native interpolation also needs its distinct-node premise and actual
algorithm correctness: degree d interpolation on 0,...,d requires d<p in
the prime field. Equality of a few scalar evaluations over small fields
cannot replace that premise or a polynomial identity proof. Normalized
source/DFT bindings, nonvanishing and prime-field target existence, and the
remaining analytic growth premise remain separate obligations.

No full higher-summand theorem, sharper slope, relation-yield improvement or
ECDLP speedup is promoted by this review.
