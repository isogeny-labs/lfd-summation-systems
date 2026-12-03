# N30 generic differential Wronskian: independent review

**Verdict: pass for the ordinary Wronskian nonvanishing criterion in
arbitrary characteristic.** The explicit constant-image containment
premise is sufficient, and the source uses exactly that direction.
The theorem includes the empty family and makes no curve or height
assumption.

Reviewer: `/root/interchange_review`, independent of source author
`/root` and sole Lean compiler owner `/root/interchange_proof`.
Parent PR: #365. The roadmap, full candidate and final API-only repairs
were inspected. No Lean process or additional scientific control was
run for this review.

## Exact qualification

- Source: `formal/ICFallDegrees/DifferentialWronskian.lean`.
- SHA256:
  `9e70c0789a276946f8fba5a08b463c5ab1324a5890cf4a20ac71b570f54866a1`.
- Git blob: `f7985b71f870109d8eca2dac73270a941d556069`.
- Command from `formal/`:
  `lake env lean -o .lake/build/lib/lean/ICFallDegrees/DifferentialWronskian.olean ICFallDegrees/DifferentialWronskian.lean`.
- Exit 0 in 2.867 seconds, Lean 4.19.0 and Mathlib
  `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Log SHA256:
  `3e41e0bc981e837a516644ce4c5c66e255aa1df35e49ac7a73682f3c22e89e3e`.
- Summary SHA256:
  `e26e8afc8076d91c571bc74ac5d0eae37439dec6c6ab5a9841ea4d675a0ce729`.

The exact audited declaration
`DifferentialWronskian.det_ne_zero_of_linearIndependent` matches the
source, final log and summary. Its only axioms are `propext`,
`Classical.choice` and `Quot.sound`. Source/blob, manifest and log hashes
match. There are no direct project imports, and this agrees with the
receipt. The final source/log contain no placeholder, new axiom, native
evaluation, resource-limit override, error or warning. Final repairs
open Matrix notation, supply the castSucc injectivity argument and make
one multiplication-order simplification explicit; the statement is
unchanged.

## Exact law and coefficient-field direction

The context is a commutative ring K, fields C,F, algebra maps K -> F and
C -> F, and a K-derivation D:F->F. The hypothesis says

    for every x in F, D(x)=0 implies x is in the image of C.

For every finite C-linearly independent family f, the conclusion is
nonvanishing of the determinant with entry `D^i(f_j)`. It does not
require D to kill all C-scalars. Such a reverse inclusion is useful for
later cofactor normalization, but this implication only needs the
coefficients derived by the proof to land in C. No algebra structure
K -> C or scalar tower is accidentally required.

The statement correctly permits D=0: its containment premise then
forces the image of C to be all F, where a linearly independent family
has size at most one. For the intended nonzero elliptic derivation,
N29 supplies equality of the constants with F^p and hence the stated
containment.

## Matrix orientation and induction

Rows are derivative orders i and columns are the functions f_j. The
smaller Wronskian restricts columns by `Fin.castSucc` and takes the
first n derivative rows. The existing independence composition law
therefore gives exactly the induction hypothesis for that leading
minor.

If the full matrix is singular, the existing matrix theorem supplies a
nonzero vector in its right kernel. Its last coefficient cannot be
zero: the first n equations would put the restricted vector in the
kernel of the invertible leading minor, and `Fin.lastCases` would make
the whole vector zero. Division by this proved nonzero coefficient
normalizes the last coefficient to one while preserving every row
equation.

For each i<n, differentiating row `i.castSucc` and subtracting row
`i.succ` removes precisely the terms with the undifferentiated
coefficients. The identity `D(D^i f_j)=D^(i+1) f_j` is applied with the
correct function-iteration orientation. The remaining equation is the
leading minor multiplied by the derivatives of the coefficients; the
last term vanishes because D(1)=0. Invertibility forces every coefficient
derivative to vanish.

The explicit constant-image premise then supplies preimages c_j in C.
Row zero becomes `sum c_j • f_j=0`. C-linear independence forces the
last c_j to be zero, whereas its image is the normalized last
coefficient one. This supplies the contradiction without factorials,
higher-order product expansions, or characteristic restrictions.

The empty family has determinant one and is proved separately. For
size one the same induction reduces to the fact that an independent
single function is nonzero. No hidden positive-size bound is used.

## Remaining application boundary

N30 is the generic differential-algebra law required by the written
Wronskian argument. It does not supply the actual constant field, which
is the separate N29 result, or a pole/height bound for a nonzero
determinant. Applying it to erased circuits, normalizing cofactors and
bounding their common pole divisor remain explicit later steps.

If a later height proof changes the constant field by an embedding, the
safe reusable fact is the already-proved determinant's nonvanishing
under an injective differential-compatible map. This review does not
assert preservation of circuit independence under arbitrary extension
of constants, or provide that embedding.
