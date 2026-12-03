# All-argument canonical symmetry: local qualification

`formal/N16SummationSymmetry.lean` proves symmetry of the actual N12 scalar
family for every stage j and every commutative coefficient ring. Its final
endpoint permits every permutation of all j+3 arguments. No symmetry,
splitting, nonzero, domain, field, or curve hypothesis is assumed.

## Exact endpoints and proof

`summationValue_adjacent` is proved by two-step induction with the coefficient
ring quantified inside the induction proposition. The stage-zero and
stage-one bases are the already proved S3 and S4 adjacent swaps.

For stage j+2, prefix swaps i+1<j+3 invoke the stage j+1 hypothesis over
R[X]. The swap fixes the formal final argument at j+3. The existing
`Function.update_comp_eq_of_injective` commutes the swap with the X update,
and N12's `summationValue_update_C_X` recovers equality of the actual prefix
polynomials. Their coefficient arrays are therefore equal in the successor
resultant. This uses polynomial identity, with no finite-field point test.

The two remaining adjacent positions i=j+2 and i=j+3 are handled by N14
grouping and the existing middle/last S4 swaps. N12 locality keeps the prefix
polynomial unchanged. These cases cover every adjacent swap of the j+5
arguments at that induction step.

`summationTuple_perm` then proves invariance under every permutation of
`Fin (j+3)`. Finite tuples extend by zero into the existing sequence API;
locality binds this extension to the original family. Injectivity of Fin.val
transports adjacent swaps. The submonoid of permutations preserving all
tuples contains the adjacent generators, and Mathlib's existing
`Equiv.Perm.mclosure_swap_castSucc_succ` makes it the whole permutation group.
`summationValue_perm` transports the conclusion back to the sequence family.

## Source-bound receipt

- Source SHA256: `5d566f037aa8d259fa364da73ba028f373373696266ef7c4dc03675b5518430b`.
- Git blob: `e70316e4772d93e75f23a413366b241f0b27fa85`.
- Lean 4.19.0; Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Command: `lake env lean -o .lake/build/lib/lean/N16SummationSymmetry.olean N16SummationSymmetry.lean`.
- Exit 0 in 7.653 seconds. All six printed declarations have only permitted
  axioms. The module passed its first exploratory compile as well.
- `compile.log` and `summary.json` bind source, imported N14 source,
  dependency manifest, compiler, log hash, and exact declaration axiom sets.
- No placeholders, new project axioms, native-decide calls, warnings, or
  heartbeat/recursion limit changes.

Independent review is separately owned. The next application is the
first-pair polynomial recurrence and reordered source specialization.
Native interpolation/DFT correctness, full coordinate-support binding,
geometric nonvanishing, target existence, and the final growth theorem are
still separate obligations; symmetry alone is not a claim of those results.
