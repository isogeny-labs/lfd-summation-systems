# Bounded core-excursion oracle: source audit and sparse slack-count gate

Lead LFD-ECC2K130-NONGALOIS-COVER only. Predecessor #355 merged as 8d62ba66b228c7549ab954e474e24ba4e42629f5, source blob 0e6c10355109fe9874e9cacefab1286e7523abca unchanged on main. #340 exact finite census, #347 written Schur reduction, #84/#159/#176 scope preserved. Tracking #357. Standing: written proposal and single-coordinator source inspection; not independent review, no new executed Rust result.

## 1. Exact linear-scan count of surviving excursion products

For a nonzero retained edge i->j with residue valuation v_ij in [0,k-1], define its slack
    r_ij = v_ij + s(j) - s(i) - 1_{s(j)>0}.
The verified #340 edge inequality makes r_ij >= 0. For a core-to-core path with h noncore intermediate vertices, the original valuation sum is exactly h + sum r, by telescoping. A product is nonzero in Z/(2^k) precisely when sum r <= k-1-h. This statement is termwise and does not assume no cancellation. Zero edges are omitted, never assigned finite slack.

Define B_i[a] as the number of core->i edges with slack a, C_i[a] as the number of i->core edges with slack a. At k=2 the only surviving contribution count is
    W1 = sum_i B_i[0] C_i[0].
At k=3 the exact counts are
    W1 = sum_i (B_i[0] C_i[0] + B_i[1] C_i[0] + B_i[0] C_i[1]),
    W2 = sum_{i->j in N, r_ij=0} B_i[0] C_j[0].
In particular every surviving BNC product has valuation exactly two. No degree-three path with positive slack survives. These formulas follow directly by the nonnegative slack constraint, and are equivalent to the unshifted histogram convolution in #347/#355, not a different treatment. Each retained directed edge is a single aggregated coefficient; if the representation contains parallel edges, aggregate mod 2^k first.

Implementation consequence: maintain four counters per noncore vertex at k=3 (two at k=2), one pass over cyclic support to form histograms, one pass over vertices for W1, one pass over N support for W2. Checked multiplication/addition and monotone cap censorship; no dense noncore-pair scan or actual path enumeration. At k=3, slack>1 can be ignored for both excursion arms, but NOT for arbitrary graph purposes. Do not omit diagonal/reciprocal terms from the separate determinant correction. Explicitly charge every scan and counter slot, construction path, allocation/compaction and determinant operation under #340's unchanged resource contracts. This is a proof of linear scan count work in the compact input size, NOT a proof of fitting the cumulative limits. For the largest row the existing 18,197,959 visits leave 1,802,041; two full scans of 394,486 cyclic edges alone would consume 788,972 under one-visit-per-edge accounting, leaving 1,013,069 before all other charges. The second scan can be over N only. No frozen graph scan executed.

Hand controls: s(i)=1, B=1 (slack 0), C=2 (slack 0), N=2 (slack 0) gives W1=W2=1 mod 8 and W1=1 mod 4; changing C to 4 gives slack 1 and W1=1,W2=0 mod 8. At s(i)=2, B=1 has slack 1 and C=4 slack 0; W1=1,W2=0 mod 8. Cancellation control with two noncore vertices each B=1,C=4: W1=2 while BC=0 mod 8; candidate count cannot be replaced by nonzero output count.

## 2. Audit of #355's frozen small oracle

The source's two-state panel has 4^2*2^2 + 8^2*4^2 = 1,088 cases. The carry panel has 4^3*2^2 = 256 coefficient tuples at k=2 and 8^2*4*2^2 = 1,024 at k=3. Its two offsets give the same matrix and the same clipped deficiency vector for each tuple: adding 2^k preserves min(v2(i),k-1), and the matrix does not use off. Thus the 2,560 carry invocations are duplicate-input translation controls, not 2,560 distinct matrices. Total planned invocations remain 3,658 and trace equalities 29,264, but distinct (M,s,k) inputs are at most 2,378, with further overlap possible. Do not retroactively discard or change frozen cases; report both invocation and diversity counts. The existing offset check is not an independent graph-construction or translation test.

Inspection supports the determinant coefficient and trace recurrences: direct permutation parity counts previous columns larger than the newly selected column; degree truncation has sufficient slots; D_N correction is division-free; Newton recurrence runs in the determinant-to-trace direction with no division. Important: trace equality alone would not establish determinant equality modulo 2^k (e.g. I and 0 in dimension 2^k have equal positive traces but different determinants). The direct determinant comparison is therefore essential. No compiler or independent reviewer has validated the source in this run.

## 3. Reproduction and custody

Exact source: #355 blob 0e6c10355109fe9874e9cacefab1286e7523abca. Proposed ordinary CI replay of this small source only (no new frozen matrix or benchmark), equivalent command:
```sh
src=research/ecc2k130-nongalois-followup/sign-order31-core-excursion-oracle-20261202/oracle.rs
test "$(git hash-object "$src")" = 0e6c10355109fe9874e9cacefab1286e7523abca
sha256sum "$src"
rustc +1.90.0 --version --verbose
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$src" -o /tmp/ecc2k130-excursion-oracle
timeout 90s /tmp/ecc2k130-excursion-oracle --nocapture --test-threads=1
```
Commands above not executed locally: rustc/rustup/cargo/gh not in PATH, no installed rustup toolchain found; git ls-remote returned Could not resolve host: github.com. Existing #355 CI workflow run 47013653579 is reported successful by GitHub, but the live CI source at merge does not invoke this oracle; that run is not an oracle receipt. Attempt to add an exact pinned CI replay in this same PR, subject to repository write permissions and ordinary CI limits. No paid compute initiated. No high-degree trace arm or new random seeds.

## 4. Durable checkpoint and Run report

Main at start 8d62ba66b228c7549ab954e474e24ba4e42629f5. Read root AGENTS, scoped research/docs/workflow AGENTS probes returned 404; live ACTIVE released previous writer, same-lead open PR search empty, #355 merged; #357 tracking-first branch. Source registry research-kb/sources.toml blob c35589d6b4295774af0b2ff3b7eae32c135da9c1 accessible, live KB MCP and atlas not exposed, direct lead-atlas repo lookup 404. Read #84/#159/#162/#176/#178/#348/#355, #340 checkpoint, #347 report and workspace #260. Exact source inspection and modular hand checks above only. No formal or independent review, no compiled controls, no new frozen data. Model GPT-6.2 family, exact serving build and effort unknown; no effort or delegation control, cap unknown, peak one coordinator; bounded 2026-12-02 session, exact ID unavailable. No paid compute.

Next: acquire exact pinned CI or local Rust replay receipt and independent review; then implement the slack-count formulas with checked arithmetic and explicit cumulative counter accounting on the already frozen 256 rows. Preserve all prior limits (200,000 states, 2,000,000 slots, 20M graph visits, 20M polynomial pairs per multiplication, 90s per executable). Retain censored outcomes and do not admit high-degree traces. Independent negative signed numerator, frozen Weil match, full S131 lift, target action/map, relation yield and total transfer cost remain open. Proposal standing only. Workspace #260 index to be updated; this report is the continuation checkpoint.
