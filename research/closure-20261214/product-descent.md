# Linear reconstruction and budget descent

[ProductDescent.lean](../../formal/ICFallDegrees/ProductDescent.lean) formalizes the implication used in sections 3–4 of [the fourth descent](square.md). It imports only [TopStep.lean](../../formal/ICFallDegrees/TopStep.lean). The final theorem is `ICFallDegrees.TopStep.ProductDescent.descend`.

In the intended specialization, project to the vector space modulo U* from section 2. Each unknown indexed by (i,b) is the class of a coordinate times a lift. The theorem takes the following data.

1. A projection with kernel U*, addition and scalar laws, and additive cancellation. No product operation on the quotient is assumed.
2. Echelon hypotheses from `lower_step`. These include the intersection property for U* and a spanning property for the degree-D lifts.
3. Equations of two kinds. A known product belongs to U*. A swap expands two first products of one row in the lifts, up to residuals in W of degree below D. The expansion list can include repeated indices.
4. For each unknown, a list of weighted equations whose left side equals that unknown plus the right side **for every assignment of quotient values**. Over a field, rows of a left inverse of the signed coefficient matrix supply exactly these identities. Known products can remove other entries of a swap equation by adding multiples of their one-term equations.

The proof projects each expansion after the second multiplication. A residual disappears because its product is legal in W. Commutation makes the two projected sides equal. Induction on the list of weights preserves equality. Applying the reconstruction identity to the actual product classes and cancelling gives zero for each product class. This supplies the roots required by `lower_step`.

For the 50-column subproblem in section 4, a left inverse reconstructs the products with low multipliers in the two affected blocks. For outside multipliers the five-column system suffices. The proof above does not instantiate the quotient, construct lifts, prove the finite matrix identities or certify a numerical LFD. These remain separate obligations.

## Standalone check

From the repository root with Lean 4.19.0 on PATH, run

```sh
cd formal
out=$(mktemp -d)
mkdir -p "$out/ICFallDegrees"
export LEAN_PATH="$out"
lean -DwarningAsError=true -o "$out/ICFallDegrees/TopStep.olean" ICFallDegrees/TopStep.lean
lean -DwarningAsError=true -o "$out/ICFallDegrees/ProductDescent.olean" ICFallDegrees/ProductDescent.lean
```

The final axiom report for `descend` is empty.
