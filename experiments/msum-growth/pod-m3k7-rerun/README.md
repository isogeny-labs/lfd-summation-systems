# Rerun plan: three summands, depth 7, degree 8 (undecided cell)

Status (2026-12-18): **not run; blocked on hardware.** The cell `m = 3, k = 7, D = 8`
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

## Launch record (2026-12-18)

RunPod CPU pod `3nytlmzb1hoklx`, flavor `cpu3m`, 32 vCPU, 256 GB, data centre
EUR-IS-5, SECURE cloud, US$1.76/h, created 2026-12-18T20:27Z through the v2 API
(`POST /v2/pods`; `cpu5m` had no capacity at that moment), image `rust:1-bookworm`,
60 GB container disk, hard stop `stopAt = 2026-12-20T08:26Z` as the cost cap. The start
command installs python3, git and time, serves `/workspace/out` on port 8000 (read back
through `https://3nytlmzb1hoklx-8000.proxy.runpod.net/`), clones this branch, builds
the driver, runs `job.sh /workspace/out`, writes `STATUS`, and keeps the container alive
so the records can be copied off. The records are copied into this directory as
`pod-20261218/` when the job ends; the pod is terminated afterwards.
