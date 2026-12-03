# N19 first-pair polynomial recurrence: instance gate

Parent PR #365. N12/N14/N16 remain frozen. This component binds the already
defined canonical scalar family to the first-pair elimination order used by
the native generator. Native arithmetic, interpolation, and inverse-DFT
correctness remain outside this universal polynomial identity.

## Exact target

For every CommRing R, a,b, sequence u, and stage j:

```lean
summationValue a b u (j+1) =
  paddedResultant 2 (2^(j+1)) (s3Coeffs a b (u 0) (u 1))
    (summationPolynomial a b (fun i => u (i+2)) j).coeff
```

The native first pair is the first resultant input. The second polynomial
uses the original tail as its prefix and leaves the eliminated coordinate
as its final polynomial variable. The prescribed degrees are exactly
(2,2^(j+1)), even if specialization drops either actual degree.

## Six-field gate

1. **Structure above:** the existing canonical family, finite permutations,
   `sequenceOfFin`, and fixed-size padded resultants over CommRing.
2. **Named inherited laws:** N16 `summationValue_perm`; N12
   `summationValue_succ_source` and `summationPolynomial_congr_prefix`;
   N10 `padded_rotate_block_val` and `paddedResultant_swap_even_right`.
3. **Instance:** use `(finRotate (j+4))^2`, with block lengths d=j+2,e=2.
   Its first j+2 positions map to indices i+2; its final two positions map
   to 0 and 1. Apply N16 to rotate the arguments, then apply the canonical
   right recurrence and the existing even-block resultant swap.
4. **Assembly:** compile the finite-extension rotation adapter and the
   displayed exact recurrence, with a source-bound log/axiom receipt.
5. **Missing components only:** transport the existing rotation value law
   through the finite sequence extension; prove prefix agreement and the
   two final coordinate equations; assemble the inherited theorems.
6. **Inheritance:** permutation symmetry comes from N16, the row-sign law
   from N10, and the polynomial family is unchanged. Neither argument
   grouping nor symmetry is supplied as a new hypothesis.

## Fidelity

The endpoint includes the zero ring, all characteristics and degenerate
parameters. It is not ordinary actual-degree resultant equality. It does
not certify that numerical interpolation recovers this polynomial unless
its distinct-node hypotheses hold; the native source does not currently
guard every such premise. No finite-field sample agreement is used here.

| Claim | Status before execution |
| --- | --- |
| Rotation preserves the canonical scalar family | inherited from N16 |
| First-pair padded recurrence above | kernel checked |
| Native interpolation and arithmetic implementation | separate refinement |
| Inverse DFT and exact normalized raw producer | separate refinement |
