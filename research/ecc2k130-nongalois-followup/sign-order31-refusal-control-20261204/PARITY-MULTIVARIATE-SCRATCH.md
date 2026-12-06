# Two-coordinate parity scratch reference (prepared, unexecuted)

Lead LFD-ECC2K130-NONGALOIS-COVER only. Reuse compatible draft #458; tracking reacquired at 0cecc8d8069f83abd01c706f7ad34c52859ea617. Predecessor written meter 75b8c8b3c7bba9b6347f427975eb559946db7b6b. Source parity_multivariate_scratch.rs at e1ce158495635abf89dfc9c6098862f5ad086fe2, Git blob 28b40a36c1a6333e7a4e1d780bfb3b7e0b15c02d.

## Scope and verification plan
Two deterministic Rust tests prepared, zero compiled/executed. Explicit two-coordinate, at most 16-vertex scratch harness, not a normalized-model driver. No random seeds (seed_manifest=[]). Implicit two-pass DFS enumerates forward and reverse support candidates; a widened u128 calculation prevents unsigned reverse wrap. Dense all-pairs edge predicate independently checks both directions; Floyd reachability checks the SCC partition and cyclic max. Full division-free determinant and block determinant product use the same subset DP arithmetic, but different partition/graph input. Hand determinant polynomials provide the additional check. The oracle shares the vertex list, so does not independently qualify arbitrary hull enumeration. Support multiplication in tiny fixtures toggles duplicates; it is not the metered preflight multiplication implementation.

Fixture expectations (N,S,K,slots,det as low-to-high F2 coefficient bitmask):
- zero: 0,0,0,0,1
- constant: 1,1,1,2,3
- translated monomial x^2 y^3: 1,1,1,2,3
- (x+y)^2: 9,2,1,36,5
- (1+x)(1+y): 4,4,1,32,17
- 1+xy+(xy)^3: 16,3,2,96,27

For the final fixture diagonal states 0 and 3 each contribute 1+T; block {1,2} contributes 1+T+T^2; product is 1+T+T^3+T^4 (27). The off-diagonal vertices cannot lie on cycles because coordinate difference halves on each edge. The square fixture's two loop vertices give 1+T^2. Four independent loops give 1+T^4. This is hand verification only.

Every nonempty fixture checks one-below and exact candidate limit; partial refusal returns (Stop,Meter), no K. The boundary test covers 95/96 slots, width and product overflow, hull-cap refusal, noncanonical input, reverse underflow, and widened arithmetic for a monomial at u64::MAX. Complete rows assert edge counts, 2N outer checks, 2N each pushes/pops, N finish writes/reads, and component count.

## Resource limits and next gate
The 16-vertex scratch restriction and per-fixture slot caps are test fixtures, not admission for a frozen or production run. Stack arrays and captured graph rows are intentionally scratch scaffolding. Linear vertex lookup, stack initialization, support construction, actual Vec capacities, arithmetic, output, and independent oracle work are not fully priced. No hard RSS claim. Dense oracle subset DP uses at most 65536 u32 entries (262144 payload bytes), excludes all other live objects. No timing claim. A source review and separately approved scratch cap/hosted replay remain necessary per prior contract. Proposed replay command (not executed):
```
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test parity_multivariate_scratch.rs -o /tmp/parity_multivariate_scratch
timeout 90s /tmp/parity_multivariate_scratch --nocapture --test-threads=1
```
First verify exact source blob at tested head; record toolchain, output, status, refusals and hash. Do not wire frozen driver before complete ledger and review.

## Run report
GPT-6.2 family; exact effort/build/session/run hash and concurrency cap unavailable, no delegation tool; peak one. Live #84/#159/#162/#176/#178/#456 merged, #458 compatible draft; branch ACTIVE writer reacquired. Root AGENTS read, scoped research/docs AGENTS probes 404. KB/atlas exact-lead search returned project PRs, not live KB evidence; no novelty claim. Local rustc/cargo/gh absent and git ls-remote DNS failure; connected isolated branch used. Checks: pinned source/hand algebra, static source review and remote readback, zero executable tests or independent review. No frozen or paid execution, weighted 20M cap and seven negatives unchanged, 84/42 rows unchanged. Proposal standing. Full symmetric lift, Weil match, target action, evaluation, relation yield and transfer cost open.
