# N35 qualified checkpoint: actual elliptic base change

## Qualified result

N35 constructs the actual coefficient-field map between the standard
short-curve coordinate rings and fraction fields, proves that it commutes
with the existing unscaled tangent derivations, and transports already
proved nonzero Wronskians. The exact source is
`formal/ICFallDegrees/GrowthEllipticBaseChange.lean`, SHA256
`5f8e186bc6f4c98f552afdd8d5979f36a6cee2c552b31ee4e6acc0fb80e4025e`, Git blob `c62c3c05f57f0a34ade5b56b7ed937e8177056d3`.

The final importable command was executed by `/root/interchange_proof` in
`formal/`:

```text
lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticBaseChange.olean ICFallDegrees/GrowthEllipticBaseChange.lean
```

It exited zero in 13.402 seconds. Exactly eighteen printed
axiom answers match the source declarations, all restricted to propext,
Classical.choice and Quot.sound. The final log has no warnings or errors.
Lean is 4.19.0, commit 6caaee842e94; Mathlib is pinned at
c44e0c8ee63ca166450922a373c7409c5d26b00b. The author independently checked
the receipt's source/blob/log/manifest/import bindings, not by rerunning
Lean. Root owns the independent semantic review, recorded separately.

## Source-faithful construction

For fields K,L and a ring hom f:K→L, the actual quotient map is Mathlib's
`CoordinateRing.map`. An explicit equality transport only identifies the
mapped short-curve tuple with `shortCurve (f a) (f b)`. Representative and
scalar-map computation laws are inherited by eliminating that equality.
Coordinate-map injectivity is inherited from the existing theorem and the
injectivity of a field ring hom.

The field map Φ is `IsFractionRing.lift` applied to the composition of this
quotient map and the actual target coordinate embedding. Its agreement on
every coordinate image is proved. In particular,

```text
Φ(x)=x',  Φ(y)=y',  Φ(c)=f(c).
```

The literal secant expression and the exact N27 coordinate monomials map
to the corresponding expressions with coefficient parameters f(a), f(b),
f(t), f(Y). These map identities require no target nonzero, characteristic,
or discriminant guards: they concern total rational expressions.

The actual coordinate derivations commute with the map by the qualified
N31 basis formula and polynomial derivative-map naturality. N28's exact
fraction-extension computation and the quotient rule extend this to all
fractions:

```text
δ'(Φ z)=Φ(δ z).
```

This is a proof about the actual unscaled δ on both standard fields; it
is not an assumed differential-field structure. It is valid in all
characteristics, including zero elements and singular short-curve members.

Induction transports every derivative iterate. The target N30 derivative
matrix is the entrywise image of the source matrix. The existing
`RingHom.map_det` gives exact determinant transport, and Φ's injectivity
preserves a determinant already known to be nonzero.

## Original-field independence remains the input

For a prime p>2, N34 first proves nonvanishing of the source δ-Wronskian
from independence over the proved original Frobenius subfield F^p. N35
then transports that nonzero element through Φ. Its monomial endpoint
states the target determinant using the exact mapped N27 monomials and
retains the independence hypothesis over the original field F^p.

The module does not assert independence over the larger target Frobenius
subfield (F')^p. It permits a later choice L=AlgebraicClosure(K), while the
target remains the standard curve field L(E). It never replaces F by an
algebraic closure of F. Original pth-power coefficient witnesses can be
mapped by the ring-hom power law; no new constant-field characterization
in the target is supplied or needed by these endpoints.

## Diagnostics and source custody

The gate and gate receipt predate the source. The exact first and second
candidate sources, failure logs, and source/log receipts are retained.
`CANDIDATE_REPAIRS.md` explains the elaboration repairs;
`candidate-repairs.diff` is the complete first-to-final source diff and
`candidate-repairs-receipt.json` binds the chain. The repairs isolate two
generic-field rewrite helpers, preserve the whole coordinate-basis
expression until N31 applies, simplify a Fin branch, expose the intended
p>2 section premise using `include hp`, and normalize f(2), f(3). No limit
was raised, mathematical guard removed, or earlier source modified.

Direct project dependencies are the qualified N31 infinity/basis module
and N34 actual-field Wronskian module. Their exact hashes and the manifest
are recorded in the final compiler receipt and checked again in the
checkpoint receipt. Their independent reviews remain separate frozen
artifacts.

## Remaining boundary

N35 establishes coefficient-field and differential compatibility, not
valuation-base-change equivalence, local or global divisor theory,
finite-support sums, a product formula, a common pole divisor, height,
circuit spread, FEI, or the final higher-summand theorem. Those later
arguments may compute directly in the target standard curve field and
use its own already constructed valuations. This local qualification and
author checkpoint do not claim a whole-project or hosted CI replay.
