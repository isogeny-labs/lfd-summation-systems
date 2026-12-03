# Independent implementation review

Lead: LFD-ECC2K130-NONGALOIS-COVER. Tracking PR: #335.
Review date: 2026-12-02. Reviewer: independent assistant subagent, separate from the implementation author. This is a source and mathematical review with executed finite Rust controls; it is not Lean/kernel verification or a human review.

## Disposition

PASS for the bounded frozen k=2,3 carry preflight, with the qualifications below. No unresolved correctness defect was found after the cap-output correction. The filter conservatively preserves power traces modulo 2^k. Its retained support and SCC counts are not exact nonzero-trace support and are not a recovered signed numerator.

Reviewed final source:

    valuation_preflight.rs
    SHA256 2ffb2314d437d36d5edbc7d8b8bc1c6d2264865240006dbaa8a74b8f755b80eb

Independent oracle:

    reviews/dense-oracle.rs
    SHA256 0a9fe227aee7c7a7ee998abac4ae735a799db583038597526c7016deab497be1

The source was reviewed first at a56c4668e14a5ce2e36b22fb716ac4212d51ba4228c2adfbfd58dbe85e1004fd. The final revision changes cap reporting and formatting; the finite oracle was rerun against the final bytes above.

## Proof-to-code checks

1. **Quotient lower bound.** Each real edge c->d has unique exponent e=2d-c and coefficient G_e. Reducing c,d modulo q=2^(k-1) gives a quotient edge with cost at most v2(G_e). The implementation merges quotient contributions by minimum valuation, never by coefficient addition. Thus quotient cancellations cannot remove a lower-cost possibility. Allowing residue paths that are not realizable inside the actual box only weakens the filter.
2. **Return paths.** Truncated Floyd distances use nonnegative costs and the sentinel k. The diagonal is zero, admitting the empty return for self-loops and for different real vertices with the same residue. If v2(G_e)+D(d mod q,c mod q)>=k, every real closed walk using e has product zero modulo 2^k. Simultaneous deletion is safe: each deleted contribution was already individually zero in the original walk expansion. Cancellation among retained contributions remains possible.
3. **Division precision.** Source classes are enumerated modulo 2q, with coordinate parity fixed by e. This is necessary to determine ((c+e)/2) mod q. The implementation does not divide a class known only modulo q. Fixed coordinates remain fixed; active coordinates use all q parity-compatible classes. Exact arithmetic-progression counts partition all eligible real sources without duplication.
4. **Box and CSR.** Source and exponent coordinates both lie in the polynomial hull, so their integral midpoint stays in that hull. Each source/exponent pair produces a unique real edge; distinct exponents cannot produce the same destination from one source. The two-pass CSR builder preserves coefficients and checks its edge count. Forward/reverse SCC analysis can safely remove further acyclic edges.
5. **Odd core.** Only odd-coefficient support is used, with exponents and carries scaled by q. The exact lattice property is checked on every frozen polynomial before filtering. This is a support computation; replacing odd coefficients by one is appropriate for its cycle census, not for computing weighted traces.

The implementation is a fixed-fixture verifier, not an unrestricted u16-exponent polynomial library. Its exponent arithmetic is bounded by the frozen equations and precisions; overflow checks are enabled. Extending its input domain would require rechecking those bounds.

## Executed independent controls

The independent Rust oracle was appended to a byte-for-byte source snapshot and compiled with Rust 1.90.0, edition 2021, optimization, overflow checks, and warnings denied. It ran under a 90-second timeout. The retained receipt is `dense-oracle-results.txt`.

| Panel | Cases | Original nonzero edges | Retained nonzero edges |
|---|---:|---:|---:|
| Exhaustive lattice-compatible coefficients, with translated hulls | 2,560 | 22,448 | 15,096 |
| Two-dimensional powered polynomials | 62 | 3,557 | 1,523 |
| Four active axes and nonzero fixed residues | 4 | 190 | 89 |
| Total | 2,626 | 26,195 | 16,708 |

Four cases are empty polynomials. For each of the 2,622 nonempty cases, the oracle:

- reconstructs the original matrix independently by testing e=2d-c for every pair of box states, rather than using the implementation's `dest` or class-enumeration rule;
- checks that emitted edges are unique and that retained entries have their original coefficients;
- computes shortest returns in the full small weighted graph and checks that every removed nonzero edge has edge-plus-return valuation at least k;
- compares original and filtered power traces for lengths 1 through 8, totaling 20,976 exact trace comparisons.

All three review tests passed. These are finite small controls, not evaluations of the frozen high-degree trace panel. The full all-length preservation claim follows from the lower-bound argument above, not extrapolation from these examples.

The producer's seven tests additionally exercise the odd-core census, positive-cost off-core loops and excursions, retained-contribution cancellation, allocation guards, and corrected unknown-output handling. Their run is separately recorded by the coordinator.

## Cap and evidence review

One defect was identified before finalization: an unsuccessful odd-core computation was formatted through `unwrap_or_default()`, which would report zero core counts after a cap. The author replaced that behavior with `core_cells`, emitting `NA` on every cap. A focused test forces actual odd-core work exhaustion and distinguishes it from a successfully computed empty core. None of the 256 frozen rows hit this defect; the final numerical panel is unaffected by the correction.

All potentially large exponent/class enumerations, emitted-edge visits in both CSR passes, actual Floyd relaxation visits, and SCC vertex/edge visits are budgeted. Candidate-edge counting stops before allocating a graph above the two-million-edge cap. An incomplete candidate count remains unknown. Polynomial multiplication retains its separate twenty-million-pair cap per product and aborts the fixed-fixture run if that prerequisite fails; such an abort cannot be reported as a complete panel.

The `work_units` column is a defined count of logical visits. It excludes polynomial construction, memory allocation/zeroing, metadata and hull scans, prefix sums, CSV handling, and constant-factor coordinate arithmetic within a visit. It must not be called a complete operation count, instruction count, or measured speedup. Polynomial construction has its own per-product cap; it is not part of the row's graph-visit counter.

The full k=3, zero_mask=0, subset=7 row reports:

- 137,241 actual carry states; the quotient has 256 residue states.
- 64,306,861 raw edges counted analytically, without materializing that graph.
- 1,994,229 retained candidate edges, leaving only 5,771 edges below the unchanged 2,000,000 cap.
- 18,197,959 budgeted visits, leaving 1,802,041 below the unchanged 20,000,000 graph-work cap.
- 19,500 cyclic candidate vertices and 394,486 cyclic candidate edges.
- 20,143,933 bytes of forward/reverse CSR plus coefficient payload. This excludes class records, degree/cursor arrays, SCC storage, allocation capacity, and other process memory; it is not peak RSS.

The small cap margin is real and should be reported. It does not justify expanding to higher precision, larger inputs, or high-degree traces without another bounded admission step.

## What the 208 prior controls establish

The executable rechecks all 256 baseline keys, reconstructs polynomial support size, carry-box size, exact raw edge count, and baseline CSR payload, and preserves the 44 zero and four previously censored classifications. For the 208 formerly uncensored nonzero rows, it additionally checks that the candidate SCC vertex/edge counts do not exceed the previously measured raw SCC counts.

These are exact metadata and support-monotonicity controls. They do not independently evaluate every power trace on all 208 large matrices. The trace-preservation argument and the independent small dense oracle supply the distinct semantic justification. The coordinator separately replays and byte-compares the frozen baseline instrument and both complete CSVs.

## Reproduction of this review

Run from this result directory, with Rust 1.90.0 available:

```sh
review_dir=$(mktemp -d /tmp/ecc2k130-dense-review.XXXXXX)
cat valuation_preflight.rs reviews/dense-oracle.rs > "$review_dir/review.rs"
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings \
  --test "$review_dir/review.rs" -o "$review_dir/tests"
timeout 90s "$review_dir/tests" independent_dense_review \
  --nocapture --test-threads=1
```

## Bounded source reconciliation

No live `research-kb` or lead-atlas MCP endpoint was exposed. The accessible research-kb README (blob `b4b845e3151e764c7542c0b82c29b13f653b236c`) identifies the live catalog as release-backed data, not Git-tracked source. A scoped exact-lead search across workspace, research-kb, and knowledge returned no matches; that is not evidence of absence.

The authoritative workspace proposal index was checked at commit `348f9c035d24fad4dc6724b2ca784fb6ba8f7eac`, `docs/results/index.json` blob `5a7aaca0d1d7648992f7deea648b122586aea66a`. Record `RES-ecc2k130-order31-carry-receipt` points to PR #334 at `580c14e3954587710722b8f037f798f40492b7f3`, retains proposal standing, and names this bounded odd-core/positive-valuation preflight and independent review as next. No contradictory lead disposition was found in these bounded sources.

The independent signed numerator factor, full S131 lift, frozen Weil match, and downstream transfer obligations remain outside this review's completed scope.
