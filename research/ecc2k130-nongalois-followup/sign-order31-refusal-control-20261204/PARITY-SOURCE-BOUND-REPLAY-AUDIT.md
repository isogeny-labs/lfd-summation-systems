# Source-bound replay audit and exact quotient counter expectations

Lead LFD-ECC2K130-NONGALOIS-COVER only. Successor to merged #465; tracking #468. Coordinator static derivation, not independent review, admission, or execution. Source blobs (read at tracking head af99536ff5d83abfcf1162ae104a0e30636b7f8d): original multivariate 28b40a36c1a6333e7a4e1d780bfb3b7e0b15c02d, literal fragment 10efe373d1419cff8b8dd19af6de3f34379cf051, quotient 3c4d23fcf3e3d7892806e33fc9a605723615c216. All unchanged. PR465 and PR458 review lists empty; no independent review established.

## Exact path-sensitive quotient ledger

The prior 24-call envelope [192,384,6144,48,3048] is safe but does not predict the refusal prefix. Here are exact expected logical counters for each call if the preceding assertions pass. Column order is ROW,DOT,GCD,WIDTH,POWER. Derived by reading the pinned source and tracing the guards, not running it. For valid k, the power count is popcount(k)+floor(log2(k)); a failed power cap stops before the charged multiply. Invalid q or forbidden k precede power, and empty/over-eight support precedes both. A noncanonical row charges ROW before order check, but does not charge DOT for that row. Residue rejection charges both coordinates. GCD is before WIDTH and both occur only after all support rows pass. These ordering facts are useful independently of determinant arithmetic.

| Call (source order) | Expected outcome | Counters |
|---|---|---|
| 1 endpoints 31 | Excluded(2) | 2,4,1,2,4 |
| 2 rectangle | Excluded(4) | 3,6,1,2,3 |
| 3 unsorted swap | Noncanonical | 3,4,0,0,3 |
| 4 sorted swap | Excluded(4) | 3,6,1,2,3 |
| 5 translated | Excluded(4) | 3,6,1,2,3 |
| 6 residue mismatch | Residue | 2,4,0,0,3 |
| 7 endpoints 35 | InconclusiveWidth | 2,4,1,2,3 |
| 8 forbidden k=31 | Period | 0,0,0,0,0 |
| 9 nonprimitive modulus 9 | Excluded(2) | 2,4,1,2,4 |
| 10 bad k=1 witness | Period | 0,0,0,0,1 |
| 11 even q | Modulus | 0,0,0,0,0 |
| 12 duplicate support | Noncanonical | 2,2,0,0,3 |
| 13 empty | Excluded(0) | 0,0,0,0,0 |
| 14 support length 9 | SupportCap | 0,0,0,0,0 |
| 15 wide, q=2^64-1 | Excluded(2) | 2,4,2,2,7 |
| 16 wide, q=3 | InconclusiveWidth | 2,4,1,2,2 |
| 17 full-width square | InconclusiveWidth | 2,4,1,2,7 |
| 18 full rectangle | Excluded(4) | 3,6,1,2,3 |
| 19 exact cap | Excluded(4) | 3,6,1,2,3 |
| 20 short ROW | Budget(0) | 2,4,0,0,3 |
| 21 short DOT | Budget(1) | 3,5,0,0,3 |
| 22 short GCD | Budget(2) | 3,6,0,0,3 |
| 23 short WIDTH | Budget(3) | 3,6,1,1,3 |
| 24 short POWER | Budget(4) | 0,0,0,0,2 |
| Total if all reached | 24 calls | 45,85,13,23,66 |

At the signed extreme in call 15, h mod q = 2^63-1, and q=2(2^63-1)+1, so Euclid takes two remainder iterations. For k=64, six squares plus one accumulator multiply give seven POWER events. For call 21 the final support row is admitted and its first coordinate inspected, then the second DOT refuses; this distinguishes it from a short ROW cap. Call 23 has one completed width before refusal of the second, not a completed certificate. Call 24 never reads the first support row. All these are expectations. The existing two tests assert the full and exact-cap vectors and the stopped coordinate/cap inequality, but not the complete prefix vectors for calls 20-24 or the other outcomes. Thus a regression in another counter can evade the current budget tests. Do not change the pinned test source before qualifying it; a later separate append-only control should assert all five prefix coordinates. The run wrapper discards its meter, so full transcript collection needs a separately qualified adapter, not a claim that current output contains these vectors.

## Replay admission packet (proposed, not authorized)

Use the three pinned blobs above. Rust 1.90.0, edition 2021, --test -C overflow-checks=yes -D warnings; single test thread. First compile the original and run matched_six and boundaries by exact test names; original envelope 524 graph slots and 1053221 determinant-column visits, with graph and oracle units disjoint. Next separately compile the exact concatenation of original and literal fragment and run independent_hull_literals only; 213 graph slots and 1134 determinant-column visits. Last compile quotient alone and run literal_controls and integer_and_budget_boundaries, 24 calls, 88 literal oracle points; use the prior conservative envelope for admission, not the path-sensitive expected total. Before compilation verify the source blob identities; record concatenation hash and compiler identity, all invocation statuses and output, no skipped tests; use separately approved hard wall and memory limits, compiler included or separately admitted. No seed randomness. Refuse admission if required independent reviewer or explicit bounded execution approval is absent; do not silently rely on existing CI as authorization. Any timeout, skipped step, hash mismatch or nonzero status remains a censored/failing receipt. No production cap substitution. The proposed tighter counts do not bound stack, process RSS, output, or upstream support construction.

## Run report

Live main AGENTS, ACTIVE and canonical #84/#159/#162/#176/#178 plus latest #465 verified; #465 merged, source blobs match main; no open same-lead PR before #468 and no active same-lead writer line. Scoped AGENTS probes 404. Review lists for #458 and #465 empty. KB/atlas query returned other repository PRs, not exact KB evidence. Local rustc/cargo/gh unavailable and git DNS failed (128). Connected isolated branch used; no executable tests or independent review, no actual admission, frozen/paid execution, target exclusion or standing change. GPT-6.2 family, exact build, effort, session/run hash and agent cap unknown, peak one coordinator; no delegation controls exposed. Preserve 20M frozen weighted cap, 84 retained rows, 42 positive obligations, seven negative regressions, PR84/159/176 and full lifting/Weil/transfer blockers. Next: seek actual independent review and scratch execution admission; replay original, literal, quotient in order, archive receipts, then separately qualify full prefix vectors. Bounded writer released at substantive publication.
