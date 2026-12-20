# Balanced-scroll orbit and weighted CRT deterministic replay

Lead LFD-ECC2K130-JACOBIAN, 2026-12-14 UTC. Scope: qualify the inherited conditional counting theorem, not the inherited geometric realization criterion. No new geometric exclusion or target computation.

## Custody and frozen input

#523 open draft, prior head 1e0f05e296e1d19c83d2ffa6234b6d7f67d2a17e, ACTIVE claim a021fb3088108d192a5edae52dd3db25c4ac4c06; source commit e514a7f78c82aaec82d804cc0805143aa1804fcb, source blob 0ebea9cf4fd1a3cd5fc81f9096ed88c138341970. Workflow execution head 12ede772b4e1b3616dbf0b218a0a20c428bd58c0. #165/#168/#173 confirmed merged; open Jacobian search identifies #523. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs/session-log scoped AGENTS 404. Main canonical 969c27251551f75bcf1c494cf0d72c4b5fc42a01; inherited balanced proof 80f654070d3c6a7915f7b5133c78a7829b7293b4. Workspace #432 claim 7eaf51db8b999a58f8da46a0f2383b0c07aae565. Live KB and knowledge READMEs, exact lead code searches (empty in both), workspace history survey f333372088d5594863730105a074b84431d4ebb9 and recovery path found; dedicated retrieval and atlas service not exposed. No random seeds needed: exhaustive deterministic treatment, no frozen edits.

## Executed checks

[Source](2026-12-14-jacobian-balanced-character-count-check.rs), [workflow](../../.github/workflows/jacobian-balanced-character-count-receipt.yml). Rust 1.85.1 (4eb161250 2025-03-15), ubuntu-24.04; checkout action pinned to 3d3c42e5aac5ba805825da76410c181273ba90b1. Command: rustc +1.85.1 --edition=2021 --test SOURCE -o CHECKER; timeout 120s each for compilation and execution, execution under ulimit -v 524288, CHECKER --test-threads=1 --nocapture; job timeout five minutes. [Run 49286892100](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49286892100), job 151643824152, success, both tests passed, 0.82s reported test duration (not benchmark). Source blob checked against checkout HEAD and workflow literal, source SHA256 rechecked. Actual stdout:

```
direct_counts=[0, 9, 0, 9, 0, 9, 0, 0, 9, 0, 9, 0, 9, 0, 0, 0] rejected=4554 full_v_residues=9 fourier=288 zero_frequency=310
weighted_cases=122560 repeated_bad_frequency_elements=560 additive_unit_controls=42
test result: ok. 2 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.82s
```

Direct box at n=5, irreducible P=t^9+t^4+t^3+t+1: every B,V,E of degree <=5 with V nonzero, D recovered by exact division; V=0 impossible since P irreducible degree nine. 4608 determinant tables, 54 pass inherited finite matrix and infinity projector gates and 4554 reject. Each of six idempotents has 9, all six constant conjugations preserve pass and determinant. Independent full-V residue enumeration has 9 passing b, hence 6*9=54; five-bit Fourier numerator 288=32*9. Zero-frequency 310 differs from total 288: signed correction is genuinely nonzero in this small control. The direct finite matrix check uses trace and determinant of the closed-place Frobenius product (order three), not the rational cubic formula. The gate is inherited, not independently derived from geometry.

Exhaustive degrees 5,6,7: 122560 element-frequency comparisons between direct finite functional and weighted top-coefficient reciprocity; 560 comparisons include repeated bad cubic factors and nonzero finite frequency; 42 additive unit sums equal polynomial Mobius including nonsquarefree cases. This checks the weighted CRT identity even at bad primes; it does not directly recompute the aggregate analytical majorant or verify the genus-130 input geometry. Prior executed middle-scroll stationary-phase/squareful controls remain the supporting evidence for inherited estimates.

Artifact [16749724177](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49286892100/artifacts/16749724177), 1761 bytes, API and upload log SHA256 5774ee29d01a52050114bde9b95e105d2907bb4e2bac8b2ee64b1b2e62a2874e. Actual ZIP bytes not checked this iteration.

## Open threads

Verify archive bytes and independent geometric assumptions; next higher-place splitting/finite branch or actual tuple. All three scroll counts remain conditional. No target tuple, dispatch, independent scientific reviewer, aggregate CI or standing change. Local git DNS failed, Rust/cargo absent on PATH; connected GitHub and pinned hosted control succeeded. GPT-6.2, exact build/effort/provider session/cap unknown; no delegation or effort override; peak one coordinator and one hosted control job, zero delegates. General realization open; keep draft.
