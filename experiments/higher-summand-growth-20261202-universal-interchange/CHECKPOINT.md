# Universal padded interchange — local kernel qualification

Parent tracking PR: #365. Source baseline: `66b8ea87280ea85918d274f0f051b0460dbd2f0e`.

## Accepted local result

`formal/N11PaddedInterchangeDescent.lean` proves
`HigherSummandPaddedProbe.interchange_canonical` for every `CommRing R`,
every natural `d`, and arbitrary coefficient functions `F`, `L`, and `Q`:

```lean
paddedResultant (2*d) 2 (interchangeLeftInner d F Q).coeff L =
  paddedResultant d 4 F
    (paddedResultant 2 2 (interchangeQz Q)
      (fun j => Polynomial.C (L j))).coeff
```

The statement has no splitting, domain, nontriviality, characteristic,
nonzero coefficient, or exact-degree hypothesis. The matrix sizes are the
original prescribed sizes. The canonical inner right resultant keeps Qz
first and the constant L coefficient family second.

## Evidence

- Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Source SHA256: `a93f3f07d87a6846550b7b48387466e485b9513fa705ec5dd09c70ecd44308da`.
- Source Git blob: `b48a5cf9f60fdb837d7d29294538fb89ac8e6ef4`.
- Actual command: `lake env lean -o .lake/build/lib/lean/N11PaddedInterchangeDescent.olean N11PaddedInterchangeDescent.lean`.
- Exit 0; elapsed 6.027 seconds. All 13 expected declaration names appeared
  exactly once. Each axiom set is exactly `propext`, `Classical.choice`, and
  `Quot.sound`.
- `compile.log` is the captured command output. `summary.json` binds the
  source, imported N8/N9/N10 sources, pinned dependency manifest, compiler,
  axiom lists, and log hash. The importable N11 artifact was produced.
- No project axioms, placeholders, native-decide calls, heartbeat overrides,
  or recursion-limit overrides occur in N11.
- After root registered N10 and N11 as library roots, `lake build
  PaddedResultantProof` exited 0 in 11.959 seconds. The captured
  `integration.log` reports 2,939 targets and successful N10/N11 builds;
  its hash and the registered lakefile hash are bound in `summary.json`.

The first two exploratory compiler runs exposed only adapter errors:
coefficient-function eta rewriting, explicitly specifying the finite product
function, avoiding a rewrite of the polynomial inside its own leading
coefficient, and giving specialization lemmas for the three variable tags.
All were repaired without changing any theorem statement or hypothesis.
`failed-draft-diagnostics.log` preserves every reported error as transcript
excerpts. Those failed drafts are not qualification evidence.

## Proof structure

Eight naturality laws transport the padded polynomial, its two Q coefficient
orientations, three inner expressions, and both exact canonical outer sides.
They reuse N8's `map_paddedResultant` and Mathlib's polynomial coefficient-map
laws. No determinant expansion is repeated.

Two elementary adapters identify the existing Newton prefix with its finite
product and obtain the prescribed polynomial degree from a nonzero top
coefficient. The split-factorization adapter then applies Mathlib's
`eq_prod_roots_of_splits_id` and reindexes `roots.toEnumFinset`. Its occurrence
pairs retain root multiplicity, and its empty indexing set handles degree
zero.

The intermediate `interchange_canonical_of_top_ne_zero` embeds an arbitrary
integral domain into the algebraic closure of its fraction field, applies
N10's already proved split interchange, and reflects equality by injectivity.
The final theorem applies this intermediate result only to
`MvPolynomial (Nat ⊕ (Nat ⊕ (Nat × Nat))) Int`. Tagged variables supply the
generic nonzero top coefficients. `MvPolynomial.eval₂Hom` then specializes
all variables to the requested arbitrary-ring coefficients. Naturality
ensures that no generic nonzero or splitting assumption survives this step.

## Independent review and scope

The independent reviewer accepted the final statement's semantic fidelity,
canonical orientation, fixed dimensions, separation of intermediate domain
hypotheses, multiplicity handling, and degree-zero case. See the separate
`INDEPENDENT_REVIEW.md` for its source-bound conclusion and numerical controls.

This proves the generic elimination identity. It does not identify the
actual summation-recursion families, prove their grouping identity, establish
nonzero generic top coefficients for those families, prove full higher-
summand degree growth, or discharge prime-field target existence. Those are
the next source-adapter and growth obligations.
