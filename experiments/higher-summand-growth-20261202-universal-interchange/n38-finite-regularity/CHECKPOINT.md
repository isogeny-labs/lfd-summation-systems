# N38 checkpoint: actual finite-point regularity qualified

Status: **local kernel qualification passed** for the exact source below.
The final compile exited zero with no warnings, all 14 selected declaration
audits contain only `propext`, `Classical.choice`, and `Quot.sound`, and an
importable olean was written. This is a local component of parent PR #365;
it supplies no global divisor, height, or circuit-spread theorem.

## Exact source and receipt

| Item | Frozen value |
| --- | --- |
| Source | `formal/ICFallDegrees/GrowthEllipticDerivationLocal.lean` |
| Namespace | `ICFallDegrees.GrowthEllipticDerivationLocal` |
| Source SHA256 | `869acbefc1edb1305baa184221a6ef3a792a2fcc80c598a9b6920fd7ba8408a4` |
| Source git blob | `220706e930a980b117fa5a85895f93c751aceb92` |
| Lean | 4.19.0, commit `6caaee842e94` |
| Mathlib | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |
| Compile log SHA256 | `3cbfcaeab2015b290b23fb5d34712f0677959b7bdabc33a713175424dc202e22` |
| Final exit / elapsed | 0 / 16.476 seconds |
| Exact selected audits | 14, no duplicates or disallowed axioms |

The final command was run by the sole execution owner `interchange_proof`
from `formal/`:

```text
lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticDerivationLocal.olean ICFallDegrees/GrowthEllipticDerivationLocal.lean
```

`summary.json` binds that command, source, all four direct project
dependencies, manifest, log, and exact audit map. The six-field gate
`PROOF_MAP.md` predates formal edits and has SHA256
`3e2507b749d7c55efe60a7f4cba6fd0265b401f288b035fb2536bccf4d63a964`.
`checkpoint-receipt.json` records read-only integrity checks of these
bindings; it is not another Lean execution or the separate independent
semantic review.

### Frozen direct project prerequisites

| Source | SHA256 |
| --- | --- |
| `GrowthEllipticDerivation.lean` (N28) | `6a76bddf9c0423f62b7a8249cb1d6dd5b7c90fbef913625c483ada37702fb479` |
| `GrowthNonTorsionTargetValuation.lean` | `8043b46e873f385022d444bef5694899d7c1a1b979e4e735dbd8254f2ec33e11` |
| `DifferentialValuation.lean` (N33) | `cc8a36e4dc8669dbf972790df7a7d9814ed39dcec522d431223dd4e358ccfdfb` |
| `GrowthEllipticBranchLocal.lean` (N37) | `9cb58c2bf5968cfd83382e03a9f5407ac345fe3cd83c00e7ffa0f1a7ae0d607e` |

All four paths are under `formal/ICFallDegrees/`.

## Concrete result

For a field K and a,b in K, let

```text
W = GrowthNonTorsionInfinitySecant.shortCurve a b
A = W.CoordinateRing
F = W.FunctionField
δ = GrowthEllipticDerivation.fieldDerivation a b.
```

For every actual affine point (t,Y) on W, the theorem
`pointLocal_derivation_image` proves that δ preserves the image in F of
the existing `PointLocalRing W t Y hR`. This algebraic statement does not
require the point to be nonsingular or the local ring to be a DVR.

For each of the two actual DVR valuation constructions below, the source
then proves its local ring is exactly the valuation's ring of integers and
derives the concrete regularity law

```text
V f ≤ 1 → V(δ f) ≤ 1.
```

The qualified N33 theorems apply directly, producing

```text
V(δ f) ≤ ofAdd 1 * V f
V(δ^[n] f / f) ≤ ofAdd n
V f = 1 → V(δ^[n] f / f) ≤ 1.
```

These use the existing multiplicative valuation convention, in which a
normalized uniformizer has value `ofAdd (-1)`. Hence the middle statement
is a local pole-order bound by n, while the last states that the normalized
derivative iterates have no pole when f is a valuation unit.

### Nonbranch valuation and exact premises

Use the existing `targetValuation W t Y hR hns hY`, with the unchanged
explicit hypotheses

```text
hR  : W.Equation t Y
hns : W.Nonsingular t Y
hY  : Y ≠ W.negY t Y.
```

The actual uniformizer is `fieldX W-constants W t`, whose value is exactly
`ofAdd (-1)` by the existing `targetValuation_parameter`. N38 does not
replace this valuation or its point-local ring.

### Branch valuation and exact premises

Use N37's actual `branchValuation a b t hroot hder`, with

```text
hroot : GrowthSecant.cubic a b t = 0
hder  : 3*t^2+a ≠ 0.
```

Its ring is the existing point localization at (t,0), through the
`BranchLocalRing` abbreviation. Its actual uniformizer is `fieldY W`,
whose value is exactly `ofAdd (-1)` by N37's `branchValuation_Y`.
No `2≠0` premise is added to these branch statements.

The zero function and n=0 are covered by the total-valued N33 laws. None
of the N38 proofs assumes characteristic zero or introduces a global
discriminant premise. The explicit point/DVR hypotheses above remain
visible; this component does not turn them into an unproved assertion
about a complete set of places.

## 1. Generic localization witness

Let A be a commutative K-algebra with actual fraction field F, and let B
be an A-algebra localization at M⊆`nonZeroDivisors A`, with the existing
compatible maps A→B→F. For an actual `d : Derivation K A A`, use exactly
N28's `extendToFractionField d`.

The public helper `localization_mk'_image` derives the image of each
localization representative from the pinned localization-comparison and
fraction laws:

```text
algebraMap B F (mk' B a s) = algebraMap A F a / algebraMap A F s.
```

The localization representation theorem writes every z in B as `mk' B a s`.
The proof of `extendToFractionField_localization_image` then exhibits the
actual B element

```text
w = mk' B (s*d(a)-a*d(s)) (s^2)
```

and proves

```text
algebraMap B F w = extendToFractionField d (algebraMap B F z).
```

The square of a localization denominator is still a localization
denominator. The equality is the existing quotient rule combined with
N28's exact algebra-map computation and ring arithmetic. No derivation
on B is supplied as a premise, and no choice of a different fraction
field or extension-uniqueness hypothesis is used.

This preserves the **local-ring image**, not the prime or maximal ideal.
In particular, δ(x−t) can be a unit at a nonbranch point. No false
maximal-ideal stability condition is hidden in the regularity proof.

## 2. Exact local adic valuation integers

For a local Dedekind ring B with actual fraction field F and an actual
height-one prime p, the generic theorem `local_adicValuation_integers`
proves

```text
(p.valuation F).Integers B.
```

The fraction map is injective and every mapped B element has valuation
at most one by the existing adic API. Conversely, every height-one prime
of B is maximal, and every maximal ideal of a local ring is its unique
maximal ideal. Thus every height-one prime equals p. The pinned theorem
`HeightOneSpectrum.mem_integers_of_valuation_le_one` then applies to all
height-one valuations and places any element of value at most one in the
actual range of `algebraMap B F`.

This proves the full required image equality for the particular actual
adic valuation. It does not assume a model for its valuation ring, replace
its value group, or rely only on an unproved equivalence of valuations.

The generic `valuation_regular_of_image` combines this integer
identification with the proved image-preservation witness. For an element
with V f≤1, it obtains an actual local-ring preimage, differentiates its
image, and uses the exhibited local-ring preimage of that derivative.
The value of the derivative is therefore at most one.

## 3. Exact point specializations and reuse of N33

The generic localization argument specializes to
`(targetIdeal W t Y hR).primeCompl`, using its existing inclusion in the
non-zero-divisors. The resulting `pointLocal_derivation_image` refers to
N28's same `fieldDerivation` and the standard `W.FunctionField`.

For the nonbranch case, the existing `pointLocal_dvr` supplies the local
Dedekind instance and `targetValuation` unfolds to its maximal adic
valuation. For the branch case, the same construction uses N37's
`branchLocal_dvr` and public `branchPlace`. The generic integer theorem
therefore proves both actual `targetValuation_integers` and
`branchValuation_integers` without another local-ring construction.

Both regularity laws are then proved from these exact objects. The
subsequent derivative and normalized-iterate theorems are direct
applications of N33 with the concrete proved uniformizer values. The
regularity hypothesis in N33 is discharged; it is not retained as a new
curve-specific assumption.

## Selected declaration audits

All names below are in `ICFallDegrees.GrowthEllipticDerivationLocal` and
appear exactly once in the final audit log.

| Declaration | Qualified content |
| --- | --- |
| `extendToFractionField_localization_image` | Explicit same-localization derivative witness |
| `local_adicValuation_integers` | Exact integer ring of the actual local adic valuation |
| `valuation_regular_of_image` | Generic transfer from image preservation to V≤1 preservation |
| `pointLocal_derivation_image` | Actual point-local preservation for the actual unscaled δ |
| `targetValuation_integers` | Existing nonbranch valuation has the existing local ring as integers |
| `targetValuation_regular` | Actual nonbranch regularity |
| `targetValuation_derivation_le` | Nonbranch pole-order loss at most one |
| `targetValuation_normalized_iterate_le` | Nonbranch normalized n-th derivative pole bound |
| `targetValuation_normalized_iterate_le_one` | Nonbranch valuation-unit derivatives remain integral |
| `branchValuation_integers` | N37 branch valuation has its exact point-local ring as integers |
| `branchValuation_regular` | Actual branch regularity |
| `branchValuation_derivation_le` | Branch pole-order loss at most one |
| `branchValuation_normalized_iterate_le` | Branch normalized n-th derivative pole bound |
| `branchValuation_normalized_iterate_le_one` | Branch valuation-unit derivatives remain integral |

The public `localization_mk'_image` and `local_adicValuation_integers`
interfaces are also available for the separate conjugation/valuation
transport component. This checkpoint does not claim that transport result.

## Diagnostic history and custody

The first generic/nonbranch candidate compiled unchanged: all nine selected
audits were permitted. Its only diagnostic was an unused `[IsDomain B]`
section binder on the local adic integers theorem. The redundant binder was
removed without weakening any needed premise. `attempt-1.log` and
`attempt-1-source-receipt.json` preserve that source/log binding.

After N37 became importable, the five branch wrappers were appended. The
full candidate passed all 14 audits without warnings in `attempt-2.log`.
The same frozen source then passed the final `-o` qualification command.

The author edited only this component's source and evidence. All Lean/Lake
execution remained with `interchange_proof`. No predecessor, pinned
Mathlib source, manifest, project registration, or resource limit was
modified by N38.

## Remaining global boundary

Together with N31, this component supplies the intended concrete local
differential estimates at infinity and the specified finite point DVRs.
It does not define or exhaust a complete set of closed places, account for
nonrational residue degrees, prove finite support or a product formula,
construct a common pole divisor, establish support degree six, or derive
global height, circuit spread, FEI, or the final higher-summand growth
theorem. Those obligations remain separate in the analytic proof map.
