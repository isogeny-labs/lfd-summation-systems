# N18: literal S3 polynomial nonvanishing

Lead: LFD-HIGHER-SUMMAND-GROWTH. Parent PR: #365.
Source author: `/root/interchange_review`. Lean execution owner:
`/root/interchange_proof`. The root coordinator owns the independent review.

## Qualified component

For every field K, parameters a,b and coordinates x,y, the actual N12
coefficient polynomial satisfies

    (2 : K) ≠ 0  and  4*a^3+27*b^2 ≠ 0
      ⇒ s3Polynomial a b x y ≠ 0.

The theorem allows coincident coordinates, a zero leading coefficient,
and characteristic three. It does not assert that every evaluation of
this nonzero polynomial is nonzero. No geometric surrogate, elliptic-curve
point construction, or Semaev zero-set property replaces the literal
`s3Polynomial` in its statement.

The six-field gate in [PROOF_MAP.md](PROOF_MAP.md) was written before source
edits. [candidate-inputs.json](candidate-inputs.json) records the first
source and dependency hashes before compilation.

## Proof and exact hypotheses

The stronger helper proves that, under two_ne, a zero S3 polynomial forces
x=y, a=-3*x² and b=2*x³. It extracts the three actual coefficients through
N12 `s3Polynomial_coeff`. The top coefficient (x-y)² vanishes only when
x=y. The next coefficient then gives -4*(x³+a*x+b)=0. Only 2*2 is
cancelled, using the explicit two_ne hypothesis.

Writing E=x³+a*x+b and C=(x²-a)²-8*b*x, the identity

    (3*x²+a)² = C + 8*x*E

forces 3*x²+a=0. The field's absence of zero divisors is used to eliminate
the square; the proof never divides by 3. Substituting a=-3*x² and
b=2*x³ gives 4*a³+27*b²=0, contradicting the stated hypothesis.

The exact characteristic-two guard uses ZMod 2 with a=0,b=1,x=y=0.
Its S3 polynomial is zero although the displayed discriminant expression
is nonzero. This certifies that dropping two_ne would change the endpoint
to a false assertion. The two modular facts in that guard are proved by
ordinary kernel `decide`; no native evaluation axiom is used.

## Execution and source binding

The first compile proved the two positive declarations but left modular
arithmetic goals in the negative guard. Its unqualified output is retained
in [attempt-1.log](attempt-1.log). The repair only supplied the two closed
ZMod 2 facts; neither positive proof nor any theorem statement changed.
[candidate-repair-1.json](candidate-repair-1.json) records that transition
before recompilation. The failed attempt is not qualification evidence.

The final command was

```text
lake env lean -o .lake/build/lib/lean/N18S3Nonvanishing.olean N18S3Nonvanishing.lean
```

It exited zero in 3.849 seconds with Lean 4.19.0 and Mathlib revision
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.
The exact final source is `formal/N18S3Nonvanishing.lean`:

- SHA256: `76f9fa63a69e874ff06f5943440a8009e4454e9a830a63fdf7d9f4f9ad792ef3`.
- Git blob: `8c5ad8b794862ccf8675bf50e4691eef84f01041`.
- Compile-log SHA256: `984fed6163b0696078c6501652b81fdbf20f6e4a8c5cfab8e6b750559d8da63a`.

[summary.json](summary.json) and [compile.log](compile.log) bind that exact
source to three successful axiom audits:

| Declaration in HigherSummandRecursion | Qualified result |
| --- | --- |
| `s3Polynomial_eq_zero_forces_singular` | Literal zero polynomial forces x=y and the singular parameters. |
| `s3Polynomial_ne_zero` | Requested nonzero-discriminant, two_ne endpoint. |
| `characteristic_two_nonzero_disc_zero_s3` | Exact counterexample to omitting two_ne. |

All three use only `propext`, `Classical.choice`, and `Quot.sound`.
The source author rechecked the final source/log hashes, exact audit names,
N12 dependency hash, and pinned manifest against that receipt. No source
author Lean process, extra finite scientific run, resource-limit override,
manifest change, paid compute, or GitHub mutation was performed.
Independent review, repository integration, and hosted CI are separate
parent-owned gates.

## Remaining applications

This is the S3 base polynomial nonvanishing lemma. The higher-arity family
still needs a separate induction, with actual-degree padding reduction and
root-product factors handled explicitly. Even a nonzero higher polynomial
may vanish at many targets. Whole-grid nonvanishing, admissible target
existence, native interpolation/DFT correspondence, the normalized slice,
and the analytic growth premise require further proofs. No full
higher-summand theorem, improved slope, or cryptanalytic performance claim
follows from this component alone.
