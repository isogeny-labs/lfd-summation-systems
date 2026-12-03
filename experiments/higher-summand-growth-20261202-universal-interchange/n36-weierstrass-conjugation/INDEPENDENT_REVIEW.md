# Independent review: N36 actual Weierstrass conjugation

## Verdict and exact source

**Pass for the stated coordinate-ring and function-field algebra.** I independently read the full qualified source and the gate, then verified the source-bound final receipt without running Lean. The source is `formal/ICFallDegrees/WeierstrassConjugation.lean`, SHA256 `935864f0f0b494fa0d05b68ce861025633aeb16530d365a82bbbb463eafa2ecb`, Git blob `fbdf500ad75e81f20e2c7a2bb074b9f57395eb15`. The final command exited zero in 7.797 seconds with exactly sixteen permitted axiom lists. Source, log, direct imports and dependency hashes, manifest, command, printed names, and axiom maps match.

## Semantic checks

The map uses the existing affine negation polynomial, whose action on y is `-y-a₁x-a₃`. It fixes the coefficient ring K[X]. Both required polynomial identities are established before the quotient map is constructed: substitution preserves the Weierstrass relation, and applying the negation polynomial twice returns the outer polynomial variable. Thus `AdjoinRoot.liftHom` is applied to a proved root of the actual defining polynomial. It does not define an unrelated quadratic model.

On every representative P, the map is the actual class of `P.comp negPolynomial`. Surjectivity of the existing quotient map reduces involutivity to composition associativity and the double-substitution identity. Injectivity is a consequence of this proved involution, not an extra assumption. All affine Weierstrass coefficients are retained; there is no division by two and no restriction to short curves or nonsingular curves.

The basis identity leaves the two coefficient polynomials unchanged and sends only y to the negation-polynomial class. For u=P+Qy, the product `u*σ(u)` is identified directly with the existing `CoordinateRing.coe_norm_smul_basis` expression. The result is the embedded actual `Algebra.norm K[X] u`. No replacement norm or fresh norm determinant is introduced. The orientation of the product is immaterial in the commutative coordinate ring, and the coefficient signs match the existing general Weierstrass formula.

Point evaluation has the correct direction: evaluating σ(u) at (t,Y) equals evaluating u at `(t,W.negY t Y)`. The opposite-point equation is supplied by the existing `equation_neg` law, with the original equation retained explicitly. No nonsingularity or distinct-point hypothesis is needed for this algebraic equality.

The field conjugation is exactly the fraction-field lift of the injective coordinate conjugation followed by the existing coordinate embedding. Its agreement on all coordinate images is proved. Actual fraction surjectivity and the coordinate involution then prove involutivity on the entire standard function field. The polynomial subring, x, and base constants are fixed; y has precisely the existing negation-polynomial image. The final norm identity concerns fractions of coordinate elements and the existing coordinate norms. It uses ring-hom division and the product identity and is valid even for a zero denominator under total field division. It is not advertised as a newly constructed field-norm map.

## Scope and remaining interface

These laws are characteristic-free and include zero elements and singular members. At a short-curve branch point the involution can fix the point; the source makes no assertion that every fiber has two distinct points. Conjugation of localized point rings, transport of normalized valuations, norm-fiber order identities, finite support, and the global product formula are still separate. A ring-equivalence structure can later be packaged from the already proved involution, but no local valuation correspondence follows merely from the field endomorphism.

This accepts the exact algebra and its local kernel qualification. It makes no new height, circuit spread, FEI, or hosted-build claim.
