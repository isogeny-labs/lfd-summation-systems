# Independent review: native first-pair recurrence

Lead: LFD-HIGHER-SUMMAND-GROWTH. Parent PR: #365.
Reviewer: `/root/interchange_review`, separate from the proof author.

**Verdict: pass for the exact first-pair polynomial recurrence and its local
kernel qualification.** The reviewed source is
`formal/N19NativeRecursionBridge.lean`, SHA256
`c7e0e4cb974e55c9642d9e7d824875eb2bb312989d7957cde3a43e4e3fde88fe`,
Git blob `850718690bf4744bb3638b8467d9f97e0e75d109`.

## Exact endpoint and arity

For every commutative ring R, parameters a,b, sequence v and natural j,
the actual canonical family satisfies

    V_(j+1)(v) = Res_(2,2^(j+1))(
      s3Coeffs(a,b,v(0),v(1)), P_j(a,b,i ↦ v(i+2)).coeff).

The scalar on the left has arity j+4. The smaller polynomial consumes
exactly j+2 entries, namely v(2),...,v(j+3), and leaves the eliminated
variable as its final polynomial variable. No original coordinate is
dropped or duplicated. The first original pair forms the first resultant
input, as it does in the native Rust `s_val`.

| N19 j | Scalar arity | Prescribed resultant dimensions |
| --- | --- | --- |
| 0 | S4 | (2,2) |
| 1 | S5 | (2,4) |
| 2 | S6 | (2,8) |

The native interpolation degree is consequently 2^(n-3) at total arity n.
For the raw S_(m+1) endpoint, N19's j is m-3 and this degree is 2^(m-2).
This agrees with the earlier source audit; it is distinct from the raw
polynomial's stage m-2 and coordinate bound 2^(m-1).

## Rotation and the actual coefficient polynomial

The permutation is `(finRotate (j+4))^2`. The transported block-rotation
law states that its first j+2 positions go to 2+i, while the final two
positions go to i-(j+2). Thus the rotated tuple is exactly

    (v(2),...,v(j+3),v(0),v(1)).

The new sequence extension's values after the tuple length are irrelevant.
N12 polynomial locality proves equality with P_j on the shifted original
sequence from agreement only at i<j+2. The two final coordinates are
proved separately to be v(0) and v(1). The source uses the existing finite
rotation theorem; it does not assume that a row swap moves argument blocks.

N16's already-qualified all-argument symmetry equates this rotated scalar
with the original scalar. Applying the canonical right recurrence then
gives Res_(d,2)(P_j(shifted).coeff,S3(first pair)), d=2^(j+1).
The existing even-block resultant swap gives exactly the displayed
Res_(2,d) orientation. Its sign is positive because the prescribed block
product is 2d, even if a specialization lowers either actual degree.

This closes the earlier first-pair versus last-pair partition gap for the
canonical polynomial family. It does not replace that gap by a new
symmetry hypothesis, a second unbound family, or equality of sampled values.
The theorem remains valid in the zero ring, with zero divisors, in all
characteristics, and after arbitrary coefficient specialization.

## Exact-source qualification

The proof worker's command
`lake env lean -o .lake/build/lib/lean/N19NativeRecursionBridge.olean N19NativeRecursionBridge.lean`
exited zero in 5.122 seconds under Lean 4.19.0 and Mathlib revision
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.
The reviewer independently read the complete N19 source and its imported
N16 endpoint, checked the exact source and N16 dependency hashes, checked
the pinned lake manifest, and matched both distinct source audit names to
the two lists in [compile.log](compile.log). Both lists are contained in
`propext`, `Classical.choice`, and `Quot.sound`. The source has no
placeholder, extra axiom, assumed target identity, or resource override.

The compile-log SHA256 is
`b73b6738cde399e98c5fee74309bd32f9d5aee3a5c791400dc8f39aa064cfd6d`.
[summary.json](summary.json) records the exact command and hashes.
The separate root-owned N16 review is not duplicated here. No Lean process
or extra scientific control run was started by this reviewer.

## Executable boundary

The frozen N12 controls already compare this intended right-recursive
polynomial computation with exact native first-pair source fragments in
288 valid small-field cases. N19 supplies the universal mathematical
recurrence; those finite samples remain regression evidence.

The native modular arithmetic, Gaussian determinant, and interpolation
implementations still need their refinement proofs. In particular,
interpolation at 0,...,d requires d<p; the accepted-parameter negative
guard recorded in N12 is not repaired or bypassed by this theorem.
The inverse DFT and exact normalized raw producer are also separate.
No target existence, whole-grid nonvanishing, analytic growth theorem,
improved slope, or cryptanalytic performance claim follows from this
recurrence alone. Hosted CI and publication remain parent-owned gates.
