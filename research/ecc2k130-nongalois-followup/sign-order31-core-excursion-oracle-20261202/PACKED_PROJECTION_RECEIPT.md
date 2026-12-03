# Count-only packed-arm projection: hosted receipt and bounded storage proof

Lead LFD-ECC2K130-NONGALOIS-COVER only. PR #357, tracking commit 88b268e78c61aaebec2b88492a04b9dda11d2143. Standing: exact hosted small-control replay of prior source; new written count-only design and conditional metadata accounting, not implemented, not independently reviewed, not a frozen experiment or cover verdict.

## Executed predecessor receipt

GitHub Actions run 47037138882, job 144016104066, completed success; all four jobs (Python self-tests, Jacobian controls, Lean build, aggregate check) concluded success. Exact source gate in log: git hash-object = fe88b53b142e6ef4bd74ca10fb02618f33993625; SHA256 b35a82c1b2460a85ca37d2b557df818af626627befa00d763ddc6b3078ef08fb. rustc 1.90.0 (1159e78c4 2025-09-14), x86_64-unknown-linux-gnu, LLVM 20.1.8. Command from root:
```
src=research/ecc2k130-nongalois-followup/sign-order31-core-excursion-oracle-20261202/fused_compaction.rs
test "$(git hash-object "$src")" = fe88b53b142e6ef4bd74ca10fb02618f33993625
sha256sum "$src"
rustc +1.90.0 --version --verbose
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$src" -o "$RUNNER_TEMP/ecc2k130-fused-compaction"
timeout 90s "$RUNNER_TEMP/ecc2k130-fused-compaction" --nocapture --test-threads=1
```
Log at 2026-12-03T04:43:23Z:
```
running 2 tests
test exhaustive_three_vertices ... PASS: 35840 deterministic small-graph invocations (not distinct inputs)
ok
test hand_and_censorship ... ok
test result: ok. 2 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.03s
```
Oracle source 0e6c10355109fe9874e9cacefab1286e7523abca also passed 3/3 in that job. Receipt URL https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47037138882/job/144016104066. No timing claim; no new high-degree traces. The prior qualification note's uncompiled status is superseded for that exact source only.

## Count-only design (written proof)

The expensive dense compaction schedule from FUSED_COMPACTION_QUALIFICATION.md does more than the next gate needs. Before building BC or BNC, only exact candidate counts W1,W2 are required. Do not compact or copy the forward graph in this arm. Keep the existing forward CSR immutable. After reverse DFS has finished and all SCC ids are final, the reverse CSR is dead for this operation: reuse its offset and edge buffers, preserving lengths/capacities and charging every write. It becomes a projection containing only internal noncore->noncore zero-slack edges at k=3, grouped by original source. At k=2 the projection is empty. This is a separate count-only path, not a substitute for the eventual full cyclic graph.

At each input vertex allocate one packed u64 word with four 16-bit lanes for B0,B1,C0,C1 (two used at k=2). A retained aggregated edge contributes to at most one lane or one projected edge, never both: arms cross core/noncore, projected edges have two noncore endpoints. For each lane, the number of possible contributing distinct core endpoints bounds the count by c, the actual core vertex count, because the carry matrix has one aggregated coefficient per ordered pair. If c exceeds 65535, return a typed refusal or choose a separately priced wider representation; even when c passes, check lane overflow before increment and check all u64 products and sums. The largest archived row has c=1080. No carry between packed lanes: adding 1 shifted by 16*j to a word whose jth lane is <65535 cannot alter any other lane. Decode via shift and mask. This requires the aggregate-edge uniqueness precondition, not a graph with parallel unaggregated edges.

Fuse into #340 valuation_preflight.rs cyclic() final already charged vertex/edge traversal: write one projection row offset for each source; inspect each edge with existing SCC labels; classify slack; increment the corresponding packed arm lane or append the projected destination. Write terminal offset. No new scan over unfiltered edges. Reverse edge length originally equals filtered forward edge count, and projected q <= retained e <= filtered edge count; every append is within existing reverse storage. Reverse offset length n+1 is unchanged. Do not overwrite reverse data until reverse DFS is complete, or if an outstanding reference/consumer exists. Preserve all forward coefficients. No use of reverse buffer capacity as a claim that memory was released.

Then scan the n packed words (one fold visit each), and evaluate W1 only if at least one lane is nonzero. Such a vertex has an internal retained edge and is among the a cyclic vertices, so at most 3a W1 term evaluations at k=3. Iterate the projected row edges in the same fold, even if the source packed word is zero (or skip them only when the relevant arm is zero); W2 is sum of B0[source]*C0[dest] over projected edges. By the telescoping slack lemma, these are exactly the individually surviving core-to-core two-noncore paths; W1 formula unchanged. A zero arm count is valid only after successful completion; overflow/cap/error is censored, not zero. No excursion matrix, determinant or traces constructed.

## Conditional accounting certificate

Let n=input vertices, a=cyclic vertices, e=cyclic edges, p=eligible arm edges, q=projected internal zero-slack noncore edges. p+q<=e. Use the predecessor small-harness additional-operation model, with a packed initialization word charged as one storage slot operation, one checked direct-index lane increment charged as one arm operation, and direct packed endpoint lookup and lane extraction included in each term operation (no hash lookup, rank map or allocation lookup). Slack classification/coordinate decoding within the already charged graph-edge visit follows #340's combinatorial counter. Separately charge one offset write per source plus terminal, one projection destination write per q, one vertex fold per source, one projected-edge visit per q, one W2 term per q, <=3a W1 terms. Thus
```
extra <= n + (n+1) + p + q + n + 3a + q + q
      = 3n+1+3a+p+3q <= 3n+1+3a+3e.
```
This is a specified operation meter, not a total machine-instruction bound or an executed allocation/capacity qualification. If the review requires independently charging loads, bit operations, slack classification, or additional scan costs, recalculate and censor rather than relabel them free. Reuse of the final scan is conditional on actual production integration. The additional packed array costs 8n bytes of payload (1,097,928 bytes at the largest row), its actual capacity must be measured. Reverse edge/offset buffers are repurposed, not enlarged; no new logical graph edges are allocated. Prior #340 EDGE_CAP is 2,000,000 allocated edges, not a universal cap on all primitive storage slots; do not claim a combined memory ceiling is passed. Downstream compact graph and matrix construction have separate capacity/budget gates.

Read frozen valuation-census.csv blob c7d6ce53662e25376aae4b6f12cd9600a326c16e, SHA256 61b8aea2c96e757a5a7492702714e128f2f9b3ee13a82d1333e1a866dc519ae8, and valuation_preflight.rs blob d5661744b6778897621e6f7c9b36260048d889d8. Inspected cyclic() source: final charged scan follows all reverse traversal. Metadata-only arithmetic across 212 ok rows (44 zero rows excluded from projection calculation): for each, compute work_units + 3*states + 1 + 3*filtered_cyclic_vertices + 3*filtered_cyclic_edges. Zero exceed 20,000,000 in this conditional accounting; maximum is key (3,0,7): n=137241, a=19500, e=394486, work=18197959, extra upper bound=1653682, total=19851641, headroom=148359. Next largest total is 6996956 at (3,0,6). This is a metadata check using connector-side integer arithmetic, not a new scientific computation or a claim that all lane guards, runtime or memory caps pass. The earlier 218861-unit dense lower bound remains correct for its specified literal schedule.

## Next and run report

Implement separate dependency-free Rust 1.90.0 packed projection count-only oracle, matched against unchanged fused_compaction.rs and direct modular enumeration; include lane boundary 65535 and overflow refusal, dead-reverse-buffer lifetime, mixed arms, zero rows, cap exactly/one below; no random seeds. Price actual allocated capacity, and use the existing 90s and cumulative caps. Only after independent review and exact hosted small controls may the frozen 256-row count preflight be considered. No frozen trace work here. Preserve #84 affine closure, #159 complement constraints, #176 residue/genus completion. Order-31 signed numerator, precision 4–6, full symmetric lift, frozen Weil match, target action, evaluatable map, relation yield and complete transfer cost remain open.

GPT-6.2 family, exact serving model/effort unknown; no runtime effort override or worker tools exposed, cap unknown, peak one coordinator. Family run hash rh1-d45a57b7e2894da2; 2026-12-02 local date, exact session ID unavailable. Read root AGENTS, branch/main ACTIVE, scoped research AGENTS (404), live #84/#159/#162/#176/#178/#357, #176 report/checkpoint, #340 source/checkpoint/report/census, #357 latest report/source and hosted job logs, open lead search and workspace #287/index/AGENTS. #178 merged; #357 sole open same-lead search match and writer previously released. Research-KB registry blob 2cfb86782eebf86becb2aa4700c3daeaf05344bf read; live KB/lead atlas endpoint not exposed. Local rustc/rustup/gh absent, git ls-remote failed DNS; isolated remote branch via connected GitHub. No new scientific execution, no paid compute, no independent review, no claim of total feasibility. Bounded writer released on publication; keep draft.
