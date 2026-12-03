# N29 Frobenius degree and derivation constants: instance gate

Parent PR #365. The proof worker owns
`formal/ICFallDegrees/GrowthEllipticFrobenius.lean`, this evidence directory
and sole Lean/Lake execution. N28 is authored separately and retains
priority in the serialized compiler queue. This gate precedes N29 edits.

## Exact final target

For a prime p>2, arbitrary a,b in **ZMod p**, and the already-constructed
standard field `F=(shortCurve a b).FunctionField`, define

    Fp = (FiniteField.frobeniusAlgHom (ZMod p) F).fieldRange.

Prove `Module.finrank Fp F = p`. Then for every nonzero
`D : Derivation (ZMod p) F F`, prove

    D z=0  iff  z belongs to Fp  iff  z is a p-th power in F.

The actual degree premise is proved, not assumed. N28's concrete
normalizedDerivation with Dx=1 discharges the one needed non-Frobenius
generator fact. No nonsingularity or genus premise is needed for this
purely field-theoretic statement in odd characteristic.

## Crucial finite-base distinction

Pinned `FiniteField.frobeniusAlgHom K F` is the **card(K)-power** map.
For K=ZMod p its exponent is exactly p, as required. For a finite
extension K of size p^r it would instead define the p^r-power range and
have a different degree. No arbitrary-perfect-finite-base claim is made
with that map. Generic intermediate adapters may state their base-field
and Frobenius exponent explicitly; the concrete endpoint stays ZMod p.

## Six-field gate

1. **Structure above:** existing standard Weierstrass function field,
   IntermediateField, finite-field Frobenius algebra homomorphism,
   polynomial minimal polynomial, finite-dimensional extension tower and
   the actual derivation's zero set.
2. **Named laws reused:** `CoordinateRing.exists_smul_basis_eq`;
   `IsFractionRing.div_surjective`; IntermediateField adjoining and
   closure laws; N27 constants_eq_algebraMap; `Derivation.leibniz_pow`,
   `leibniz_inv`; N28 `normalizedDerivation_X`;
   `X_pow_sub_C_irreducible_of_prime`;
   `minpoly.eq_of_irreducible_of_monic`; `IntermediateField.adjoin.finrank`
   and finite-dimensionality; tower finrank, prime divisor dichotomy and
   `IntermediateField.finrank_eq_one_iff`.
3. **Instance:** every coordinate-ring element has the named basis form
   f(x)+g(x)y, and every field element is a ratio of two such elements.
   For odd p=2n+1, `y=y^p/(y²)^n` when y≠0, with y=0 handled separately;
   `y²=x³+a*x+b` therefore lies in Fp(x). Thus F=Fp(x) without comparing
   it to a different function-field presentation. All p-th powers are in
   Fp and are annihilated by every base derivation.
4. **Assembly:** qualify generic Frobenius membership/derivation laws and
   standard x,y generation first. The concrete degree proof waits for
   N28's importable Dx=1 result. Prove X^p-C(x^p) irreducible over Fp,
   obtain degree p from the existing simple-adjoin law, then prove the
   actual derivative-zero intermediate field equals Fp. Final receipts
   will bind source, dependencies and all audits only after the concrete
   assumptions have been discharged.
5. **Missing obligations only:** the standard coordinate/fraction-ring
   generation adapter, odd-power y reconstruction, Frobenius range
   membership and no-root instantiation, and prime-degree closure
   arithmetic. No p-basis library, general transcendence-degree theorem,
   Frobenius degree-cancellation law, or unproved standard-versus-
   AdjoinRoot isomorphism is introduced.
6. **Inheritance:** nonzero Dx comes from N28's constructed derivation.
   Minimal-polynomial irreducibility is a named Mathlib prime-binomial
   theorem. Extension degree is the named simple-adjoin theorem.
   Derivation constants form an explicitly defined intermediate field by
   Leibniz and inverse differentiation; its equality with Fp follows
   from the proved prime degree and D≠0. Kernel equality is a conclusion,
   never a supplied typeclass, structure field or additional axiom.

## Proof chain and fidelity

| Obligation | Exact source/hypotheses | Initial status |
| --- | --- | --- |
| Frobenius range is p-th powers | K=ZMod p, same actual F | pending |
| Every derivation kills p-th powers | Leibniz and characteristic p | pending |
| F=K(x,y) | named standard coordinate basis and fraction representation | pending |
| F=Fp(x) | odd p and actual y² cubic equation | pending |
| x not in Fp | N28's actual Dx=1 | awaiting N28 |
| Degree exactly p | named irreducible prime-binomial/adjoin laws | pending |
| Actual kernel equals Fp | D≠0 and proved prime degree | pending |
| Wronskian, height, circuit spread and FEI | no new claim | open |

The source may be compiled in intermediate stages while N28 is authored.
Such helper probes do not qualify the final actual-field degree or kernel
endpoint. No resource-limit overrides, placeholders or new axioms are
permitted. Independent review must check the coefficient field is the
p-th-power range, the standard field generation is proved, and D≠0 is
used only where kernel equality actually requires it.
