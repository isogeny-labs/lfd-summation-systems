# V3 fixed-P cubic direct/affine execution receipt

LFD-ECC2K130-JACOBIAN only; 2026-12-15 UTC. Follow-up to protocol 6d3976100333e9d27d4f720f462b84b61321b6f0 and frozen workflow 4f55c35a93ea512a8483753029b3adb8cab7c0f5. Run 49480596568/job 152322837191 concluded success. Logs report Rust 1.85.1 (4eb161250 2025-03-15), frozen source blob gate and post-run SHA256 verification passed; 1 passed/0 failed, 5.44 s test wall time (not a performance benchmark). Job setup, pinned compiler, checker and upload all succeeded.

## Executed controls

All 1022 monic degree 1..9 comparisons, raw t^32 regression, four high-degree positive/negative pairs and selected determinant trial checks passed. Logs give pairs (positive, negative): (0x1002b,0x10001), (0x20009,0x20001), (0x40009,0x40001), (0x80027,0x80001). Earlier V1/V2 failed before selector; preserve as negative engineering results.

| P | residue | radical equality at V=1 | marked tables | low survivors | cubic joint survivors |
|---|---|---|---:|---:|---:|
| 0x80219 | 1 | true | 4718592 | 52992 | 13504 |
| 0x8003f | 2 | false | 4718592 | 66304 | 16864 |
| total | | | 9437184 | 119296 | 30368 |

All per-column direct/affine equality, low-count, determinant, balance, radical equivalence, joint-count and deficient Walsh assertions passed in these two deterministic degree-19 boxes. Coverage counters: equal 3456, unequal 6080, deficient 1344, zero_v 4032, repeated_v 5632, groups 10880. Counters have overlapping scopes and are not distinct tables. This is an exact small analogue qualification, not a sample-based probability or a proof of the asymptotic aggregate bound. No target-sized table or actual Jacobian.

Artifact 16851327682, 1863 bytes; service digest and upload log agree SHA256 55f3c7e1858c11a7f6d9f88908e41d1c5e88df5bb3fbf1e36f107817940d80d6. Actual archive bytes not downloaded/rehashed; raw binary not independently verified. Next verify actual ZIP and source binding, retain V2 failure custody, then mixed-category cubic-quartic bounds. Independent review, full integer Weil match, general Jacobian realization and aggregate CI acceptance remain open. No standing change, no target dispatch or merge.
