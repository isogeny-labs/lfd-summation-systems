# Independent review: actual common cofactor height

Reviewer: `/root/interchange_review`, independent of the N47 source author/compiler. **Disposition: pass for the exact algebraically closed-field replacement-height theorem.** The review performs no new Lean execution or scientific control and changes no source.

## Exact source qualification

- Source: `formal/ICFallDegrees/GrowthEllipticCofactorHeight.lean`.
- SHA256: `82b46d3c01b869ec16241f11888ddd1460fa695773f24960259abb53fd2b5ac8`.
- Git blob: `77d661da7360b49c316b1006a57733e0aeef826f`.
- Compile-log SHA256: `19c03e2890e40f0ebf2e60130f65f7a6c40d2bae8cbb304157dba8774e59c446`.
- Exact command: `lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticCofactorHeight.olean ICFallDegrees/GrowthEllipticCofactorHeight.lean`.
- Result: exit 0 in 16.062 seconds; 11 distinct printed axiom answers; no errors or warnings.
- Lean 4.19.0, commit `6caaee842e94`; Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

I read the complete source, pre-edit six-field gate, final log, and the exact N44 cofactor-ratio consumer. I recomputed the source/blob/log/manifest and all five direct project dependency hashes, checked equality of the actual and recorded import sets, reconstructed the command, and matched all source/log/summary audit names and axiom lists. The only audited axioms are the three permitted foundations. The source has no placeholder, new axiom, native evaluation or resource-limit override.

## Actual local estimates

The unified finite regularity adapter uses the proved actual point-local image and valuation-integer-ring equivalence. At a finite point with ordinate zero the normalized uniformizer is the actual y; at any other finite point it is x minus the point's abscissa. Both branches retain the actual N39 valuations and N38 regularity. Infinity uses the existing N41 unscaled-derivation estimate. No new valuation model or infinity-ring regularity assumption is introduced.

The local matrix bound is exp(B_n), where B_n is exactly the sum of the row indices 0 through n−1. Outside a finite support containing infinity, the point is finite and a valuation-unit monomial family has determinant value at most one. The `hzero` premise in the generic support adapter is essential: the proof explicitly uses it to apply only the finite-place unit bound outside the support. The final actual support supplies this premise through N45.

Monomials are exactly `GrowthSpread.mono` on N27's literal coordinate pair. Their nonvanishing comes from the two actual nonzero coordinates, with t≠0 retained. Their unit values outside the pair support follow from the two coordinate unit values and actual valuation multiplicativity. The replacement family remains a monomial family; the source checks both the updated and unchanged indices.

## Nonzero cofactors and exact coefficient ratio

Write f_j for the original monomials, g for the replacement monomial, B for the original normalized determinant, and A for the determinant with column i replaced by g. The explicit ordinary Wronskian nonzero premise and nonzero f_j give B≠0. N32's exact identity gives

```text
A = (c_i * f_i / g) * B.
```

The source retains D(c_j)=0 for all j, c_i≠0 for the selected column, g≠0, and the literal relation g=Σ_j c_j f_j. These hypotheses imply A≠0 and the displayed ratio is nonzero. Other c_j may be zero; the theorem does not assume a full minimal circuit or require every coefficient to be nonzero.

Both matrices are built from the unweighted monomials. Thus the support estimate uses the same coordinate support for A and B, regardless of poles in the differential constants c_j. The coefficient c_i is still present in the ratio A/B; it is not dropped from the height statement. N41's constant-column cancellation would justify an equivalent scaled presentation, but this implementation does not need to assume coefficients are valuation units or enlarge the support by their poles.

The orientation is correct: α is the exponent of the updated determinant A, β that of the original determinant B, so the exact ratio has exponent α−β. N44's normalized-cofactor consumer and N46's actual exp identity establish this equality at every point. There is no sign or reciprocal switch.

## One shared budget and the factor twelve

The actual S is N45's pairSupport, of cardinality at most six and containing both infinity and the target. The finite set T contains the exact supports of A and B as well as S. Since A and B are nonzero actual functions, N46 proves both exponent sums over T are zero; these are not assumptions of an abstract height model.

At every point, both exponent families are at most B_n on S and at most zero outside S. N44 therefore bounds the sum of |α−β| over T by 2·card(S)·B_n. The selected two terms are counted once because the actual finite target constructor is distinct from the infinity constructor. The nonnegative row budget and card(S)≤6 give the required bound 12B_n. This is one shared pole budget for the two determinants, avoiding an additional factor from separately bounding their heights.

The source proves 2B_n=n(n−1) with a separate n=0 case before converting natural predecessor arithmetic to integers. It obtains the stated exact equivalent bound 6n(n−1), with integer casts and subtraction as written. The replacement theorem has i:Fin n, so the n=0 instance has no selected index. For n=1 the row budget is zero, consistently with the one-term relation and ratio one. No positivity assumption was silently added to the general row-budget lemmas.

## Quantifiers and remaining boundary

The global theorem is over algebraically closed K and the actual standard short-curve function field, with explicit nonzero discriminant, 2≠0, Y²=cubic(a,b,t), Y≠0 and t≠0. Its algebraic input is the ordinary base Wronskian determinant being nonzero. It does not assert linear independence after enlarging the constant field. N48 must discharge that input using the already proved injective determinant transport, and must separately supply the circuit relation and coefficient p-power properties.

This review accepts the analytic replacement-height bound and its exact source composition. It does not by itself accept a circuit-extraction, prime-field spread, FEI or final Higher Summand Growth endpoint. All frozen dependencies and source bytes were left unchanged.
