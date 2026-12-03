# N31 checkpoint: actual infinity order-loss bound qualified

Status: **local kernel qualification passed** for the exact source below.
The final focused compile exited zero with no warnings, all 10 selected
audits contain only `propext`, `Classical.choice`, and `Quot.sound`, and an
importable olean was written. This is one local analytic component of parent
PR #365. It does not establish a global height or circuit-spread bound.

## Exact source and qualification

| Item | Frozen value |
| --- | --- |
| Source | `formal/ICFallDegrees/GrowthEllipticDerivationInfinity.lean` |
| Namespace | `ICFallDegrees.GrowthEllipticDerivationInfinity` |
| Source SHA256 | `9e8cd7c7c960c1ed32929f57431c91b3274811b25c592079448b41860e560e63` |
| Source git blob | `9fb20f7334f130a45b496a2de4a22efda3c24e52` |
| Lean | 4.19.0, commit `6caaee842e94` |
| Mathlib | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |
| Compile log SHA256 | `2f3a8fa02a5b28cbaca08849ee68367f73673a4071ef24baebfd8f66e6a3b375` |
| Final exit / elapsed | 0 / 9.779 seconds |
| Exact selected audits | 10, no duplicates or disallowed axioms |
| Direct project prerequisite | N28 `GrowthEllipticDerivation.lean`, SHA256 `6a76bddf9c0423f62b7a8249cb1d6dd5b7c90fbef913625c483ada37702fb479` |

The final command, run by the sole execution owner `interchange_proof` from
`formal/`, was:

```text
lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticDerivationInfinity.olean ICFallDegrees/GrowthEllipticDerivationInfinity.lean
```

`summary.json` binds the command, source, dependency, manifest, compile log,
and exact audit map. The six-field gate `PROOF_MAP.md` was written before
formal edits and has SHA256
`4ba2ea21b32b6bcb6173765cd7b210ad71c51cf89e900db12130a2c999e056b9`.
`checkpoint-receipt.json` records read-only integrity checks against the
final evidence; it does not claim a second Lean execution or replace the
separate independent review.

## Exact field endpoint

For every field K and every a,b in K, set

```text
W = GrowthNonTorsionInfinitySecant.shortCurve a b
F = W.FunctionField
δ = GrowthEllipticDerivation.fieldDerivation a b
V∞ = GrowthNonTorsionInfinity.infinityValuation W.
```

The qualified theorem `infinityValuation_fieldDerivation_le` states, for
every f in this actual standard field,

```text
V∞(δ f) ≤ (↑(Multiplicative.ofAdd (1:ℤ)) : ℤₘ₀) * V∞ f.
```

The existing convention has `V∞ x=ofAdd 2` and `V∞ y=ofAdd 3`, so this is
precisely an increase of at most one in pole degree at infinity, or a loss
of at most one in the ordinary infinity order. The statement includes f=0
and δf=0 through the existing value zero in `ℤₘ₀`.

The immediate induction `infinityValuation_iterate_fieldDerivation_le`
also proves, for every natural n including n=0,

```text
V∞(δ^[n] f) ≤ (↑(Multiplicative.ofAdd (n:ℤ)) : ℤₘ₀) * V∞ f.
```

Both statements concern N28's actual **unscaled** derivation and the
already-constructed actual infinity valuation. They introduce no new
field, valuation, norm, coordinate quotient, or analytic model.

## Coordinate formula and degree control

The existing basis theorem writes an arbitrary coordinate-ring element as

```text
u = P • 1 + Q • CoordinateRing.mk W Polynomial.X,
```

with P,Q in K[X]. The source defines the literal inner cubic
`cubicPoly a b = X^3+C a*X+C b` and proves the exact identity in the actual
coordinate ring:

```text
δ(P+Qy)
  = (C 2*cubicPoly a b*Q.derivative + (C 3*X^2+C a)*Q) • 1
    + (C 2*P.derivative) • y.
```

This follows from N28's coefficient partial, its actual quotient
computation, Leibniz, and the pinned `CoordinateRing.smul_basis_mul_Y`
relation. It preserves the original inner-X/outer-Y orientation.

The generic derivative bound is proved with `Polynomial.degree : WithBot
ℕ`:

```text
degree(P.derivative)+1 ≤ degree(P).
```

If the derivative is zero, the left side is bottom. Otherwise the pinned
strict derivative-degree inequality gives the result. The proof therefore
handles constants, zero polynomials, and derivative degree drops in positive
characteristic without an exact-degree assumption.

For the constant and linear coefficient polynomials Aδ and Bδ above, the
source proves

```text
degree Aδ ≤ degree Q+2
degree Bδ+1 ≤ degree P.
```

Pinned Mathlib's exact formula

```text
degree Norm(P+Qy) = max(2 • degree P, 2 • degree Q+3)
```

then gives

```text
degree Norm(coordinateDerivation a b u) ≤ degree Norm(u)+1.
```

The two branches are bounded explicitly by the old Q weight plus one and
the old P weight plus one. Zero coefficients remain bottom throughout; no
special choice of a nonzero leading coefficient is introduced.

## Passage to the existing value and field fractions

The existing `coordinateValue` is zero at zero and otherwise the
exponential of the natural degree of the norm. After separating u=0 and
δu=0, the existing basis norm nonvanishing theorem converts the degree
inequality to

```text
coordinateValue W (coordinateDerivation a b u)
  ≤ ofAdd 1 * coordinateValue W u.
```

N28's exact algebra-map formula for the derivation extension and the
existing `infinityValuation_map` transfer this bound to the image of every
coordinate-ring element in F.

The generic `valuation_derivation_div_le` proves that a bound with the same
constant c on f and g gives the corresponding bound on f/g. Its zero
denominator case is proved directly under total division. For a nonzero
denominator, valuation nonvanishing and the quotient rule give

```text
V(δ(f/g))
  = V(g)^(-2) * V(g*δf-f*δg)
  ≤ V(g)^(-2) * (c*V(f)*V(g))
  = c*V(f/g).
```

The two numerator terms are bounded by the same quantity using
multiplicativity and the ultrametric subtraction inequality. The final
cancellation uses `Valuation.ne_zero_iff` and ordinary group-with-zero
inverse laws.

Finally, `IsFractionRing.div_surjective` represents every element of the
actual standard field as a quotient of coordinate images. The generic
quotient lemma covers even total zero division, so this application does
not need to retain the representation's non-zero-divisor witness as a new
premise. This is why the field endpoint quantifies over every f, with no
denominator or representative hypothesis.

## Exact audited interfaces

All names below are in `ICFallDegrees.GrowthEllipticDerivationInfinity`.

| Declaration | Qualified content |
| --- | --- |
| `degree_derivative_add_one_le` | Successor degree inequality over every commutative coefficient ring |
| `degree_constantCoefficient_le` | Constant basis coefficient bound, including zero and cancellation |
| `degree_linearCoefficient_add_one_le` | Linear basis coefficient bound, including zero and cancellation |
| `coordinateDerivation_smul_basis` | Literal δ(P+Qy) identity in the actual coordinate quotient |
| `norm_degree_coordinateDerivation_le` | Existing norm degree increases by at most one |
| `coordinateValue_coordinateDerivation_le` | Existing coordinate value increases by at most exp1 |
| `infinityValuation_fieldDerivation_map_le` | Same bound on every coordinate image in F |
| `valuation_derivation_div_le` | Generic valuation bound survives division, including g=0 |
| `infinityValuation_fieldDerivation_le` | Actual infinity order-loss bound for every f in F |
| `infinityValuation_iterate_fieldDerivation_le` | Corresponding bound for every iterate n |

## Diagnostics and source custody

The first focused candidate qualified the exact coordinate formula, the
generic derivative-degree bound, and the linear coefficient bound. Its
only three errors were arithmetic normalization in `WithBot ℕ`: one
reassociation and two closed numeral sums/products. Explicit association
and commutation laws, and `norm_num` for the numeral identities, repaired
them without changing any statement. `attempt-1.log` and
`attempt-1-source-receipt.json` retain the rejected source/log binding;
dependent `sorryAx` outputs in that failed log are not qualification
evidence.

The repaired candidate added the value/fraction endpoint and the immediate
iterate bound. It passed all ten audits with no warnings in
`attempt-2.log`, then the same source passed the final `-o` command.

The author edited only this component's formal source and evidence. All
Lean/Lake execution remained with `interchange_proof`. No predecessor,
pinned Mathlib source, manifest, project registration, or resource limit
was changed by N31.

## Assumptions and remaining analytic work

The field statements require only `[Field K]`. In particular they hold in
characteristics two and three and for singular short-curve members. No
discriminant, nonsingularity, constant-field identification, or p-basis
premise enters these explicit algebraic degree and infinity-value proofs.

The estimate is local to infinity and concerns the unscaled δ. It does not
transfer automatically to D=δ/(2y), whose scaling can introduce poles at
y=0. The source proves no finite-place order bound, complete place set,
finite support, product formula, common pole divisor, degree-six support,
global height, circuit spread, FEI, or final growth theorem. The separate
analytic map lists those obligations for the later Wronskian argument.
