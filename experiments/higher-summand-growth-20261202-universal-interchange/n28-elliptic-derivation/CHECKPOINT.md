# N28 checkpoint: concrete elliptic derivation qualified

Status: **local kernel qualification passed** for the exact source below. The
complete source compiles with no warnings, and all 12 selected declaration
audits use only `propext`, `Classical.choice`, and `Quot.sound`. An importable
olean was written by the sole Lean/Lake execution owner, `interchange_proof`.
The independent review is recorded separately in this directory. This
checkpoint is a component of parent PR #365, not a claim that the remaining
height, spread, FEI, or higher-summand growth obligations are complete.

## Exact source and runtime receipt

| Item | Frozen value |
| --- | --- |
| Source | `formal/ICFallDegrees/GrowthEllipticDerivation.lean` |
| Namespace | `ICFallDegrees.GrowthEllipticDerivation` |
| Source SHA256 | `6a76bddf9c0423f62b7a8249cb1d6dd5b7c90fbef913625c483ada37702fb479` |
| Source git blob | `0a70fd5f2cb7ce1d0401ac087cd24ca044d92a33` |
| Lean | 4.19.0, commit `6caaee842e94` |
| Mathlib | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |
| Compile log SHA256 | `2d6449b7aa335504be376f4dcf646bc355e044c38a1759f95ebb2b1a33bbafc2` |
| Final command exit / elapsed | 0 / 19.121 seconds |
| Selected exact audits | 12, with no duplicates or disallowed axioms |
| Direct project prerequisite | `HigherSummandFunctionField.lean`, SHA256 `5158565cfd3b2845dbfea9709c7aece4afa4b3a1bdcfafded255712321f874c5` |

The final command, executed from `formal/`, was:

```text
lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticDerivation.olean ICFallDegrees/GrowthEllipticDerivation.lean
```

`summary.json` binds the command, source, direct project prerequisite,
manifest, log, and exact audit map. `PROOF_MAP.md` is the six-field gate
written before source edits; its SHA256 is
`d89186a3134068d369ff176365c840b17be2280839f0e74893e83381669747f4`.
`checkpoint-receipt.json` records this checkpoint's integrity checks and
artifact hashes without executing Lean again.

## What is now proved

For any field K and any a,b in K, let

```text
W = GrowthNonTorsionInfinitySecant.shortCurve a b
A = W.CoordinateRing = AdjoinRoot W.polynomial
F = W.FunctionField = FractionRing A.
```

All three are the existing standard objects. The source constructs an actual
K-derivation on A and extends it to an actual K-derivation on F. With the
existing `fieldX`, `fieldY`, and `constants` maps, the resulting unscaled
`fieldDerivation a b` satisfies

```text
δ(fieldX W) = 2 * fieldY W
δ(fieldY W) = 3 * fieldX W ^ 2 + constants W a
δ(constants W c) = 0.
```

The actual scalar multiple

```text
normalizedDerivation a b = (2 * fieldY W)⁻¹ • fieldDerivation a b
```

satisfies, whenever `(2:K) ≠ 0`,

```text
D(fieldX W) = 1
D(fieldY W) = (3 * fieldX W ^ 2 + constants W a) / (2 * fieldY W)
D(constants W c) = 0
D ≠ 0.
```

`exists_normalizedDerivation` packages the exact X, Y, and constant values as
an existence theorem. No derivation, differential field, fraction model,
coordinate identification, or curve model is supplied as a new premise.

### Qualification boundaries

There is no characteristic-zero hypothesis. The unscaled construction and
its coordinate computations are valid in every field; the polynomial vector
field calculation is valid in every commutative ring. Characteristic two is
excluded only from the conclusion `D x = 1`, the nonzero-derivation theorem,
and the bundled existence endpoint. In characteristic two the total
normalized definition is still meaningful, and its Y and constant formulas
remain true under Lean's total inverse/division convention.

Characteristic three is allowed. No discriminant or nonsingularity premise
is needed for these algebraic derivation statements. They therefore include
singular short-curve members. They do not assert smoothness or regularity at
all places of such a curve.

## Construction and exact source correspondence

### 1. A generic characteristic-free fraction extension

For a tower of commutative K-algebras K→A→F with F a field and
`IsFractionRing A F`, an actual `d : Derivation K A A` gives the algebra map

```text
derivationJet d : A →ₐ[K] TrivSqZeroExt F F
a ↦ (algebraMap A F a, algebraMap A F (d a)).
```

The square-zero product is multiplicative precisely by the existing Leibniz
law. Constants are sent to a pair with second coordinate zero. For every
non-zero-divisor s of A, the first coordinate is a unit by
`IsLocalization.map_units`; the existing square-zero unit criterion makes
the entire pair a unit. `IsLocalization.liftAlgHom` then extends this actual
algebra map to F.

The first projection of the extended map is proved to be the identity on
all of F using `IsLocalization.ringHom_ext`. Consequently its second
projection has the ordinary Leibniz rule on F, not a twisted rule relative
to an unspecified first projection. This defines `extendToFractionField`
and proves its exact computation law on `algebraMap A F a`.

The pinned search found no existing derivation-to-`TrivSqZeroExt` algebra
map or direct characteristic-free fraction-extension constructor to reuse.
The added generic adapter assembles existing square-zero and localization
laws. It does not use the `CharZero`-restricted algebraic extension API in
`FieldTheory/Differential/Basic.lean`.

### 2. The literal bivariate equation and actual quotient

Mathlib's standard presentation is K[X][Y]. The inner partial is
`Polynomial.derivative'.mapCoeffs` transported through
`PolynomialModule.equivPolynomialSelf`; the outer partial is the ordinary
outer polynomial derivative restricted to K. Their scalar combination is

```text
(2*Y) * partialX + (3*(C X)^2 + C(C a)) * partialY.
```

Its exact values on inner X, outer Y, and K-constants are computed. Applying
Leibniz and the power law proves that it kills the literal polynomial

```text
Y² - ((C X)³ + C(C a)*(C X) + C(C b)).
```

This polynomial is proved equal to the standard `shortCurve a b` equation.
The quotient map is the actual `Ideal.Quotient.mkₐ` map to
`W.CoordinateRing`. `AdjoinRoot.mk_eq_zero` expresses every kernel element
as a multiple of that equation; Leibniz therefore proves kernel stability.
`Derivation.liftOfSurjective` supplies the descended derivation, and its
application law computes both coordinate values. No second quotient or
assumed quotient equivalence is introduced.

### 3. Standard fraction field and normalization

The generic adapter is instantiated with A=`W.CoordinateRing` and
F=`W.FunctionField`, using their existing scalar tower and fraction-field
instance. The algebra-map computation law immediately transfers the two
coordinate identities to F.

The already-qualified standard infinity valuation proves `fieldY W ≠ 0`.
Injectivity of the actual field scalar map transports `(2:K)≠0`; hence the
normalization denominator is nonzero exactly where `D x=1` is asserted.
N27's `constants_eq_algebraMap` identifies the historical constants map
with the standard K-algebra map, so both δ and D kill those exact constants.

## Selected audits and public interfaces

Every name in the following table is in
`ICFallDegrees.GrowthEllipticDerivation` and has a permitted final audit.

| Declaration | Qualified use |
| --- | --- |
| `fractionJet_fst` | Extended jet has identity first coordinate on all fractions |
| `extendToFractionField_algebraMap` | Exact derivation computation on the original ring |
| `polynomialDerivation_relation` | Literal short-curve relation is annihilated |
| `coordinateDerivation_X` | δx=2y in the actual coordinate quotient |
| `coordinateDerivation_Y` | δy=3x²+a in the actual coordinate quotient |
| `fieldDerivation_X` | δx=2y in the actual standard fraction field |
| `fieldDerivation_Y` | δy=3x²+a in the actual standard fraction field |
| `normalizedDerivation_X` | Dx=1 under precisely 2≠0 |
| `normalizedDerivation_Y` | Exact quotient formula for Dy |
| `normalizedDerivation_constants` | Exact historical constant map is killed |
| `normalizedDerivation_ne_zero` | Concrete normalized derivation is nonzero |
| `exists_normalizedDerivation` | Bundled existence with all three exact coordinate/constant laws |

The source also retains `coordinateDerivation`, `coordinateDerivation_mk`,
`fieldDerivation`, and `fieldDerivation_constants` for later local-ring and
height arguments. N29 can now import `normalizedDerivation_X` and combine
it with the ordinary derivation power law to exclude x from the pth-power
subfield. The result does not itself identify the full constant field.

## Diagnostic history and evidence custody

1. The generic fraction-only probe had one residual scalar identity in
   `map_smul'`, fixed by `rfl`. Its log is retained as `attempt-1.log`; the
   other generic localization and first-projection proofs already passed.
2. The first full candidate had one root elaboration error: Lean could not
   infer the bivariate scalar and coefficient ring in `polynomialDerivation`.
   Explicit `K[X][X]` and `coefficientPartial (K := K)` arguments resolved it.
   Two contradiction proofs were simplified to remove unnecessary-simp
   lints. No statement or construction changed. `attempt-2.log` and
   `attempt-2-source-receipt.json` retain its failed source/blob and log hashes;
   the dependent `sorryAx` audit output in that failed log is explicitly
   rejected as qualification evidence.
3. The repaired full source passed with no warnings in `attempt-3.log`.
4. The same frozen source passed the final `-o` command. `compile.log` and
   `summary.json` are the final qualification evidence, and the resulting
   artifact is available for the next module's import.

All Lean/Lake commands were run by `interchange_proof`. The author edited
only this module and its assigned evidence. No predecessor, pinned Mathlib
source, manifest, project registration, or resource limit was changed by
this component.

## Remaining obligations

N28 proves neither `ker D = F^p` nor `[F:F^p]=p`; N29 owns that separate
instance proof. It also proves no Wronskian criterion, local valuation
derivative bound, product formula, support degree, common pole divisor,
height estimate, circuit spread, FEI, or final higher-summand growth bound.

The unscaled δ is retained because the normalized D divides by 2y. This
division can introduce poles at y=0. Any later height argument must use the
appropriate regular derivation or prove the required cancellation and
valuation estimates; it may not infer them from `D x=1`. The independent
analytic map describes these remaining obligations separately.
