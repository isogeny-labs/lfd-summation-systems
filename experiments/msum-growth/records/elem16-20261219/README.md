# 16-bit element path: reproduction of the recorded `p = 7681` cells

Branch `claude/msum-engine-elem16-20261219`, driver `msum_direct` SHA-256
`f5f44221428a02e3bec10fad89b708472d3e33b4be822efc498bc540a90ace5d` (rustc 1.97.0,
release), instance `p7681-r` (`--p 7681 --a 1876 --b 2678 --t 6223 --y 7322`),
`--ev-ranks 7 --D 7 --verify on --sym on`, `--elem u16` and `--elem u32`. One record per
file (`k{5,6}-u{16,32}.jsonl`). Host: 4 vCPU (AVX-512), shared with other jobs (load
average 6–10 during the runs), so the seconds are indicative only; the counts are exact.

| cell | path | |Z| | profile | one | verify_nonzero | closure s (of which verify) | maxrss MB | final row bytes | sweep bytes | muladds |
|---|---|---|---|---|---|---|---|---|---|---|
| m=3 k=5 D=7 | u16 | 12 | 0 6 109 564 1929 4932 9937 16372 | false | 0 | 255.6 (220.9) | 219 | 44,594,602 | 7,422,260 | 209,779,040,772 |
| m=3 k=5 D=7 | u32 | 12 | 0 6 109 564 1929 4932 9937 16372 | false | 0 | 248.5 (159.3) | 274 | 86,819,556 | 14,844,520 | 209,779,040,772 |
| m=3 k=6 D=7 | u16 | 48 | 0 0 0 0 0 3 2375 19958 | false | 0 | 155.0 (111.3) | 1,660 | 632,529,126 | 33,807,408 | 159,770,964,709 |
| m=3 k=6 D=7 | u32 | 48 | 0 0 0 0 0 3 2375 19958 | false | 0 | 290.1 (212.7) | 2,023 | 974,468,716 | 67,614,816 | 159,770,964,709 |

Both profiles are the recorded ones (`../README.md`, `../../ic-bounds-m3-depth/README.md`).
`muladds`, `rows_reduced`, `entries`, `peak_words` and `part_rank` are identical between
the two paths on both cells. Dense words and accumulators halve; sparse terms stay 8
bytes (`(u32, u16)` is padded to 8), which is why `final_row_bytes` falls to 0.51× and
0.65× rather than 0.5×, and `maxrss_mb` to 0.80× and 0.82× (the closedness check holds a
second, sparse copy of the echelon).
