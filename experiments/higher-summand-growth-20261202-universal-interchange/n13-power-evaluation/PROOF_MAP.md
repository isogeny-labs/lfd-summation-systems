# Even linear-power evaluation: instance gate

Parent task: PR #365, LFD-HIGHER-SUMMAND-GROWTH. Root owns the source draft;
the proof worker owns all Lean/Lake execution. This is the next reusable
adapter for the order-two specialization after canonical grouping, not a
claim that grouping or the full growth theorem is already proved.

## Exact statement

For any commutative ring R, natural d,k, coefficient function F, and a,t in R:

    Res_(d,2k)(F, coeff(C(a) * (X-C(t))^(2k)))
      = a^d * paddedPolynomial(d,F).eval(t)^(2k).

All dimensions are prescribed. No domain, nontriviality, nonzero scalar,
nonzero leading coefficient, characteristic, or actual-degree hypothesis is
permitted. The even block is explicit; this is not an unrestricted signless
resultant swap. Degree zero and the zero ring are included.

## Six-field gate

1. Structure above: `CommRing`, `Polynomial`, finite products, and the existing
   padded-resultant API. No new resultant or polynomial representation.
2. Existing theorems used as stated: N11 `newtonPrefix_eq_prod`; N10
   `paddedPolynomial_reconstruct_of_natDegree` and
   `paddedResultant_swap_even_right`; N9
   `paddedResultant_split_root_product`; Mathlib
   `Polynomial.natDegree_C_mul_le`, `natDegree_pow_le_of_le`,
   `natDegree_X_sub_C_le`, and finite constant-product simplification.
3. Object as instance: the same scalar polynomial
   `C(a) * (X-C(t))^(2k)` with repeated root sequence `fun _ => t`.
   Its upper degree bound gives reconstruction at the prescribed degree.
4. Assembly probe: the initial module elaboration applies the existing even
   swap and root-product theorem to this instance. Kernel execution is
   pending the sole Lean owner's checkpoint. No result is qualified before
   the actual source-bound compiler and axiom receipt.
5. Missing components only: a constant-root Newton-prefix adapter, the
   scalar-power degree bound, the generic even-power evaluation formula,
   and degree-two/four wrappers matching the subsequent specialization.
6. Inheritance: powers are products in `Polynomial R`; scalar multiplication
   does not increase natural degree; polynomial reconstruction and resultant
   swapping/root products are inherited unchanged. These generic laws belong
   with the repository's padded-resultant API and are upstream candidates.

## Fidelity and dependency table

| Claim | Exact obligation | Status before execution |
| --- | --- | --- |
| Repeated Newton roots | `newtonPrefix (fun _ => t) n = (X-C(t))^n` | candidate |
| Scalar-power support | natural degree at most n for all a,t | candidate |
| Even-power evaluation | exact arbitrary-ring formula above | candidate |
| Quadratic/quartic cases | n=2 and n=4 wrappers, same orientation | candidate |
| Order-two summation specialization | additionally needs actual S4/recursion binding | open |

For k=0, the formula reads `Res_(d,0)(F,C(a))=a^d`.
For d=0, it reads `Res_(0,2k)(F,G)=F(0)^(2k)` with `a^0=1`.
Vanishing scalars and coincident/repeated roots are allowed. No finite-field
evaluation argument enters the proof. The earlier odd-swap negative control
explains why the even-block condition must remain explicit.
