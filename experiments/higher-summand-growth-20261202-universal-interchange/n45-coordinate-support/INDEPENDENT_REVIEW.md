# Independent review: actual coordinate poles and support count

Reviewer: `/root/interchange_review`, independent of the N45 source author and sole compiler owner. **Disposition: pass for the exact actual-field support theorems.** This review used no Lean execution, source mutation, or scientific control run.

## Source and final qualification

- Source: `formal/ICFallDegrees/GrowthEllipticCoordinateSupport.lean`.
- Source SHA256: `dacd643bb14be89daee3313293bd5b010f4ddfde098e489dd0edd2a8c19d1d87`.
- Source Git blob: `62c980de68900c939d08655f8f1a69e2571acce5`.
- Compile-log SHA256: `f77ba6f442d2acc5f1ae893907f989dc6dc0eb9e1acd63b1bc8d2305c28edaaf`.
- Exact command: `lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticCoordinateSupport.olean ICFallDegrees/GrowthEllipticCoordinateSupport.lean`.
- Result: exit 0 in 23.845 seconds; 26 distinct printed declarations; no warnings or errors.
- Lean 4.19.0, commit `6caaee842e94`; pinned Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

I read the complete final source, six-field gate, support-count extension plan and final log. The recomputed source/blob/log/manifest hashes and exact three direct project-import hashes match the receipt. The source and log contain exactly the 26 names and permitted axiom lists recorded in the summary. No placeholder, new axiom, native evaluation or resource-limit override occurs. The companion receipt pins the two plans and final evidence. The N46 dependency is the actual qualified fraction/product implementation; this review does not replace its separate author-independent review.

## Literal source and opposite-point cancellation

The two coordinates are exactly N27's `HigherSummandFunctionField.coordinates`: the actual field x and the literal secant companion z. The source does not replace them with a geometrically equivalent coordinate or assume a group-law description. Its coordinate-ring constant term, parameter and numerator are explicitly mapped to the corresponding field expressions.

Let N+ be the displayed secant numerator with target ordinate Y and N− the same expression with −Y. The existing discriminant identity and the two literal curve equations give N+N−=(x−t)²C. The source cancels (x−t)² in the actual field using `fieldX_ne_constant`; it does not invert that parameter in a local ring at a point above t. Thus zN−=C holds in the actual function field.

At the opposite point (t,−Y), N− has residue 4Y². The source proves this residue nonzero using exactly 2≠0 and Y≠0, so N− is an actual local valuation unit. The coordinate element C is integral there by N42. Taking valuations of zN−=C proves V(z)≤1 at the opposite point. This handles the essential cancellation point where the displayed denominator alone would give the wrong pole conclusion. Neither division by a zero local parameter nor an unstated numerator-order assertion is used.

Away from the abscissa t, x−t is a unit by its nonzero residue. The coordinate numerator is integral, so z is regular. At a finite point with abscissa t, equality of squared ordinates leaves precisely Y or −Y; excluding the target leaves the already treated opposite point. Branch points elsewhere are included through the unified finite coordinate-integrality law. The separate value-one theorem correctly retains nonzero numerator residue: regularity away from the target does not exclude zeros.

## Exact poles and parameter guards

The actual infinity value of x is exp(2), and x is regular at every finite point. The companion has exp(2) at the actual point `pointOfSquare a b hΔ t Y hR`, by the existing target valuation and its N39 identification. Its infinity value is one when t≠0, and all other actual points are regular by the preceding argument. The source also proves x has value one at the target when t≠0.

The global discriminant hypothesis supplies nonsingularity of the actual square-equation target, and 2≠0 plus Y≠0 supplies the nonbranch target guard. The condition t≠0 is preserved where the companion infinity unit value or its named nonvanishing theorem is used. No characteristic-zero or characteristic-three exclusion is silently added. The general local cancellation statements retain only their actual local conditions. The theorem does not assert the same target-pole conclusion at Y=0 or the same infinity-unit conclusion at t=0.

## Exact support and multiplicity count

`pairSupport` is the union of N46's exact finite nonunit supports for x and z. It is not the larger coordinate norm-root enclosure or a denominator-zero set. That distinction matters because cancellation points must not be counted as support unless the actual resulting value differs from one.

The generic integer lemma erases a chosen pole p from a finite set S with exponent sum zero. Every remaining exponent is nonpositive by regularity and nonzero by exact support membership, hence at most −1. Its sum is −d because the pole exponent is d. Therefore card(S.erase p)≤d and card S≤d+1. This argument retains multiplicities in the integer sum while bounding the number of distinct support points. It covers an empty erased set; a zero pole order is simply incompatible with the nonzero-exponent membership premises, so no hidden positivity assumption is needed.

The actual consumer obtains the zero sum from N46's proved fraction product formula, then translates its exact exp(2) pole and regularity inequalities using the actual exponent identities. It does not accept an unproved global product law as a geometric premise. Both coordinate supports therefore have cardinality at most three. `Finset.card_union_le` gives at most six for their union, allowing overlap and repeated zeros.

Algebraic closure appears exactly at these product/count endpoints. The source does not transplant an unweighted rational-point product formula to a nonclosed constant field. Infinity belongs to the pair support because x has exponent two; the target belongs because z has exponent two. Outside the union, the source proves value one for each of the literal N27 coordinates, by the exact support iff and their proved nonvanishing. Coefficient poles of a later circuit are not included in this coordinate support; their separate normalized-matrix cancellation belongs to N41.

## Boundary

N45 proves the actual coordinate support bound and complete pole regularity needed by the next height consumer. It does not itself prove a Wronskian/cofactor height inequality, circuit spread, FEI or the final Higher Summand Growth theorem. Earlier frozen source and evidence were left unchanged.
