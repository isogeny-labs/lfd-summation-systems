# N32 generic normalized differential cofactors: instance gate

Parent task: Higher Summand Growth Proof, PR #365. Author: root. The
proof worker remains the sole Lean/Lake owner. This gate precedes source.

## Exact law and existing floor

For an arbitrary derivation D : Derivation K F F, with K a commutative
ring and F a field, define the normalized Wronskian matrix by the entry
D^i(f_j)/f_j. For nonzero f_j its determinant is the ordinary Wronskian
times the product of the inverses of all f_j. It is nonzero whenever the
ordinary Wronskian is nonzero.

If g = sum_j c_j*f_j, every D(c_j)=0, all f_j are nonzero, and g is
nonzero, replacing column i by g gives the exact identity

    A(update f i g) = (c_i*f_i/g) * A(f),

and hence A(update f i g)*g = c_i*A(f)*f_i. This is the normalized
cofactor comparison used in N8 section 3.1. All-size determinant column
replacement already exists in Mathlib; it must be applied as stated.
The repository's earlier RatFunc-only wrappers specialize the same
matrix law, but cannot be applied to a different field/derivation.

The first consumer is the actual circuit relation furnished by
`GrowthCircuitReplacementFin.exists_replacement_fin`, over F^p. N29
proves its coefficients are killed by the actual derivation, and N34
supplies the nonzero erased Wronskian. This module adds no circuit,
height, pole, or spread premise and makes no such conclusion.

## Six fields

1. **Structure above:** Derivation, Module.End, Matrix over a field,
   finite sums/products, and Function.update. No new analytic model.
2. **Theorem used as stated:** `Matrix.det_updateCol_sum`, `det_mul`,
   `det_diagonal`, `mul_diagonal`; `Module.End.pow_apply` and linear-map
   `map_sum`; the derivation's Leibniz rule. The missing law is their
   generic assembly for normalized derivative columns. It is an upstream
   differential-algebra candidate in `DifferentialWronskianCofactors`.
3. **Object as instance:** N30's existing derivative matrix; its
   normalized matrix is componentwise division by the corresponding
   function, equivalently multiplication by the inverse diagonal matrix.
4. **Assembly probe:** actual pinned compilation of every candidate
   declaration and printed axiom answer. Later actual-field endpoints
   apply these generic laws once with N29/N34 and the existing circuit
   relation. No unrelated surrogate field is introduced.
5. **Missing components only:** iterates commute with multiplication by
   a D-constant, iteration of a constant linear combination, normalized
   matrix factorization, determinant nonvanishing, and exact replacement.
   Generic finite sum preservation is inherited from Module.End powers.
6. **Inheritance:** the table below lists every operation and law.

## Assembly, statements, and dependency order

| Component / statement | Kind | Existing block | Exact remaining assembly |
| --- | --- | --- | --- |
| Iteration with a D-constant | Generic law | Leibniz, Function.iterate | Induction on derivative order |
| Iterated constant sum | Generic law | Module.End powers, map_sum | Apply previous law termwise |
| Normalized matrix | Composition | N30 matrix, field division | Divide each column by its function |
| Diagonal factorization | Generic law | Matrix.mul_diagonal | Entry equality |
| Determinant formula | Endpoint | det_mul, det_diagonal | Take determinants of factorization |
| Determinant nonzero | Endpoint | product nonzero, inverse nonzero | Apply determinant formula |
| Normalized replacement | Generic assembly | det_updateCol_sum | Coefficients become c_j*f_j/g |
| Cross identity | Endpoint | field cancellation | Multiply replacement identity by g |

## Proof chain before source

For each row k, first replace D^k(g) by the iterated image of the given
sum. Additivity and the constant-iteration law give sum_j c_j*D^k(f_j).
Divide by g and rewrite each term as
(c_j*f_j/g)*(D^k(f_j)/f_j), using only f_j != 0. The replaced normalized
column is therefore a linear combination of the original normalized
columns with coefficients c_j*f_j/g. `Matrix.det_updateCol_sum` gives
the exact determinant ratio. Multiplication by g gives the cross
identity when g != 0. No maximal-minor sign convention is needed because
column order is retained during replacement.

## Fidelity and verification

All families have arbitrary size n; no characteristic hypothesis or
factorial division is used. The normalization formula itself allows
zero functions; nonvanishing and replacement cancellation retain the
needed nonzero hypotheses. The family of size zero is retained for the
normalization formula; replacement is quantified by i : Fin n and thus
requires an actual column. No kernel or height claim is inferred from
normalization alone. Existing exact constants and Wronskian components
remain unchanged.

Use Lean 4.19.0 and pinned Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
Accept only actual exit-zero execution, all printed answers restricted
to propext/Classical.choice/Quot.sound, exact source/log/dependency hashes,
and independent review. No placeholders in qualified source, raised
limits, native evaluation, new axioms, or paid compute. Preserve failed
candidate diagnostics.
