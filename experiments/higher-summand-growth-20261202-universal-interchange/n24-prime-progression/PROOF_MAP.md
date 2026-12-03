# N24 prime progression: instance gate

Parent task: Higher Summand Growth Proof, PR #365. Source owner: root.
The proof worker remains the only Lean/Lake execution owner. This gate
precedes the new Lean source. The existing pinned Mathlib theorem is used
as stated; this component does not reprove Dirichlet's theorem.

## Exact endpoint and source fidelity

For every natural depth k and lower bound L, construct a prime p with

    L < p,  2^k divides p-1,  p % 3 = 2.

This is the precise prime-supply statement in the December 1
`prime-progression/CHECKPOINT.md`. It includes k=0 and imposes no hidden
lower bound on L. It supplies existence, not a prime-search algorithm,
runtime estimate, target point, source unit ideal, or last-fall-degree bound.

Use the existing residue A=1+(2^k)^2 modulo q=3*2^k. Its residue modulo
3 is 2 and its residue modulo 2^k is 1. The earlier written map suggested
proving A is its own inverse modulo q. The shorter assembly below uses
the existing gcd laws to prove exactly the same unit obligation, without
changing the progression or endpoint.

## Six-field gate

1. **Structure above:** Nat, Nat.Coprime, Nat.ModEq, ZMod q, IsUnit, and
   the existing nonzero-modulus instance. No new arithmetic structure.
2. **Theorem used as stated:**
   `Nat.forall_exists_prime_gt_and_eq_mod` from
   `Mathlib/NumberTheory/LSeries/PrimesInAP.lean`, at pinned Mathlib
   c44e0c8ee63ca166450922a373c7409c5d26b00b. It returns a prime above any
   given L in a unit residue class. The remaining named laws are
   `ZMod.isUnit_iff_coprime`, `Nat.Coprime.mul_right`, the existing
   coprime-add-multiple simplifier, `Nat.gcd_rec`,
   `ZMod.natCast_eq_natCast_iff`, `Nat.ModEq.of_dvd`, and
   `Nat.modEq_iff_dvd'`.
3. **Object as instance:** q=3*2^k is positive; the natural residue
   A=1+(2^k)^2 casts to a unit of ZMod q. A is coprime to 2^k because
   it is one plus a multiple of 2^k. It is coprime to 3 because
   `(2^k)^2=4^k` has residue one modulo 3.
4. **Assembly probe:** qualify the three instance/endpoint declarations
   together with the pinned compiler, printing every axiom dependency.
   This is a candidate until its exact source and successful compiler
   output are bound in the execution receipt. No local Lean process is
   launched by the source author.
5. **Missing components only:** the explicit residue computation, its
   unit-class instance, and the two projections of the returned congruence.
   No new prime infinitude, CRT, finite-field, or curve theorem is needed.
6. **Inheritance:** natural power and residue arithmetic from Nat;
   coprimality and products from existing gcd laws; units from the ZMod
   coprimality equivalence; arbitrary prime supply from the cited Mathlib
   endpoint; modulus restriction and p-1 divisibility from Nat.ModEq.

## Declaration and dependency order

| Declaration | Kind | Inputs | Existing owner laws |
| --- | --- | --- | --- |
| `progression_residue_mod_three` | Instance obligation | k | `pow_mul`, `Nat.pow_mod`, modular arithmetic |
| `progression_residue_isUnit` | Instance obligation | k, residue lemma | gcd recurrence, coprime-add-multiple, coprime product, ZMod unit equivalence |
| `exists_prime_gt_two_pow_dvd_sub_one_mod_three` | Endpoint | k, L, unit instance | pinned Dirichlet endpoint, modulus restriction, natural divisibility equivalence |

All declarations live in the study's `HigherSummandPrimeSupply` namespace;
they specialize existing laws and introduce no generic replacement library.
The source imports pinned Mathlib directly and does not depend on N22's
target-existence component, so their qualifications can be assembled later.

## Verification and review boundary

Print all three declarations. Accept only propext, Classical.choice, and
Quot.sound. No placeholders, project axioms, native evaluation, manifest
changes, raised limits, or paid compute. Independent review must check
k=0, the natural subtraction p-1, the orientation of both congruences,
and the difference between prime existence and source unit existence.
