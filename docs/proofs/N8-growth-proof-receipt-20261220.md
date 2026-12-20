# Growth theorem proof receipt — 2026-12-20

This document indexes the existing proof, not a new theorem or a new kernel run.
Source snapshot: [15c8046db6ab17b7394eea3f118962a1cc49ce8c](https://github.com/isogeny-labs/lfd-summation-systems/tree/15c8046db6ab17b7394eea3f118962a1cc49ce8c).
Manuscript blob `3beb84e97f4cde3209102eba4ce938097591f912` at [paper/curve-lfd-bounds.tex](../../paper/curve-lfd-bounds.tex).
The existing written proof is [N8-growth.md](N8-growth.md), blob `8b9bb286dde715568d67824ca7ccf2a370d8fa3f`. Its historical conditional Lean labels must not be confused with the newer formal results.

## Scope and evidence classes

| Result | Evidence and boundary |
| --- | --- |
| Two-summand N8 growth | Written general theorem in characteristic zero or sufficiently large positive characteristic, nonzero target abscissa. Its historical abstract curve-model reduction is kernel-checked conditional on its model. |
| Fixed order-two family | Theorem growthfixed in the current manuscript: for the specified E6 family, k ≥ 38 and 2^(k+1) dividing p−1, the strict lower bound floor((k−10)/14) holds for proper as well as unit ideals. The upper bound is k+2 in its stated setting. |
| Rational order-two family | Kernel-backed explicit prime cutoff, with excluded parameters, depth, and divisibility guards; see `GrowthRationalPrimeCutoff.rational_prime_growth`. Does not quantify over every prime at a fixed depth. |
| Non-order-two function field | Current manuscript distinguishes the function-field and pole-order propositions and native prime-field spread/FEI results from the still-written characteristic-zero general proof. No separate fresh replay here. |
| Every m, general curves | Written slice argument under its explicit shifted-target and characteristic guards; quantitative unit-ideal window has the unit-ideal premise. The transfer lemma is formalized; the all-curve target count is written. |
| Canonical E0 family, every m ≥ 2 | `HigherSummandGrowth.exists_prime_lfd_window`: kernel-backed existence family in sufficiently large primes and selected targets, k ≥ max(24,m), with the manuscript's lower/upper window. This is an existence result for that direct system, not a universal ECDLP complexity lower bound. |

## Source and historical audit bindings

- [HigherSummandGrowth.lean](../../formal/ICFallDegrees/HigherSummandGrowth.lean), blob `4c38d2b36a88ff17a7e123e425b2906cd55d9201`, contains the declaration `exists_prime_lfd_window`.
- [GrowthSlice.lean](../../formal/ICFallDegrees/GrowthSlice.lean), blob `f94bd14b09ed0ba46db331a836e36d279b28e452`, contains conditional slice transfer declarations.
- [SummandGrowthTransfer.lean](../../formal/ICFallDegrees/SummandGrowthTransfer.lean), blob `f64e443cb120ae98a86e426d575b949a99dde2de`, contains `map_closure_budget`.
- [verification.json](../../experiments/ic-lean/verification.json), blob `ec2623053436eb703ecd89ffa8617479dc5c13be`, reports Lean 4.19.0 and 689 default audited declarations. The entries for `ICFallDegrees.GrowthRationalPrimeCutoff.rational_prime_growth` and `ICFallDegrees.HigherSummandGrowth.exists_prime_lfd_window` list only Classical.choice, Quot.sound and propext. This is a historical audit; it is not a blanket claim that every declaration at this snapshot was audited in that run.
- Related landed paper PRs [#695](https://github.com/isogeny-labs/lfd-summation-systems/pull/695), [#696](https://github.com/isogeny-labs/lfd-summation-systems/pull/696) and [#686](https://github.com/isogeny-labs/lfd-summation-systems/pull/686) preserve scope, missing closures and publication checks.

## Remaining checks

Keep the existing manuscript and proofs intact. Independent reviewers should bind the source hashes to a clean Lean 4.19.0 build and the corresponding axiom audit; check the nondefault growth declarations separately, preserving failed or censored runs. Retain the distinction between written arguments, kernel-backed theorems and finite closure certificates. No claim of a general lower bound on all ECDLP algorithms, every presentation, or a concrete named production curve follows from these statements.

Run record: GPT-6.2, exact model build and effort unavailable, one coordinator, zero delegates. Read-only source and historical receipt inspection completed; no local Lean toolchain, fresh kernel verification, paid jobs, or external review in this session. No proof source changes.