# Canonical grouping and order-two pair: local qualification

`formal/N14SummationGrouping.lean` binds the canonical N12 recursion to
the already proved S4 formula and applies N11's arbitrary-ring interchange.
Its six declarations are locally kernel qualified over every commutative
ring, with no new nonzero, exact-degree, field, or curve hypotheses.

## Qualified endpoints

The actual scalar stage 1 is the existing `HigherSummandS4Probe.s4`.
Two right-recursion steps then give, with d=2^(j+1),

    V_(j+2)(a,b,u) = Res_(d,4)(P_j.coeff,
      coeff[S4(C(a),C(b),X,C(u(j+2)),C(u(j+3)),C(u(j+4)))]) .

The canonical inner is identified as an equality of polynomials. It retains
Qz first and C(L) second and uses the existing S4 first-pair symmetry to
put X in the first argument. No finite-field evaluation inference is used.

When b=-1-a and the final two arguments u(j+3),u(j+4) equal 1,

    V_(j+2)(a,-1-a,u) = ((a+3)^4)^(2^(j+1)) * V_j(a,-1-a,u)^4.

This follows from the existing order-two S4 identity in R[X], N13's
quartic evaluation theorem, and N12 prescribed-array reconstruction.
The formula permits a+3=0, including degenerate and zero-ring cases.

## Source-bound receipt

- Source SHA256: `d921742378a127706ad0c9a6ecdfa00c842cbe12216932f6f0f7b0a49878cf69`.
- Git blob: `a17465a69248136f04b5aebfdf17c9edf564e4de`.
- Lean 4.19.0; Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Command: `lake env lean -o .lake/build/lib/lean/N14SummationGrouping.olean N14SummationGrouping.lean`.
- Exit 0 in 5.129 seconds. All six axiom lists use only propext,
  Classical.choice, and Quot.sound. No warnings or source placeholders.
- `compile.log` and `summary.json` bind source, imports, compiler, manifest,
  and declaration-level axiom lists. The existing S4 source was also
  elaborated unchanged to an importable artifact; its separate receipt is
  retained in `prerequisite-s4/`.

The independent exact-source review is recorded separately. This module
does not yet prove all-argument symmetry, the first-pair native recursion's
correctness, multivariate coordinate-support bounds, or the full growth
theorem. In particular it pins the final two arguments; moving a differently
ordered source slice into that arrangement is the next symmetry obligation.
