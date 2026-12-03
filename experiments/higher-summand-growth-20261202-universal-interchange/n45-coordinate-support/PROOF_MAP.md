# N45: actual coordinate and secant poles, then bounded support

Status: six-field gate and source-fidelity plan, written before new formal
source. Parent PR #365. Source owner `/root/runtime_restore`; sole
Lean/Lake executor `/root/interchange_proof`. Proposed source:
`formal/ICFallDegrees/GrowthEllipticCoordinateSupport.lean`.
All earlier qualified sources, including N41, remain immutable.

## Exact source and local targets

Use the existing standard objects, without a replacement curve or field:

```text
W = GrowthNonTorsionInfinitySecant.shortCurve a b
F = W.FunctionField
x = GrowthNonTorsionInfinity.fieldX W
z = GrowthNonTorsionInfinitySecant.companionX W a b t Y
  = ((x+t)*(x*t+a)+2*b+2*y*Y)/(x-t)^2
```

Every displayed scalar inside F is the existing `constants W` map. The
literal pair is N27's `HigherSummandFunctionField.coordinates a b t Y`.
The target equation is `Y^2 = cubic a b t`, and the target guards are
`(2:K)≠0`, `Y≠0`, and `t≠0` where needed. Point valuations are exactly
N43's `pointValuation a b h2 P`, on Mathlib's existing `W.Point` carrier.
For the global statement assume `W.Δ≠0` and algebraically closed K;
the initial finite-point lemmas need only the stated local nonsingularity.

The first kernel-checkable stage is:

1. Every coordinate-ring image has finite-point value at most one, by
   the qualified N42 law; hence x has no finite poles.
2. At a finite point (s,U) with s≠t, x−t is a valuation unit. Therefore
   the literal quotient z is regular there. If the numerator residue is
   also nonzero, z has value one there.
3. At the opposite point (t,−Y), the denominator also vanishes. Prove the
   exact field identity

   ```text
   z * secantNumerator(a,b,x,t,y,-Y) = companionConstant(a,b,x,t).
   ```

   The second numerator has residue `4*Y^2≠0` there, so its value is one;
   the right side is an actual coordinate-ring image and has value at
   most one. This proves regularity of z at the opposite point.
4. Every remaining finite point above t has ordinate Y or −Y, since the
   two squares coincide. Thus z is regular at every point except the
   actual target R. This includes branch points elsewhere.
5. Reuse the exact qualified values `V_0(x)=exp 2`, `V_R(z)=exp 2`,
   `V_0(z)=1` for t≠0, and `V_R(x)=1` for t≠0. In particular each
   coordinate has exactly one double pole, at distinct actual points.

Regularity is the unconditional assertion away from R. The companion can
have zeros there, so no false claim that it is a unit at every other
point is made. Value-one claims retain a nonzero residue or exclusion
from the actual support as their premise.

## Six-field gate

| Field | Exact assembly |
| --- | --- |
| **1. Structure above** | The existing affine short Weierstrass coordinate quotient, its actual fraction field, point localizations and normalized valuations; N43's existing Point-indexed valuation family. |
| **2. Existing theorem used as stated** | N42 `finitePointValuation_coordinate_le_one`; N39 `finitePointValuation_unit`, `finitePointValuation_eq_target`; old `targetValuation_companion`, `infinityValuation_X`, `infinityValuation_companion`; literal `GrowthSecant.companion_discriminant`; `pointEval_constant`, `pointEval_X`, `pointEval_Y`, `evaluate_numerator`, `map_coordinateNumerator`; field division laws and `Valuation.map_mul`, `map_pow`, `map_div`; `sq_eq_sq_iff_eq_or_eq_neg`. |
| **3. Object/predicate/morphism** | Exactly N27's x/companion coordinate pair. The two numerators and constant coefficient are displayed coordinate-ring expressions; their algebra maps into F are proved equal to the literal secant expressions. R is N43 `pointOfSquare a b hΔ t Y hR`, not an abstract distinguished place. |
| **4. Assembly probe** | Queue an actual-pole candidate through the sole compiler: coordinate-image map identities, numerator product/cancellation, opposite-point regularity, all-other-point regularity, and exact infinity/target values. Preserve exact candidate/log hashes. Append the support-count consumer only after N46's actual fraction product/exponent APIs are ready. |
| **5. Missing components only** | The cancellation adapter and complete actual-point pole characterization; subsequently the elementary support-count consequence of N46's proved actual fraction product formula. No product formula, support bound, or field/point equivalence is assumed as an instance. |
| **6. Inheritance** | Regularity is inherited from the actual localization integer-ring law. Unit denominators come from actual point evaluation. The algebraic cancellation is inherited from the pinned literal discriminant identity and the two actual curve equations. Exact pole values come from existing qualified target/infinity lemmas. The support budget will inherit the actual product formula, preserving its concrete place family and integer-exponent convention. |

## Pinned API and algebraic orientation

The relevant installed source was searched before authoring. There are
already exact pole values in `GrowthNonTorsionTargetSecant` and
`GrowthNonTorsionInfinitySecant`. N39 has the same target valuation as its
unified finite-point value by `finitePointValuation_eq_target`, and N43
has definitional `pointValuation_zero`/`pointValuation_some` bridges.
N42 already proves all coordinate-ring images regular at every actual
finite point, including branch points, so that law is reused unchanged.
There is no existing complete secant off-target regularity/cancellation
theorem in the inspected sources.

With N+ the actual secant numerator and N− its expression with target
ordinate −Y, the literal discriminant identity gives

```text
N+ * N− = companion^2 - 4*y^2*Y^2
         = (x-t)^2 * companionConstant.
```

The actual field x is not a constant by the qualified
`fieldX_ne_constant`, so cancellation of `(x-t)^2` is justified globally.
The point-local proof does not invert x−t at the opposite point. Instead
it takes valuations of `z*N−=companionConstant`, where N− is an actual
local unit. The residue `4*Y^2` is nonzero from precisely 2≠0 and Y≠0.
There is no factor-of-two, sign, target-order, or opposite-point switch
left implicit.

All initial local statements can be proved over an arbitrary field. The
global discriminant assumption supplies nonsingularity of every actual
square-equation point; algebraic closure is only needed for the later
global product/support count, not for this local cancellation.

## N46 dependency and the support-count endpoint

N43's coordinate product formula and finite norm-root enclosure are
already qualified. `/root/interchange_review` owns N46, the actual
fraction-field support, product formula, and integer exponent extension.
N45 will consume that result as proved rather than postulating a
`CurveModel`, height structure, or global product law.

The required later endpoint is the support of nonunit actual valuations:

```text
Supp(f) = {P : W.Point | V_P(f) != 1},  f != 0.
```

Under N46's finite-support and sum-of-exponents-zero laws, a function
with one pole of exponent +2 and all other exponents nonpositive has
total zero multiplicity 2. Every distinct zero contributes an integer
at most −1. Hence it has at most two distinct zero points and one pole,
so `card Supp(f)≤3`. This applies to x and z with poles 0 and R. Their
union therefore has cardinality at most 6. Multiplicities are retained
in the product/exponent law; they are discarded only in the justified
inequality from total multiplicity to distinct support cardinality.

The intended concrete result is an actual finite set S of W.Point with
`S.card≤6`, outside which both literal coordinates have value one. Its
construction and cardinal bound must use N46's final concrete APIs. Any
refinement of those APIs will be recorded here before its source edits.
The current gate does not claim that support count is already proved.

## Qualification and scope

Pinned Lean 4.19.0, commit 6caaee842e94; pinned Mathlib
c44e0c8ee63ca166450922a373c7409c5d26b00b. The manifest stays unchanged.
Only the assigned source and n45 evidence may be edited. Each compiler
window is queued through `/root/interchange_proof`; no concurrent Lean
process, dependency-source change, added axiom, placeholder, native
evaluation, or resource-limit override is permitted.

Selected final declarations will print their exact axiom lists. Local
qualification requires exit zero and only `propext`, `Classical.choice`,
and `Quot.sound`, with exact source/import/manifest/log binding. These
pole/support laws do not themselves prove the global differential
height inequality, circuit spread, FEI, or final higher-summand growth.
