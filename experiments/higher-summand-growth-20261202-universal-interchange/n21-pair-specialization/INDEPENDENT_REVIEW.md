# Independent review: repeated pairs and actual source order

Lead: LFD-HIGHER-SUMMAND-GROWTH. Parent PR: #365.
Reviewer: `/root/interchange_review`, separate from the proof author.

**Verdict: pass for the twelve N21 statements and their local kernel
qualification.** Reviewed source: `formal/N21SummationPairSpecialization.lean`.
SHA256: `24354c7cedfaafe8e3b6f8a52ece42dac073b3835ee9e3de28d1ffd677a6fcf7`.
Git blob: `47c27c0881f89d88b421e94deea621c2ae7cb5ea`.

## Appended pairs and scalar exponent

At fixed base stage j, set c=(a+3)^(2^(j+1)). The hypothesis in the
iteration theorem pins exactly the 2r positions
j+3,...,j+2r+2 to 1. It leaves the base value V_j, including its evaluation
slot j+2, unchanged. N14 removes the final two pinned entries at every
successor. The exponent identity

    2^(j+2r+1) = 2^(j+1)*4^r

makes that step's scalar exactly c^(4^(r+1)), which is the existing
`pairIterate` recurrence. The inherited closed form therefore gives

    V_(j+2r) = c^(r*4^r) * V_j^(4^r).

The factors and exponents agree with the actual N14 degree at each step.
No nonzero scalar is cancelled. When r=0 the pinned interval is empty and
the result reduces to V_j=1*V_j, even if a+3=0. For r>0 a zero or nilpotent
scalar may annihilate the value; these are included in the ring identity.

## The source sequence and target permutation

`pairSourceSequence x y t n` starts with x,y, then has n copies of 1,
and places t at index n+2. Its scalar evaluation is at stage n, hence has
arity n+3. Both free coordinates are untouched because n+2 is always at
least 2.

At stage j+2r, the single swap of positions j+2 and j+2r+2 moves the final
target into the base stage's evaluation slot. Both positions have value 1
in the sequence before its target update, which is why transporting the
update through this swap gives the exact base sequence. This equality is
proved as an equality of sequences, then transported through the finite
tuple extension using locality. The finite permutation stays inside the
actual arity j+2r+3. When r=0 the two positions coincide and the swap is
the identity; no distinct-position premise is imposed.

N16 symmetry supplies this actual argument permutation. The proof does not
replace the native source order by an assumed equivalent partition. It
therefore binds the repeated-pair formula to the precise order x,y,ones,t.

## Even and odd specializations

| Source stage | Input count before target | Base | Scalar before the base power |
| --- | --- | --- | --- |
| 2r | m=2r+2 | S3(x,y,t) | ((a+3)²)^(r*4^r) |
| 2r+1 | m=2r+3 | S4(x,y,1,t) | ((a+3)^4)^(r*4^r) |

In both rows the base is raised to 4^r. The generic laws through the odd
S4 base hold over every commutative ring, including the zero ring and all
characteristics. No nonsingularity, characteristic restriction, or
a+3≠0 premise is hidden in these statements.

For the rational odd formula, the coefficient ring is a field and t≠1 is
explicit. Put phi=(t+a+2)/(t-1). The literal S3 coefficients satisfy

    S3(1,t,Z) = ((t-1)Z-(t+a+2))²
      = (t-1)²*(Z-phi)².

The first displayed square is an elementary coefficient identity; the
second form uses exactly the nonzero denominator t-1. The source proves
the top, linear, and constant coefficient equalities before invoking the
padded quadratic root-evaluation theorem. That theorem contributes the
leading scalar ((t-1)²)^2=(t-1)^4, retaining prescribed degree two for the
other S3 even when its actual degree drops. Consequently

    S4(x,y,1,t) = (t-1)^4 * S3(x,y,phi)².

Raising this expression to 4^r gives the final formula

    ((a+3)^4)^(r*4^r)
      * (t-1)^(4^(r+1))
      * S3(x,y,phi)^(2*4^r).

The target translation, denominator factor, and both powers are exact.
At r=0 this recovers the S4 base formula. At r=1 it gives the stage-three
factor (a+3)^16*(t-1)^16 and S3 power eight, matching the written source
specialization. For either parity, the final S3 power is 2^(m-2).

The t≠1 guard cannot be discarded: over Q with a=0,x=0,y=1,t=1, the
actual S4(x,y,1,1) is 81 by the existing order-two formula, whereas the
displayed rational expression with its (t-1)^4 factor would be zero.
Conversely, no a+3≠0 guard is needed for the identity itself. Nonvanishing
of a scalar or of a selected target remains a separate application premise.
These are written boundary checks; no additional finite execution was needed.

## Exact-source qualification

The proof worker ran
`lake env lean -o .lake/build/lib/lean/N21SummationPairSpecialization.olean N21SummationPairSpecialization.lean`
under Lean 4.19.0 and Mathlib revision
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.
It exited zero in 11.083 seconds. The reviewer independently read the
complete source, checked the final source and N16 dependency hashes and
the pinned lake manifest, and matched all twelve distinct source audit
names to the twelve axiom lists in [compile.log](compile.log). All lists
are contained in `propext`, `Classical.choice`, and `Quot.sound`. No new
axiom, placeholder, target-equality assumption, or resource override occurs.

The compile-log SHA256 is
`4fbe25747f8b6108b5d8bba1b1b36b0ef438911320386ba8d1a2088d1098f323`.
[summary.json](summary.json) records exact execution and dependencies.
The reviewer started no Lean process and changed no proof source.
Hosted CI and integration/publication remain parent-owned gates.

The raw multivariate specialization and actual normalized-source adapter
are not supplied by this module. Neither source/grid nonvanishing,
admissible target existence, native interpolation/DFT refinement, nor the
FEI/CurveModel growth premise follows from a scalar power identity alone.
No higher-summand slope or cryptanalytic performance claim is promoted.
