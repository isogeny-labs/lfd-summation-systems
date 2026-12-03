# Universal first-pair recurrence: local qualification

`formal/N19NativeRecursionBridge.lean` proves the exact first-pair
elimination recurrence for the actual canonical N12 family:

```lean
summationValue a b v (j+1) =
  paddedResultant 2 (2^(j+1)) (s3Coeffs a b (v 0) (v 1))
    (summationPolynomial a b (fun i => v (i+2)) j).coeff
```

The theorem holds over every commutative ring, at all stages, with no
additional hypotheses. The first two arguments form the first resultant
input; the remaining original arguments form the prefix of the second
polynomial. Prescribed dimensions are retained under specialization.

The proof uses N16 full symmetry with rotation by two positions,
the existing exact rotation-value lemma, N12 prefix locality/right
recursion, and N10's even-block resultant swap. It neither re-proves
symmetry nor assumes an identification of the two argument partitions.

## Exact receipt

- Source SHA256: `c7e0e4cb974e55c9642d9e7d824875eb2bb312989d7957cde3a43e4e3fde88fe`.
- Git blob: `850718690bf4744bb3638b8467d9f97e0e75d109`.
- Lean 4.19.0; Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Command: `lake env lean -o .lake/build/lib/lean/N19NativeRecursionBridge.olean N19NativeRecursionBridge.lean`.
- Exit 0 in 5.122 seconds on the first attempt. Both printed declarations
  use only propext, Classical.choice, and Quot.sound; no warnings.
- `compile.log` and `summary.json` retain exact source/import/manifest/log
  hashes and declaration axiom sets. No placeholders or limit overrides.

This supplies the universal polynomial recurrence that the native first-pair
algorithm is intended to evaluate. Correctness of its arithmetic,
interpolation at distinct nodes, inverse DFT, and normalized source producer
still requires their separate implementation refinements. The theorem does
not remove the distinct-node condition d<p from any native interpolation
claim or establish the remaining geometric/growth premises.
