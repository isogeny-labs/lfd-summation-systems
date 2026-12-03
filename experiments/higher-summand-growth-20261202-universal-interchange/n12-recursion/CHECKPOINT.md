# Canonical summation recursion: local qualification

`formal/N12SummationRecursion.lean` now supplies the actual canonical
right-pair polynomial family over every commutative ring. Its stage j is
S_(j+3); its polynomial consumes j+2 prefix entries, and scalar evaluation
uses entry j+2. The prescribed successor degrees are (2^(j+1),2).

The 24 audited declarations prove the literal S3 base/coefficient tensor,
the tensor's orientation and symmetry, exact source-form polynomial and
scalar recursion, coefficient-map naturality, finite-prefix dependence,
last-variable degree at most 2^(j+1), reconstruction from the prescribed
coefficient array, and polynomial recovery from the lifted scalar family
over R[X] evaluated at X. The latter uses ring-parametric naturality, not
agreement at finitely many field points.

## Exact receipt

- Source SHA256: `24ed87b4aa813087b6db6333361f79e80cbce8e17b1f195cb884ae1084521267`.
- Git blob: `c4c56b6116cb429d63bc70ed12d0f35d3a7cac1c`.
- Lean 4.19.0; Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Command: `lake env lean -o .lake/build/lib/lean/N12SummationRecursion.olean N12SummationRecursion.lean`.
- Exit 0 in 6.866 seconds. All 24 expected axiom lists are present exactly
  once and are subsets of {propext, Classical.choice, Quot.sound}.
- `compile.log` and `summary.json` bind the source, imported N11 source,
  dependency manifest, compiler, log hash, and declaration-level axiom audit.
- No placeholders, added axioms, native-decide calls, or limit overrides.

The earlier attempt logs are retained. Their errors concerned an overbroad
generic `apply_ite` simplification, explicit ring-hom numeral rewriting,
and eta expansion of the coefficient function. All statements retained
their intended scope. The final receipt has no warnings.

## Independent check and remaining scope

The independent review has accepted the source indexing, literal S3
orientation, locality, naturality, degree scope, and polynomial recovery.
Its frozen controls and exact-source verdict are in `INDEPENDENT_REVIEW.md`
and the separately owned control receipts. Those controls include exact
native-code comparisons under the distinct-interpolation-node bound d<p;
they do not prove general native interpolation correctness.

This component does not yet prove all-argument symmetry, equality with
the first-pair Rust recursion, a coordinate-support bound for every variable,
or the higher-summand growth theorem. N14 grouping specializes N11 next;
the all-ring symmetry induction and source specialization follow separately.
