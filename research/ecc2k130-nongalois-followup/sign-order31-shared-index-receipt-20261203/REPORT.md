# Shared-index receipt and endpoint provenance audit

LFD-ECC2K130-NONGALOIS-COVER only; successor to merged #379. Preserve #84, #159, #176. Main base 4e0fb980e4c40ed50973347a0b693352c9e2dfaf.

## Verified controls
Workflow 47244564848 (commit-filtered lookup at 3b7943855b0d9a77463d032d523e4b20f6f4e57b), job 144744434792 step 35 succeeded. Source blob bd540214ca710a982c6ac619b5c87e1058a9aea4 guarded; SHA-256 c9c59d9942e8f28715a8c980a567e2dfc8e89dc59fdfcfd706f24727e643550e printed. Rust 1.90.0, overflow checks and warnings as errors. Three tests passed, 4096 deterministic matrix pairs, permutation and alias refusal, six width boundaries. Python job later failed publication guard line 105, Lean job cancelled; overall workflow cancelled. See raw receipt. No new local tests.

## Written provenance audit
Pinned actual_carry.rs blob df32250cdd61f35ebabcba9c7a8e55bdcb90f512, lines 379–445 and 1199–1343. graph_from_classes writes edge[cursor[v]]=w with aligned coefficient, while reverse CSR initially stores v at destination w. After reverse DFS the reverse allocation is repurposed as forward projected CSR grouped by source v. Same-SCC filtering precedes slack classification. Packed lanes 0/2 count incoming/outgoing zero-slack arms; 1/3 next-slack arms. Counts discard core endpoint identities and coefficient units; compacted middle CSR retains only noncore destination IDs. Retained buffers alone cannot certify weighted or parity producer endpoint provenance. Original forward CSR and coefficients must be consulted or explicit provenance retained before disposal.

Hand negative control: distinct core a,b and noncore j in the same SCC; change sole incoming a→j to b→j, keep j→a. Arm counts and W1 agree; weighted entry moves from (a,a) to (b,a). Abstract support control only, not a claim of realization in frozen carry classes or identical full graph metadata. Even equal ordered labels fail to detect a producer transposing a nonsymmetric contribution when both axes share labels: (a,b) versus (b,a). Shared orientation must be certified at writes.

Next interface must retain forward source/destination, aligned coefficient and slack, common SCC-local index. Charge extraction, packing, map construction and validation. Match actual small carry fixtures against direct forward CSR; require nonsymmetric nonzero control and reject misorientation. No production certification or budget improvement. Independent review and complete determinant meter pending; no frozen census or cap relaxation.

## Run report
GPT-6.2 family; exact build, effort, session and cap unknown; no exposed delegation; peak one coordinator. Tracking-first #381; main/AGENTS/ACTIVE, canonical PRs and successor read; #379 merged; no open same-lead search match. Scoped research AGENTS and date session log 404. Live KB/atlas interface unavailable, knowledge search empty (not absence evidence). Connector isolated branch. Receipt inspection and written self-review only; no paid compute, new local tests or standing upgrade. Signed numerator, precisions 4–6, symmetric lift, Weil match, target action, evaluatable map, relation yield and complete transfer remain open.
