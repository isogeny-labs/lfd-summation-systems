# N35 independent source and qualification review

Reviewer: `/root`, independent of source author `/root/interchange_review`.
Verdict: **pass for the stated actual function-field base-change and
differential/Wronskian transport laws**. This review performs no Lean
rerun; actual execution is the sole proof worker's source-bound receipt.
The continuing task is now PR #370; the original gate under PR #365 is
retained as its historical planning record.

## Exact reviewed source and execution

`formal/ICFallDegrees/GrowthEllipticBaseChange.lean`

- SHA256: `5f8e186bc6f4c98f552afdd8d5979f36a6cee2c552b31ee4e6acc0fb80e4025e`
- Git blob: `c62c3c05f57f0a34ade5b56b7ed937e8177056d3`
- Final execution: exit zero, 13.402 seconds, 18 printed answers, no warnings.
- Summary SHA256: `2ee7f3e1a1740cde11acfb78067606da8f51740bc66ff3056e60b3c81ba2af5f`
- Compile log SHA256: `614b8be70673024111d149a4b6deba6e0cfa1d457f4aab0b762ba4a59ad92be1`

Root recomputed the source SHA and Git blob, log hash, manifest hash,
complete direct-project-import set and both dependency hashes. The exact
18 names and individual axiom answers match the summary, with no duplicate
answers and only propext, Classical.choice and Quot.sound. The current
source contains no placeholder, added axiom, native evaluation, unsafe
declaration or resource-limit override.

## Mathematical and source fidelity

The coefficient homomorphism maps the existing coordinate quotient through
Mathlib's CoordinateRing.map. The private equality transport changes only
the notation for the mapped short-curve parameters; it introduces no new
curve model. Injectivity is inherited from the existing coordinate-map
theorem and field inclusion. IsFractionRing.lift then constructs the map
between the two actual standard function fields, with the exact extension
identity proved on every coordinate-ring element.

The images of x, y, base constants, the secant companion and N27 monomials
are their literal coefficient-mapped expressions. Total division is mapped
by ring-hom laws, so the algebraic image statements correctly need no
target-point nonzero guard. Those guards remain necessary in the later
geometric height application.

Differential compatibility is not inferred merely from injectivity. It is
proved for the actual unscaled N28 derivations by transporting N31's exact
P(x)+Q(x)y derivative formula using polynomial derivative naturality, then
applying the actual quotient rule to every fraction. The finite iterates
and matrices consequently map entry by entry. RingHom.map_det and
injectivity preserve a determinant already proved nonzero.

The prime-field endpoint keeps p prime and p>2, and uses independence over
the original standard field's actual p-th-power subfield. N34 supplies the
original nonzero Wronskian before any extension. No independence over the
larger field's p-th powers is asserted or required. Empty families, zero
fractions and all characteristics in the generic map laws are retained.

## Candidate repairs and limits

Root read the original full candidate, the exact first-to-final diff and
the repair record. The changes isolate two generic ring-hom calculations,
retain a basis expression until its named theorem applies, normalize the
coordinate conditional and mapped numerals, and explicitly include the
already gated hp premise. No hypothesis-free prime endpoint qualified;
there is no removed exception, substituted function field or assumed
derivation compatibility.

The result supplies no valuation descent, global finite support, product
formula, common pole divisor, height, spread or FEI. Those remain separate
components. In particular, extending constants is not replacing the
function field by its algebraic closure. The later use may choose an
algebraically closed coefficient field while retaining its genuine curve
function field.
