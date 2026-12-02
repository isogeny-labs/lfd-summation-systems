# Corrected Newton factorization: proof map

Lead: `LFD-HIGHER-SUMMAND-GROWTH`. Tracking PR: #331. Predecessor: #329.
This task closes the matrix-factorization premise of the qualified conditional
resultant theorem. It does not claim the full higher-summand growth theorem.

## Instance gate

1. **Structure above:** an arbitrary `CommRing R`, `Polynomial R`, finite
   matrices over `R`, and their determinant. All degrees are prescribed
   degrees, including leading-zero coefficient arrays.
2. **Laws reused:** polynomial reconstruction (`Polynomial.sum_fin`,
   `Polynomial.degree_lt_iff_coeff_zero`, and `Polynomial.sum_monomial_eq`), coefficient linearity,
   `Matrix.det_mul`, the qualified unit-triangular determinant results, and
   finite sum/product equivalences. No determinant theorem is re-proved.
3. **Instance:** the existing `paddedMatrix`, `shiftedNewtonRowMatrix`,
   `newtonProductMatrix`, and `newtonBasisMatrix`. The sole new source
   hypothesis is `paddedPolynomial d F = Polynomial.C a * newtonPrefix α d`.
4. **Assembly probe:** the existing
   `paddedResultant_of_shifted_newton_factorization` is the qualified
   determinant assembly. Apply it to the new row identity; record a fresh
   kernel receipt for the resulting endpoint before reporting qualification.
5. **Missing components:** finite coefficient row reconstruction, the top
   and bottom finite-index adapters, the actual corrected matrix equality,
   and splitting/reversing its diagonal product. Reuse Mathlib laws rather
   than introduce a new coefficient API or actual-degree convention.
6. **Inheritance:** matrix entries are the existing definitions; coefficient
   rows inherit `paddedMatrix_top_coeff` and `paddedMatrix_bottom_coeff`;
   prefix multiplication inherits `newtonPrefix_append`; multiplication by
   Q inherits `paddedPolynomial_mul_newtonPrefix`; determinant evaluation
   inherits the existing conditional theorem and finite product laws.

## Proof chain and dependency order

Write B_j = product(r<j, X-alpha_r), D_s = product(r<s, X-alpha_(d+r)),
P = paddedPolynomial(d,F), Q = paddedPolynomial(e,G), and N=d+e.

1. Reconstruct each bounded polynomial from its monomial coefficients by
   the existing polynomial law, then take the coefficient of its product
   with P or Q. This is an adapter, not a new polynomial reconstruction law.
2. For i<e, put s=e-1-i. The top row of U*M is the coefficient row of D_s P.
   The source hypothesis and prefix concatenation give D_s P=a B_(d+s).
   This is the top row of H*T.
3. For i>=e, put j=N-1-i. The bottom row of U*M is the coefficient row of
   B_j Q. The qualified weighted Newton expansion gives the bottom row
   of H*T after reindexing t=i-k. Here i>=e ensures every 0<=t<=e is valid.
4. Apply the determinant law already qualified in #329. No cancellation
   by a scalar, root difference, or polynomial leading coefficient occurs.
5. Split the finite diagonal product into its first e entries and last d
   entries; reverse the latter to obtain a^e product(j<d,Q(alpha_j)).

## Statement and fidelity table

| Statement | Kind | Structure and hypotheses | Scope compared with the research goal |
| --- | --- | --- | --- |
| Finite row coefficient adapters | Instance obligations | CommRing; explicit finite support | Polynomial/matrix bridge only |
| Corrected U*M=H*T | Instance obligation | CommRing; P=C(a)B_d | Removes the formerly assumed matrix identity |
| Prescribed-degree root product | Endpoint | Same source factorization, arbitrary d,e | Padded resultant; does not identify an arbitrary curve source |

No nonzero, nontrivial-ring, field, domain, distinct-root, or actual-degree
assumption may be added merely to simplify the proof. Empty blocks are
included. In particular d=e=0 gives determinant 1, and a=0,e=0 still gives
Q(0)^d because a^0=1.

## Validation plan frozen before execution

- Pinned Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Focused module compilation and all new theorem axiom lists; accept only
  `propext`, `Classical.choice`, and `Quot.sound`.
- Repository source scan and CI check contract; no placeholder or new
  axiom acceptance, and no raised proof limits.
- Independent review of the source statement, indices, zero cases, and
  later-specialization limitations.
- Deterministic Rust integer and residue-ring algebra controls, described
  by `experiment.yaml`; these test the implementation and sign convention,
  and do not replace the universal Lean proof.

## Remaining research gates

Generic elimination interchange, canonical recursion/grouping, actual
arbitrary-summand source specialization, finite prime-field target
existence, and review of the full growth theorem remain separate. This
task changes neither the established lower slope 1/14 nor the conjectural
sharp slope 1/4.

## Environment and retrieval

The workspace router selected lfd-summation-systems with high confidence
and reused the existing checkout. The dedicated research-kb and Lean LSP
tools are not exposed in this runtime. Existing repository source,
checkpoint #329, and pinned local Mathlib are the available references.
The private workspace clone could not authenticate; its router and manifest
were read through the connected GitHub provider. No dependency pin changed.

## Final qualified declarations

All nine declarations in `formal/N9PaddedRootProduct.lean` passed pinned
Lean and the exact-source axiom audit. `lean-receipt.json` records the
source SHA256, log hashes, command results, and all axiom lists.

| Proof-map component | Qualified declaration |
| --- | --- |
| Descending reconstruction from Mathlib | `polynomial_descending_reconstruction` |
| Product coefficient linearity adapter | `descending_product_coeff` |
| Left top row | `shiftedNewton_mul_top_coeff` |
| Left bottom row | `shiftedNewton_mul_bottom_coeff` |
| Right top row | `newtonProduct_mul_top_coeff` |
| Right bottom row | `newtonProduct_mul_bottom_coeff` |
| Actual matrix equality under polynomial hF | `shifted_newton_factorization` |
| Indexed diagonal product | `paddedResultant_split_indexed` |
| Split-root product | `paddedResultant_split_root_product` |

The two finite coefficient adapters are short compositions of existing
Mathlib laws and potential upstream convenience lemmas. They introduce no
new polynomial representation. The custom Newton matrices remain in their
existing owning study. Each matrix definition is opened only in its named
row adapter; the determinant endpoint uses those adapters and library laws.

The final source has no raised limits, placeholders, or native evaluation.
`PaddedResultantProof` registers both N8 and N9 as Lake roots, so a fresh
build supplies the imported N8 olean. The normal default build and the
standalone all-file audit both include this target. Earlier failed compile
logs are retained: the repairs concerned notation and explicit arguments
to finite reflection lemmas, not weakened statements.
