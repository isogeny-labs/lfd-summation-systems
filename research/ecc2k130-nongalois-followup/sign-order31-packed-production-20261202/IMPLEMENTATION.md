# Production count-only integration

The standalone Rust instrument `production.rs` retains the frozen valuation preflight (SHA256 `2ffb2314d437d36d5edbc7d8b8bc1c6d2264865240006dbaa8a74b8f755b80eb`) as its graph-construction implementation. The only changes to that copied portion are the module documentation, enabling `Box4::decode` outside tests, and exposing its old main through a `--legacy` mode. Archived files remain unchanged. New code starts at the comment `Production additions`.

The production entry point requires both original `baseline-census.csv` and `valuation-census.csv`. It constructs the same 256 frozen keys and polynomials. Every completed row asserts equality with the frozen raw dimensions, filtered edge count, cyclic counts, odd-core counts and baseline operation counter. No coefficient matrix multiplication, determinant or high-degree trace is evaluated. W1 and W2 count individual nonzero products within retained SCCs; they do not count nonzero entries after cancellation.

## Deficiency and core count

A new `Vec<u8>` is reserved without zero-initializing it. Each vertex has one separately charged metadata fill that decodes its carry coordinates, computes the deficiency, pushes the byte, and counts the core predicate. The core count therefore includes every actual carry-box state of deficiency zero, including acyclic states. It is not the number of odd-support cyclic states. It must be at most 65535; all packed lane increments are independently checked for overflow.

## SCC and buffer lifetime

The forward and reverse DFS loops retain the predecessor's visits and charges. Their final component IDs are used directly. The former final cyclic vertex/edge scan is replaced, once, by a fused scan which retains the same baseline visits and additionally classifies slack, fills packed arms, and writes the projection. It does not call the old `cyclic()` and then charge a second scan as reused work.

The reverse CSR is moved into `cyclic_project`, so the caller cannot consume stale reverse contents. It is not overwritten until every reverse DFS has completed. Its original offset and edge allocations are reused without truncation, capacity growth, or an additional allocation. The forward graph is borrowed immutably and its destinations and coefficients are unchanged. At k=3 the reused reverse buffer stores internal noncore edges of slack zero; at k=2 its projection is empty. No-arm noncore cycles still receive their projected-edge visits.

The helper trusts the frozen constructor's CSR validity and unique aggregate edges, as well as the checked coefficient lattice. It is not a public validator for arbitrary malformed CSR buffers. Independent controls reconstruct carry matrices using `e=2d-c` to test those construction properties.

## Exact added counter

Let n be input vertices, p eligible cross-core arm edges, q projected noncore edges, and h nonzero packed words. The additional counter is

```
4*n + 1 + p + 3*q + t*h, with t=1 at k=2 and t=3 at k=3.
```

The four n terms are the new deficiency fill, packed zero initialization, projection offsets (plus terminal offset), and packed fold. The p arm increments, q destination writes, q projected-edge visits, q product terms and t*h arm product terms are charged explicitly. Allocation itself and small coordinate arithmetic inside a metadata or graph visit follow the predecessor's specified operation model, not a machine-instruction meter.

The existing SCC counter is exactly `3*(n+filtered_edges)`; its final reused scan is `n+filtered_edges`. These identities are checked in the adapter, and the completed full-row baseline counter is separately checked against the frozen CSV. All new charges share the same cumulative 20,000,000 budget. A typed cap refusal consumes the operation prefix, reports its stage, and leaves unavailable counts as `NA`.

## Storage and error correction

The additional payload is `8*packed_capacity + deficit_capacity` bytes. Graph and reverse capacities are guarded against the existing state/edge limits, as are both new per-vertex arrays. SCC IDs, finish, component-size and peak DFS-stack capacities are reported. These legacy scratch arrays are not asserted to fit a new universal capacity limit, and no peak RSS claim follows from these payload numbers.

Pre-execution review identified a censored-metadata defect: a late capacity refusal from the shared reserve helper returned `extra_units=0`. The helper now receives and preserves the actual accumulated extra counter. A targeted regression requests 200001 byte slots with a nonzero prior extra counter and checks the resulting typed refusal. No frozen census had been executed when this was fixed.

Initial qualification: 11 tests passed with Rust 1.90.0, edition2021, optimization, overflow checks and warnings denied. Seven are retained predecessor tests and four exercise production additions. The later independent review/oracle and source-bound census receipts are recorded separately by the integration coordinator.
