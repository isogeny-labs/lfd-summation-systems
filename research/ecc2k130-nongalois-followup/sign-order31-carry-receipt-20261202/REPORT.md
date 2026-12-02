# Source-bound order-31 carry census and exact odd-core gate

Lead LFD-ECC2K130-NONGALOIS-COVER only. Current main ba16807ad249a68d7432c702e9816eeaf4f30f80; AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; scoped research, lead, docs, session AGENTS 404. #84, #159, #162, #176, #178, #327 closed; main contains #327 report/checkpoint, writer released. Exact-lead open search empty at admission. #332 externally marked ready after raw CSV commit d21712a2076e5e11eff93133c793ebf7c9bdd60c, before report; #334 tracking-first successor. Research-KB README b4b845e3151e764c7542c0b82c29b13f653b236c read; live catalog not retrieved, atlas not independently reconciled. Prior session docs/session-logs/2026-12-02-ecc2k130-order31-carry-ci.md blob a225738e662d20933265878b5c9cfd8c2ed78bf4. No novelty claim.

## Executed evidence and receipt checks

PR #327 head e197f69b0e6c13bb7bb83947d5b7e70753ec4d9c; Actions run 46987469924 success. All three jobs succeeded (Python self-tests 143845231751, Lean 143845232409, aggregate 143871951958). Actual frozen sparse carry preflight step passed. Rust 1.90.0 (1159e78c4 2025-09-14). Five tests passed: brute_parity_controls, cancellation_and_shift, frozen_equation_support, scc_two_cycle_and_dead_edge, square_and_graph. Commands from CI:
```sh
src=research/ecc2k130-nongalois-followup/sign-order31-carry-preflight-20261202/preflight.rs
rustc +1.90.0 --version
sha256sum "$src"
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$src" -o "$RUNNER_TEMP/order31-carry-tests"
timeout 90s "$RUNNER_TEMP/order31-carry-tests" --nocapture --test-threads=1
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings "$src" -o "$RUNNER_TEMP/order31-carry"
timeout 90s "$RUNNER_TEMP/order31-carry" | tee "$RUNNER_TEMP/order31-carry.csv"
test "$(wc -l < "$RUNNER_TEMP/order31-carry.csv")" -eq 257
sha256sum "$RUNNER_TEMP/order31-carry.csv"
```
Source blob edabfec2dfdfba31d200c95fec477cf4f4c6a480, SHA256 86691a3c0eeb1c7858a01e95ed81d19fc5a68a28d4dc344dec18d61afb2366fd. Raw CSV 7541 ASCII bytes with final LF, SHA256 78345f4894950cc9b345511395991a490b07cf3e3cbab4e22ad3718246e217a8, blob c117b9fc1ed5a86b834c49cf61374bd2876c0ec7; recovered from timestamp-stripped logs and archived at d21712a2076e5e11eff93133c793ebf7c9bdd60c/research/ecc2k130-nongalois-followup/sign-order31-carry-receipt-20261202/census.csv. Both SHA256 independently recomputed in metadata-only JS checked against SHA256("abc"); match runner values. All 256 keys unique and complete (k=2,3; zero_mask=0..15; subset=0..7). Verified each successful/capped CSR payload 16(n+1)+8e, cap classification against 200000 states, 2000000 edges, 20000000 state-support pairs; retained counts bounded by original; zero rows all zero. No randomized treatment, empty seed manifest.

| k | ok | zero | graph_cap | max successful cyclic vertices | max successful cyclic edges |
|---|---:|---:|---:|---:|---:|
| 2 |106|22|0|3056|103370|
| 3 |102|22|4|4789|473273|

All four graph-capped rows at k=3:
| zero_mask | subset | support | states | edges | CSR bytes | cap |
|---:|---:|---:|---:|---:|---:|---|
|0|5|976|51597|3841720|31559328|edge and pair|
|0|6|1422|15525|1800818|14654960|pair only|
|0|7|6479|137241|64306861|516650760|edge and pair|
|8|7|2786|14365|5204798|41868240|edge and pair|

Cyclic counts of these four unknown, not zero. At k=2 full torus, all equations, SCC reduced 11025 states to 3056 and 940528 edges to 103370 (~89% edges removed). At k=3 full case the raw forward/reverse CSR alone is ~493 MiB, not peak RSS. A complete precision-3 trace panel is blocked under the current graph materialization contract. Direct per-start propagation per-step upper bound sum(v*e) across successful rows is 415677065 (k=2), 4304289576 (k=3); not a measured time or lower bound. Precisions 4..6 not screened, no high-degree traces run, independent negative factor unresolved.

## Exact next gate: odd-core sublattice

For digit product G=product f_j^(2^(k-1)) modulo 2^k, any coefficient with valuation v<k has exponent vector divisible coordinatewise by 2^(k-1-v). Indeed for 1<=t<=k, G mod 2^t is a polynomial in x_i^(2^(k-t)): iterate f(x)^2=f(x^2) mod 2, noting squaring raises congruence precision by at least one, and products preserve sublattices. Apply t=v+1. On an all-odd-coefficient closed walk, e_i divisible by 2^(k-1); recurrence c_i+e_i=2c_(i+1) yields (2^m-1)c_0=sum 2^i e_i. Since 2^m-1 odd, each carry is divisible by 2^(k-1). Necessary exact constraint for the zero-valuation core; mixed valuation walks are not excluded. Next design weighted carry preflight separating this core from positive-cost return paths without materializing censored graph, test against brute small matrices and 208 uncensored nonzero rows; retain caps and any failures. No claim of new runtime or full pruning algorithm.

## Durable checkpoint and run report

Lead open, writer released on publication of this receipt. PR #334 successor to externally frozen #332. Evidence above: 5 source-bound Rust tests, 256 rows, 4 censored, all predecessor CI jobs passed; no fresh local Rust execution or independent review. GPT-6.2 family; serving build, effort, cap, run hash and runtime session ID not exposed, one coordinator peak; no delegate controls. Local command -v rustc cargo gh git found only git; git ls-remote DNS failure exit 128. Earlier interactive Rust installation not visible in this sandbox. No paid compute or cap changes. Workspace index #260 pending receipt update. Preserve #84 affine closure, #159 alternative-complement bounds and #176 sign endpoint/slack. Full S131 lift, frozen Weil match, target action, evaluation, relation yield and complete transfer cost open. Exact next step stated above. Keep draft until independent review.

## Raw CSV (byte-identical content inside fence, final LF included)
```csv
k,zero_mask,subset,support,states,edges,csr_bytes,cyclic_vertices,cyclic_edges,status
2,0,0,1,1,1,40,1,1,ok
2,0,1,10,35,98,1360,17,26,ok
2,0,2,21,99,323,4184,26,41,ok
2,0,3,102,693,9724,88896,325,2449,ok
2,0,4,36,125,1185,11496,62,433,ok
2,0,5,210,4375,78330,696656,571,4116,ok
2,0,6,271,1575,40219,346968,456,3072,ok
2,0,7,1100,11025,940528,7700640,3056,103370,ok
2,1,0,1,1,1,40,1,1,ok
2,1,1,3,5,9,168,3,3,ok
2,1,2,10,33,97,1320,12,22,ok
2,1,3,24,77,518,5392,52,233,ok
2,1,4,36,125,1185,11496,62,433,ok
2,1,5,83,625,8397,77192,141,909,ok
2,1,6,120,525,10029,88648,200,1568,ok
2,1,7,258,1225,47070,396176,542,9834,ok
2,2,0,1,1,1,40,1,1,ok
2,2,1,3,7,11,216,7,9,ok
2,2,2,10,33,97,1320,12,22,ok
2,2,3,24,99,632,6656,78,351,ok
2,2,4,36,125,1185,11496,62,433,ok
2,2,5,83,875,10767,100152,305,2291,ok
2,2,6,120,525,10029,88648,200,1568,ok
2,2,7,270,1575,61224,515008,737,14960,ok
2,3,0,1,1,1,40,1,1,ok
2,3,1,1,1,1,40,1,1,ok
2,3,2,6,7,22,304,7,16,ok
2,3,3,6,7,22,304,7,16,ok
2,3,4,36,125,1185,11496,62,433,ok
2,3,5,36,125,1185,11496,62,433,ok
2,3,6,55,155,2299,20888,92,859,ok
2,3,7,55,155,2299,20888,92,859,ok
2,4,0,1,1,1,40,1,1,ok
2,4,1,10,35,98,1360,17,26,ok
2,4,2,6,9,17,296,6,6,ok
2,4,3,28,63,463,4728,42,192,ok
2,4,4,3,3,5,104,3,3,ok
2,4,5,24,105,440,5216,40,58,ok
2,4,6,15,27,80,1088,15,15,ok
2,4,7,66,189,2052,19456,97,405,ok
2,5,0,1,1,1,40,1,1,ok
2,5,1,3,5,9,168,3,3,ok
2,5,2,1,1,1,40,1,1,ok
2,5,3,3,5,9,168,3,3,ok
2,5,4,3,3,5,104,3,3,ok
2,5,5,8,15,42,592,8,8,ok
2,5,6,3,3,5,104,3,3,ok
2,5,7,8,15,42,592,8,8,ok
2,6,0,1,1,1,40,1,1,ok
2,6,1,3,7,11,216,7,9,ok
2,6,2,1,1,1,40,1,1,ok
2,6,3,3,7,11,216,7,9,ok
2,6,4,3,3,5,104,3,3,ok
2,6,5,8,21,52,768,18,22,ok
2,6,6,3,3,5,104,3,3,ok
2,6,7,8,21,52,768,18,22,ok
2,7,0,1,1,1,40,1,1,ok
2,7,1,1,1,1,40,1,1,ok
2,7,2,0,0,0,0,0,0,zero
2,7,3,0,0,0,0,0,0,zero
2,7,4,3,3,5,104,3,3,ok
2,7,5,3,3,5,104,3,3,ok
2,7,6,0,0,0,0,0,0,zero
2,7,7,0,0,0,0,0,0,zero
2,8,0,1,1,1,40,1,1,ok
2,8,1,10,35,98,1360,17,26,ok
2,8,2,21,99,323,4184,26,41,ok
2,8,3,102,693,9724,88896,325,2449,ok
2,8,4,15,23,174,1776,23,158,ok
2,8,5,102,805,12552,113312,270,2004,ok
2,8,6,124,297,5955,52408,202,1373,ok
2,8,7,515,2079,144218,1187024,1326,54707,ok
2,9,0,1,1,1,40,1,1,ok
2,9,1,3,5,9,168,3,3,ok
2,9,2,10,33,97,1320,12,22,ok
2,9,3,24,77,518,5392,52,233,ok
2,9,4,15,23,174,1776,23,158,ok
2,9,5,37,115,1296,12224,58,353,ok
2,9,6,49,99,1346,12368,78,593,ok
2,9,7,106,231,6492,55648,206,4057,ok
2,10,0,1,1,1,40,1,1,ok
2,10,1,3,7,11,216,7,9,ok
2,10,2,10,33,97,1320,12,22,ok
2,10,3,24,99,632,6656,78,351,ok
2,10,4,15,23,174,1776,23,158,ok
2,10,5,37,161,1644,15744,128,975,ok
2,10,6,49,99,1346,12368,78,593,ok
2,10,7,114,297,8664,74080,276,6249,ok
2,11,0,1,1,1,40,1,1,ok
2,11,1,1,1,1,40,1,1,ok
2,11,2,6,7,22,304,7,16,ok
2,11,3,6,7,22,304,7,16,ok
2,11,4,15,23,174,1776,23,158,ok
2,11,5,15,23,174,1776,23,158,ok
2,11,6,17,29,249,2472,29,229,ok
2,11,7,17,29,249,2472,29,229,ok
2,12,0,1,1,1,40,1,1,ok
2,12,1,10,35,98,1360,17,26,ok
2,12,2,6,9,17,296,6,6,ok
2,12,3,28,63,463,4728,42,192,ok
2,12,4,0,0,0,0,0,0,zero
2,12,5,0,0,0,0,0,0,zero
2,12,6,0,0,0,0,0,0,zero
2,12,7,0,0,0,0,0,0,zero
2,13,0,1,1,1,40,1,1,ok
2,13,1,3,5,9,168,3,3,ok
2,13,2,1,1,1,40,1,1,ok
2,13,3,3,5,9,168,3,3,ok
2,13,4,0,0,0,0,0,0,zero
2,13,5,0,0,0,0,0,0,zero
2,13,6,0,0,0,0,0,0,zero
2,13,7,0,0,0,0,0,0,zero
2,14,0,1,1,1,40,1,1,ok
2,14,1,3,7,11,216,7,9,ok
2,14,2,1,1,1,40,1,1,ok
2,14,3,3,7,11,216,7,9,ok
2,14,4,0,0,0,0,0,0,zero
2,14,5,0,0,0,0,0,0,zero
2,14,6,0,0,0,0,0,0,zero
2,14,7,0,0,0,0,0,0,zero
2,15,0,1,1,1,40,1,1,ok
2,15,1,1,1,1,40,1,1,ok
2,15,2,0,0,0,0,0,0,zero
2,15,3,0,0,0,0,0,0,zero
2,15,4,0,0,0,0,0,0,zero
2,15,5,0,0,0,0,0,0,zero
2,15,6,0,0,0,0,0,0,zero
2,15,7,0,0,0,0,0,0,zero
3,0,0,1,1,1,40,1,1,ok
3,0,1,34,117,1034,10160,57,342,ok
3,0,2,93,525,6711,62104,135,900,ok
3,0,3,532,4641,326724,2688064,2207,104000,ok
3,0,4,124,441,13973,118856,215,5348,ok
3,0,5,976,51597,3841720,31559328,NA,NA,graph_cap
3,0,6,1422,15525,1800818,14654960,NA,NA,graph_cap
3,0,7,6479,137241,64306861,516650760,NA,NA,graph_cap
3,1,0,1,1,1,40,1,1,ok
3,1,1,5,9,25,360,5,9,ok
3,1,2,28,105,788,8000,35,168,ok
3,1,3,71,273,5115,45304,195,2942,ok
3,1,4,124,441,13973,118856,215,5348,ok
3,1,5,306,3969,175980,1471360,769,16392,ok
3,1,6,486,3105,223868,1840640,1105,38465,ok
3,1,7,1050,8073,1181734,9583056,3505,311946,ok
3,2,0,1,1,1,40,1,1,ok
3,2,1,5,13,33,488,13,29,ok
3,2,2,28,105,788,8000,35,168,ok
3,2,3,74,357,6846,60496,287,4492,ok
3,2,4,124,441,13973,118856,215,5348,ok
3,2,5,306,5733,243622,2040720,1877,50058,ok
3,2,6,486,3105,223868,1840640,1105,38465,ok
3,2,7,1134,10557,1653208,13394592,4789,473273,ok
3,3,0,1,1,1,40,1,1,ok
3,3,1,1,1,1,40,1,1,ok
3,3,2,11,13,73,808,13,61,ok
3,3,3,11,13,73,808,13,61,ok
3,3,4,124,441,13973,118856,215,5348,ok
3,3,5,124,441,13973,118856,215,5348,ok
3,3,6,197,549,27936,232288,323,12422,ok
3,3,7,197,549,27936,232288,323,12422,ok
3,4,0,1,1,1,40,1,1,ok
3,4,1,34,117,1034,10160,57,342,ok
3,4,2,15,25,102,1232,15,33,ok
3,4,3,95,221,5337,46248,151,2850,ok
3,4,4,5,5,13,200,5,9,ok
3,4,5,86,585,7814,71888,202,1039,ok
3,4,6,42,125,882,9072,54,114,ok
3,4,7,238,1105,39834,336368,537,8582,ok
3,5,0,1,1,1,40,1,1,ok
3,5,1,5,9,25,360,5,9,ok
3,5,2,1,1,1,40,1,1,ok
3,5,3,5,9,25,360,5,9,ok
3,5,4,5,5,13,200,5,9,ok
3,5,5,17,45,235,2616,21,41,ok
3,5,6,5,5,13,200,5,9,ok
3,5,7,17,45,235,2616,21,41,ok
3,6,0,1,1,1,40,1,1,ok
3,6,1,5,13,33,488,13,29,ok
3,6,2,1,1,1,40,1,1,ok
3,6,3,5,13,33,488,13,29,ok
3,6,4,5,5,13,200,5,9,ok
3,6,5,17,65,317,3592,53,137,ok
3,6,6,5,5,13,200,5,9,ok
3,6,7,17,65,317,3592,53,137,ok
3,7,0,1,1,1,40,1,1,ok
3,7,1,1,1,1,40,1,1,ok
3,7,2,0,0,0,0,0,0,zero
3,7,3,0,0,0,0,0,0,zero
3,7,4,5,5,13,200,5,9,ok
3,7,5,5,5,13,200,5,9,ok
3,7,6,0,0,0,0,0,0,zero
3,7,7,0,0,0,0,0,0,zero
3,8,0,1,1,1,40,1,1,ok
3,8,1,34,117,1034,10160,57,342,ok
3,8,2,93,525,6711,62104,135,900,ok
3,8,3,532,4641,326724,2688064,2207,104000,ok
3,8,4,30,45,680,6176,45,642,ok
3,8,5,378,5265,277774,2306448,1652,50215,ok
3,8,6,586,1625,133324,1092608,1147,44062,ok
3,8,7,2786,14365,5204798,41868240,NA,NA,graph_cap
3,9,0,1,1,1,40,1,1,ok
3,9,1,5,9,25,360,5,9,ok
3,9,2,28,105,788,8000,35,168,ok
3,9,3,71,273,5115,45304,195,2942,ok
3,9,4,30,45,680,6176,45,642,ok
3,9,5,89,405,10135,87576,181,2687,ok
3,9,6,154,325,13368,112160,255,6732,ok
3,9,7,332,845,72440,593056,767,54022,ok
3,10,0,1,1,1,40,1,1,ok
3,10,1,5,13,33,488,13,29,ok
3,10,2,28,105,788,8000,35,168,ok
3,10,3,74,357,6846,60496,287,4492,ok
3,10,4,30,45,680,6176,45,642,ok
3,10,5,89,585,13867,120312,453,8377,ok
3,10,6,154,325,13368,112160,255,6732,ok
3,10,7,375,1105,106281,867944,1035,84374,ok
3,11,0,1,1,1,40,1,1,ok
3,11,1,1,1,1,40,1,1,ok
3,11,2,11,13,73,808,13,61,ok
3,11,3,11,13,73,808,13,61,ok
3,11,4,30,45,680,6176,45,642,ok
3,11,5,30,45,680,6176,45,642,ok
3,11,6,38,57,1088,9632,57,1042,ok
3,11,7,38,57,1088,9632,57,1042,ok
3,12,0,1,1,1,40,1,1,ok
3,12,1,34,117,1034,10160,57,342,ok
3,12,2,15,25,102,1232,15,33,ok
3,12,3,95,221,5337,46248,151,2850,ok
3,12,4,0,0,0,0,0,0,zero
3,12,5,0,0,0,0,0,0,zero
3,12,6,0,0,0,0,0,0,zero
3,12,7,0,0,0,0,0,0,zero
3,13,0,1,1,1,40,1,1,ok
3,13,1,5,9,25,360,5,9,ok
3,13,2,1,1,1,40,1,1,ok
3,13,3,5,9,25,360,5,9,ok
3,13,4,0,0,0,0,0,0,zero
3,13,5,0,0,0,0,0,0,zero
3,13,6,0,0,0,0,0,0,zero
3,13,7,0,0,0,0,0,0,zero
3,14,0,1,1,1,40,1,1,ok
3,14,1,5,13,33,488,13,29,ok
3,14,2,1,1,1,40,1,1,ok
3,14,3,5,13,33,488,13,29,ok
3,14,4,0,0,0,0,0,0,zero
3,14,5,0,0,0,0,0,0,zero
3,14,6,0,0,0,0,0,0,zero
3,14,7,0,0,0,0,0,0,zero
3,15,0,1,1,1,40,1,1,ok
3,15,1,1,1,1,40,1,1,ok
3,15,2,0,0,0,0,0,0,zero
3,15,3,0,0,0,0,0,0,zero
3,15,4,0,0,0,0,0,0,zero
3,15,5,0,0,0,0,0,0,zero
3,15,6,0,0,0,0,0,0,zero
3,15,7,0,0,0,0,0,0,zero
```
