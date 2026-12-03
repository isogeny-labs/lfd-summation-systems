# N38: the actual derivation preserves finite point local rings

Status: six-field gate and pinned API plan, written before formal edits.
Parent PR #365. Source owner `/root/runtime_restore`; every Lean/Lake window
is queued through the sole execution owner `/root/interchange_proof`.
Proposed source: `formal/ICFallDegrees/GrowthEllipticDerivationLocal.lean`.
All preceding modules remain frozen.

## Exact target and carrier

For a field K, let W=`GrowthNonTorsionInfinitySecant.shortCurve a b`,
A=`W.CoordinateRing`, F=`W.FunctionField`, and let δ be N28's actual unscaled
`fieldDerivation a b`. For every actual affine point (t,Y) on W, use the
existing

```text
PointLocalRing W t Y hR
  = Localization.AtPrime (targetIdeal W t Y hR).
```

First prove that δ preserves the image of this actual local ring in F.
This statement requires neither nonsingularity nor a DVR premise.

At the nonbranch points covered by the existing `pointLocal_dvr`, and at
the branch points covered by N37's `branchLocal_dvr`, identify the actual
adic valuation's ≤1 set with that local-ring image. Conclude

```text
V f ≤ 1 → V (δ f) ≤ 1.
```

Apply the qualified N33 laws, as stated, using x−t as the existing nonbranch
uniformizer and y as N37's branch uniformizer. The target consumers include

```text
V(δ f) ≤ ofAdd 1 * V f
V(δ^[n] f / f) ≤ ofAdd n
V f = 1 → V(δ^[n] f / f) ≤ 1.
```

All functions, local rings, valuations, derivations, and uniformizers are
the actual standard-field objects. The proof does not assume a differential
field or regularity predicate for this curve instance.

## Six-field gate

| Field | Concrete assembly |
| --- | --- |
| **1. Structure above** | Existing localization images, K-derivations extended to the actual fraction field, valuation integers, local Dedekind/DVR adic valuations, and N33's generic local differential estimates. |
| **2. Existing theorem used as stated** | `IsLocalization.mk'_surjective`, `mk'_eq_algebraMap_mk'_of_submonoid_le`, `IsFractionRing.mk'_eq_div`, N28 `extendToFractionField_algebraMap`, `Derivation.leibniz_div`; `HeightOneSpectrum.mem_integers_of_valuation_le_one`, `HeightOneSpectrum.isMaximal`, `IsLocalRing.eq_maximalIdeal`, `HeightOneSpectrum.valuation_le_one`; the existing target DVR/valuation/uniformizer laws, N37 branch counterparts, and N33 `derivation_le`, `normalized_iterate_le`, `normalized_iterate_le_one`. |
| **3. Object/predicate/morphism** | Actual A→B→F localization algebra maps, with B the actual point-local ring. Regularity means only preservation of the image of B and therefore of the actual valuation's ≤1 set. The actual tangent derivation remains N28's unscaled δ. |
| **4. Assembly probe** | Qualify the generic localization image computation and local-adic valuation integer identification first. Then specialize to the existing nonbranch point ring/valuation. After N37 is importable, specialize the same laws to its branch ring/valuation and apply N33 with the exact uniformizers. |
| **5. Missing components only** | A generic fraction-extension/localization image adapter; a generic local-Dedekind adic valuation integers adapter; standard-field point specializations and direct N33 applications. No alternate coordinate ring or assumed regularity field is introduced. |
| **6. Inheritance** | Localization closure comes from an explicit numerator and squared denominator in the existing ring. Valuation-ring equality comes from pinned Dedekind valuation integrality plus local uniqueness of the maximal ideal. The discrete differential estimates are inherited verbatim from N33 after their regularity premise is discharged for the concrete δ. |

## 1. Generic localization preservation, with an explicit witness

Let K,A be commutative rings, F a field and fraction ring of A, with the
existing K→A→F scalar tower. Let B be an A-algebra localization at a
submonoid M contained in A's non-zero-divisors, and let A→B→F be the actual
compatible algebra tower. For `d : Derivation K A A`, take precisely
`extendToFractionField d` from N28.

For any z in B, the pinned localization representation gives a in A and
s in M with `z=mk' B a s`. Its image in F is a/s by
`mk'_eq_algebraMap_mk'_of_submonoid_le` and `IsFractionRing.mk'_eq_div`.
The derivative is the image of the concrete B element

```text
mk' B (s*d(a)-a*d(s)) (s^2).
```

This is a valid localization denominator because s² belongs to M. The
identity follows from the ordinary quotient rule and N28's exact
algebra-map computation, then ring arithmetic. No new derivation on B,
choice of alternate fraction field, or extension uniqueness assumption is
needed.

In particular, this preserves every prime-localization image. **It does
not assert that the prime ideal or maximal ideal is stable under δ.** Such
stability would be false in the intended nonbranch example, where δ(x−t)
can be a unit. Only the local ring is preserved, which is exactly N33's
required regularity premise after the valuation-ring identification.

## 2. The actual local adic valuation has the given local ring as integers

For a local Dedekind domain B, its fraction field F, and any actual
`p : IsDedekindDomain.HeightOneSpectrum B`, prove

```text
(p.valuation F).Integers B.
```

The injective map is the existing fraction map. Every element of B has
valuation at most one by `p.valuation_le_one`. For the converse, every
height-one prime of B is maximal by the pinned Dedekind API, and every
maximal ideal equals `IsLocalRing.maximalIdeal B`. Thus all height-one
primes equal p. The existing
`HeightOneSpectrum.mem_integers_of_valuation_le_one` applies to all of them
and places the given field element in `(algebraMap B F).range`.

This is an exact image/valuation-integers theorem for the actual adic
valuation. It does not replace that valuation with a merely equivalent
abstract value group or assume a valuation-ring identification.

A small generic adapter then combines `Valuation.Integers.exists_of_le_one`,
image preservation, and `Valuation.Integers.map_le_one` to prove
valuation-ring preservation for the concrete fraction derivation.

## 3. Existing nonbranch point instance

Use the existing `PointLocalRing`, `pointLocal_dvr`, and `targetValuation`
from `GrowthNonTorsionTargetLocal` and `GrowthNonTorsionTargetValuation`.
Their explicit premises remain:

```text
hR  : W.Equation t Y
hns : W.Nonsingular t Y
hY  : Y ≠ W.negY t Y.
```

The target valuation is already defined as the maximal height-one adic
valuation of that very local ring on W.FunctionField. The generic integer
identification and image-preservation theorem therefore discharge its
regularity premise. The exact existing theorem
`targetValuation_parameter` supplies

```text
V(fieldX W-constants W t) = ofAdd (-1).
```

Pass this actual uniformizer and the proved regularity law to N33. No
characteristic-zero, global discriminant, or global divisor premise is
added to these conditional local statements.

## 4. N37 branch point instance

N37's agreed interface is in `GrowthEllipticBranchLocal`:

```text
branchEquation a b t hroot : (shortCurve a b).Equation t 0
BranchLocalRing a b t hroot
  = PointLocalRing (shortCurve a b) t 0 (branchEquation ...)
branchLocal_dvr a b t hroot hder
branchValuation a b t hroot hder.
```

Here `hroot : cubic a b t=0` and `hder : 3*t^2+a≠0`. The valuation is the
same maximal height-one adic construction on the same standard fraction
field. N37 supplies y as a uniformizer of value `ofAdd (-1)`. After its
source is qualified and importable, use the generic image and integers
adapters unchanged and feed the resulting actual regularity into N33.
No branch valuation statement is treated as proved by this gate.

## Qualification and remaining boundary

Pinned runtime: Lean 4.19.0 and Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. N28 source SHA256 is
`6a76bddf9c0423f62b7a8249cb1d6dd5b7c90fbef913625c483ada37702fb479`.
N33 is the already-qualified `formal/ICFallDegrees/DifferentialValuation.lean`.

Every formal candidate requires a focused source-bound compile, permitted
axiom audits, exact source/log/manifest/dependency receipts, and independent
review. No formal predecessor, dependency source, manifest, project
registration, or resource limit may be changed by this component.

The endpoints are local statements at actual affine points of the specified
types. N38 does not construct the complete set of closed places, account
for nonrational residue degrees, prove a product formula, identify a common
pole divisor, establish the degree-six support bound, or prove global
height, circuit spread, FEI, or the final higher-summand growth theorem.
