# N22 finite-field target existence: instance gate

Parent PR #365. This gate precedes N22 source edits. The proof worker owns
`formal/N22FiniteFieldTarget.lean` and sole Lean/Lake execution. Previously
qualified recursion, symmetry and nonvanishing modules remain frozen.

## Exact endpoints

For a finite field K whose cube map is surjective, a nonzero polynomial A
with A(1)=0 admits an affine point (t,y) on y²=t³−1 with A(t)≠0 whenever
`2*A.natDegree-1 < Fintype.card K`. The proof also obtains y≠0.

For a finite family P indexed by a finite set s, with each P_i nonzero and
degree at most D, the stronger explicit size condition
`5 + 2*(s.card*D) < Fintype.card K` gives such a point with
t≠0, t≠1, t≠−2 and all P_i(t)≠0.
Both finite-family and concrete endpoints retain the already-proved y≠0
conjunct, for the subsequent non-two-torsion target valuation.

The concrete endpoint uses prime p with p%3=2, a stage j and
`prefixes : Finset (Fin (j+2) → ZMod p)`. The family is exactly
`summationPolynomial 0 (-1) (sequenceOfFin u) j`. Its size hypothesis is
`5 + 2*(prefixes.card * 2^(j+1)) < p`. There are no split-root,
exact-degree, geometric zero-correspondence, or source nonvanishing
hypotheses in this endpoint.

## Six-field gate

1. **Structure above:** Field, finite group of units, Polynomial, Multiset
   roots and Finset. The concrete field is ZMod p with Fact p.Prime.
2. **Named laws reused:** Mathlib `Nat.Coprime.pow_left_bijective` on Kˣ;
   `Nat.card_units`; `Polynomial.card_roots'`, `mem_roots`,
   `exists_eval_ne_zero_of_natDegree_lt_card`; existing monic, degree and
   finite-product laws; `Finset.card_erase_add_one`; N20
   `summationPolynomial_ne_zero`; N12 `summationPolynomial_degree`; N16
   `sequenceOfFin`; ZMod cardinality and natural-cast divisibility laws.
3. **Instance:** form `A=X*(X-C 1)*(X+C 2)*∏P_i`. Its degree is at most
   `3+s.card*D`, and 1 is a known root. For
   `Z=A.roots.toFinset.erase 1`, form
   `B=X*∏s∈Z,(X^2+C(1-s^3))`. These are polynomials over the original
   finite field. The cube argument is supplied by the power bijection on
   the group of units and a separate zero case.
4. **Assembly:** qualify generic cube surjectivity, ordinate exclusion,
   finite-family avoidance and the exact N12/N20 family. Preserve failed
   diagnostics and bind the final source, imports, manifest and all axiom
   lists to a focused compiler receipt. Independent review follows.
5. **Missing obligations only:** erase-root cardinality and degree
   arithmetic, evaluation of the explicit product, extraction of each
   nonzero factor, the p%3 coprimality instance, and the nonzero 2 and
   discriminant of `(a,b)=(0,-1)` in ZMod p. No new root-counting,
   recurrence, splitting, or finite-group power theorem is needed.
6. **Inheritance:** nonzero summation factors and their degree are direct
   instances of N20 and N12. Existence of a nonroot of B is a direct
   Mathlib finite-field polynomial theorem. Cube surjectivity inherits
   the existing finite-group coprime-power equivalence. The known root at
   1 saves exactly one degree and preserves the written strict +5 guard.

## Proof chain and fidelity

| Obligation | Exact source binding | Initial status |
| --- | --- | --- |
| Cube root of every finite-field element | coprime cube map on Kˣ, zero separately | kernel checked |
| Ordinate avoidance | nonzero A, explicit A(1)=0, strict `2deg A−1` bound | kernel checked |
| Family avoidance | arbitrary finite family, all factors nonzero, degree ≤D | kernel checked |
| Actual summation target | N12 stage j uses exactly j+2 prefix entries | kernel checked |
| Prime congruence | p%3=2; p>5 follows from the exact size premise | kernel checked |
| Exceptional coordinates | 0,1,−2 excluded by actual factors of A | kernel checked |
| Strict-bound control | characteristic 5 exceptional-only obstruction | kernel checked |
| Full root grid and source-unit adapter | finite prefix set later instantiated | separate |
| Prime supply and growth/FEI closure | N24 and later composition | separate |

The construction is an existence proof and does not claim efficient
enumeration or expansion of A or B. Root multiplicities are discarded
only for exclusion counting; no polynomial identity is inferred from
finite-field pointwise equality. The empty family remains included.
