# N17: prescribed left-degree reduction against a quadratic

Lead: LFD-HIGHER-SUMMAND-GROWTH, parent PR #365, 2026-12-02 Pacific. This gate precedes implementation of `formal/N17PaddedDegreeReduction.lean`. Source author owns this module and evidence directory; the proof worker owns all Lean/Lake execution. No statement below is qualified until its exact source-bound compiler receipt passes.

## Required law

For every commutative ring R, natural d, and ascending coefficient sequences F,G, if `F(d+1)=0`, prove

\[
\operatorname{Res}^{\mathrm{pad}}_{d+1,2}(F,G)
=G(2)\operatorname{Res}^{\mathrm{pad}}_{d,2}(F,G).
\]

Then for `P : R[X]`, `P.natDegree ≤ r`, and `r≤d`, prove

\[
\operatorname{Res}^{\mathrm{pad}}_{d,2}(\operatorname{coeff}P,G)
=G(2)^{d-r}\operatorname{Res}^{\mathrm{pad}}_{r,2}
 (\operatorname{coeff}P,G).
\]

Both resultants use the existing fixed matrix dimensions. This identity records the exact factor introduced by padding; it does not authorize dropping formal degrees without that factor. There is no nonzero, domain, field, characteristic, or exact-leading-degree assumption.

## Six-field gate

| Field | Concrete decision |
| --- | --- |
| **1. Structure above** | Existing `CommRing`, `Polynomial`, `Matrix (Fin n) (Fin n)`, determinant, and padded coefficient definitions. No new resultant representation or specialized matrix type. |
| **2. Existing theorem used as stated** | `Matrix.det_succ_column_zero`, `Finset.sum_eq_single`, `Fin.succAbove_of_castSucc_lt`, `Fin.succAbove_of_le_castSucc`, and `Polynomial.coeff_eq_zero_of_natDegree_lt`. Existing N8 `paddedMatrix` supplies all guarded index semantics. |
| **3. Object as instance** | The object is `paddedMatrix (d+1) 2 F G`; its minor removes zero-based row 2 and column 0. The vanishing predicate is exactly `F(d+1)=0`. |
| **4. Assembly probe** | First compile the first-column equation and the exact minor equality. Then instantiate determinant expansion; only after it passes add the natural-number induction and polynomial-degree endpoint. Sole execution owner records the actual source and permitted axiom lists. |
| **5. Missing components only** | First-column adapter; deletion-minor adapter; one-step resultant reduction; additive padding induction; difference-exponent endpoint. Current padded modules were searched for degree-drop, successor, coefficient-padding, and minor laws; no equivalent endpoint was found. |
| **6. Inheritance** | Determinant cofactor expansion and finite-sum reduction are inherited; the matrix identity is a guard/index adapter; vanished polynomial coefficients come from the existing degree theorem; repeated padding is induction and ring multiplication. |

## Exact matrix and sign chain

Let `M = paddedMatrix (d+1) 2 F G`, of size `d+3`. Its column 0 is:

* Row 0: `F(d+1)=0` by the supplied hypothesis.
* Row 1: zero by the left shift guard.
* Row 2: `G(2)`.
* Every later row: zero by the G-row shift guard.

Thus `M i 0 = if i.val=2 then G(2) else 0` for every index. The pinned determinant law is

```text
Matrix.det_succ_column_zero M :
  det M = ∑ i, (-1)^(i : ℕ) * M i 0 *
    det (M.submatrix i.succAbove Fin.succ).
```

The only surviving sign is `(-1)^2=1`. Row and column numbers here are zero-based. The formula is not relying on an unrestricted signless resultant swap.

For the surviving minor, the row embedding is

```text
i ↦ if i.val < 2 then i.castSucc else i.succ,
```

and the column embedding is `j ↦ j.succ`. Therefore the first two rows become precisely the F rows of `paddedMatrix d 2 F G`, and the remaining rows become its G rows. One boundary entry deserves an explicit check: the new row 1, column 0 is the old `F(d+1)`, while the smaller matrix's shift guard gives zero. The supplied vanishing hypothesis is needed for this entry as well as for the first-column reduction.

Prove the minor as matrix equality using extensionality, the two `succAbove` branch lemmas, exact `if_pos`/`if_neg` guard rewrites, and natural-number subtraction arithmetic. `omega` may discharge index equalities inside true guards. No coefficient is evaluated at a potentially wrapped natural subtraction index outside its guard.

## Iteration and degree fidelity

For a polynomial P and bound `P.natDegree≤r`, use the intermediate additive form

```text
paddedResultant (r+s) 2 P.coeff G =
  G(2)^s * paddedResultant r 2 P.coeff G.
```

At successor s, `P.coeff (r+s+1)=0` follows from
`Polynomial.coeff_eq_zero_of_natDegree_lt` and the bound. Apply the one-step law, the induction hypothesis, and the power recursion. Finally set `s=d-r` and use `r+(d-r)=d`, justified by `r≤d`.

The statement is valid even if P has degree strictly below r. Setting `r=P.natDegree` gives the actual-degree comparison needed in a future nonzero-polynomial induction. This module must not assume the specialized family retains its original maximal degree.

The zero polynomial, a zero leading coefficient of G, the zero ring, and `d=r=0` are included. If `G(2)=0` and `d>r`, the factor makes the padded resultant zero, as it should. When `d=r`, the exponent is zero and the factor is 1, including `G(2)=0`. The natural-power convention is explicit, with no division or cancellation.

For the future nonvanishing argument, the law only says which factor must be controlled. A domain/field argument must separately prove `G(2)≠0` and nonvanishing of the resultant at the smaller prescribed degree. Those premises are not assumed or discharged in this arbitrary-ring identity.

## Proposed audit names and source pin

The planned names in `HigherSummandPaddedProbe` are:

1. `paddedMatrix_succ_two_firstColumn`
2. `paddedMatrix_succ_two_minor`
3. `paddedResultant_succ_left_two`
4. `paddedResultant_coeff_add_padding_two`
5. `paddedResultant_coeff_padding_two`

The module imports the existing N8 padded API. Inspected source bindings:

| Source | Git blob / pin |
| --- | --- |
| `formal/N8PaddedResultantProbe.lean` | `1316d2d8689686aadeec4ca11fb4af62bab62ba2` |
| Mathlib determinant `Basic.lean` | `c09346a7bda5e066e0bfc29379af5f2f26316251` |
| Mathlib `Data/Fin/Basic.lean` | `349296ccc078a3e0dcb868b55e348de8a715b547` |
| Mathlib revision | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Compiler | Lean 4.19.0 |

`Polynomial.coeff_eq_zero_of_natDegree_lt` is in `Algebra/Polynomial/Degree/Operations.lean`. No local Lean/Lake process is started by the source author. The execution owner will compile the focused source and retain only the usual permitted axioms; no placeholder or resource-limit override is part of this plan.
