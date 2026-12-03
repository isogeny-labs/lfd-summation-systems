# Independent review: N32 normalized differential cofactors

## Verdict and exact source

**Pass for the generic determinant identities as stated.** I independently read the complete qualified source and checked its compiler evidence without rerunning Lean. The source is `formal/ICFallDegrees/DifferentialWronskianCofactors.lean`, SHA256 `7fcadac80fdc800595f3e1225ceb25209755b09dfd8aa21d4f663d04857ee613`, Git blob `684689d984a167390dc1bace7b4d949c3328d5f5`. The final command exited zero in 3.055 seconds and printed exactly seven permitted axiom lists. All source, log, manifest, dependency, declaration-name, axiom-map, and command bindings match.

## Semantic checks

The construction uses the existing N30 derivative matrix, with derivative order in rows and functions in columns. The normalized entry is exactly `D^[i](f_j)/f_j`. Right multiplication by the diagonal matrix of inverses therefore divides columns, and the determinant is the ordinary Wronskian times the product of those inverses. The normalization identity is algebraic even when a function is zero, since field inversion is total. Its nonzero corollary retains both nonzero functions and a nonzero ordinary Wronskian. The empty family gives determinant and empty product one.

The constant-multiplication induction uses only the Leibniz rule and the explicit premise `D c=0`. It does not assume every field scalar is a differential constant, nor identify the entire constant field. The finite-sum law inherits additivity from the powers of the actual K-linear map. There is no higher Leibniz expansion, factorial division, or characteristic restriction.

For `g = ∑ c_j f_j`, all `D c_j=0`, nonzero g and nonzero f_j, the replaced normalized column has coefficient `c_j*f_j/g` on column j. Applying the existing determinant column-sum law retains only coefficient i. The exact equation is

```text
A(update f i g) = (c_i*f_i/g) * A(f).
```

There is no column permutation and hence no omitted sign. The cross-multiplied form is

```text
A(update f i g)*g = c_i*A(f)*f_i.
```

The numerator contains the original f_i and the denominator contains g; these positions are correct. All field cancellations are supported by the stated nonzero premises. The theorem allows c_i=0 and a zero determinant. A replacement index has type `Fin n`, so n=0 introduces no nonexistent-column claim, while the normalization and nonzero formulas retain their empty case.

## Scope and inheritance

The statements quantify an arbitrary derivation on a field. They do not construct circuit relations, establish independence, identify constants, or introduce pole, product-formula, height, or spread assumptions. The future circuit application must supply its actual differential-constant relation and nonzero erased Wronskian. N29 and N34 can supply those separate inputs for the intended standard elliptic field; their use is not hidden in this generic source. N30 and all earlier sources remain unchanged.

This review accepts the exact determinant algebra and source-bound local qualification. It does not assert the future height argument or a new whole-project build.
