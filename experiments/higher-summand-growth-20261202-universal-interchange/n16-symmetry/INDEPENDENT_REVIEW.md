# Independent review: all-argument summation symmetry

Reviewer: root, independent of the proof author. **Accept the exact
arbitrary-commutative-ring symmetry component.** The source and actual
six-declaration compiler receipt match; `root-review-receipt.json` records
the independently recomputed hashes, declaration names, and axiom sets.
This review performs no additional Lean execution.

## Mathematical induction

The induction proposition quantifies over the coefficient ring after the
stage index. Its induction hypothesis therefore applies to `R[X]`, as
required by the prefix step. This is materially stronger than proving an
invariance statement only for a fixed ring and attempting to reuse it after
a scalar extension without justification.

Stage zero is the literal S3 value and uses the two previously proved
adjacent swaps. Stage one is the actual padded S4 determinant and uses all
three established adjacent swaps. The two-step induction handles stage j+2,
which has j+5 arguments, by splitting at `i+1 < j+3`.

For a prefix swap, both final scalar arguments j+3 and j+4 are fixed. The
proof replaces the final argument of the stage-j+1 family over `R[X]` by X,
uses the induction hypothesis there, and invokes the exact N12 recovery
theorem to obtain equality of the coefficient polynomials. Naturality and
finite-prefix locality justify this operation. It does not infer polynomial
equality from agreement at finitely many values of a coefficient field.
The right-recursion identity then preserves the scalar value.

For the remaining indices, arithmetic forces i=j+2 or i=j+3. The earlier
polynomial P_j is unchanged by locality. N14 grouping expresses the remaining
three arguments inside the actual S4 polynomial over `R[X]`. The S4 middle
and final swaps give exactly those two cases. This uses the proved universal
interchange theorem; no global symmetry assumption is inserted.

The index ranges cover every adjacent swap and preserve every used slot.
No argument requires distinct coordinates, nonzero coefficients, a field,
or nontriviality of the ring.

## Finite tuples and all permutations

`sequenceOfFin` is a zero extension of a tuple of the exact arity. The
`summationTuple_of_sequence` theorem and N12 locality bind this wrapper back
to the original sequence family, so the symmetry endpoint concerns the
actual recursion rather than a replacement model.

The adjacent finite swap is transported through the injective `Fin.val`
map; its value is the corresponding natural-number swap on every used slot.
The final proof forms the submonoid of permutations preserving the function
for every tuple. It contains the identity and is closed under multiplication
with the actual permutation-composition convention. The pinned Mathlib
theorem `Equiv.Perm.mclosure_swap_castSucc_succ` then proves that it contains
every permutation. The endpoint permits an arbitrary permutation of
`Fin (j+3)` and returns the same value, over every commutative ring.

## Execution and limits

All six expected declarations appear exactly once in the successful log and
depend only on the permitted foundational axioms. Current source, dependency,
manifest, and log hashes agree with the producer receipt. Axiom comparisons
normalize list ordering, as the canonical parser reports sorted dependency
sets. No project axiom, placeholder, native evaluation, or raised limit was
introduced.

The result discharges all-argument symmetry for the canonical family. Its
application to the first-pair source recurrence, interpolation/DFT code,
normalized-source membership, nonvanishing and target existence still needs
the corresponding explicit adapters. It does not by itself prove the full
higher-summand growth theorem or a sharper lower-bound slope.
