# Capacity refusal: absorbing count-only continuation (2026-12-04)

Lead LFD-ECC2K130-NONGALOIS-COVER only. Successor to externally merged #400 (head 53578e2113f66d432c6d144eadcbc6bea2e4ff0b, merge 9cc489ebe92841a575cb29768d9f3db8ff3ebd74). Tracking #402, 74f30dc72cb238bf724234782503697542936144; base 21f123be25a40da049bb3d63e649afa4ce54f8df. Root AGENTS and ACTIVE read, scoped docs/research/lead/prior-tail AGENTS 404. #84/#159/#162/#176/#178 merged; prior #400 checkpoint and retry/refusal reports read and unchanged on main. Latest same-lead PR search found #400, no open exact-lead successor before tracking. Source actual_carry.rs blob df32250cdd61f35ebabcba9c7a8e55bdcb90f512 and archived census blob f95cb4ac531a7ea3187a6acf80a522a6f12284bf; SCC session log blob 9deb4f5b5c7d79405bac6738721558cf2f84e39e. Research-KB root reachable, exact lead code search empty (not absence evidence); workspace router identifies crypto-autoresearcher atlas, live KB and atlas service not available in this runtime. No novelty claim.

## Conditional lemma: abandon optional tail, not the entire projection

The prior whole-function restart exclusion does not imply that a capacity-only refusal must prevent the *count-only diagnostic* from completing. The following is a written refinement of the #400 scratch refusal analysis, not a production implementation or a fallback for the required downstream determinant.

In the unchanged cyclic_project_mode final scan the original Reverse is no longer read as a reverse graph. Only its projected prefix and the rewritten offsets are needed. Suppose an optional capture is attached to the count-only scan, with the following contract: (i) all baseline operations, checks, cursor updates, arm increments and offset writes occur exactly once in original order; (ii) before each optional tail write, check non-overlap with the live projected prefix, including the next projected destination if that write is pending; (iii) a capacity refusal atomically disables the optional capture and abandons the entire tail, with no subsequent tail reader or dependent rank assignment; (iv) an ordinary projected write is never suppressed by a capture refusal; (v) the count-only fold is selected before any replacement-fold flags/compaction are written, with all original budget and error checks retained. No rollback or fresh Reverse is needed. The first capacity refusal is retained as distinct outcome, not converted into successful capture.

Proof by induction on baseline events: initially after reverse DFS the valid projected prefix is empty, all baseline state agrees, and old reverse words are dead. While capture is enabled, optional writes are disjoint from the valid prefix; the baseline writes the next destination only after reserving its position or disabling capture. Any successful optional write changes dead storage only. At refusal no live baseline word is changed by the refused optional write; abandoning the tail makes all its former words dead, including future prefix destinations. The original baseline event is applied once (if already applied, it is not repeated). Thus after every subsequent event the prefix and offsets already written, arm words, counts and original checks agree with the count-only reference, ignoring the additional cumulative charges. At terminal offset the original CSR rows agree, and the count-only fold reads only the valid prefix and baseline arms, so the diagnostic w1,w2 and count fields agree if it completes. The additional meter and capture disposition are deliberately not equal. No re-reading reverse edges, rank-dependent mutation, determinant/transfer result, or successful capture on the seven negative cases is implied. If optional capture changes live metadata before refusal, or a later consumer requires captured endpoint identities, this lemma does not apply. In particular it is not permission to emit a count-only result in place of a requested full downstream result.

## Conditional budget envelope

Let W be the archived count-only cumulative cost (including graph build), p,q,c the arm, projected and core counts. A successful or refused optional capture writes at most 2p+c *additional* words if each arm/core record is attempted once, stores are charged once per word, and failed record stores are atomic. The q ordinary prefix writes are already in W. Let H denote all other additional charged work, including guard, failure handling, tag or mode operations not covered by the word-store schedule. The count-only completion is budget-feasible if W+2p+c+H <= 20,000,000. This is a sufficient condition only for that specified model; H is not measured or assumed zero. No budget refund; a budget refusal is distinct from capacity refusal and need not be recoverable. No full determinant meter or memory certificate.

Archived metadata profiles (seven capacity negatives plus largest, which is not an observed refusal):

| key(s) | W | 2p+c | residual allowed H | arm margin | mixed margin |
|---|---:|---:|---:|---:|---:|
| 3,0,7 | 19580832 | 179582 | 239586 | 1581279 | 1580199 |
| 3,8,4 | 3875 | 322 | 19995803 | -8 | -20 |
| 3,9,4 | 3875 | 322 | 19995803 | -8 | -20 |
| 3,10,4 | 3875 | 322 | 19995803 | -8 | -20 |
| 3,11,4 | 3875 | 322 | 19995803 | -8 | -20 |
| 3,11,5 | 3875 | 322 | 19995803 | -8 | -20 |
| 3,11,6 | 5969 | 497 | 19993534 | -1 | -16 |
| 3,11,7 | 5969 | 497 | 19993534 | -1 | -16 |

All seven negatives retain their original capacity failures. The large-row hypothetical capacity refusal can be considered for diagnostic continuation without repeating the expensive prefix, but only under the above invariants and sufficient remaining meter. This does not invalidate #400's exact full-restart exclusion.

## Run report and next gate

Written source proof, hand induction, exact integer arithmetic on eight archived metadata rows; no new Rust execution, no frozen execution, no paid compute, no randomized experiment (empty seed manifest), no independent review, cap/standing unchanged. Toolchain unchanged Rust 1.90.0. GPT-6.2 family; exact build/effort/run hash and concurrency cap not exposed; peak one coordinator, no delegation controls. Next: independently review invariants, qualify a separate deterministic small actual-carry refusal control with refusal before arm/core/project events, preserve cumulative meter and reference output, then qualify the seven archived negative keys only under separate admission; distinguish diagnostic completion from full downstream refusal. Full routing/parity/determinant cost, signed numerator, full nonabelian lift, frozen Weil match, target action, evaluation, relation yield and transfer feasibility remain open. Keep draft; bounded writer released.
