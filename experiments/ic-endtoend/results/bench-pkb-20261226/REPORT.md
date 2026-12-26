# Independent prime-field IC control, 2026-12-26

Runner: Runpod RTX PRO 6000 Blackwell pod (CUDA available); this Rust path uses CPU. Source: `experiments/ic-endtoend` on branch `bench/ic-pkb-all-20261226`, with the added `secs_base` and `secs_run` clocks. `cargo build --release --locked --bin ic-endtoend` and `selftest` passed. Command: `ICEE_OUT=/workspace/lfd-results-40-final /usr/bin/time -v timeout 1200 ./target/release/ic-endtoend e2e --bits 40 --targets 3 --m 2`. The three published deterministic target indexes were run for each of the two admissible factor-base exponents, `k=12,13`. Every one of six scalars passed `x*G == Q` replay.

Relations/s below is the verified pair decomposition count divided by `secs_search` (relation walk and checking, excluding LA). The reported solve time is `secs_base + secs_table + secs_run`, charging a full factor-base and table build to each target and including walk, LA and scalar replay. It excludes program startup and curve selection. Targets for each `k` ran concurrently, so timings reflect shared-host contention. This is a 40-bit small-curve control; no ECC130 time is extrapolated.

| k | Target | Verified relations | Relations/s | Charged solve s |
| ---: | ---: | ---: | ---: | ---: |
| 12 | 0 | 1156 | 18.42 | 63.092 |
| 12 | 1 | 1170 | 15.82 | 74.281 |
| 12 | 2 | 604 | 19.68 | 31.021 |
| 13 | 0 | 2265 | 51.10 | 45.645 |
| 13 | 1 | 2208 | 64.99 | 35.291 |
| 13 | 2 | 2399 | 56.39 | 43.862 |

Raw JSONL and `/usr/bin/time` output are alongside this report. The original repository study covers 20–40-bit prime-field cases; this fresh run is a six-cell bounded control, not a full rerun of its matrix.
