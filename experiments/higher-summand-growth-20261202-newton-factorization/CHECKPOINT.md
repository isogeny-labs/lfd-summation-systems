# Corrected Newton factorization and split-root resultant

Lead `LFD-HIGHER-SUMMAND-GROWTH`; task tracking PR #331; December 2, 2026.

## Result

The corrected matrix equality is now proved, rather than assumed.
For every commutative ring R, arbitrary natural numbers d and e, scalar a,
coefficient functions F,G, and root sequence alpha, put

P = paddedPolynomial(d,F), Q = paddedPolynomial(e,G),
B_j = product(r<j, X-alpha_r).

Under the explicit source hypothesis P=C(a)B_d, the new module proves

    shiftedNewtonRowMatrix * paddedMatrix
      = newtonProductMatrix * newtonBasisMatrix

and therefore

    paddedResultant(d,e,F,G) = a^e * product(j<d, Q(alpha_j)).

This is the prescribed-degree split-root formula. No actual-degree
stripping occurs. The statement requires neither distinct roots nor a
field, integral domain, nonzero leading scalar, or nontrivial ring. It
includes d=0, e=0, zero P/Q, repeated roots, and zero divisors.

The root-product formula is classical; this result supplies the missing
specialization-compatible formal bridge in the existing proof development.

## Evidence

- `formal/N9PaddedRootProduct.lean` contains nine new qualified declarations.
- Pinned Lean 4.19.0; Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
- `lake env lean N9PaddedRootProduct.lean`: exit 0, nine allowed axiom lists.
- `lake build PaddedResultantProof`: exit 0, both registered roots built.
- Canonical prohibited-source scan passed for all 290 current Lean source
  files. No new placeholders, axioms, native evaluation, or raised limits.
- The imported N8 baseline was independently rebuilt and its 39 printed
  axiom lists checked. All nine package commits match the locked manifest.
- Independent worker review checked the complete written proof, exact
  final Lean source, nine matching axiom lists, and the registered build log.
- Rust controls passed 1,500 integer fixtures and their 6,000 residue-ring
  reductions modulo 1,2,6,7; three negative controls were rejected.
- A separate arbitrary-integer checker passed 1,920 cases, using a signed
  permutation determinant rather than Bareiss. These are finite regression
  checks, not a replacement for the universal kernel proof.

The Lean source SHA256 is
`ee9dfd2a7457ed74ee90702c8fe8cf45e8c2cdd33c804757f458795bd89b5e4d`.
`lean-receipt.json` and `controls-receipt.json` bind the sources and logs.
`INDEPENDENT_REVIEW.md` explains the hypotheses, bijections, edge cases,
negative controls, and exact-source review. Earlier compile diagnostics
are retained in `diagnostics-first.log` and `diagnostics-second.log`.

## Replay

From the repository root, with the pinned Lean toolchain installed:

```sh
cd formal
lake exe cache get
lake build PaddedResultantProof
lake env lean N9PaddedRootProduct.lean
```

From this experiment directory:

```sh
rustc --edition=2021 -C overflow-checks=on check.rs -o /tmp/lfd-newton-check
timeout 60 /tmp/lfd-newton-check
python3 review_controls.py
```

The Rust source was executed with Rust 1.100.1; CI repeats its deterministic
outputs using the repository's installed Rust 1.90.0. The YAML freezes the
Rust input profiles, controls, resource bounds, and observables; that grid
uses no RNG. The independent Python reviewer controls use the fixed seed
20261202 recorded in their source and JSON. Neither check makes a
distributional or performance claim.

## What remains open

This closes the corrected matrix factorization and root-product component.
Generic elimination interchange still needs a formal bridge from the two
padded eliminations. The next proof work is to combine this formula with
the qualified degree and naturality bounds, retaining every prescribed
degree, then establish canonical recursion/grouping and the actual
arbitrary-summand source specialization. Prime-field target existence and
review of the complete higher-summand theorem remain open. This result
does not establish a sharper growth slope or an ECDLP runtime improvement.

## Run and publication record

Model: GPT-6 Astra Pro; exact runtime version and thinking setting are not
exposed. Run hash `rh1-78b4f8e102b0e050`; session workspace `0fa0dde44471`,
task `higher-summand-newton-factorization-20261202`. Peak concurrency was
four workers: coordinator, runtime setup, proof implementation, independent
review. One Lake process was owned at a time. No paid compute was started.

The source task was recorded before implementation in tracking commit
`b89b0db8e075df709a6d2024feac55eaa921d713`. The full repository CI gate is
separate from these completed local checks; its current status belongs in
the final PR run report. No manual bypass or force merge is requested.
