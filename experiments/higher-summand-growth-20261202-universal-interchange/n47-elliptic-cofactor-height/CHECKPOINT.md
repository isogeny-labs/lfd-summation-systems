# N47: actual normalized-monomial cofactor height

## Qualified analytic endpoint

Let K be algebraically closed, W = shortCurve a b have nonzero
discriminant, and 2 != 0 in K. Let Y^2 = cubic a b t with Y != 0 and
t != 0. Work in the existing actual standard field W.FunctionField,
with N28's unscaled derivation and the literal N27 coordinates
xi = (fieldX, companionX).

For an n-term monomial family f_j = mono(xi,e_j), replacement monomial
g = mono(xi,e_new), and actual function-field coefficients c_j, assume

- delta(c_j) = 0 for every j;
- the selected coefficient c_i is nonzero;
- g = sum_j c_j*f_j;
- the ordinary base Wronskian determinant is nonzero.

Then the source proves the exact actual-point bound

    |valueExponent(infinity,c_i*f_i/g)|
      + |valueExponent((t,Y),c_i*f_i/g)|
      <= 12 * rowBudget(n)
      = 6 * (n:Z) * ((n:Z)-1).

The selected finite point is N43's pointOfSquare a b hDelta t Y hR.
The coefficient remains in the ratio. There is no coefficient support
or valuation-unit assumption. Monomial nonvanishing is proved from
N27's actual coordinate nonzero laws. The base Wronskian premise is an
algebraic input that N48 discharges with N34/N35; this endpoint does not
postulate a height, support-cardinality or product-formula conclusion.

## Exact-source qualification

- Source: formal/ICFallDegrees/GrowthEllipticCofactorHeight.lean.
- SHA256: 82b46d3c01b869ec16241f11888ddd1460fa695773f24960259abb53fd2b5ac8.
- Git blob: 77d661da7360b49c316b1006a57733e0aeef826f.
- Lean 4.19.0; Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
- Final focused -o compile: exit 0, 16.062 seconds.
- Eleven exact selected audits; no warnings or errors. Every axiom
  list is restricted to propext, Classical.choice and Quot.sound.
- Importable olean produced. summary.json binds exact source, direct
  imports, manifest, command, compiler and log.
- No placeholders, additional axioms, native_decide or limit overrides.

## Actual-instance proof chain

1. N38's point-local derivation image together with N39's actual
   Integers witness gives regularity at each unified finite valuation.
   No local-ring replacement or abstract regularity premise is added.
2. At each finite point, N39 supplies the actual normalized uniformizer:
   y at a branch, x minus the point's abscissa elsewhere. N41 then gives
   the common bound exp(rowBudget). Infinity uses N31/N41's separately
   proved estimate for the same unscaled derivation. The finite-unit
   determinant estimate also follows directly from N41.
3. The common support S is N45's actual pairSupport, the union of the
   exact nonunit supports of the two coordinates. Its cardinality is
   proved at most six. Infinity and the selected target both belong to
   S. Outside S both monomial families have value one, and the actual
   finite-unit determinant bound gives value at most one.
4. Define B as the original normalized determinant and A as the
   normalized determinant with column i replaced by g. N32 proves B
   nonzero from the base Wronskian and monomial nonzero facts. Its exact
   update identity A = (c_i*f_i/g)*B proves A nonzero from c_i != 0.
5. The finite summation enclosure T is the union of the exact supports
   of A and B with S. N46's actual fraction product formula gives zero
   sums of both exponent families on T. Adding determinant supports to
   T does not enlarge the common pole budget: that budget is still
   rowBudget on S and zero everywhere else.
6. N44's two-distinct-index finite-sum theorem bounds the two exponent
   differences by 2*card(S)*rowBudget. The selected points are distinct
   by the actual Point.some_ne_zero law. Nonnegative rowBudget and
   card(S)<=6 give the bound 12*rowBudget.
7. N44's direct N32 cofactor adapter identifies each exponent difference
   with the exponent of the exact coefficient-scaled ratio c_i*f_i/g.
   The existing finite Gauss sum gives 2*rowBudget=n*(n-1), yielding the
   stated quadratic constant with no natural-subtraction ambiguity.

Both matrices use unscaled monomials. This is the actual normalization
in N32, so coefficients may have poles without enlarging the coordinate
support. Their effect is retained in the ratio's exponent. No
coefficient is treated as a valuation unit merely because its derivative
vanishes.

## Probe history and source custody

The first local stage passed eight audits, then the common-support
adapter passed a ninth. Both exact stage sources and logs are preserved.
The first complete global attempt passed all eleven audits and had only
a deprecated Function.update_same alias warning. Replacing it with the
named Function.update_self theorem gave the final warning-free source;
no theorem statement or hypothesis changed. attempt-3-source.lean and
its source/log receipt retain the pre-cleanup complete candidate.

The N45 author independently checked the exact support API and the
coefficient/support assembly before full compilation; final independent
review is recorded separately against the qualified source and receipt.

## Remaining boundary

This closes the actual algebraically closed standard-field analytic
replacement-height theorem. Original prime-field Frobenius coefficients,
Wronskian transport from original independence, circuit extraction,
spread, FEI and the final source-growth assembly are N48 and subsequent
consumers. The analytic theorem assumes none of those conclusions and
does not claim they are already discharged. Tracking PR #370.
