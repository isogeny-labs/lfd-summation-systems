# N26 target transport: independent review

**Verdict: pass for the exact target expression, curve equation, and
nonzero-coordinate guards.** The ordinate and denominator powers are
correct. The result supplies the odd-stage E0 point required by the
existing local valuation constructions; it makes no group-law claim.

Reviewer: `/root/interchange_review`. Author and sole Lean compiler owner:
`/root/interchange_proof`. Parent PR: #365. The full frozen source and its
reused rational-coordinate laws were inspected independently. No Lean
process or additional scientific control was run for this review.

## Exact source and qualification

- Source: `formal/N26OrderTwoTargetTransport.lean`.
- Source SHA256:
  `7cbb47d109f2b7d5e74431dc5c76bc96b34638450f4117956e1bd31df032b47e`.
- Git blob: `ab47891faa2c78391812f6e8038de11b806a986d`.
- Command from `formal/`:
  `lake env lean -o .lake/build/lib/lean/N26OrderTwoTargetTransport.olean N26OrderTwoTargetTransport.lean`.
- Exit 0 in 3.387 seconds, Lean 4.19.0, Mathlib
  `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Final log SHA256:
  `c1eb1a591b43ee02d21160755be6c3f12d52c8e465ff81066aa4689883474009`.
- Summary SHA256:
  `5c414d8770172def752138080385a71a8ee47264f7069d9ec50add507b46dd6a`.

The four exact audit names match source, log, and summary in order, with
no duplicates. Their axiom lists contain only `propext`,
`Classical.choice`, and `Quot.sound`. Source, Git blob, direct project
dependency, manifest, and log hashes match the qualification receipt.
The accepted source and final log contain no placeholder, new axiom,
native evaluation, resource-limit override, error, or warning.

## Expression, sign, and powers

The source uses the same family as N21/N23,

    E_a: y^2 = t^3 + a*t - 1 - a,
    t' = (t+a+2)/(t-1),
    y' = -(a+3)*y/(t-1)^2.

`source_target_eq_rationalZ` reconciles only the numerator's addition
order with the existing `rationalZ a t = (t+2+a)/(t-1)`. It changes no
argument position or parameter. The denominator `t-1` is nonzero exactly
from the stated `t != 1` premise.

Squaring the ordinate gives denominator `(t-1)^4` and numerator
`(a+3)^2*y^2`; the negative sign disappears. Substitution of the original
curve equation and multiplication by the nonzero denominator gives the
claimed equation on the same E_a. The proof is a field identity and
does not divide by 2, 3, y, or a+3. In particular the equation remains
valid when a+3=0, when y=0, and in small characteristics if its explicit
t!=1 premise is satisfiable. Those cases are intentionally excluded
only when a subsequent nonzero guard needs the exclusion.

The sign of y' is fixed in the formal expression and in its consumers.
The equation alone would also hold for the opposite sign; this review
does not infer a choice of elliptic group operation from that equation.

## Guards and E0 specialization

For t'!=0, the guard theorem reuses the existing `rationalZ_ne_zero`
with t+a+2!=0. For t'!=1, it reuses `rationalZ_ne_one` with a+3!=0.
The ordinate is nonzero by its three explicit factors: a+3, y, and the
square of t-1. These are separate from the curve identity's weaker
premises.

At a=0 over ZMod p, p prime and p>5 imply 3!=0. The proof derives this
from cast divisibility and p>3. The input exclusion t!=-2 is exactly the
nonzero-numerator condition t+2!=0. Thus N25's y!=0, t!=1 and t!=-2
give

    y' = -3*y/(t-1)^2,
    y'^2 = ((t+2)/(t-1))^3 - 1,
    t' != 0, t' != 1, y' != 0.

The original t!=0 guard is not needed by this transport theorem; N25
also supplies it for the original target's function-field coordinates.
There is no hidden discriminant, global nonsingularity, or field-size
condition in the generic identity. Subsequent genus-one/height work must
supply its own global hypotheses. The transformed polynomial target is
exactly the one in N21's odd formula and N23's odd slice.
