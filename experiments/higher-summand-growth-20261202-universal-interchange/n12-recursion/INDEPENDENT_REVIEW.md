# Independent review: canonical recursion and native source correspondence

Lead: LFD-HIGHER-SUMMAND-GROWTH. Parent tracking PR: #365.
Reviewer: `/root/interchange_review`, separate from the N12 proof author.
N11's source and qualification record remain frozen in the parent directory.

## Exact mathematical contract

For every commutative ring R, parameters a,b in R, and sequence u : Nat -> R,
`summationPolynomial a b u j` is a polynomial in the final argument T of
S_(j+3). It depends only on u(0),...,u(j+1), including when R is the zero
ring or has nilpotents. Its prescribed final-variable degree is bounded by
2^(j+1); the bound is an upper bound, not an exact-degree assertion.

The base polynomial is S3(u(0),u(1),T), with ascending coefficients

    C = (u(0)*u(1)-a)^2 - 4*b*(u(0)+u(1))
    B = -2*((u(0)+u(1))*(u(0)*u(1)+a)+2*b)
    A = (u(0)-u(1))^2.

The successor is the fixed-degree descending-row determinant

    P_(j+1)(T) = Res_(2^(j+1),2)^Z(P_j(Z), S3(u(j+2),T,Z)).

Thus the scalar S_(j+3) evaluates P_j at u(j+2), and the scalar successor
uses the pair u(j+2),u(j+3). A raw polynomial with m variable inputs and
one fixed target uses j=m-2, with m>=2. Neither m-1 nor an unguarded natural
subtraction at invalid arities gives this object.

The tensor Q(i,k) is the coefficient of Z^i T^k in S3(u,T,Z). Its ascending
rows are

| Z power | T^0 | T^1 | T^2 |
| --- | --- | --- | --- |
| 0 | a²-4bu | -2au-4b | u² |
| 1 | -2au-4b | -2(u²+a) | -2u |
| 2 | u² | -2u | 1 |

All other entries vanish. The table is symmetric, but the source bridge
must still identify its rows with the literal S3 coefficient formula;
symmetry alone would not bind a new table to the intended polynomial.

## Source review and qualification status

The complete N12 source has been independently read. Its definitions and
statements satisfy the contract above. In particular:

- `interchangeQw_s3Tensor` identifies the actual eliminated-variable
  coefficient polynomials with the literal S3 formula. The Qz adapter uses
  the separately proved tensor symmetry.
- `summationPolynomial_succ_source` retains the existing padded resultant,
  its degree 2^(j+1), and the eliminated polynomial first.
- The map theorem quantifies over every ring homomorphism, including
  noninjective specialization; it does not require degrees to be preserved.
- Polynomial locality uses indices strictly below j+2. Scalar locality uses
  indices strictly below j+3, including its separate final evaluation slot.
- The degree and reconstruction statements are for the final polynomial
  variable. They do not claim the unproved multivariate coordinate box.
- The constant-lift/evaluation-at-X and update lemmas allow an all-ring
  scalar identity to yield a polynomial identity. They do not infer a
  polynomial equality from finite-field samples.

**Semantic and exact-source local qualification review pass.** The final
source was independently reread at SHA256
`24ed87b4aa813087b6db6333361f79e80cbce8e17b1f195cb884ae1084521267`,
Git blob `c4c56b6116cb429d63bc70ed12d0f35d3a7cac1c`.
The proof worker's command
`lake env lean -o .lake/build/lib/lean/N12SummationRecursion.olean N12SummationRecursion.lean`
exited zero in 6.866 seconds, without warnings, under Lean 4.19.0 and
Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

The reviewer independently matched all 24 declaration names in the source
to [compile.log](compile.log), including the multiline axiom lists.
Every list is contained in `propext`, `Classical.choice`, and `Quot.sound`.
The current source, N11 dependency, lake manifest, and compile log match
[summary.json](summary.json). The compile-log SHA256 is
`f915289fafd373e6608101609e542b30ce199c7ea6d8181e32d0f22c0e429b6b`.
There is no extra equality assumption, field restriction, placeholder,
or resource-limit override in these declarations. No Lean process was
started by this reviewer; this review checks the proof worker's execution
evidence alongside an independent mathematical and source audit.
Hosted CI and integration/publication status remain the parent task's gates.

## Independent exact controls

[controls-experiment.yaml](controls-experiment.yaml) and all source inputs
were frozen and hashed before their first compilation or execution.
[controls-frozen-inputs.json](controls-frozen-inputs.json) records those
hashes. The plan and checker passed without modification on their first run.

The canonical checker reuses the frozen N11 coefficient-vector arithmetic
and division-free subset determinant. It adds an independently written
literal S3 polynomial expression, the tensor table, iterative prescribed
recursion, and closed 4-by-4 S4 formula. Checked i128 arithmetic is used;
residue rings are reduced after each operation. Trimming coefficient-vector
storage does not change prescribed determinant dimensions.

The native side consists of exact byte spans from
`experiments/msum-growth/rust/src/main.rs`, SHA256
`2713725ba1b23880409775aa6ed90f6f113551b142df01c764cb3661174f3fc8`.
The spans retain the original modular arithmetic, Curve, S3 coefficients,
Gaussian determinant, resultant, interpolation and `s_val` functions.
They are concatenated with one newline and no edits within either span.
[native-fragment-provenance.json](native-fragment-provenance.json) records
both byte boundaries and hashes; the combined fragment SHA256 is
`717f0d6914e94ae021f7027331019bdd8d79a4104a29b7664c684dfab3fcfb6f`.
The run harness rechecked that exact extraction before compilation.

| Check | Passing count and scope |
| --- | --- |
| Integer-to-residue-ring coefficient maps | 360 cases, including 324 nonidentity maps; n=3,4,5 over Z and Z/1,2,4,6,7,8,9,12,17Z |
| Native first-pair versus canonical right-pair values | 288 cases; n=3,4,5,6 over F17, F257 and F65537, with 2^(n-3)<p |
| Tensor equals literal S3 expression | 270 coefficient-polynomial comparisons |
| Unused prefix tails do not affect P_j | 360 comparisons |
| Final-variable degree upper bound | 648 cases |
| Explicit S4 determinant formula | 192 cases |
| Index, tensor and padding mutations | All four detected |
| Native interpolation outside the stated domain | The one frozen invalid-node case produced a caught panic |

The mutations give exact integer witnesses: missing the -2a contribution
to Q(1,1) changes -16 to -14; appending u(1) instead of u(2) changes 29584
to 6561; raw m=3 at stage j=2 instead of j=1 changes 29584 to 7573504;
and stripping the degree-one S3(0,0,Z)=4Z instead of retaining prescribed
degree two changes 1600 to 400.

Rust 1.90.0, commit `1159e78c4747b02ef996e55082b704c09b970588`,
compiled the checker with optimization, checked overflow, and warnings
denied. Compilation exited zero in 1.210 seconds. Execution exited zero in
0.052 seconds, under a 60-second timeout and 256 MiB address-space limit.
[controls-receipt.json](controls-receipt.json) records exact commands,
compiler, source/binary/output hashes, resource limits and observed counts;
its SHA256 is
`39b235f1756a36333284a528186914b11d23584a932d851804927ff5967b659f`.
The 648 successful scalar rows are saved in [controls.csv](controls.csv).

These are finite exact regression and source-fidelity checks. They do not
prove universal recursive grouping or formal correctness of Rust execution.

## Native interpolation boundary

The native `s_val` peels the first pair and interpolates the remaining
S_(n-1) at nodes 0,...,d, where d=2^(n-3). At raw arity n=m+1 this is
d=2^(m-2). The canonical raw coordinate bound is instead 2^(m-1).
Python's right-recursive `poly_last` interpolates the complete degree
2^(n-2) output polynomial, so its top interpolation uses the latter bound.

The native main checks a prime p<2^31, m>=3, k>=1, 2^k dividing p-1 and
p>2^(k+1). It does not check k>=m or d<p. The frozen example
m=5,k=1,p=7 passes those numerical guards but requests nine nodes 0,...,8
in F7 for the top native interpolation. Those nodes repeat. The extracted
native evaluator produced the expected caught panic for a=0,b=1 and
xs=[0,1,2,3,4,5]. The coefficient determinant identity remains valid.

This is a concrete uncovered native parameter domain. The controls do not
change the executable, and no source-fix claim is made. Any later native
correctness theorem must state the interpolation distinctness premise;
the intended k>=m and p>2^(k+1) range suffices. The Gaussian elimination,
modular arithmetic, and coefficient-array refinement proofs also remain
separate from interpolation uniqueness in Mathlib.

## Remaining universal proof chain

The N12 endpoint provides a precisely bound right-recursive family.
It does not yet identify that family with the left-recursive native one.
N11 specializes with F=P_j.coeff, Q=s3Tensor(a,b,u), and
L=s3Coeffs(a,b,v,w), d=2^(j+1), to express the double successor as
Res_(d,4)(P_j(Z),S4(Z,u,v,w)). The inner canonical order remains Q first.
The S4 polynomial needs an explicit adapter to the already-qualified S4
determinant; the scalar equality of a few samples is insufficient.

For n>=5, induction gives adjacent swaps in the prefix of length n-2, and
the grouped S4 gives adjacent swaps in the last triple. Those cover all
adjacent positions, with no gap. The induction must hold over all
coefficient rings so it can be instantiated in R[X]. Full symmetry then
moves the native first pair to the final pair, and the qualified even
resultant swap gives equality of the two polynomial families. Swapping
resultant inputs alone cannot move the argument partition.

The raw Fin-indexed adapter and every-coordinate support bound remain open.
In particular, `MvPolynomial.finSuccEquiv` isolates coordinate zero, so a
permutation adapter is needed to reuse the final-coordinate bound.
Interpolation/DFT producer correctness, the normalized slice, nonvanishing,
target existence, and the remaining analytic growth premise are also
separate. No full higher-summand theorem, improved slope, or cryptanalytic
performance claim is established by this review.
