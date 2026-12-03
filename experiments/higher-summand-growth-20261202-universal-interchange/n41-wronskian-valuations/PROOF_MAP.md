# N41: determinant and normalized-Wronskian valuation bounds

Status: six-field gate and pinned API plan, written before formal edits.
Parent PR #365. Source owner `/root/runtime_restore`; sole Lean/Lake
execution owner `/root/interchange_proof`. Proposed source:
`formal/ICFallDegrees/DifferentialWronskianValuation.lean`. All earlier
modules, manifests, and dependency sources remain frozen.

## Exact targets

First, for a commutative ring R, a valuation v into an existing linearly
ordered commutative group with zero, a finite square matrix M, and row
bounds b_i, prove

```text
(∀ i j, v(M i j) ≤ b_i) → v(M.det) ≤ ∏ i, b_i.
```

There is no factorial factor: the valuation's ultrametric sum bound takes
the maximum over the determinant terms. The empty matrix is included.
No field, nonsingularity, invertibility, nonzero entry, or nonzero row
bound assumption is needed for this generic statement.

For N32's exact `DifferentialWronskian.normalizedMatrix D f`, indexed by
`Fin n`, the target exponent is the exact row sum

```text
B_n = ∑ i : Fin n, (i.val : ℤ).
```

At a normalized discrete valuation whose actual integer ring is preserved
by D, N33 supplies the row bound exp(i.val). Conclude

```text
v((normalizedMatrix D f).det) ≤ exp(B_n).
```

If every f_j is a valuation unit, N33 supplies row bound one instead,
giving a determinant value at most one. For the actual elliptic infinity
valuation, derive the same exp(B_n) estimate directly from N31's iterate
bound, with no infinity valuation-ring preservation premise.

Concrete finite-point wrappers use N38's already-proved regularity for
the existing target valuation and N37 branch valuation. No unproved
curve-specific regularity hypothesis is left in those wrappers.

## Six-field gate

| Field | Concrete assembly |
| --- | --- |
| **1. Structure above** | Existing Matrix determinants, Valuation multiplicative/ultrametric laws, finite products, actual derivation iterates, and N32's normalized matrix. |
| **2. Existing theorem used as stated** | `Matrix.det_apply`, `Int.units_eq_one_or`, `Valuation.map_neg`, `map_one`, `Valuation.map_sum_le`, `map_prod`, `Finset.prod_le_prod'`, `Equiv.prod_comp`; `WithZero.coeMonoidHom` and `ofAdd_sum`; N33 `normalized_iterate_le` and `normalized_iterate_le_one`; N31 actual infinity iterate bound; N38 actual finite-point regularity and existing uniformizer values. |
| **3. Object/predicate/morphism** | The literal existing normalized matrix with entry `D^[i.val](f_j)/f_j`. Actual applications retain N28's unscaled elliptic derivation and the standard field's existing infinity/target/branch valuations. |
| **4. Assembly probe** | Qualify the generic sign and determinant bound, then the row-exponential product identity and normalized-matrix applications. Finally qualify the concrete infinity and finite-point instances with exact dependencies and selected audits. All compiler windows are queued. |
| **5. Missing components only** | A generic nonarchimedean determinant row-product estimate, a small sign-value adapter if needed, and direct normalized-Wronskian/actual-field applications. No new Wronskian, valuation, differential field, or height model is introduced. |
| **6. Inheritance** | Determinant expansion and permutation indexing come from Matrix; the common term bound comes from existing valuation/product laws. The normalized entries are N32's exact entries. Their local bounds are inherited from qualified N33/N38 and N31, without assuming the eventual global height conclusion. |

## 1. Pinned determinant API search

The targeted search covered the valuation modules and matrix determinant
modules, then all pinned Mathlib files containing `Valuation` and checked
them for determinant declarations. No applicable valuation determinant
bound was found. `Matrix.det_le` in `Matrix/AbsoluteValue.lean` is an
absolute-value statement with a factorial factor and an ordered-ring
codomain; it is not the needed ultrametric row-product statement.

The exact existing determinant expansion is

```text
M.det = ∑ σ : Equiv.Perm ι, Equiv.Perm.sign σ • ∏ i, M (σ i) i.
```

Each sign is an integer unit, hence either 1 or -1. A valuation has the
same value on x and -x, so the sign does not change a term's value.
Multiplicativity turns the term's value into a product. The row-bound
hypothesis gives a bound by `∏ i, b (σ i)`, and `Equiv.prod_comp` turns
this back into `∏ i, b i`. `Valuation.map_sum_le` completes the proof.

The same argument works when the value group has zero row bounds, the
matrix has zero columns, or the index type is empty. No positivity or
nonzero cancellation is used in the determinant proof.

## 2. Exact normalized matrix and discrete local bound

N32 defines

```text
normalizedMatrix D f i j = ((D : F→F)^[i.val]) (f j) / f j.
```

Its determinant normalization and cofactor comparison laws are already
qualified. N41 reuses this definition without a new matrix wrapper. A
generic entry-bound theorem will apply the row-product determinant law
directly to this matrix.

For a valuation v:F→ℤₘ₀, assume exactly the existing generic N33 premises:

```text
hregular : ∀ x, v x≤1 → v(D x)≤1
π : F
hπ : v π = exp(-1).
```

N33's `normalized_iterate_le` gives every row-i entry value at most
exp(i.val), including f_j=0 and i=0. The row-product bound yields
`∏ i, exp(i.val)`. The existing monoid homomorphism
`WithZero.coeMonoidHom` transports products into ℤₘ₀, and
`ofAdd_sum` identifies the product with exp(B_n).

If instead every f_j has value one, N33's
`normalized_iterate_le_one` gives entry value at most one. The generic
determinant law then gives value at most one. This is the local conclusion
needed outside a monomial family's coordinate support; this component does
not construct or bound that support.

Upper bounds do not require nonzero functions, nonzero determinants, or
linear independence. Those separate nonvanishing obligations remain with
N30/N32/N34 when a later ratio or cofactor argument needs them.

## 3. Concrete actual infinity application

Use exactly

```text
W = GrowthNonTorsionInfinitySecant.shortCurve a b
F = W.FunctionField
δ = GrowthEllipticDerivation.fieldDerivation a b
V∞ = GrowthNonTorsionInfinity.infinityValuation W.
```

N31 proves `V∞(δ^[n] f) ≤ exp(n)*V∞ f` for every f and n. For f≠0,
divide by the positive value V∞f; for f=0, the normalized expression is
zero under total division. Thus

```text
V∞(δ^[n] f/f) ≤ exp(n).
```

Apply the same normalized-matrix row bound to conclude exp(B_n).
There is no `hregular` premise at infinity: N31 supplies the required
iterate inequality directly. The normalized derivation D=δ/(2y) is not
substituted for δ.

## 4. Concrete finite-point applications

For the existing nonbranch target valuation, retain its exact equation,
nonsingularity, and point-not-opposite premises. N38's
`targetValuation_regular` and the existing `targetValuation_parameter`
discharge the generic discrete premises with the actual uniformizer x−t.

For N37's branch valuation, retain `cubic a b t=0` and `3*t^2+a≠0`.
N38's `branchValuation_regular` and N37's `branchValuation_Y` discharge
the same premises with the actual uniformizer y. No characteristic-zero
or additional 2≠0 premise is added to the branch wrapper.

Both actual cases obtain the exp(B_n) determinant bound and the unit-family
bound one. The row sum is independent of the chosen n-function family,
so the local budget is the same for each normalized erased cofactor of a
circuit. A global common pole divisor and a height bound are still
separate obligations.

## 5. Differential-constant column factors and support fidelity

Before appending the corresponding source, the cofactor consumer review
identified one small explicit adapter. Differential-constant coefficients
c_j can have their own poles; the outside-support unit condition belongs
to the monomials f_j, not automatically to c_j*f_j. Under exactly
`D(c_j)=0` and `c_j≠0`, prove

```text
normalizedMatrix D (fun j => c_j*f_j) = normalizedMatrix D f.
```

N32's `iterate_const_mul` and the existing `mul_div_mul_left` cancellation
law prove this entrywise, including f_j=0. The valuation-unit determinant
bound then transfers to these coefficient-scaled columns without assuming
any valuation bound on the c_j. This is a generic exact matrix identity,
not an assumption on the supports of differential constants.

## Qualification and remaining boundary

Pinned runtime: Lean 4.19.0 and Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. Qualification requires focused
compilation, exact source/log/manifest/dependency hashes, exact selected
declaration audits allowing only the existing foundational axioms, and
independent review. No native evaluation, placeholder, resource-limit
override, new compiler owner, dependency edit, or paid compute is used.

This component proves local determinant bounds only. It does not prove
Wronskian nonvanishing, construct finite support or places, establish a
product formula, give global common pole divisors or a degree-six support
bound, or conclude global height, circuit spread, FEI, or final growth.
