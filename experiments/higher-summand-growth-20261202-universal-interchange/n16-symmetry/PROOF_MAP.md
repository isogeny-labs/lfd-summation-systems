# N16 all-argument symmetry: instance gate

Parent PR #365. Source owner and sole Lean/Lake owner: interchange proof
worker. N12/N13/N14 remain frozen; N16 uses their proved APIs.

## Exact induction proposition and endpoint

Fix a universe u and define the induction proposition at stage j as

```lean
∀ {R : Type u} [CommRing R] (a b : R) (v : ℕ → R) (i : ℕ),
  i+1 < j+3 →
  summationValue a b (v ∘ Equiv.swap i (i+1)) j =
    summationValue a b v j
```

The quantification over R is inside the induction proposition, so its
induction hypothesis applies to R[X], which remains in the same universe.
The proof will use Nat.twoStepInduction with the literal S3 and existing
S4 adjacent swaps as its two bases.

The final theorem is invariance of the scalar family on every finite tuple
`Fin (j+3) -> R` under every permutation of `Fin (j+3)`. Extend a finite tuple
by zero to use the existing sequence family; N12 locality certifies that
the chosen extension outside the argument range has no effect.

## Six-field gate

1. **Structure above:** CommRing, Polynomial, the existing canonical family,
   Equiv.Perm, Function.update, and Submonoid. Use existing permutation
   generation; do not introduce a symmetry axiom or a new summation family.
2. **Named inherited laws:** N12 `summationValue_update_C_X`,
   `summationPolynomial_congr_prefix`, `summationValue_congr_prefix`, and
   `summationValue_succ_source`; N14 `summationValue_one` and
   `summationValue_grouping`; N12 S3 swaps and N8S4's three swaps;
   `Function.update_comp_eq_of_injective`, `Function.Injective.map_swap`,
   `Equiv.Perm.mclosure_swap_castSucc_succ`, and `Submonoid.closure_le`.
3. **Instance:** For the stage j+2 step, adjacent index i satisfies i<=j+3.
   If i+1<j+3, use the stage j+1 IH over R[X]; the swap fixes the formal
   last argument at j+3. Otherwise i=j+2 or i=j+3, and grouping reduces
   the swap to S4(X,u(j+2),u(j+3),u(j+4)).
4. **Assembly:** First elaborate the generalized-over-R adjacent induction.
   Then check finite-extension compatibility via injective Fin.val and
   build the submonoid of permutations preserving all tuples. The existing
   adjacent-generation theorem proves that submonoid is top. Qualify only
   after source-bound compilation and printed axiom audits succeed.
5. **Missing obligations only:** index inequalities, commuting a swap with
   the polynomial-variable update, the finite-tuple extension adapter, and
   assembly of the invariant submonoid. Do not reprove interchange, S4
   identities, polynomial-map recovery, or permutation generation.
6. **Inheritance:** Prefix symmetry is inherited from the all-ring scalar IH
   by evaluating at X. Tail symmetry is inherited from the existing S4
   polynomial equalities. Full symmetry is inherited from group generation.
   No equality is inferred from evaluations on a finite coefficient field.

## Fidelity

| Claim | Required coverage | Status |
| --- | --- | --- |
| Adjacent invariance | every stage j, every CommRing, every index i+1<j+3 | kernel checked |
| Prefix step | i<=j+1; formal last variable fixed | kernel checked |
| Tail step | i=j+2 and i=j+3, covering both missing adjacent swaps | kernel checked |
| Full finite permutation invariance | every permutation of Fin(j+3) | kernel checked |
| Native first-pair equality | separate application of symmetry and even swap | next |
| Coordinate degree and source slice | later adapters, no implicit completion | open |

The base family begins at S3; there is no unproved S2 convention. All
characteristics, degenerate parameters and the zero ring remain included.
The final theorem asserts symmetry of the actual N12 family, rather than
assuming symmetry as a hypothesis about a surrogate polynomial.
