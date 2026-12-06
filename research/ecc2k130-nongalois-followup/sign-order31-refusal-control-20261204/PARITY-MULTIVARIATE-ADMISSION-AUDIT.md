# Static admission envelope for the fixed parity scratch replay

Lead LFD-ECC2K130-NONGALOIS-COVER only. PR #458, previous substantive head 83ac3000d7a2c3cee7cae9e8eee077e32cce3c00, writer tracking ba8d709b834ac28b51a49972e0f245c476bf956d. Exact source blob 28b40a36c1a6333e7a4e1d780bfb3b7e0b15c02d; previous checkpoint 0567d03a559e9840ff212dfda15eb79d6b347aa8. This is a coordinator static review of the fixed tests, not independent review, execution admission, or a production meter.

## Fixed replay ledger

Read both test functions and all call sites. Six complete fixture calls have N=(0,1,1,9,4,16), S=(0,1,1,2,4,3), slot limits=(0,2,2,36,32,96). Five nonzero fixtures each repeat at one below. The boundary test calls run four times: noncanonical (rejects before hull), correlated 95 and 96, extreme monomial 2. Thus 15 run invocations, of which one is pre-hull refusal. This is a fixed deterministic manifest, not random testing.

| Event category | Static bound for both tests | Derivation |
|---|---:|---|
| Graph slots within run | 524 | 168 complete + 163 one-below + 95+96+2 boundary |
| Neighbor calls including direct boundary call | 525 | 524+1 |
| Coordinate candidate iterations | 1050 | at most 2 per call |
| Linear lookup tuple comparisons | 8400 | at most 16 per neighbor call |
| Linear lookup coordinate comparisons | 16800 | at most 2 per tuple |
| Vertex construction visits | 142 | 31+31+33 in run, 31+16 explicit oracle/boundary calls |
| Stack pushes or pops, separately | 190 | at most 2 per vertex across 95 run vertices |
| Frame initialization assignments, upper bound | 3040 | 16 per root, at most 190 roots |
| Dense all-pairs support tuple checks | 996 | sum N^2 S across six fixtures |
| Dense predicate coordinate tests | 1992 | at most two per tuple |
| Floyd row updates (including no-op tests) | 355 | sum N^2 across six fixtures |
| Reachability partition pair checks | 355 | same sum |
| Full determinant column-loop visits | 1053221 | sum N(2^N-1) across six fixtures |
| Full determinant DP initialized elements | 66069 | sum 2^N, includes N=0 |
| Peak single full determinant DP payload | 262144 B | 65536 u32 elements |

All totals bound the source as written under its fixed fixtures and intended hull invariants; an earlier assertion or refusal may shorten execution. The slot bounds follow from the actual per-call cap, not from assuming test success. Each DFS vertex is pushed once per pass because seen is set before push; the frame next counter monotonically advances. Each valid support tuple gives at most one edge, so edge events cannot exceed graph slots. No duplicate edge can survive the canonical support precondition. Width/overflow boundary calls do not allocate a graph. In the successful graph traversals the oracle checks the partition before block_product; with correct partition and K<=2, block determinant column visits are bounded by 3 per vertex (93 across the complete fixtures). The hand-verified partitions predict one block of size two and 29 singletons across all six, hence 35 block column visits and 62 block DP elements initialized, not measurements. The unconditional full determinant column bound dominates the graph slots by more than 2000 in number, but these are different event classes and must not be added or called equivalent operations.

## Admission implications and negative controls

The existing slot_cap is not a whole-process cap. In particular run may initialize a fresh 16-frame array per root even at zero remaining candidate slots; the dense oracle and determinant allocate outside the meter. The input support cardinality is not separately capped before vertices scans it: the above bound applies only to the exact test manifest, not arbitrary calls to run. The test checks reverse underflow and a widened u64::MAX monomial; the noncanonical duplicate refusal is before graph construction. The one-below case may have completed components but cannot return K because ResultRow is only returned after both complete passes. The shared vertices oracle remains a coverage limitation; independent hull enumeration should precede generalizing dimensions. Neither payload bound nor vector capacities establish a hard RSS bound: Vec allocations, test harness, stack, compiler and output are unmetered. Do not re-label the 90-second proposed timeout as a measured runtime or as approval. A separate reviewed scratch admission should specify a process memory limit, wall-clock limit, exact source and two test filters, toolchain/flags and receipt handling, with logical counters separate. No execution authorized by this static audit.

## Verification and next

Source-bound hand summation of call-site counts and loop bounds; no Rust executed, independent reviewer unavailable. No changes to source, frozen cap 20M, seven negative regressions, 84/42 retained/positive rows, or #84/#159/#176 conclusions. Next obtain independent review and actual scratch admission of this fixed replay; use source hash, Rust 1.90.0, overflow checks and warnings denied, record full status/refusal/output/receipt before extending the meter. If no execution admission, prepare independent hull control without running it. Full symmetric lift, Weil match, target action, evaluation, relation yield and transfer cost remain open.

## Run report

Live root AGENTS and branch ACTIVE read, #84/#159/#162/#176/#178/#456 verified merged; #458 open draft with released writer before reacquisition; scoped research AGENTS probes returned 404. KB search returned project PRs rather than KB/atlas content; no novelty assertion. Local rustc/cargo/gh absent, git ls-remote failed DNS. Connected isolated branch used. GPT-6.2 family; exact build/effort/run hash and concurrency cap unavailable, peak one, no delegation tool. No paid/frozen run, executable tests or independent review. Standing proposal. Retain draft and release writer after publication.
