# N21 repeated order-two pairs and source order: instance gate

Parent PR #365. This map precedes N21 source edits. N12/N13/N14/N16
remain frozen; the proof worker owns source and sole Lean/Lake execution.

## Exact endpoints

For every CommRing R and fixed base stage j, let
`c = (a+3)^(2^(j+1))`. If all entries from j+3 through j+2r+2 equal 1,
the actual family satisfies

    V_(j+2r)(a,-1-a,u) = pairIterate c (V_j(a,-1-a,u)) r
      = c^(r*4^r) * V_j(a,-1-a,u)^(4^r).

The source-order sequence at stage n is x,y,n copies of 1,t. It is encoded
by updating the sequence x,y,1,1,... at index n+2 with t. Finite permutation
symmetry swaps positions j+2 and j+2r+2, moving the final target t back into
the fixed base stage j. The r=0 swap is allowed and is the identity.

The even specialization uses j=0 and has base S3(x,y,t). The odd one uses
j=1 and has base S4(x,y,1,t). Over a Field with t≠1, the optional explicit
odd-base endpoint is

    S4(a,-1-a;x,y,1,t)
      = (t-1)^4 * S3(a,-1-a;x,y,(t+a+2)/(t-1))^2.

## Six-field gate

1. **Structure above:** CommRing, Polynomial, the actual canonical scalar
   family, existing `pairIterate`, Function.update, and finite permutations.
   The odd rational change alone uses Field and the explicit t≠1 premise.
2. **Named laws reused:** N14 `summationValue_order_two_pair`; existing
   `SummandGrowthTransfer.pairIterate` and `pairIterate_closed`; N16
   `summationValue_perm`, locality and finite extension; Mathlib
   `Function.update_comp_eq_of_injective` and `Function.Injective.map_swap`;
   N13 `paddedResultant_quadratic_linear_power`; N12 literal S3 coefficients
   and evaluation; N14 `paddedResultant_s3_s3`.
3. **Instance:** the iterative scalar c is exactly (a+3)^(2^(j+1)). At stage
   j+2r the prescribed previous degree is 2^(j+2r+1)=2^(j+1)*4^r.
   The source permutation is the single finite swap described above; it
   fixes the first two coordinates and retains the same arity.
4. **Assembly:** compile the iterate induction and closed form, then the
   exact source-order permutation binding and even/odd cases. For the odd
   rational base, first prove the literal S3(1,t,Z) square-linear identity
   coefficient by coefficient, then apply the inherited quadratic resultant
   evaluation. Bind final source, dependencies, and all printed axiom lists.
5. **Missing obligations only:** exponent arithmetic, suffix-one locality,
   transport of the update by the finite swap, source-sequence indexing, and
   three scalar coefficient equalities for the rational odd base. No new
   recurrence solution, determinant formula, symmetry, or root proof.
6. **Inheritance:** the scalar recurrence comes from actual N14 grouping;
   its closed form is inherited from existing pairIterate_closed. Reordering
   is inherited from N16. The odd S4 identity inherits N13 evaluation after
   the literal polynomial square is proved. All generic scalar claims
   remain arbitrary-ring identities, including vanishing a+3.

## Fidelity and boundary

| Claim | Required exact scope | Initial status |
| --- | --- | --- |
| Repeated appended pairs | all j,r including r=0 | kernel checked |
| Source order x,y,ones,t | exact sequence, correct final index | kernel checked |
| Even source formula | stage 2r, base S3 | kernel checked |
| Odd source formula | stage 2r+1, base S4 | kernel checked |
| Rational odd base | Field, explicit t≠1, exact translation | kernel checked |
| Raw multivariate/normalized source adapter | still separate | open |
| Grid nonvanishing, unit ideal, degree-growth/FEI | no new claim | open |

No claim that the scalar expressions are nonzero is included. Padding and
all power/scalar factors remain explicit. Finite-field point equality is
never used to infer a polynomial identity.
