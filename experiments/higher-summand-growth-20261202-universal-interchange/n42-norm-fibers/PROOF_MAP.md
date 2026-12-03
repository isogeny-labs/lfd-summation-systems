# N42: actual coordinate norm-fiber identities

Successor PR#370. The proof worker owns
`formal/ICFallDegrees/GrowthEllipticNormFiber.lean` and this evidence lane.
This gate precedes source edits. N43's actual place/fiber author has
confirmed these exact interfaces are sufficient for finite products.

## Exact target

For arbitrary Field K with2!=0, W=shortCurve a b, nonsingular(t,Y),
and u!=0 in the actual coordinate ring, write N=Algebra.norm K[X] u
and m=N.rootMultiplicity t. With iota the existing coordinate-to-field
map and N39's actual finitePointValuation family, prove

- if Y!=0: v_(t,Y)(iota u)*v_(t,-Y)(iota u)=ofAdd(-m);
- at Y=0: v_(t,0)(iota u)=ofAdd(-m).

The branch polynomial valuation has factor2; the single-point formula
cancels squares in the ordered value group, not by dividing by2 in K.
Also prove coordinate integrality v(iota u)<=1 and that
N.eval(t)!=0 implies v_(t,Y)(iota u)=1. The latter need not separately
assume u!=0, since its evaluation premise already excludes zero.

## Six-field gate

1. **Structure above:** actual coordinate ring finite free over K[X],
   Algebra.norm, the actual standard fraction field, N36 conjugation,
   N39 finite-point valuations, N40 rootMultiplicity, and ordered
   integer-valued valuation arithmetic.
2. **Named laws reused:** N36 mul_coordinateConjugation and
   fieldConjugation_map; N39 finitePointValuation_conjugation and exact
   branch/nonbranch equalities; N40 targetValuation_polynomial and
   branchValuation_polynomial; Algebra.norm_ne_zero_iff_of_basis applied to the actual
   CoordinateRing.basis; N39 Integers/unit laws; sq_eq_sq_0 for the
   ordered group-with-zero.
3. **Actual instance:** the polynomial is exactly Algebra.norm K[X] u,
   not a supplied comparison norm. The two valuations are the actual
   opposite nonsingular points. At a branch point they coincide. The
   norm polynomial is nonzero by the already-proved finite-basis norm
   law applied to u!=0.
4. **Assembly:** first transport N40 to the unified finite-place family
   and expose coordinate integrality. Apply each valuation to the exact
   N36 product u*conjugate(u)=embedded N and substitute N39's opposite
   valuation. Use the nonbranch polynomial formula directly; at the
   branch use its factor2 formula and ordered square injectivity.
5. **Only missing components:** these are source-bound adapters among
   qualified laws, together with the elementary value-group arithmetic.
   Do not introduce an abstract norm, assume a fiber sum/product, or
   reprove root factorization or algebraic conjugation.
6. **Inheritance:** the nonzero norm is supplied by CoordinateRing.basis,
   conjugation by the actual ring map, local normalization by N37/N39,
   and multiplicity by the named polynomial theorem. A nonzero residue
   makes the norm value1; both conjugate coordinate values are<=1, so
   their product1 forces each to equal1.

## Fidelity and consumer map

| Planned law | Exact premise | N43 consumer |
| --- | --- | --- |
| unified polynomial values | nonzero actual polynomial | root multiplicity with branch factor2 |
| norm product | actual u, no nonzero requirement | coordinate conjugate fiber product |
| norm_fiber_nonbranch | u!=0,Y!=0 | two distinct finite points |
| norm_fiber_branch | u!=0,Y=0 | singleton finite fiber |
| coordinate integrality | actual coordinate element | nonpositive finite pole exponent |
| finitePointValuation_norm_eval_ne_zero | actual norm residue!=0 | valuation support lies over norm roots |

All local results work over arbitrary K; no algebraic-closure hypothesis
is required until global fibers and root sums are assembled. Global
finite support/product formula, divisor degree/height, Wronskian pole
sum and circuit spread/FEI remain separate obligations.

## Verification contract

Pinned Lean4.19.0/Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
Print selected declarations and permit only propext,Classical.choice,
Quot.sound. No placeholders,new axioms,native_decide or limit overrides.
Preserve failed source/log receipts, qualify final importable artifact,
and hand off exact source for independent semantic review.
