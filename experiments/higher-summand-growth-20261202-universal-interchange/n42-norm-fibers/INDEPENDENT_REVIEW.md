# Independent review: N42 actual coordinate norm fibers

## Verdict and exact source

**Pass for the exact local norm-fiber identities and support implication.** I independently read the complete candidate and final repaired proof sections, checked the source statement against the agreed N43 interface, and verified the final source-bound qualification without running Lean. The source is `formal/ICFallDegrees/GrowthEllipticNormFiber.lean`, SHA256 `a9ce4107d42f06de61b7c1c55c50b7b42a98350f4ea4ae6cde45f707c9e92904`, Git blob `9d4cd5cef12b0d25826a4c9c1b65fd3b92d9757e`. The final command exited zero in 9.638 seconds with eight exact permitted axiom lists. Source, log, import/dependency, manifest, command, names, and axiom maps match.

## Actual norm and opposite-point product

The source uses exactly `Algebra.norm K[X] u` for u in the existing short-curve coordinate ring and the existing embedding into its standard fraction field. Coordinate integrality follows from the actual point-local ring and N39's valuation-integers theorem. Both unified polynomial valuation formulas directly reuse N40 with the same branch/nonbranch valuations; the branch root and derivative guards are derived from the supplied nonsingular point.

The norm-product theorem first replaces the opposite-point value of u by the original-point value of its actual conjugate using N39. Valuation multiplicativity then turns the two values into the value of `u*σ(u)`, and N36 identifies this product with the embedded existing norm polynomial. The orientation of the opposite-point substitution and the inner coordinate embedding are correct. This exact norm-product identity includes u=0 and adds no global discriminant or splitting premise.

For nonzero u, the public `Algebra.norm_ne_zero_iff_of_basis` theorem on the actual two-element coordinate basis supplies norm nonvanishing. No nonzero comparison norm is assumed. N40's multiplicity theorem then applies to that actual polynomial.

## Branch multiplicity is counted once

Away from the branch locus, the polynomial x-t has ordinary order one. The product of the two opposite-point values is therefore `ofAdd(-m)`, where m is the norm polynomial's root multiplicity at t. The hypotheses retain 2≠0 and Y≠0; these are exactly the conditions later needed for the two points to be distinct.

At Y=0, the opposite point is the same point and the norm-product identity is a square. N40 assigns the embedded norm polynomial value `ofAdd(-2*m)` because x-t has branch order two. The proof cancels squares in the linearly ordered group with zero, using explicit bottom bounds for both values. It concludes that the single point value is `ofAdd(-m)`. This cancellation is in the value group, not division by two in K. It does not count the branch point twice or remove ramification from N40's polynomial value. The unified valuation family still retains its explicit 2≠0 premise.

The two multiplicity endpoints require u≠0. That exclusion is necessary because the total root-multiplicity convention for the zero norm polynomial would otherwise give value one.

## Support implication and remaining scope

If the actual norm evaluates nonzero at t, its finite-point value is one. The exact norm product and coordinate integrality give a product of two values, each at most one, equal to one. Ordered multiplication then forces the chosen point's value to be one. This argument also works at branch points and needs no separate u≠0 premise; the norm-evaluation premise already excludes the zero case. Its contrapositive correctly sends every nonunit coordinate value to a zero of the norm polynomial.

All these laws hold over an arbitrary field under their displayed local guards. They do not assume algebraic closure, choose a global point family, form finite fibers, sum root multiplicities, or assert a global product formula. N43 must supply those steps on the actual Point carrier and count each branch fiber once. The source also makes no height, cofactor, circuit spread, or FEI claim. This review accepts the exact local result and recorded qualification, not a global theorem or new replay.
