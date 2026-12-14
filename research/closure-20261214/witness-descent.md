# Direct descent in Lean

[WitnessDescent.lean](../../formal/ICFallDegrees/WitnessDescent.lean) formalizes the direct argument in [witnesses.md](witnesses.md). The statement is conditional on the response expansions and the earlier closure setup. The reconstruction theorem in [ProductDescent.lean](../../formal/ICFallDegrees/ProductDescent.lean) gives another approach. This proof uses its definition of expansion but needs no left inverse or quotient map.

## What the theorem proves

* `coverage` checks that the five nonzero columns of the two responses select every retained bit. `auxiliary` chooses a block Y distinct from both the exceptional block X and the block of the requested multiplier, including when those coincide.
* `Correction` expresses the permitted remainder using ordinary lifts, lower reachable rows and linear operations. `controlled` proves all coordinate products of a correction belong to the enlarged space U* once ordinary products have been established.
* `Data.expansion` specifies one response table for every multiplier. With a low multiplier in Y the table can select an exceptional lift. For a higher bit or for a block other than Y the result must be a correction. In particular this condition encodes the vanishing reversed orientation.
* `all_products` first fixes the requested multiplier and then picks Y. Commuting the selected product with that multiplier and subtracting a controlled term puts the requested exceptional product in U*.
* `descend` obtains ordinary products from links using the shared lemma `TopStep.linked_product`. It derives spanning from expansions, then applies the budget lemma. A row obtained at budget D+1 that has degree at most D is already obtainable at budget D.

## What still needs an instance proof

The [carry and support theorem](carry-support.md) now establishes the arithmetic part of the support calculation for all depths.

Instantiate the operations with the chain quotient, identify the two degree predicates, prove the intersection property of U*, construct the lifts and links, and give the expansions in the chosen basis. In particular the proof does not read CSV files or assume that a Python result is a Lean proof. Connecting the 16 finite witnesses to `Data.expansion` requires the actual polynomial coefficients, the support calculation and the conversion of ordinary leading terms to corrections.

## Replay

From the repository root with Lean 4.19.0, run

```sh
cd formal
export LEAN_PATH=$(mktemp -d)
mkdir -p "$LEAN_PATH/ICFallDegrees"
for module in TopStep ProductDescent WitnessDescent
do
  lean -DwarningAsError=true -o "$LEAN_PATH/ICFallDegrees/$module.olean" "ICFallDegrees/$module.lean" || exit 1
done
```

The axiom report for `WitnessDescent.descend` lists only propositional extensionality. The reports for `TopStep.lower_step` and `ProductDescent.descend` remain empty. Replay the numerical checks separately using [these instructions](witnesses.md).
