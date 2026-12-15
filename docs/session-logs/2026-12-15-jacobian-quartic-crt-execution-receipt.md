# Degree-45 CRT common-lift replay: execution receipt

2026-12-15 UTC. LFD-ECC2K130-JACOBIAN, PR #523. Standing unchanged.

Frozen [manifest](2026-12-15-jacobian-quartic-crt-coverage.md) and [Rust source](2026-12-15-jacobian-quartic-crt-replay.rs). [Run 49603745659](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49603745659), job 152753831762 completed success. Checkout 039af950d68755abda864a0ca19406ef83ad2170; workflow blob 17ab0ace921a91f38822797fffef09ccb26af479. All four Git hash-object and HEAD blob gates passed; four SHA256 postchecks OK. Eight connected file blob comparisons at execution commit and pre-receipt head 09d93df695ef14c33326609f103826362226b32e matched pins:
- CRT replay: 1aeee385e8887977e3d2b3685ad72247109f51ae
- Fixed-P cubic V3: 5f95c3d0af27691b5701492fb5a14dcf315ca64c
- Mixed-quartic V2: 3eb3fe56ea7b2e1322607c89840b0674d36a0a17
- Projective classifier: 28d60450cf8edaeb42a3c0accfc30ff2ee38e347

Rust 1.85.1 (4eb161250 2025-03-15); ubuntu-24.04; deterministic empty RNG seed manifest. Executed commands (workflow variables):
```sh
timeout 120s rustc +1.85.1 --edition=2021 --test -O "$src" -o "$RUNNER_TEMP/jacobian-quartic-crt-replay-check"
(ulimit -v 524288; timeout 120s "$RUNNER_TEMP/jacobian-quartic-crt-replay-check" --exact frozen_crt_common_lift_replay --test-threads=1 --nocapture)
```
Selected 1/1 passed, four inherited tests filtered, zero failed or ignored; 0.41 s test elapsed, not benchmark. Both selectors succeeded; both irreducibility criteria, direct/affine low row-set equality, projective/transformed quartic classifiers, marginal and joint caps, all-zero category rejection, matched finite and infinity negatives passed as assertions in selected test. No new dispatch this iteration.

| P mask | sigma | panels | marked | low | groups | cubic | joint | zero joint groups | nonzero joint groups |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0x20000000001b | 3 | 54 | 41472 | 3240 | 162 | 804 | 134 | 84 | 78 |
| 0x200000000035 | 1 | 54 | 41472 | 1080 | 54 | 274 | 44 | 26 | 28 |
| Total | | 108 | 82944 | 4320 | 216 | 1078 | 178 | 110 | 106 |

All 27 ordered triples per stratum per determinant observed, each with sigma groups. Unordered category vectors in both strata [3,9,9,9,18,9,3,9,9,3] and [1,3,3,3,6,3,1,3,3,1]. Zero censored selectors. All four frozen coverage predictions matched. Joint/low = 89/2160 (~4.12%); joint/cubic = 89/539 (~16.51%). Stratified synthetic observations, not uniform population estimates. Similar degree-19 survival is descriptive only; no independence assumption, no stronger aggregate bound. Conditional 35.27% upper envelope unchanged.

[Artifact 16911430887](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49603745659/artifacts/16911430887), 2001 bytes, API and upload SHA256 agree: 910667a26e2c6a562f4a052504eb5242ed41b19b156b680711a3176ab4bf3688. Actual ZIP bytes/CRCs, raw SHA256 against archived manifest and executable bytes not independently checked.

Next verify actual archive custody, then correlated common-lift counting bound or separately frozen per-category joint distribution. No independent scientific review, target tuple, full Weil match or aggregate CI; general genus-130 realization open. No standing upgrade or merge requested. Model GPT-6.2; exact served version, effort, session ID and concurrency cap not exposed; no delegate/effort interface; peak one coordinator. Source registry available; dedicated KB/atlas unavailable, direct atlas path 404. Receipt verification only.
