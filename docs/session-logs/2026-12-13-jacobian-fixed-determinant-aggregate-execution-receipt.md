# Fixed-determinant aggregate control: source-bound execution and ZIP audit

LFD-ECC2K130-JACOBIAN; 2026-12-13 UTC. Scope: qualify and archive the missing execution receipt for the widest marked-table box only. No new target computation, no geometric realization verdict, no standing promotion.

## Custody

Live #523 is open draft at prior head 15dffd454a915588a18cad7f25f1fd929b806477, branch research/jacobian-signature-receipt-20261210, base c480975d7b83d30c0636dcdfb4b0f159aafed122. Predecessors #165, #168, #173 merged; exact-lead open PR search returns #523 only. Stale other-branch writer in ACTIVE corresponds to merged #463, not a second live writer of this iteration. Main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, draft ea6d20739b0cb7dcd7beab1020683109585981c9. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 on both branches; goal_brief read, docs and session-logs scoped AGENTS 404. Research claim 35ea56f9747d8fd4eb9344e02572f5795eb73126. Workspace #432 open draft at da4bacfe1abb80283b0854a9d1465494ccbffb38; root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, results scoped AGENTS 404, index dd6c5b76e954676064a8dc95665ac93fd31a62b7; claim 868fe47e43da8e147c600fe8bac0cb3313a16123. Live knowledge and research-kb READMEs read; dedicated KB/atlas retrieval not exposed; workspace atlas path 404. No completeness claim. Connected isolated branches, no local clone. Local rustc absent. No frozen edits.

## Exact execution provenance

- [Hosted run 49172761636](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49172761636), job 151267187494, completed success; logs show all three tests passed on 2026-12-13 at 22:30 UTC. Checkout/head e0b675ed0a85fedb2e359443fb405e2461309434. Workflow blob a59006244edd21ba2b63b93a623535a5b6ad7921; source commit 42a13e5c0ee404fde9a695083330cca7419402f9. Source blob 945f3c2edfe69b7bdc3bd38dbc9f2bd34e60d53d at execution head and current draft, same as frozen workflow expectation and logs.
- Source SHA256 recorded in artifact: 295b272f77774a76395fd4fb53b124a02541bdc3bd7a09f05376b81710d0dcdc; hosted sha256sum -c passed. Binary SHA256 recorded: 5f18c5cb12ddbf5e510f2cef6af50146ffadcbccbe4419d9f3d525fdba076b5d (binary itself not downloaded).
- Rust 1.85.1, commit 4eb161250e340c8f48f66e2b929ef4a5bed7c181, x86_64-unknown-linux-gnu, LLVM 19.1.7. Build: timeout 120s rustc +1.85.1 --edition=2021 --test "$src" -o "$RUNNER_TEMP/jacobian-aggregate-check". Run: (ulimit -v 524288; timeout 120s "$RUNNER_TEMP/jacobian-aggregate-check" --test-threads=1). Both exit 0. Five-minute job limit. No randomness.
- [Artifact 16700521984](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49172761636/artifacts/16700521984), 1671 bytes. Independently downloaded ZIP and verified SHA256 3d81b23c493df38fd1f70d5db8daffc11a38865687b814e636502f38e62c141d against API and upload logs; Python zipfile.testzip() returned None. Nine files: binary.sha256, build.log (empty), build.status, head.txt, run.log, run.status, source-blob.txt, source.sha256, toolchain.txt. Build/run status bytes both "0\n"; head, source blob and toolchain agree with logs. No source or binary bytes in ZIP. No claim that an expiring ZIP itself is durable; this text preserves its relevant contents and digest.

Exact archived run.log (leading and trailing blank lines omitted):
```
running 3 tests
test target_degree_series_difference_only ... ok
test totient_series_vs_exhaustive_residues ... ok
test widest_analogue_fixed_full_determinant ... ok

test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 1.06s
```

## What the controls certify, and what they do not

The first function asserts the scaled degree-60 series difference equals two (actual marked-table count difference 512) and positivity. The second asserts equality of exhaustive coprime residues and the coefficient recurrence at all degrees 0..10 in each of the three nonzero quadratic residue classes. The third enumerates degree-14 boxes (n,m)=(6,9), using exact division to solve D instead of the Bezout parameterization. It asserts total 147456 in each box and passing totals 1216,1152,1152, and checks the recurrence against those counts. Rust captures stdout on passing tests; these counts are source-bound assertions, not separately printed numerical measurements in the receipt. Direct enumeration skips B=0 or V=0, which cannot satisfy the small-box determinant identity: if B=0, VD=P with deg V<=3, deg D<=12, and if V=0, BE=P with deg B<=6, deg E<=9. In either case irreducibility forces a unit and a degree-14 factor, outside bounds. The use of the archived infinity matrix predicate in both arguments does not independently prove its geometric necessity/sufficiency. The degree-60 check does not enumerate target tables, and the bound on the marked-table fraction remains conditional on the preceding analytic proof. No timing comparison or new Rust run in this iteration.

## Open threads

Receipt gap closed for these frozen controls, not independent mathematical review or aggregate CI. Next derive correlated middle (65,67) fixed-P aggregate counts (H=4 coupled infinity bit and finite residues; H=5 product), qualify with deterministic small-box controls; balanced (66,66) remains separate. No certified genus-130 tuple, target dispatch, full integer Weil polynomial, or general Jacobian realization verdict. Model GPT-6.2; build, thinking level, session ID and concurrency cap not exposed; no delegation/effort override; peak one coordinator, no newly dispatched jobs. Run hash rh1-ff81d94ea8f923bf (SHA256 of run-hash/v1 canonical model/version/thinking text). Keep draft.
