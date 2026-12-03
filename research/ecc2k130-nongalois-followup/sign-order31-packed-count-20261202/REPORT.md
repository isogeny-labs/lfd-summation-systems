# Packed count-only projection oracle — implementation qualification

Lead LFD-ECC2K130-NONGALOIS-COVER only. Predecessor #357 merged, final head 9c1e5287604bdb2f8354b96926cd41d5f0f9122e. Initial tracking #363 was externally merged after the source commit e2f4ed2c059b36d697733cae11f6226f39d79e21 but before its report and replay step; merge 74509d4b1d7a78c173c833f6ccc771603c13ab12. Verified source blob afd28219efd171c816dd3cd64ec02ea6c177e0a0 on main. Recovery #364, tracking commit 87bfcaddbcf86b262ab87162babd4d280d8f147b. No merge initiated by this writer. Standing: uncompiled bounded implementation, pending exact hosted receipt and independent review. Not production graph integration or a frozen experiment.

## Implementation and exact meter
Four u16 lanes packed into a u64; checked increment, c <= 65535, checked products and sums. k=2 uses zero-slack arms only; k=3 includes slack one. Final SCC labels are an input. Dead reverse buffers are consumed by ownership, without reading their old contents; the forward graph is immutably borrowed. The small controls poison reverse arrays and derive labels by the predecessor's transitive closure, rather than executing production reverse DFS. Graph uses u32 destinations and usize offsets as in #340. Actual per-array capacities are checked against state/edge guards and reported; allocation failure is typed. This does not certify allocator overhead, transient peak or combined production memory.

For n vertices, p eligible arm edges, q projected edges, h nonzero words, a cyclic vertices and e cyclic edges, the exact extra meter is
    3*n + 1 + p + 3*q + t*h, where t=1 for k=2 and 3 for k=3.
The base scan has exactly n+filtered_edges visits. p+q<=e and h<=a, yielding the predecessor upper bound 3*n+1+3*a+3*e. Charges include packed initialization, projection offsets, lane increments, destination writes, the fold, projected visits and terms. Direct-index lookup, classification and lane extraction are grouped as in #357; not machine instructions. Cumulative cap 20,000,000, not 20,000,000 extra. On refusal, mutated buffers are consumed, not emitted as successful zero counts. The no-arm cycle is explicitly visited; no-arm source words do not suppress projected edge visits.

Production boundary: #340 graph_from_classes stores coefficient and destination together. For fixed coordinates v,w, 2w=v+exponent fixes the exponent; the polynomial dictionary has one coefficient per exponent, and the source residue classes for a given exponent are disjoint. Hence aggregate-edge uniqueness need not require sorting. This is a written conditional argument dependent on the actual class partition and coordinate-index bijection, pending independent review. Small setup checks uniqueness outside the meter. In production, do not add an unpriced sort. Production cyclic() returns counts, not final IDs, and the new oracle expects a per-vertex deficiency vector; lifetime integration and materialization/recomputation of deficits and certified core count must be priced separately. The prior 148,359-unit headroom at the largest row remains a conditional estimate, not executed feasibility.

## Planned controls
Unchanged included predecessor fused_compaction.rs, blob fe88b53b142e6ef4bd74ca10fb02618f33993625; compare both counts to its implementation and direct modular path enumeration. Repeat the 35,840 deterministic graph invocations (not distinct inputs), five predecessor hand controls plus no-arm noncore cycle and mixed-arm example, lane boundaries 65534->65535 and overflow on all four lanes, core count mismatch, invalid slack, checked arithmetic, exact cap and one-below-cap. Four Rust test functions including the two included predecessor tests. No random seed, no timing inference, no paid compute.

## Reproduction
Source blob afd28219efd171c816dd3cd64ec02ea6c177e0a0, source commit e2f4ed2c059b36d697733cae11f6226f39d79e21. Exact CI command:
```sh
set -euo pipefail
src=research/ecc2k130-nongalois-followup/sign-order31-packed-count-20261202/packed.rs
old=research/ecc2k130-nongalois-followup/sign-order31-core-excursion-oracle-20261202/fused_compaction.rs
test "$(git hash-object "$src")" = afd28219efd171c816dd3cd64ec02ea6c177e0a0
test "$(git hash-object "$old")" = fe88b53b142e6ef4bd74ca10fb02618f33993625
sha256sum "$src" "$old"
rustc +1.90.0 --version --verbose
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$src" -o "$RUNNER_TEMP/ecc2k130-packed-count"
timeout 90s "$RUNNER_TEMP/ecc2k130-packed-count" --nocapture --test-threads=1
```
No local Rust execution: rustc, rustup, gh absent; git ls-remote failed DNS. CI integration is a requested bounded check, not a passing result. No frozen 256-row execution, products, determinants, high-degree traces or cap changes.

## Run report / next
GPT-6.2 family; exact serving build, effort, concurrency cap and session ID unknown; no effort override or delegation tools exposed, peak one coordinator. Date 2026-12-02 local; family-level run hash rh1-d45a57b7e2894da2 (not serving attestation). Remote isolated branch via connected GitHub. Read current repository/default branch/permissions, root AGENTS, ACTIVE, three scoped research AGENTS (404), live #84/#159/#162/#176/#178/#357, #176 checkpoint, #340 source/session, #357 packed report/checkpoint and fused source, workspace #287 and AGENTS. Searched live open matching PRs before writing; #357 and #287 merged, bounded writer released. Research-KB sources.toml blob 2cfb86782eebf86becb2aa4700c3daeaf05344bf read; live KB/atlas tool not exposed. No independent review or scientific execution. Next: recover exact hosted receipt, preserve any failures, independently review uniqueness, memory, meter and deficit handling before production integration. Do not run frozen graphs solely because small controls pass. Preserve #84 affine closure, #159 complement constraints, #176 sign-genus result. Signed numerator, precision 4–6, symmetric lift, frozen Weil match, target action, evaluatable map, relation yield and complete transfer cost remain open.
