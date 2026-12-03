# Independent review of N46: actual fraction product and exponent laws

**Disposition: pass at the stated actual function-field scope.** Root
reviewed the complete source, pre-edit gate, preserved repair diff, final
compiler log and summary. The source author is `/root/interchange_review`;
the sole Lean executor is `/root/interchange_proof`. Root made no source
edit and launched no additional Lean process.

The reviewed source is `formal/ICFallDegrees/GrowthEllipticProductFormula.lean`,
SHA256 `19a08decab99391255c7f6fb963f5dcfa1e4c8e2e8bca3d50605ff5796066240`,
Git blob `9367ec383397f6f0981f0a03da10fbb31e194ed2`. The final pinned
Lean 4.19.0 compilation exited zero in 24.678 seconds and returned all
28 distinct requested axiom answers, with no diagnostics. The log hash is
`3eff3deddd5c0f1fd4de3d206840efa9b1ecf5c0a5a0dcdd1c9bf0c06ba1496b`.
The accompanying independent receipt recomputes the source, blob, exact
import set, dependency and manifest hashes, command, log and audit map.

## Actual fraction field and finite support

The carrier is the existing short Weierstrass curve's actual fraction
field. `IsFractionRing.div_surjective` supplies a coordinate numerator and
denominator. Its non-zero-divisor witness gives the denominator nonzero;
the explicit nonzero-function premise forces the numerator nonzero. Both
guards are retained when N43's coordinate product theorem is applied.

The union of the numerator and denominator coordinate supports is only
an enclosure. The proof first checks that every point outside it has
actual quotient value one. The exact support filters a proved enclosure
by the predicate that the actual point value differs from one. The
membership iff proves both inclusion directions, so this construction
cannot lose a nonunit point or count a cancellation point as support.
The use of classical choice does not add a geometric assumption: every
chosen enclosure already has the proved outside-unit property.

For the global formula, the numerator and denominator products are each
extended to their common union by adding only actual unit factors.
Valuation division and finite-product division then give product one
for the actual fraction. Restriction to the exact filtered support and
extension to any finite superset again use only actual unit factors.
The source does not assume a product formula, degree-zero divisor model
or support cardinality in order to prove these endpoints.

The discriminant and characteristic-two guards remain explicit.
Algebraic closedness is required in precisely the global product and
zero-sum section, through N43's coordinate product theorem. Finite
support construction and exponent identities themselves do not add that
assumption. Finite supersets may contain arbitrary extra points; the
zero-sum theorem does not require that a common enclosure equal one
function's exact support.

## Exponent normalization and degenerate cases

The exponent is recovered from the existing valuation on field units
using `Units.map` and `WithZero.unitsWithZeroEquiv`. Its exponential
identity is proved from the actual value, and injectivity gives the
equality and order equivalences. Positive exponents mean poles. The
multiplication, division and natural-power laws have the correct signs
and retain the necessary nonzero premises. Natural exponent zero is
covered by the field power laws.

The total conventions at the zero function are explicitly zero exponent
and empty support. Every theorem interpreting an exponent as an actual
value, interpreting support membership, or proving a global product or
zero sum requires the function to be nonzero. Thus these bookkeeping
conventions do not assert that the zero function has unit value. The
special case of the function one is proved separately. No unproved
claim about all constants is needed by either downstream consumer.

The actual product-to-integer-sum conversion applies N44's existing
finite valuation law to the proved pointwise exponential identities and
the proved product-one equality. It introduces no alternate order
function or assumed sum-zero axiom.

## Qualification and boundaries

The complete preserved repair diff contains only the two dependent-if
zero-case simplifications and exposure of the finite union before its
product rewrite. No statement, definition, nonzero premise, geometric
guard, import or requested audit changed. The final source has no
placeholder, new axiom, native evaluation or resource-limit override;
all final answers use only the permitted foundational axioms.

This review establishes N46's actual finite support, product formula,
integer exponent laws and finite-enclosure zero sums. Coordinate support
cardinality, cofactor height, spread, FEI and the higher-summand endpoint
have separate sources and reviews. N46 belongs to the continuation under
PR #370 and is outside its initial N12–N40 hosted source snapshot.
