# Executed quartic matching-slope qualification

2026-12-16 UTC. LFD-ECC2K130-JACOBIAN only. Continuation of [matching-slope proof](2026-12-16-jacobian-quartic-matching-slope-intersection.md), blob 4dd4bee59f75ee260892c2a907560aa5bc34a141. Conditional finite-model qualification, not a general nonexistence theorem.

## Custody, frozen contract and scope

Main canonical file fetched (blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01), root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief blob 3a3e94b050f1960a7ea721aea729f582f8885dfd inspected. #165/#168/#173 merged; exact-lead open search only #523. Current #523 predecessor 806549086ec94025bb0c5fa3580da39f1c375a25, ACTIVE claim 7c1bde2dae546aed4b670a1964126367a1b1b8f6; workspace #432 predecessor dd06e6bfe54697cae6bdf2a853a170528d81f135, claim 110ccf9bace6d5ddfd92c37776c56cdae26a88b1. Main and draft AGENTS/ACTIVE checked, prior bounded writer released. Scoped docs/AGENTS.md, docs/session-logs/AGENTS.md and workspace docs/results/AGENTS.md returned 404. Dedicated KB/atlas not exposed; KB and knowledge READMEs and connected code search checked (workspace recovery note and history inputs returned; not a comprehensive novelty review). No local checkout: git ls-remote failed exit 128 DNS, rustc/cargo not on PATH. Connected branch publication with existing isolated lead draft. No target dispatch.

New source [matching slope replay](2026-12-16-jacobian-quartic-matching-slope-replay.rs), commit cb23d2fe914205063370e1df7e08e6b0ae02b095 blob 83671f49d4b2281ce5022a59a7ae9dafc959c961; workflow .github/workflows/jacobian-quartic-matching-slope-replay-receipt.yml blob f73900afddef0228130e382fd7e6bf8a7d1fdd84, execution head 63eeb1a79740aed4548af5d7468f566df83addef. Unchanged dependency blobs 5f95c3d0af27691b5701492fb5a14dcf315ca64c, 3eb3fe56ea7b2e1322607c89840b0674d36a0a17, 28d60450cf8edaeb42a3c0accfc30ff2ee38e347, 1aeee385e8887977e3d2b3685ad72247109f51ae, 8fd8504a7b1fa21005e835cbb9360efd1fdcb977. No frozen changes. No randomness; seed manifest inapplicable. All 3 nonzero places, 15 normalized nonzero c, 225 ordered nonzero slope pairs, 16 offsets and both signs. Match direct lift and paired quotient counts; verify same Walsh histogram under offsets, zero slope excluded, constant/unselected and opposing controls. Actual synthetic P fixed to 0x20000000001b and 0x200000000035; lexicographic first unit B for each of 3 event classes, all 6 ordered ZZC/ZZN categories, no adaptive replacement; missing selector is censored/failure. Predicted 324000 cells, 36 columns, 72 groups; exact previous envelope and analytic new decrement required. Caps 120s compile and 120s test, 512 MiB virtual memory, single test thread, five-minute job. Not a timing benchmark.

## Execution receipt

[Run 49711124118](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49711124118), job 153131652467 completed success. Checkout log matches execution head, new blob printed correctly, six source-object gates and six SHA256 postchecks passed. Rust 1.85.1 (4eb161250 2025-03-15). Exact commands (workflow binds all sources):
```
rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-16-jacobian-quartic-matching-slope-replay.rs -o CHECK
CHECK --exact frozen_quartic_matching_slope_replay --test-threads=1 --nocapture
```
Selected 1/1 passed, six inherited tests filtered. Compile and test exit zero by gated workflow success; no censors. Job log reports 21600 inherited derivative comparisons, 151875 joint unit visits, 12 repeated-factor panels (195075 units derived from printed counts), 324000 new local cells, 36 columns and 72 actual groups (2304 lift rows derived). Artifact [16958679674](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49711124118/artifacts/16958679674), 3420 bytes, API and uploaded digest match SHA256 fdf8ae31c801d09ba7546503f2c3aa4f9068ce5b66ac562c37decbb2cf75dd48. Raw ZIP and source SHA256 byte custody pending; raw executable bytes not downloaded.

Exact envelope independently recomputed in Rust:
```
old=3961163247840/11372223290400 new=3960808568928/11372223290400 decrement=354678912/11372223290400
```
The qualified conditional bound is new + 2^-28, approximately 34.8288%. This is the same mathematical restriction as the previous proof; no stronger bound asserted. All local panels have opposition mass 112/225, matching mass 113/225. Selected matching masses for C are 84 or 86 out of 225 (conservative proof required >=72), N are 62,64,66 (required >=54). This is an exhaustive finite local observation rather than a sampled frequency; next independently bind the raw table then derive and verify an improved uniform analytic envelope using these stronger minima, keeping the inherited residue error and actual offsets. No change of standing or inference of a target survivor from synthetic cases.

Actual group log summary (event 0 opposing, 1 selected matching, 2 other matching):
| cat | event | groups | sum quartic-only survivors | max |
| --- | --- | ---: | ---: | ---: |
| C | 0 | 12 | 36 | 3 |
| C | 1 | 12 | 34 | 4 |
| C | 2 | 12 | 12 | 6 |
| N | 0 | 12 | 84 | 7 |
| N | 1 | 12 | 80 | 8 |
| N | 2 | 12 | 72 | 14 |

Log-derived 45-panel table and 72 actual group lines (timestamps removed; raw archive remains authoritative):
```
q=0x13 c=1 category=1 events=[112, 84, 29] selected=12 walsh=[3, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1, 3, 1, 1, 1, 3]
q=0x13 c=2 category=2 events=[112, 64, 49] selected=9 walsh=[7, 3, 1, 1, 1, 1, 3, 1, 3, 1, 1, 1, 3, 3, 3, 1]
q=0x13 c=3 category=2 events=[112, 64, 49] selected=9 walsh=[7, 1, 3, 3, 1, 3, 1, 3, 1, 3, 3, 1, 1, 1, 1, 1]
q=0x13 c=4 category=2 events=[112, 64, 49] selected=9 walsh=[7, 3, 3, 1, 1, 3, 1, 3, 1, 1, 1, 1, 3, 3, 1, 1]
q=0x13 c=5 category=2 events=[112, 64, 49] selected=9 walsh=[7, 1, 1, 3, 1, 1, 3, 1, 3, 3, 3, 1, 1, 1, 3, 1]
q=0x13 c=6 category=2 events=[112, 66, 47] selected=9 walsh=[7, 1, 3, 1, 1, 3, 3, 3, 3, 1, 1, 1, 1, 1, 3, 1]
q=0x13 c=7 category=2 events=[112, 62, 51] selected=9 walsh=[7, 3, 1, 3, 1, 1, 1, 1, 1, 3, 3, 1, 3, 3, 1, 1]
q=0x13 c=8 category=1 events=[112, 84, 29] selected=12 walsh=[3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 1, 1]
q=0x13 c=9 category=2 events=[112, 62, 51] selected=9 walsh=[7, 3, 1, 1, 3, 1, 1, 1, 1, 1, 1, 3, 3, 3, 1, 3]
q=0x13 c=10 category=1 events=[112, 86, 27] selected=12 walsh=[3, 1, 1, 1, 1, 1, 3, 1, 3, 1, 1, 1, 1, 1, 3, 1]
q=0x13 c=11 category=2 events=[112, 64, 49] selected=9 walsh=[7, 1, 1, 1, 3, 1, 3, 1, 3, 1, 1, 3, 1, 1, 3, 3]
q=0x13 c=12 category=1 events=[112, 86, 27] selected=12 walsh=[3, 1, 3, 1, 1, 3, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1]
q=0x13 c=13 category=2 events=[112, 64, 49] selected=9 walsh=[7, 1, 3, 1, 3, 3, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3]
q=0x13 c=14 category=2 events=[112, 62, 51] selected=9 walsh=[7, 1, 1, 3, 3, 1, 1, 1, 1, 3, 3, 3, 1, 1, 1, 3]
q=0x13 c=15 category=1 events=[112, 84, 29] selected=12 walsh=[3, 1, 1, 3, 1, 1, 1, 1, 1, 3, 3, 1, 1, 1, 1, 1]
q=0x19 c=1 category=1 events=[112, 86, 27] selected=12 walsh=[3, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 3]
q=0x19 c=2 category=2 events=[112, 66, 47] selected=9 walsh=[7, 1, 3, 3, 1, 1, 1, 1, 3, 1, 1, 3, 1, 3, 1, 3]
q=0x19 c=3 category=1 events=[112, 86, 27] selected=12 walsh=[3, 1, 1, 3, 1, 1, 1, 1, 3, 1, 1, 3, 1, 1, 1, 1]
q=0x19 c=4 category=2 events=[112, 64, 49] selected=9 walsh=[7, 1, 3, 1, 3, 1, 1, 1, 1, 1, 3, 1, 1, 3, 3, 3]
q=0x19 c=5 category=1 events=[112, 84, 29] selected=12 walsh=[3, 1, 1, 1, 3, 1, 1, 1, 1, 1, 3, 1, 1, 1, 3, 1]
q=0x19 c=6 category=2 events=[112, 64, 49] selected=9 walsh=[7, 1, 1, 3, 3, 1, 1, 1, 3, 1, 3, 3, 1, 1, 3, 1]
q=0x19 c=7 category=2 events=[112, 62, 51] selected=9 walsh=[7, 3, 1, 1, 1, 3, 3, 3, 1, 3, 1, 1, 3, 1, 1, 1]
q=0x19 c=8 category=1 events=[112, 84, 29] selected=12 walsh=[3, 1, 1, 1, 1, 3, 1, 1, 1, 3, 1, 1, 3, 1, 1, 1]
q=0x19 c=9 category=2 events=[112, 64, 49] selected=9 walsh=[7, 1, 3, 1, 1, 3, 1, 1, 1, 3, 1, 1, 3, 3, 1, 3]
q=0x19 c=10 category=2 events=[112, 62, 51] selected=9 walsh=[7, 3, 1, 1, 3, 1, 3, 3, 1, 1, 3, 1, 1, 1, 3, 1]
q=0x19 c=11 category=2 events=[112, 64, 49] selected=9 walsh=[7, 1, 1, 3, 1, 3, 1, 1, 3, 3, 1, 3, 3, 1, 1, 1]
q=0x19 c=12 category=2 events=[112, 64, 49] selected=9 walsh=[7, 3, 1, 3, 1, 1, 3, 3, 3, 1, 1, 3, 1, 1, 1, 1]
q=0x19 c=13 category=2 events=[112, 62, 51] selected=9 walsh=[7, 1, 1, 1, 3, 3, 1, 1, 1, 3, 3, 1, 3, 1, 3, 1]
q=0x19 c=14 category=2 events=[112, 64, 49] selected=9 walsh=[7, 3, 3, 1, 1, 1, 3, 3, 1, 1, 1, 1, 1, 3, 1, 3]
q=0x19 c=15 category=1 events=[112, 84, 29] selected=12 walsh=[3, 3, 1, 1, 1, 1, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1]
q=0x1f c=1 category=1 events=[112, 86, 27] selected=12 walsh=[3, 1, 1, 1, 1, 1, 3, 1, 1, 3, 1, 1, 1, 1, 1, 3]
q=0x1f c=2 category=1 events=[112, 86, 27] selected=12 walsh=[3, 1, 1, 3, 3, 1, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1]
q=0x1f c=3 category=2 events=[112, 66, 47] selected=9 walsh=[7, 1, 1, 3, 3, 1, 3, 3, 1, 3, 1, 1, 1, 1, 1, 3]
q=0x1f c=4 category=1 events=[112, 84, 29] selected=12 walsh=[3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 1, 1, 1, 1]
q=0x1f c=5 category=2 events=[112, 64, 49] selected=9 walsh=[7, 3, 1, 1, 1, 1, 3, 1, 1, 3, 3, 3, 1, 1, 1, 3]
q=0x1f c=6 category=2 events=[112, 64, 49] selected=9 walsh=[7, 3, 1, 3, 3, 1, 1, 3, 1, 1, 3, 3, 1, 1, 1, 1]
q=0x1f c=7 category=2 events=[112, 62, 51] selected=9 walsh=[7, 1, 3, 1, 1, 3, 1, 1, 3, 1, 1, 1, 3, 3, 3, 1]
q=0x1f c=8 category=1 events=[112, 84, 29] selected=12 walsh=[3, 1, 1, 1, 1, 3, 1, 1, 3, 1, 1, 1, 1, 3, 1, 1]
q=0x1f c=9 category=2 events=[112, 64, 49] selected=9 walsh=[7, 1, 1, 1, 1, 3, 3, 1, 3, 3, 1, 1, 1, 3, 1, 3]
q=0x1f c=10 category=2 events=[112, 64, 49] selected=9 walsh=[7, 1, 1, 3, 3, 3, 1, 3, 3, 1, 1, 1, 1, 3, 1, 1]
q=0x1f c=11 category=2 events=[112, 62, 51] selected=9 walsh=[7, 3, 3, 1, 1, 1, 1, 1, 1, 1, 3, 3, 3, 1, 3, 1]
q=0x1f c=12 category=2 events=[112, 62, 51] selected=9 walsh=[7, 3, 1, 1, 1, 3, 1, 1, 3, 1, 3, 3, 1, 3, 1, 1]
q=0x1f c=13 category=2 events=[112, 64, 49] selected=9 walsh=[7, 1, 3, 3, 3, 1, 1, 3, 1, 1, 1, 1, 3, 1, 3, 1]
q=0x1f c=14 category=2 events=[112, 64, 49] selected=9 walsh=[7, 1, 3, 1, 1, 1, 3, 1, 1, 3, 1, 1, 3, 1, 3, 3]
q=0x1f c=15 category=1 events=[112, 84, 29] selected=12 walsh=[3, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 3, 1]
actual group P=0x20000000001b V=0x134f7 B=0x1 j=0 cat=1 event=0 rho=1 jet=1 slope=19 sign=0 offset=1 joint=3
actual group P=0x20000000001b V=0x134f7 B=0x1 j=0 cat=1 event=0 rho=11 jet=1 slope=19 sign=1 offset=11 joint=3
actual group P=0x20000000001b V=0x134f7 B=0x1 j=0 cat=1 event=0 rho=13 jet=1 slope=19 sign=1 offset=13 joint=3
actual group P=0x20000000001b V=0x134f7 B=0x2 j=0 cat=1 event=1 rho=5 jet=1 slope=29 sign=1 offset=7 joint=2
actual group P=0x20000000001b V=0x134f7 B=0x2 j=0 cat=1 event=1 rho=9 jet=1 slope=29 sign=1 offset=11 joint=2
actual group P=0x20000000001b V=0x134f7 B=0x2 j=0 cat=1 event=1 rho=15 jet=1 slope=29 sign=1 offset=13 joint=4
actual group P=0x20000000001b V=0x134f7 B=0x5 j=0 cat=1 event=2 rho=3 jet=1 slope=0 sign=1 offset=0 joint=6
actual group P=0x20000000001b V=0x134f7 B=0x5 j=0 cat=1 event=2 rho=5 jet=1 slope=0 sign=0 offset=6 joint=0
actual group P=0x20000000001b V=0x134f7 B=0x5 j=0 cat=1 event=2 rho=9 jet=1 slope=0 sign=0 offset=10 joint=0
actual group P=0x20000000001b V=0x10115 B=0x1 j=0 cat=2 event=0 rho=1 jet=1 slope=19 sign=1 offset=15 joint=7
actual group P=0x20000000001b V=0x10115 B=0x1 j=0 cat=2 event=0 rho=11 jet=1 slope=19 sign=0 offset=5 joint=7
actual group P=0x20000000001b V=0x10115 B=0x1 j=0 cat=2 event=0 rho=13 jet=1 slope=19 sign=0 offset=3 joint=7
actual group P=0x20000000001b V=0x10115 B=0x2 j=0 cat=2 event=1 rho=0 jet=1 slope=29 sign=0 offset=6 joint=6
actual group P=0x20000000001b V=0x10115 B=0x2 j=0 cat=2 event=1 rho=6 jet=1 slope=29 sign=0 offset=0 joint=8
actual group P=0x20000000001b V=0x10115 B=0x2 j=0 cat=2 event=1 rho=12 jet=1 slope=29 sign=0 offset=10 joint=6
actual group P=0x20000000001b V=0x10115 B=0x5 j=0 cat=2 event=2 rho=3 jet=1 slope=0 sign=1 offset=14 joint=14
actual group P=0x20000000001b V=0x10115 B=0x5 j=0 cat=2 event=2 rho=5 jet=1 slope=0 sign=0 offset=8 joint=0
actual group P=0x20000000001b V=0x10115 B=0x5 j=0 cat=2 event=2 rho=9 jet=1 slope=0 sign=0 offset=4 joint=0
actual group P=0x20000000001b V=0x16883 B=0x1 j=1 cat=1 event=0 rho=2 jet=1 slope=3 sign=0 offset=15 joint=3
actual group P=0x20000000001b V=0x16883 B=0x1 j=1 cat=1 event=0 rho=4 jet=1 slope=3 sign=0 offset=9 joint=3
actual group P=0x20000000001b V=0x16883 B=0x1 j=1 cat=1 event=0 rho=8 jet=1 slope=3 sign=1 offset=5 joint=3
actual group P=0x20000000001b V=0x16883 B=0x3 j=1 cat=1 event=1 rho=3 jet=1 slope=11 sign=1 offset=6 joint=2
actual group P=0x20000000001b V=0x16883 B=0x3 j=1 cat=1 event=1 rho=9 jet=1 slope=11 sign=0 offset=12 joint=2
actual group P=0x20000000001b V=0x16883 B=0x3 j=1 cat=1 event=1 rho=15 jet=1 slope=11 sign=0 offset=10 joint=2
actual group P=0x20000000001b V=0x16883 B=0xd j=1 cat=1 event=2 rho=2 jet=1 slope=6 sign=0 offset=11 joint=0
actual group P=0x20000000001b V=0x16883 B=0xd j=1 cat=1 event=2 rho=4 jet=1 slope=6 sign=1 offset=13 joint=6
actual group P=0x20000000001b V=0x16883 B=0xd j=1 cat=1 event=2 rho=8 jet=1 slope=6 sign=1 offset=1 joint=0
actual group P=0x20000000001b V=0x1e7db B=0x1 j=1 cat=2 event=0 rho=3 jet=1 slope=3 sign=1 offset=7 joint=7
actual group P=0x20000000001b V=0x1e7db B=0x1 j=1 cat=2 event=0 rho=5 jet=1 slope=3 sign=1 offset=1 joint=7
actual group P=0x20000000001b V=0x1e7db B=0x1 j=1 cat=2 event=0 rho=9 jet=1 slope=3 sign=0 offset=13 joint=7
actual group P=0x20000000001b V=0x1e7db B=0x3 j=1 cat=2 event=1 rho=1 jet=1 slope=11 sign=1 offset=3 joint=6
actual group P=0x20000000001b V=0x1e7db B=0x3 j=1 cat=2 event=1 rho=7 jet=1 slope=11 sign=1 offset=5 joint=6
actual group P=0x20000000001b V=0x1e7db B=0x3 j=1 cat=2 event=1 rho=13 jet=1 slope=11 sign=0 offset=15 joint=6
actual group P=0x20000000001b V=0x1e7db B=0xa j=1 cat=2 event=2 rho=0 jet=1 slope=21 sign=0 offset=0 joint=4
actual group P=0x20000000001b V=0x1e7db B=0xa j=1 cat=2 event=2 rho=10 jet=1 slope=21 sign=1 offset=10 joint=4
actual group P=0x20000000001b V=0x1e7db B=0xa j=1 cat=2 event=2 rho=12 jet=1 slope=21 sign=0 offset=12 joint=4
actual group P=0x20000000001b V=0x19e29 B=0x1 j=2 cat=1 event=0 rho=3 jet=1 slope=16 sign=0 offset=5 joint=3
actual group P=0x20000000001b V=0x19e29 B=0x1 j=2 cat=1 event=0 rho=5 jet=1 slope=16 sign=0 offset=3 joint=3
actual group P=0x20000000001b V=0x19e29 B=0x1 j=2 cat=1 event=0 rho=9 jet=1 slope=16 sign=0 offset=15 joint=3
actual group P=0x20000000001b V=0x19e29 B=0x3 j=2 cat=1 event=1 rho=3 jet=1 slope=5 sign=1 offset=1 joint=4
actual group P=0x20000000001b V=0x19e29 B=0x3 j=2 cat=1 event=1 rho=9 jet=1 slope=5 sign=1 offset=11 joint=2
actual group P=0x20000000001b V=0x19e29 B=0x3 j=2 cat=1 event=1 rho=15 jet=1 slope=5 sign=1 offset=13 joint=4
actual group P=0x20000000001b V=0x19e29 B=0x6 j=2 cat=1 event=2 rho=4 jet=1 slope=30 sign=1 offset=5 joint=0
actual group P=0x20000000001b V=0x19e29 B=0x6 j=2 cat=1 event=2 rho=8 jet=1 slope=30 sign=1 offset=9 joint=0
actual group P=0x20000000001b V=0x19e29 B=0x6 j=2 cat=1 event=2 rho=14 jet=1 slope=30 sign=0 offset=15 joint=0
actual group P=0x20000000001b V=0x16995 B=0x1 j=2 cat=2 event=0 rho=1 jet=1 slope=16 sign=1 offset=3 joint=7
actual group P=0x20000000001b V=0x16995 B=0x1 j=2 cat=2 event=0 rho=7 jet=1 slope=16 sign=1 offset=5 joint=7
actual group P=0x20000000001b V=0x16995 B=0x1 j=2 cat=2 event=0 rho=13 jet=1 slope=16 sign=1 offset=15 joint=7
actual group P=0x20000000001b V=0x16995 B=0x3 j=2 cat=2 event=1 rho=0 jet=1 slope=5 sign=0 offset=13 joint=6
actual group P=0x20000000001b V=0x16995 B=0x3 j=2 cat=2 event=1 rho=10 jet=1 slope=5 sign=0 offset=7 joint=8
actual group P=0x20000000001b V=0x16995 B=0x3 j=2 cat=2 event=1 rho=12 jet=1 slope=5 sign=0 offset=1 joint=6
actual group P=0x20000000001b V=0x16995 B=0x6 j=2 cat=2 event=2 rho=0 jet=1 slope=30 sign=1 offset=11 joint=4
actual group P=0x20000000001b V=0x16995 B=0x6 j=2 cat=2 event=2 rho=6 jet=1 slope=30 sign=0 offset=13 joint=4
actual group P=0x20000000001b V=0x16995 B=0x6 j=2 cat=2 event=2 rho=12 jet=1 slope=30 sign=1 offset=7 joint=4
actual group P=0x200000000035 V=0x10115 B=0x2 j=0 cat=1 event=0 rho=15 jet=1 slope=20 sign=1 offset=13 joint=3
actual group P=0x200000000035 V=0x10115 B=0x1 j=0 cat=1 event=1 rho=13 jet=1 slope=15 sign=0 offset=11 joint=2
actual group P=0x200000000035 V=0x10115 B=0x5 j=0 cat=1 event=2 rho=6 jet=1 slope=0 sign=0 offset=2 joint=0
actual group P=0x200000000035 V=0x134f7 B=0x2 j=0 cat=2 event=0 rho=6 jet=1 slope=20 sign=0 offset=6 joint=7
actual group P=0x200000000035 V=0x134f7 B=0xb j=0 cat=2 event=1 rho=3 jet=1 slope=7 sign=0 offset=6 joint=8
actual group P=0x200000000035 V=0x134f7 B=0x1 j=0 cat=2 event=2 rho=13 jet=1 slope=15 sign=1 offset=9 joint=10
actual group P=0x200000000035 V=0x1f969 B=0x1 j=1 cat=1 event=0 rho=15 jet=1 slope=14 sign=1 offset=2 joint=3
actual group P=0x200000000035 V=0x1f969 B=0x4 j=1 cat=1 event=1 rho=14 jet=1 slope=2 sign=1 offset=13 joint=4
actual group P=0x200000000035 V=0x1f969 B=0x2 j=1 cat=1 event=2 rho=7 jet=1 slope=0 sign=0 offset=2 joint=0
actual group P=0x200000000035 V=0x16883 B=0x1 j=1 cat=2 event=0 rho=4 jet=1 slope=14 sign=0 offset=12 joint=7
actual group P=0x200000000035 V=0x16883 B=0x4 j=1 cat=2 event=1 rho=5 jet=1 slope=2 sign=1 offset=0 joint=6
actual group P=0x200000000035 V=0x16883 B=0x2 j=1 cat=2 event=2 rho=2 jet=1 slope=0 sign=1 offset=1 joint=14
actual group P=0x200000000035 V=0x19e29 B=0x1 j=2 cat=1 event=0 rho=5 jet=1 slope=1 sign=0 offset=6 joint=3
actual group P=0x200000000035 V=0x19e29 B=0x2 j=2 cat=1 event=1 rho=2 jet=1 slope=20 sign=0 offset=3 joint=4
actual group P=0x200000000035 V=0x19e29 B=0xd j=2 cat=1 event=2 rho=8 jet=1 slope=6 sign=1 offset=3 joint=0
actual group P=0x200000000035 V=0x16995 B=0x1 j=2 cat=2 event=0 rho=1 jet=1 slope=1 sign=1 offset=12 joint=7
actual group P=0x200000000035 V=0x16995 B=0x2 j=2 cat=2 event=1 rho=9 jet=1 slope=20 sign=0 offset=0 joint=8
actual group P=0x200000000035 V=0x16995 B=0x8 j=2 cat=2 event=2 rho=0 jet=1 slope=10 sign=0 offset=15 joint=10
```

## Disposition

All frozen controls passed on hosted runner, same-coordinator receipt parsing, not independent scientific review. No target tuple, full Weil match, aggregate CI or general Jacobian realization; all remain open. Next raw archive custody, independent review of the translation/classifier and exact local minima, then stronger conditional envelope or a qualitatively different geometric restriction. Model GPT-6.2; exact served build, effort, provider session ID and agent cap not exposed, no override or delegation interface, peak one coordinator and one hosted job; no claimed maximum. Run hash based on unknown version/effort recorded in PR report if recomputed. Keep draft, no merge requested.
