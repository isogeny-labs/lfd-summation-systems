# Rerun plan: three summands, depth 7, degree 8 (undecided cell)

Status (2026-12-19): **run and decided, `LFD(3,7) = 8`** (results below). As planned on
2026-12-18, the cell `m = 3, k = 7, D = 8`
(401,930 columns) decides `LFD(3,7) = 8` (prediction P4 of `../PREREGISTRATION.md`,
one step per four depths) against `>= 9` (slope-one growth from `k = 5`). The measured
cost model of `../README.md` ("What deciding the slope would cost") puts it at about
73 GB resident and 2.9e14 to 4.9e14 multiply-adds; the 2026-11-20 pod run reached 74 GB
after 4 h 20 min on 32 vCPU before the provider terminated the host. The session that
wrote this plan had 4 vCPU and 15 GB, on which the same closure was killed at 13.5 GB
in the first attempt of 2026-11-20 (`../records/m3-unit.log`); the attempt was not
repeated. A run needs a host with at least 128 GB of RAM and a day of wall time.

`job.sh` is the job for that host. It differs from the November job in the three
places that lost those runs: the entry cap is raised (`--max-entries 4e10`), the output
goes to a persistent directory given as its first argument, and a censored or missing
record stops the job instead of starting `D = 9`. It runs U1 first and, only if `1 in
V_8`, U2 (the reading rule asks for two instances); if `1 not in V_8` it reports
`LFD(3,7) >= 9` and does not start `D = 9` (695,860 columns, about 220 GB), which is a
separate decision.

Calibration with the driver rebuilt on 2026-12-18 (rustc of this session, binary
SHA-256 in `calibration-20261218.jsonl`): the recorded `k = 6, D = 7` closure of
`p7681-r` and the `k = 7, D = 7` closure of U1 are reproduced as listed in that file.
The driver and engine sources are unchanged.

## Results (2026-12-19): `LFD(3,7) = 8` on U1, U2 and the proper instance P1

All three pods ran `job.sh` to completion on the binary built from this branch on the
pod (SHA-256 `1390f9c4…3989`, engine and driver sources unchanged). No record was
censored, and every closure of a proper or unit instance that did not contain `1`
passed the closedness check (`verify_nonzero = 0`).

| pod | instance | `D` | columns | profile `p_0..p_D` | `1 ∈ V_D` | closed | rows reduced | part ranks | multiply-adds | closure s | check s | wall | peak RSS | SIMD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `3nytlmzb1hoklx` | U1 (`p = 2013265921`, seed 0) | 8 | 401,930 | `1 22 232 1562 7547 27896 82160 198440 401930` | **yes** | (contains 1) | 2,037,053 | 202,296 + 198,892 | 4.03e14 | 23,100 | – | 6 h 25 min | 82.1 GB | avx512 |
| `515iqo7s5dx509` | U2 (`p = 998244353`, seed 0) | 8 | 401,930 | `1 22 232 1562 7547 27896 82160 198440 401930` | **yes** | (contains 1) | 2,037,053 | 202,296 + 198,892 | 4.03e14 | 14,287 | – | 3 h 58 min | 83.5 GB | avx512 |
| `bjrz1lynrari7h` | P1 `p7681-r` (`|Z| = 345`) | 8 | 401,930 | `0 0 0 1217 7202 27551 81815 198095 401585` | no | yes, verified (6,933,326 products, 0 nonzero) | 2,773,331 | 202,865 + 198,720 | 5.22e14 | 32,856 | 25,061 | 16 h 5 min | 84.2 GB | avx2 |

The depth-7 closures that the degree-8 values are read against (this host, 4 vCPU,
binary `fdb17c58…e567` for P1, the pod binary for U2; same sources):

| record | instance | `D` | columns | profile | `1 ∈ V_7` | closed | wall | peak RSS |
|---|---|---|---|---|---|---|---|---|
| `../calibration-20261218.jsonl` | U1 | 7 | 198,440 | `0 0 0 0 0 3 2384 27092` | no | verified | 245 s | 2.8 GB |
| `pod-20261218/local-U2-k7-D7.jsonl` | U2 | 7 | 198,440 | `0 0 0 0 0 3 2384 27092` | no | verified | 171 s | 2.8 GB |
| `pod-20261218/local-P1-k7-D7.jsonl` | P1 | 7 | 198,440 | `0 0 0 0 0 3 2384 27092` | no | verified | 190 s | 2.8 GB |

Reading, by the rules of `../PREREGISTRATION.md`:

* **Unit instances.** `1 ∉ V_7` and `1 ∈ V_8` on U1 and on U2, so `LFD(3,7) = 8` on
  both; the reading rule's two instances agree, and the two degree-8 closures are
  identical in every counter (rows reduced, part ranks, entries; multiply-adds differ
  in the last digits only, from the thread schedule).
* **Proper instance P1.** `rank ev(M_{<=j}) = 345 = |Z|` from `j = 3` on, and
  `dim V_8 = 401,585 = 401,930 - 345`, so the local-to-global criterion holds at
  `D = 8` and `V_8 = I ∩ M_{<=8}`. In every degree `j <= 8` the profile satisfies
  `p_j + rank ev(M_{<=j}) = dim M_{<=j}` (`1217 + 345 = 1562`, …,
  `198,095 + 345 = 198,440`), so `V_8 ∩ M_{<=j} = I ∩ M_{<=j}` for all `j <= 8`. The
  depth-7 closure of P1 has `dim V_7 = 27,092` against `dim(I ∩ M_{<=7}) = 198,095`, so
  `V_7` is deficient and the strict fall at degree 8 is the last: **`LFD = 8` on P1**,
  exactly, the same value as on the unit instances (P5 holds at `k = 7`).
* **P4.** `LFD(3,7) = 8 = floor((7+14)/4) + 3`; the slope-one alternative from `k = 5`
  (`LFD(3,7) = 9`) is ruled out. `D = 9` (695,860 columns) was not needed and was not run.

Against the plan: the unit closures sat inside the memory estimate (73 GB predicted,
82–84 GB measured) and above the time estimate (2.5–5.5 h predicted; 4.0 and 6.4 h
measured, 4.03e14 multiply-adds against 2.9–4.9e14 predicted). The proper instance
cost 1.3 times the multiply-adds of a unit one, ran on a host without AVX-512, and spent
25,061 s of its 57,917 s in the exact closedness check (the unit runs skip the check
once `1` is found). The three pods cost about US$11.6 (U1, 6.6 h), US$7.7 (U2, 4.4 h) and
US$38 (P1, 21.7 h at US$1.76/h); of the last, about 5.6 h (US$10) were idle after the
job ended at 12:42 UTC, because the session polling the pod was rate-limited from
about 05:50 UTC until 18:16 UTC, when the record was copied and the pod terminated.

## Launch record (2026-12-18)

RunPod CPU pod `3nytlmzb1hoklx`, flavor `cpu3m`, 32 vCPU, 256 GB, data centre
EUR-IS-5, SECURE cloud, US$1.76/h, created 2026-12-18T20:27Z through the v2 API
(`POST /v2/pods`; `cpu5m` had no capacity at that moment), image `rust:1-bookworm`,
60 GB container disk, hard stop `stopAt = 2026-12-20T08:26Z` as the cost cap. The start
command installs python3, git and time, serves `/workspace/out` on port 8000 (read back
through `https://3nytlmzb1hoklx-8000.proxy.runpod.net/`), clones this branch, builds
the driver, runs `job.sh /workspace/out`, writes `STATUS`, and keeps the container alive
so the records can be copied off. The records were copied into this directory as
`pod-20261218/<pod id>/` when each job ended, and each pod was terminated afterwards.

Two further pods of the same flavor (`cpu3m`, 32 vCPU, 256 GB, US$1.76/h each, same
image, cap and budget, `stopAt = 2026-12-20T08:36Z`), created 2026-12-18T20:36Z so the
remaining cells that fit 256 GB run in parallel rather than after U1:

- `515iqo7s5dx509` (EU-RO-1): U2 at `k = 7`, `D = 8` (`--p 998244353 --seed 0`), the
  second unit instance of the reading rule;
- `bjrz1lynrari7h` (US-CA-2): the proper instance `p7681-r` at `k = 7`, `D = 8`
  (`--p 7681 --a 1876 --b 2678 --t 6223 --y 7322 --ev-ranks 8`), which tests P5
  (proper = unit value) and yields the exact LFD by the local-to-global certificate.

Cells that do not fit 256 GB and were not launched: `m = 3, k = 8, D = 8` (about
730 GB), `m = 4, k = 5, D = 13` (about 440 GB), the two-summand `k = 15` lift (about
540 GB). `m = 3, k = 7, D = 9` (about 220 GB, 13 to 28 h) is launched only if U1 shows
`1` not in `V_8`.
