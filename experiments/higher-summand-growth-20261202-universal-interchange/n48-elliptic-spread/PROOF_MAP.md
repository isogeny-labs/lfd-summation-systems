# N48: actual prime-field circuit spread and FEI

Status: gate before source. Root owns this consumer and its source;
`/root/interchange_review` will independently review it. The sole local
Lean/Lake executor remains `/root/interchange_proof`. Parent task and
publication record: PR #370. Proposed source:
`formal/ICFallDegrees/GrowthEllipticSpread.lean`. This active module is
outside the frozen N12–N40 publication batch.

## Exact objective and dependencies

Let p be prime with p>2, K=ZMod p, W=shortCurve a b with W.Δ nonzero,
and R=(t,Y) an actual point with Y²=cubic a b t, Y nonzero and t nonzero.
The original field is exactly W.FunctionField. The coefficient field is
the existing intermediate field `frobeniusField p W.FunctionField`, whose
elements are precisely p-th powers by N29. The coordinate vector is N27's
literal `(fieldX, companionX)` on that field.

The intended endpoint is the existing `GrowthSpread.SpreadBound` for this
coordinate vector and this coefficient field, with modulus p. A following
endpoint applies the existing spread-to-FEI theorem at its unchanged size
and depth hypotheses. Neither a spread premise, a height premise, an
invented function-field model nor an assumption that independence survives
extension of constants may remain in the final statement.

Work proceeds in dependency order: map original Frobenius coefficients and
monomials; transport a genuine replacement relation and its already proved
nonzero Wronskian; apply the actual N47 replacement height bound over an
algebraic closure of the constants; identify the two exponent differences
using N27 and the p-th-power witnesses; apply the existing integer law;
then use the existing minimal-circuit enumeration/replacement laws and
spread-to-FEI theorem. N46/N47 are active dependency obligations when this
gate is written. Their actual receipts must precede final N48 qualification.

## Six-field instance gate

| Field | Existing structure, law and exact assembly |
| --- | --- |
| 1. Structure above | Mathlib fields, intermediate fields, ring homomorphisms, algebraic closure, existing Weierstrass coordinate/function fields, derivations, valuations and finite linear-independent families. Existing GrowthSpread.Circuit, SpreadBound and GrowthReduction.FEI predicates. |
| 2. Theorems used as stated | N29 `mem_frobeniusField_iff` and `derivation_eq_zero_of_mem`; N35 `fieldMap_mono`, `fieldDerivation_map`, `monomial_det_ne_zero`; N27 exact infinity and target monomial-ratio values; N46 actual exponent laws; N47 `replacement_two_point_bound`; `GrowthPoleArithmetic.spread_from_two_pole_orders`; existing `erase_reindex_linearIndependent`, `exists_replacement_fin`, `erase_reindex_contains`, `card_erase_of_mem`; existing spread-to-FEI theorem. |
| 3. Object as instance | The existing actual W.FunctionField, its p-th-power intermediate field and literal source monomials. The extension is the existing injective algebraMap K→AlgebraicClosure K followed by N35's exact fieldMap. No new curve, field, circuit or coefficient syntax is defined. |
| 4. Assembly probe | First type-check coefficient transport and the exact mapped relation over an arbitrary coefficient embedding. Once N46/N47 are qualified, type-check the actual nonzero-Wronskian replacement bound, then the integer exponent identities and circuit endpoint. Every source check uses the sole compiler with failed attempts retained. |
| 5. Missing components only | Thin adapters for Frobenius coefficient images, mapped replacement sums, discriminant/point guards under coefficient injection, the two actual valuation exponents, and assembly of those results into existing circuit/spread/FEI predicates. No global product formula, determinant estimate, finite-sum height inequality or combinatorial spread-to-FEI proof is repeated. |
| 6. Inheritance | K's prime characteristic and field structure are existing instances; the coefficient field and scalar tower come from IntermediateField; N35 supplies the same quotient/fraction map and δ compatibility; N29 supplies actual p-th-power witnesses; N35 transports the existing nonzero Wronskian before any change in the coefficient field used for independence; N46/N47 supply actual places and analytic estimates; the existing circuit lemmas supply all relation, nonzero coefficient and independence premises. |

## Statement and fidelity table

| Statement | Kind and owner | Hypotheses and exact scope |
| --- | --- | --- |
| The image of an original Frobenius coefficient is a p-th power | Generic algebra adapter, upstream candidate | An actual element of N29's intermediate field and a ring homomorphism; uses its existing witness and map_pow. |
| Mapped coefficients are killed by the actual tangent derivation | Instance obligation | N29 constant membership and N35 differential compatibility. No extension-field independence claim. |
| A mapped genuine replacement relation satisfies the actual N47 height bound | Instance obligation | Original Frobenius-linear independence, actual relation and selected nonzero coefficient, plus original point and curve guards. N35 discharges Wronskian nonvanishing. |
| Replacement exponent differences satisfy the sharp p-distance bound | Endpoint | N46 exponent laws, N27 exact pole values and p-th-power coefficient witnesses discharge every hypothesis of the existing integer law. |
| Actual circuit spread | Endpoint | Existing minimal-circuit lemmas supply the preceding replacement data, including independence and all nonzero coefficients. No analytic premise remains. |
| Actual FEI | Endpoint | Existing spread-to-FEI theorem with its original characteristic-size, LambdaBound and depth conditions. No unit or source LFD conclusion is claimed here. |

## Proof chain and sign conventions

Choose a circuit index x to replace. Enumerate J.erase x by the existing
finite equivalence, giving monomials f_i and g=mono(x), with
g=Σ c_i f_i and every c_i nonzero in the original Frobenius coefficient
field. The erased family is independent over precisely that original
field. N34/N35 give a nonzero ordinary Wronskian after injecting into the
curve field over algebraically closed constants. Only this nonzero
determinant is transported; larger-field linear independence is not used.

The exact mapped coefficients are differential constants, and the mapped
relation follows by map_sum and map_mul after writing the intermediate
field scalar action as multiplication. Injectivity preserves each nonzero
coefficient and all curve/point guards. N47 then bounds the combined
absolute multiplicative valuation exponents of c_i*f_i/g at infinity and
R by 12 Σ(j<n) j, equivalently 6n(n−1).

If c_i=u^p, its image is the p-th power of the image of u. At each actual
place its exponent is p times an integer, by the existing valuation power
law and N46's exponent adapter. For the chosen circuit index y=f_i, N27
gives the remaining exponents 2(y₀−x₀) and 2(y₁−x₁). Thus the full
exponents have the form -2(x₀−y₀)+p q₀ and -2(x₁−y₁)+p q₁. This is
exactly the orientation of `spread_from_two_pole_orders`; no unnoticed
switch between ordinary orders and multiplicative exponents is made.

For x≠y, the erased family has n=|J|−1≥1. Existing cardinal arithmetic
turns 6n(n−1) into 6(|J|−1)(|J|−2). For x=y, choose both multiples zero;
the right side is nonnegative for every nonempty J, including |J|=1.
The empty-circuit case has no selected member and requires no invented
enumeration. The n=1 bound is zero and is retained. No factorial or
characteristic-greater-than-family-size premise is inserted; the already
proved original-field Wronskian theorem supplies the needed nonvanishing.

## Source and verification boundaries

The algebraic closure is a proof device for the actual finite place sum.
The final spread/FEI statements remain about the original prime-field
coordinate vector and its existing evaluation kernel. Characteristic two,
singular curves, Y=0 and t=0 remain excluded exactly where the existing
local formulas require them. The later concrete E0 target supplied by N25
has p>5 and all these guards; the final source/unit LFD assembly is a
separate consumer.

Pin Lean 4.19.0 and Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. Require actual successful
source-bound compilation, exact direct import hashes, selected axiom
answers using only propext/Classical.choice/Quot.sound, and independent
review. Preserve failures; do not modify qualified dependencies, introduce
new axioms or placeholders, use native evaluation, raise resource limits,
run a second Lean process, or claim completion before these checks pass.
