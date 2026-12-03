# N26 order-two target transport: instance gate

Parent PR #365. The proof worker owns
`formal/N26OrderTwoTargetTransport.lean`, this evidence directory and sole
Lean/Lake execution. This gate precedes source edits. N25 is frozen and
has already been handed to independent review.

## Exact endpoints

Over any field K, for `y²=t³+a*t−1−a` and t≠1, set

    t'=(t+a+2)/(t−1),    y'=−(a+3)*y/(t−1)^2.

Prove `y'²=t'³+a*t'−1−a`. The curve identity requires no nonzero a+3 or y.
Separately, from a+3≠0, y≠0 and t+a+2≠0, prove t'≠0, t'≠1 and y'≠0.
The prime-field specialization uses a=0, p>5, y≠0, t≠1 and t≠−2,
exactly the guards supplied by N25. Its ordinate is `−3*y/(t−1)^2`.

## Six-field gate

1. **Structure above:** Field and the existing rational companion map
   `GrowthRationalCoordinates.rationalZ`. The finite specialization is
   ZMod p with Fact p.Prime. No point/group or new curve structure.
2. **Named laws reused:** `rationalZ_ne_zero` and
   `GrowthRationalMobius.rationalZ_ne_one`; the already-defined rationalZ
   expression; field denominator cancellation, `div_ne_zero`,
   `mul_ne_zero`, `pow_ne_zero`; ZMod cast divisibility for 3≠0.
   The existing rationalZ_sub_one and involutive laws were inspected and
   need not be reproved or added as redundant declarations.
3. **Instance:** N21/N23 use numerator t+a+2; rationalZ uses t+2+a.
   A single commutative-addition bridge identifies these literally. The
   only new mathematical identity is the ordinate transformation on the
   same family `E_a:y²=x³+a*x−1−a`.
4. **Assembly:** prove the numerator-order bridge, denominator-cleared
   curve identity, inherited abscissa/nonzero-ordinate guards and the
   p>5 specialization. Print all four declarations and bind source/imports
   and compiler output in an exact-source receipt. Independent review
   checks signs, denominator powers and degeneracy hypotheses.
5. **Missing obligations only:** the ordinate curve identity and the
   prime-field nonzero scalar instance. There is no new Möbius map,
   inverse law, field/curve construction, valuation or spread proof.
6. **Inheritance:** abscissa exclusions come directly from the existing
   rational-coordinate laws. The ordinate is nonzero by its explicit
   factors. N25 supplies every E0 target guard and implies p>5 from its
   strict +5 bound. Both parity targets therefore lie on the same E0
   equation with nonzero abscissa and ordinate, without assuming a
   geometric group-law correspondence.

## Fidelity and boundary

| Obligation | Exact hypotheses | Initial status |
| --- | --- | --- |
| Source target / rationalZ bridge | Field; same a,t | kernel checked |
| Generic E_a equation | t≠1 and original curve equation | kernel checked |
| Transformed coordinate guards | a+3≠0, y≠0, numerator≠0 | kernel checked |
| E0 prime-field instance | prime p>5, N25 target guards | kernel checked |
| Elliptic group-law identification | not claimed | separate |
| Standard function-field data and FEI | not claimed | separate |

The generic curve identity remains valid at a+3=0; only the guard theorem
excludes that degeneracy. No division by two or three is used in the
identity. The source/normalization and prime-supply theorems remain frozen.
