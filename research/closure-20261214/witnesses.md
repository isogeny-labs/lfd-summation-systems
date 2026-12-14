# Two explicit combinations suffice for the exceptional products

The [eight pairs of witnesses](witnesses/) replace the rank-50 and span-five tests in section 4 of [the fourth descent](square.md). The previous arguments for the ordinary products, the degree budget and higher bits still apply. The resulting bound is unchanged.

## Responses

Use the three shifts and the three final bit multiplications of section 3. For each input let h₀ and h₁ be the two rows **after** those products and the higher bits. Before the products both combinations have degree at most 18, and all degree-18 terms missing bit 16 of Z vanish. For the projected coefficients A and B of section 4, both B matrices vanish. The five columns of A, indexed by the missing bit of Y, are exactly

| Row | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| h₀ | 0 | 0 | e₀ | e₁ | e₂ |
| h₁ | 0 | 0 | e₃ | e₄ | 0 |

Here eₐ selects the sole retained low bit a of X. Other degree-(D−1) terms can remain. The support argument of section 3 ensures they cannot give an exceptional leading coefficient after multiplying once.

## Direct argument

Call a row safe when every coordinate product belongs to U*. Rows of W below degree D and the ordinary lifts are safe. Their linear combinations are safe.

Fix an exceptional four-set S(X,a). Take any other block Y and put r = ⌊a/3⌋, j = 2 + (a mod 3). The row Yⱼ hᵣ is in W and has just one exceptional leading coefficient, equal to one at S(X,a). Subtract ordinary lifts to obtain a pure lift b. This also gives an expansion Yⱼ hᵣ = b + c with c safe. The chosen pure lift can be changed since any difference is in W below degree D.

For any coordinate multiplier L, choose Y distinct from both X and the block of L. This is possible even when L belongs to X. Permute the five blocks of the witnesses accordingly. The result L hᵣ is safe.

* For a low bit of X the only possible exceptional terms come from the reversed response B, which is zero.
* For a low bit outside X and Y, there are still holes in both X and Y.
* For a higher bit, every leading term already contains it. The product has degree below D.

Thus L(b+c) = Yⱼ(L hᵣ) belongs to U*. Subtract Lc to get Lb in U*. This handles every exceptional product individually and supplies the product condition of the budget lemma. No inverse of the 50-column matrix is needed. The reasoning about the finite coefficients and the chain specialization remains outside Lean.

## Independent replay

Each file name gives p, a, b, t. The index 225i+15j+k encodes the three shifts (i,j,k) from 0 through 14. The other two columns are field elements for the first and second combinations. Omitted indices have zero coefficients in both. Each combination has 679–709 nonzero coefficients.

Run in this directory with Python 3.12 and NumPy. The verifier reads the stored witnesses directly.

```sh
python3 verify_witnesses.py
python3 -m unittest -v test_witnesses.py
```

[The verifier](verify_witnesses.py) uses the balanced Sylvester determinant and Lagrange weights from [check.py](check.py). It evaluates sorted tuples using the summation polynomial's symmetry, fills the full ordered tensor and interpolates all five axes. It adds shifted slices directly and checks both orders of U,V. Exterior weight below six can never reach degree 18, since X,Y,Z contribute at most twelve. The two projected matrices only involve U=V=15. Signed integer arithmetic suffices since 3,375 × (p−1)² fits in 63 bits. [Controls](test_witnesses.py) cover malformed entries, changed coefficients, incorrect selections, reversed orientation and an asymmetric extra term.

Optional regeneration uses the quadratic-norm evaluator, the grouped constraints of [square.py](square.py) and python-flint 0.9.0. It solves for two right-hand sides, checks their full products and writes the sparse solutions. Run in a clean checkout to compare the generated files.

```sh
OPENBLAS_NUM_THREADS=1 python3 make_witnesses.py
git diff --exit-code -- witnesses
```

**Next step.** Prove the direct argument for all block and multiplier choices in Lean, separating the finite response hypotheses from the use of commutation.
