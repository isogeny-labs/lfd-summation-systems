# Formal local recurrence

[SelectorTransfer.lean](../../formal/ICFallDegrees/SelectorTransfer.lean) proves the budget argument behind section 3 of [the selector proof](README.md). It is standalone Lean 4.19.0. No Mathlib cache or aggregate import is required.

From the repository root run

```sh
cd formal
lean -DwarningAsError=true ICFallDegrees/SelectorTransfer.lean
```

The reports for `room`, `all_bits`, `terminal` and `correction` list only propositional extensionality and the quotient axiom.

## Interpretation

| Formal data | Intended meaning |
|---|---|
| V | K[X]/(X^N−1) |
| R | K[X]/q for monic q of positive degree d ≤ 2^r |
| rep | Embed the ordinary remainder of degree < d in V |
| power j | Class of X^j in R |
| bit i, act i | Multiplication by X^(2^i) in V and R respectively |
| Rel a b | The difference a−b is in the local closure at budget r+1 |
| Good i a | The product of the representative agrees with the representative of the product, modulo that closure |

The key asymmetry is that bit k is the identity, whereas act k generally is not. The proof keeps those actions separate.

The input hypotheses cover linear extension on the power basis, transitivity, a multiplication rule charging both representatives, degree bounds on elementary products, commutation and squaring, and the single division fact at bit zero. That fact holds because multiplying a remainder by X needs at most one subtraction of a scalar multiple of q. The weak inequality in `charge` is weight ≤ r, strictly below the budget r+1.

`room` proves the binary estimate for every nonterminal column. `across` handles successive columns, and `entire` extends the result to the remainder space. `all_bits` squares only on the first column. `terminal` gives the relation for every remainder vector at the wrap.

For the final projection, P reduces modulo g = gcd(q,X^N−1). The premise `Residues.image` is the equality a−P(a) = b−X^N b in R, true by Bézout. `transfer` says equal differences give equal closure membership. `project` and `correction` then give the two fibre corrections. A nonzero constant input needs no recurrence and is treated directly in the written proof.

The formal result is parametric. It does not construct the polynomial algebras, prove their concrete degree properties or instantiate all global hypotheses for the normalized chain presentation.
