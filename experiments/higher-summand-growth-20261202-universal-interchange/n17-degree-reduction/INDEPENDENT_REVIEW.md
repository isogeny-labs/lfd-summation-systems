# Independent review: prescribed left-degree reduction

Lead: LFD-HIGHER-SUMMAND-GROWTH. Parent PR: #365.
Reviewer: `/root/interchange_review`, separate from the source author and
the sole Lean execution owner.

**Verdict: pass for the five exact degree-reduction statements and their
local kernel qualification.** The reviewed source is
`formal/N17PaddedDegreeReduction.lean`, SHA256
`33177eb52181f68f2244e53e2c9f835e33e138a5f1f5ca892fc76552d6276864`,
Git blob `34738fdae4c438a2fbe0d8a8241b39e56b9dffde`.

## Exact identities

For every commutative ring R and coefficient sequences F,G, the one-step
law is

    F(d+1)=0 ⇒ Res_(d+1,2)(F,G) = G(2)*Res_(d,2)(F,G).

For a polynomial P and bounds P.natDegree≤r≤d, the final endpoint is

    Res_(d,2)(P.coeff,G)
      = G(2)^(d-r)*Res_(r,2)(P.coeff,G).

The right prescribed degree stays two. The factor records exactly what
would be lost by dropping the left padding. The endpoint does not silently
identify the two resultants, require P to have exact degree r, or require
G(2) to be a nonzero unit. Coefficient tails beyond the displayed bounds
retain the same existing padded semantics.

## First-column expansion and sign

The larger matrix has size d+3. Its first column is zero in the first F row
by F(d+1)=0, zero in the shifted second F row by its guard, G(2) in
zero-based row 2, and zero in all later G rows by their shift guards.
This is exactly the statement of `paddedMatrix_succ_two_firstColumn`.

Expanding down that column leaves the cofactor of row 2, column 0. Its sign
is (-1)^(2+0)=+1. No resultant-input swap or parity assumption on d is used.
The surviving row is present even at d=0, since the original matrix still
has three rows.

Deleting that row and the first column retains the original relative row
order. The first two rows become the F rows of `paddedMatrix d 2`; the
remaining rows become its G rows. In the new row 1, column 0, the original
matrix contributes F(d+1), while the smaller shifted row requires zero.
The proof correctly uses hF for this boundary entry as well as for the
first-column expansion. Other coefficient-index equalities are established
only inside their corresponding guards; no unguarded natural-subtraction
index is substituted into a coefficient function.

## Iteration and degenerate cases

The additive induction proves the factor G(2)^s when the prescribed left
degree is r+s. At each successor, the needed coefficient P.coeff(r+s+1)
vanishes because P.natDegree≤r. Setting s=d-r uses the separate r≤d
hypothesis to recover r+(d-r)=d. The proof never subtracts degrees without
that order condition.

| Case | Consequence of the exact statement |
| --- | --- |
| d=0 in the one-step law | A constant left input c gives Res_(1,2)=G(2)*c² and Res_(0,2)=c². |
| d=r | Exponent zero gives the identity factor 1, including when G(2)=0. |
| G(2)=0 and d>r | The larger padded determinant vanishes. |
| P=0 | The first two F rows vanish; all relevant determinants are zero. |
| Actual degree strictly below r | The bound is still valid; r remains a permissible intermediate prescribed degree. |
| Zero ring or zero divisors | Included by CommRing; no field injection, division, or cancellation occurs. |

For a written sign/padding check, take P=2 over Z and G(2)=3.
The degree-(1,2) matrix has rows (0,2,0), (0,0,2), and (3,G(1),G(0));
its determinant is 12, whereas the degree-(0,2) determinant is 4.
The factor is +3. Reducing this example modulo 12 gives nonzero G(2)=3
and a nonzero smaller determinant 4, while the larger determinant is zero.
Thus a later nonvanishing proof must use its domain property as well as
nonzero factors; this all-ring identity alone does not supply cancellation.
These are written boundary checks, not additional experimental executions.

## Exact-source qualification

The proof worker ran
`lake env lean -o .lake/build/lib/lean/N17PaddedDegreeReduction.olean N17PaddedDegreeReduction.lean`
under Lean 4.19.0 and Mathlib revision
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.
It exited zero in 4.027 seconds. The reviewer independently read the final
source, verified its hash, matched all five distinct source audit names to
the five lists in [compile.log](compile.log), and checked the N8 source and
lake-manifest hashes against [summary.json](summary.json). All five lists
contain only `propext`, `Classical.choice`, and `Quot.sound`. No placeholder,
new axiom, exact-degree surrogate, or resource-limit override is present.

The compile-log SHA256 is
`cb8e4ec6eb8f51ef440eda2cd0aeaca58c35047a2aa9843351522731a5a797e7`.
The reviewer started no Lean process and performed no new scientific
control run. Integration and hosted CI remain parent-owned gates.

For the planned canonical nonvanishing induction, r may be chosen as
P.natDegree. In the S3 tensor the right top coefficient is (u-T)², so its
extra factor is (u-T)^(2*(d-r)). Its nonvanishing over a field polynomial
ring and nonvanishing of the smaller resultant must be proved separately.
This component alone establishes neither higher-family nonvanishing,
whole-grid nonvanishing, target existence, nor the growth theorem.
