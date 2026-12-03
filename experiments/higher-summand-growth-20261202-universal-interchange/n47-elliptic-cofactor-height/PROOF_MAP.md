# N47: actual normalized-monomial cofactor height

Tracking PR #370. Owner: /root/interchange_proof.
Source: formal/ICFallDegrees/GrowthEllipticCofactorHeight.lean.
This gate precedes source creation. N45/N46 supply their concrete
coordinate-support and fraction-product APIs as separate qualified laws.

## Exact target agreed with the root consumer

Over an algebraically closed field K, let W = shortCurve a b have
nonzero discriminant and 2 != 0. Let Y^2 = cubic a b t, with Y != 0 and
t != 0. Use the actual standard field F = W.FunctionField, the literal
N27 coordinate pair xi = (x, companionX), and N28's unscaled derivation.

For e : Fin n -> (Fin 2 ->0 N), replacement exponent e_new, and actual
coefficients c_j in F, suppose delta(c_j)=0, selected c_i != 0,

    g = mono(xi,e_new) = sum_j c_j * mono(xi,e_j),

and the ordinary base Wronskian determinant is nonzero. Prove

    |exponent_infinity(c_i*f_i/g)| + |exponent_R(c_i*f_i/g)|
      <= 12 * sum_(j:Fin n) j.val,

then the equivalent 6*n*(n-1) bound. The exponents are multiplicative
valuation exponents, the negative of ordinary vanishing orders. R is
the actual nonsingular point (t,Y), distinct from infinity. Nonzero
monomials follow from N27's coordinate nonzero law. The determinant
premise is the actual algebraic input N48 discharges using N34/N35;
no local or global height estimate is assumed in this endpoint.

## Six-field gate

1. **Structure above:** the actual standard elliptic function field and
   Point carrier, N28 derivation, N39/N43 valuation family, N32 exact
   normalized matrices, N45 coordinate support, N46 finite fraction
   product formula and integer exponents, N41 local determinant bounds,
   and N44 finite-sum/common-budget arithmetic.
2. **Named law reuse:** N38 valuation_regular_of_image with its actual
   pointLocal_derivation_image and N39 finitePointValuation_integers;
   N39 branch/nonbranch uniformizers; N41 normalized_det_le,
   infinity_normalized_det_le and normalized_det_le_one; N27
   coordinates_ne_zero; N32 det_normalizedMatrix_ne_zero and
   det_normalizedMatrix_update; N44 two_abs_sub_le_support and exact
   cofactor_ratio_value. Existing circuit erase/reindex and replacement
   APIs were inspected and remain root N48 consumers. The row-budget
   simplification reuses Finset.sum_range_id_mul_two and Finset.sum_range.
3. **Actual instance:** both matrices use the unscaled monomials from
   the exact coordinate pair. The replacement is the literal updated
   monomial family. The common support is N45's actual pairSupport,
   containing infinity and of cardinality at most six. N46's actual
   nonzero-fraction support supplies the finite sums and product-one
   identities. No abstract model carries these desired conclusions.
4. **Assembly:** expose regularity for the unified finite valuation
   directly from the proved local image law. At each finite point use
   its proved uniformizer and N41; at infinity use N31/N41. Outside the
   coordinate support, both monomial families have value one and the
   finite-point unit bound gives normalized determinant value <= 1.
   Thus both determinants share the budget B=sum j.val on S and zero
   outside. N32 proves the original determinant is nonzero and the
   replacement determinant equals (c_i*f_i/g) times it, so it is also
   nonzero. Enlarge the two actual finite supports by S and the two
   selected points, take N46 zero sums, and apply N44. Finally use
   card(S)<=6 and B>=0 to obtain 12*B and the exact quadratic form.
5. **Missing generic/instance adapters:** unified actual finite-place
   regularity, all-point/local-unit normalized determinant interfaces,
   exact support/zero-sum assembly, and the stated analytic replacement
   theorem. No derivative, determinant, norm, divisor, or circuit
   theorem is rederived. No replacement of the actual function field
   by an algebraic closure of F is permitted.
6. **Inheritance and boundary:** coefficient exponents remain in the
   exact ratio A/B=c_i*f_i/g. Using N32's unscaled monomial matrices
   avoids adding coefficient poles to S; N41's already-proved constant
   column cancellation is available for an equivalent scaled form.
   The ordinary Wronskian nonzero input is kept visible for N35 to
   discharge. Coefficient p-power membership, prime-field transport,
   circuit extraction, spread and FEI are root N48's work.

## Fidelity map

| Component | Exact source of its premise | Result |
| --- | --- | --- |
| finite regularity | actual point-local image + Integers witness | delta preserves valuation ring |
| all-point bound | actual uniformizer or existing infinity theorem | common B for every normalized matrix |
| outside S | actual coordinate unit values | both monomial determinant exponents <= 0 |
| nonzero cofactors | ordinary Wronskian, monomial nonzero, c_i != 0 | both actual normalized determinants nonzero |
| global zero sums | N46 actual fraction product formula | two exponent families sum to zero |
| common support | N45 pairSupport, infinity included, card <= 6 | no coefficient support enlargement |
| selected points | Point.zero and Point.some | distinct two-term bound |
| exact ratio | N32 normalized update | coefficient retained in exponent difference |

## Verification

Read and reuse the pinned sources; no web or changing-library theorem
is substituted for the pinned Mathlib laws. Preserve failed-source and
log receipts. Selected declarations must audit only propext,
Classical.choice, Quot.sound under Lean 4.19.0/Mathlib
c44e0c8ee63ca166450922a373c7409c5d26b00b. No placeholders, added axioms,
native_decide or resource-limit changes. Qualify an importable artifact
and obtain independent exact-source review. All Lean/Lake execution
remains serialized through this proof worker.
