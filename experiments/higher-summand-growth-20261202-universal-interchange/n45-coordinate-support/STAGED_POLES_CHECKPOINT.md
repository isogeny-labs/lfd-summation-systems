# N45 qualified local-pole stage

This checkpoint binds the archived staged source `attempt-2-source.lean`,
SHA256 `80de2055da9a519ff5bfad3863a733492e5a46f518da28143c723034a9445ffc`,
git blob `d021a2c5db015d6ba4c8e66bbcb58897ddf931a5`. It does not identify
the evolving final support candidate as already qualified. The sole
compiler owner `/root/interchange_proof` reported exit zero and all
eighteen exact audits with permitted foundational axioms and no warnings
or errors. The stage log SHA256 is
`123372091451ef0c94125d82c8d9f7cd870bbdc2c0d2323a871cd2f6c32ce8bf`.
Its source/log/exit receipt is `attempt-2-source-receipt.json`.

## Actual qualified statements

The source keeps the literal standard short-curve coordinate ring and
function field. It proves the numerator product identity directly from
the existing discriminant identity, the two curve equations, and field
arithmetic. The secant denominator is globally nonzero because the actual
field coordinate x is not a scalar constant. Cancelling this denominator
in the function field proves

```text
companionX(a,b,t,Y) * image(coordinateNumerator(a,b,t,-Y))
  = image(coordinateCompanionConstant(a,b,t)).
```

The constant coefficient and both numerators are actual displayed
coordinate-ring elements. Their map identities bind them to the literal
secant formula. At an arbitrary finite point whose abscissa differs from
t, the denominator x−t has value one by actual point evaluation, and
the numerator is regular by N42. This gives regularity of the quotient;
the stronger value-one theorem retains a nonzero numerator residue.

At the opposite point (t,−Y), the second numerator has residue 4Y².
Precisely 2≠0 and Y≠0 make that residue nonzero. Its value is therefore
one, and taking valuations of the displayed cancellation identity gives
value at most one for the companion. No denominator is inverted in the
opposite-point local ring. Equality of ordinate squares proves that every
finite point above t is the target or its opposite; all other points are
therefore covered, including branch points elsewhere.

On N43's actual Point-indexed valuation family the source proves:

* x has value at most one at every point other than infinity;
* x has exact value exp(2) at infinity;
* the companion has value at most one at every point other than its
  literal target R, using t≠0 for the infinity case;
* the companion has exact value exp(2) at R;
* the companion has value one at infinity when t≠0;
* x has value one at R when t≠0.

The actual target is `pointOfSquare a b hDelta t Y hR`; it is not an
abstract distinguished valuation. The generic local statements need no
algebraic closure; the global wrappers retain the stated nonzero
discriminant and target guards. They do not assert that the companion is
a unit at all non-target points, since it may have zeros there.

## Diagnostics and remaining scope

The first candidate already qualified every new cancellation, pole, and
regularity statement. Its sole error was an implicit proof metavariable
in the auxiliary residue-unit rewrite: `pointEval_coordinateNumerator`
needed its existing `hns` argument explicitly. The one-line repair changed
no declaration statement, hypothesis, algebraic expression, or target.
The first source/log/receipt remains preserved.

No final olean qualification was requested for this stage. The current
authoring continues with the finite-integer support-cardinality adapter
and will consume N46's proved actual fraction support, product formula,
and exponents. The eventual card≤6 assertion is not part of this staged
checkpoint. Global differential height, circuit spread, FEI, and final
higher-summand growth remain separate downstream results. N41 and all
earlier sources remain unchanged.
