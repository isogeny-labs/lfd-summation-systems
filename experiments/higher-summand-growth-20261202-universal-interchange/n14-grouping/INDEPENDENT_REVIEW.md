# Independent review: grouping and the final order-two pair

Lead: LFD-HIGHER-SUMMAND-GROWTH. Parent PR: #365.
Reviewer: `/root/interchange_review`, separate from the proof author.

**Verdict: pass for the six exact N14 statements and their local kernel
qualification.** The reviewed source is `formal/N14SummationGrouping.lean`,
SHA256 `d921742378a127706ad0c9a6ecdfa00c842cbe12216932f6f0f7b0a49878cf69`,
Git blob `a17465a69248136f04b5aebfdf17c9edf564e4de`.
This is a grouping and specialization component. It does not establish
all-argument symmetry, the native source binding, or the growth theorem.

## Source-bound S4 and canonical orientation

`paddedResultant_s3_s3` uses the actual N12 S3 coefficient sequences.
Unfolding the existing padded determinant and `matrix_two_two` gives the
existing four-by-four descending-row matrix, and
`HigherSummandS4Probe.det_quadratic_padded` gives the existing S4 formula.
No same-named replacement S4 is silently substituted. The stage-one value
is then explicitly bound to S4 on u(0),u(1),u(2),u(3).

For the inner determinant, `canonical_s3_inner` keeps Qz first and C(L)
second. N12's Qz tensor bridge gives the first S3 with arguments (r,X),
and coefficient naturality identifies C(L) with S3(s,t). The resulting S4
has arguments (r,X,s,t). The already-qualified first-pair swap gives
exactly S4(X,r,s,t). This step is a polynomial-ring identity, not an
inference from scalar evaluations.

## Double recursion and argument indices

Write P_j for the canonical polynomial and V_j for its scalar value, so
V_j has arity j+3. Two right-recursion steps give

    V_(j+2) = Res_(2d,2)(coeff Res_(d,2)(P_j,Q), L),
    d = 2^(j+1), Q = S3(u(j+2),W,Z),
    L = S3(u(j+3),u(j+4),W).

N11 then gives exactly

    V_(j+2) = Res_(d,4)(P_j.coeff,
      coeff S4(X,u(j+2),u(j+3),u(j+4))).

The Lean proof performs this rewrite with the explicit arithmetic equality
2^(j+2)=2*2^(j+1). The old prefix remains u(0),...,u(j+1).
The remaining old scalar evaluation slot is u(j+2). The total argument
count is j+5, matching V_(j+2); there is no shifted-stage or dropped-slot
error. Both intermediate and outer matrix dimensions remain prescribed
after leading coefficients or other inputs specialize to zero.

## Order-two specialization and scalar exponent

The inherited ring identity for S4 specializes b=-1-a and the final two
S4 arguments to 1. Its polynomial-ring instance is

    S4(C(a),C(-1-a),X,C(t),1,1)
      = C((a+3)^4) * (X-C(t))^4.

N13 evaluates the prescribed degree-(d,4) resultant against this quartic,
giving ((a+3)^4)^d * P_j(t)^4. N12's reconstruction theorem replaces the
padded coefficient encoding of P_j by P_j itself. With t=u(j+2), the
remaining evaluation is exactly V_j. Consequently the final theorem is

    V_(j+2)(a,-1-a,u)
      = ((a+3)^4)^(2^(j+1)) * V_j(a,-1-a,u)^4,

under precisely u(j+3)=u(j+4)=1. The exponent of a+3 is equivalently
2^(j+3). It is not merely 4, and the power of the smaller scalar value is 4.

The specialization uses no division, exact-degree, field, nonsingularity,
or nonzero-scalar premise. If a+3=0 or is nilpotent, the same determinant
identity holds. The phrase order-two describes the algebraic specialization
b=-1-a at coordinate 1; this module does not assert existence or order of
an elliptic-curve point over every coefficient ring.

As a hand check, take a=0,b=-1,j=0 and the sequence (0,1,2,1,1).
V_0=S3(0,1,2)=16. The formula gives 3^8*16^4=429981696.
Directly, P_1(Z)=(16Z²+4Z+16)² and S3(1,1,Z)=9, so the prescribed
degree-(4,2) determinant is 256²*9^4, the same value. Stripping the second
input to degree zero would lose the factor 256². This is a written
convention check; no additional experimental run was needed after the
qualified N11/N12 controls and the exact N14 audit.

For a future repeated-pair adapter starting at stage j, set
c=(a+3)^(2^(j+1)). Appending r pairs then has the existing `pairIterate`
recurrence with factor c^(4^(r+1)) at its next step and closed expression
c^(r*4^r)*V_j^(4^r). This observation is a roadmap, not a new N14 theorem.
If the source places a fixed target after the pinned pairs, reordering that
target into the N14 final-pair arrangement still requires symmetry.

## Qualification evidence and limits

The proof worker ran
`lake env lean -o .lake/build/lib/lean/N14SummationGrouping.olean N14SummationGrouping.lean`
under Lean 4.19.0 and Mathlib revision
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.
The command exited zero in 5.129 seconds. The reviewer independently read
the final source, checked its hash, matched the six distinct printed
declaration names to the six axiom lists in [compile.log](compile.log), and
checked all N12/N13/S4 dependency and lake-manifest hashes against
[summary.json](summary.json). Each axiom list contains only `propext`,
`Classical.choice`, and `Quot.sound`. No placeholder, new axiom, or resource
limit override occurs in the source.

The compile-log SHA256 is
`0bb73890828263b86b5b888f964d549c3409e8db63e3d0bad6643ddbf92af83e`.
The reviewer ran no Lean process and made no changes to proof sources.
Hosted CI and integration/publication remain the parent task's gates.

All-argument symmetry, the native first-pair grouping equality, every
coordinate's degree/support bound, actual interpolation/DFT refinement,
nonvanishing and target existence, and the analytic growth premise remain
separate obligations. A quartic recurrence with a possibly zero scalar is
not a nonvanishing or source-unit statement.
