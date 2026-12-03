# N17: exact quadratic padding factor under a left degree drop

Lead: **LFD-HIGHER-SUMMAND-GROWTH**, parent PR #365, 2026-12-02 Pacific.

**Status: five declarations locally kernel-qualified.** The source now proves the one-step and iterated degree-reduction laws over every commutative ring. The exact source-bound compiler receipt is in `summary.json` and `compile.log`. Root owns integration, independent-review assignment, and publication; the proof worker remains sole Lean/Lake execution owner.

## Qualified result

For arbitrary `R` with `[CommRing R]`, coefficient sequences `F G : ℕ → R`, and natural d, the hypothesis `F(d+1)=0` gives

\[
\operatorname{Res}^{\mathrm{pad}}_{d+1,2}(F,G)
=G(2)\operatorname{Res}^{\mathrm{pad}}_{d,2}(F,G).
\]

For `P : R[X]`, a degree bound `P.natDegree≤r`, and `r≤d`, the resulting comparison is

\[
\operatorname{Res}^{\mathrm{pad}}_{d,2}(\operatorname{coeff}P,G)
=G(2)^{d-r}
 \operatorname{Res}^{\mathrm{pad}}_{r,2}(\operatorname{coeff}P,G).
\]

The degree bound r need not be exact. In particular, setting `r=P.natDegree` gives the actual-degree comparison needed when a specialization drops the previous summation polynomial's degree. The right prescribed degree stays two throughout.

These are identities of the existing fixed-size determinants. Dropping padding without its displayed factor is not a valid consequence. No field, domain, nonzero coefficient, nontriviality, or characteristic hypothesis occurs.

## Exact API

All qualified names are in `HigherSummandPaddedProbe`.

| Declaration | Role |
| --- | --- |
| `paddedMatrix_succ_two_firstColumn` | Under `F(d+1)=0`, column 0 is zero except at row 2, whose entry is `G 2`. |
| `paddedMatrix_succ_two_minor` | Deleting row 2 and column 0 gives exactly `paddedMatrix d 2 F G`. |
| `paddedResultant_succ_left_two` | One-step factor `G 2`. |
| `paddedResultant_coeff_add_padding_two` | Adding s padding positions above a polynomial degree bound contributes `(G 2)^s`. |
| `paddedResultant_coeff_padding_two` | Rewrites prescribed d in terms of any valid smaller bound r and factor `(G 2)^(d-r)`. |

The final theorem's argument order is:

```text
paddedResultant_coeff_padding_two
  (r d : ℕ) (P : R[X]) (hP : P.natDegree ≤ r) (hrd : r ≤ d) (G : ℕ → R)
```

Thus a future application at actual degree is
`paddedResultant_coeff_padding_two P.natDegree d P le_rfl hdeg G`.

## Proof assembly and boundary entries

The proof uses `Matrix.det_succ_column_zero` as stated. Since only zero-based row 2 contributes, its cofactor sign is `(-1)^2=1`. There is no resultant-swap sign convention hidden in the proof.

The deletion minor maps rows below 2 by `Fin.castSucc`, later rows by `Fin.succ`, and every column by `Fin.succ`. Extensionality and the actual guarded coefficient indices prove the smaller-matrix identity. The supplied top-coefficient vanishing is needed twice: at the old first column's row 0, and at the new minor's row 1, column 0. The latter entry is the old `F(d+1)` while the smaller matrix's left-shift guard gives zero.

For iteration, `Polynomial.coeff_eq_zero_of_natDegree_lt` makes the coefficient at each next padding position vanish. Natural-number induction and the power recursion multiply the factors. The final subtraction exponent is justified by `r≤d`, giving `r+(d-r)=d`; no natural-subtraction convention silently substitutes for that premise.

The theorem retains the degenerate cases:

* At `d=0`, the one-step law reads `Res_(1,2)(constant c,G)=G(2)*c²`.
* If `G(2)=0` and `d>r`, the padded resultant is zero by the displayed factor.
* If `d=r`, the exponent is zero and the factor is 1, including when `G(2)=0`.
* The zero polynomial and the zero ring are included; no cancellation or leading-degree equality is used.

A hand arithmetic check illustrates strict degree bounds: for `P=X+1` and `G=5X²+2X+7`, the prescribed-degree-(1,2) determinant is 10, the (2,2) determinant is 50, and the (3,2) determinant is 250. Using r=2 is therefore valid even though P's actual degree is 1. This is an algebraic sanity check, not an additional execution receipt.

For a future nonvanishing induction, the new law identifies the factor whose nonvanishing must be proved. It does not prove `G(2)≠0` or the smaller-degree resultant's nonvanishing, and it does not establish that a specialized recursive family retains maximal degree.

## Qualification and source binding

The sole execution owner ran from `formal/`:

```text
lake env lean -o .lake/build/lib/lean/N17PaddedDegreeReduction.olean N17PaddedDegreeReduction.lean
```

The command exited **0** in **4.027 seconds**. This is a local compilation receipt, not a timing comparison. Exactly five distinct declaration audits passed, each containing only `propext`, `Classical.choice`, and `Quot.sound`. No placeholder, new axiom, or resource-limit override appears in the final source.

| Binding | Value |
| --- | --- |
| Source | `formal/N17PaddedDegreeReduction.lean` |
| Source git blob | `34738fdae4c438a2fbe0d8a8241b39e56b9dffde` |
| Source SHA256 | `33177eb52181f68f2244e53e2c9f835e33e138a5f1f5ca892fc76552d6276864` |
| Compiler | Lean 4.19.0, commit `6caaee842e94` |
| Mathlib revision | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |
| Direct N8 dependency SHA256 | `d0cd53abf07db5b6fd1e5cb8fd44e6f9a20c626bf822272fab0ec1f6dc983e08` |
| Compile log SHA256 | `cb8e4ec6eb8f51ef440eda2cd0aeaca58c35047a2aa9843351522731a5a797e7` |

The source author re-read the final summary/log and recomputed the source and compile-log hashes. The importable artifact is `.lake/build/lib/lean/N17PaddedDegreeReduction.olean` under `formal/`.

`attempt-1.log` records an unavailable lemma name, `Fin.val_castSucc`, which prevented normalization of the minor's row indices. The repair was the definitional local equality `have hcast : i.castSucc.val = i.val := rfl`; all mathematical statements and guard arguments remained unchanged. Subsequent compilation passed. Failed logs are retained as diagnostics and are not qualification evidence.

## Handoff

`PROOF_MAP.md` contains the pre-implementation six-field gate and source-fidelity map. The new source and this checkpoint are frozen to the hash above. An independent worker has supplied a preliminary algebraic check of the sign, d=0, iteration hypotheses, and degenerate cases; full source-bound independent review is separate from that preliminary check and from the compiler receipt.

Root may now include the qualified module in the next grouped proof commit and use its final API in the actual-degree-drop branch of the nonvanishing proof. No other formal source, manifest, root registration, or acceptance configuration was changed by this component's author.
